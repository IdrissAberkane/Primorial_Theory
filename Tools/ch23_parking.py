"""Reproduce the divisor, vertical and phase illustrations for Chapter 23 L."""
from math import factorial, log10, sqrt
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require, navy, grey, teal, mint, blue, pale, gold, sand, rule, paper
from ch23_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_parking import entries, phase_grid


def wheel():
    head(31,'The cost of putting six rows together',
         'One full wheel of 30 integers. The selected family is the interval from 0 to 5.',
         'At each divisor the escape probability and the variance that survives projection add to the same amount after normalization.')
    V,B,_,_=entries(30,range(6))
    for j in range(30):
        x=44+j*30.5
        rect(x,149,27,32,sand if j<6 else pale,4)
        center(x+13.5,171,j,14,gold if j<6 else blue,600)
    text(43,217,'DIVISOR',13,grey,700,sp=.7)
    text(155,217,'ESCAPE FROM THE FAMILY',13,teal,700,sp=.7)
    text(707,217,'VISIBLE VARIANCE / DENSITY',13,blue,700,sp=.6)
    for j,d in enumerate(V):
        y=234+31*j
        center(78,y+13,d,16,navy,700)
        x=155
        w1=round(800*float(B[d]),3)
        w2=round(800*float(5*V[d]),3)
        require(abs(w1+w2-640)<.002)
        rect(x,y,w1,17,teal)
        rect(round(x+w1,3),y,w2,17,blue)
        text(142,y+13,str(B[d]),14,teal,600,'end')
        text(812,y+13,str(5*V[d]),14,blue,600)
        if d==6:
            text(898,y+13,'exact Haar',14,teal,600)
    finish('At divisor 6 the histogram is perfectly uniform. Moving within a class takes four in five selected rows outside.')


def barrier():
    head(32,'How much concentration can missing digits allow?',
         'Bounds on the change in interval share for a family occupying half the wheel. The vertical scale is logarithmic.',
         'The blue curve is the factorial bound for distinct missing primes. The orange curve allows repeated prime factors.')
    x=lambda j: 111+(j-1)*59
    y=lambda v: round(186-51*log10(v),2)
    for i in range(6):
        z=y(10**(-i))
        line(111,z,642,z,rule)
        text(98,z+4,('1' if i==0 else f'{10**(-i):.{i}f}'),13,grey,500,'end')
    for j in range(1,11):
        center(x(j),464,j,14,grey)
    center(376,487,'Missing prime factors in every active frequency',15,navy,600)
    for ids,col in enumerate((blue,gold)):
        prev=None
        for j in range(1,11):
            a=sqrt(1/(2**j*factorial(j)))/2 if ids==0 else sqrt(3)/2**(j+1)
            z=y(a)
            if prev:
                line(*prev,x(j),z,col,2.4)
            dot(x(j),z,4,col)
            prev=x(j),z
    text(45,161,'UPPER BOUND ON THE ABSOLUTE CHANGE',13,teal,700,sp=.7)
    for i,(fg,bg,heading,detail) in enumerate(((blue,pale,'Distinct primes','All six gaps on separate axes'),(gold,sand,'Repeated factors allowed','Six gaps across any axes'))):
        yy=190+135*i
        rect(677,yy,282,119,bg,8)
        text(694,yy+26,heading,17,fg,700)
        text(694,yy+53,detail,15,navy)
        value=sqrt(3)/128 if i else sqrt(1/(64*factorial(6)))/2
        text(694,yy+94,f'{value*100:.3f} points',24,fg,700)
    finish('Each frequency may omit different factors. Both bounds control all intervals and all their translates.')


def public():
    from math import log
    head(33,'How much location information does exclusion need?',
         'The selected words avoid a whole half of the interval. Two boundary tiles together cover at most 10% of the rows.',
         'The necessary information between the public answers and tile number increases with the selected share.')
    text(45,180,'SHARE SELECTED',13,grey,700,sp=.7)
    text(206,180,'MINIMUM INFORMATION REQUIRED BY THE BOUND',13,teal,700,sp=.7)
    for i,m in enumerate((5,10,20,25,30,40,50)):
        y=200+40*i
        v=2*(m/(100-m))*.4**2/log(2)
        text(142,y+16,f'{m}%',16,navy,700,'end')
        rect(206,y,round(1360*v,3),21,teal if m==25 else blue,3)
        text(953,y+16,f'{v:.4f} bits',16,teal if m==25 else navy,700,'end')
    finish('If the tile information falls below 0.1538 bits, a family occupying one quarter of the rows cannot avoid either half.')


def vertical():
    head(34,'Every prefix sees the whole phase wheel',
         'One V in the prefix, nine phases. Each row orders the nine legal waits for its last letter from shortest to longest.',
         'Four rows each permute the nine phases. The three green phases occur exactly twelve times among 36 distinct births.')
    grid=phase_grid(1,2)
    text(45,172,'PREFIX',13,grey,700,sp=.7)
    text(128,172,'LAST X',13,grey,700,sp=.7)
    text(219,172,'OUTPUT PHASE',13,teal,700,sp=.7)
    text(945,172,'Wait below each phase',14,grey,500,'end')
    for i,((prefix,letter),cells) in enumerate(grid.items()):
        y=186+66*i
        center(74,y+33,prefix,19,navy,700)
        center(151,y+33,letter,19,blue if letter=='A' else gold,700)
        require(sorted(z for _,z in cells)==list(range(9)))
        for j,(wait,phase) in enumerate(cells):
            x=216+82*j
            fg,bg=(teal,mint) if phase<3 else (grey,pale)
            rect(x,y,74,57,bg,5)
            center(x+37,y+26,phase,21,fg,700)
            center(x+37,y+46,wait,13,grey,500)
    text(42,476,'TARGET PHASES   0, 1, 2',14,teal,700,sp=.65)
    text(945,476,'12 inside     /     24 outside',17,navy,700,'end')
    finish('Retaining only the three target phases requires deleting at least 24 of the 36 births, wherever the run begins.')


if __name__=='__main__':
    wheel()
    barrier()
    public()
    vertical()
    verify()
