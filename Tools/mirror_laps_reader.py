"""Offline reading note for the two results on consecutive and mixed launches."""
from pathlib import Path
import html
import json
import re
import sys
from corpus import ROOT, require
from book3_reader import render

sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_mirror_laps import clock, starts, mirror, walk, lap


def examples(k):
    q = 3**k
    tick = clock(q)
    result = []

    def add(title, left, right, note=''):
        data = []
        for word, waits in (left,right):
            t = sum(waits)
            p = tick[walk(word, tuple(waits)+(0,), q)]
            data.append(dict(word=word, waits=waits, i=t, p=p))
        first, second = data
        lengths = lap(q,first['i'],first['p'],second['i'],second['p'])
        for no,x in enumerate(data):
            x['length'] = lengths[no]
            x['cost'] = lengths[no+2]
        for target in (0,q//2):
            require(sum((target-x['p']) % q < x['length'] for x in data)==1,title)
        result.append(dict(title=title, rays=data, note=note))

    for j in range((k+2)//2,k):
        n = 3**(j-1)
        t = (3*n-3)//2
        add(f'Adjacent exits · j = {j}', ('C',[t]),('A',[t+1]),
            'The C exit comes one step before the first run of '+str(j)+' As on the parent ray.')
    if k>=3:
        n = 3**(k//2)
        u = q//9
        add('Square hit', ('C',[(3*n-3)//2]), ('A',[3*u-2]),
            f'The second ray reaches exactly {2*k-3} consecutive As at wait {u+1:,}.')
    if k>=6:
        u = q//81
        add('Cubic hit', ('C',[3 if k==6 else (3*u-3)//2]),
            ('AACA',[9*u-2,(33*u-1)//2,(21*u+3)//2,u-2]),
            f'Four X actions with intervening Vs give exactly {3*k-12} As at wait {3*u+1:,}.')
    add('Fixed pair · 113 and 3', ('C',[3]), ('A',[1]),
        'The same two daughter roots work at every precision. The length of each piece changes.')
    for m in range(2,(k-1)//2+1):
        M = 3**m
        H = q//(3*M)
        edge = k==2*m+1
        limit = q//(3 if edge else 9)
        rows = starts(m,q,tick,limit+q//3)
        for w in rows:
            if w[0]!='A':
                continue
            v=mirror(w)
            choices=[]
            for a in range(limit//M):
                i,p = rows[w][0 if edge else a]
                s,r = rows[v][a]
                late,y = rows[v][a+H]
                D,rem = divmod((y-r)%q,H)
                require(not rem and late==s+q//3,'Shift')
                if edge and abs(D-2*M)>=M-1-a:
                    continue
                if not edge and not 5*M<=3*D<=7*M:
                    continue
                d=(r-p)%q
                retry=not max(1,s-1)<=d<=q+1-i
                j=late if retry else s
                choices.append((retry,i,j,s,d))
            retry,i,j,s,d=max(choices)
            note=(f'The first gap of {d:,} ticks fails the cut test. Moving {v} from {s:,} to {j:,} Vs completes the turn.'
                  if retry else 'The first separation already leaves enough V steps for both pieces.')
            add(f'Mirrors · {w} / {v}',(w,[i]+[0]*(m-1)),(v,[j]+[0]*(m-1)),note)
    return result


def chapter_excerpt(book, key):
    body = book.split('<article id="'+key+'">')[1].split('</article>')[0]
    body = body.split('<div class="related">')[0]
    body = re.sub(r'<a href="#[^"]+">(.*?)</a>',r'\1',body)
    body = body[body.index('<h3>'):]
    body = re.sub(r'<p class="formal">.*?</p>', '', body)
    body = re.sub(r'<p class="inputs">.*?</p>', '', body)
    body = body.replace('<h3>','<h2>').replace('</h3>','</h2>')
    return f'<article id="{key}"><a class="eyebrow" href="#top">↑ Two rays &nbsp; / &nbsp; {key}</a>'+body+'</article>'


def build(path):
    book=render()
    cases={k:examples(k) for k in range(1,12)}
    excerpts=''.join(chapter_excerpt(book,key) for key in ('CH09.THM025','CH09.THM026'))
    evidence=''
    for p,label in [('Lean/Checked/MirrorLaps.lean','Lean 4.36 · Algebra and interval calculations'),
                    ('Certificates/ch09_mirror_laps.py','Python 3 · Finite integer checks')]:
        evidence+='<details><summary>'+label+'</summary><pre>'+html.escape((ROOT/p).read_text())+'</pre></details>'
    raw=Path(__file__).with_name('mirror_laps.html.in').read_text()
    out=raw.replace('@@DATA@@',json.dumps(cases,ensure_ascii=False,separators=(',',':'))).replace(
        '@@PROOFS@@',excerpts).replace('@@EVIDENCE@@',evidence)
    require(path.suffix=='.html' and ROOT not in path.parents,'Export outside the project')
    ids=re.findall(' id="([^"]+)"',out)
    require(len(ids)==len(set(ids)) and set(re.findall('href="#([^"]+)"',out))<=set(ids),'Local navigation')
    require(out.count('<math ')>150 and not re.search(r'(?:src|href)="(?!#)',out),'Offline math and links')
    path.write_text(out)
    print(path,len(out.encode()),sum(map(len,cases.values())),'examples')


if __name__=='__main__':
    build(Path(sys.argv[1]).resolve())
