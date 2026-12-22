"""Reproduce the two readings of the twin wheel and the marked CRT figure."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import gcd
from pathlib import Path
import sys

def hit(u):
    return gcd(u*(u+2),210)==1

starts=range(210)
marks=[sum(map(hit,range(u,u+18))) for u in starts]
assert Counter(marks)=={0:24,1:102,2:84}
for j,c in [(2,0),(6,3),(12,8)]:
    assert sum(hit(u) and hit(u+j) for u in starts)==c
assert marks[72]==0 and marks[90]==2

def void(d,a):
    row=marks[a%d::d]
    n=len(row)
    p=F(sum(row),18*n)
    pp=F(sum(x*x for x in row),324*n)
    q=F(row.count(0),n)
    assert q==1-27*p+162*pp
    return q

# All congruence classes and every comparable pair of divisors, including singletons.
divisors=[d for d in range(1,211) if 210%d==0]
for d in divisors:
    for a in range(d):
        q=void(d,a)
        for e in divisors:
            if e%d==0:
                assert q==sum(void(e,b) for b in range(a,e,d))/(e//d)
assert void(1,0)==void(6,0)==F(4,35)
assert void(30,72)==F(1,7) and void(30,90)==0

def turns(p):
    m=len(p)
    last=p[0]
    for r in p[1:]+p[:1]:
        last+=(r-last)%m
    return (last-p[0])//m

for m in range(2,8):
    for p in permutations(range(m)):
        assert turns(p)==sum(p[i-1]>p[i] for i in range(m))

def diagram():
    ink,teal,red='#183840','#096352','#963629'
    lines=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 452" role="img" aria-labelledby="title desc">',
           '<title id="title">Which start can hide a void?</title>',
           '<desc id="desc">The common class modulo six has four voids among 35 starts. Modulo thirty the class of 72 has one void and the class of 90 has none.</desc>',
           '<rect width="640" height="452" rx="8" fill="#faf7ef"/>',
           '<g text-anchor="middle" font-family="Helvetica,Arial,sans-serif">']
    def label(x,y,t,z=22,col=ink,bold=0):
        lines.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{col}" font-weight="{700 if bold else 400}">{t}</text>')
    label(320,35,'Starts divisible by 6',26,ink,1)
    label(320,67,'4 empty windows among 35 starts')
    lines.append('<path d="M320 84v307" stroke="#b3bcb3" stroke-width="2" stroke-dasharray="4 7"/>')
    for x,a,focus in [(160,12,72),(480,0,90)]:
        label(x,113,f'{a} modulo 30',24,teal,1)
        label(x-76,147,'Start',21)
        label(x+39,147,'Marks in 18',21)
        for i,u in enumerate(range(a,210,30)):
            y=178+29*i
            n=marks[u]
            if u==focus:
                lines.append(f'<rect x="{x-123}" y="{y-22}" width="246" height="28" rx="4" fill="{"#f5ddd3" if not n else "#d7ebe5"}"/>')
            label(x-76,y,u,22,ink,u==focus)
            label(x-1,y,n,22,teal if n else red,1)
            if n==0:
                label(x+65,y,'empty',20,red,1)
            for k in range(n):
                lines.append(f'<circle cx="{x+44+25*k}" cy="{y-8}" r="8" fill="{teal}"/>')
        label(x,399,f'{sum(n==0 for n in marks[a::30])} of 7 empty',23,red if a else teal,1)
    label(320,434,'Two of the five classes modulo 30',20)
    return '\n'.join(lines+['</g></svg>',''])

fig=Path(__file__).resolve().parents[1]/'Figures'/'giants.svg'
if sys.argv[1:]==['--write']:
    fig.write_text(diagram())
assert fig.read_text()==diagram()
print('PASS twin pairs, two draws, congruence refinements, cyclic lifts through seven labels and chart.')
