"""Reproduce the spectral plates in CH04. Rounded labels use evaluated finite sums."""
from math import sin, cos, pi, tau, sqrt, prod
import sys
from ch04_geometry import (head, finish, files, require, ROOT, label, center, text, right,
                           line, rect, dot, ring, navy, grey, teal, mint, blue, pale,
                           gold, sand, violet, lilac, paper, rule, ink)


def energy(k, m, length):
    """Use integer tests for removable singularities and full cancellation."""
    if k % m == 0:
        return 1.
    if (k*length) % m == 0:
        return 0.
    return (sin(pi*k*length/m)/(length*sin(pi*k/m)))**2


def weights(r):
    return [energy(3+7*n, 7*r, r) for n in range(r)]


def rows():
    head(6, 'One old frequency, three extensions',
         'From 5 to 15. Each cell gives a squared coefficient. The old mode is in the middle column.',
         'The two grids give every Fourier energy for six and eight consecutive observations. Each row has three values and a total. The constant contributes one in each grid.')
    for j,L in enumerate((6,8)):
        x=42+478*j
        label(x,166,('COMPLETE    /    L = 6','INCOMPLETE    /    L = 8')[j],(teal,blue)[j])
        for i,t in enumerate(('h','ℓ = −1','ℓ = 0','ℓ = 1','Total')):
            center(x+[15,91,179,267,373][i],204,t,16,grey,600)
        total=0
        for i,h in enumerate((0,1,2,-2,-1)):
            y=216+i*43
            center(x+15,y+25,str(h).replace('-','−'),19,navy,600)
            es=[energy(3*h+5*g,15,L) for g in (-1,0,1)]
            for a,E in enumerate(es):
                X=x+91+88*a
                c,bg=(gold,sand) if a==1 else ((teal,mint),(blue,pale))[j]
                rect(X-42,y,84,38,bg,4)
                center(X,y+24,f'{E:.4f}' if 0<E<1 else int(E),16,c,600)
                if E>0:rect(X-38,y+32,76*E,3,c,1)
            center(x+373,y+25,f'{sum(es):.4f}',17,navy,600)
            total+=sum(es)
        require(abs(total-15/L)<1e-10)
        line(x,440,x+418,440)
        text(x,470,'All modes including the constant',16,ink)
        center(x+373,471,['5/2','15/8'][j],22,navy,700)
    line(491,157,491,476)
    finish('Subtract one from the full sum to get the discrepancy energy. Values in the grid are rounded.')


def chord():
    head(7,'Three branch weights trace a single chord',
         'Take D = 7, R = 3 and h = 1. The inherited angle is 3/7 of a turn.',
         'The three branch probabilities are about 33.3, 56.1 and 10.6 percent. Their moments divide the chord from 1 to the point three sevenths of a turn around the unit circle into three equal segments.')
    label(44,168,'FRACTION OF ROW ENERGY')
    label(557,168,'ANGULAR MOMENTS',blue)
    W=weights(3)
    require(abs(sum(W)-1)<1e-12)
    for i,t in enumerate((-1,0,1)):
        y=215+i*78
        text(45,y+9,'n = '+str(t).replace('-','−'),18,ink,600)
        rect(120,y-13,274,29,'#EBEFED',4)
        col=[blue,teal,violet][i]
        rect(120,y-13,W[t]*445,29,col,4)
        right(478,y+9,f'{W[t]:.2%}',18,col,700)
    text(44,447,'Collision probability',17,grey)
    right(478,447,f'{sum(v*v for v in W):.4f}',20,navy,700)
    line(508,157,508,474)
    x,y,r=742,327,133
    ring(x,y,r,rule,2)
    line(x-159,y,x+159,y,rule)
    line(x,y-r-12,x,y+r+12,rule)
    a=tau*3/7
    end=(x+r*cos(a),y-r*sin(a))
    line(x+r,y,*end,blue,3)
    for j in range(4):
        z=sum(v*complex(cos(tau*j*(3/7+i)/3),sin(tau*j*(3/7+i)/3)) for i,v in enumerate(W))
        X,Y=x+r*z.real,y-r*z.imag
        require(abs(z-((3-j)+j*complex(cos(a),sin(a)))/3)<1e-12)
        dot(X,Y,6,teal if j in (0,3) else blue)
        center(X+[-1,0,0,-12][j],Y+[-17,-18,-18,-19][j],'j = '+str(j),16,navy,600)
    text(892,333,'1',18,teal,600)
    right(599,280,'e(3/7)',17,teal,600)
    finish('Unequal branch weights produce equally spaced moments. The interior points divide the chord into thirds.')


def reversal():
    head(8,'One extra integer changes the strongest wave',
         'A single row from 7 to 21. Compare the first six and first seven integers starting at zero.',
         'For L equal to six, positive three has the largest squared coefficient. For L equal to seven it vanishes, and negative four wins. Both panels have the same energy scale.')
    for col,L in enumerate((6,7)):
        x=102+470*col
        label(x,168,('L = 6    /    COMPLETE','L = 7    /    INCOMPLETE')[col],(teal,blue)[col])
        for v in range(6):
            Y=416-43*v
            line(x,Y,x+364,Y,rule)
            right(x-11,Y+5,f'{v/100:.2f}',14,grey)
        vals=[energy(k,21,L) for k in (-4,3,10)]
        require(vals.index(max(vals))==(1 if L==6 else 0))
        for i,(k,e) in enumerate(zip((-4,3,10),vals)):
            X=x+61+121*i
            h=e*4300
            c=(blue,teal,violet)[i]
            rect(X-32,416-h,64,h,c,3)
            if not e: ring(X,416,5,teal)
            center(X,405-h,f'{e:.5f}' if e else 'zero',16,c,700)
            center(X,445,f'{k:+}'.replace('-','−'),20,c,700)
        center(x+181,478,'Signed frequency modulo 21',15,grey)
    line(498,158,498,474)
    finish('At length 7 the +3 branch sums a complete seven-point circle. Only the −4 and +10 branches survive.')


def sign_product():
    head(9,'The incomplete rows share a sign correction',
         'Signed first moments at D = 7, R = 3. Use h = 1, 2, 3 and let the interval grow from six to eight.',
         'Across the three lengths, the signs of the first column are positive, negative, negative. The scaled product divided by square root of seven changes from minus one to plus one and stays there.')
    for X,t in zip((86,239,434,629,867),('L','h = 1','h = 2','h = 3','Scaled product / √7')):
        center(X,180,t,17,grey,600)
    for i,L in enumerate((6,7,8)):
        Y=205+82*i
        center(86,Y+39,L,25,navy,700)
        vals=[]
        for h in range(1,4):
            X=239+195*(h-1)
            z=sum(energy(3*h+7*n,21,L)*sin(tau*(3*h+7*n)/21) for n in range(3))
            vals.append(z)
            c,bg=(teal,mint) if z>0 else (blue,pale)
            rect(X-92,Y,184,63,bg,6)
            center(X,Y+39,f'{z:+.5f}'.replace('-','−'),22,c,600)
        p=prod(vals)*((2 if L==6 else 1)*L**2/3)**3/sqrt(7)
        require(abs(p-(-1 if L==6 else 1))<1e-11)
        rect(784,Y,166,63,navy,6)
        center(867,Y+40,'−1' if p<0 else '+1',26,paper,700)
    text(44,477,'The complete row uses (2L² / 3)³. The two incomplete rows use (L² / 3)³.',18,ink,500)
    finish('The two possible fibre lengths are 2 and 3. Their boundary factor is the sign of 2 × 2 × 3 modulo 7.')


def splitting():
    head(10,'Three parent branches split into six',
         'Follow the same restriction k = 3 modulo 7. Doubling both the radix and the interval preserves each sum.',
         'The children of parent n are n and n plus three. Each parent probability is the sum of its two child probabilities, even though the old CRT label changes.')
    p,c=weights(3),weights(6)
    require(all(abs(p[i]-c[i]-c[i+3])<1e-12 for i in range(3)))
    for i,(col,bg) in enumerate([(teal,mint),(violet,lilac),(blue,pale)]):
        X=195+305*i
        for s in (0,1):
            n=i+3*s
            x=X+73*(2*s-1)
            line(X,275,x,362,col,2)
            rect(x-65,353,130,69,bg,7)
            center(x,378,'label '+str(n),15,col,600)
            center(x,406,f'{c[n]:.2%}',21,col,700)
        rect(X-96,199,192,79,col,8)
        center(X,227,'n = '+str(i),17,paper,500)
        center(X,260,f'{p[i]:.2%}',25,paper,700)
        rect(X-137,436,274,6,bg,2)
        rect(X-137,436,274*c[i]/p[i],6,col,2)
    label(43,171,'R = 3     /     OLD CRT FREQUENCY  1',grey)
    label(43,479,'R = 6     /     OLD CRT FREQUENCY  4',grey)
    finish('Each lower bar shows the first child’s share of its parent. The percentages refer to the full row.')


def folded():
    head(11,'One integer distribution at two resolutions',
         'The angle stays at 3/7. Each dot belongs to its residue class modulo three, shown by colour.',
         'A finite view of the squared sinc weights on all integers. The three exact folded weights are about 56.1, 10.6 and 33.3 percent. Folding at six resolves each one into two.')
    pal=[(teal,mint),(violet,lilac),(blue,pale)]
    label(40,166,'INTEGER WEIGHTS   /   LOGARITHMIC HEIGHT',grey)
    from math import log10
    for e in range(4):
        y=191+53*e
        line(100,y,955,y,rule)
        right(86,y+4,('1','0.1','0.01','0.001')[e],14,grey)
    for n in range(-8,9):
        x=123+50*n+400
        v=(sin(pi*(3/7+n))/(pi*(3/7+n)))**2
        y=191-53*log10(v)
        c=pal[n%3][0]
        line(x,y,x,363,c,2)
        dot(x,y,5,c)
        center(x,383,str(n).replace('-','−'),15,c,600)
    p,t=weights(3),weights(6)
    for j,(r,v) in enumerate([(3,p),(6,t)]):
        y=398+45*j
        text(43,y+23,'R = '+str(r),16,navy,600)
        dx=825/r
        for i,k in enumerate(range(3) if r==3 else (0,3,1,4,2,5)):
            col,bg=pal[k%3]
            rect(108+dx*i,y,dx-4,33,bg,4)
            center(106+dx*(i+.5),y+23,f'{k}   ·   {v[k]:.2%}',16,col,600)
    finish('The displayed integer range is finite. Both folded rows include the full tails and use the exact finite kernel.')


if __name__ == '__main__':
    for plate in (rows,chord,reversal,sign_product,splitting,folded):
        plate()
    require(len(files)==6)
    for name,val in files.items():
        path=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val,encoding='utf-8')
        require(path.read_text(encoding='utf-8')==val)
    print('PASS | 6 Chapter 4 spectral plates reproduced from finite formulas')
