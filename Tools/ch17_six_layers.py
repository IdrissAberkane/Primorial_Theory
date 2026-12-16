"""Figure 17.14a. Count every legal schedule from 5 by first move."""
from functools import lru_cache
from itertools import product
import sys
import ch17_plate as plate
from ch04_geometry import ROOT, navy, teal, grey, gold, blue, mint, sand, pale, center, text, line, rect
sys.path.insert(0,str(ROOT/'Certificates'))
from ch17_regression import schedules


@lru_cache(None)
def counts(k, v, x):
    # With k divisions remaining, one more trit per division suffices.
    modulus = 3**(k+1)
    if k==v==0:
        return tuple(int(i==x%3) for i in range(3))
    out = counts(k,v-1,(4*x+1)%modulus) if v else (0,0,0)
    if not k or x%3==0:
        return out
    y = ((2 if x%3==2 else 4)*x-1)//3
    return tuple(i+j for i,j in zip(out,counts(k-1,v,y%(modulus//3))))


def plot():
    rows=[counts(3,v,5) for v in range(75,83)]
    patterns=[schedules(5,w,3,82,False) for w in product((2,4),repeat=3)]
    for v,row in enumerate(rows,75):
        assert tuple(map(sum,zip(*(a[v] for a in patterns))))==row
        if 76<=v<=81:
            assert all(min(a[v])==max(a[v])>0 for a in patterns)
    assert rows[0]==(7510,7509,7509) and rows[-1]==(9750,9750,9751)
    assert [r[0] for r in rows[1:-1]]==[7806,8110,8422,8742,9070,9406]
    plate.head('14a','Six consecutive layers in exact balance',
               'Three X letters after the initial V from 1. Each column counts the endpoints at one free V budget.',
               'For budgets 76 through 81 all three residue counts agree. At 75 residue zero has one extra endpoint. '
               'At 82 residue two has one extra endpoint.')
    def pos(j):
        return 176+104*j
    x1,x2=pos(1)-46,pos(6)+46
    line(x1,185,x2,185,teal,2)
    for x in (x1,x2):
        line(x,185,x,193,teal,2)
    center((x1+x2)//2,171,'Each of the eight X patterns balances separately',18,teal,650)
    text(40,222,'Free V',17,navy,650)
    for i in range(3):
        text(40,276+52*i,'Residue '+str(i),16,grey,550)
    text(40,457,'Total',17,navy,650)
    for j,row in enumerate(rows):
        x=pos(j)
        equal=min(row)==max(row)
        center(x,222,75+j,21,teal if equal else navy,700)
        for i,n in enumerate(row):
            y=269+52*i
            fg,bg=(teal,mint) if equal else ((gold,sand) if n>min(row) else (blue,pale))
            rect(x-46,y-23,92,46,bg,5)
            center(x,y+7,f'{n:,}',19,fg,650)
        center(x,457,f'{sum(row):,}',17,navy,650)
    line(40,418,960,418)
    plate.finish('Orange marks the single extra endpoint on each side. Total V count includes one more for the first move.')
    plate.verify()


if __name__ == '__main__':
    plot()
    print('PASS | Figure 17.14a. Eight layers by first move and by all eight ordered X patterns.')
