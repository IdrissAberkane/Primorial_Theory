"""FINOGA on exact start labels. Reproduce the 512 widths and their illustration."""
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate
from math import gcd
from pathlib import Path
import sys


def laws(W):
    """Grow both windows by a vote. Check the histogram by cyclic prefix counts."""
    phi=sum(gcd(i,W)==1 for i in range(W))
    units=[int(gcd(i,W)==1) for i in range(W+512)]
    sums=[0,*accumulate(units)]
    old=Counter({0:W})
    result=[]
    for m in range(512):
        new=Counter(sums[j+m+1]-sums[j] for j in range(W))
        c=old+new
        S=(2*m+1)*phi
        assert sum(c.values())==2*W and sum(i*a for i,a in c.items())==S
        D=max(new)-min(old)
        assert D==max(c)-min(c)
        excess=sum(x*y*(i-j) for i,x in c.items() for j,y in c.items() if i>j)
        assert excess*4<=D*(2*W)**2
        swap=Q(excess,2*W*S)
        for i in c:
            assert max(Q(i-j,2*W*S) for j in c)<=Q(D,2*W*S)
        result.append((D,swap,c))
        old=new
    return result


def figure(widths):
    ink,green,rust,grey='#12394a','#096c62','#aa421d','#436172'
    assert widths[14]==5 and max(widths)<=13
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="574" viewBox="0 0 940 574" role="img" aria-labelledby="tit des">',
           '<title id="tit">A half step and a five-vote difference</title>',
           '<desc id="des">On the wheel through thirteen, no integer from 2 to 15 is a unit. The fifteen integers from 17 through 31 contain five units. Below are all 512 widths and their common upper bound of thirteen.</desc>',
           '<rect width="940" height="574" rx="18" fill="#f3f6f1"/>',
           '<g font-family="Helvetica Neue,Arial,sans-serif">']
    def text(x,y,label,size=18,weight=450,colour=ink,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{colour}">{label}</text>')
    text(32,43,'One wheel, two windows of length 14½',29,700)
    text(32,77,'Keep integers coprime to 30,030. Only the coloured squares give a vote.',20,450,grey)
    for first,n,y,title in [(2,14,109,'1¼ to 15¾'),(17,15,175,'16¾ to 31¼')]:
        text(32,y+30,title,19,600)
        votes=0
        for i in range(n):
            x=165+42*i
            v=first+i
            active=gcd(v,30030)==1
            votes+=active
            c=green if active else '#e0e8e7'
            parts.append(f'<rect x="{x}" y="{y}" width="38" height="45" rx="6" fill="{c}"/>')
            text(x+19,y+30,v,19,600,'white' if active else grey,'middle')
        assert votes==(5 if n==15 else 0)
        text(820,y+30,f'{votes} votes',21,650,green if votes else rust)
    text(32,274,'The largest difference allowed at each length',24,700)
    text(32,306,'For each m, compare the fullest m + 1 positions with the emptiest m positions.',19,450,grey)
    for v in [0,5,10,13]:
        y=505-12*v
        colour=rust if v==13 else '#abc3bc'
        parts.append(f'<path d="M66 {y}h838" stroke="{colour}" stroke-dasharray="4 4"/>')
        text(50,y+5,v,16,600,rust if v==13 else grey,'end')
    for m,d in enumerate(widths):
        x=68+1.63*m
        parts.append(f'<path d="M{x:.2f} 505v{-12*d}" stroke="{green}" stroke-width="1.38"/>')
    for m in [0,128,256,384,511]:
        text(round(68+1.63*m),532,m,16,500,grey,'middle')
    text(486,559,'Integer part m of the window length',17,550,ink,'middle')
    parts.append('<circle cx="90.82" cy="445" r="5.5" stroke="white" stroke-width="2" fill="#aa421d"/>')
    parts.append('<path d="M91 438V380h19" fill="none" stroke="#aa421d" stroke-width="2"/>')
    text(118,386,'5 at m = 14',16,650,rust)
    text(901,340,'Uniform bound of 13',16,650,rust,'end')
    parts.append('</g></svg>')
    return '\n'.join(parts)+'\n'


if __name__=='__main__':
    small,large=laws(210),laws(30030)
    assert small[14][:2]==(3,Q(4133,32480))
    assert large[14][:2]==(5,Q(286880819,1672070400))
    assert large[14][2]==dict(enumerate((122,3714,18675,25468,10833,1248)))
    widths=[d for d,_,_ in large]
    assert sum(widths)==4528 and sum((i+1)*d for i,d in enumerate(widths))==1222432
    svg=figure(widths)
    target=Path(__file__).resolve().parents[1]/'Figures'/'widths.svg'
    if '--write' in sys.argv:
        target.write_text(svg)
    assert svg==target.read_text()
    print('PASS | 1024 adjacent lengths and exact swap laws, 512 plotted widths, 2 extreme windows.')
