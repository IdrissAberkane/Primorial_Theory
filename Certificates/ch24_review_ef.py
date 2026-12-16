"""Independent finite checks for Chapter 24 E–F. The potential is used in (42a)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


def table_test():
    B,D=16,9
    least=B*D
    pairs=0
    for ds in product((1,D),repeat=B-1):
        table=ds+(1,)
        R=table.count(D)
        if not R:
            continue
        bins=Counter(((-q*j)%B*pow(B,-1,D))%D for j,q in enumerate(table) if q==D)
        density=[B-R+D*bins[y] for y in range(D)]
        loss=sum(max(0,x-B) for x in density)
        assert loss==(R*(D-len(bins)) if R<=D else (2*D-R)*sum(v==2 for v in bins.values()))
        if loss:
            least=min(loss,least)
            continue
        if table[2]!=D:
            continue
        levels=[{1},{2}]
        for h in range(1,4):
            for i,prev in enumerate(levels):
                options=[(B*x-(-j*q)%B,q) for x in prev for j,q in enumerate(table)]
                levels[i]={num//q for num,q in options if num%q==0}
                assert len(levels[i])==8**h
            x,y=[{u%B**h for u in layer} for layer in levels]
            assert len(x)==len(y)==8**h and len(x&y)==7**h
            pairs+=1
    assert least==D-1 and pairs==96
    return least,pairs


def memory():
    Ds=[9 if j in (0,1,3,5,7,8,10,12,14) else 1 for j in range(16)]
    count=0
    for t in (1,2):
        for r in range(1,5):
            q=3**r
            N=pow(16,-1,q)
            laws=[]
            for x in range(5):
                cnt=Counter()
                for word in product(range(16),repeat=t):
                    y=x
                    for j in word:
                        y=(Ds[j]*y+(-j*Ds[j])%16)*N%q
                    cnt[tuple(j if Ds[j]==1 else -1 for j in word),y]+=1
                laws.append(cnt)
            for x,y in combinations(range(len(laws)),2):
                distance=sum((laws[x]-laws[y]).values())
                predicted=sum(comb(t,i)*9**i*7**(t-i) for i in range(t+1)
                              if (x-y)%3**max(0,r-2*i))
                assert distance==predicted
                count+=1
    for t in (1,2,7,25,100):
        probs=[F(comb(t,i)*9**i*7**(t-i),16**t) for i in range(t+1)]
        assert sum(probs)==1
        for r in [1,3,7,(9*t+4)//8,2*t+1]:
            dist=sum(p*(1-F(1,3**max(r-2*i,0))) for i,p in enumerate(probs))
            for L in (1,2,3,5):
                assert dist<=(sum(p for i,p in enumerate(probs) if 2*i<r))
                assert dist>=(1-F(1,3**L))*sum(p for i,p in enumerate(probs) if 2*i<=r-L)
                count+=1
    return count


def margins():
    assert 543**25<8*500**25 and 133**100*2**91<250**100
    assert 3**200<2**317 and 17**1585 < 10**1585*2**1214
    assert 100**250 < 19**250*2**599
    a,b=F(1334,1000),F(910,1000)
    mu=a/2-b/6
    vals=[a-mu,a-2*mu,-b-2*mu]
    assert 2*vals[0]+vals[1]+vals[2]==0 and max(map(abs,vals))<=2
    assert mu+F(1,2000)+F(2396,1000)*F(101,500)<F(9999,10000)
    s=F(1,8000)
    assert 2*s*s-s/2000==-F(1,32000000)


def budgets():
    # Test the implicit logarithmic floor by comparing integer powers at successive rows.
    def feasible(H,b,j,t):
        return 5*(t+b)<=H and 2**(2*(t+b))*4**(18*t+j)<=2**H*3**(18*t+j)
    assert feasible(121,8,1,11) and not feasible(121,8,1,12)
    assert 17679*(46512*10**11)<6740*29**11<=17680*(46512*10**11)
    # Construct every universal one-X V cap used in the example, sweeping inputs modulo 3q.
    costs=[]
    for q in (9,27,81):
        need=0
        for root in range(3*q):
            best=[10**6]*q
            u=root
            for i in range(3*q):
                if u%3!=2:
                    v=(2*u if u%3==0 else 4*u-1)//3
                    for j in range(q):
                        best[v%q]=min(best[v%q],i+j)
                        v=(4*v-1)%q
                u=(4*u-1)%(3*q)
            need=max(need,max(best))
        costs.append(need)
    assert costs==[8,19,39]
    for k,b in enumerate(costs):
        v=11+b
        assert 5*(v+(3-k)//2)<=250
        assert 2**(2*v+3)*4**200 <= 2**187 * 3**(200+k)
    return costs



def potential():
    # Coordinates are in V-cycle order 1, V(1), ..., modulo N.
    n=3**12
    m=n//3
    x=1
    pos=[-1]*m
    for i in range(m):
        assert pos[x]==-1
        pos[x]=i
        x=(4*x-1)%m
    assert x==1
    idx=[]
    for i in range(n):
        idx.append(pos[(2*x//3 if x%3==0 else (4*x-1)//3)%m] if x%3!=2 else m)
        x=(4*x-1)%n
    assert x==1
    a=[10**7]*n
    for t in range(61):
        peaks=[max(i,j,k) for i,j,k in zip(a,a[m:],a[2*m:])]
        peaks.append(0)
        b=[peaks[i] for i in idx]
        c=0
        for i in reversed(b[:64]):
            c=i+5*c//14
        for i in range(n-1,-1,-1):
            c=b[i]+5*c//14
            b[i]=c
        if t==60:
            g=[v+3 for v in b]
            assert all(14*g[i]>=14*peaks[idx[i]]+5*g[(i+1)%n] for i in range(n))
            assert (min(a),max(a),min(g),max(g))==(137836375,2740303941,149535719,2972879297)
            assert min(1086*p-1000*q for p,q in zip(a,g))==154584250
            assert 14*max(a)<=279*min(a)
        a=b
    return n


if __name__=='__main__':
    print("Stationary gap numerator, padded root pairs",table_test())
    print("Conditional records and transition bounds",memory())
    margins()
    print("Folded phase costs",budgets())
    print("Weight 5/14 verified classes",potential())
