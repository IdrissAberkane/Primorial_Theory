"""Finite checks for the Robin chapter, Python 3.10+ and standard library only.

Run python3 -B Edition/Checks/robin.py for the independent enumeration.
Supply --oeis /path/to/b004394.txt for all 8,436 terms and the chart.
The exact input is https://oeis.org/A004394/b004394.txt (see SHA256 below).
Add --write to regenerate the SVG, otherwise it is checked without writing.
No online access is used.
"""
import argparse
import hashlib
import re
from decimal import Decimal as D, getcontext
from functools import lru_cache
from math import factorial, isqrt, prod
from pathlib import Path

SHA256 = "1ebad18589fe343573a37cbd4c889fd96de87c2ea286dcc1d4fb6c6f2af9208e"
LIMIT = 10**18
FIGURE = Path(__file__).resolve().parents[1] / "Figures" / "robin.svg"
getcontext().prec = 34
PRIMES = tuple(p for p in range(2, 2801) if all(p % q for q in range(2, isqrt(p)+1)))


def log_bounds(a, b=None):
    """Decimal.ln rounds to nearest. Take adjacent representable endpoints."""
    lo = D(a).ln()
    hi = lo if b is None else D(b).ln()
    return lo.next_minus(), hi.next_plus()


def gamma_bounds(m=100_000):
    # H_m - log(m+1) < gamma < H_m - log(m). Bound each summand in integers.
    base = 10**15
    a = sum(base//j for j in range(1, m+1))
    lo = (D(a)/base - log_bounds(m+1)[1]).next_minus()
    hi = (D(a+m)/base - log_bounds(m)[0]).next_plus()
    assert D("0.57720") < lo < hi < D("0.57723")
    return lo, hi


def score(n, numerator, denominator):
    """Enclose log(numerator / denominator) - log log log(n)."""
    a, b = log_bounds(numerator)
    c, d = log_bounds(denominator)
    u, v = log_bounds(*log_bounds(*log_bounds(n)))
    return ((a-d).next_minus()-v).next_minus(), ((b-c).next_plus()-u).next_plus()


def profiles(n=1, sigma=1, exps=(), cap=LIMIT.bit_length()):
    yield n, sigma, exps
    q = PRIMES[len(exps)]
    factor = 1
    for j in range(1, cap+1):
        n *= q
        if n > LIMIT:
            break
        factor = factor*q+1
        yield from profiles(n, sigma*factor, exps+(j,), j)


def records(pairs):
    a, b = 1, 0
    for n, s in pairs:
        if s*a > b*n:
            yield n, s
            a, b = n, s


def missing_labels(n, exps, *, scan=False):
    """Return p, r, s and the first missing p-smooth label of ROB.COR002."""
    qs = PRIMES[:len(exps)]
    p, r = qs[-1], PRIMES[len(qs)]
    s = qs[exps.index(1)]  # first supported prime strictly above x_2
    m = min(q**(a+1) for q, a in zip(qs, exps))
    assert m <= s*s and n % m and n % r
    if scan:
        # Check both minima directly, without using the prime-power formula.
        def smooth(d):
            for q in qs:
                while d % q == 0:
                    d //= q
            return d == 1

        assert next(d for d in range(1,r+1) if n % d) == min(m,r)
        assert next(d for d in range(1,s*s+1) if n % d and smooth(d)) == m
    return p, r, s, m


def cutoff_test(rows, rec):
    """Exact finite regression. The eventual s² formula has early exceptions."""
    exponents = {n:e for n,_,e in rows}
    checks = [(n,*missing_labels(n,exponents[n],scan=True)) for n,_ in rec if n > 5040]
    assert len(checks) == 89 and all(r < m for n,p,r,s,m in checks)
    exceptions = [n for n,p,r,s,m in checks if m != s*s]
    assert len(exceptions) == 31
    assert exceptions[0] == 25200 and exceptions[-1] == 149602080797769600
    print("First missing label r, exceptions to the supported s² cutoff:",len(checks),len(exceptions))


def enumerate_records():
    gamma_lo, _ = gamma_bounds()
    direct = [0]*10081
    for d in range(1, len(direct)):
        for n in range(d, len(direct), d):
            direct[n] += d
    assert max((21*direct[n]-80*n, n) for n in range(5041, 10080)) == (0, 7560)
    assert score(5041, 80, 21)[1] < gamma_lo
    assert (10*direct[10080] == 39*10080 and
            all(10*direct[n] < 39*n for n in range(1, 10080)))
    rows = sorted(profiles())
    rec = list(records((n, s) for n, s, _ in rows))
    cutoff_test(rows, rec)
    assert list(records(enumerate(direct[1:], 1))) == rec[:20]
    assert all(score(n, s, n)[1] < gamma_lo for n, s in rec if n > 5040)
    # The five smallest supports. Above the cutoff use the infinite product cap.
    assert score(3_000_000, 2310, 480)[1] < gamma_lo
    small = [(n,s) for n,s,e in rows if 10080 <= n < 3_000_000 and len(e) <= 5]
    assert len(small) == 272 and all(score(n,s,n)[1] < gamma_lo for n,s in small)
    # On support through 13 an independent optimizer certificate includes all
    # profiles below 10^10. Larger integers lose even at the infinite product.
    opt = [(n,score(n,s,n)) for n,s,e in rows if n < 10**10 and len(e) == 6]
    winner = dict(opt)[720720]
    assert score(10**10, 1001, 192)[1] < winner[0]
    assert all(limits[1] < winner[0] for n,limits in opt if n != 720720)
    print("Profiles, ceiling, strict records, last record:", len(rows), LIMIT, len(rec), rec[-1][0])
    print("Through 11:", len(small), "profiles. Through 13:", len(opt), "profiles, winner 720720.")
    assert (len(rows), len(rec), rec[-1][0]) == (32749,108,897612484786617600)
    return rec


@lru_cache(maxsize=None)
def primorial(p):
    return prod(q for q in PRIMES if q <= p)


def oeis_rows(path):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("This file is not the pinned OEIS snapshot. Check the source first.")
    for line in raw.decode("ascii").splitlines():
        # Entries 2001 through 8436 appear as comments with compact products.
        m = re.fullmatch(r"(?:# )?(\d+) (\d[\d!#]*)", line.strip())
        if not m:
            continue
        i, encoded = m.groups()
        assert re.fullmatch(r"(?:\d+[!#])*\d*", encoded)
        n = 1
        for digits, op in re.findall(r"(\d+)([!#]?)", encoded):
            v = int(digits)
            if op == "#":
                assert v <= PRIMES[-1]
                n *= primorial(v)
            elif op == "!":
                n *= factorial(v)
            else:
                n *= v
        yield int(i), n


def sigma_and_exponents(n):
    s, cap = 1, n.bit_length()
    exps = []
    for q in PRIMES:
        if n == 1:
            return s, tuple(exps)
        a, t = 0, 1
        while n % q == 0:
            n //= q
            a += 1
            t = q*t + 1
        assert 1 <= a <= cap
        exps.append(a)
        cap = a
        s *= t
    raise AssertionError("Missing prime in factorization")


def check_oeis(path, rec):
    rows = list(oeis_rows(path))
    assert len(rows) == 8436 and rows[-1][1] == primorial(2719)*primorial(71)*factorial(15)*34
    assert [n for i,n in rows if n <= LIMIT] == [n for n,s in rec]
    gamma_lo, _ = gamma_bounds()
    bounds = []
    exceptions = []
    m, t = 0, 0
    for j, (i, n) in enumerate(rows, start=1):
        s, exps = sigma_and_exponents(n)
        assert i == j and m < n and (m == 0 or s*m > n*t)
        m, t = n, s
        if n > 5040:
            p, r, next_square, gap = missing_labels(n, exps)
            assert r < gap
            if gap != next_square**2:
                exceptions.append((i,p,r,next_square,gap))
            lo, hi = score(n, s, n)
            assert hi < gamma_lo and hi-lo < D("1e-27")
            bounds.append((i,lo,hi))
    assert len(exceptions) == 402 and exceptions[-1] == (3639,1153,1163,47,2197)
    print("OEIS exceptions to the supported s² cutoff, last example:",len(exceptions),exceptions[-1])
    up, down = [], []
    for (i,a,b), (j,c,d) in zip(bounds, bounds[1:]):
        assert a > d or b < c
        (down if a > d else up).append(j)
    print("OEIS first, last indices above 5040:",bounds[0][0],bounds[-1][0])
    print("Rises, drops, last drop ends at index:",len(up),len(down),down[-1])
    print("Minimum:",min(bounds,key=lambda r:r[1]),"maximum:",max(bounds,key=lambda r:r[1]))
    print("First five:",[(i,float(lo)) for i,lo,_ in bounds[:5]])
    print("Last entry digits:",len(str(m)))
    return [(i,float(a)) for i,a,b in bounds], len(down)


def band_test():
    """Compare the two finite band formulas with Decimal arithmetic.

    This is numerical regression only. These tolerances have no analytic role.
    """
    def kernel(t):
        return 1/(D(t)*D(t).ln())

    def scale(t):
        return D(t).sqrt()*D(t).ln()

    def deficit(k):
        z = (D(k)+D("0.5"))**2
        count = sum(k*k < q <= (k+1)**2 for q in PRIMES)
        return z, 2*k+1-count*z.ln(), count

    def segment(m):
        y = m*m
        lo, hi = kernel(y), kernel(4*y)
        constant = scale(y)*(lo-hi)
        start = 4-D(6).ln() + sum(deficit(k)[1] for k in range(2,m))
        steps = sum((kernel(z)-hi)*d for z,d,n in map(deficit,range(m,2*m)))
        return constant, constant*start+scale(y)*steps

    for m in range(2,14):
        y = m*m
        assert 16*y < PRIMES[-1]
        a1,a4,a16 = kernel(y),kernel(4*y),kernel(16*y)
        def weight(z):
            return ((a4-a16)*(a1-kernel(z))/(a1-a4)
                    if z <= 4*y else kernel(z)-a16)

        c1,b1 = segment(m)
        c2,b2 = segment(2*m)
        direct = scale(4*y)*sum(weight(z)*d for z,d,n in map(deficit,range(m,4*m)))
        assert abs(direct-(b2-c2*b1/c1)) < D("1e-28")
        if m == 7:
            assert sum(deficit(k)[2] for k in range(7,14)) == 29
            assert sum(deficit(k)[2] for k in range(14,28)) == 93
            assert round(direct,6) == D("0.746736")
    print("Band identities verified at m = 2 through 13.")


def price_test(rec):
    """Check tied-price endpoint records against the independent enumeration."""
    records = dict(rec)
    for p in (5,7,11,13,17,19,23,29,31):
        eps = (1+1/D(p)).ln()/D(p).ln()
        n = 1
        for q in PRIMES:
            if q >= p:
                break
            cost = eps*D(q).ln()
            denom = q
            while (1+1/D(denom)).ln() > cost:
                n *= q
                denom = (denom+1)*q
            assert abs((1+1/D(denom)).ln()-cost) > D("1e-20")
        assert n*p <= LIMIT and n in records and n*p in records
        assert records[n*p] == records[n]*(p+1)
        assert any(n < t < n*p for t in records)
    print("Tied endpoint and intervening records verified through p = 31.")


def chart(points, drops):
    """Use one score per term. Enlargements have independent vertical scales."""
    ink, muted, grid = "#132D43", "#486176", "#D8E4E9"
    up, down, curve = "#007866", "#B8392D", "#194B9C"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="760" viewBox="0 0 1240 760" role="img" aria-labelledby="title description">',
           '<title id="title">Robin score along the superabundant sequence</title>',
           f'<desc id="description">Scores for terms 20 to 8436 stay below Euler’s constant. Magnified views show frequent reversals, including {drops} decreases across the sample.</desc>',
           '<rect width="1240" height="760" fill="#FAFCFD"/>',
           '<g font-family="Helvetica, Arial, sans-serif">']

    def label(x,y,t,size=17,color=ink,weight=400,anchor="start"):
        out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')

    def line(x,y,r,b,color=grid,w=1):
        out.append(f'<path d="M{x:.2f},{y:.2f}L{r:.2f},{b:.2f}" fill="none" stroke="{color}" stroke-width="{w}"/>')

    def panel(x,y,w,h,first,last,lo,hi,xticks,yticks,digits,zoom):
        def xval(i):
            return x + (i-first)*w/(last-first)

        def yval(t):
            return y + h*(hi-t)/(hi-lo)

        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white"/>')
        for i in xticks:
            line(xval(i),y,xval(i),y+h)
            label(xval(i),y+h+25,f"{i:,}",16,muted,anchor="middle")
        for t in yticks:
            line(x,yval(t),x+w,yval(t))
            label(x-10,yval(t)+5,f"{t:.{digits}f}",16,muted,anchor="end")
        pts = [(xval(i),yval(t)) for i,t in points if first <= i <= last]
        assert len(pts) == last-first+1 and all(y <= v <= y+h for u,v in pts)
        if zoom:
            for (u,v),(r,b) in zip(pts,pts[1:]):
                line(u,v,r,b,down if b>v else up,2.7)
            for u,v in pts:
                out.append(f'<circle cx="{u:.2f}" cy="{v:.2f}" r="3.3" fill="{ink}"/>')
        else:
            coords = " ".join(f"{u:.2f},{v:.2f}" for u,v in pts)
            out.append(f'<polyline points="{coords}" fill="none" stroke="{curve}" stroke-linejoin="round" stroke-width="1.75"/>')
            gamma = yval(0.5772156649015329)
            line(x,gamma,x+w,gamma,"#934B05",1.7)
            label(x+8,gamma-8,"Euler’s constant   0.577216",16,"#934B05",600)

    label(42,45,"Robin score along the superabundant sequence",31,weight=700)
    label(42,78,"F(n) = log(σ(n)/n) − log log log n",21,muted)
    label(1186,78,"8,417 terms   ·   OEIS A004394",19,muted,anchor="end")
    panel(103,104,1070,267,20,8436,.525,.585,[20,2000,4000,6000,8436],[.53,.54,.55,.56,.57],2,False)
    label(42,448,"First 21 terms above 5,040",21,weight=700)
    label(652,448,"Final 19 terms in the sample",21,weight=700)
    panel(103,471,450,178,20,40,.525,.565,[20,25,30,35,40],[.53,.54,.55,.56],2,True)
    panel(725,471,448,178,8418,8436,.57503,.575085,[8418,8424,8430,8436],[.57504,.57506,.57508],5,True)
    label(42,726,"Horizontal axes give the sequence index. Vertical scales differ.",17,muted)
    label(796,726,f"{len(points)-drops-1:,} rises",18,up,700)
    label(992,726,f"{drops:,} decreases",18,down,700)
    return "\n".join(out+["</g>","</svg>",""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oeis", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write and args.oeis is None:
        parser.error("--write requires --oeis")
    rec = enumerate_records()
    band_test()
    price_test(rec)
    if args.oeis:
        points, drops = check_oeis(args.oeis, rec)
        assert len(points) == 8417 and drops == 4549
        svg = chart(points, drops)
        if args.write:
            FIGURE.write_text(svg, encoding="utf-8")
        assert FIGURE.read_text(encoding="utf-8") == svg
        print("Figure verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    main()
