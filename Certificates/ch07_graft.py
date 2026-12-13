"""Integer checks for CH07 (39)–(56). Exact counts, with DFT tolerances stated."""
from collections import Counter
import cmath
from fractions import Fraction
from itertools import product
from pathlib import Path
import subprocess
import shutil
import math

def v3(a):
    assert a
    d=0
    while a%3==0:a//=3;d+=1
    return d

def run(w,x):
    for c in w:
        if c=='V':x=4*x+1
        else:
            t=(2 if c=='A' else 4)*x-1
            if t%3:return None
            x=t//3
    return x

def affine(w):
    a=1;b=j=0
    for c in w:
        m=2 if c=='A' else 4
        a,b,j=m*a,m*b+(1 if c=='V' else -1)*3**j,j+(c!='V')
    return a,b,j

def exponents(w):
    a,b,j=affine(w)
    return j, (-b*pow(a,-1,3**j))%(3**j)

js=r"""
const G=require('./Tools/Graft/math.js'),assert=require('node:assert/strict');
for(const [first,second,cards,drops] of [[5,3,16,24],[3,5,13,21]]){
 const s=G.update(G.create());
 for(const [op,x] of [['V',0],['V',1],['A',5],['V',first],['V',second]])assert(G.commit(s,op,x));
 assert.deepEqual([...s.board.keys()].sort((a,b)=>a-b),[0,1,3,5,13,21]);
 assert.deepEqual([s.trees.size,s.count],[cards,drops]);
 assert.equal(s.trees.has('A.V'),first===5);
}
{
 const s=G.update(G.create());
 for(const [op,x] of [['V',0],['V',1],['A',5],['V',5],['V',21],['C',85],['V',113],['V',85],['A',341]]) assert(G.commit(s,op,x));
 const t=G.at(s,5);
 assert.deepEqual(t.leaves.sort(),['A','VVCV','VVVA']);
 assert.deepEqual(t.nodes.filter(n=>!n.children.length).map(n=>n.x).sort((a,b)=>a-b),[3,227,453]);
 assert.equal(G.evaluate(t,227,s.board).why,'range');
}
"""
if shutil.which('node'):
    subprocess.run(['node','-e',js],cwd=Path(__file__).resolve().parents[1],check=True)
    print('PASS | Two histories, six common vertices, 24 and 21 drops')
else:
    print('SKIP | Application cross-check requires Node')

cases=0
for n in range(1,6):
    for letters in product('ACV',repeat=n):
        w=''.join(letters)
        m,b,j=affine(w)
        _,r=exponents(w)
        # Also demand a sister leaf starting with V^(n+1), to the extra X depth.
        for K in (j,j+1):
            t=run('V'*(n+1),r)
            side='V'*(n+1)
            for i in range(K):
                if t%3==0:side+='V';t=run('V',t)
                c='A' if t%3==2 else 'C'
                side+=c;t=run(c,t)
            for x in range(0,4*3**K+1):
                y=run(w,x)
                fits=y is not None and run(side,x) is not None
                assert fits==(x%3**K==r)
                if not fits:continue
                assert y==run(w,r)+m*3**(K-j)*((x-r)//3**K)
                v=x;delta=(m-3**j)*x+b
                for count in range(2,7):
                    v=run(w,v) if v is not None and run(side,v) is not None else None
                    valid=v is not None and run(w,v) is not None and run(side,v) is not None
                    assert valid==(delta%3**(K+(count-1)*j)==0)
                    cases+=1

for x,w in [(8,'A'),(2,'VVCV'),(5,'VVVA')]:
    assert [v for v in ['A','VVCV','VVVA'] if run(v,x)%3==2]==[w]

tree=['A','VVVA','VVVVVVA']
for n in range(1,7):
    starts=set()
    for i in range(3**n):
        x=3*i+2;it=[]
        for _ in range(n):
            options=[(w,run(w,x)) for w in tree if run(w,x)%3==2]
            assert len(options)==1
            w,x=options[0];it.append(w)
        starts.add(tuple(it))
    assert len(starts)==3**n
x=0;route=[]
for i in range(80):
    route.append(x)
    w='VVA' if x%9==0 else 'VVV'
    x=run(w,x)
    assert x%3==0
assert route[:7]==[0,3,213,13653,145635,9320661,99420387]

def colours(k):
    x=0;M=3**k;masked=[];chain=[]
    for n in range(M):
        y=x;h=0
        while y%3==0:
            y=run('VVA',y);h+=1
        h0=(29*x+9)//3
        assert h-1==v3(h0)
        s=1 if y%3==1 else -1
        assert s%3==(-1)**(h-1)*(h0//3**(h-1))%3
        masked.append(s if h<=k else 0);chain.append(h)
        x=run('VVV',x)
    assert masked.count(0)==1
    assert Counter(chain)[1]==2*M//3
    return masked

def extended(k,vertical):
    x=5 if vertical else 1
    s=[]
    for n in range(3**k):
        d=v3(29*x+9);y=x
        for _ in range(d):
            assert y%3==0
            y=run('VVA',y)
        assert y%3
        sign=1 if y%3==1 else -1
        assert sign%3==(-1)**(d+1)*((29*x+9)//3**d)%3
        s.append(sign if d<k else 0)
        x=4*x+1 if vertical else x+2
    assert s.count(0)==1
    return s

comparisons=0
for k in range(1,7):
    for s in [colours(k),extended(k,False),extended(k,True)]:
        N=len(s)
        for a in range(N):
            f=sum(t*cmath.exp(-2j*math.pi*(a*i%N)/N) for i,t in enumerate(s))/N
            expected=0 if a==0 else 3/9**(k-v3(a))
            assert abs(abs(f)**2-expected)<1e-12
            if a:
                corr=sum(t*s[(i+a)%N] for i,t in enumerate(s))
                assert Fraction(corr,N)==1-Fraction(4,3**(1+v3(a)))
                comparisons+=1


def decode(u,a):
    w=''
    for _ in range(a):
        if u%2==0:u=3*u//2;w='A'+w
        elif u%4==1:u=(3*u+1)//4;w='C'+w
        else:u=(u+1)//4;w='V'+w
    return w

total=0
for a in range(5):
    for k in range(5):
        N=4**a*3**k
        types=[(decode(u,a),u%3**k) for u in range(1,N+1)]
        assert len(set(types))==3**(a+k)
        assert types.count(('V'*a,0))==1
        for w,r in set(types):
            m,b,j=affine(w);q=3**(k+j)
            target=((2*r-1)*3**j-b)*pow(m,-1,q)%q
            v=5
            for _ in range(q):
                if v%q==target:break
                v=4*v+1
            assert v%q==target
            z=(run(w,v)+1)//2
            assert decode(z,a)==w and z%3**k==r
            total+=1
print('PASS |',cases,'repetition tests, all 729 six-exit sequences, 80 greedy steps')
print('PASS |',comparisons,'exact correlations, DFT error below 1e-12,',total,'reached local types')
