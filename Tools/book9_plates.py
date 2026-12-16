"""Reproduce the three Book IX review figures. Pass --write to update the SVGs."""
from fractions import Fraction as F
from html import escape
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import ROOT, paper, navy, grey, teal, mint, gold, sand, pale, blue, rule, rect, text, line, dot, center, require


def head(ch, num, title, sub, desc):
    key = f'pt{ch}-{num}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="542" viewBox="0 0 1000 542" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,542,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK IX',13,teal,700,sp=1.6)
    text(960,34,f'CHAPTER {ch}      ·      FIG. {ch}.{num.lstrip("0")}',13,grey,600,'end',1)
    text(38,80,title,33,navy,700)
    text(40,112,sub,18,grey)
    line(40,133,960,133)


def finish(name,foot):
    line(40,479,960,479)
    text(40,515,foot,17,navy,600)
    g.s.extend(['</g>','</svg>'])
    val='\n'.join(g.s)+'\n'
    ET.fromstring(val)
    path=ROOT/'Figures'/'Original'/name
    if '--write' in sys.argv:
        path.write_text(val)
    require(path.read_text()==val)
    print('PASS',name)


def sieve():
    head(25,'04a','How much variance can a single jump cost?',
         'Two forbidden residues per prime at most. Take the clipping threshold equal to 10/3.',
         'Two bars in sixty-four units. The earlier estimate keeps 28. Removing the mean of each jump keeps 55.')
    old=1-2/(2*(F(10,3)-2)**2)
    new=1-2/(8*(F(10,3)-2)**2)
    require((old,new)==(F(7,16),F(55,64)))
    for i,(label,share) in enumerate([('Charge the full squared jump',old),('Charge only its variance',new)]):
        y=190+148*i
        text(51,y,label,21,navy,600)
        text(945,y,str(share)+' guaranteed',21,teal,650,'end')
        for j in range(64):
            rect(51+j*14,y+20,12,43,teal if j<64*share else sand,2)
        text(51,y+90,f'{int(64*share)} of 64 parts',17,teal,550)
        text(945,y+90,f'loss at most {64-int(64*share)}/64',17,gold,550,'end')
    finish('CH25-04a.svg','Both bars show lower bounds relative to the reference count, up to a vanishing error.')


def robin():
    head(26,'51a','Recovering the central value from three readings',
         'In the conditional expansion, keep the central scale and its two neighbours.',
         'The readings receive weights eight, twenty and eight. The inner neighbours cancel. The two outside values enter with coefficients minus four.')
    vals=(8,20,8)
    for i,(v,x) in enumerate(zip(vals,[324,500,676])):
        rect(x-72,165,144,65,pale,8)
        center(x,190,['Left','Centre','Right'][i],17,blue,550)
        center(x,217,'× '+str(v),22,blue,650)
    text(50,202,'Readings',19,navy,600)
    for i in range(3):
        x=324+176*i
        for step in (-1,0,1):
            line(x,231,x+176*step,334,grey if step==0 else rule,2)
    weights=[]
    for j in range(-2,3):
        w=sum(F(v)*([F(5,4),F(-1,2),0,0][abs(j-i)]) for i,v in zip(range(-1,2),vals))
        weights.append(w)
        x=500+j*176
        c,bg=(teal,mint) if w>0 else (gold,sand) if w<0 else (grey,'#E8EDEE')
        dot(x,356,28,bg)
        center(x,364,str(w).replace('-','−'),22,c,650)
        center(x,417,['Outer left','Cancels','Centre','Cancels','Outer right'][j+2],16,c,650)
    require(weights==[-4,0,17,0,-4])
    finish('CH26-51a.svg','Divide by 17. Only the two outside values contribute to the boundary error in this recurrence.')


def orbits():
    head(27,'31a','What can the first bit still be worth?',
         'A zero switches the bit. All other residues keep it unchanged.',
         'At three the switch connects the two groups. Each later prime narrows the possible probability interval for starting at zero.')
    line(420,156,420,452)
    center(220,182,'One step modulo three',20,navy,600)
    for j,word in enumerate(['Start','0','1','2']):
        center(91+86*j,232,word,18,grey,550)
    for i in range(2):
        for j in range(4):
            bit=i^(j==1)
            x,y=91+86*j,279+78*i
            dot(x,y,24,sand if bit else mint)
            center(x,y+7,str(bit),22,gold if bit else teal,600)
    line(135,213,135,392)
    center(219,434,'Last digit zero flips both rows.',17,navy)
    center(702,182,'Possible starting probability',20,navy,600)
    for x,label in [(456,'Primes'),(672,'Range'),(882,'Limits')]:
        center(x+22 if x==456 else x,223,label,16,grey,600)
    line(674,242,674,437,grey,1,'4 4')
    width=F(1)
    for j,q in enumerate([1,3,5,7,11]):
        if q>1:
            width*=F(q-2,q)
        lo,hi=(1-width)/2,(1+width)/2
        y=259+j*42
        center(477,y+6,'None' if j==0 else '≤ '+str(q),17,grey,550)
        l,r=round(674-126*float(width),2),round(674+126*float(width),2)
        line(l,y,r,y,teal,6)
        for x in (l,r):dot(x,y,5,teal)
        center(886,y+6,f'{lo} to {hi}',16,navy,550)
        if q==7:require((lo,hi)==(F(3,7),F(4,7)))
    finish('CH27-31a.svg','Through seven the interval has width 1/7. This is twice the fraction of twin survivors on the wheel of 210.')


if __name__=='__main__':
    sieve()
    robin()
    orbits()
