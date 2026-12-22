"""Integer support, logarithmic weight identities and layer arithmetic.

The last checks are numerical diagnostics for the limiting shape. The
asymptotic assertions use the analytic proofs in the book.
"""
from collections import Counter
from math import exp, log, pi, sqrt, fsum
from pathlib import Path


def factor_data(bound):
    least=list(range(bound+1))
    primes=[]
    for p in range(2,bound+1):
        if least[p]!=p:continue
        primes.append(p)
        if p*p<=bound:
            for j in range(p*p,bound+1,p):
                if least[j]==j:least[j]=p
    count=[0]*(bound+1)
    for n in range(2,bound+1):
        count[n]=1+count[n//least[n]]
    return least,count,primes


def check():
    least,omega,primes=factor_data(5**8)
    def visit(i,x):
        total=Counter({0:1})
        for j in range(i,len(primes)):
            r=primes[j]
            if r>x:break
            if r*r>x:
                from bisect import bisect_right
                total[1]+=bisect_right(primes,x)-j
                break
            for k,n in visit(j,x//r).items():total[k+1]+=n
        return total

    def census(q,x):
        # x included. Compare least-factor recursion with direct factorization.
        got=Counter(omega[n] for n in range(2,x+1) if least[n]>=q)
        assert visit(primes.index(q),x)==got+Counter({0:1})
        return got

    for a in range(2,9):
        got=census(5,5**a-1)
        assert got[a]==0
        assert census(5,5**a)==got+Counter({a:1})
        text=(Path(__file__).resolve().parents[1]/"Chapters"/"Layers.md").read_text()
        row=[a,sum(got.values()),*(got[k] for k in range(1,8))]
        assert "| "+" | ".join(map(str,row))+" |" in text

    total=0
    for q in primes[1:12]:
        for x in (q-1,q,q*q-1,q*q,q*q+1,720,7654):
            got=census(q,x)
            # Compare the product of all nth weights at each degree by
            # comparing prime exponents. The multiplicity of each mark matters.
            left=Counter()
            for n in range(2,x+1):
                if least[n]<q:continue
                b=n
                while b>1:
                    left[omega[n],least[b]]+=1
                    b//=least[b]
            right=Counter()
            for r in primes:
                if r>x:break
                if r<q:continue
                h,m=r,1
                while h<=x:
                    right[m,r]+=1
                    for b in range(2,x//h+1):
                        if least[b]>=q:right[m+omega[b],r]+=1
                    h*=r
                    m+=1
            assert left==right
            assert sum(left.values())==sum(k*got[k] for k in got)
            total+=1
    return total


def analytic():
    # Integrate the defining log simplex via its delay equation.
    # c_2(3), c_3(4) independently use the explicit one dimensional integrals.
    step=20000
    columns=[[1.]*(6*step+1)]
    for k in range(2,7):
        row=[0.]*(2*step+1)
        prev=columns[-1]
        for j in range(step,5*step):
            row.append(row[-1]+(prev[j]/j+prev[j+1]/(j+1))/2)
        assert all(abs(v)<1e-14 for v in row[:k*step+1])
        columns.append(row)
    assert abs(columns[1][3*step]-log(2))<1e-8
    ref=fsum(log(1+(j+.5)/step)/(2*step+j+.5) for j in range(step))
    assert abs(columns[2][4*step]-ref)<1e-8
    for i in range(step,6*step+1,37):
        mass=sum(row[i] for row in columns)
        assert .5*i/step-1e-8<=mass<=i/step+1e-8
    # Check the sign and total of the second difference at nonintegral means.
    for w in (3.17,10.5,35.04,100.1,400.5):
        pm=[exp(-w)]
        for k in range(1,int(3*w+120)):pm.append(pm[-1]*w/k)
        pp=[0.,0.]+pm
        diff=[p*(1-(k-w)**2/k)*k/w**2 if k else -p for k,p in enumerate(pm)]
        assert max(abs(p+pp[i+2]-2*pp[i+1]+pp[i]) for i,p in enumerate(diff))<1e-14
        assert abs(fsum(diff))<1e-14
        assert abs(w*fsum(max(0,z) for z in diff)/2-exp(-.5)/sqrt(2*pi))<.02
    return "continuous layer recursion and five Poisson differences"


if __name__=="__main__":
    print("LAYER cumulative counts, exact logarithmic marks",check())
    print("LAYER",analytic())
