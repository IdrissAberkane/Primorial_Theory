"""Source correspondence for prompt 16. The chapter claim graph is read only.

project.py refresh regenerates the searchable index, evidence map and proof queue.
--baseline independently reconstructs the original 73 cases from session-029.
"""
import argparse
from collections import defaultdict
import csv
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from corpus import ROOT, D, SVG, SOURCES, plain, require, sha, table

FOLDER = ROOT/'Foundations/Register'
VERDICTS = {'matched','equivalent','partial','corrected','historical','pending'}
BASE_SHA='1d956b45b593fce571370c8d914d65eda426c8bc0ad749fc211654021a392d39'
FIELDS='id domain conclusion destination verdict comparison check'
PASSES = {ch:p for p,chs in [
    (17,[1,2,3]),(18,[4,5,6]),(19,[7,8]),(20,[9]),(21,[10,11]),(22,[12]),
    (23,[13,14]),(24,[15]),(25,[16]),(26,[17]),(27,[18,19]),(28,[20,21]),
    (29,[22]),(32,[24]),(33,[25,26,27])] for ch in chs}
# First owner of comparisons split between mathematical settings.
LEADS={'DIA.L25':24,'DIA.L32':24,'DIA.L36':24,'ISO.R09':19,'VX.C01':18,
       'VX.T02':19,'VX.L11':19,'PFM.L24':32,'PFM.L25':32,'PFM.L26':24,
       'ARC.S08.00':27,'ARC.S10.07':21,'ARC.S11.05':17}
EVIDENCE={
 'ARC-B001':('ARC.U02','Proposed folder layout. The project on disk is authoritative.'),
 'GEN-B034':('GEN.U03','Shared Mathlib import for the original examples.'),
 'GEN-B033':('GEN.U03','Replayed four interval lengths, clocks, order tests, 10,000 parents and stationary equations.'),
 'ISO-B044':('ISO.U04','Lean prelude for ISO. Check the original assumptions before translating.'),
 'ISO-B045':('ISO.U05','Recorded output reproduced by ISO-B046.'),
 'ISO-B046':('ISO.U05','Replayed phase census, four two-V populations, inverse law, modular orders and window variances.'),
 'DIA-B001':('DIA.U02','Rational word model, diagonal definitions and finite tests.'),
 'DIA-B047':('DIA.U04','Replayed the function on 24 pairs of depths and precisions. The V2 cube experiment is separate.'),
 'PFM-B027':('PFM.U04','Shared fuel-based definitions for PFM.'),
 'PFM-B028':('PFM.U05','Replayed phase, geometry and Hurwitz checks. Full JSON matches PFM-B029.'),
 'PFM-B029':('PFM.U05','Recorded phase, geometry and Hurwitz results reproduced by PFM-B028.'),
 'VX-B001':('VX.U09','45-digit floating evaluation, 107 first terms and 2,898 inner phase cells. No interval certification.'),
 'PFM-B030':('VX.U09','Identical copy of VX-B001. One replay covers both occurrences.'),
}
EXTRA_OWNERS={'PFM-030':'PFM.U02','VX-001':'VX.U03','VX-005':'VX.U09',
 'PFM-T013':'PFM.U03','PFM-T014':'PFM.U02','PFM-T015':'PFM.U05',
 'ISO-T009':'ISO.U02','DIA-T002':'DIA.U04'}
def read(name,header=None):
    with (FOLDER/(name+'.tsv')).open(encoding='utf-8',newline='') as f:
        t=csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE)
        require(not header or t.fieldnames==header.split(),name+' header')
        rows=list(t)
    for n,r in enumerate(rows,2):
        require(None not in r and all(x and x.strip()==x for x in r.values()), f'{name} row {n}')
    return rows

def chapter_pass(key,late):
    ch=int(key[2:4])
    if ch==23:
        return 31 if key in late else 30
    return PASSES[ch]

def as_tsv(rows):
    names=list(rows[0])
    require(all(list(r)==names for r in rows),'Different output fields')
    return table([names]+[list(r.values()) for r in rows])

def passage(s,pat):
    return [(len(s[:m.start()].encode()),len(s[:m.end()].encode())) for m in re.finditer(pat,s,D)]

def vx_verification(src,items):
    """Match the two independently serialized papers by heading and text, never an offset delta."""
    a,b=src['VX'],src['PFM']
    def numbered(s):
        return passage(s,r'<h3>(?:Lemma \d+|Theorem|Corollary) · .*?</h3>.*?(?=<h3>|</section>)')
    rows=[r for r in items.values() if r['source']=='VX']
    require(len(numbered(a))==len(numbered(b))==len(rows)==14,'VX copy count')
    result={}
    for x,y,row in zip(numbered(a),numbered(b),rows):
        require(x==(row['start_byte'],row['end_byte_exclusive']),row['id']+' offset')
        texts=[plain(re.sub(SVG,'',s.encode()[l:h].decode(),flags=D)) for s,(l,h) in [(a,x),(b,y)]]
        require(texts[0]==texts[1],row['id']+' parallel statement')
        result[row['id']]=y
    return result

def windows(src,items,discussion,extra):
    spans={}
    duplicate=vx_verification(src,items)
    def add(key,k,anchor,pair,expected=None):
        a,b=pair
        frag=src[k].encode()[a:b]
        require(0<=a<b<=len(src[k].encode()) and (expected is None or sha(frag)==expected),key+' bounds or digest')
        require(anchor and 'id="'+anchor+'"' in src[k],key+' missing anchor')
        spans[key,k]=(anchor,a,b,sha(frag))
    for key,v in items.items():
        add(key,v['source'],v['anchor'],(v['start_byte'],v['end_byte_exclusive']),v['fragment_sha256'])
        if key in duplicate:
            add(key,'PFM',v['anchor'],duplicate[key])
    for m in re.finditer(r'<article [^>]*?id="s(\d\d)">.*?</article>',src['ARC'],D):
        if int(m[1])>11:continue
        heads=list(re.finditer(r'<h[1234]\b[^>]*>.*?</h[1234]>',m[0],D))
        for n,h in enumerate(heads):
            key=f'ARC.S{m[1]}.{n:02}'
            def byte(pos):
                return len(src['ARC'][:m.start()+pos].encode())
            add(key,'ARC','s'+m[1],(byte(h.start()),byte(heads[n+1].start() if n+1<len(heads) else len(m[0]))),
                discussion[key]['fragment_sha256'])
    for row in extra:
        key,h=row['id'],row['anchor']
        owner=key.split('.')[0]
        for k in ([owner,'PFM'] if owner=='VX' else [owner]):
            s=src[k]
            if k=='DIA':
                m=re.search(r'<h[23] id="'+re.escape(h)+r'">.*?(?=<h[23]\b|</main>|</body>|\Z)',s,D)
            elif k=='ARC':
                m=re.search(r'<article [^>]*?id="'+h+r'">.*?</article>',s,D)
            elif h=='appendix-b':
                m=re.search(r'<section [^>]*id="appendix-b".*?(?=<section id="definitions")',s,D)
            else:
                m=re.search(r'<section [^>]*\bid="'+h+r'"[^>]*>.*?</section>',s,D)
            require(m is not None,key+' source section')
            lo,hi=m.span()
            # Narrow the VX section scopes when multiple mathematical arguments share a section.
            if owner=='VX':
                labels={'VX.U03':'Definition 1','VX.U04':'Specialization','VX.U05':'Definition 2',
                        'VX.U06':'Definition 3','VX.U07':'Explicit error','VX.U08':'Arbitrary precision'}
                if key in labels:
                    lo=s.index('<h3>'+labels[key],lo,hi)
                    end=s.find('<h3>',lo+4,hi)
                    if end>=0:hi=end
            add(key,k,h,(len(s[:lo].encode()),len(s[:hi].encode())))
    return spans

def where(spans,key,k):
    anchor,a,b,_=spans[key,k]
    return f'{k}#{anchor} [{a},{b})'

def assignments(plan,claims,baseline=False):
    rows=read('Assignments','chapter id destination review reason')
    pairs=[(r['chapter'],r['id']) for r in rows]
    require(len(set(pairs))==len(pairs)==73 and sha(''.join(f'{a} {b}\n' for a,b in pairs).encode())==BASE_SHA,
            'Original assignment list changed')
    routes={(j['id'],r) for j in plan for r in j['sources']}
    require(len(routes)==622 and set(pairs)<=routes,'Unrecognized assignment')
    if baseline:
        old=json.loads(subprocess.check_output(['git','show','session-029:Ledger/claims.json'],cwd=ROOT))
        present={(r['id'][:4],s) for r in old for s in r['sources']}
        require(set(pairs)==routes-present,'Assignment mismatch against session-029')
    for r in rows:
        require(r['destination'] in claims and r['review'] in {'restored','relocated','scope','inspect','slice'},
                'Unknown disposition '+r['id'])
    return rows
def index(rows):
    by_id={r['id']:r for r in rows}
    require(len(by_id)==len(rows),'Duplicate register key')
    return by_id

def inventory(src,spans,assets,out,registry):
    pics=index(read('Illustrations','id form reading'))
    tables=index(read('Tables','id title'))
    require(len(pics)==208 and len(tables)==66,'Evidence totals')
    require(all(r['form'] in {'schematic','data','proof','workflow','example'} for r in pics.values()),'Figure form')
    twins={f'PFM-{i+30:03}':f'VX-{i:03}' for i in range(1,6)}
    twins.update({f'PFM-T{i+15:03}':f'VX-T{i:03}' for i in range(1,7)})
    twins['PFM-B030']='VX-B001'
    twins.update({b:a for a,b in list(twins.items())})
    combined=list(assets)
    raw={k:s.encode() for k,s in src.items()}
    for k,s in src.items():
        for i,(l,h) in enumerate(passage(s,r'<table\b.*?</table>'),1):
            combined.append([f'{k}-T{i:03}',k,'','table',SOURCES[k],sha(raw[k][l:h]),l,h,''])
    records={}
    compare={}
    for key,k,section,kind,path,digest,a,b,desc in combined:
        candidates=sorted((hi-lo,item) for (item,letter),(_,lo,hi,_) in spans.items()
                          if letter==k and lo<=a<b<=hi)
        owner=EXTRA_OWNERS.get(key,candidates[0][1] if candidates else '')
        raw_fragment=raw[k][a:b]
        if kind in {'svg','html-css'}:
            pic=pics.pop(key)
            form,reading=pic['form'],pic['reading']
        elif kind=='table':
            form,reading='tabulation',tables.pop(key)['title']
        else:
            form={'lean':'proposal','python':'replay','output':'transcript','json':'transcript','outline':'history'}[kind]
            reading='Original Lean excerpt. Compare the encoded statement and hypotheses with the manuscript proof.'
        if key in EVIDENCE:
            owner,reading=EVIDENCE[key]
        require((owner,k) in spans and (spans[owner,k][1]<=a<b<=spans[owner,k][2]),
                key+' needs a containing source range in '+k)
        anchor=spans[owner,k][0]
        if kind in {'table','html-css'}:
            body=raw_fragment.decode()
        else:
            body=out[path]
        require(sha(body.encode())==digest,'Evidence digest '+key)
        if key in twins:
            compare[key]=(ET.canonicalize(body,strip_text=True) if kind=='svg'
                          else plain(body) if kind=='table' else body)
        records[key]=dict(id=key,owner=owner,kind=kind,form=form,reading=reading,
            locator=f'{k}#{anchor} [{a},{b})',path=path,sha256=digest,raw_sha256=sha(raw_fragment),
            parallel=twins.get(key,''),destination=registry[owner]['destination'])
    require(len(records)==433 and not tables and not pics and EVIDENCE.keys()<=records.keys()
            and EXTRA_OWNERS.keys()<=records.keys(),'Incomplete evidence review')
    for key,other in twins.items():
        require(compare[key]==compare[other] and records[key]['owner']==records[other]['owner'],key+' duplicate mismatch')
    return list(records.values())

def derive(src,items,discussion,plan,assets,out):
    base=index([r for name in ('DIA','GEN','ISO','PFM','VX','ARC1','ARC2') for r in read(name,FIELDS)])
    require(set(base)==set(items)|set(discussion) and len(base)==244,'Source or discussion coverage')
    extra=index(read('Unnumbered','id anchor title verdict pass destination comparison check'))
    require(len(extra)==32 and not set(extra)&set(base) and LEADS.keys()<=base.keys(),'Register coverage')
    spans=windows(src,items,discussion,extra.values())
    require(len(spans)==299,'Source ranges')
    claims=index(json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8')))
    routes=assignments(plan,claims)
    cited=defaultdict(list)
    assigned=defaultdict(list)
    for c in claims.values():
        for key in c['sources']:
            cited[key].append(c['id'])
    for j in plan:
        for key in j['sources']:
            assigned[key].append(j['id'])
    split=(ROOT/'Chapters/CH23.md').read_text(encoding='utf-8').split('#### I · The de Finetti Angle')
    require(len(split)==2,'Chapter 23 split')
    late=set(re.findall(r'^### (CH23\.\w+)',split[1],re.M))
    require(late and late<=claims.keys(),'Chapter 23 IDs')
    registry={}
    for key,r in {**base,**extra}.items():
        v=r['verdict']
        dest=r['destination'].split() if r['destination']!='NONE' else []
        require(v in VERDICTS and set(dest)<=claims.keys() and len(set(dest))==len(dest)
                and (dest or v in {'historical','pending'}),key+' invalid review')
        k=key.split('.')[0]
        title=(items[key]['title'] if key in items else discussion[key]['heading'] if key in discussion else r['title'])
        kind='numbered' if key in items else 'discussion' if key in discussion else 'supplement'
        passes=list(dict.fromkeys(chapter_pass(t,late) for t in dest))
        lead=int(r['pass']) if key in extra else LEADS.get(key,passes[0] if passes else 34)
        require(17<=lead<=34,key+' pass')
        registry[key]={'id':key,'type':kind,'title':title,'locator':where(spans,key,k),
            'sha256':spans[key,k][3],'parallel':where(spans,key,'PFM') if k=='VX' else '',
            'parallel_sha256':spans[key,'PFM'][3] if k=='VX' else '',
            'domain':r.get('domain',''),'conclusion':r.get('conclusion',''),'verdict':v,
            'destination':r['destination'],'comparison':r['comparison'],
            'pass':str(lead),'related':' '.join(str(n) for n in passes if n!=lead),
            'assigned':' '.join(assigned[key]),'citations':' '.join(cited[key]),'evidence':'','check':r['check']}
    evidence=inventory(src,spans,assets,out,registry)
    for e in evidence:
        holder=registry[e['owner']]
        holder['evidence']=(holder['evidence']+' '+e['id']).strip()
    tasks=[]
    def task(n,kind,key,target,action,check,cited_here=''):
        tasks.append(dict(prompt=str(n),kind=kind,id=key,destination=target,action=action,
                          cited_here=cited_here,check=check))
    roadmap=(ROOT/'GRAND_ROADMAP.md').read_text(encoding='utf-8')
    for n,name,check in re.findall(r'^\| (1[7-9]|2\d|3[0-4]) \| ([^|]+) \| ([^|]+) \|$',roadmap,re.M):
        task(n,'pass',name,'','verify',check)
    require([int(r['prompt']) for r in tasks]==list(range(17,35)),'Pass coverage')
    for key,r in registry.items():
        task(r['pass'],r['type'],key,r['destination'],r['verdict'],r['check'])
    for a in routes:
        key,ch=a['id'],a['chapter']
        here=' '.join(t for t in cited[key] if t.startswith(ch+'.'))
        task(PASSES[int(ch[2:])],'assignment',ch+' '+key,a['destination'],a['review'],a['reason'],here or 'NONE')
    tasks.sort(key=lambda t:int(t['prompt']))
    for numeral,prompt in [('I','17'),('II','18'),('III_7_8','19'),('III_9','20'),('IV_10_11','21'),('IV_12','22'),('V_13_14','23'),('V_15','24'),('VI_16','25'),('VI_17','26'),('VI_18_19','27'),('VII_20_21','28'),('VII_22','29'),('VIII_23_A_H','30'),('VIII_24','32'),('IX_All','34')]:
        with (ROOT/f'Foundations/Review/Book_{numeral}.tsv').open(encoding='utf-8',newline='') as fp:
            review=index(list(csv.DictReader(fp,delimiter='\t',quoting=csv.QUOTE_NONE)))
        checks={t['id']:t for t in tasks if t['prompt']==prompt and t['kind']!='pass'}
        require(review.keys()==checks.keys(),f'Book {numeral} review differs from the prompt {prompt} queue')
        for key,row in review.items():
            if prompt=='34':
                require(checks[key]['destination']==row['destination']=='NONE' and
                        row['disposition']=='historical' and row['finding'].strip(),key+' historical review')
                continue
            dest=row['destination'].split()
            require(bool(dest) and set(dest)<=claims.keys() and row['finding'].strip() and
                    row['disposition'] in {'checked','qualified','translated','historical'},key+' review')
            if prompt in {'18','19','20','21','22','23','24','25','26','27','28','29','30','32'}:
                require(set(checks[key]['destination'].split())<=set(dest),key+' missing original destination')
                if checks[key]['kind']=='assignment':
                    current=checks[key]['cited_here'].split()
                    # Chapter 24 also compares passages whose arguments live entirely
                    # in earlier books. NONE is a queue marker, never a claim ID.
                    if prompt=='32' and current==['NONE']:
                        require(checks[key]['destination'].strip(),key+' missing prior argument')
                    else:
                        require(current and set(current)<=set(dest),key+' missing current argument')
    out['Ledger/source-review.tsv']=as_tsv(list(registry.values()))
    out['Ledger/source-evidence.tsv']=as_tsv(evidence)
    out['Ledger/proof-queue.tsv']=as_tsv(tasks)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--baseline',action='store_true',help='Also reconstruct assignment differences using local Git')
    opt=cli.parse_args()
    from project import derived, check_views
    data=derived()[0]
    check_views(data)
    if opt.baseline:
        assignments(json.loads(data['Ledger/roadmap.json']),
                    index(json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8'))),True)
        print('Reconstructed all 73 differences against session-029.')
    for name in ['source-review','source-evidence','proof-queue']:
        print(name,len(data['Ledger/'+name+'.tsv'].splitlines())-1)
