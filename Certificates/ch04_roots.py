"""Both signed launch families, exact phase transfer, and the dyadic bound."""
from collections import Counter
from fractions import Fraction as F
from html import escape
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Figures/Original/CH04-19.svg'

def depth(x):
    assert x
    j=0
    while x%3==0:
        x//=3
        j+=1
    return j

def launch(r,t):
    return ((3*r+1)*4**t-1)//3

def comb(r,T):
    x=r
    for t in range(1,T+1):
        x=4*x+1
        b=(0,4,2)[x%3]
        y=x
        ys=[]
        while b*y%3==1:
            y=(b*y-1)//3
            ys.append(y)
        yield ('AC'[(b==4)] if b else '',ys)

def phase_map(q):
    d={}
    y=1
    for p in range(q):
        d[y]=p
        y=(4*y+1)%q
    assert y==1 and len(d)==q
    return d

def samples(k):
    q=3**k
    pm=phase_map(q)
    result=[]
    for r in (1,-1):
        launches=list(comb(r,q))
        roots=[r]+[y for _,ys in launches for y in ys]
        assert len(roots)==len(set(roots))==q
        counts=Counter(pm[y%q] for y in roots)
        for j in range(1,k+1):
            h=3**j
            for letter in 'AC':
                t0={(1,'A'):(h-1)//2,(-1,'C'):(h+1)//2}.get((r,letter),h)
                hits=[(i,ys[j-1]) for i,(l,ys) in enumerate(launches,1) if letter==l and len(ys)>=j]
                assert [i for i,y in hits]==list(range(t0,q+1,h))
                assert sorted(y%(q//h) for i,y in hits)==list(range(q//h))
        for d in range(1,k+1):
            m=3**d
            hist=Counter(y%m for y in roots)
            assert all(hist[v]>=q//m-1 for v in range(m))
            assert sum(abs(hist[v]-q//m) for v in range(m))<=2*(m-1)
        b=q//3
        u=r if k%2==0 else 0
        assert [sum(y%3==v for y in roots) for v in range(3)]==[b-u,b+u,b]
        result.append((launches,counts))
    return result

def verify():
    pos,neg=list(comb(1,729)),list(comb(-1,729))
    diff=0
    for i,((a,u),(b,v)) in enumerate(zip(pos,neg)):
        t=i+1
        diff+=len(u)-len(v)
        assert diff==depth(2*t+1)
        if a=='A' and t<len(pos):
            c,w=neg[t]
            assert c=='C' and len(w)==len(u)
            for j,(x,y) in enumerate(zip(u,w),1):
                assert y-1==-2**(j+1)*(x+1)
        if a=='C':
            assert b=='A' and len(u)==len(v)
            for j,(x,y) in enumerate(zip(u,v),1):
                assert x-1==-2**(j+1)*(y+1)
    for k in range(1,8):
        records=samples(k)
        if k==3:
            assert [len(d) for ls,d in records]==[22,18]
    for k in range(1,7):
        q=3**k
        pm,fine=phase_map(q),phase_map(3*q)
        for sign in (-1,1):
            old={(i,a,j) for i,(a,ys) in enumerate(comb(sign,q),1) for j in range(1,len(ys)+1)}
            new={(i,a,j):y for i,(a,ys) in enumerate(comb(sign,3*q),1) for j,y in enumerate(ys,1)}
            moved={(t+q*l,a,j) for t,a,j in old for l in range(3)}
            assert moved<=new.keys() and len(new.keys()-moved)==2
            assert all(j==k+1 for t,a,j in new.keys()-moved)
            for y in [sign,*new.values()]:
                t=pm[y%q]
                assert t+q*(((y-launch(1,t))//q)%3)==fine[y%(3*q)]
    cases=[(1,2,1),(15,4,1),(22,2,2)]
    ends=[]
    for t,b,j in cases:
        x=launch(1,t)
        for _ in range(j):
            assert b*x%3==1
            x=(b*x-1)//3
        ends.append(x)
    assert [x%81 for x in ends]==[3,3,57]
    assert [phase_map(27)[x%27] for x in ends]==[11]*3
    assert [phase_map(27)[((16*x+3)//3)%27] for x in ends]==[4,4,22]
    for q in (3,9,27):
        for r in (1,-1):
            p=phase_map(q)
            starts=[p[r%q]]+[p[y%q] for _,ys in comb(r,27) for y in ys]
            weights=[[((i+1)*(s+2)+s*s)%7 for s in range(q)] for i in range(len(starts))]
            hist=[sum(w[(u-a)%q] for w,a in zip(weights,starts)) for u in range(q)]
            transfer=sum(v[s]*w[(s+a-b)%q] for v,a in zip(weights,starts) for w,b in zip(weights,starts) for s in range(q))
            assert transfer==sum(c*c for c in hist)
    assert (1+F(1,8))/(1-F(1,4))==F(3,2)
    assert 1+F(1,4)+F(1,16)+2*F(4,64)==F(23,16)<F(3,2)
    assert (4*(-5)-1)//3==-7 and (2*(-7)-1)//3==-5

def plate():
    bg,navy,grey,rule='#FCFCF8','#122F46','#516779','#C9D7DA'
    blue,teal,orange='#155F9F','#00735F','#A54623'
    mint,pale,sand='#DDF2E9','#E2EEF9','#FBE5D9'
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="864" viewBox="0 0 1360 864" role="img" aria-labelledby="root-title root-desc">',
       '<title id="root-title">First 27 launches from 1 and minus 1</title>',
       '<desc id="root-desc">The two roots each give 26 pure outputs. Adding the root, both have nine per class modulo three. They occupy 22 and 18 phases modulo 27. The negative root has permanently lower dyadic address mass.</desc>',
       '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def box(x,y,w,h,c,r=0):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
    def lab(x,y,v,size=18,c=navy,b=500,side='middle'):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{side}" fill="{c}" font-weight="{b}" font-size="{size}">{escape(str(v))}</text>')
    def left(x,y,v,size=18,c=navy,b=500):lab(x,y,v,size,c,b,'start')
    box(0,0,1360,864,bg)
    left(40,38,'PRIMORIAL THEORY     /     BOOK II',16,teal,700)
    lab(1320,38,'CHAPTER 04     ·     FIG. 4.19',16,grey,600,'end')
    left(38,89,'The first 27 launches from 1 and −1',43,navy,700)
    left(40,125,'Each pure run contributes all its prefixes. A blank cell means that neither A nor C is legal.',22,grey)
    box(40,148,1280,2,rule)
    data=samples(3)
    left(40,185,'Launch',18,grey,600)
    for t in range(1,28):lab(129+44*(t-1),185,t,18,grey)
    for i,(launches,counts) in enumerate(data):
        y=200+52*i
        left(45,y+29,['+1','−1'][i],24,navy,700)
        for j,(a,w) in enumerate(launches):
            x=129+44*j
            box(x-20,y,40,43,pale if a=='A' else mint if a=='C' else '#EEF1F2',5)
            if a:lab(x,y+29,a+['','','²','³'][len(w)],22,blue if a=='A' else teal,700)
    left(40,331,'The blue A runs from 1 reappear one launch later as green C runs from −1. Both rows give 26 outputs.',21,navy,500)
    box(40,354,1280,2,rule)
    left(40,396,'Starting phases, including each reference root',28,navy,700)
    left(40,429,'Each square counts one ray. The three groups collect ticks with the same residue modulo 3.',20,grey)
    for i,(_,counts) in enumerate(data):
        y=505+88*i
        left(45,y-12,['+1','−1'][i],24,navy,700)
        for j in range(27):
            x=127+37*j+15*(j//9)
            p=(j%9)*3+j//9
            box(x-15,y-4,30,4,rule)
            for h in range(counts[p]):box(x-15,y-16*(h+1),30,13,[blue,teal,orange][j//9],2)
            if i==1:lab(x,y+23,p,16,grey,500)
        left(1165,y-13,str(len(counts))+' of 27 ticks',20,navy,700)
    left(40,616,'Tick',16,grey)
    left(40,656,'Each root has 9 rays in each group. The stacks differ at the finer resolution of 27 ticks.',20,navy,500)
    box(40,680,1280,2,rule)
    left(40,722,'Dyadic address mass over all depths',27,navy,700)
    left(40,754,'Weights halve for A and fall to a quarter for C or V. The root has weight 1.',19,grey)
    for i,(label,n,c,tag) in enumerate([('+1',24,teal,'≥ 24/16   ·   two rays alone'),('−1',23,orange,'≤ 23/16   ·   entire tree')]):
        y=776+36*i
        left(45,y+18,label,20,navy,700)
        for j in range(24):box(112+j*35,y,32,21,c if j<n else sand,2)
        left(982,y+18,tag,20,c,700)
    return '\n'.join(s+['</g></svg>',''])

if __name__=='__main__':
    verify()
    svg=plate()
    if '--write' in sys.argv:
        OUT.write_text(svg,encoding='utf-8')
    assert OUT.read_text(encoding='utf-8')==svg
    print('PASS | Two signed families, 729 partial boundaries, 7 precision levels, transfer, dyadic bounds and Figure 4.19')
