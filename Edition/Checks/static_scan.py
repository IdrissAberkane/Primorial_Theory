"""Independent static twin-window replay.

Run from anywhere with Python 3.10+ and a C++17 compiler supporting __uint128_t.
Default: verify five windows through 8192 in a temporary directory.
Pass --large to add 100000 and 131040. Pass --reuse DIR to inspect prior CSVs
and cut certificates without recomputing them. Do not mix the two modes
when reporting the scope of an independent check.
"""
import argparse
import csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from contextlib import nullcontext
from hashlib import sha256
from io import TextIOWrapper
from itertools import product
from math import ceil, factorial, isqrt, prod
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SIZES = (43, 250, 1000, 5000, 8192, 100000, 131040)
EXPECTED = [(8, 13, 2, 0, 0, 0), (41, 55, 0, 0, 0, 0),
            (123, 170, 1, 0, 1, F(1, 4)), (368, 450, 21, 1, 1, 1),
            (524, 621, 1, 0, 1, F(1, 2)), (3749, 4073, 0, 0, 0, 0),
            (4675, 5021, 424, 0, 0, 0)]


def compare_peaks(z, path, archive):
    with path.open() as stream:
        table = [tuple(map(int, row.values())) for row in csv.DictReader(stream)]
    by_q = defaultdict(list)
    for sz, w, H, q, R, loss, M, a, terminal in table:
        assert sz == z and a < q and loss <= M and terminal <= M
        by_q[q].append((w, H, R, loss, M, a, terminal))
    assert H == (z*z-1)//6 - (z+1)//6
    primes = [q for q in range(5,z+1,2) if all(q%p for p in range(3,isqrt(q)+1,2))]
    skip = primes.index(w)+1
    assert prod(primes[:skip]) <= z < prod(primes[:skip+1])
    assert sorted(by_q) == primes[skip:]
    # A rational upper bound on log(q), from log(2) < 7/10, proves
    # every charged test is above the floor on these seven histories.
    prev = None
    peak = {}
    ties = {}
    for q, entries in sorted(by_q.items()):
        for v in entries:
            assert v[:5] == entries[0][:5] and v[:2] == (w, H)
        _, _, R, loss, M, a, terminal = entries[0]
        if prev is not None:
            assert R == prev
        prev = R-loss
        assert prev*q*10 >= H*7*q.bit_length(), (z,q,prev)
        peak[q] = (w, H, R, loss, M, a, len(entries), terminal)
        for *_, b, c in entries:
            assert (q,b) not in ties
            ties[q,b] = c
    assert len(peak) == len(by_q)
    assert sum(F(7,10)**k/factorial(k) for k in range(5)) > 2
    # Compare only after physical enumeration. No executable packet input.
    def fingerprint(rows):
        lines = (','.join(map(str, row)) + '\n' for row in sorted(rows))
        return sha256(''.join(lines).encode('ascii')).hexdigest()

    with (HERE/'Reference/peaks.csv').open() as stream:
        reference, = (r for r in csv.DictReader(stream) if int(r['z']) == z)
    assert fingerprint((q, *v) for q, v in peak.items()) == reference['peaks'], z
    assert fingerprint((q, a, n) for (q, a), n in ties.items()) == reference['ties'], z
    if archive is None:
        return by_q, prev

    # Optional direct row comparison for custodians of the original deposit.
    def source(name, keys, values):
        with archive.open('Static_2026-12-18/data/'+name+'.csv') as stream:
            out = {}
            for r in csv.DictReader(TextIOWrapper(stream)):
                if int(r['z']) == z:
                    k = tuple(int(r[key]) for key in keys)
                    assert k not in out
                    out[k] = tuple(int(r[key]) for key in values)
            return out
    assert {(q,):v for q,v in peak.items()} == source('peak_stats',['q'],
                                'w H R d M phase ties terminal'.split())
    assert {k:(v,) for k,v in ties.items()} == source('peak_ties',['q','phase'],['terminal'])
    return by_q, prev


def verify_cut(z, path, rows, end):
    need = {q:r[0][4]-r[0][3] for q,r in rows.items() if r[0][4]>r[0][3]}
    phases = {q:[x[5] for x in rows[q]] for q in need}
    sizes = {(q,x[5]):x[6] for q in need for x in rows[q]}
    profiles = prod(map(len, phases.values()))
    with path.open() as stream:
        for capacity in (1, 2):
            sz, cap, sites, expanded, demand, matched, c = map(int, next(stream).split())
            assert (sz,cap,sites,expanded) == (z,capacity,end,len(sizes))
            assert demand == sum(need[q] for q,a in sizes)
            C = [tuple(map(int,next(stream).split())) for _ in range(c)]
            hist = list(map(int,next(stream).split()))
            assert len(hist) == 1<<c and sum(hist) == end and min(hist)>=0
            assert len(set(C)) == c and set(C) <= set(sizes)
            D = []
            for B in range(1<<c):
                space = sum(n*min(cap,(B&mask).bit_count()) for mask,n in enumerate(hist))
                if B.bit_count()==1:
                    assert space == sizes[C[B.bit_length()-1]]
                D.append(sum(need[q] for j,(q,_) in enumerate(C) if B>>j&1)-space)
            assert max(D)==D[-1]==demand-matched
            if cap==2:
                assert matched == demand
                continue
            # The distribution on the cut. Treat each distinct phase outside
            # it as a different choice, even though its selected mask is empty.
            mask_for = {r:1<<j for j,r in enumerate(C)}
            active = sorted(set(q for q,a in C))
            histogram = Counter()
            for chosen in product(*(phases[q] for q in active)):
                mask = sum(mask_for.get(item,0) for item in zip(active,chosen))
                deficit = max(v for J,v in enumerate(D) if J & ~mask == 0)
                histogram[deficit] += 1
            bad = 1-F(histogram[0],sum(histogram.values()))
            answer = (len(need), expanded, demand-matched, min(histogram), max(histogram), bad)
            assert answer == EXPECTED[SIZES.index(z)], (z,answer)
            print(z,'terminal',end,'primes',len(rows),'possible selections',profiles,
                  'physical demand',sum(need.values()),'on cut',histogram,'bad fraction',bad)
        assert not stream.read().strip()


def log_bounds(x):
    # Positive x >= 1. Reduce to the interval [1,2], then use atanh.
    assert x>=1
    def series(y):
        t = (y-1)/(y+1)
        low = 2*sum(t**j/j for j in range(1,40,2))
        return low, low+2*t**41/(41*(1-t*t))
    x=F(x)
    n=0
    while x>2:
        n+=1
        x/=2
    return tuple(a+n*b for a,b in zip(series(x),series(F(2))))


def prices(z,filename,rows,end):
    # From a second physical history through x, compare paired counts with
    # the complete list. Count individual arms as well, even after breakage.
    w,H=next(iter(rows.values()))[0][:2]
    x=max(w,int(z**(200/427)))
    assert z**200 < (x+1)**427 and (x==w or x**427<=z**200)
    early=defaultdict(list)
    with filename.open() as f:
        for record in csv.DictReader(f):
            sz,q,a,h,m=map(int,record.values())
            assert sz==z and a==len(early[q]) and 0<=h<=m
            early[q].append((h,m))
    assert list(early)==[q for q in range(5,x+1) if all(q%p for p in range(2,isqrt(q)+1))]
    R,N=H,2*H
    first=F(0)
    for q,counts in early.items():
        assert len(counts)==q and tuple(map(sum,zip(*counts)))==(2*R,N)
        if q>w:
            peak=max(h for h,m in counts)
            assert rows[q][0][2:5]==(R,counts[0][0],peak)
            assert [r[5] for r in rows[q]]==[a for a,(h,m) in enumerate(counts) if h==peak]
            first+=F(max(N*h-2*R*m for h,m in counts),R*N)
        R-=counts[0][0]
        N-=counts[0][1]
    assert N>=2*R and R>=end>0
    def rate(r):
        return F(1,r)-F(2,N-R+r)
    scale=10**14
    r=R
    direct=extra=0
    for q,phases in sorted(rows.items()):
        if q>x:
            _,_,before,loss,peak,*_=phases[0]
            assert before==r
            direct+=ceil(rate(r)*peak*scale)
            extra+=ceil(rate(r)*(peak-loss)*scale)
            r-=loss
    assert r==end
    denom=log_bounds(z)[0]
    integral=log_bounds(F(R,end))[1]-2*log_bounds(F(N,N-R+end))[0]
    # One unit of capacity per site. Verify_cut proves at most one actual
    # unpaid unit in all seven cases. Its price cannot exceed rate(end).
    coarse=(first+integral+(end+EXPECTED[SIZES.index(z)][4])*rate(end))/denom
    counted=(first+integral+F(extra,scale))/denom
    sharp=(first+F(direct,scale))/denom
    upper=tuple(ceil(10**6*v) for v in (coarse,counted,sharp))
    print(z,x,R,N,end,'early',float(first),'integral',float(integral),
          'paid',float(rate(end)*end),'bounds per million',upper)
    bounds=((324331,211214,196878),(315468,209501,203517),
            (287993,184150,181717),(252802,158020,157199),
            (244061,152123,151520),(203850,126965,126841),
            (199587,124165,124062))
    assert upper==bounds[SIZES.index(z)] and sharp<=counted and sharp<F(1,4)


def replay(folder, opts):
    if not opts.reuse:
        for target in ('counts','assignment','entry'):
            subprocess.run(['c++','-std=c++17','-O3','-pthread','-Wall','-Wextra','-Werror',
                            HERE/('static_'+target+'.cpp'), '-o',folder/target],check=True)
    total = ties = 0
    with (ZipFile(opts.archive) if opts.archive else nullcontext()) as archive:
        for z in SIZES if opts.large else SIZES[:5]:
            peaks, cut = folder/f'peaks{z}.csv', folder/f'cut{z}.txt'
            if not opts.reuse:
                with peaks.open('xb') as f:
                    subprocess.run([folder/'counts',str(z),str(opts.threads)],stdout=f,check=True)
                with peaks.open('rb') as f, cut.open('xb') as g:
                    subprocess.run([folder/'assignment'],stdin=f,stdout=g,check=True)
            entry = folder/f'entry{z}.csv'
            data, end = compare_peaks(z, peaks, archive)
            verify_cut(z, cut, data, end)
            if not opts.reuse:
                w = next(iter(data.values()))[0][0]
                x = max(w,int(z**(200/427)))
                with entry.open('xb') as f:
                    subprocess.run([folder/'entry',str(z),str(x),str(opts.threads)],stdout=f,check=True)
            prices(z,entry,data,end)
            total += len(data)
            ties += sum(map(len,data.values()))
    print('PASS',total,'prime tests,',ties,'maximizing rows including zero demand.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--threads',type=int,choices=range(1,11),default=4)
    parser.add_argument('--archive',type=Path,help='Additionally compare individual rows to the local deposit.')
    parser.add_argument('--reuse',type=Path)
    parser.add_argument('--large',action='store_true')
    opts=parser.parse_args()
    if opts.reuse:
        replay(opts.reuse.resolve(), opts)
    else:
        with tempfile.TemporaryDirectory() as out:
            replay(Path(out), opts)
