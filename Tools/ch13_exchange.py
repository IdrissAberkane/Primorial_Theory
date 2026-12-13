"""Reproduce the two-site exchange square and the width record on ACV words."""
import sys
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, arrow)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_exchange import switch_cube, census, grid


def square():
    entries = switch_cube(('AC','AV'))
    head(11, 'Two swaps translate an adjacent pair',
         'Append CVC or VAVA to each prefix. All eight words spend 12 bits and use five X moves.',
         'The first swap adds 182 to the input and 3072 to both outputs. The second adds 144 and 2432. '
         'Making both swaps reaches the same pair of outputs in either order.')
    for j in range(2):
        x=476
        y=207+197*j
        arrow(338,y,620,blue)
        center(x,y-22,'AC → CA',17,blue,700)
        center(x,y+26,'+182 in     ·     +3,072 out',16,blue,500)
        h=84+582*j
        line(h,262,h,351,gold,2)
        line(h,351,h-6,341,gold,2)
        line(h,351,h+6,341,gold,2)
        text(h+14,302,'AV → VA',17,gold,700)
        text(h+14,327,'+144 in     ·     +2,432 out',16,gold,500)
    for i, prefix in enumerate(('ACAV','ACVA','CAAV','CAVA')):
        x=188+582*(i//2)
        y=207+197*(i%2)
        a,b=entries[i]
        rect(x-136,y-50,272,100,mint if i==3 else pale,8)
        center(x,y-18,f'{prefix}      ·      x = {a}',17,teal if i==3 else blue,700)
        center(x,y+22,f'{b:,}    {b+2:,}',26,navy,700)
    finish('The first altered site determines the ternary distance. The last determines the binary distance.')


def width(maxima):
    head(12, 'The first eleven consecutive outputs',
         'Each bar gives the longest run of consecutive odds from one phase at fixed expenditure and X depth.',
         'The first width of eleven is attained at expenditure 19. The smaller example on the right shows three '
         'copies of a width-three run which, together, give a permutation of all residues modulo nine.')
    text(40,166,'MAXIMUM OVER X DEPTH',14,teal,700,sp=0.8)
    line(547,148,547,482)
    y0=426
    for v in [0,3,6,9,11]:
        y=y0-v*20
        line(70,y,525,y,rule)
        right(62,y+6,v,15,grey,500)
    for e,v in enumerate(maxima):
        x=81+21.5*e
        c=gold if e==19 else blue
        rect(x-8,y0-v*20,16,v*20,c,2)
        if e%2==0 or e==19:
            center(x,449,e,14,gold if e==19 else grey,700 if e==19 else 500)
        if e==0 or v>maxima[e-1]:
            center(x,y0-v*20-7,v,15,c,700)
    center(297,478,'Binary expenditure e',16,navy,600)
    text(572,166,'THREE COPIES OF A TRIPLE',14,teal,700,sp=0.8)
    text(572,196,'Nine residues modulo 9 at e = 1,141',17,navy,600)
    ys, _ = grid()
    for i, j in enumerate((23,104,185)):
        y=258+i*68
        text(574,y+5,f'j = {j}',16,navy,600)
        for t in range(3):
            x=714+t*86
            v=ys[3*i+t]%9
            rect(x-34,y-25,68,50,(mint,pale,sand)[i],6)
            center(x,y+8,v,24,(teal,blue,gold)[i],700)
    text(572,451,'Each row is a triple of adjacent odds.',16,grey,500)
    text(572,475,'The A outputs read 2, 0, 1 modulo 3.',16,grey,500)
    finish('A fixed budget supplies multiple copies. A prescribed suffix spends one trit per horizontal move.')


if __name__ == '__main__':
    total, maxima, _ = census()
    require(total == 1398101)
    square()
    width(maxima)
    verify()
    print('PASS | four translated pairs, 21 exact widths and one complete nine-point packet')
