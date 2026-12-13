"""Reproduce the two-index example and the sharp cumulative budgets in CH09."""
import sys
import ch04_geometry as g
from ch04_geometry import (
    ROOT, arrow, blue, center, dot, grey, line, mint, navy, pale, paper,
    point, rect, require, right, rule, tau, teal, text,
)
from ch09_plate import finish, head, verify
sys.path.insert(0, str(ROOT/'Certificates'))
from ch09_fold import clock, first_step, hor, thresholds


def joined():
    K = Q = 81
    q = K*Q
    D = first_step(Q,9,1)
    w = [(4**(4+3*j)-1)//3 for j in range(K)]
    i,j = 4,72
    x,y = w[i],w[j]
    h,rem = divmod(4*(x+y)+1,3*K)
    require(w[0] == 85 and rem == 0 and ((3*x+1)-D*(3*y+1)) % Q == 0)
    L = (4**(3*K)-1)//(9*K)
    R = -h*pow(4*L*(3*y+1),-1,Q) % Q
    s,t = divmod(R,D)
    I,J = i+K*s,j+K*t
    waits = 3+3*I,4+3*J
    ticks = clock(q)
    c,a = [ticks[hor((4**(v+1)-1)//3) % q] for v in waits]
    lengths = (a-c)%q, (c-a)%q
    costs = [v+n-1 for v,n in zip(waits,lengths)]
    require((D,R,s,t,waits) == (10,12,1,2,(258,706)))
    require((c,a,lengths,costs) == (3494,214,(3281,3280),[3538,3985]))

    head(24, 'Two launches join all 6,561 phases',
         'Start at 1. Three Vs reach 85. From this point, one index selects C and another selects A.',
         'The C ray begins at tick 3494 and the A ray at 214. With 3281 and 3280 consecutive positions, the two arcs fill the wheel once.')
    text(40,170,'LIFT THE TWO INDICES',14,teal,700,sp=1)
    text(40,202,'K = Q = 81',20,navy,600)
    text(185,202,'D = 10',20,navy,600)
    text(293,202,'R = 12 = 10 × 1 + 2',20,navy,600)
    text(40,228,'Use the quotient for C and the remainder for A.',16,grey)
    for k,(letter,formula,wait,color,bg) in enumerate((
        ('C',f'{i} + {K} × {s} = {I}',waits[0],teal,mint),
        ('A',f'{j} + {K} × {t} = {J}',waits[1],blue,pale),
    )):
        yy = 271+62*k
        rect(40,yy-24,485,48,bg,7)
        dot(68,yy,17,color)
        center(68,yy+6,letter,17,paper,700)
        text(101,yy+7,formula,20,color,600)
        arrow(275,yy,309,color)
        text(329,yy+6,f'{3+k} + 3 × {(I,J)[k]} = {wait}',18,color,600)
    text(41,392,'TOTAL Vs ON EACH RAY',14,grey,700,sp=1)
    for k,color in enumerate((teal,blue)):
        text(41,424+35*k,('C','A')[k],19,color,700)
        text(82,424+35*k,f'{waits[k]} + {lengths[k]-1:,} = {costs[k]:,}',19,navy,600)
        text(302,424+35*k,f'{lengths[k]:,} positions',18,color,600)
    line(558,156,558,470,rule)
    cx,cy,r = 764,315,120
    for start,length,color in [(0,lengths[0],teal),(lengths[0],lengths[1],blue)]:
        p = point(cx,cy,r,tau*start/q)
        z = point(cx,cy,r,tau*(start+length)/q)
        g.s.append(f'<path d="M {p[0]} {p[1]} A {r} {r} 0 {int(length>q/2)} 1 {z[0]} {z[1]}" stroke="{color}" stroke-width="32" fill="none"/>')
        dot(*p,6,paper)
    dot(cx,cy-r,6,paper)
    for sign in (-1,1):
        col = blue if sign<0 else teal
        x1 = cx+sign*r
        center(x1,cy+6,'A' if sign<0 else 'C',18,paper,700)
        y1 = cy+sign*21
        line(x1-6,y1-sign*6,x1,y1,paper,2)
        line(x1+6,y1-sign*6,x1,y1,paper,2)
    center(cx,166,f'C begins at tick {c:,}',16,teal,700)
    center(cx,315,f'{q:,}',36,navy,700)
    center(cx,341,'distinct ticks',17,grey)
    center(cx,476,f'A begins at tick {a}',16,blue,700)
    finish('The two arcs meet without overlap. The larger cost sets the common ceiling of 3,985 Vs.')


def budgets():
    wheels = [3**i for i in range(1,7)]
    caps = [thresholds(q,clock(q))[0][1] for q in wheels]
    require(caps == [3,8,19,39,73,154])
    branches = [[hor(x)%27 for x in range(1,82) if x%3 == a] for a in (1,2)]
    require(all(sorted(b) == list(range(27)) for b in branches))
    head(25, 'A full wheel in less than half a turn',
         'Allow one X anywhere between two V runs. The cap bounds their sum and must work from every start.',
         'The sharp caps at moduli 3, 9, 27, 81, 243 and 729 are 3, 8, 19, 39, 73 and 154. At 81, another X gives two births per phase modulo 27.')
    x0,width = 175,302
    text(40,167,'MODULUS',13,grey,700,sp=0.8)
    center(x0+width//2,167,'CAP AS A SHARE OF THE WHEEL',13,grey,700)
    right(563,167,'CAP',13,grey,700)
    for k in range(3):
        x1=x0+width*k/2
        line(x1,205,x1,467,rule if k!=1 else navy,1.3,'4 4')
        center(x1,196,('0','½','1')[k],16,navy if k==1 else grey,700)
    for k,(q,cap) in enumerate(zip(wheels,caps)):
        yy = 225+44*k
        color = teal if 2*cap<q else blue
        if q == 81:
            rect(38,yy-18,94,36,mint,7)
        right(107,yy+6,f'{q}',19,navy,700)
        rect(x0,yy-9,width,18,'#EAF0F2',3)
        rect(x0,yy-9,round(width*cap/q,3),18,color,3)
        right(563,yy+6,f'{cap}',19,color,700)
    line(598,158,598,469,rule)
    center(789,167,'AT THE 39-V CEILING',14,teal,700)
    center(789,207,'81 endpoint phases',22,navy,700)
    center(789,235,'Apply one more X',17,grey)
    for k,(letter,color,bg) in enumerate((('C',teal,mint),('A',blue,pale),('B',grey,'#EAF0F2'))):
        x = 672+117*k
        line(789,251,x,280,rule,2)
        rect(x-50,280,100,66,bg,6)
        center(x,307,f'27 {letter}',19,color,700)
        center(x,331,'blocked' if k==2 else 'births',15,color,500)
        if k<2:
            line(x,346,730,376,color,2)
    rect(628,376,204,44,navy,7)
    center(730,405,'54 births',21,paper,700)
    center(789,452,'One C and one A for every',17,navy,600)
    center(789,474,'phase modulo 27',17,navy,600)
    finish('The first wheel below the halfway mark is 81. The last X costs no additional V.')


joined()
budgets()
verify()
print('PASS | CH09 figures 9.24–25, the 6,561-phase chain and six sharp cumulative caps')
