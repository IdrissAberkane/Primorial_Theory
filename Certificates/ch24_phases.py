"""Finite witness for the numerical sparsity exponent and phase examples."""
from collections import Counter
from fractions import Fraction as F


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
    for t in range(56):
        peaks=[max(i,j,k) for i,j,k in zip(a,a[m:],a[2*m:])]
        peaks.append(0)
        b=[peaks[i] for i in idx]
        c=0
        for i in reversed(b[:64]):
            c=i+c//3
        for i in range(n-1,-1,-1):
            c=b[i]+c//3
            b[i]=c
        if t==55:
            g=[v+3 for v in b]
            assert all(3*g[i]>=3*peaks[idx[i]]+g[(i+1)%n] for i in range(n))
            assert (min(a),max(a),min(g),max(g),min(1068*p-1000*q for p,q in zip(a,g))) == (20162832,624304209,21462962,664080657,66089948)
            assert all(1000*q<=1068*p for p,q in zip(a,g))
        a=b
    return n


def decoder(u,m):
    v=k=e=0
    while e<m:
        if u%2==0:
            u=3*u//2
            e+=1
            k+=1
        elif u%4==1:
            u=(3*u+1)//4
            e+=2
            k+=1
        else:
            u=(u+1)//4
            e+=2
            v+=1
    return u,k,v,e


def costs():
    n=0
    for H in range(2,15):
        actual=Counter()
        for u in range(1,2**H+1):
            b,k,v,e=decoder(u,H-1)
            assert b<=2*3**k and H-1<=e<=H
            actual[k,v,e]+=1
            n+=1
        leaves=Counter()
        def visit(k,v,e):
            if e>=H-1:
                leaves[k,v,e]+=2**(H-e)
            else:
                visit(k+1,v,e+1)
                visit(k+1,v,e+2)
                visit(k,v+1,e+2)
        visit(0,0,0)
        assert leaves==actual
    assert 3**200<2**317 and 17**1585 < 10**1585*2**1214
    assert 267**200<250**200*2**19 and 100**250<19**250*2**599 and 57**100*2**81<100**100
    assert F(1309*2501,1000*5000)+F(2396,5000)-F(810*2497,1000*15000)<F(9995,10000)
    return n


def packets():
    n=0
    for t in range(1,6):
        row={1}
        for i in range(t):
            out=set()
            for u in row:
                x=4*u-1
                while True:
                    assert x not in out
                    out.add(x)
                    if x%3==2:
                        break
                    x=(2*x if x%3==0 else 4*x-1)//3
            row=out
        for q in (1,3,9,27):
            v=t+3*q-1
            final=set()
            for u in row:
                x=u
                for d in range(3*q):
                    if x%3 != 2:
                        y=(2*x if x%3==0 else 4*x-1)//3
                        assert y not in final
                        final.add(y)
                    x=4*x-1
            assert Counter(x%q for x in final)==Counter({a:2*len(row) for a in range(q)})
            n+=len(final)
    assert 17679*(46512*10**11)<6740*29**11<=17680*(46512*10**11)
    assert 2**(2*19)*4**199<=2**121*3**199
    return n


if __name__=='__main__':
    print(f'PASS CH24 F | {potential()} trit inequalities, {costs()} binary decodings, {packets()} terminal births')
