"""Reproduce the exact singleton variances, comparison curve and full translated census."""
from collections import Counter
from math import exp, gcd, log, prod
from ch04_geometry import (rect, line, text, center, right, dot, navy, grey, teal,
                           mint, blue, pale, gold, sand, require)
from ch22_plate import head, finish, verify


def profile():
    p = 43
    qs = [q for q in range(2,p+1) if all(q%k for k in range(2,q))]
    P,U = prod(qs),prod(q-1 for q in qs)
    ds = [(1,1)]
    for q in qs:
        ds = [(D*k,w*j) for D,w in ds for k,j in ((1,q-2),(q,1)) if j]
    require(sum(w for _,w in ds)==U)
    def score(L):
        num = sum(w*(L%D)*(D-L%D)*(P//D) for D,w in ds)
        return num/(P*L*U)
    c = exp(-0.57721566490153286)
    def limiting(u):
        return 1-c*(u if u<=1 else 2*u-1-u*log(u))
    head(5,'Variance divided by the expected count',
         'The horizontal axis measures length in powers of the prime cutoff. Each point averages all translations.',
         'The limiting variance profile falls from one to about 0.094 between exponents zero and two. '
         'The sampled normalized variances at cutoff 43 fall below this limiting curve.')
    line(77,161,111,161,teal,3)
    text(122,167,'Limiting tail',17,navy,600)
    dot(312,161,4.2,gold)
    text(325,167,'Exact at cutoff 43',17,navy,600)
    right(954,167,'Two powers of the cutoff  ·  0.09397 in the limit',16,navy,600)
    left,width,base,height = 80,860,430,235
    def X(u):return round(left+u*width/2,3)
    def Y(v):return round(base-v*height,3)
    for i, label in enumerate(('0','¼','½','¾','1')):
        line(left,Y(i/4),left+width,Y(i/4))
        right(65,Y(i/4)+6,label,17,grey,550)
    for i, label in enumerate(('0','½','1','1½','2')):
        line(X(i/2),base,X(i/2),base-height)
        center(X(i/2),454,label,16,grey)
    for i in range(80):
        a,b=i/40,(i+1)/40
        line(X(a),Y(limiting(a)),X(b),Y(limiting(b)),teal,3)
    lengths = sorted({round(p**(i/60)) for i in range(121)})
    require(lengths[0]==1 and lengths[-1]==p*p and p in lengths)
    for L in lengths:
        v=score(L)
        require(0<=v<=1)
        dot(X(log(L)/log(p)),Y(v),3.1,gold)
    center(510,483,'Exponent     log L / log p',16,navy,600)
    finish('At length one, the normalized variance is exactly one minus the survival probability.')


def histogram():
    P, L = 30030, 156
    good=[int(gcd(a,P)==1) for a in range(P)]
    c=sum(good[:L])
    freq=Counter()
    for a in range(P):
        freq[c]+=1
        if a==14:
            designated=c
        c+=good[(a+L)%P]-good[a]
    require(designated==33 and list(sorted(freq))==list(range(26,34)))
    avg=sum(v*n for v,n in freq.items())/P
    require(abs(avg-2304/77)<1e-10)
    head(6,'All 30,030 placements of the Legendre window',
         'With primes through 13 and 156 consecutive positions, the number of survivors ranges from 26 to 33.',
         'A histogram of every translated count. The mean is about 29.92. The chosen Legendre interval '
         'has the largest count, 33, which occurs for 348 placements.')
    rect(44,153,16,16,teal,3)
    text(72,167,'Number of starts',17,navy,600)
    rect(290,153,16,16,gold,3)
    text(318,167,'Count on 14 through 169',17,navy,600)
    right(955,167,'Mean   29.922       Standard deviation   1.210',17,navy,600)
    base, scale = 418, 208/max(freq.values())
    line(40,base,960,base)
    for i in sorted(freq):
        x=100+114*(i-26)
        y=round(scale*freq[i],3)
        color=gold if i==designated else teal
        rect(x-37,base-y,74,y,color)
        center(x,base-y-11,f'{freq[i]:,}',17,color,650)
        center(x,base+29,i,20,navy,650)
    center(500,482,'Survivors in 156 positions',16,navy,600)
    finish('At this cutoff, 348 starts attain the largest count, including the Legendre starting point at 14.')


if __name__ == '__main__':
    profile()
    histogram()
    verify()
