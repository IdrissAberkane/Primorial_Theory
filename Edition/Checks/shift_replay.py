"""Independent replay of SR5 CSV evidence. Uses no packaged code.
Run with Python, NumPy and an explicit path to StaticReview.zip.
"""
import csv
from fractions import Fraction as F
import hashlib
import io
import sys
from pathlib import Path
from zipfile import ZipFile
from math import prod
import numpy as np
from shifts import SCALE, primes


def history(z, supplied, ties):
    A, B = (z+1)//6+1, (z*z-1)//6
    H = B-A+1
    left = np.ones(H, dtype=np.int8)
    right = left.copy()
    period = 1
    result = []
    for q in primes(z):
        period *= q
        inv = pow(6, -1, q)
        if period > z:
            def histogram(x):
                complete, remainder = divmod(H, q)
                out = x[:q*complete].reshape(-1,q).sum(axis=0,dtype=np.int32)
                out[:remainder] += x[q*complete:]
                return out
            phase = np.arange(q, dtype=np.int32)
            il = ((phase + 1)*inv - A) % q
            ir = ((phase - 1)*inv - A) % q
            together = histogram(left & right)
            f = together[il] + together[ir]
            e = histogram(left)[il] + histogram(right)[ir]
            r, n = int(together.sum()), int(e.sum())
            delta = [n*int(x)-2*r*int(y) for x,y in zip(f,e)]
            assert sum(delta)==0
            den = r*n
            top = max(delta)
            tie = [i for i,v in enumerate(delta) if v==top]
            runner = max(v for v in delta if v<top)
            positive = np.array([SCALE*(top-max(0,v))//den for v in delta],dtype=np.int64)
            full = np.array([SCALE*(top-v)//den for v in delta],dtype=np.int64)
            row = supplied[len(result)]
            assert (z,q,H,r,n,f[0],e[0],max(f),top,min(delta),runner,len(tie),positive[0],full[0])==tuple(map(int,row.values())),(z,q,row)
            assert ties[q]==tie,(z,q,ties[q],tie)
            result.append((q,top,den,delta,positive,full))
        left[(inv-A)%q::q] = 0
        right[(-inv-A)%q::q] = 0
        if period > z:
            assert 10*(r-f[0])*q >= 7*H*q.bit_length(),(q,z)
    return result


def height(ties, row):
    mode = row['mode']
    d = int(row['step'])
    residues = [0]
    for q, phases in ties.items():
        if mode=='unique' and len(phases)>1:
            continue
        if mode=='first':
            phases=phases[:1]
        inv = pow(d,-1,q)
        residues=[r+d*((t-r)*inv%q) for r in residues for t in phases]
        d*=q
    h=min((r if 2*r<=d else r-d for r in residues),key=abs)
    assert h==int(row['signed_hex'],16),(row['z'],mode,row['step'])
    assert len(residues)==int(row['choices']) and h.bit_length()==int(row['height_bits'])
    assert d.bit_length()==int(row['period_bits'])


def scan(data,Y,signed):
    size=2*Y+1
    m=len(data)
    tot=np.zeros(size+max(z[0] for z in data),dtype=np.int64)
    assert sum(int(d[4+signed].max()) for d in data) < 2**63
    for d in data:
        q=d[0]
        used=(size+q-1)//q*q
        tot[:used].reshape(-1,q)[:]+=np.roll(d[4+signed],Y)
    return tot[:size]


def check_range(data,row,tot):
    y=int(row['Y'])
    step=int(row['step'])
    low=(-(y//step))*step
    signed=int(row['signed'])
    arr=tot[y+low::step]
    minval=int(arr.min())
    assert minval==int(row['loss']) and int(tot[y])==int(row['zero'])
    cand=[low+int(i)*step for i in np.flatnonzero(arr<minval+len(data))]
    def value(t):
        return sum(F((d[t%q] if signed else max(0,d[t%q])),den) for q,top,den,d,*_ in data)
    v=max(value(t) for t in cand)
    xi=sum(F(top,den) for q,top,den,*_ in data)
    assert F(row['price_lo'])<=v<=F(row['price_hi'])
    assert F(row['fraction_lo'])<=v/xi<=F(row['fraction_hi'])
    assert value(int(row['at']))==v
    return len(cand),v


def check_block(ds,y,bound,witness):
    assert -y<=witness<=y
    assert sum(d[witness%len(d)] for d in ds)==bound
    if not bound:
        return 0
    x,z=ds[-2:]
    p,q=len(x),len(z)
    order=np.argsort(z)
    n=np.searchsorted(z[order],bound-x)
    if n.sum()==0:
        return 0
    ix=np.repeat(np.arange(p),n)
    iz=order[np.arange(len(ix))-np.repeat(n.cumsum()-n,n)]
    start=(ix+p*((iz-ix)*pow(p,-1,q)%q)+y)%(p*q)-y
    n=(y-start)//(p*q)+1
    total=int(n.sum())
    if not total:
        return 0
    assert total < 20_000_000
    ticks=np.repeat(start,n)+(p*q)*(np.arange(total)-np.repeat(n.cumsum()-n,n))
    losses=np.repeat(x[ix]+z[iz],n)
    for d in ds[:-2]:
        losses+=d[ticks%len(d)]
    assert int(losses.min())>=bound
    return total


def replay(p):
    assert hashlib.sha256(p.read_bytes()).hexdigest()=="0f4a1799991876bd6c1cf9201f4c079a15701535c22a2855a478b4fb8d7cfc2f"
    zf=ZipFile(p)
    def table(name,z):
        text=zf.read("Static_2026-12-18/data/shift_"+name+".csv").decode("ascii")
        return [r for r in csv.DictReader(io.StringIO(text)) if int(r["z"])==z]
    for z in (43,250,1000,5000,8192):
        tags={}
        for d in table('ties',z):
            tags.setdefault(int(d['q']),[]).append(int(d['phase']))
        data=history(z,table('signed',z),tags)
        print(z,'counts and ties',len(data),flush=True)
        for row in table('height',z):
            height(tags,row)
        print(z,'CRT ok',flush=True)
        checks=table('price',z)
        for y in sorted(set(int(r['Y']) for r in checks)):
            for signed in (0,1):
                tot=scan(data,y,signed)
                for row in checks:
                    if int(row['Y'])==y and int(row['signed'])==signed:
                        n,v=check_range(data,row,tot)
                        if y==z*z:
                            print(z,'step',row['step'],'signed',signed,'shortlist',n,float(v),flush=True)
        print(z,'range',len(checks),flush=True)
        qs=[d[0] for d in data]
        prices={}
        total=0
        for row in table('blocks',z):
            a=qs.index(int(row['first']))
            b=1+qs.index(int(row['last']))
            assert b-a==int(row['width'])
            block=[v[4] for v in data[a:b]]
            prices[a,b]=int(row['loss'])
            total+=check_block(block,z*z,prices[a,b],int(row['at']))
        m=len(qs)
        assert len(prices)==2*m-5
        v=[0]
        for j in range(1,m+1):
            v.append(max([v[-1]]+[v[i]+prices[i,j] for i in (j-3,j-4) if (i,j) in prices]))
        selected=0
        used=set()
        dual=table('dual',z)
        assert len(dual)==m
        for i,row in enumerate(dual):
            assert qs[i]==int(row['q'])
            assert int(row['dual'])==v[i+1]-v[i]
            first=int(row['group_first'])
            if first and first==qs[i]:
                last=max(j+1 for j,t in enumerate(dual) if int(t['group_first'])==first)
                selected+=prices[i,last]
                assert not set(range(i,last)) & used
                used.update(range(i,last))
        assert selected==v[m] and v[m]==int(table('cost',z)[0]['packed'])
        xi=sum(F(top,den) for _,top,den,*_ in data)
        print(z,'blocks',len(prices),'strict candidates',total,'packed',v[m],
              'Xi',float(xi),'saved',float(F(v[m],SCALE)/xi),flush=True)


if __name__=='__main__':
    replay(Path(sys.argv[1]))
