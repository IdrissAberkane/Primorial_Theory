"""A second, broader reading list. Candidates need contextual review.
Run after inventory.py and questions.py. Findings go to the local Build folder.
Only decisions actually recorded by a reviewer are counted.
"""
from collections import Counter
import hashlib
import re
import questions as q

signals={
 'unsettled': r'\b(?:unresolved|unsettled|unproved|still missing|unknown whether|remains to|not yet|further work|future (?:work|research)|open end|open direction|open target|we lack|we leave|not (?:established|proved|resolved|settled|known|addressed)|remains unclear|cannot yet|would (?:suffice|settle|establish|follow)|an? (?:outstanding|missing) (?:estimate|bound|step|input|ingredient)|still (?:need|require|lack)\w*|requires? a new|would need|would imply|would prove)\b',
 'question':r'\b(?:whether|the challenge|aim is|our aim|we seek|research (?:problem|direction|programme)|our goal|the goal|one might|we expect|we predict|one expects|one may ask|it would be|plausible|one could|left as|possible approach|proposed route|problem remains|long-standing|longstanding|unsolved|major obstacle|obstruction to|barrier to)\b',
 'named': r'\b(?:hypothes[ie]s|Riemann|Chowla|Pólya|Erd[oő]s|Littlewood|Andrica|Cram[eé]r|Gilbreath|Grimm|Oppermann|Brocard|Goldbach|Landau|Legendre|Schinzel|Bateman|Bunyakovsky|Collatz|Pillai|Pomerance|Catalan|Fermat|Sierpi[nń]ski|Sophie Germain|Mersenne|prime tuple|twin prime|twin pair|Polignac|Beal|Lehmer|Lemoine|Egyptian fractions|Brocot|Pell|Cullen|Woodall|Riesel|Pierpont|Wieferich|Fibonacci|Lucas|Proth|Zhang|Hardy|Birch|unbounded gap|infinitely many primes|multiplicative order problem|primes in short intervals)\b'}
# Include prose around chart tables. A table's own rows are already indexed.
def scan():
    sections,_=q.collect()
    base=q.ROOT/'Edition'
    paths = sorted(q.OUT.glob('*.tex')) + sorted((q.ROOT/'Chapters').glob('CH*.md'))
    for folder in ('Chapters','Inserts','Charts'):
        paths += sorted((base/folder).glob('*.md'))
    paths.append(base/'Routes.md')
    paths += [q.ROOT/'Foundations'/f for f in ('FOREWORD.md','FRONT_MATTER.md','OPEN_QUESTIONS.md')]
    for path in paths:
        istex=path.suffix=='.tex'
        name=path.relative_to(q.ROOT).as_posix()
        inbook=path.parent!=q.ROOT/'Chapters'
        inside=False
        location=path.stem
        for i,s in enumerate(path.read_text().splitlines(),1):
            if s=='## Manuscript':inbook=True
            if not inbook:continue
            if s.startswith(chr(96)*3):inside=not inside
            if inside or s.startswith(('**Inputs.','**Source','| ---','<!--','%')):continue
            if istex:
                s=s.split('%')[0]
                if s.startswith((r'\label{',r'\end{',r'\newtheorem',r'\bibitem',r'\usepackage',r'\newcommand')):continue
                location=next((x[0] for x in sections if x[1]==path.name and x[2]<=i<=x[3]),path.stem)
            else:
                m=q.IDENT.match(s)
                if m:location=m[1]
                if s.startswith('| ['):continue
            if q.SIGNAL.search(s) and not name.startswith('Edition/Charts/'):continue
            for kind,pattern in signals.items():
                m=re.search(pattern,s,re.I)
                if m:
                    digest=hashlib.sha256((name+'|'+' '.join(s.split())).encode()).hexdigest()[:14]
                    yield (digest,name,i,location,kind,m[0],s[max(0,m.start()-62):m.end()+101].strip().replace('\t',' '))
                    break


def main():
    seen=Counter()
    observations=[]
    path=q.ROOT/'Edition'/'Review'/'readings.tsv'
    choices={}
    atlas={row['key'] for row in q.rows(q.OUT/'chart-index.tsv')}
    for r in q.rows(path):
        key=r['passage']
        assert key not in choices and r['reason'].strip() and r['charts'].strip(),r
        assert r['charts']=='-' or set(r['charts'].split())<=atlas,r
        choices[key]=r['charts']
    for key,*fields in scan():
        seen[key]+=1
        if seen[key]>1:key+='-'+str(seen[key])
        observations.append((key,*fields,choices.pop(key,'pending')))
    assert not choices,('Check changed passages',sorted(choices))
    folder=q.ROOT.parent/'Build'
    folder.mkdir(exist_ok=True)
    with (folder/'reading-candidates.tsv').open('w') as f:
        f.write('passage\tfile\tline\tsection\tkind\tsignal\texcerpt\tdecision\n')
        for record in observations:f.write('\t'.join(map(str,record))+'\n')
    waiting=[r for r in observations if r[-1]=='pending']
    print(len(observations),'candidates,',len(waiting),'to read.')
    print(Counter((r[1].split('/')[0],r[4]) for r in waiting))
    print(folder/'reading-candidates.tsv')

if __name__=='__main__':
    main()
