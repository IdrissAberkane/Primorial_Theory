"""Reproduce the two placement plates using integer tick counts and linear interpolation."""
from fractions import Fraction as F
from hashlib import sha384
from math import isqrt, sqrt
from ch21_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, sand, blue,
                           pale, violet, rect, text, line, dot, center, right, require)
import ch04_geometry as g


def poly(points, color, width, dash=''):
    coords = ' '.join(f'{float(x):.3f},{y:.3f}' for x,y in points)
    style = f' stroke-dasharray="{dash}"' if dash else ''
    g.s.append(f'<polyline points="{coords}" fill="none" stroke="{color}" '
               f'stroke-width="{width}" stroke-linejoin="round"{style}/>')


p = 199
L = isqrt(p**3)
S = [q for q in range(3,p+1,2) if all(q%r for r in range(3,isqrt(q)+1,2))]
K = len(S)
require((K,L)==(45,2807))


def plot_shift(index):
    a = int.from_bytes(sha384(str(index).encode('ascii')).digest(), 'big')
    breaks = sorted({F(0),F(1)} | {F(u%q,q) for q in S for u in (a, a+L)})
    for t in breaks:
        h = 0
        for q in S:
            j,x = L%q, a%q
            length = min(max(0,t*q-x),j) + min(t*q,max(0,x+j-q))
            h += length-t*j
        if t in (0,1):
            require(h==0)
        yield t, h/(p*sqrt(K))


def placements():
    head(15, 'Five starts on the same clocks',
         '45 odd primes through 199   /   2,807 consecutive integers   /   Sector from zero to t',
         'Grid-centred excess interpolated along each tick and divided by p times the '
         'square root of the number of primes. Five placements differ within the turn '
         'and all return to zero. Dashed curves show one limiting standard deviation.')
    X = lambda t: 105+802*t
    Y = lambda v: 312-1150*v
    for v in (-0.1,-0.05,0,0.05,0.1):
        right(86,Y(v)+5,f'{v:g}'.replace('-', '−'),15,grey)
        line(X(0),Y(v),X(1),Y(v),grey if not v else rule,1.3 if not v else 1)
    for t in (0,0.25,0.5,0.75,1):
        line(X(t),Y(-0.11),X(t),Y(0.13),rule)
        center(X(t),462,f'{t:g}',16,navy,570)
    text(937,462,'t',17,navy,600)
    for sign in (-1,1):
        poly([(X(i/200),Y(sign*(i/200)*(1-i/200)/sqrt(18))) for i in range(201)],
             navy,1.9,'6 4')
    colors = (teal,blue,gold,violet,'#967009')
    for j,(index,col) in enumerate(zip((2,3,7,9,10),colors)):
        values = list(plot_shift(index))
        require(all(-0.11 < v < 0.13 for t,v in values))
        poly([(X(t),Y(v)) for t,v in values], col, 2.6)
        line(106+63*j,151,131+63*j,151,col,3)
        text(139+63*j,156,index,14,col,610)
    line(570,151,605,151,navy,2,'6 4')
    text(617,156,'One limiting standard deviation',15,navy,600)
    for t in (0,1):
        dot(X(t),Y(0),4,navy)
    finish('The solid lines show the interpolated excess in units of p√K. The dashed curves are ±t(1 − t)/√18.')


def stride():
    q = 31
    j = L%q
    h = pow(j,-1,q)
    require((j,h)==(17,11))
    head(16, 'Spreading the last seventeen visits',
         'Clock 31   /   2,807 observations at each stride   /   Starting tick zero',
         'Two progressions supply seventeen residual ticks each. Unit step one '
         'puts all seventeen in one arc. Step eleven distributes them so every '
         'arc of seventeen ticks receives either nine or ten visits.')
    x = 170
    w = 25
    for row,(d,col,bg) in enumerate(((1,gold,sand),(h,teal,mint))):
        y = 201+82*row
        text(42,y+6,f'Step {d}',19,col,680)
        selected = {i*d%q for i in range(j)}
        for r in range(q):
            rect(x+r*w,y-16,w-3,32,col if r in selected else bg,4)
            if r in selected:
                dot(x+r*w+11,y,3.8,paper)
            if not row and r%5==0:
                center(x+r*w+11,166,r,15,grey,600)
        runs = [sum((r+i)%q in selected for i in range(j)) for r in range(q)]
        require((min(runs),max(runs)) == ((3,17) if d==1 else (9,10)))
        if d==h:
            require(all(abs(q*sum((r+i)%q in selected for i in range(k))-k*j)<q
                        for r in range(q) for k in range(q+1)))
        center(x+(j*w-3)/2,y+39,f'{runs[0]} hits on ticks 0 through 16',16,col,600)
        line(x,y+21,x+j*w-3,y+21,col,2)
        line(x,y+17,x,y+21,col,2)
        line(x+j*w-3,y+17,x+j*w-3,y+21,col,2)
        low, high = min(runs), max(runs)
        rect(40+row*470,352,449,118,bg,9)
        text(60+row*470,384,'STEP '+str(d)+'   /   ALL 17-TICK SECTORS',14,col,700,sp=0.85)
        text(60+row*470,430,f'{low} to {high} hits',29,col,700)
        text(60+row*470,456,f'Largest excess    {(high*q-j*j)}/31',17,navy,550)
    finish('Since 17 × 11 = 6 × 31 + 1, step 11 keeps the error below one visit for every sector width.')


if __name__ == '__main__':
    placements()
    stride()
    verify()
