"""CH04.PROP005 and THM008. Exact clock lifts, gaps, modular corrections, orthogonality."""
from collections import Counter
from math import gcd
from ch04_midpoint import phase


def run(k, m):
    q = 3**k
    launch = (q-1)//2 if m == 2 else q
    x = (pow(4, launch+1, 3*q*q)-1)//3
    ps = [launch % q]
    for _ in range(k):
        x, res = divmod(m*x-1, 3)
        assert not res
        ps.append(phase(x, k))
    assert (m*x-1) % 3 and len(set(ps)) == k+1
    return ps


def gap(ps, q):
    a = sorted(ps)
    return max(y-x for x,y in zip(a, a[1:]+[a[0]+q]))


def eta(m, t):
    b, nu = (-2, 2) if m == 2 else (4, 1)
    n = 3**t
    unit, res = divmod(1-pow(b,n,3*n*n),3*n)
    assert not res and unit % 3
    return unit*pow(2*nu,-1,n) % n


def labels():
    # Keep the actual integers, with no division of a residue on the q-wheel.
    assert 121 % 3 == 1 and (2*121-1) % 3 and (4*121-1) == 3*161
    for m, k, t, ticks, residues in (
            (2, 5, 121, [121,202,175,157,91,53], [242,80,215,62,203,135]),
            (4, 3, 27, [0,9,21,25], [1,10,22,20])):
        q = 3**k
        x = (4**(t+1)-1)//3
        if m == 2:
            assert x % (3*q) == 485 and ((2*x-1)//3) % q == 80
        for j, (tick,z) in enumerate(zip(ticks,residues,strict=True)):
            assert x % q == z == ((4**(tick+1)-1)//3) % q
            if j < k:
                x, rem = divmod(m*x-1,3)
                assert rem == 0
    x = 485
    last = 121
    for p,d in zip([121,202,175,238,64,170], [0,81,-27,63,69,106], strict=True):
        assert phase(x,5) == p and (p-last+121) % 243-121 == d
        last = p
        if p != 170:
            x,rem = divmod(2*x-1,3)
            assert rem == 0
    assert x == 63 and x % 3 == 0
    print('PASS | five signed moves from 485')
    print('PASS | 10 pairs of tick and residue labels checked on the actual integers')


def positions():
    total = early = corrected = 0
    for m in (2,4):
        for k in range(1,37):
            q = 3**k
            ps = run(k,m)
            total += k
            if (m,k) == (2,5):
                assert ps == [121,202,175,157,91,53]
                assert gap(ps,q) == gap(ps[1:],q) == 94
            if (m,k) == (4,3):
                assert ps == [0,9,21,25]
                assert gap(ps,q) == gap(ps[1:],q) == 12
            if m == 4 and k >= 3:
                assert gap(ps[:3],q)*9 == 4*q
            if m == 4 and k >= 7:
                assert gap([ps[i] for i in [1,2,4]],q)*9 == 4*q
            if m == 2 and k >= 9 and k % 6 == 3:
                j = (k+3)//2
                assert gap([ps[i] for i in [1,2,j]],q)*2 < q
            for j in range(1,k+1):
                r,t = k-j, 2*j-k-1
                L = ps[0] + m**j * 3**r // (2 if m==2 else 1)
                if t <= 0:
                    assert ps[j] == L % q
                    early += 1
                elif r >= t:
                    assert (ps[j]-L-eta(m,t)*m**(2*j)*3**(2*r+1)) % q == 0
                    corrected += 1
    print(f'PASS | {total} moves, {early} early positions, {corrected} corrected positions')


def orthogonality():
    # A complete residue count modulo 3^s. Equal multiplicities on all three
    # lifts modulo 3^s of each occupied class modulo 3^(s-1) imply exact zero.
    tests = 0
    for m in (2,4):
        M=m*m
        for t in range(1,6):
            for d in (1,2):
                u=t+2*d
                c=eta(m,u)*M**d - 9**d*eta(m,t)
                assert c % 3
                for v in range(1,t,2):
                    a=eta(m,v+2*d)*M**d - 9**d*eta(m,v)
                    for h in (1,3,6):
                        z=h*(c-3**(t-v)*a)
                        n=3**u//gcd(z,3**u)
                        assert n>=9
                        z//=gcd(z,3**u)
                        hist=Counter(z*pow(M,j,n)%n for j in range(n//3))
                        assert len(hist)==n//3 and all(hist[x]==hist[(x+n//3)%n] for x in hist)
                        tests+=1
    print(f'PASS | {tests} exact zero correlations on complete power cycles')


if __name__ == '__main__':
    labels()
    positions()
    orthogonality()
