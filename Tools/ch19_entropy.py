"""Recompute the trit comparisons and a whole conditional sibling fibre."""
from ch19_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, blue, mint, pale, rect, dot, violet, lilac, gold, sand


def blocks():
    n,b,r = 6,7,2
    k = n+b
    head(13, 'Three separate tests of the same bias',
         'Each row uses the same six-step offset. Revealing j earlier steps moves the test by j trits.',
         'The three rows condition on six, eight and ten trits, respectively. Their disjoint pairs of tested trits are 7 and 8, 9 and 10, and 11 and 12. Trit 13 is unused.')
    text(41,173,'Initial steps',17,navy,650)
    center(547,173,'Trit position in the six-step offset, least significant first',17,navy,650)
    seen = []
    areas = [(teal,mint),(blue,pale),(violet,lilac)]
    for row,j in enumerate(range(0,b-r+1,r)):
        y = 201+row*62
        fg,bg = areas[row]
        text(51,y+28,f'j = {j}',20,fg,650)
        for t in range(1,k+1):
            x = 151+62*(t-1)
            if t <= n+j:
                c,fill = grey,'#E7ECEE'
            elif t <= n+j+r:
                seen.append(t)
                c,fill = fg,bg
                line(x+6,y+44,x+48,y+44,fg,3)
            else:
                c,fill = '#78838B','#F2F4F2'
            rect(x,y,54,41,fill,5)
            center(x+27,y+28,t,20,c,700 if c == fg else 450)
    require(seen == list(range(7,13)) and len(seen) == r*(b//r))
    line(519,191,519,376,grey,1,'4 4')
    line(891,191,891,376,grey,1,'4 4')
    center(330,402,'First six trits always known',16,grey,600)
    center(705,402,'Three pairs tested once each',16,navy,600)
    center(924,402,'Unused',14,grey,500)
    for i,(fg,bg) in enumerate(areas):
        x = 168+i*288
        rect(x,425,176,43,bg,6)
        center(x+88,453,f'Trits {seen[2*i]} and {seen[2*i+1]}',18,fg,650)
        if i < 2:
            center(x+232,454,'+',24,navy,600)
    finish('The sum of these three conditional entropy deficits is at least three times the final two-trit deficit.')


def fibre():
    head(14, 'One complete triple and one unused sibling',
         'All four paths end at ancestor 17 in two steps. The total cost is 20 and the offset is 5 modulo 9.',
         'First costs 1, 7, 13 and 19 give next trits 0, 2, 1 and 0. Reflection gives sibling residues 1, 2, 0 and 1. The first three siblings form a complete triple.')
    for x,label in [(103,'Costs'),(253,'Offset B'),(400,'B mod 27'),(532,'Next trit'),(718,'Sibling y'),(892,'y mod 3')]:
        center(x,171,label,17,navy,650)
    a = 17
    e = 20
    group = []
    for i in range(1,e):
        b = 3+2**i
        y,rem = divmod(2**e*a-b,9)
        if rem:
            continue
        require(b%9 == 5 and b%7 == 5)
        require(3*y+1 == 2**i*((2**(e-i)*a-1)//3))
        group.append((i,b,y))
    require(len(group) == 4 and [y%3 for _,_,y in group] == [1,2,0,1])
    for row,(i,b,y) in enumerate(group):
        ypos = 213 + row*53 + (12 if row==3 else 0)
        c,bg = (gold,sand) if row==3 else (teal,mint)
        if row == 3:
            line(40,ypos-33,958,ypos-33,grey,1,'4 4')
        rect(40,ypos-21,919,42,bg,6)
        center(103,ypos+7,f'{i} + {e-i}',20,c,650)
        center(253,ypos+7,f'{b:,}',20,navy,500)
        center(400,ypos+7,b%27,20,navy,500)
        center(532,ypos+7,b//9%3,21,c,700)
        center(718,ypos+7,f'{y:,}',20,navy,500)
        center(892,ypos+7,y%3,21,c,700)
        require(y%3 == (1-b//9)%3)
    for x,label,c in [(51,'Full packet   ·   three votes',teal),(374,'Unused   ·   one vote',gold),
                      (665,'TV of all four   ·   1/6',navy)]:
        dot(x,458,5,c)
        text(x+13,464,label,18,c,650)
    finish('To read the last column, subtract the next trit from one modulo three. Each path weighs 1/4 in this fibre.')


if __name__ == '__main__':
    blocks()
    fibre()
    verify()
    print('PASS | Chapter 19 · Figures 13 and 14')
