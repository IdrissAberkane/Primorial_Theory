"""Recompute the first crossing tree and dyadic steering example for Chapter 11."""
from math import log2
from ch11_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, teal, gold, blue, rule, mint, pale,
                           sand, center, text, line, rect, right, require, dot, ring)

def step(x,letter):
    if letter=='V':
        return 4*x+1
    n=(2 if letter=='A' else 4)*x-1
    require(letter in 'AC' and n%3==0)
    return n//3

def first_crossings():
    Y=128
    nodes={}
    def grow(x,w):
        nodes[w]=3*x+1
        if nodes[w]<Y:
            for a in ('V','VC','VA')[x%3]:
                grow(step(x,a),w+a)
    grow(5,'')
    ends=sorted(z for z in nodes.values() if z>=Y)
    require(len(nodes)==len(set(nodes.values())) and len(ends)==10 and max(ends)<4*Y)
    head(15,'Ten first crossings from 5',
         'Each box gives Z = 3x + 1. Follow every legal branch and stop when Z first reaches 128 or more.',
         'The tree begins at Z = 16. The ten terminal coordinates are '+', '.join(map(str,ends))+
         '. Each is in the interval from 128 inclusive to 512 exclusive.')
    spine='AVCAAVACC'
    pos={spine[:i]:(70+95*i,279) for i in range(len(spine)+1)}
    for w in tuple(pos):
        x,y=pos[w]
        if w+'V' in nodes and w+'V' not in pos:
            pos[w+'V']=(x,225)
            if w+'VV' in nodes:
                pos[w+'VV']=(x,171)
    pos.update(AVCAAC=(545,338),AVCAACV=(640,338),AVCAACVV=(735,338),AVCAACVC=(735,390))
    require(pos.keys()==nodes.keys())
    for w,(x,y) in pos.items():
        if not w:continue
        X,Y0=pos[w[:-1]]
        col={'V':teal,'A':blue,'C':gold}[w[-1]]
        line(X,Y0,x,y,col,1.8)
        center((x+X)/2+(15 if x==X else 0),(y+Y0)/2+(5 if x==X else -7),w[-1],14,col,700)
    for w,(x,y) in pos.items():
        z=nodes[w]
        rect(x-26,y-15,52,30,teal if z>=Y else (navy if not w else pale),6)
        center(x,y+6,z,17,paper if z>=Y or not w else navy,700)
    text(138,167,'THE STOPPING RULE',13,teal,700,sp=1)
    text(138,192,'Blue boxes continue.',16,navy,500)
    text(41,346,'FIRST CROSSINGS  ·  SORTED BY Z',13,teal,700,sp=1)
    text(41,374,'Each green box contributes one point below.',16,grey)
    left,rightedge=56,945
    rect(left,435,rightedge-left,12,mint,5)
    line(left,441,rightedge,441,teal,1.5)
    for i,z in enumerate(ends):
        x=round(left+(z-Y)*(rightedge-left)/(3*Y),3)
        sign=(-1,1)[i%2]
        line(x,441,x,441+16*sign,teal,1.5)
        dot(x,441,5.3,teal)
        center(x,446+25*sign,z,15,teal,700)
    dot(left,441,5,navy)
    ring(rightedge,441,5,navy,2)
    center(left,471,'128',15,navy,700)
    center(rightedge,471,'512',15,navy,700)
    finish('The parent lies below 128. No move multiplies Z by more than four, so every crossing lies in [128, 512).')
    return ends

def steering(ends):
    H=2**67
    x=101
    Z=3*x+1
    q=3
    B=9*q+1
    require(Z in ends and H==128*2**(18*q+6))
    lam=log2(3/2)
    def excess(k,n):
        return n-k*lam-(67-log2(Z))
    candidates=[(k,n) for k in (2,3) for n in range(2*B,2*B+10)
                if .25<=excess(k,n)<1]
    require(candidates==[(3,61)])
    head(16,'One height window, three landing phases',
         'From x = 101 the target is H = 2⁶⁷. The grid shows nominal gain minus the required gain, in bits.',
         'The two grids for two and three horizontal moves interlace. The window from 0.25 inclusive to '
         '1 exclusive selects a nominal excess of 0.493 bit. Three arrangements of the same moves reach '
         'the three residues modulo 3 with final coordinates strictly between H and twice H.')
    def pix(t):return round(395+242*t,3)
    text(40,161,'EXCESS GAIN',13,teal,700,sp=1)
    center((pix(.25)+pix(1))/2,161,'[¼, 1) BIT',14,teal,700)
    rect(pix(.25),172,pix(1)-pix(.25),127,mint,3)
    line(pix(.25),172,pix(.25),299,teal,1.7)
    line(pix(1),172,pix(1),299,teal,1.7,'4 4')
    for t in range(-1,3):
        X=pix(t)
        if t!=1:line(X,172,X,299,rule,1.2,'3 4')
        center(X,320,str(t).replace('-','−'),15,grey,500)
    center(pix(.25),320,'¼',16,teal,700)
    line(128,291,945,291,grey,1.2)
    for k,y,col in ((2,194,blue),(3,245,gold)):
        text(41,y+6,f'k = {k}',18,col,700)
        line(128,y,945,y,col,1.2)
        for n in range(2*B,2*B+10):
            t=excess(k,n)
            X=pix(t)
            if not 128<X<945:continue
            line(X,y,X,291,col,1.3,'4 4')
            dot(X,y,6.3,col)
            dot(X,291,4.6,col)
            center(X,y-(16 if (k,n) in candidates else 11),f'{t:.3f}'.replace('-','−'),14,col,700)
            if (k,n) in candidates:
                ring(X,y,11,teal,2.4)
                dot(X,y,6.3,col)
    line(40,335,960,335)
    text(40,361,'THE SAME COUNTS  ·  k = 3,  v = 30,  c = 1',13,teal,700,sp=.7)
    right(960,362,'V² C Vᵇ A V⁽²⁸⁻ᵇ⁾ A',20,navy,600)
    for i,(b,col,bg) in enumerate(((13,teal,mint),(22,blue,pale),(4,gold,sand))):
        a=x
        word='V'*2+'C'+'V'*b+'A'+'V'*(28-b)+'A'
        for letter in word:a=step(a,letter)
        z=3*a+1
        require(a%3==i and H<z<2*H and 0<excess(3,61)-log2(z/H)<.25)
        left=40+311*i
        rect(left,380,298,100,bg,7)
        text(left+15,405,f'b = {b}',16,col,600)
        right(left+281,406,f'x mod 3 = {i}',18,col,700)
        center(left+149,437,f'Z / H = {z/H:.9f}',17,navy,600)
        center(left+149,462,f'Final x = {a}',14,grey,500)
    finish('The largest gap is log₂(3/2), less than ¾ bit. Changing the waits selects the phase while staying in (H, 2H).')

if __name__=='__main__':
    steering(first_crossings())
    verify()
    print('PASS | 10 first crossings and 3 final A landings at H = 2^67')
