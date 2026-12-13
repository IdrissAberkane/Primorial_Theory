"""Reproduce the concentrated joint packets in CH19 (41)–(48)."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb


def leaves(m, w=''):
    if m<=0:
        yield w
        return
    for a in 'ACV':
        yield from leaves(m-(1 if a=='A' else 2),a+w)


def B(n,k):
    return comb(n,k) if 0<=k<=n else 0


def capacity(m,g,t):
    f,p=m//2,(m-1)//2
    M=min(B(g,t),B(g+f,t-f))
    return M,2*min(M//2,B(g,t-1),B(g+p,t-1-p))


def decoder(m):
    # Decode every (m+1)-bit integer directly in the half-coordinate.
    bycell=defaultdict(set)
    for u in range(2**(m+1)):
        y=u
        w=''
        left=m
        while left>0:
            if y%2==0:
                w='A'+w
                y=3*y//2
                left-=1
            elif y%4==1:
                w='C'+w
                y=(3*y+1)//4
                left-=2
            else:
                w='V'+w
                y=(y+1)//4
                left-=2
        bycell[u%2**m].add(w)
    assert sorted(w for v in bycell.values() for w in v)==sorted(leaves(m))
    return bycell


def capacities():
    count=0
    for m in range(1,10):
        cells=decoder(m)
        for g in range(1,21):
            for t in range(g+1):
                main=label=2**(g+m)
                for ws in cells.values():
                    mult=[B(m+g-len(w)+w.count('V'),t-w.count('C')) for w in ws]
                    main=min(main,sum(mult))
                    label=min(label,len(ws)*min(mult))
                assert (main,label-label%2)==capacity(m,g,t)
                count+=1
    assert sum(capacity(4,64,t)[1] for t in range(65))==18181177026984400228
    assert sum(capacity(3,4,t)[0] for t in range(5))==11
    return count


def central():
    count=0
    for m in range(1,17):
        for g in (16*m,16*m+1,19*m):
            for t in range(g+1):
                if 7*g<=16*t<=9*g:
                    M,N=capacity(m,g,t)
                    assert M==comb(g,t) and N>=M-1
                    count+=1
    return count


def rise(x,j):
    assert j>=0
    return ((3*x+1)*4**j-1)//3


def single(x,a):
    return {'A':2,'C':4}[a]*x//3


def step(x,a):
    if a=='V':
        return 4*x+1
    if x%3!=dict(A=2,C=1)[a]:
        return None
    y=single(x,a)
    assert 3*y+1==dict(A=2,C=4)[a]*x
    return y


def Xprefix(x,a):
    s=(dict(A=2,C=1)[a]-x)%3
    return rise(step(rise(x,s),a),2-s)


def reverse(y,count):
    w=''
    for _ in range(count):
        if y%4==3:
            y=(3*y+1)//2
            w='A'+w
        elif y%8==1:
            y=(3*y+1)//4
            w='C'+w
        else:
            assert y%8==5
            y=(y-1)//4
            w='V'+w
    return y,w


def family(x,m,r,g,L):
    q,d=3**r,m+g
    v=L+2*(g-1)+3**(m+r+1)-1
    seen=set()
    bycell=decoder(m)
    for t in range(g+1):
        votes=Counter()
        for w in leaves(m):
            b,c=w.count('V'),w.count('C')
            h=len(w)-b
            n=d-h
            if c>t or n<t-c:
                continue
            T=3**(r+h+1)-1
            extra=v-b-2*(n-1)-T
            assert extra>=L
            for positions in combinations(range(n),t-c):
                pat=''.join('C' if i in positions else 'A' for i in range(n))
                z=rise(x,extra)
                for a in pat[:-1]:
                    z=Xprefix(z,a)
                a=pat[-1]
                s=(dict(A=2,C=1)[a]-z)%3
                phases=set()
                for i in range(3**h*q):
                    h0=s+3*i
                    y=rise(step(rise(z,h0),a),T-h0)
                    for ch in w:
                        y=step(y,ch)
                        if y is None:
                            break
                    if y is None:
                        continue
                    assert y not in seen
                    seen.add(y)
                    p,word=reverse(y,d+v)
                    assert p==x and word.count('C')==t and word.count('V')==v
                    assert word.endswith(w) and word[:-len(w)].replace('V','')==pat
                    A=2**(2*v+d+t)
                    delta=A*(3*x+1)-(3*y+1)*3**d
                    assert 0<=delta*29*4**L<=32*A
                    beta=(y+1)//2%2**m
                    assert w in bycell[beta]
                    phase=(y+1)//2%q
                    phases.add(phase)
                    votes[beta,phase,w]+=1
                assert len(phases)==q
        main=label=len(seen)+2**(d+1)
        for a in range(q):
            nums=[]
            for beta in range(2**m):
                ws=bycell[beta]
                counts=[votes[beta,a,w] for w in ws]
                assert all(votes[beta,a,w]==B(d-len(w)+w.count('V'),t-w.count('C')) for w in ws)
                nums.append(sum(counts))
                main=min(main,sum(counts))
                label=min(label,len(ws)*min(counts))
            if (m,g,t)==(3,4,2):
                assert nums==[6,7,15,27,14,5,5,15]
        assert capacity(m,g,t)==(main,label-label%2)
    return seen


def endpoints():
    total=0
    for m,r,g,L in ((1,1,1,0),(2,2,2,1),(3,1,4,0),(3,1,4,2),(4,0,3,1)):
        seen=set()
        # At u=3, the first two X^i V choices after V are V and AV.
        for x in (5,21,13):
            here=family(x,m,r,g,L)
            assert not seen.intersection(here)
            seen.update(here)
        total+=len(seen)
    return total


if __name__=='__main__':
    print('PASS | CH19 joint packets:',capacities(),'two-quota comparisons,',
          central(),'central slices,',endpoints(),'decoded integer endpoints')
