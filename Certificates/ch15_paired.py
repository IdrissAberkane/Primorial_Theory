"""CH15.COR008, paired estimate for the actual root, in exact arithmetic.

Place ch15_shield.py beside this script. It supplies the common power
brackets, ambient sums and one-bit step. Its separate first-hit induction
is an input here. No optimization or floating-point library is needed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from ch15_shield import B, ambient, bracket, step

EPS = F(39,10000)
CAP = F(344,10**6)
H0 = F(12516,10000)
RHO = bracket(4)
LAM = bracket(2+F(2,3*B+1))[0],bracket(2)[1]
FMAX = F(1000000001,10**9)
BRANCH = {1:bracket(F(4,3)), 2:bracket(F(2,3))}
# Nonnegative prices on residues 0,...,26. Integers in thousandths.
PRICE = {
    'A-': (24,116,194,158,96,162,35,58,41,75,359,82,39,753,71,12,90,384,9,42,755,20,183,25,19,166,1128),
    'C+': (5,0,20,67,255,0,0,55,508,60,386,281,6,889,178,24,72,208,0,34,779,14,189,14,0,171,1331),
}
TESTS = ('A+','A-','B+','B-','C+','C-','mass')


def state(x,n):
    c = j = h = 0
    for t in range(1,n+1):
        c += x % 2
        x = step(x)
        if (1<<t)*3**h > (1<<j)*3**c:
            j,h = t,c
    return c,j,h


def lower_records(n):
    rows = Counter()
    for ell in range(1,n-1):
        x = (1<<ell)*(1 if ell%2 else 3)-1
        rows[state(x,ell+2)] += 1
        if ell == n-2:
            break
        t = ell+3
        nxt = Counter()
        for (c,j,h),v in rows.items():
            for a in (c,c+1):
                key = (a,t,a) if (1<<t)*3**h > (1<<j)*3**a else (a,j,h)
                nxt[key] += v
        rows = nxt
    for x in ((1<<(n-1))-1,(1<<n)-1):
        rows[state(x,n)] += 1
    assert sum(rows.values()) == (1<<(n-2))+1
    return rows


def seed_bound():
    # Build the same cover directly at small resolutions.
    for n in range(3,14):
        seen = Counter()
        for x in range(1,1<<n,2):
            v = x+1
            ell = (v & -v).bit_length()-1
            if ell >= n-1 or (3**ell*(v>>ell))%4 == 3:
                seen[state(x,n)] += 1
        assert seen == lower_records(n)
    rows = lower_records(25)
    assert len(rows)==558 and 3**15 < 2**25 < 3**16
    stride = 81*2**25
    cap = F(0)
    for (_,j,h),count in rows.items():
        assert h <= 15
        t = F((B-10)*2**j,3**h)
        z = t + F(stride,2)
        cap += count*(bracket(3*t)[1] + 8*z*bracket(3*z)[1]/stride)
    assert cap < CAP
    return cap


def weighted(lo_hi, value):
    """Upper bound for a signed term with a positive multiplier."""
    lo,hi = lo_hi
    return (hi if value>=0 else lo)*value


def transfer(row):
    """Upper envelope for the signed one-birth pullback at starts above B."""
    q = 3*len(row)
    data = []
    for x in range(q):
        if x%3 == 0:
            data.append(F(0))
            continue
        lo,hi = BRANCH[x%3]
        child = (4*x-1)//3 if x%3==1 else (2*x-1)//3
        data.append(weighted((lo,hi*FMAX),row[child%len(row)]))
    # Bound the remaining geometric series after 24 V waits.
    tail = max(F(0),max(data))/(1-RHO[1])
    out = [tail]*q
    for _ in range(24):
        out = [v+weighted(RHO,out[(4*x+1)%q]) for x,v in enumerate(data)]
    return out


def ray(label, mass):
    lo,hi = RHO
    if label == 'mass':
        return [1/(1-hi)]*3
    i = 'ABC'.index(label[0])
    z = (i+2)%3
    x,y = mass[i]
    pmin = x/sum(b for a,b in mass)
    pmax = y/sum(a for a,b in mass)
    row = []
    for r in range(3):
        d = (z-r)%3
        gmin = lo**d/(1+hi+hi**2)
        gmax = hi**d/(1+lo+lo**2)
        score = EPS+(pmax-gmin if label[1]=='+' else gmax-pmin)
        row.append(weighted((1/(1-lo),1/(1-hi)),score))
    return row


def paired(values):
    assert len(values)==81
    return sum(max(0,y+weighted(LAM,values[(2*i+1)%81])) for i,y in enumerate(values))


@lru_cache(None)
def comparisons():
    assert FMAX**8 > (1+F(1,3*B))**9
    mass = ambient()
    assert sum(x for x,y in mass)>H0
    result = []
    for label in TESTS:
        v = ray(label,mass)
        for _ in range(3):
            v = transfer(v)
        u = [F(i,1000) for i in PRICE.get(label,(0,)*27)]
        assert len(u)==27 and min(u)>=0
        neg = transfer([-t for t in u])
        value = [y+u[i%27]+neg[i] for i,y in enumerate(v)]
        result.append((paired(v),paired(value)))
    return result


def ceiling(x):
    return -(-x.numerator//x.denominator)


if __name__ == '__main__':
    cap = seed_bound()
    out = comparisons()
    ceilings = [ceiling(100*b) for a,b in out]
    assert max(ceilings[:6])*CAP < 100*H0*EPS
    assert ceilings[6]*CAP < 100*H0*F(38,1000)
    print('PASS | 558 lower-rail states, 8388609 classes, cap times 10^12 rounded up',ceiling(cap*10**12))
    print('Six signed tests and mass, paired scores rounded up in hundredths',ceilings)
    print('Before and after nesting, per million of the full mass',
          [(ceiling(a*CAP*10**6/H0),ceiling(b*CAP*10**6/H0)) for a,b in out])
