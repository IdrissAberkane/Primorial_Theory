"""Reproduce the two Chapter 22 plates on translation laws and their cyclic spans."""
from collections import Counter
from math import gcd
from ch04_geometry import center, right, mint, ink, blue, pale, gold, sand, rule, dot
from ch22_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def correlations():
    head(1,'Can three positions survive together?',
         'Forbid zero at 2, 3 and 5. Each row on the left shows the starting residues still available.',
         'The shifts zero, two and four exhaust the starts modulo three. Shifts zero, six and twelve can all survive.')
    line(471,151,471,475)
    for k,H in enumerate(((0,2,4),(0,6,12))):
        y=164+172*k
        text(41,y,'SHIFTS     '+'   ·   '.join(map(str,H)),14,teal,700,sp=1)
        n=1
        for i,q in enumerate((2,3,5)):
            Y=y+30+35*i
            text(43,Y+5,f'mod {q}',16,grey,550)
            keep=[r for r in range(q) if all((r+h)%q for h in H)]
            n*=len(keep)
            for r in range(q):
                X=140+42*r
                fg,bg=(teal,mint) if r in keep else (gold,sand)
                rect(X-18,Y-14,35,28,bg,4)
                center(X,Y+6,r,16,fg,650)
                if r not in keep:
                    line(X-11,Y+9,X+11,Y-9,gold,1.3)
            right(441,Y+6,f'{len(keep)} / {q}',17,navy,600)
        right(441,y+136,f'{n} out of 30 starts survive all three',17,teal if n else gold,650)
        require(n==(0,4)[k])
    line(41,317,442,317)
    text(500,164,'STEP 6     ·     START 1 MODULO 6',14,teal,700,sp=1)
    text(500,199,'Start',15,grey,600)
    right(957,199,'Total',15,grey,600)
    for j in range(8):
        center(581+41*j,199,j,14,grey)
    counts=[]
    for i in range(5):
        a=1+i*6
        y=229+40*i
        center(521,y+6,a,17,navy,600)
        votes=[int(gcd(a+6*j,30)==1) for j in range(8)]
        counts.append(sum(votes))
        for j,v in enumerate(votes):
            x=581+41*j
            rect(x-17,y-15,34,30,mint if v else sand,4)
            center(x,y+6,v,16,teal if v else gold,600)
        right(952,y+6,sum(votes),18,navy,650)
    require(counts==[7,7,6,6,6])
    line(766,206,766,410,blue,1.7,'4 3')
    center(663,431,'One full turn',15,blue,600)
    center(827,431,'Three more',15,blue,600)
    text(500,470,'Each row has six or seven survivors.',16,navy,600)
    finish('Twenty of the thirty starts are ruled out for the whole run by the frozen primes 2 and 3.')


def census():
    head(2,'Which lengths give exactly 26 through 33?',
         'Forbid zero at the primes through 13. Each coloured dot on the left represents one possible window length.',
         'The minimum is 26 from length 154 through 163. The maximum is 33 from 151 through 156. Only lengths 154, 155 and 156 satisfy both tests.')
    p=30030
    flags=[int(gcd(i,p)==1) for i in range(p)]
    xs=[i for i,v in enumerate(flags) if v]
    def span(i,j):
        return xs[(i+j)%len(xs)] + p*((i+j)//len(xs)) - xs[i]
    low=max(span(i,26) for i in range(len(xs)))
    high=max(span(i,27) for i in range(len(xs)))
    first=min(span(i,32) for i in range(len(xs)))
    last=min(span(i,33) for i in range(len(xs)))
    require((low,high,first,last)==(154,164,150,156))
    prefix=[0]
    for v in flags+flags[:157]:
        prefix.append(prefix[-1]+v)
    H={L:Counter(prefix[i+L]-prefix[i] for i in range(p)) for L in range(153,158)}
    require([(min(H[L]),max(H[L])) for L in H]==[(25,33),(26,33),(26,33),(26,33),(26,34)])
    text(41,165,'TESTS FROM THE SURVIVOR SPANS',14,teal,700,sp=1)
    text(660,165,'ATTAINABLE COUNTS',14,teal,700,sp=1)
    line(629,150,629,475)
    X=lambda L:62+37*(L-150)
    for L in range(150,165):
        center(X(L),197,L,14,grey,550)
    for j,(label,sub,c,valid) in enumerate((
        ('Minimum 26','Longest spans of 26 and 27 gaps',teal,lambda L:low<=L<high),
        ('Maximum 33','Shortest spans of 32 and 33 gaps',blue,lambda L:first<L<=last),
        ('Both tests','Exactly three lengths qualify',gold,lambda L:low<=L<high and first<L<=last))):
        y=225+94*j
        hits=[L for L in range(150,165) if valid(L)]
        line(X(150),y,X(164),y,rule,2)
        line(X(hits[0]),y,X(hits[-1]),y,c,3)
        for L in range(150,165):
            dot(X(L),y,8 if valid(L) else 4,c if valid(L) else rule)
        text(45,y+35,label,17,c,650)
        text(201,y+35,sub,16,ink,500)
        bounds=('154 ≤ L < 164','150 < L ≤ 156','154, 155, 156')
        right(587,y+35,bounds[j],16,c,650)
    center(319,480,'L counts consecutive positions. A span counts the steps between hits.',15,grey,500)
    for i,L in enumerate(H):
        center(738+i*48,193,L,15,teal if 154<=L<=156 else grey,650)
    text(657,193,'Length',14,grey)
    for j,n in enumerate(range(34,24,-1)):
        y=218+24*j
        right(695,y+5,n,15,navy,600)
        for i,L in enumerate(H):
            x=738+48*i
            c=blue if n in (25,34) else gold if n==33 else teal
            rect(x-19,y-9,38,18,(c if n in H[L] else pale),3)
    require(H[153][25]==6 and H[157][34]==68)
    text(658,480,'New extremes at 153 and 157',15,blue,650)
    finish('Length 153 still allows 25 survivors at six starts. Length 157 admits 34 survivors at 68 starts.')


if __name__=='__main__':
    correlations()
    census()
    verify()
