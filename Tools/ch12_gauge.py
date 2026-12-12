"""Reproduce the two gauge and inverse-parent plates of Chapter 12."""
from fractions import Fraction as F
from ch12_plate import head, finish, verify
from ch04_geometry import (paper, teal, grey, navy, mint, blue, gold,
                            sand, rule, rect, text, center, line, dot, require)


def diamond():
    head(7, 'Different weights, identical bridges',
         'Read from left to right. Multiply along each route, then divide by the sum of both products.',
         'The two initial paths weigh 6 and 2. Changing edge weights by potential ratios '
         'produces masses 12 and 4. The upper path has probability three quarters both times.')
    line(500, 151, 500, 475)
    for shift, title, factors in ((0, 'ORIGINAL WEIGHTS', (1, 1, 1, 1)),
                                   (477, 'AFTER THE CHANGE', (2, 4, 1, 1))):
        x = shift+261
        center(x, 168, title, 14, teal, 700)
        points = [(x-171,300), (x,218), (x,382), (x+171,300)]
        vals = []
        for i,j,w in ((0,1,2), (1,3,3), (0,2,1), (2,3,2)):
            new = F(w*factors[i],factors[j])
            vals.append(new)
            a,b = points[i]
            c,d = points[j]
            col = teal if 1 in (i,j) else gold
            line(a,b,c,d,col,4)
            cx,cy = (a+c)/2,(b+d)/2
            rect(cx-20,cy-16,40,32,paper,4)
            center(cx, cy+7, str(new), 21, col,700)
        for i, ((a,b),label) in enumerate(zip(points,('x','p','q','y'))):
            dot(a,b,18,navy)
            center(a,b+6,label,19,paper,600)
            if shift:
                text(a+24 if i in (1,2) else a,b+6 if i in (1,2) else b-30,
                     '×'+str(factors[i]),16,grey,600,'start' if i in (1,2) else 'middle')
        up,dn = vals[0]*vals[1],vals[2]*vals[3]
        require(up/(up+dn)==F(3,4))
        center(x, 296, f'Sum  {up+dn}',23,navy,700)
        center(x, 322, 'Both paths end at y',15,grey,500)
        for a,val,bg,col in ((x-103,up,mint,teal),(x+103,dn,sand,gold)):
            rect(a-96,427,192,42,bg,6)
            center(a,455,f'{val} / {up+dn}  =  {val/(up+dn)}',20,col,700)
    finish('Each edge gains its starting factor divided by its ending factor. The interior factors 4 and 1 cancel.')


def density():
    head(8, 'How much of a dyadic band can one path visit?',
         'The inverse slopes have mean one. Their square roots have smaller mean, which limits visits along a path.',
         'Inverse branch slopes and their exact binary weights on an entire block. The legal path '
         'occupancy bound falls geometrically as m rises, starting below one at m equals eighteen.')
    line(441, 151, 441, 475)
    text(40,166,'ONE PARENT STEP',14,teal,700,sp=1)
    text(468,166,'UPPER BOUND ON THE VISITED FRACTION',14,teal,700,sp=1)
    for xx,label in zip((86,187,276,370), ('Input u','Parent','Slope','Share')):
        center(xx,215,label,16,grey,600)
    for j,(row,parent,slope,share) in enumerate((
        ('Even','3u / 2','3/2','1/2'),
        ('1 mod 4','(3u + 1) / 4','3/4','1/4'),
        ('3 mod 4','(u + 1) / 4','1/4','1/4'))):
        yy=248+48*j
        rect(40,yy-21,377,42,mint if j!=2 else sand,4)
        for xx,item in zip((86,187,276,370),(row,parent,slope,share)):
            center(xx, yy+6,item,16,navy if xx<270 else (teal if j!=2 else gold),600)
    text(43,411,'Mean slope   =   1',19,navy,600)
    text(43,446,'Mean of √slope   <   0.954',19,teal,700)
    def x(i): return 525+2.75*i
    def y(z): return 405-194*float(z)
    def upper(m):
        return min(F(1), F(m,4**m)+F(7,4)*F(9692,10000)**m)
    require(upper(17) == 1 and upper(18) < 1)
    for z,label in ((0,'0'),(.25,'25%'),(.5,'50%'),(.75,'75%'),(1,'100%')):
        line(x(0),y(z),x(150),y(z),rule)
        text(512,y(z)+6,label,15,grey,500,'end')
    for i in range(0,151,30):
        center(x(i),430,str(i),15,grey,500)
    for i in range(150):
        line(x(i),y(upper(i)),x(i+1),y(upper(i+1)),blue,3)
    for i in (30,60,120):
        z=upper(i)
        dot(x(i),y(z),5,teal)
        text(x(i)+8,y(z)-10,f'{100*float(z):.1f}%',16,teal,700)
    center(726,469,'m   for the band   4ᵐ ≤ u < 2 · 4ᵐ',17,navy,600)
    finish('Each point of the blue curve uses equation (29) capped at 100%. The curve bounds every simple path.')


if __name__ == '__main__':
    diamond()
    density()
    verify()
    print('PASS | two bridges and 151 dyadic occupancy bounds')
