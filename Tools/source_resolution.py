#!/usr/bin/env python3
"""Join the original register, completed reviews and actual chapter citations.

project.py regenerates both views. Run python3 Tools/source_resolution.py for
an independent comparison with the saved ledgers. --baseline checks the 73
historical differences against the local session-029 tag.
"""
import argparse
from collections import Counter, defaultdict
import csv
import io
import json
from pathlib import Path
import re
from corpus import D, ROOT, SVG, load, plain, require, sha
from source_register import as_tsv, assignments, index

VIEWS=('Ledger/source-resolution.tsv','Ledger/assignment-resolution.tsv')
INPUTS=('source-review.tsv','source-evidence.tsv','proof-queue.tsv','source-results.json',
        'roadmap.json','edition.json')


def parse(text):
    return list(csv.DictReader(io.StringIO(text),delimiter='\t'))


def completed(tasks,claims):
    reviews={}
    for path in sorted((ROOT/'Foundations/Review').glob('Book_*.tsv')):
        with path.open(encoding='utf-8',newline='') as fp:
            for r in csv.DictReader(fp,delimiter='\t',quoting=csv.QUOTE_NONE):
                k=r['id']
                require(k in tasks and k not in reviews,k+' duplicate or unassigned review')
                item=tasks[k]
                dest=r['destination'].split()
                status=r['disposition']
                require(status in {'checked','qualified','translated','historical'} and
                        r['finding'].strip() and len(set(dest))==len(dest)>0,k+' incomplete review')
                require(set(item['destination'].split())<=set(dest),k+' lost original destination')
                if item['action']=='historical' or status=='historical':
                    require(item['action']==status=='historical',k+' historical status changed')
                if item['action']=='corrected':
                    require(status=='qualified',k+' lost correction')
                if dest==['NONE']:
                    require(item['prompt']=='34' and status=='historical',k+' absent destination')
                else:
                    require(set(dest)<=claims.keys(),k+' unrecognized destination')
                reviews[k]=dict(r,review=str(path.relative_to(ROOT)))
    require(reviews.keys()==tasks.keys(),'Incomplete proof queue review')
    return reviews


def ranges(raw,rows,evidence,items):
    """Check original bytes, ownership and independently delimited VX copies."""
    spans={}
    def read(locator,digest):
        match=re.fullmatch(r'(\w+)#(\S+) \[(\d+),(\d+)\)',locator)
        require(match,locator+' malformed range')
        src,anchor,a,b=match.groups()
        a,b=int(a),int(b)
        require(src in raw and 0<=a<b<=len(raw[src]),locator+' bounds')
        fragment=raw[src][a:b]
        require(sha(fragment)==digest,locator+' digest')
        return src,anchor,a,b,fragment.decode()

    for k,row in rows.items():
        src,anchor,a,b,body=read(row['locator'],row['sha256'])
        require(src==k.split('.')[0],k+' wrong source')
        spans[k,src]=(anchor,a,b)
        if src=='VX':
            alt,tag,c,d,other=read(row['parallel'],row['parallel_sha256'])
            require(alt=='PFM' and plain(re.sub(SVG,'',body,flags=D))==
                    plain(re.sub(SVG,'',other,flags=D)),k+' Appendix B text')
            spans[k,alt]=(tag,c,d)
        else:
            require(not (row['parallel'] or row['parallel_sha256']),k+' unexpected duplicate')
    require(len(spans)==299,'Source range coverage')
    owned=defaultdict(list)
    copies=Counter()
    for k,e in evidence.items():
        owner=e['owner']
        src,anchor,a,b,body=read(e['locator'],e['raw_sha256'])
        require((owner,src) in spans,k+' missing owner')
        tag,c,d=spans[owner,src]
        require(tag==anchor and c<=a<b<=d and e['destination']==rows[owner]['destination'],
                k+' evidence range or routing')
        owned[owner].append(k)
        if e['parallel']:
            twin=evidence[e['parallel']]
            require(twin['parallel']==k and twin['owner']==owner and twin['kind']==e['kind']
                    and {src,twin['locator'].split('#')[0]}=={'VX','PFM'},k+' evidence pairing')
            if src=='VX':
                copies[e['kind']]+=1
        if k=='DIA-T003':
            crosswalk=[r for r in re.findall(r'<tr.*?>(.*?)</tr>',body,D) if '<td' in r]
            require(len(crosswalk)==45,'DIA crosswalk count')
            for n,r in enumerate(crosswalk,1):
                cell=re.findall(r'<td.*?>(.*?)</td>',r,D)[0]
                result=items[f'DIA.L{n:02}']
                require(plain(cell)==f'L{n:02}. '+result['title'] and
                        'href="#'+result['anchor']+'"' in cell,result['id']+' legacy crosswalk')
    require(len(evidence)==433 and copies==dict(svg=5,table=6,python=1) and
            'DIA-T003' in evidence,'Evidence coverage')
    for k,r in rows.items():
        require(owned[k]==r['evidence'].split(),k+' evidence inventory')


def derive(out,*,baseline=False):
    """Use in-memory generated indexes so the refresh does not depend on old files."""
    rows=index(parse(out['Ledger/source-review.tsv']))
    evidence=index(parse(out['Ledger/source-evidence.tsv']))
    queue=parse(out['Ledger/proof-queue.tsv'])
    items=json.loads(out['Ledger/source-results.json'])
    plan=json.loads(out['Ledger/roadmap.json'])
    edition=json.loads(out['Ledger/edition.json'])
    claims=index(json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8')))
    require(Counter(r['type'] for r in rows.values())==dict(numbered=160,discussion=84,supplement=32)
            and {k for k,r in rows.items() if r['type']=='numbered'}==set(items),'Source coverage')
    require([int(r['prompt']) for r in queue if r['kind']=='pass']==list(range(17,35)),
            'Missing whole-pass instructions')
    tasks=index([r for r in queue if r['kind']!='pass'])
    old={r['chapter']+' '+r['id']:r for r in assignments(plan,claims,baseline)}
    require(set(tasks)==set(rows)|set(old) and len(tasks)==349,'Proof queue scope')
    reviews=completed(tasks,claims)
    ranges({k:v.encode() for k,v in load().items()},rows,evidence,items)
    require(len(plan)==24 and len(edition)>=27 and
            [r['id'] for r in edition[24:27]]==['CH25','CH26','CH27'] and
            all(r['book']=='IX' for r in edition[24:27]),'Book IX origins')
    assigned=defaultdict(list)
    for n,(p,j) in enumerate(zip(plan,edition),1):
        require(p['id']==j['id']==f'CH{n:02}' and p['book']==j['book'] and
                p['source_anchor']==f'prompt-{n:02}' and
                j['origins'][0].endswith('#'+p['source_anchor']),p['id']+' brief origin')
        for k in p['sources']:
            require(k in rows and p['id'] not in assigned[k],k+' assignment')
            assigned[k].append(p['id'])
    cited=defaultdict(list)
    for c in claims.values():
        for k in c['sources']:
            require(k in rows,c['id']+' unknown source')
            cited[k].append(c['id'])
    resolved=[]
    for k,r in rows.items():
        q,v=tasks[k],reviews[k]
        require([q[x] for x in ('prompt','kind','destination','action','check')]==
                [r[x] for x in ('pass','type','destination','verdict','check')],k+' queue mismatch')
        require(assigned[k]==r['assigned'].split() and cited[k]==r['citations'].split(),
                k+' citation or assignment mismatch')
        require(cited[k] or r['type']!='numbered',k+' uncited result')
        resolved.append(dict(id=k,type=r['type'],title=r['title'],locator=r['locator'],sha256=r['sha256'],
            parallel=r['parallel'],parallel_sha256=r['parallel_sha256'],initial_verdict=r['verdict'],
            initial_destination=r['destination'],prompt=r['pass'],review=v['review'],
            disposition=v['disposition'],reviewed_destination=v['destination'],assigned=r['assigned'],
            citations=r['citations'],evidence=r['evidence'],finding=v['finding']))
    links=[]
    for p in plan:
        ch=p['id']
        for k in p['sources']:
            pair=ch+' '+k
            here=[cid for cid in cited[k] if cid.startswith(ch+'.')]
            require(here or pair in old,pair+' unexplained assignment')
            q=tasks.get(pair)
            if q:
                a=old[pair]
                require(q['kind']=='assignment' and q['destination']==a['destination'] and
                        q['action']==a['review'] and q['check']==a['reason'] and
                        q['cited_here']==(' '.join(here) or 'NONE'),pair+' assignment mismatch')
            v=reviews.get(pair,reviews[k])
            links.append(dict(chapter=ch,id=k,initial_action=q['action'] if q else 'cited',
                current='direct' if here else 'cross-reference',cited_here=' '.join(here) or 'NONE',
                source_disposition=reviews[k]['disposition'],
                assignment_prompt=q['prompt'] if q else '',assignment_review=v['review'] if q else '',
                assignment_disposition=v['disposition'] if q else '',
                assignment_destination=v['destination'] if q else '',finding=v['finding'] if q else '',
                source_review=reviews[k]['review']))
    require(len(links)==622,'Assignment coverage')
    out[VIEWS[0]]=as_tsv(resolved)
    out[VIEWS[1]]=as_tsv(links)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline',action='store_true',help='compare the original 73 with session-029')
    parser.add_argument('--write',type=Path,metavar='DIRECTORY',help='write the two views into DIRECTORY')
    args=parser.parse_args()
    out={'Ledger/'+name:(ROOT/'Ledger'/name).read_text(encoding='utf-8') for name in INPUTS}
    derive(out,baseline=args.baseline)
    for name in VIEWS:
        if args.write:
            args.write.mkdir(parents=True,exist_ok=True)
            (args.write/Path(name).name).write_text(out[name],encoding='utf-8')
        else:
            require(out[name]==(ROOT/name).read_text(encoding='utf-8'),name+' stale')
    rows,links=[parse(out[name]) for name in VIEWS]
    print('276 source reviews, 299 ranges, 433 evidence records, 12 evidence pairs')
    print('Final dispositions',dict(Counter(r['disposition'] for r in rows)))
    print('Formerly partial',dict(Counter(r['disposition'] for r in rows if r['initial_verdict']=='partial')))
    print('622 assignments',dict(Counter(r['current'] for r in links)))
    print('73 original differences',dict(Counter(r['current'] for r in links if r['assignment_review'])))
    print('18 whole-pass instructions, 349 individual checks resolved')


if __name__=='__main__':
    main()
