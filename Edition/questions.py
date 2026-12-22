"""Trace formal questions and flag prose for editorial review. No finding proves coverage."""
import csv
import hashlib
import re
import build
from inventory import ROOT, OUT, SOURCES, collect, write

SIGNAL=re.compile(r"\?|\b(?:conjectur\w*|open (?:problem|question|case)|"
                  r"(?:is|remains|remain|are) open|not known whether|we ask|"
                  r"the question is|unsolved|problem of|problem asks|hypothesis of)\b",re.I)
IDENT=re.compile(r'^#{2,4} ([A-Z0-9]+\.[A-Z]+\d{3})\b')
ANCHOR=re.compile(r'\]\(#chart-([a-z0-9-]+)\)')
CRT_KEYS='gap-growth pegging smooth mirror gap-growth decay pegging demon smooth mirror box locking'.split()

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE)

def passages(path,start=1):
    inside=False
    anchor=path.stem
    for i,raw in enumerate(path.read_text().splitlines(),1):
        if i<start:continue
        if raw.startswith(chr(96)*3):inside=not inside
        if inside or raw.startswith(('**Inputs.','**Source','![','| ---','<!--','%')):continue
        m=IDENT.match(raw)
        if m:anchor=m[1]
        if path.suffix=='.tex':
            if raw.startswith((r'\end{',r'\label{',r'\newtheorem')):continue
            raw=raw.split('%',1)[0]
        if SIGNAL.search(raw): yield i,anchor,raw

def audit():
    charts,refs=build.lines()
    chart_set={r['key'] for r in charts}
    formal=[]
    for q in rows(ROOT/'Foundations/Edition/questions.tsv'):
        keys=' '.join(r['key'] for r in refs[q['key']])
        assert keys,q
        formal.append((q['key'],q['question'],q['uses'],keys))
    review={r['key']:r for r in rows(ROOT/'Edition/Review/Tensor.tsv')}
    sections,decls=collect()
    for entry in decls:
        if entry[2]!='conjecture':continue
        key=entry[0]
        assert key.startswith('CRT.CONJECTURE')
        chart=CRT_KEYS[int(key[-3:])-1]
        if key=='CRT.CONJECTURE006':
            chart+=' later-layers growing-layers marked-layer prime-fraction cumulative-price factor-shape factor-surplus'
        if key in ('CRT.CONJECTURE002','CRT.CONJECTURE007'):
            chart+=' tensor-12'
        if key=='CRT.CONJECTURE008':
            chart+=' code-test code-alignment code-bill code-random code-physical'
        if key=='CRT.CONJECTURE011':
            chart+=' law-box law-unit-band law-edge-box law-turn-band'
        assert set(chart.split())<=chart_set
        formal.append((key,entry[5],review[key]['destination'],chart))
    assert len(formal)==30+len(CRT_KEYS)
    write('formal-questions.tsv',[('key','question','arguments','charts'),*formal])
    base=ROOT/'Edition'
    paths=sorted((ROOT/'Chapters').glob('CH*.md'))
    paths.append(base/'Routes.md')
    paths+=sorted((base/'Chapters').glob('*.md'))+sorted((base/'Inserts').glob('*.md'))
    paths+=[ROOT/'Foundations'/f for f in ('FOREWORD.md','FRONT_MATTER.md','OPEN_QUESTIONS.md')]
    paths+=[OUT/(stem+'.tex') for stem,_,__ in SOURCES.values()]
    data=[]
    known={}
    for path in paths:
        name=path.relative_to(ROOT).as_posix()
        start=1
        if path.parent==ROOT/'Chapters':
            start=next(i for i,s in enumerate(path.read_text().splitlines(),1) if s=='## Manuscript')
        for line,anchor,raw in passages(path,start):
            raw=' '.join(raw.split())
            digest=hashlib.sha256((name+'|'+raw).encode()).hexdigest()[:14]
            known[digest]=known.get(digest,0)+1
            if known[digest]>1:digest+='-'+str(known[digest])
            if path.suffix=='.tex':
                anchor=next((x[0] for x in sections if x[1]==path.name and x[2]<=line<=x[3]),path.stem)
                anchor=next((e[0] for e in decls if e[1]==anchor and e[3]<=line<=e[4]),anchor)
            links=set(ANCHOR.findall(raw))
            links.update(r['key'] for r in refs.get(anchor,[]))
            links.update(k for a,_,__,keys in formal if a==anchor for k in keys.split())
            assert links<=chart_set
            at=SIGNAL.search(raw).start()
            data.append([digest,name,line,anchor,' '.join(sorted(links)) or '-',raw[max(0,at-97):at+147]])
    decisions={}
    for r in rows(base/'Review'/'passages.tsv'):
        key=r['passage']
        assert key not in decisions and r['reason'].strip(),r
        assert r['charts'] and (r['charts']=='-' or set(r['charts'].split())<=chart_set),r
        decisions[key]=r['charts']
    keys={r[0] for r in data}
    assert len(keys)==len(data)
    assert not decisions.keys()-keys,('Review changed passages',decisions.keys()-keys)
    for row in data:
        row.append(decisions.get(row[0],'pending'))
    write('prose-questions.tsv',[('passage','source','line','nearby_id','possible_charts','excerpt','reviewed_charts'),*data])
    print(f'{len(formal)} formal routes. {len(data)} prose passages flagged for manual review.')
    print(f'{len(decisions)} manual decisions. {len(data)-len(decisions)} pending.')
    print('A nearby chart may answer a different question. Review every row and scan beyond the keyword list.')

if __name__=='__main__':audit()
