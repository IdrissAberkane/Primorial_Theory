"""Exact discrete current prices, with all heights scaled by M. Run with --write to draw."""
import argparse
from fractions import Fraction
from itertools import accumulate, product
from math import gcd
from pathlib import Path


def prefix(word):
    M, m = len(word), sum(word)
    return [m*j - M*v for j,v in enumerate(accumulate(word, initial=0))]


def prices(word):
    B = sorted(prefix(word)[:-1])
    return B[-1]-B[0], sum(abs(x-B[len(B)//2]) for x in B)


def nearest(M, m, L, C):
    # C = 2 M c, including half-integers in the units of the heights.
    N = [0]*L + [min(j-L, m, max(0, j-M+m, (2*m*j-C+M)//(2*M)))
                 for j in range(L, M+1)]
    word = [y-x for x,y in zip(N, N[1:])]
    assert set(word) <= {0, 1} and sum(word) == m and not any(word[:L])
    return word


def distance(k, n):
    return min(k % n, -k % n)


def least_work(M, m, L):
    g = gcd(M, m)
    a, n = m//g, M//g
    # Excess over rounding without constraints, in units of 1/n.
    F, A, B = [], [], []
    for k in range(a*L+1):
        loss = k-distance(k,n)
        A.append(loss+(A[k-a] if k >= a else 0))
        B.append(loss+(B[k-(n-a)] if k >= n-a else 0))
        F.append(A[-1]+B[-1]-loss)
    cost, centre = min((x+y,i) for i,(x,y) in enumerate(zip(F, reversed(F))))
    return g*(g*(n*n//4)+cost), g*centre


def exhaustive():
    cases = words = 0
    for M in range(2,13):
        best = {}
        for word in product((0,1), repeat=M):
            m = sum(word)
            if m in (0,M):
                continue
            words += 1
            r,w = prices(word)
            for L in range(word.index(1)+1):
                u,v = best.get((m,L), (r,w))
                best[m,L] = min(u,r), min(v,w)
        for (m,L),(r,w) in best.items():
            cases += 1
            g = gcd(M,m)
            C = max(m*L,M-g)
            assert C == r == prices(nearest(M,m,L,C))[0]
            cost,t = least_work(M,m,L)
            assert w == cost == prices(nearest(M,m,L,2*t))[1]
            assert m*((L+1)**2//4) <= w
            for k in range(0,m*L+1,g):
                d = nearest(M,m,L,2*k)
                assert sum(abs(x-k) for x in prefix(d)[:-1]) >= w
    print('FLOW exhaustive:', words, 'nonconstant words,', cases, 'prescribed-run problems')


def twin():
    raw = [int(gcd(i*(i+2),210) == 1) for i in range(72,282)]
    assert sum(raw) == 15 and not any(raw[:18])
    r,w = prices(raw)
    M = 210
    C = max(15*18,M-15)
    low,t = least_work(M,15,18)
    peak = nearest(M,15,18,C)
    assert prices(peak)[0] == C and prices(nearest(M,15,18,2*t))[1] == low
    print('FLOW wheel peak and work', Fraction(r,420), Fraction(w,M),
          'free minima', Fraction(C,420), Fraction(low,M),
          'work centre', Fraction(t,M), 'work of peak construction', Fraction(prices(peak)[1],M))
    return raw,peak


def svg(raw, peak):
    def px(i):
        return 74+4*i
    def py(b):
        return 319-80*b/210
    def path(seq):
        return ' '.join(f'{px(i)},{py(v):.2f}' for i,v in enumerate(prefix(seq)))
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 465" role="img" aria-labelledby="name detail">',
        '<title id="name">The cost of a missing run</title>',
        '<desc id="detail">Both masks lack the first eighteen starts. The twin mask leaves the band forced by the missing run. A freely placed binary mask stays inside the band.</desc>',
        '<rect width="960" height="465" rx="14" fill="#f8f6ef"/>',
        '<g font-family="Helvetica,Arial,sans-serif" fill="#193449" font-size="17">',
        '<text x="34" y="36" font-size="24" font-weight="bold">Cumulative deficit over one turn</text>',
        '<path d="M470 30h32" stroke="#164f82" stroke-width="4"/><text x="512" y="36">Twin mask</text>',
        '<path d="M634 30h32" stroke="#b04027" stroke-width="4"/><text x="676" y="36">Freely placed hits</text>',
        f'<rect x="74" y="{py(270):.2f}" width="840" height="{319-py(270):.2f}" fill="#d8ede4"/>',
        '<rect x="74" y="66" width="72" height="314" fill="#efcf83" opacity=".69"/>',
        '<text x="110" y="109" text-anchor="middle" font-size="15" font-weight="bold">VOID</text>',
    ]
    for y in (0,1,2,3):
        t = py(y*210)
        elements += [f'<path d="M74 {t}h840" stroke="#193449" opacity="{.6 if y == 0 else .19}"/>',
                     f'<text x="61" y="{t+6}" text-anchor="end">{y}</text>']
    elements += [f'<path d="M74 {py(270):.2f}h840" stroke="#207965" stroke-dasharray="7 4"/>',
                 f'<text x="61" y="{py(270)+5:.2f}" text-anchor="end" fill="#207965">9/7</text>']
    for i in (0,18,42,84,126,168,210):
        elements += [f'<path d="M{px(i)} 380v6" stroke="#193449"/>',
                     f'<text x="{px(i)}" y="405" text-anchor="middle">{i}</text>']
    for seq,col in ((raw,'#164f82'),(peak,'#b04027')):
        elements.append(f'<polyline points="{path(seq)}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>')
    elements += ['<text x="494" y="440" text-anchor="middle">Positions read from 72</text>', '</g>', '</svg>']
    assert all(62 <= py(x) <= 380 for x in prefix(raw))
    return '\n'.join(elements)+'\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    exhaustive()
    picture = svg(*twin())
    output = Path(__file__).resolve().parents[1]/'Figures'/'flow.svg'
    if args.write:
        output.write_text(picture)
    assert output.read_text() == picture
