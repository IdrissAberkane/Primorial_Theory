"""Finite checks for the action of the translated twin wheel."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod
from pathlib import Path
import sys


def pass_at(x,t,q):
    return (x-t)%q not in (1,q-1)


def check_group():
    # Build the pair kernel twice, from actual masks and from local intersections.
    for q in (5,7):
        good={(a,b) for a,b in permutations(range(q),2) if (a-b)%q in (2,q-2)}
        count=sum(all((p[a],p[b]) in good for a,b in good)
                  for p in permutations(range(q)))
        assert count==2*q
    M=210
    masks={t:frozenset((t+x)%M for x in range(M) if gcd(x*x-1,M)==1) for t in range(M)}
    assert len(set(masks.values()))==M
    counts=Counter(pair for mask in masks.values() for pair in product(mask,repeat=2))
    for x,y in product(range(M),repeat=2):
        expected=0 if (x-y)%6 else prod(q-len({(v+s)%q for v in (x,y) for s in (-1,1)}) for q in (5,7))
        assert counts[x,y]==expected
        assert (counts[x,y]==12)==(x%30==y%30 and (x-y)%7 in (2,5))
    # Fix the active mask. Test its four possible sign choices on the marked window.
    signs=[a for a in range(35) if a*a%35==1]
    J=set(range(2,9))
    assert len(signs)==4 and [a for a in signs if {a*j%35 for j in J}==J]==[1]


def frequencies(S,q):
    h=Counter(x%q for x in S)
    b=[sum(not pass_at(x,t,q) for x in S) for t in range(q)]
    assert sum(b)==2*len(S)
    for r in range(q):
        assert b[r]==h[(r+1)%q]+h[(r-1)%q]
        assert 2*h[r]==sum((-1)**j*b[(r+1+2*j)%q] for j in range(q))
    var=sum(abs(b[(r+2)%q]-b[r]) for r in range(q))
    assert 2*abs(q*b[0]-2*len(S))<=(q-1)*var
    return sum(sorted(h.values(),reverse=True)[:2]),max(b),b[0]


def verify17():
    E=[x for x in range(19,289) if gcd(x*x-1,30)==1]
    Q=[7,11,13,17]
    a=[frequencies(E,q) for q in Q]
    assert len(E)==27 and a==[(9,9,8),(6,6,4),(6,5,3),(6,4,3)]
    def survivors(ts):
        return [x for x in E if all(pass_at(x,t,q) for q,t in zip(Q,ts))]
    def bound(ts,mode):
        S=survivors(ts)
        return len(S)-sum(frequencies(S,q)[mode] for q in Q[len(ts):])
    assert [bound([t],1) for t in range(7)]==[7,6,6,5,8,6,7]
    assert [bound([0]*j,2) for j in range(5)]==[9,14,14,15,15]
    ratios=[]
    for size in range(1,5):
        for R in combinations(Q,size):
            S=[x for x in E if all(pass_at(x,0,q) for q in set(Q)-set(R))]
            ratios.append(min(F(q*frequencies(S,q)[2],2*len(S)) for q in R))
    assert ratios==[F(w) for w in "14/19 11/17 13/32 0 3/4 13/21 17/40 13/36 0 1/2 13/24 17/24 17/23 17/38 13/18".split()]
    assert max(ratios)==F(3,4)
    S=E
    for q,r in zip((13,17,11,7),(F(13,18),F(17,24),F(3,4),F(14,19))):
        assert F(q*frequencies(S,q)[2],2*len(S))==r
        S=[x for x in S if pass_at(x,0,q)]
    assert 27*prod(1-2*max(ratios)/q for q in Q)==F(365769,24752)>14
    actual=survivors([0]*4)
    assert actual==[x for x in range(19,289)
                    if all(n%d for n in (x-1,x+1) for d in range(2,18))]
    assert len(actual)==15
    census=Counter(len(survivors(ts)) for ts in product(*(range(q) for q in Q)))
    assert min(census)==7 and census[7]==8 and sum(census.values())==17017
    return census


def extremal():
    # All 2^15 subsets of one active component. Use exact integer comparisons.
    Q=(5,7,11)
    faces=[frozenset(s) for i in range(4) for s in combinations(Q,i)]
    V={R:prod(F(q-2,q) for q in R) for R in faces}
    # The all-fail experiment discards the sites that pass every clock.
    X=[x for x in range(6,250,6) if any(not pass_at(x,0,q) for q in Q)][:15]
    assert len(X)==15
    def bits(S):
        return sum(1<<j for j,x in enumerate(X) if all(pass_at(x,0,q) for q in S))
    masks={R:bits(set(Q)-R) for R in faces}
    for a in (2,3):
        weights={R:int((385*V[R])**a) for R in faces}
        for e in range(1,1<<len(X)):
            n={R:(e&masks[R]).bit_count() for R in faces}
            R=max(faces,key=lambda T:n[T]*weights[T])
            assert R and n[R]>0 and n[frozenset()]==0
            for T in faces:
                if T<=R:
                    assert n[R-T]*weights[R-T]<=n[R]*weights[R]
    # Check all extremal witnesses with the whole population on three clocks.
    for a in (2,3):
        score={R:masks[R].bit_count()*V[R]**a for R in faces}
        for R in (R for R in faces if score[R]==max(score.values())):
            S=[x for i,x in enumerate(X) if masks[R]&(1<<i)]
            for k in range(1,5):
                lhs=sum(sum(pass_at(x,0,q) for q in R)**k for x in S)
                rhs=len(S)*sum(V[frozenset(word)]**a for word in product(R,repeat=k))
                assert lhs<=rhs


def diagram():
    rows=[('Any two bins',0,0),('Keep the spacing',3,9),('Read seven first',5,14),('Complete count',7,15)]
    lines=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 370" role="img" aria-labelledby="title description">',
           '<title id="title">The Legendre interval at seventeen</title>',
           '<desc id="description">Guaranteed survivors rise from zero to three to five. Across all completions the minimum is seven. The actual count is fifteen.</desc>',
           '<rect width="640" height="370" fill="#faf7ef" rx="8"/>',
           '<g font-family="Helvetica,Arial,sans-serif" fill="#183840">']
    def label(x,y,t,z=22,color='#183840',bold=False):
        lines.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" font-size="{z}" font-weight="{700 if bold else 400}">{t}</text>')
    label(320,39,'Of the 27 centres left by five',27,bold=True)
    label(325,82,'All phases',21,'#096352',True)
    label(515,82,'Physical',21,'#873628',True)
    for j,(row,l,r) in enumerate(rows):
        y=119+58*j
        label(115,y+8,row,21)
        for x,n,color in [(325,l,'#096352'),(515,r,'#873628')]:
            if j==0 and x==515:
                label(x,y+7,'—')
                continue
            label(x,y+1,n,23,color,True)
            lines.append(f'<path d="M{x-75} {y+16}h150" stroke="#deded7" stroke-width="8"/>')
            lines.append(f'<path d="M{x-75} {y+16}h{10*n}" stroke="{color}" stroke-width="8"/>')
    label(320,347,'Last row shows the minimum and the actual count.',20)
    return '\n'.join(lines+['</g></svg>',''])


if __name__=='__main__':
    check_group()
    print(verify17())
    extremal()
    fig=Path(__file__).resolve().parents[1]/'Figures'/'exchange.svg'
    if sys.argv[1:]==['--write']:
        fig.write_text(diagram())
    assert fig.read_text()==diagram()
    print('PASS pair action, rigidity, inversion, 17,017 continuations, extremal subsets and moments.')
