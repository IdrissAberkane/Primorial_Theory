"""Two exact figures for the zero menu through thirteen."""
from math import log2
import sys
import ch22_plate as plate
import ch04_geometry as g
from ch04_geometry import ROOT, teal, navy, grey, blue, gold, violet, line, text, rect, dot, center
sys.path.insert(0,str(ROOT/'Certificates'))
from ch22_threshold import primes, lengths, contributions, envelope, cuts, last, m

plate.head('2a','How the six prime tests divide the variance',
           'Each bar shows one complete period of starts. Reveal the primes in increasing order.',
           'Shares of variance from the successive tests. The last share increases from 38% to 53%.')
colors = ['#8C5D24','#733960',violet,blue,teal,'#B14520']
text(45,176,'PRIME',14,grey,700,sp=1)
for i,(p,c) in enumerate(zip(primes,colors)):
    x=155+126*i
    rect(x,158,22,22,c,4)
    text(x+33,176,p,19,navy,600)
text(45,224,'LENGTH',14,grey,700,sp=1)
text(947,224,'FROM 13',14,grey,700,'end',1)
for i,L in enumerate(lengths):
    parts=contributions(L)
    x,y=155,237+61*i
    text(109,y+29,L,20,navy,600,'end')
    for J,c in zip(parts,colors):
        a=float(J/sum(parts))
        width=687*a
        if J:
            rect(round(x,3),y,round(width,3),41,c)
            if width>46:
                center(round(x+width/2,3),y+27,f'{a:.0%}',16,'white',600)
        x+=width
    text(946,y+29,f'{float(parts[-1]/sum(parts)):.2%}',19,gold,600,'end')
plate.finish('Each contribution includes the survival factors of all later primes, squared. Labels are rounded.')
plate.files['CH22-02a.svg']=plate.files.pop('CH22-2a.svg')

tab=envelope()
plate.head('14a','The last window outside each tolerance',
           'Worst relative error over 30,030 starts at each integer length from 20 to 576.',
           'Final violations for one half, one quarter, one eighth and one sixteenth at 39, 119, 233 and 520.')
def x(i):
    return round(96+(i-20)*845/556,2)
def y(t):
    return round(164-54*log2(t),2)
for k in range(6):
    v=1/2**k
    line(x(20),y(v),x(576),y(v))
    text(78,y(v)+5,'1' if k==0 else f'1/{2**k}',16,grey,500,'end')
for j in (20,100,200,300,400,500,576):
    line(x(j),434,x(j),441,grey)
    center(x(j),461,j,15,grey)
center(520,487,'WINDOW LENGTH',13,grey,700)
pts=' '.join(f'{x(j)},{y(tab[j]/(m*j))}' for j in range(20,len(tab)))
g.s.append(f'<polyline points="{pts}" fill="none" stroke="{teal}" stroke-width="1.7" stroke-linejoin="round"/>')
for d in cuts:
    j=last(d,tab)
    u,v=x(j),y(tab[j]/(m*j))
    line(u,v,u+18,v-24,gold,1.8)
    dot(u,v,6,gold)
    rect(u+16,v-49,49,26,g.paper,5)
    center(u+40,v-29,j,20,gold,700)
plate.finish('A point on the tolerance line passes. The marked lengths are the last strictly above each line.')
plate.verify()
