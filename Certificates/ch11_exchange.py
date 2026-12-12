"""Finite integer and rational checks for compensated exchanges in Chapter 11."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import isqrt

def check(ok):
    if not ok:
        raise ArithmeticError('Exchange check failed')

def step(x, letter):
    if letter == 'V':
        return 4*x+1
    n = (2 if letter == 'A' else 4)*x-1
    check(n % 3 == 0)
    return n//3

def run(x, word):
    for letter in word:
        x = step(x, letter)
    return x

def verify_shells():
    states = shell_counts = 0
    for z in range(3, 32, 2):
        paths = [(z, 0, 0, 0)]
        vs = defaultdict(set)
        K, V = 4, 10
        while paths:
            x, k, v, c = paths.pop()
            states += 1
            vs[k,c].add(v)
            if v < V:
                paths.append((4*x+1,k,v+1,c))
            if k < K and x % 3:
                is_c = int(x % 3 == 1)
                paths.append((step(x,'C' if is_c else 'A'),k+1,v,c+is_c))
        for k in range(K+1):
            for c in range(k+1):
                m = min(vs[k,c])
                check(m <= 2*k and vs[k,c] == set(range(m,V+1)))
            for r in range(2*V+1):
                observed = {(v,c) for c in range(k+1) for v in vs[k,c] if 2*v+c == r}
                expected = {((r-c)//2,c) for c in range(k+1)
                            if (r-c)%2 == 0 and 2*min(vs[k,c])+c <= r}
                check(expected == observed)
                for v,c in observed:
                    check(7*v+2*c == 2*r+3*v)
                shell_counts += 1
    check(run(7,'CVC') == 49 and run(7,'VAVA') == 51)
    return states, shell_counts

def packet(z,X,T):
    delta = (int(2 if X == 'A' else 1)-z) % 3
    Y = []
    for t in range(T+1):
        a = run(z,'V'*t)
        if a % 3 != (2 if X == 'A' else 1):
            continue
        check(t == delta+3*len(Y))
        y = run(step(a,X),'V'*(T-t))
        check((3*y+1)*3 == (2 if X == 'A' else 4)*(4**T*(3*z+1)-4**(T-t)))
        Y.append(y)
    check(Y == sorted(set(Y)))
    return Y

def qweight(j, B):
    z = B * 64**j
    return F(z,z-1)

def verify_phases():
    pts = pairs = responses = 0
    for z in (3,5,7,9,11,13,17,31,43):
        for X in 'AC':
            delta = ((2 if X=='A' else 1) - z) % 3
            B=(3*z+1)*4**delta
            for T in (0,1,2,4,8,11,16,24,30,50,80,97):
                ys=packet(z,X,T)
                N=len(ys)
                pts+=N
                weights=[qweight(j,B) for j in range(N)]
                for i,y in enumerate(ys):
                    for j in range(i):
                        d,e=i-j,y-ys[j]
                        while d%3 == 0:
                            check(e%3 == 0)
                            d,e=d//3,e//3
                        check(e%3 != 0)
                        pairs+=1
                if N < 2:
                    continue
                for q in (3,9,27):
                    W=[sum(weights[j::q]) for j in range(min(q,N))]
                    check(all(l>r for l,r in zip(W,W[1:])))
                    W2=[sum(x*x for x in weights[j::q]) for j in range(min(q,N))]
                    check(all(W2[j]*W[j+1]>W[j]*W2[j+1] for j in range(len(W)-1)))
                    r=N%q
                    G=sum(weights)-N
                    for j, mass in enumerate(W):
                        excess=sum(v-1 for v in weights[j::q])
                        check(q*mass-sum(weights)==q*((j<r)+excess)-r-G)
                    responses+=1
    return pts, pairs, responses

def weight9(j,B):
    """Enclose (1 - 1/(B 64^j))^(-9/8) by a dyadic interval."""
    r=qweight(j,B)**9
    scale=2**65
    z=r.numerator*scale**8//r.denominator
    root=isqrt(isqrt(isqrt(z)))
    lo,hi=F(root,scale),F(root+1,scale)
    check(lo**8<=r<hi**8)
    return lo,hi

def shares9():
    # Physical formula at T=24, root 5 and letter A.
    ys=packet(5,'A',24)
    check([y%9 for y in ys]==[0,5,1,6,2,7,3,8,4])
    weights=[weight9(j,16) for j in range(len(ys))]
    labels=[]
    for i,nominal in enumerate([338824,330648,330529]):
        low=sum(a for a,b in weights[i::3])/sum(b for a,b in weights)
        high=sum(b for a,b in weights[i::3])/sum(a for a,b in weights)
        check(F(2*nominal-1,2000000)<low<=high<F(2*nominal+1,2000000))
        labels.append(nominal)
    return labels

def verify_threshold():
    checks=0
    for N in (2,3,9,27,81,243):
        for d in (0,1,2,3):
            # Weight exponent is 64d. The 64th root of the entrance
            # weight is rational, so no fractional powers are needed.
            b=16
            Hroot=qweight(0,b)**d
            W=Hroot**64+N-1
            # Convexity yields f_j - 1 <= (f_1 - 1) 64^(1-j).
            e1=qweight(1,b)**(64*d)-1
            check(0<=e1<=Hroot-1)
            rem=e1*F(64,63)*(1-F(1,64**(N-1)))
            check(rem<=F(64,63)*(Hroot-1))
            check((Hroot-1)**64*N**63<=W**64)
            checks+=1
    return checks

if __name__ == '__main__':
    print('PASS | exact exchange addresses and height shells', *verify_shells())
    print('PASS | exchange positions, isometries, phase response rows', *verify_phases())
    print('PASS | shares in millionths and finite crossover bounds',shares9(),verify_threshold())
