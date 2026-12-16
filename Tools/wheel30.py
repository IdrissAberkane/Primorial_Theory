"""Figure 25.1a. Compare the last two empty windows on the twin wheel."""
from collections import Counter
import sys
import xml.etree.ElementTree as ET
import ch04_geometry as g
from ch04_geometry import ROOT, paper, navy, grey, teal, mint, gold, sand, pale, rule, rect, text, line, center, require
sys.path.insert(0,str(ROOT/'Certificates'))
from wheel30 import positions


def build():
    g.s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="542" viewBox="0 0 1000 542" role="img" aria-labelledby="thirty-title thirty-desc">',
         '<title id="thirty-title">Why 29 misses force a pass</title>',
         '<desc id="thirty-desc">Thirty starts from 72 and from 108. In each row seven removes two of the three survivors through five. Only the last position passes. The numbers of 30-place windows with one, two or three survivors are 36, 108 and 66.</desc>',
         '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,542,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK IX',13,teal,700,sp=1.6)
    text(960,34,'CHAPTER 25      ·      FIG. 25.1a',13,grey,600,'end',1)
    text(38,80,'Why 29 misses force a pass',33,navy,700)
    for x,c,s in [(40,rule,'Removed by 2, 3 or 5'),(336,gold,'Removed by 7'),(600,teal,'Passes all four tests')]:
        rect(x,106,14,14,c,3)
        text(x+24,119,s,17,navy)
    for j,start in enumerate([72,108]):
        prior=positions(start,30,30)
        require(positions(start,30,210)==[start+29] and len(prior)==3)
        y=182+113*j
        for t in range(30):
            n=start+t
            x=49+31*t
            c=teal if n==start+29 else gold if n in prior else rule
            rect(x-12,y,24,34,c,4)
            if n in prior or t==0:
                center(x,y-11,str(n),17,c if n in prior else grey,600)
            if n in prior:
                center(x,y+58,'yes' if n==start+29 else ('7 ∣ n' if n%7==0 else '7 ∣ n + 2'),16,c,650)
    line(40,380,960,380)
    counts=Counter(len(positions(a,30,210)) for a in range(210))
    require(counts=={1:36,2:108,3:66})
    text(40,416,'All 210 choices of starting position',19,navy,600)
    x=40
    for j,(bg,c) in enumerate([(sand,gold),(mint,teal),(pale,navy)],1):
        width=round(920*counts[j]/210)
        rect(x,434,width-3,62,bg,4)
        center(x+(width-3)/2,459,str(counts[j])+' windows',17,c,650)
        center(x+(width-3)/2,482,'1 pass' if j==1 else f'{j} passes',16,c,550)
        x+=width
    g.s.extend(['</g>','</svg>'])
    val='\n'.join(g.s)+'\n'
    ET.fromstring(val)
    return val


if __name__=='__main__':
    dest=ROOT/'Figures'/'Original'/'CH25-01a.svg'
    src=build()
    if '--write' in sys.argv:
        dest.write_text(src)
    require(dest.read_text()==src)
    print('PASS  Figure 25.1a, both empty windows and 210 starts')
