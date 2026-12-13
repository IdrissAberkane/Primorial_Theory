"""One plate for the exact row gain and both Legendre profiles."""
from itertools import accumulate
from math import sqrt
from ch04_geometry import center, text, line, dot, navy, teal, grey, gold, blue, require
from ch23_plate import head, finish, verify

def fixed(c):
    return c/4 if c <= 2 else 1-1/c

def moving(c):
    x = sqrt(1+(c/4)**2)-c/4
    return 1-1.5*(x-x**3/3-c*x**2/4)

head(19, 'How many changes of sign can the player afford?',
     'One row is read in prime order. Each column of a Legendre window is read in integer order.',
     'The row at 1000 has best gains 1, 7 and 9 with one, two and three blocks. '
     'The limiting gains per cell at two blocks per cutoff unit are 0.500 fixed and 0.477 moving.')
text(40, 165, 'Cumulative spin at n = 1000', 20, navy, 700)
text(536, 165, 'Limiting gain per cell', 20, navy, 700)
line(493, 154, 493, 476)
primes = [3,5,7,11,13,17,19,23,29,31]
s = [0 if 1000%q == 0 else (1 if 2000% (2*q)<q else -1) for q in primes]
prefix = [0]+list(accumulate(s))
require(prefix == [0,1,1,0,-1,-2,-3,-4,-3,-2,-1])
def X(i): return 76 + 37*i
def Y(t): return 239 - 38*t
for t in range(-4,2):
    text(63,Y(t)+6,str(t).replace('-', '−'),16,grey,500,'end')
    line(X(0),Y(t),X(10),Y(t),grey if t==0 else '#CCD9DB')
for i,q in enumerate(primes):
    color = gold if 2 <= i <= 6 else teal
    line(X(i),Y(prefix[i]),X(i+1),Y(prefix[i+1]),color,4)
    center(X(i+1),422,q,15,grey)
for i,t in enumerate(prefix):
    dot(X(i),Y(t),4,navy)
center(77,422,'start',15,grey)
text(40,465,'Best gain',17,navy,600)
for x,v in [(154,'1 block  ·  1'),(256,'2 blocks  ·  7'),(373,'3 blocks  ·  9')]:
    text(x,465,v,15,teal,600)

def U(c): return round(588+45*c,2)
def V(v): return round(391-190*v,2)
for t in [0,.25,.5,.75,1]:
    text(575,V(t)+6,f'{t:g}',16,grey,500,'end')
    line(U(0),V(t),U(8),V(t))
for c in [0,2,4,6,8]:
    line(U(c),V(0),U(c),V(1))
    center(U(c),416,c,15,grey)
center(768,441,'Block budget divided by cutoff p',16,navy)
for f, color, x, label in [(fixed,blue,543,'Fixed'), (moving,gold,720,'Moving')]:
    for k in range(80):
        a,b = k/10,(k+1)/10
        line(U(a),V(f(a)),U(b),V(f(b)),color,3.8)
    dot(U(2),V(f(2)),4,color)
    line(x,469,x+24,469,color,4)
    text(x+33,475,label,17,color,650)
require(abs(moving(2)-0.47745751406)<1e-10)
finish('A whole clock balances exactly. Every change of stake can introduce a new boundary.')
verify()
