"""Physical directions, fresh replies and the two square constraints.

Only finite examples and algebra are tested. The analytic estimates and
their population hypotheses are separate in Review/TerminalDirections.md.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def polynomial(t):
    return (t*t-2)*(t*t-3)*(t*t-6)


def grid():
    z=43
    sites=set(range(48,z*z,6))
    live={v+d for v in sites for d in (-1,1)}
    H=len(sites)
    assert H==301
    period=1
    rows=[]
    for q in range(5,z+1):
        if any(q%p==0 for p in range(2,isqrt(q)+1)):
            continue
        period*=q
        r,n=len(sites),len(live)
        paired=Counter((v+d)%q for v in sites for d in (-1,1))
        individual=Counter(a%q for a in live)
        roots=tuple(a for a in range(q) if polynomial(a)%q==0)
        assert len(roots)==(6 if q==23 else 2) and all((-a)%q in roots for a in roots)
        for v in sites:
            # One selected phase per clock and two possible orientations.
            norm=(z*z+1)**6+11*(z*z+1)**4+36*(z*z+1)**2+36
            value=polynomial(v-1)*polynomial(v+1)
            assert 0<abs(value)<=norm**2
            assert (value%q==0)==any(((v-a)**2-1)%q==0 for a in roots)
        if period>z:
            f=tuple(F(paired[a],r)-F(2*individual[a],n) for a in range(q))
            assert sum(f)==0
            rows.append((q,roots,f))
        sites={v for v in sites if (v*v-1)%q}
        live={a for a in live if a%q}
        assert len(sites)==r-paired[0] and len(live)==n-individual[0]
        if period>z:
            assert 10*len(sites)*q>=7*H*q.bit_length()
    assert len(rows)==10 and len(sites)==50
    return rows


def variance(vals):
    m=sum(vals,F(0))/len(vals)
    return sum((x-m)**2 for x in vals)/len(vals)


def directions():
    rows=grid()
    xi=sum(max(f) for q,roots,f in rows)
    # First six decimal places by truncation, including absolute minima.
    summary=((133275,128670,238179),(137126,29221,107905))
    out=[]
    for clip in (0,1):
        choices=[]
        for q,roots,f in rows:
            scores=tuple(max(a,0) for a in f) if clip else f
            assert variance(scores)<=variance(f)
            choices.append(tuple((scores[a],scores[-a]) for a in roots))
        pairs=Counter()
        for word in product(*choices):
            a,b=zip(*word)
            pairs[sum(a),sum(b)]+=1
        size=sum(pairs.values())
        assert size==3072 and all(pairs[b,a]==n for (a,b),n in pairs.items())
        high=max(a for a,b in pairs)
        low=min(a for a,b in pairs)
        flip=max(a-b for a,b in pairs)
        assert tuple(int(abs(x)*10**6) for x in (high,low,flip))==summary[clip]
        assert high<xi
        mu=sum(a*n for (a,b),n in pairs.items())/size
        loss=xi-mu
        tv=sum(abs(a-mu)*n for (a,b),n in pairs.items())/(2*size*loss)
        defect=sum(abs(a-b)*n for (a,b),n in pairs.items())/(2*size*loss)
        var=sum((a-mu)**2*n for (a,b),n in pairs.items())/size
        assert var==sum(variance([a for a,b in opts]) for opts in choices)
        assert 0<defect<=2*tv and 4*tv**2*loss**2<=var
        out.append(tuple(int(x*10**6) for x in (mu,tv,defect)))
    assert out==[(4481,59568,115290),(78965,41996,82530)]
    print('PASS | 3072 root words, two mirrors, mean / TV / defect in millionths',out)
    return out


def dual():
    # w a - lambda a² - s lambda (a-D)_+² has its maximum at the kink
    # or the appropriate stationary point. The rational tests include s=0.
    count=0
    for w,lam,s,d in product([F(1,j) for j in range(1,11)],
                              [F(1,j) for j in range(1,11)],
                              [F(0),F(1,2),F(1),F(4)],range(6)):
        level=w/(2*lam)
        maximizer=level if level<=d else (level+s*d)/(1+s)
        upper=(w*w-s/(1+s)*max(0,w-2*lam*d)**2)/(4*lam)
        for a in [maximizer,*range(8)]:
            gap=upper-(w*a-lam*a*a-s*lam*max(0,a-d)**2)
            assert gap>=0 and (gap==0)==(a==maximizer)
            count+=1
    # If the exceptional count is e and good multiplicity at most d,
    # its square covers the excess-square budget, including at ties.
    for d,e in product(range(8),repeat=2):
        for good in range(d+1):
            assert max(0,good+e-d)**2<=e*e
    # Bound exp(1)>8/3, hence f(3/8)>1/4. Use this lower endpoint to
    # check the strict-quarter constants without any floating arithmetic.
    assert 1+1+F(1,2)+F(1,6)+F(1,24)>F(8,3)
    a=F(16,125)
    b=4*a/3
    assert a*a==F(512,31250) and 2*a>F(1,4)
    assert (a/2)/b==F(3,8)
    assert a*a/b+b-(b/2-a/4)**2/b==F(1,4)
    print('PASS |',count,'two-penalty inequalities and the quarter constant')


def fresh():
    # Independent fresh exchange on each history. Test the one-step
    # moment inequality with positive integer likelihoods (arbitrary
    # powers of exp(s) would work with scores rescaled into [0,chi]).
    n=0
    for weights in product(range(4),repeat=3):
        mass=sum(weights)
        if not mass:
            continue
        law=[F(x,mass) for x in weights]
        exchange=sum(abs(a-b) for a in law for b in law)/6
        tv=sum(abs(a-F(1,3)) for a in law)/2
        assert tv<=exchange<=2*tv
        for vals in product(range(1,4),repeat=3):
            haar=F(sum(vals),3)
            observed=sum(p*v for p,v in zip(law,vals))
            assert observed<=haar+exchange*(max(vals)-1)
            n+=1
    print('PASS |',n,'fresh exchange moment comparisons')


if __name__=='__main__':
    directions()
    dual()
    fresh()
