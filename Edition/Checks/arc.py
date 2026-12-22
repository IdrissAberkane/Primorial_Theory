"""Exact proper-divisor discrepancy certificates for every arc of the 210 wheel."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from math import gcd, log10, prod
from pathlib import Path
import re


@lru_cache(None)
def primes(n):
    return [p for p in range(2,n+1)
            if n%p == 0 and all(p%q for q in range(2,p))]


@lru_cache(None)
def kernel(n):
    # Removing a prime means averaging the p points over a fixed class mod n/p.
    # The alternating product gives the projection onto primitive characters.
    r = prod(primes(n))
    k = n//r
    return [n*(j == 0) - (k*prod((p if j//k%p == 0 else 0)-1 for p in primes(n))
                          if j%k == 0 else 0) for j in range(n)]


def solve(n, s, zero):
    # On a reflection-invariant trial support solve K f = 1 there.
    # The integer elimination is only a way of obtaining candidate weights.
    # Certification below is independent of the elimination and trial support.
    K = kernel(n)
    keep = [j for j in range((s+1)//2) if j not in zero]
    A = [[K[i-j]+(K[i-(s-1-j)] if 2*j != s-1 else 0)
          for j in keep]+[1] for i in keep]
    prev = 1
    size = len(keep)
    for i in range(size):
        diag = A[i][i]
        assert diag > 0
        row = A[i][i+1:]
        for j in range(i+1,size):
            c = A[j][i]
            A[j][i+1:] = [(b*diag-c*a)//prev for a,b in zip(row,A[j][i+1:])]
        prev = diag
    f = [0]*s
    for i in reversed(range(size)):
        y = sum(A[i][j]*f[keep[j]] for j in range(i+1,size))
        val,rem = divmod(A[i][size]*prev-y,A[i][i])
        assert rem == 0
        f[keep[i]] = f[s-1-keep[i]] = val
    g = gcd(*f)
    return [j//g for j in f]


def multiply(a,b):
    v = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j] += x*y
    return v


def divide(a,b):
    v = a[:]
    q = [0]*(len(a)-len(b)+1)
    assert b[-1] == 1
    for i in reversed(range(len(q))):
        q[i] = v[i+len(b)-1]
        for j,x in enumerate(b):
            v[i+j] -= q[i]*x
    assert not any(v)
    return q


@lru_cache(None)
def phi(n):
    a = [-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d == 0:
            a = divide(a,phi(d))
    return a


def energy(n, f):
    # Independent evaluation by exact-order inversion of projected counts.
    total = sum(f)
    energies = {}
    for d in range(1,n+1):
        if n%d:
            continue
        direct = d*sum(sum(f[i::d])**2 for i in range(d))-total**2
        energies[d] = direct-sum(v for i,v in energies.items() if d%i == 0)
        assert energies[d] >= 0
    return Fraction(sum(energies.values())-energies[n],total**2)


def certify(n, s, f):
    assert 0 < s <= n and len(f) == s and min(f) >= 0 and sum(f)
    K = kernel(n)
    w = [sum(K[i-j]*v for j,v in enumerate(f)) for i in range(s)]
    h = min(w)
    assert all(w[i] == h for i,x in enumerate(f) if x)
    score = Fraction(h,sum(f))-1
    assert score == energy(n,f)
    return score


@lru_cache(None)
def curve():
    zero = {167:[5,8,9,10,11],166:[4,9,10],165:[3,8,9],164:[2,7,8,9],
            163:[6,7,8,9],162:[5,6,8,9],161:[5,8],160:[7]}
    base = divide([1]*210,phi(210))
    assert base[:12] == [1,2,2,1,0,-1,-1,-1,-1,-1,0,1]
    example = multiply(base,[1,-1,0,1,0,-1,1])
    assert len(example) == 168 and all((example+[0]*42).count(a) == 70 for a in range(3))
    rows = []
    for L in range(210):
        s = 210-L
        f = example+[0]*(42-L) if L <= 42 else solve(210,s,zero.get(s,[]))
        score = certify(210,s,f)
        assert not rows or rows[-1][0] <= score
        rows.append((score,f))
    for L,a,b in [(42,0,1),(43,1,18269),(44,1,4514),(45,1,2869),
                  (105,201,2249),(209,161,1)]:
        assert rows[L][0] == Fraction(a,b)
    return rows


def powers():
    for n in range(2,161):
        base = divide([1]*n,phi(n))
        assert len(primes(n)) <= 3 and min(base) >= 0
        assert energy(n,base) == 0
        k = n//prod(primes(n))
        v = divide([1]*(n//k),phi(n//k))
        assert base == [x for x in v for _ in range(k)]
        # Entrywise test of the block law, including interlaced fibres.
        small = kernel(n//k)
        assert kernel(n) == [k*small[i//k] if i%k == 0 else 0 for i in range(n)]
    # At 420, one class loses 43 sites and the other 42. The optimizer
    # splits total mass according to the two reciprocal costs.
    rows = curve()
    costs = [1/(1+rows[L][0]) for L in (43,42)]
    counts = [rows[L][1] for L in (43,42)]
    mix = [Fraction(0)]*335
    # On [0,335) the even fibre has 168 ticks and the odd fibre 167.
    for i,(mass,word) in enumerate(zip(costs,counts)):
        mix[1-i::2] = [mass*x/sum(word) for x in word]
    assert certify(420,335,mix) == 2/sum(costs)-1 == Fraction(1,36539)


def printed_certificates():
    body = (Path(__file__).resolve().parents[1]/'Inserts'/'CH17.THM001.md').read_text()
    for L,caption in [(42,'Successive runs'),(43,'Successive weights')]:
        lines = body.split('| First site | '+caption+' |',1)[1].split('\n\n',1)[0].splitlines()[2:]
        word = []
        for line in lines:
            i,*data = map(int,re.findall(r'\d+',line))
            assert i == len(word)
            if L == 42:
                assert len(data)%2 == 0
                for x,n in zip(data[::2],data[1::2]):
                    word += [x]*n
            else:
                word += data
        assert len(word) == 84
        word += word[::-1][L-42:]
        assert word == curve()[L][1]
        assert certify(210,210-L,word) == curve()[L][0]
    base = divide([1]*210,phi(210))
    for i in range(6):
        assert sum(base[j-i] for j in (5,8,9,157,158,161)) == -1


def svg():
    rows = curve()
    def x(i):
        return 102+4*i
    def y(z):
        return 374-36*(log10(z)+4) if z else 429
    points = ' '.join(f'{x(i)},{y(v):.2f}' for i,(v,_) in enumerate(rows) if i>=43)
    items = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 984 522" aria-labelledby="name detail" role="img">',
        '<title id="name">The first compulsory signal on a smaller wheel</title>',
        '<desc id="detail">The least visible energy is zero through 42 missing sites, then rises from one over 18269 at 43 sites to 161 at 209. The positive scale is logarithmic.</desc>',
        '<rect width="984" height="522" rx="14" fill="#f7f6f0"/>',
        '<g font-family="Helvetica,Arial,sans-serif" fill="#163445" font-size="18">',
        '<text x="34" y="40" font-weight="bold" font-size="25">Least energy visible on proper divisors of 210</text>',
        '<text x="34" y="72">Each positive step on the vertical scale is a factor of ten.</text>',
        '<rect x="102" y="103" width="168" height="340" fill="#dbece4"/>',
        '<text text-anchor="middle" x="186" y="234" font-size="17">All faces</text>',
        '<text text-anchor="middle" x="186" y="257" font-size="17">can agree</text>',
        '<text text-anchor="middle" x="186" y="280" font-size="17">with Haar</text>'
    ]
    for v,label in [(0,'0'),(.0001,'0.0001'),(.001,'0.001'),(.01,'0.01'),(.1,'0.1'),(1,'1'),(10,'10'),(100,'100')]:
        h = y(v)
        items.extend([f'<path d="M102 {h}h836" stroke="#69818c" opacity=".36"/>',
                      f'<text x="88" y="{h+6}" text-anchor="end">{label}</text>'])
    for i in [0,42,70,105,140,175,209]:
        items.extend([f'<path d="M{x(i)} 444v7" stroke="#163445"/>',
                      f'<text x="{x(i)}" y="474" text-anchor="middle">{i}</text>'])
    items += ['<path d="M102 429H270" stroke="#14745c" stroke-width="5"/>',
              f'<polyline points="{points}" stroke="#154f84" stroke-width="3" fill="none"/>']
    for i,label,dx,dy in [(43,'1 / 18 269',15,3),(105,'201 / 2 249',10,30),(209,'161',-48,-4)]:
        h = y(rows[i][0])
        items += [f'<circle cx="{x(i)}" cy="{h:.2f}" r="5.5" fill="#a63726"/>',
                  f'<text x="{x(i)+dx}" y="{h+dy:.2f}" font-weight="bold" fill="#912f20">{label}</text>']
    items += ['<text x="520" y="504" text-anchor="middle">Length of the missing run</text>','</g>','</svg>']
    return '\n'.join(items)+'\n'


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    powers()
    printed_certificates()
    picture = svg()
    dest = Path(__file__).resolve().parents[1]/'Figures'/'arc.svg'
    if args.write:
        dest.write_text(picture)
    assert dest.read_text() == picture
    print('ARC: all 210 exact prices, cross-check by divisor inversion, radicals 2–160, mixed 420 example.')
