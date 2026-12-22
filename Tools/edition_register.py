"""Reconcile authored results in reading order with proof passes and reader indexes.

Only the part after the Manuscript marker contributes to each chapter digest.
The manifest is data for the publisher. There is no full-book rendering here.
"""
from collections import Counter, defaultdict
from datetime import datetime
import csv
import io
import json
import re
from corpus import ROOT, serial, sha, table, require
from math_probe import CLAIM, FENCE, MATH, TAG
from publication_audit import MARKERS

ED = ROOT/'Foundations/Edition'
ID = re.compile(r'\bCH\d\d\.[A-Z]+\d{3}\b')


def title_fields(front):
    """Keep the saved edition date stable when rebuilding the book later."""
    title,subtitle,byline,edition,opening=front.split('\n\n',4)
    version,stamp=edition.split(' · ',1)
    require(re.fullmatch(r'v\d+\.\d+(?:\.\d+)?',version),'Invalid edition version')
    author=byline.strip('*')
    require(author and opening.startswith('## Abstract\n'),'Missing author, date or abstract')
    iso=datetime.strptime(stamp,'%d %B %Y').date().isoformat()
    return title[2:],subtitle.strip('*'),author,version,stamp,iso,opening


def edition_stamp():
    """Version, printed date and ISO date for standalone readers."""
    return title_fields((ED.parent/'FRONT_MATTER.md').read_text())[3:6]


def read(name):
    with (ED/(name+'.tsv')).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))


def indexes(db):
    result = {}
    seen = set()
    for name in ('glossary','notation','questions','classical'):
        rows = read(name)
        labels = set()
        for row in rows:
            key = next(iter(row.values()))
            refs = row['uses'].split()
            require(None not in row and all(row.values()) and key not in labels, name+' field '+key)
            require(refs and set(refs) <= db.keys() and len(refs)==len(set(refs)),name+' references '+key)
            if row.get('kind')=='conjecture':
                seen.add(refs[0])
            labels.add(key)
        if name in ('questions','classical'):
            field, page = ('question','OPEN_QUESTIONS') if name=='questions' else ('name','CLASSICAL_INPUTS')
            body = (ED.parent/(page+'.md')).read_text()
            require(re.findall(r'^### (.+)$',body,re.M)==[r[field] for r in rows],name+' reader order')
            require(set(ID.findall(body)) <= db.keys(),page+' unknown reference')
            if field=='question':
                for block, row in zip(body.split('\n### ')[1:],rows):
                    require(set(ID.findall(block))==set(row['uses'].split()), row['key']+' questions index')
        result[name]=len(rows)
    require(seen=={i for i in db if db[i]['status']=='open'},'Open conjectures differ')
    return result


def proof_passes():
    by_id=defaultdict(list)
    session=0
    for line, text in enumerate((ROOT/'PROOF_AUDIT.md').read_text().splitlines(),1):
        m=re.match(r'^## Session (\d+)',text)
        if m:
            session=int(m[1])
        row=re.match(r'^\| (CH\d\d\.\w+) \|',text)
        if row and 46<=session<=62:
            by_id[row[1]].append((session,line))
    return by_id


def require_uses(db,order,equations):
    actual={(i,j) for i in order for j in db[i]['uses'] if order[j]>order[i]}
    links=read('forward')
    for r in links+read('findings'):
        i,j=r['user'],r['uses']
        require(i in db and j in db and equations.get((j[:4],r['equation']))==j,
                i+' incorrect equation target '+j+' '+r['equation'])
        if r.get('action') in ('retain','add'):
            require(j in db[i]['uses'], i+' missing '+j)
    retired={('CH06.PROP003','CH06.THM003')}
    require(not actual & retired and actual|retired=={(r['user'],r['uses']) for r in links},
            'Review forward uses and return paths')
    return actual


def derive(out):
    db={r['id']:r for r in json.loads((ROOT/'Ledger/claims.json').read_text())}
    audits=proof_passes()
    chapters=[]
    order={}
    equations={}
    back=defaultdict(list)
    rows=[['id','status','chapter','line','statement','proof','example','plain','scope','review_sessions',
           'audit_lines','uses','used_by','forward','sha256']]
    for item in json.loads(out['Ledger/edition.json']):
        path=item['path']
        text=(ROOT/path).read_text()
        marker='## Manuscript\n'
        require(text.count(marker)==1,path+' manuscript marker')
        intro,body=text.split(marker)
        first=intro.count('\n')+2
        cleaned=FENCE.sub(lambda m: re.sub(r'[^\n]',' ',m[0]),body)
        headings=list(CLAIM.finditer(cleaned))
        formulas=list(MATH.finditer(cleaned))
        require(sum(m[0].count('$') for m in formulas)==cleaned.count('$'), path+' math delimiters')
        tags=TAG.findall(cleaned)
        require(len(tags)==len(set(tags)) and all(re.fullmatch(r'\d+[a-z]?',t) for t in tags),path+' equation tags')
        ch=item['id']
        record={k:item[k] for k in ('id','title','book','book_name','path')}
        record.update(first_line=first,sha256=sha(body.encode()),results=[m[1] for m in headings],
                      inline=sum(m[2] is not None for m in formulas),
                      display=sum(m[1] is not None for m in formulas),tags=tags,
                      figures=cleaned.count('!['),excerpts=body.count(chr(96)*3+'lean\n'))
        chapters.append(record)
        for k,m in enumerate(headings):
            i=m[1]
            end=headings[k+1].start() if k+1<len(headings) else len(body)
            block=cleaned[m.start():end]
            line=first+cleaned.count('\n',0,m.start())
            require(i not in order and i in db and i.startswith(ch+'.'),path+' unexpected '+i)
            order[i]=len(order)
            c=db[i]
            for j in c['uses']:
                back[j].append(i)
            for tag in TAG.findall(block):
                equations[ch,tag]=i
            def locate(pattern):
                hit=re.search(r'^\*\*'+pattern,block,re.I|re.M)
                return line+block.count('\n',0,hit.start()) if hit else ''
            loc=[locate(r'(?:Statement|Status)\b')]+[locate(MARKERS[k]) for k in ('proof','example','plain')]
            scope=locate(r'(?:Evidence and limit|Proved scope)\b') if c['status']=='open' else ''
            if c['status']!='draft':
                require(all(loc) and (c['status']!='open' or scope), i+' proof, example or scope')
                require(audits[i],i+' missing proof pass')
                declared=block.split('**Inputs.**',1)[1].split('**Source passages.**')[0].split('\n')[0]
                require(set(ID.findall(declared))==set(c['uses']), i+' Inputs differ from declared uses')
                require(all(db[j]['status']=='proved' for j in c['uses']),i+' unproved input')
            rows.append([i,c['status'],path,line,*loc,scope,' '.join(f'{n:03}' for n in sorted(set(s for s,_ in audits[i]))),
                         ' '.join(str(n) for _,n in audits[i]),' '.join(c['uses']),'','',
                         sha(body[m.start():end].encode())])
    require(order.keys()==db.keys(),'Edition result set differs')
    forward=require_uses(db,order,equations)
    for r in rows[1:]:
        r[-3]=' '.join(back[r[0]])
        r[-2]=' '.join(j for j in db[r[0]]['uses'] if (r[0],j) in forward)
    totals={k:sum(r[k] for r in chapters) for k in ('inline','display','figures','excerpts')}
    totals.update(equations=sum(len(r['tags']) for r in chapters),results=len(db),
                  status=Counter(r['status'] for r in db.values()),uses=sum(map(len,back.values())),
                  forward=len(forward),**indexes(db))
    evidence=csv.DictReader(io.StringIO(out['Ledger/edition-evidence.tsv']),delimiter='\t')
    clips=csv.DictReader(io.StringIO(out['Ledger/edition-excerpts.tsv']),delimiter='\t')
    require(sum(1 for _ in clips)==totals['excerpts'],'Excerpt count differs')
    require(sum(r['kind'] in {'figure','supplement'} for r in evidence)==totals['figures'],'Plate count differs')
    front=(ED.parent/'FRONT_MATTER.md').read_text()
    require(set(ID.findall(front)) <= db.keys(),'Unknown front matter reference')
    out['Ledger/edition-claims.tsv']=table(rows)
    out['Ledger/edition-manifest.json']=serial(dict(totals=totals,chapters=chapters))
