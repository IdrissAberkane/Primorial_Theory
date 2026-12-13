"""Prime-power agreements and frequency exchange, exact examples from Chapter 13."""
import sys
import ch04_geometry as g
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, ink)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_change import pairs,disagreements,orbits

def repair():
    head(5,'What a pair of residues can detect',
         'Left, the pair 0 and 4 modulo twelve after swapping 0 and 1. Right, the same swap on thirty cells.',
         'The original pair shares its first and second binary digits. The new pair agrees only modulo three. On thirty cells, a parity test already forces two repairs.')
    text(40,165,'SHARED RESIDUE CLASSES',14,teal,700,sp=1)
    text(540,165,'FAILED ORDERED PAIRS',14,teal,700,sp=1)
    line(505,154,505,478)
    x1,x2=240,392
    center(x1,206,'Before   (0, 4)',17,navy,700)
    center(x2,206,'After   (1, 4)',17,navy,700)
    for j,d in enumerate((2,4,3)):
        y=255+55*j
        text(45,y+6,'Modulo '+str(d),17,ink,500)
        for a,x in enumerate((x1,x2)):
            same=a%d==4%d
            rect(x-65,y-21,130,42,mint if same else sand,5)
            center(x,y+6,'Equal' if same else 'Different',17,teal if same else gold,600)
    tab=pairs(12,[2,4,3])
    require(tab[0][4]==3 and tab[1][4]==4)
    line(44,407,459,407)
    text(45,451,'Pair code',17,navy,600)
    center(x1,451,'1 + 2 = 3',19,teal,700)
    center(x2,451,'4',19,teal,700)
    text(540,206,'Condition on equal inputs modulo d',17,navy,600)
    sig=[1,0]+list(range(2,30))
    for j,d in enumerate((2,3,5)):
        y=255+55*j
        num=disagreements(sig,d); den=900//d
        text(540,y+6,'d = '+str(d),16,ink,500)
        rect(600,y-11,242,22,'#EEF1F2',3)
        rect(600,y-11,242*(num/den)/0.15,22,blue if j==0 else teal,3)
        right(953,y+6,f'{num} / {den}',17,navy,600)
    for i in range(4):
        center(600+i*242/3,398,f'{i*5}%',13,grey,500)
    center(749,443,'30 × (56 / 450) ÷ 2  >  1',20,navy,700)
    center(749,471,'At least two assignments must change.',15,grey,500)
    finish('One pair can disprove preservation. The simultaneous repair respects every prime-power level.')

def orbit():
    head(6,'Two SG energies become one under ACV',
         'Modulo 17 the SG slope 2 preserves each column. The A slope 12 sends each frequency across.',
         'Eight blue frequencies and eight orange frequencies form two doubling orbits. Multiplication by twelve interchanges the sets. The cosine example transfers all one eighth of its energy.')
    R,S=orbits(17,[2,-1])
    a=[pow(2,j,17) for j in range(8)]
    b=[12*i%17 for i in a]
    require(set(a)==R and set(b)==S and len(orbits(17,[2,-1,3]))==1)
    text(43,166,'FREQUENCIES IN DOUBLING ORDER',14,teal,700,sp=1)
    for j,(i,k) in enumerate(zip(a,b)):
        y=197+36*j
        rect(75,y-14,88,28,pale,6)
        center(119,y+6,i,17,blue,700)
        rect(339,y-14,88,28,sand,6)
        center(383,y+6,k,17,gold,700)
        g.arrow(174,y,328,teal)
        rect(218,y-11,65,21,paper)
        center(251,y+5,'× 12',15,teal,600)
    line(485,154,485,480)
    text(520,166,'ENERGY OF A COSINE DENSITY',14,teal,700,sp=1)
    text(520,206,'f(u) = 1 + ½ cos(2πu / 17)',21,navy,600)
    for j,t in enumerate(('Before A','After A')):
        x=617+219*j
        center(x,257,t,18,navy,600)
        line(x-85,418,x+85,418,grey,1.5)
        for r,(col,lab) in enumerate(((blue,'First'),(gold,'Second'))):
            xx=x-42+84*r
            if j==r:
                rect(xx-25,301,50,117,col,3)
                center(xx,291,'1/8',17,col,700)
            else:
                center(xx,404,'0',18,col,700)
            center(xx,445,lab,15,col,600)
    center(730,479,'Combined energy     1/8  →  1/8',17,navy,700)
    finish('Together SG and ACV connect all sixteen nonzero frequencies. Only the sum of the two energies survives.')

if __name__=='__main__':
    repair()
    orbit()
    verify()
    print('PASS | two pair codes, three failed-pair counts and the 16 frequencies modulo seventeen')
