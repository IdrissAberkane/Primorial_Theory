"""CH05. Finite tests of grouping, exponents, partial endpoints and joint phases."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, factorial
from cmath import exp, pi

def require(test, *msg):
    if not test:
        raise ArithmeticError(msg)

def check_cells():
    stats = Counter()
    for J, K in product((1, 2, 4, 8, 16, 23), (2, 3, 5, 10, 17, 29, 48)):
        points = list(product(range(J, 2*J), range(K, 2*K)))
        total = sum(gcd(*a) for a in points)
        bound = 4*J*K*sum(Q(1,d) for d in range(1,2*min(J,K)+1))
        require(total <= bound, 'harmonic bound')
        for P in sorted({Q(1), Q(K), Q(K,2), Q(K+1,3), Q(3,2)}):
            groups = defaultdict(list)
            for h, l in points:
                groups[Q(h*K*K,l)//P].append((h,l))
            require(len(groups) <= 1+2*J*K/P)
            counts = Counter()
            stats['grids'] += 1
            for pts in groups.values():
                for h,l in pts:
                    g = gcd(h,l)
                    by_det = defaultdict(list)
                    for u,v in pts:
                        j = h*v-u*l
                        require(abs(j)<4*P and j%g==0)
                        by_det[j].append((u,v))
                        counts[j] += 1
                        stats['pairs'] += 1
                        stats['collision' if j==0 else 'separated'] += 1
                    for partners in by_det.values():
                        a,b = partners[0]
                        require(len(partners)<=g, 'spacing',h,l,partners)
                        for u,v in partners:
                            t,r=divmod(u-a,h//g)
                            require(r==0 and v-b==t*(l//g), 'Bézout step')
            require(max(counts.values())<=total)
    print('EXACT | fraction cells',dict(stats))

def check_correlation():
    # Directly compare the inner squared sum with an independent pair expansion.
    cases=pairs=0
    worst=0.
    for n,J,K,M,P in product((97,121,209,997),(1,3,4),(5,8,10),(10,16),(1,3,5)):
        for y,z in ((M*K,2*M*K-1),(M*K+3, M*K+M//2), (M*K+K,2*M*K+5)):
            g=defaultdict(list)
            for h,l in product(range(J,2*J),range(K,2*K)):
                g[(h*K*K)//(l*P)].append((h,l))
            def coeff(h,l):
                return complex((h%3)-1, h%2)*(l%5-2)
            def root(a,b):
                return exp(2j*pi*(a%b)/b)
            for pts in g.values():
                direct=sum(abs(sum(coeff(h,l)*root(n*h,m*l)
                              for h,l in pts if y<m*l<=z))**2 for m in range(M,2*M))
                folded=0j
                for (h,l),(u,v) in product(pts,repeat=2):
                    lo=max(M,y//min(l,v)+1)
                    hi=min(2*M-1,z//max(l,v))
                    j=h*v-u*l
                    phase=sum(root(n*j,m*l*v) for m in range(lo,hi+1))
                    folded+=coeff(h,l)*coeff(u,v).conjugate()*phase
                    pairs+=1
                error=abs(direct-folded)/max(1,direct)
                worst=max(error,worst)
                require(error<2e-10, 'product intersection')
                cases+=1
    print(f'FLOAT | {cases} grouped squares, {pairs} ordered pairs, max scaled error {worst:.3g}, tolerance 2e-10')

def check_joint():
    # First nonzero term dominates for sufficiently large bases, even after shifting.
    count=0
    for A in range(1,5):
        for hs in product(range(-2,3),repeat=A):
            if not any(hs):
                continue
            r=next(i for i,h in enumerate(hs) if h)+1
            for d in (0,1,2,5,9):
                for a,b in ((31,32),(37,68),(100,101)):
                    def term(s):
                        return Q(hs[s-1]*factorial(s+d-1),factorial(s-1)*29**(s+d))
                    for shift in (0,1):
                        z=[term(s)*(Q(1,a**s)-shift*Q(1,b**s)) for s in range(r,A+1)]
                        require(2*sum(map(abs,z[1:]))<abs(z[0]))
                        count+=1
    print(f'EXACT | {count} mixed reciprocal derivatives including shifted phases')

if __name__=='__main__':
    gamma=Q(30,41)
    require(1-gamma==11*gamma/30==Q(11,41))
    require(61*gamma/120-(1-gamma)==Q(17,164))
    require(2+(1-gamma)/2==Q(175,82))
    print('EXACT | logarithmic powers in (19) and (20)')
    check_cells()
    check_correlation()
    check_joint()
    print('PASS | CH05 cells and joint phases')
