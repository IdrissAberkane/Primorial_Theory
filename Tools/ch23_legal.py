"""The trit cost of binary records and the finite initial wait."""
from collections import Counter
from ch23_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, sand, blue,
                           pale, violet, lilac, rect, text, line, center, require)


def records():
    head(11, 'How many trits do two observations cost?',
         'Read two bits at each stage. The minimum X count is the number of zeroes in both strings.',
         'The four by four array of auxiliary strings shows eleven records at total X cost at most two.'
         ' Tightening the first stage cap to one removes the bottom left cell.')
    code = ['11','10','01','00']
    colors = [(navy,pale),(blue,pale),(teal,mint),(gold,sand),(gold,sand)]
    text(46,166,'STAGE 1',13,grey,700,sp=1)
    center(300,166,'STAGE 2',14,grey,700)
    hist = Counter()
    for i,xi in enumerate(code):
        center(78,251+60*i,xi,20,navy,650)
        center(158+95*i,197,xi,20,navy,650)
        for j,xj in enumerate(code):
            k = (xi+xj).count('0')
            hist[k] += 1
            color,bg = colors[k]
            x,y = 114+95*j,216+60*i
            if (i,j)==(3,0):
                rect(x-3,y-3,94,58,violet,7)
            rect(x,y,88,52,bg,5)
            center(x+44,y+34,k,23,color,700)
    require([hist[i] for i in range(5)] == [1,4,6,4,1])
    center(300,481,'Minimum X count in a joint record',16,grey,600)
    line(526,153,526,478,rule,1)
    text(562,166,'TOTAL COST',13,grey,700,sp=1)
    text(706,166,'RECORDS',13,grey,700,sp=1)
    for i in range(5):
        y = 201+44*i
        c = teal if i<=2 else gold
        center(604,y+5,i,19,c,660)
        rect(662,y-13,41*hist[i],22,c,4)
        center(931,y+5,hist[i],19,navy,680)
    for i,(label,col,bg) in enumerate([('11 admitted',teal,mint),('5 excluded',gold,sand)]):
        rect(562+198*i,409,189,49,bg,6)
        center(656+198*i,441,label,20,col,700)
    finish('With a first-stage ceiling of one X, the outlined record also disappears. The error rises from 5/16 to 6/16.')


def waits():
    head(12, 'Which cells can six launches reach?',
         'Start at one. Use one to six initial Vs, read two bits and keep one trit in half-coordinates.',
         'Each table gives the earliest wait at each binary and ternary output. Allowing a second X opens'
         ' two cells, increasing the number of attainable cells from seven to nine.')
    for j in (0,1):
        cap = 1+j
        first = {}
        u = 1
        for t in range(1,7):
            u = 4*u-1
            out = [4*u-1]
            if u%3==1:
                out.append((4*u-1)//3)
            if (4*u-1)%3==0:
                out.append(2*(4*u-1)//3)
            if cap==2:
                if u%9==0:
                    out.append(4*u//9)
                if (4*u-1)%9==0:
                    out.append(2*(4*u-1)//9)
            for v in out:
                first.setdefault((v%4,v%3),t)
        require(len(first)==7+2*j)
        x = 56+481*j
        center(x+190,171,f'X ceiling of {cap}',22,navy,700)
        text(x,209,'mod 4',16,grey,600)
        for a in range(3):
            center(x+125+110*a,209,f'{a} mod 3',16,grey,650)
        for b in range(4):
            y = 221+50*b
            center(x+24,y+28,b,18,navy,650)
            for a in range(3):
                t = first.get((b,a))
                color,bg = (gold,sand) if not t else (teal,mint)
                if j==0:
                    require((t is None) == ((b,a) not in first))
                elif (b,a) in [(0,1),(2,2)]:
                    color,bg = blue,pale
                    require(t == (4 if b==0 else 3))
                rect(x+74+110*a,y,102,43,bg,5)
                center(x+125+110*a,y+29,t or '–',21,color,680)
        center(x+225,458,f'{len(first)} of 12 cells     ·     TV = {12-len(first)}/12',19,navy,700)
    line(500,156,500,473,rule,1)
    finish('The two new cells are blue. At wait three, CA and VA reach different trits in the same binary row.')


if __name__ == '__main__':
    records()
    waits()
    verify()
    print('PASS CH23 legal figures | 23.11 and 23.12')
