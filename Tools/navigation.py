"""Address the ordered Manuscript sections without assembling a book.

The manifest fixes the order and source digests. Offsets and source line numbers
are locators only. Public fragment identifiers never incorporate line numbers.
Every relation is to be rendered in both directions. No network or HTML here.
"""
from bisect import bisect_right
from collections import Counter, defaultdict
import csv
import io
import json
from pathlib import Path
import re
import unicodedata

from corpus import ROOT, require, sha, table
from edition_register import read
from math_probe import CLAIM, FENCE, MATH, TAG
from navigation_openings import select
from navigation_plain import extract

SECTION = re.compile(r'^#{2,5} (?!CH\d\d\.)([^\n]+)$',re.M)
ALIAS = re.compile(r'^<a id="([^"]+)"></a>$',re.M)


def slug(s):
    s=unicodedata.normalize('NFKD',s.lower().replace('μ','mu').replace('θ','theta'))
    s=s.encode('ascii','ignore').decode()
    return re.sub('[^a-z0-9]+','-',s).strip('-')


def rows(text):
    return list(csv.DictReader(io.StringIO(text),delimiter='\t'))


def manuscript(ch):
    require(ch['path']=='Chapters/'+ch['id']+'.md',ch['id']+' chapter path')
    raw=(ROOT/ch['path']).read_text(encoding='utf-8')
    pre,body=raw.split('## Manuscript\n')
    require(sha(body.encode())==ch['sha256'] and pre.count('\n')+2==ch['first_line'],
            ch['id']+' stale chapter. Refresh before navigating.')
    return body


def terms():
    seen=set()
    for r in read('glossary')+read('definitions'):
        dest='def-'+slug(r['term'])
        require(dest not in seen and dest!='def-','Definition anchor '+dest)
        seen.add(dest)
        yield dest,r['term'],r['definition'],r['uses'].split()
    symbols={r['symbol']:r['name'] for r in read('symbols')}
    data=read('notation')
    require(set(symbols)=={r['symbol'] for r in data},'Incomplete symbol names')
    for r in data:
        yield 'sym-'+symbols[r['symbol']],r['symbol'],r['meaning'],r['uses'].split()


class Plan:
    def __init__(self):
        self.items={}
        self.links=[]
        self.edges=set()

    def add(self,k,kind,label,ch='',owner='',line=''):
        require(re.fullmatch(r'[A-Za-z][A-Za-z0-9.-]*',k) and k not in self.items,k+' repeated or invalid ID')
        require(label and not re.search(r'[\t\n]',label),k+' label')
        self.items[k]=(k,kind,ch,owner,line,label)

    def edge(self,a,b,kind):
        pair=tuple(sorted((a,b)))
        require(a!=b and pair not in self.edges,kind+' duplicate '+a+' '+b)
        self.edges.add(pair)
        self.links.append((a,b,kind))

    def export(self,out):
        reached=set()
        for a,b,kind in self.links:
            require(a in self.items and b in self.items,kind+' missing anchor '+a+' '+b)
            reached.update((a,b))
        require(reached==self.items.keys(),'No navigation route '+str(self.items.keys()-reached))
        out['Ledger/navigation.tsv']=table([['id','kind','chapter','owner','line','label'],*self.items.values()])
        out['Ledger/navigation-links.tsv']=table([['source','target','relation'],*self.links])


def derive(out):
    manifest=json.loads(out['Ledger/edition-manifest.json'])
    ledger={r['id']:r for r in rows(out['Ledger/edition-claims.tsv'])}
    db={r['id']:r for r in json.loads((ROOT/'Ledger/claims.json').read_text())}
    plan=Plan()
    ordered=[]
    for ch in manifest['chapters']:
        cid=ch['id']
        book='book-'+ch['book']
        if book not in plan.items:
            plan.add(book,'book',ch['book_name'])
        else:
            require(plan.items[book][-1]==ch['book_name'],book+' title')
        plan.add(cid,'chapter',ch['title'],cid,book,ch['first_line'])
        plan.edge(book,cid,'contents')
        body=manuscript(ch)
        clean=FENCE.sub(lambda m:re.sub('[^\n]',' ',m[0]),body)
        breaks=[m.start() for m in re.finditer('\n',body)]
        def line(pos):
            return ch['first_line']+bisect_right(breaks,pos)
        claims=list(CLAIM.finditer(clean))
        starts=[m.start() for m in claims]
        require([m[1] for m in claims]==ch['results'],cid+' result order')
        # Preserve the full opening, each interstitial heading and the end
        # of the last claim in the chapter source. Only preview passages are cut.
        passages=select(cid,body)
        for n,(kind,pos,text) in enumerate(passages):
            dest=kind+'-'+cid
            if dest in plan.items:
                dest+='-'+str(n+1)
            require(body[pos:pos+len(text)]==text,cid+' selected prose')
            plan.add(dest,kind,'Chapter '+str(int(cid[2:]))+(' opening' if kind=='intro' else ' transition'),
                     cid,cid,line(pos))
            plan.edge(cid,dest,kind)
        for hit in claims:
            k=hit[1]
            record=db[k]
            if record['status']!='draft':
                require(clean[hit.start():].partition('\n')[0]=='### '+k+' · '+record['title'],k+' title')
                extract(body,ch,ledger[k])
            ordered.append(k)
            plan.add(k,'result',record['title'],cid,cid,line(hit.start()))
            plan.edge(cid,k,'chapter')
            for prefix,kind in [('item-','index'),('dep-','dependencies')]:
                plan.add(prefix+k,kind,k,cid,k)
                plan.edge(k,prefix+k,kind)
            for target in record['uses']:
                plan.edge(k,target,'uses')
        tags=[]
        for m in MATH.finditer(clean):
            nums=TAG.findall(m[0])
            if not nums:
                continue
            require(m[1] and len(nums)==1,cid+' tagged display')
            num=nums[0]
            tags.append(num)
            k=cid+'-eq-'+num
            j=bisect_right(starts,m.start())
            owner=claims[j-1][1] if j else cid
            plan.add(k,'equation',num,cid,owner,line(m.start()))
            plan.edge(owner,k,'equation')
        require(tags==ch['tags'],cid+' label order')
        for hit in SECTION.finditer(clean):
            section='sec-'+cid+'-'+slug(hit[1])
            plan.add(section,'section',hit[1],cid,cid,line(hit.start()))
            plan.edge(cid,section,'section')
        for hit in ALIAS.finditer(clean):
            name=hit[1]
            # Keep all old named destinations alive, even where an ID marks a
            # paragraph within a proof instead of a section or a result.
            rest=clean[hit.end():].lstrip()
            before=bisect_right(starts,hit.start())
            if CLAIM.match(rest):
                owner=CLAIM.match(rest)[1]
            elif SECTION.match(rest):
                owner='sec-'+cid+'-'+slug(SECTION.match(rest)[1])
            else:
                owner=claims[before-1][1] if before else cid
            plan.add(name,'alias',name,cid,owner,line(hit.start()))
            plan.edge(owner,name,'alias')
    require(ordered==list(ledger),'Edition register in wrong order')
    plan.edge('bridge-CH24','bridge-CH25','transition')
    for row in rows(out['Ledger/edition-evidence.tsv']):
        path=Path(row['path'])
        if row['kind'] in {'figure','supplement'}:
            k='fig-'+row['label']
            plan.add(k,'figure',row['title'],Path(row['chapter']).stem,row['claims'].split()[0],row['line'])
            relation='figure'
        elif row['kind']=='lean':
            k='unit-'+path.stem
            plan.add(k,'unit',path.stem)
            relation='context'
        else:
            continue
        for claim in row['claims'].split():
            plan.edge(claim,k,relation)
    for r in rows(out['Ledger/edition-excerpts.tsv']):
        claim=r['claim']
        k='lean-'+claim+'-'+r['ordinal']
        unit='unit-'+Path(r['unit']).stem
        plan.add(k,'check',r['declarations'],claim[:4],claim,r['line'])
        plan.edge(claim,k,'check')
        plan.edge(k,unit,'unit')
    for k,label,meaning,uses in terms():
        kind='definition' if k.startswith('def-') else 'symbol'
        plan.add(k,kind,label)
        require(meaning and uses and set(uses)<=db.keys(),k+' unresolved definition')
        for owner in uses:
            plan.edge(k,owner,kind)
    for name in ('definition','symbol'):
        covered={dest[:4] for _,dest,kind in plan.links if kind==name}
        require(covered=={ch['id'] for ch in manifest['chapters']},name+' chapter coverage')
    plan.export(out)


if __name__=='__main__':
    data={'Ledger/'+name:(ROOT/'Ledger'/name).read_text() for name in
          ('edition-manifest.json','edition-claims.tsv','edition-excerpts.tsv','edition-evidence.tsv')}
    derive(data)
    for fn,key in [('navigation.tsv','kind'),('navigation-links.tsv','relation')]:
        path='Ledger/'+fn
        require(data[path]==(ROOT/path).read_text(),path+' stale')
        records=rows(data[path])
        print(len(records),fn,dict(Counter(r[key] for r in records)))
