"""Exact finite checks for the tariff chapter. No packages beyond Python needed.

Run from anywhere. Pass --figure to regenerate ../Figures/tariffs.svg.
These checks do not replace the analytic arguments or verify asymptotics.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, prod, isqrt, comb
from pathlib import Path
from sys import argv


def primes(y):
    return [q for q in range(2, y + 1) if all(q % k for k in range(2, isqrt(q) + 1))]


def counts(f):
    m = len(f)
    prefix = [0]
    for v in f * 2:
        prefix.append(prefix[-1] + v)
    return [[prefix[a + l] - prefix[a] for l in range(m + 1)] for a in range(m)]


def boundary_test(f):
    m = len(f)
    c = counts(f)
    levels = [Q(0)] * (m-1).bit_length()

    def walk(a, size, j):
        if size <= 1:
            return
        l = size // 2
        value = abs(c[a][l] - Q(l * c[a][size], size))
        levels[j] = max(levels[j], value)
        walk(a, l, j + 1)
        walk(a + l, size - l, j + 1)

    walk(0, m, 0)
    d = Q(sum(f), m)
    cap = sum(levels, Q(0))
    for a, row in enumerate(c):
        for length, seen in enumerate(row):
            assert abs(seen - d * length) <= (cap if a == 0 or a + length == m else 2 * cap)
    return m * (m + 1)


def variance_test(qs):
    m = prod(qs)
    f = [int(gcd(i, m) == 1) for i in range(m)]
    v = sum(f)
    # This sums the scaled squared error directly over all M*M pairs.
    energy = sum((m * value - l * v)**2 for row in counts(f)
                 for l, value in enumerate(row[:-1]))
    assert 6 * energy == (v * m * 2**len(qs) - v*v) * m*m
    return m*m


def pullback():
    checked = 0
    for m in range(2, 14):
        for step in range(1, 2*m+1):
            h = gcd(step, m)
            n = m // h
            for a in range(m):
                for b in range(m):
                    direct = [t for t in range(n) if (a+step*t-b) % m == 0]
                    residue = ((b-a)//h * pow(step//h, -1, n)) % n
                    assert direct == ([] if (b-a)%h else [residue])
                    checked += 1
    return checked


def truncation():
    checked = 0
    axes = (2,3,5)
    m = prod(axes)
    for mask in range(2**sum(axes)):
        u = mask
        sets = []
        for p in axes:
            sets.append({j for j in range(p) if (u>>j)&1})
            u >>= p
        f = [all(a % p not in forbidden for p, forbidden in zip(axes, sets)) for a in range(m)]
        v = sum(f)
        t = [len(d) for d in sets]
        assert v == prod(p-b for p,b in zip(axes,t))
        D = sum(b*(m//p) for p,b in zip(axes,t))  # m times expected hits
        # The error for degree 3 has no omitted terms on these three axes.
        err = prod(1 + b for b in t) - 1
        for row in counts(f):
            for l, s in enumerate(row):
                assert abs(m*s - l*v) <= m*err
                assert m*s >= l*(m-D) - m*sum(t)
                checked += 1
    # Odd truncations at points with up to 22 independent strikes.
    for b in range(23):
        for k in range(1, 23, 2):
            under = sum((-1)**i * comb(b,i) for i in range(k+1))
            assert under <= int(b == 0) <= under+comb(b,k+1)
    return checked


def concentrated(qs, cut):
    m = prod(qs)
    choices = [range(p // cut) for p in qs]
    R = sum(p - p // cut for p in qs)
    high = sum((m // p) * (p // cut - 1) for p in qs)
    assert len(set(qs)) == len(qs) and all(q in primes(max(qs)) for q in qs)
    assert 5*high < m and all(gcd(m // p, p) == 1 for p in qs)
    return m, choices, R


def finite_certificates():
    qs = primes(563)[-8:]
    assert qs == [503,509,521,523,541,547,557,563]
    m, choices, R = concentrated(qs,40)
    v = prod(map(len,choices))
    assert v == 748526688 and R == 4161
    assert (m//2)*v > m*374263343
    assert 8*R*5630 == 187411440 and prod(primes(563)).bit_length() <= 5630
    ps = primes(163)
    m = prod(ps)
    d = Q(prod(p-1 for p in ps),m)
    assert len(ps)==38 and 8*len(ps)*m.bit_length()==64448
    assert (d*2**38-d*d)/6 > 70508**2
    assert sum((a%3==0) != ((2*a+1)%3==0) for a in range(15)) == 10
    assert gcd(449*899,prod(primes(23)))==1 and 29*31 == 899
    assert 11%2==1 and Q(11%2,2)/2 + Q(11%3,3)/2 == Q(7,12)
    assert Q((-11)%2,2)/2 + Q((-11)%3,3)/2 == Q(5,12)
    assert Q(15,210) == Q(1,14)
    unit = lambda a: gcd(a,210)==1
    for h, direct, allgaps, vd, vg in [
        (2,[11,17,29,41],[11,17,29,41],15,15),
        (6,[11,13,17,23,31,37,41],[23,31],30,14)
    ]:
        endpoints = lambda n: unit(n) and unit(n+h)
        gaps = lambda n: endpoints(n) and all(not unit(n+j) for j in range(1,h))
        assert [n for n in range(8,50-h) if endpoints(n)]==direct
        assert [n for n in range(8,50-h) if gaps(n)]==allgaps
        assert sum(map(endpoints,range(210)))==vd and sum(map(gaps,range(210)))==vg
    assert 3**4*193==15633 and 2*3*5*193==5790 and 5**6==15625
    for c, rad, y, hits in [(9,6,3,0),(15633,5790,193,2)]:
        assert c**20>rad**21
        assert (y*y-1)//c-y//c == sum(n%c==0 for n in range(y+1,y*y)) == hits
    for p in range(1,14):
        for l in range(1,p+1):
            def strikes(u):
                return all(any((a+j)%p in u for j in range(l)) for a in range(p))
            opt = (p+l-1)//l
            assert strikes(set(range(0,p,l)))
            assert not any(strikes(set(s)) for s in combinations(range(p),opt-1))
    for a, first in [(1, 2), (2, 0)]:
        u, v = first, 1
        for n in range(1, 24):
            if n in primes(23)[3:]:
                divisors = [q for q in primes(isqrt(v)) if v % q == 0]
                assert all(q % (2*n) in (1, 2*n-1) for q in divisors)
                if (a,n) == (2,7):
                    assert v == 13**2 and divisors == [13]
                if (a,n) == (1,23):
                    assert v == 64079 == 139*461 and divisors == [139]
            u, v = v, u + a*v
    # A failure of the projection that reduces a reachable residue without
    # dividing by the shared gcd first.
    assert {u%2 for u in (1,7)} == {1}
    assert [t for t in range(2) if (1+6*t)%12 in (1,7)] == [0,1]


def footprint(xs,p):
    return sum(len({x%q for x in xs if x%q}) for q in primes(p))


def family_tests():
    checked=0
    for p in primes(113)[4:]:
        def inside(x):
            return p<x<p*p
        n0 = (p-1).bit_length()
        for sign in (-1,1):
            row = [k*2**n0+sign for k in range(1,p+2,2) if inside(k*2**n0+sign)]
            assert 4*len(row)>=p-8
            for q in primes(p)[1:]:
                assert len({x%q for x in row}) == min(len(row),q)
        pier = {2**a*3**b+1 for a in range(2*n0+1) for b in range(2*n0+1) if inside(2**a*3**b+1)}
        families = [pier]+[{n*2**n+sign for n in range(1,2*n0+1)
                              if inside(n*2**n+sign)} for sign in (-1,1)]
        for xs in families:
            m=len(xs)
            actual=m*len(primes(p))-footprint(xs,p)
            assert 0<=actual<= (m+comb(m,2))*((p*p).bit_length()-1)
            checked+=1
    return checked


def figure():
    # The lower bar is a genuine histogram of the CRT representatives.
    qs = (109,137,149)
    m, choices, _ = concentrated(qs,15)
    values = [sum(t*(m//p) for p,t in zip(qs,ts)) for ts in product(*choices)]
    assert len(set(values))==567 and max(values)<m//5
    histogram = [0]*60
    for v in values:
        histogram[(v*60)//m]+=1
    pieces = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="460" viewBox="0 0 1000 460" role="img" aria-labelledby="tr-title tr-description">',
              '<title id="tr-title">From the 30-wheel to an empty half-period</title>',
              '<desc id="tr-description">Eight units occupy thirty places. Three independent tests on larger primes place all 567 survivors in the first fifth of their product period.</desc>',
              '<rect width="1000" height="460" fill="#fcfbf7"/>',
              '<g font-family="Helvetica,Arial,sans-serif" fill="#192d44">']
    def label(x,y,t,size=17,anchor='start',weight=400,color='#192d44'):
        pieces.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" font-size="{size}" fill="{color}">{t}</text>')
    def rect(x,y,w,h,fill):
        pieces.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
    label(50,38,'A   ·   One split of the wheel of thirty',23,weight=700)
    label(950,38,'8 survivors',18,'end',600,'#00675e')
    for n in range(30):
        u=gcd(n,30)==1
        rect(50+30*n,66,28,34,'#00766d' if u else '#e4e9ef')
        label(64+30*n,89,str(n),15,'middle',600,'white' if u else '#384b60')
    for x,w,text in [(50,208,'1 of 7'),(260,238,'3 of 8'),(500,448,'4 of 15')]:
        rect(x,107,w,3,'#9b5031')
        label(x+w/2,135,text,16,'middle')
    label(50,170,'Left child expected 28/15 and observed 1. Its signed excess is −13/15.',18)
    rect(50,194,900,1,'#c7cfd5')
    label(50,230,'B   ·   Three prime axes, one occupied arc',23,weight=700)
    label(950,230,'567 survivors',18,'end',600,'#00675e')
    label(50,260,'Modulo 109, 137 and 149 allow 7, 9 and 9 scaled residues, respectively.',18)
    rect(50,280,180,94,'#d7f0e9')
    rect(230,280,270,94,'#edf0f3')
    rect(500,280,450,94,'#fde6cf')
    for i,c in enumerate(histogram):
        h=87*c//max(histogram)
        if c:rect(50+15*i,374-h,13,h,'#00766d')
    label(725,334,'No survivors in this half',20,'middle',600,'#874222')
    for x,t in [(50,'0'),(230,'1/5'),(500,'1/2'),(950,'1')]:
        rect(x,374,1,7,'#192d44')
        label(x,401,t,16,'middle')
    label(50,436,'Position as a fraction of the full period. Each bar counts one sixtieth of a turn.',17)
    pieces.append('</g></svg>')
    return '\n'.join(pieces)+'\n'


if __name__ == '__main__':
    finite_certificates()
    checked = sum(boundary_test(f) for m in range(1,11) for f in product((0,1),repeat=m))
    print("Fixed-tree cases:",checked)
    print("Start / length pairs:",sum(variance_test(qs) for qs in
             ((2,), (3,5), (2,3,5), (3,5,7), (2,3,5,7))))
    print("AP pullbacks:",pullback())
    print("Inclusion-exclusion cases:",truncation())
    print("Sparse footprints:",family_tests())
    svg=Path(__file__).resolve().parents[1]/'Figures'/'tariffs.svg'
    if '--figure' in argv:
        svg.write_text(figure(),encoding='utf-8')
    assert svg.read_text(encoding='utf-8') == figure()
    print("PASS. Counterexamples, arithmetic windows, cycle minima and figure checked.")
