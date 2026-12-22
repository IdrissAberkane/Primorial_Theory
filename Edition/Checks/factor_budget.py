"""Recreate the fourth-draw figure and check the marked experiment.
Run with --write to replace the SVG. Normal checks are read only.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import sys

from factor_extension import physical, mark
from factor_payoff import construction


def figure():
    ink, muted, teal, pale, coral = '#12394a', '#405f6c', '#07685b', '#e3eceb', '#a34320'
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="524" viewBox="0 0 940 524" role="img" aria-labelledby="tit des">',
           '<title id="tit">Can the three factors of 385 be the first three of a longer list?</title>',
           '<desc id="des">Dropping one of the two fives keeps all three primes. Six of twenty-seven independent words also contain all three. Dark green cells pass.</desc>',
           '<rect width="940" height="524" rx="18" fill="#f3f6f1"/>',
           '<g font-family="Helvetica Neue,Arial,sans-serif">']
    def text(x,y,value,size=20,color=ink,weight=550,align='start'):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}">{value}</text>')
    def box(x,y,w,h,fill):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}"/>')
    text(32,46,'Three different factors of 385',32,ink,700)
    text(32,80,'How often can a longer exchangeable list start with 5, 7 and 11 in any order?',22,muted)
    for x in (24,470):
        box(x,104,436 if x==24 else 446,392,'#fff')
    text(48,146,'Four shuffled slips',25,ink,700)
    text(48,177,'Omit one position. Read the other three.',19,muted)
    slips=(5,5,7,11)
    successes=0
    for i in range(4):
        y=207+54*i
        row=slips[:i]+slips[i+1:]
        ok=len(set(row))==3
        successes+=ok
        for j,q in enumerate(slips):
            x=48+63*j
            box(x,y,54,43,pale if j==i or not ok else teal)
            text(x+27,y+30,q,24,'#fff' if ok and j!=i else muted,650,'middle')
            if i==j:
                out.append(f'<path d="M{x+8} {y+36}l38 -29" stroke="{coral}" stroke-width="3"/>')
        text(310,y+29,'All three' if ok else 'Repeat',21,teal if ok else coral,650)
    assert successes==2
    text(48,464,'2 of 4 omissions work',26,teal,700)
    text(494,146,'Independent draws',25,ink,700)
    text(494,177,'Each prime has probability one third.',19,muted)
    primes=(5,7,11)
    for i,q in enumerate(primes):
        x=494+137*i
        text(x+60,220,f'First {q}',19,ink,600,'middle')
        for r,(a,b) in enumerate(product(primes,repeat=2)):
            good=len({q,a,b})==3
            xx,yy=x+(r%3)*41,236+(r//3)*41
            box(xx,yy,37,37,teal if good else pale)
            text(xx+18.5,yy+26,'✓' if good else '·',23,'#fff' if good else muted,700,'middle')
    assert sum(len(set(row))==3 for row in product(primes,repeat=3))==6
    text(494,386,'Rows give the second prime, columns',19,muted)
    text(494,410,'the third. Both run in order 5, 7, 11.',19,muted)
    text(494,464,'6 of 27 words work',26,teal,700)
    return '\n'.join(out+['</g>','</svg>',''])


def experiment():
    single,triple=physical()
    big=[(a,) for a,b in single]+list(triple)+[()]*187
    small=[(5,), (5,7,11), (13,)]
    total=0
    for pop in [small,small+[()],big]:
        names=sorted({q for row in pop for q in row})
        remove=[s for k in range(3 if pop==big else len(names)+1) for s in combinations(names,k)]
        if pop==big:
            remove.append(names)
        for history in remove:
            kept=[row for row in pop if set(row).isdisjoint(history)]
            N,A=len(kept),sum(map(len,kept))
            marks=Counter()
            for row in kept:
                if row:
                    tag=None
                    if len(row)==3 and row in triple:
                        k,j,default=mark(row)
                        if not default:
                            tag=(k,j)
                    marks[tag,len(row)]+=1
            by_class=[(marks[tag,1],marks[tag,3]) for tag in {tag for tag,d in marks}]
            assert sum(s+3*t for s,t in by_class)==A
            for n in (4,5,6,7,11,60,None):
                price=construction(n)[1] if n else Fraction(4)
                mass=sum((s+3*t)*Fraction(3*t,s+3*t)*price for s,t in by_class)
                assert 3*(N-A)+2*mass/price==3*pop.count(())==sum((len(r)-1)*(len(r)-3) for r in kept)
                total+=1
    print('PASS | 4 omissions, 27 words,',total,'marked prices after strikes')


if __name__=='__main__':
    experiment()
    path=Path(__file__).resolve().parents[1]/'Figures'/'factors.svg'
    if sys.argv[1:]==['--write']:
        path.write_text(figure())
    assert path.read_text()==figure()
