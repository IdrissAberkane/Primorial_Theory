"""Figures 10.14–10.16. Signed laps, exact multiplicity law and uniform V waits."""
from collections import Counter
from fractions import Fraction as F
from math import prod

from ch04_geometry import (paper, teal, grey, navy, rect, text, line, require,
                           blue, pale, gold, sand, mint, rule, center, dot)
from ch10_plate import head, finish, verify

colours = (teal, blue, gold)


def right(x, y, val, size=16, c=navy, bold=500):
    text(x, y, val, size, c, bold, 'end')


def heading(x, y, val, c=teal):
    text(x, y, val, 14, c, 700, sp=1)


def lap(k):
    """Integer x phases in the same V tick order from 1, adding each reference once."""
    q = 3**k
    order, x = [], 1
    for _ in range(q):
        order.append(x)
        x = (4*x+1) % q
    require(len(set(order))==q and x==1)
    out = []
    for root in (1, -1):
        mass = Counter({root % q: 1})
        depth = Counter()
        x = root
        # The extra trit also decides whether the run continues beyond depth k.
        modulus = 3*q*q
        for t in range(1, q+1):
            x = (4*x+1) % modulus
            a = x
            trit = x % 3
            j = 0
            while trit and a % 3 == trit:
                j += 1
                require(j<=k)
                mult = 2 if trit==2 else 4
                a = (mult*a-1)//3
                mass[a % q] += 1
                depth[j,trit] += 1
        require(all(depth[j,b]==q//3**j for j in range(1,k+1) for b in (1,2)))
        counts = [mass[u] for u in order]
        require(sum(counts)==q)
        out.append(counts)
    return order, out


def small():
    order, hist = lap(3)
    require([sum(c>0 for c in row) for row in hist]==[22,18])
    require([max(row) for row in hist]==[3,3] and order[13]==26)
    head(14, 'Two laps on the same 27 ticks',
         'Each stack counts pure prefixes at one phase. Each root contributes one extra label of its own.',
         'Read both signs from tick zero at residue one. The upper lap occupies 22 phases, '
         'the lower lap 18 phases. Empty positions carry zeroes. The residue is printed below each tick.')
    heading(40,166,'ROOT +1')
    right(960,166,'22 occupied    /    5 empty',17,teal,700)
    heading(40,470,'ROOT −1',blue)
    right(960,470,'18 occupied    /    9 empty',17,blue,700)
    for x in (94,95+27*32):
        line(x,287,x,345,rule)
    for i,y in enumerate((290,318)):
        rect(96,y,27*32-1,26,navy if i==0 else pale)
    right(85,309,'Tick',15,navy,600)
    right(85,337,'x',15,blue,600)
    for i,u in enumerate(order):
        x = 112+32*i
        center(x,309,i,14,paper,600)
        center(x,337,u,14,navy,500)
        for side,row in enumerate(hist):
            c = colours[side]
            sign = 2*side-1
            base = 351 if side else 283
            n = row[i]
            if n==0:
                dot(x,base+sign*13,10,sand)
                center(x,base+sign*13+5,0,14,gold,600)
            else:
                for j in range(n):
                    y = base+sign*(12+23*j)
                    rect(x-12,y-10,24,20,c,3)
                center(x,base+sign*(14+23*n)+5,n,15,c,700)
    for y in (283,351):
        line(95,y,960,y,rule)
    finish('Each family has 27 labels. The three-label peak is at tick 11 for +1 and tick 19 for −1.')
    require([row.index(3) for row in hist]==[11,19])


def limiting_law(d=32):
    """Coefficients of the product of squared Bernoulli factors, in exact units."""
    coeff = [1]
    den = 1
    for i in range(1,d+1):
        b = 3**i
        for _ in range(2):
            coeff = [(b-1)*a+c for a,c in zip(coeff+[0],[0]+coeff)]
            den *= b
    require(den==sum(coeff)==3**(d*(d+1)))
    require(coeff[0]==prod((3**j-1)**2 for j in range(1,d+1)))
    require(sum(j*c for j,c in enumerate(coeff))*3**d==(3**d-1)*den)
    # Omitted levels have expected count 3^(-d), bounding every class error.
    return [F(n,den) for n in coeff[:5]+[sum(coeff[5:])]], F(1,3**d)


def decimal(x,n):
    """Round a nonnegative rational to n decimals using integer arithmetic."""
    require(x>=0)
    a,b = divmod(int(x*10**n+F(1,2)),10**n)
    return str(a)+'.'+str(b).zfill(n)


def occupancy(hist):
    q = 3**10
    dist = []
    for row in hist:
        counts = Counter(min(x,5) for x in row)
        require(len(row)==q and sum(counts.values())==q)
        dist.append([F(counts[i],q) for i in range(6)])
    require([[int(x*q) for x in row] for row in dist]==
            [[18465,25460,12144,2646,308,26],[18588,25212,12270,2658,288,33]])
    limit, tail = limiting_law()
    for x in limit:
        require(decimal(100*(x-tail),3)==decimal(100*(x+tail),3))
    require(decimal(100*(limit[0]-tail),7)==decimal(100*(limit[0]+tail),7)=='31.3741223')
    dist.append(limit)
    head(15, 'How many labels share a phase?',
         'At ten trits, each root supplies 59,049 labels for 59,049 cells. The bars show the share of cells.',
         'The two empirical occupancy histograms approach one law. The empty shares are '
         '31.271 percent and 31.479 percent. The limiting share is 31.3741223 percent. '
         'The last bin includes all counts from five upwards.')
    heading(40,168,'SHARE OF CELLS')
    for j,(label,x) in enumerate(zip(['Root +1','Root −1','Limit'],[635,755,875])):
        rect(x,154,15,15,colours[j],2)
        text(x+23,168,label,16,colours[j],700)
    xx = [204+136*i for i in range(6)]
    rect(139,183,130,307,'#FFF1E6',5)
    y0 = 341
    scale = 340
    for a in range(0,41,10):
        y = y0-int(scale*a/100)
        line(132,y,956,y,rule)
        right(117,y+5,str(a)+'%',14,grey)
    for i,x in enumerate(xx):
        for j,row in enumerate(dist):
            v = row[i]
            h = round(float(scale*v),5)
            rect(x-43+30*j,round(y0-h,5),26,h,colours[j])
        center(x,368,(i if i<5 else '5+'),17,navy,700)
    right(117,368,'Labels',15,grey,600)
    line(40,381,960,381,rule)
    for j,row in enumerate(dist):
        y = 406+33*j
        rect(43,y-12,13,13,colours[j],2)
        text(66,y,['Root +1','Root −1','Limit'][j],16,colours[j],700)
        for i,x in enumerate(xx):
            center(x,y,decimal(100*row[i],3)+'%',17,colours[j],700 if i==0 or j==2 else 500)
    finish('Both roots approach the same law. The limiting share of empty cells is 31.3741223%.')


def mean_square(row,T):
    q = len(row)
    total = sum(row[-T:])
    squares = 0
    check_mass = 0
    for j,c in enumerate(row):
        total += c-row[j-T]
        squares += (total-T)**2
        check_mass += total
    require(check_mass==T*q)
    return F(squares,q*T*T)


def waiting(hist):
    times = (1,2,4,8,16,32,64)
    values = [[mean_square(row,t) for t in times] for row in hist]
    require([[int(x*t*t*len(hist[0])) for x,t in zip(row,times)] for row in values]==
            [[44390,89194,180064,364248,723276,1420398,2839898],
             [44666,89632,180076,361854,723548,1456026,2927398]])
    values.append([F(3,4*t) for t in times])
    head(16, 'Uniform waits reduce the mean square error',
         'Each label spreads evenly over waits from 0 to T − 1. The table uses all 59,049 phases at ten trits.',
         'The left table compares the mean squared deviations of the two launch densities from one '
         'to the fixed-T limit three over four T. The chart multiplies each error by T, '
         'giving a horizontal limiting line at three quarters.')
    heading(40,169,'MEAN SQUARE DENSITY ERROR')
    xcols=[73,192,314,438]
    center(xcols[0],208,'T',16,grey,700)
    for j,name in enumerate(('Root +1','Root −1','3 / (4T)')):
        right(xcols[j+1],208,name,16,colours[j],700)
    for i,t in enumerate(times):
        y=241+i*36
        if not i%2:
            rect(40,y-23,416,33,'#EAF0F0',3)
        center(xcols[0],y,t,16,navy,700)
        for j,row in enumerate(values):
            right(xcols[j+1],y,decimal(row[i],6),16,colours[j],600)
    line(481,156,481,476,rule)
    heading(512,169,'ERROR MULTIPLIED BY T')
    for i,c in enumerate(colours[:2]):
        x=654+i*111
        if i==0:
            dot(x,202,5,c)
        else:
            rect(x-5,197,10,10,c)
        text(x+13,207,['Root +1','Root −1'][i],15,c,600)
    line(872,202,897,202,gold,2,'5 3')
    text(903,207,'Limit',15,gold,600)
    def ypos(z):
        return round(425-6100*float(z-F(3,4)),3)
    for i in range(75,79):
        y=ypos(F(i,100))
        line(577,y,955,y,gold if i==75 else rule,2 if i==75 else 1,'5 3' if i==75 else '')
        right(565,y+5,decimal(F(i,100),2),15,gold if i==75 else grey)
    for i,t in enumerate(times):
        center(586+i*60,456,t,15,navy,600)
    right(565,456,'T',15,grey,600)
    for j,row in enumerate(values[:2]):
        pts=[(586+i*60,ypos(x*t)) for i,(x,t) in enumerate(zip(row,times))]
        require(all(240<=y<=425 for x,y in pts))
        for (x,y),(a,b) in zip(pts,pts[1:]):
            line(x,y,a,b,colours[j],2)
        for x,y in pts:
            if j==0:
                dot(x,y,6,teal)
            else:
                rect(x-4,y-4,8,8,blue)
    finish('For every fixed T, the limit as precision grows is 3 / (4T). Doubling T halves this limiting error.')


if __name__ == '__main__':
    small()
    _,both = lap(10)
    occupancy(both)
    waiting(both)
    verify()
    print('PASS | Two signed laps at 27 and 59049 cells, 32 exact levels and 14 uniform wait errors')
