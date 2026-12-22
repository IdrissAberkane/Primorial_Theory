"""Terminal ternary timing tests and exact comparisons of the overweight cells."""
from fractions import Fraction as F

def V(z, t):
    return ((3*z+1)*4**t-1)//3

assert F(16, 15)**9 < F(14, 13)**8
for z in range(5, 1000, 2):
    if z % 3 == 0:
        continue
    b = 4 if z % 3 == 1 else 2
    for T in (6, 7, 8, 11, 15):
        y = [V((b*V(z, 3*j)-1)//3, T-3*j) for j in range(3)]
        assert sorted(u % 3 for u in y) == [0, 1, 2]
        for j in range(3):
            assert 3*(3*y[j]+1) == b*(4**T*(3*z+1)-4**(T-3*j))
        assert F(3*y[-1]+1, 3*y[0]+1) < F(16, 15)

P = F(64, 63)*F(4**9-1, 4**9-2)
for j, Q in enumerate((27, 2187, 59049)):
    assert P-sum(F(1, 64**i) for i in range(j+1)) < F(1, Q)
for j, Q in ((1, 81), (2, 6561)):
    assert F(15, 16)**3 / 64**j > F(63, 62*Q)
for s in (1, 2):
    def h(j):
        return F(16*64**j, 16*64**j-1)**s-1
    for r in range(1, 12):
        Q = 3**r
        A = sum(h(j) for j in range(min(4, Q)))
        B = A+s*F(16, 15)**(s+1)*F(64, 63)/(16*64**4)
        k = 1+(Q >= 81)+(Q >= 6561)
        assert Q*h(k) < A <= B < Q*h(k-1)

from collections import Counter
def packet(Q):
    def least(x):
        return (2-x)%3
    x=5
    T1,T2=2+9*(Q-1),2+3*(Q-1)
    def block(z,t,T):
        pre=V(z,t)
        assert pre%3==2
        return V((2*pre-1)//3,T-t)
    a=least(x)
    b=least(block(x,a,T1))
    arr=[]
    for i in range(Q):
        z=block(x,a+9*i,T1)
        for j in range(Q):
            arr.append(block(z,b+3*j,T2))
    return arr
for Q in [3,9,27,81]:
    w=packet(Q)
    assert Counter(n%Q for n in w)==Counter({q:Q for q in range(Q)})
    for s in (1,2):
        N=1<<(32*Q+100)
        B=(3*w[0]+1)**s
        d=[0]*Q
        for n in w:
            d[n%Q]+=(N*B)//(3*n+1)**s
        D=sum(d)
        over=[r for r,z in enumerate(d) if Q*z>D+Q**2]
        under=[r for r,z in enumerate(d) if Q*z+Q**2<D]
        assert len(over)+len(under)==Q
        assert set(over)=={u%Q for u in w[:1+(Q>=81)]}
        assert Q*d[w[0]%Q]-D-Q**2>max(abs(Q*d[r]-D)+Q**2 for r in range(Q) if r!=w[0]%Q)
        print(Q,s,over)
