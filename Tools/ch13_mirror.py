"""Moving mirror profiles and frequency orbits from exact integer examples."""
import sys
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, violet, lilac)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_mirror import sample15, cols, rank_data


def profile_plate():
    f,g,ds = sample15()
    head(7,'Two densities with the same mirror losses',
         'The two grids give ten times the density on the 3 × 5 tensor. Both marginals are uniform.',
         'The mixed conductor has opposite signs in the two grids. The fifteen losses agree. '
         'At centre parameter 1 the signed density changes at zero are minus and plus 0.7.')
    for start, label, vals, tint in [(40,'PLUS',f,teal),(348,'MINUS',g,blue)]:
        text(start,164,label+'    /    10 × density',15,tint,700,sp=.7)
        for j in range(5):
            center(start+60+45*j,196,j,14,grey,600)
        for i in range(3):
            center(start+18,226+43*i,i,14,grey,600)
            for j in range(5):
                v = vals[(10*i+6*j)%15]
                x,y = start+39+45*j,201+43*i
                bg,col = (teal,paper) if v>=14 else (mint,teal) if v>10 else (gold,paper) if v<=6 else (sand,gold)
                rect(x,y,42,40,bg,4)
                center(x+21,y+26,v,19,col,700)
        center(start+150,354,'Rows mod 3   ·   Columns mod 5',14,grey,500)
    line(644,154,644,358)
    text(676,164,'ONE SIGNED TEST',15,teal,700,sp=1)
    text(676,201,'Reflect 0 to 1',23,navy,700)
    text(676,234,'Density change at zero',17,grey)
    for i,(tag,z,tint) in enumerate([('Plus',f,teal),('Minus',g,blue)]):
        y = 273+39*i
        v = (z[1]-z[0])/10
        text(676,y,tag,17,tint,600)
        right(949,y,f'{z[1]/10:.1f} − {z[0]/10:.1f}  =  {v:+.1f}'.replace('-','−'),19,navy,600)
    line(40,369,960,369)
    text(40,398,'SAME PROFILE',15,teal,700,sp=.8)
    text(40,428,'100 × loss D(c)',17,navy,600)
    text(40,479,'Parameter c',15,grey,500)
    line(217,454,960,454,rule,1.4)
    for c,v in enumerate(ds):
        x = 243+49.4*c
        if v:
            rect(x-15,454-4.3*v,30,4.3*v,violet,2)
        else:
            dot(x,454,3.8,violet)
        center(x,444-4.3*v,v,15,violet,700)
        center(x,478,c,14,grey)
    finish('Squaring conceals the sign of the mixed term. One signed reading distinguishes the two grids.')


def orbit_plate():
    head(8,'A complete turn through the launch columns',
         'Two horizontal letters from 1. Each row collects the four words at their own legal V launches.',
         'On the left, CC minus CA covers each residue modulo 9. CC minus AA stays at 3. '
         'On the right the four words have three different frequencies each modulo 81.')
    line(519,153,519,482)
    text(40,164,'ROW DIFFERENCES    /    MOD 9',15,teal,700,sp=.6)
    a = cols(2,2)
    words = list(a.keys())
    labels = ['j']+words+['CC − CA','CC − AA']
    xpos = [61,116,169,222,275,348,446]
    for x,label in zip(xpos,labels):
        center(x,198,label,15,navy,700)
    for j in range(9):
        y = 225+26*j
        i = [a[w][1][j] for w in words]
        v = [(i[0]-i[1])%9,(i[0]-i[2])%9]
        if j%3==0:
            rect(40,y-18,455,24,mint,3)
        center(xpos[0],y,j,15,teal if j%3==0 else grey,700)
        for x,t in zip(xpos[1:],i):
            center(x,y,t,16,navy,500)
        for x,t,col in zip(xpos[5:],v,[blue,gold]):
            center(x,y,t,17,col,700)
    text(40,470,'Highlighted rows have j divisible by 3.',16,teal,600)
    text(548,164,'FREQUENCIES    /    MOD 81',15,teal,700,sp=.6)
    tracks = rank_data(2,4)
    require(list(tracks)==words)
    for j in range(4):
        center(680+77*j,198,'Lag '+str(j),14,grey,600)
    for i,w in enumerate(words):
        y=234+46*i
        center(582,y,w,17,navy,700)
        bg,col = (pale,blue) if w.count('A')%2==0 else (lilac,violet)
        for j in range(4):
            x=680+77*j
            if j<3:
                rect(x-30,y-24,60,35,bg,4)
            center(x,y,tracks[w][j%3],18,col,700)
    line(874,210,874,389,rule,1.5,'4 4')
    text(548,419,'12 distinct frequencies',21,navy,700)
    text(548,447,'Every third shift repeats a frequency.',16,grey)
    text(548,471,'An overall phase can still change.',16,grey)
    finish('Opposite A-parities give zero correlation over a full set of rows at every lag and precision.')


if __name__ == '__main__':
    profile_plate()
    orbit_plate()
    verify()
    print('PASS | all 15 mirror centres, 9 aligned rows and 12 distinct shifted frequencies')
