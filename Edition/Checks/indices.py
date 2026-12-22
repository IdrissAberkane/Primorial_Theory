"""Actual divisor decisions and the full and projected columns on the 173 clock."""
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import sys


def fibonacci(n):
    a,b=0,1
    for _ in range(n):
        a,b=b,a+b
    return a


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def decisions():
    for family,p,expected in [('M',11,[23]),('M',13,[53,79]),('F',17,[]),('F',19,[37])]:
        N=2**p-1 if family=='M' else fibonacci(p)
        signs={1} if family=='M' else {1,2*p-1}
        qs=[q for q in range(2,isqrt(N)+1) if prime(q) and q%(2*p) in signs]
        assert qs==expected
        assert prime(N)==(p in (13,17))==all(N%q for q in qs)
        assert [(-N*pow(2*p,-1,q))%q for q in qs]==([5,4] if p==13 else [0]*len(qs))
    for p,r in [(29,[44,127,160]),(43,[8,66,168])]:
        assert [-fibonacci(p)*pow(2*p,-1,q)%q for q in (59,173,257)]==r


def masks(mode):
    # For equal rates use two independent Bernoulli(1/59) private tests.
    n=59-(mode=='off')
    m=59 if mode=='equal' else 257-(mode=='off')
    first=66 if mode=='same' else 127
    columns=list(range(173))
    hits=[]
    for a,b in product([False,True],repeat=2):
        multiplicity=(1 if a else n-1)*(1 if b else m-1)
        V={t for t in columns if (a and b) or (a and t==66) or (b and t==first)}
        both={t for t in columns if (a or t==first) and (b or t==66)}
        assert V<=both
        hits.append((multiplicity,V,both))
    D=sum(u*len(V) for u,V,_ in hits)
    extra=sum(u*len(both-V) for u,V,both in hits)
    assert D==173+m-1+n-1
    assert D*173+(n-1)*(m-1)==(173+n-1)*(173+m-1)
    assert extra==((n-1)*(m-1) if mode=='same' else 0)
    return hits,D,extra


def switch(data,s,t):
    hits,D,extra=data
    L=sum(w for w,V,_ in hits if s in V and t not in V)
    R=sum(w for w,V,_ in hits if t in V and s not in V)
    return D,extra,L,R,L+R,abs(L-R)


def illustration():
    hits,D,_=masks('basic')
    _,_,L,R,fine,coarse=switch(masks('basic'),66,127)
    ink='#123747'
    alt='#435d69'
    teal='#08695e'
    rust='#a53918'
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="552" viewBox="0 0 940 552" role="img" aria-labelledby="tit des">',
         '<title id="tit">What changes when the prime 173 enters?</title>',
         '<desc id="des">Two private hits pay both rows. One private hit leaves a choice of one special phase. With no private hit a matching is impossible.</desc>',
         '<g font-family="Arial, Helvetica, sans-serif">']
    def box(x,y,w,h,fill,r=8):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def label(x,y,t,size=21,fill=ink,weight=500,anchor='start'):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{t}</text>')
    box(0,0,940,552,'#f3f6f3',20)
    label(30,46,'What changes when 173 enters?',32,ink,700)
    label(30,82,'The new prime can pay one missing row. It cannot pay both.',23,alt)
    centers=[461,634,814]
    for x,s in zip([36,*centers],['Earlier hits','66','127','Other 171']):
        label(x,135,s,23,ink,700,'start' if x==36 else 'middle')
    for i,((n,V,_),name) in enumerate(zip([hits[2],hits[1],hits[3],hits[0]],['59 only','257 only','59 and 257','Neither'])):
        y=155+64*i
        label(36,y+34,name,22,ink,600)
        label(342,y+34,f'{n:,} ways' if n!=1 else '1 way',20,alt,500,'end')
        for x,t in zip(centers,[66,127,0]):
            good=t in V
            color=teal if i!=1 else rust
            box(x-80,y,160,50,color if good else '#e2e8e7')
            label(x,y+33,'Match' if good else '—',22,'white' if good else alt,700,'middle')
    box(25,423,890,110,'#fff')
    label(46,456,'Exchange 66 and 127',23,ink,700)
    label(46,494,f'{D} successes in all',22,alt)
    for x,head,value,col in [(496,'Keep earlier hits',f'{L} + {R} = {fine}',teal),(772,'Erase earlier hits',f'{L} − {R} = {coarse}',rust)]:
        label(x,460,head,21,alt,600,'middle')
        label(x,502,value,26,col,700,'middle')
    return '\n'.join(out+['</g>','</svg>',''])


def main():
    decisions()
    for mode in ('basic','off','same','equal'):
        data=masks(mode)
        cols=[tuple(s in V for _,V,_ in data[0]) for s in range(173)]
        mass=[sum(n for n,V,_ in data[0] if s in V) for s in range(173)]
        for s,t in combinations(range(173),2):
            D,extra,L,R,fine,coarse=switch(data,s,t)
            assert fine-coarse==2*min(L,R)
            assert fine<=D and coarse==abs(mass[s]-mass[t])
            assert (fine==0)==(cols[s]==cols[t])
        if '--report' in sys.argv:
            for s,t in product((66,127,0,1),repeat=2):
                print(mode,s,t,*switch(data,s,t))
    assert switch(masks('basic'),66,127)==(487,0,256,58,314,198)
    assert switch(masks('off'),66,127)==(485,0,255,57,312,198)
    assert switch(masks('equal'),66,127)==(289,0,58,58,116,0)
    assert prod((59,173,257))==2623199
    path=Path(__file__).resolve().parents[1]/'Figures'/'indices.svg'
    if '--write' in sys.argv:
        path.write_text(illustration())
    assert path.read_text()==illustration()
    print('PASS | 4 complete lists, both off-list phases, 4 models, 59512 phase exchanges and exact figure')


if __name__=='__main__':
    main()
