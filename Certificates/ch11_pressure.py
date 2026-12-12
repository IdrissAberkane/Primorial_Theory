"""Chapter 11, (59)-(64). Regenerate the test function and check every row.

Only integer arithmetic is used. NumPy, when available, speeds up array
operations. Standard Python suffices (--scalar) but takes considerably longer.
Peak storage is about 1.3 GB. No downloaded data or external solver.
"""
from array import array
import sys
try:
    if '--scalar' in sys.argv:
        raise ImportError
    import numpy as np
except ImportError:
    np = None

D, V, A, C = 2**20, 301124, 1510365, 809384
N, T = 3**17, 74


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def row(f, i, rounded):
    """Literal row on half-coordinates. Read the worst of all three lifts."""
    n = len(f)
    m = n // 3
    vertical = V * int(f[(4*i-1) % n])
    horizontal = 0
    if i % 3 != 2:
        c = i % 3
        j = ((4*i-1)//3 if c else (2*i)//3) % m
        horizontal = (C if c else A) * int(min(f[j], f[j+m], f[j+2*m]))
    if rounded:
        return vertical//D + horizontal//D
    return 1000*(vertical + horizontal) - 1001*D*int(f[i])


def scalar_update(f):
    return array('I', (row(f, i, True) for i in range(len(f))))


def scale(dst, src, rate, add=False):
    """Chunked scale and floor, bounded by the test in vector_update."""
    step = 2**19
    for i in range(0, len(dst), step):
        out = dst[i:i+step]
        z = (src[i:i+step].astype(np.uint64)*rate) >> 20
        if add:
            np.add(out, z, out=out, casting='unsafe')
        else:
            out[:] = z


def vector_update(f):
    n = len(f)
    m = n//3
    require(int(f.max())*(V + A) < D*2**32, 'unsafe row update')
    g = np.minimum(f[:m], f[m:2*m])
    np.minimum(g, f[2*m:], out=g)
    t = np.empty_like(f)
    # From i=1 onward, 4i-1 runs through four successive copies of f.
    # The last term in the fourth copy, f[-1], was used already for i=0.
    t[0] = V*int(f[-1])//D
    i = 1
    for b in range(4):
        z = f[(3-b*n) % 4:(-1 if b == 3 else None):4]
        scale(t[i:i+len(z)], z, V)
        i += len(z)
    require(i == n, 'V row length')
    # For 3j and 3j+1 the reduced indices are 2j and 4j+1, modulo m.
    for step, r, rate in ((2, 0, A), (4, 1, C)):
        i = 0
        for b in range(step):
            z = g[(r-b*m) % step::step]
            scale(t[r::3][i:i+len(z)], z, rate, True)
            i += len(z)
        require(i == m, 'X row length')
    return t


def make_f():
    f = array('I', [D]) if np is None else np.array([D], dtype=np.uint32)
    for t in range(1, T+1):
        if len(f) < N:
            f = f*3 if np is None else np.tile(f, 3)
        new = scalar_update(f) if np is None else vector_update(f)
        # Compare with ordinary Python integers, exhaustively on small levels.
        indices = range(len(f)) if len(f) <= 6561 else (
            (j*1000003 + t*677) % len(f) for j in range(1024))
        for i in indices:
            require(int(new[i]) == row(f, i, True), ('rounding', t, i))
        f = new
    return f


def minimum_gap(f, peak):
    """Independent of construction. Direct modular indexing in every row."""
    if np is None:
        return min(row(f, i, False) for i in range(N))
    require(1001*max(V+A, D)*peak < 2**63, 'unsafe signed comparison')
    m, step = N//3, 3*2**18
    gap = 2**63
    for k in range(0, N, step):
        i = np.arange(k, min(k+step, N), dtype=np.int64)
        total = V*f[(4*i-1) % N].astype(np.int64)
        for r, rate in ((0, A), (1, C)):
            x = i[r::3]
            j = ((2*x)//3 if r == 0 else (4*x-1)//3) % m
            low = np.minimum(f[j], np.minimum(f[j+m], f[j+2*m]))
            total[r::3] += rate*low.astype(np.int64)
        delta = 1000*total - 1001*D*f[k:k+step].astype(np.int64)
        a = int(delta.argmin())
        require(int(delta[a]) == row(f, k+a, False), 'scalar minimum check')
        gap = min(gap, int(delta[a]))
    return gap


def main():
    for b, d, z in ((1, 4, V), (3, 2, A), (3, 4, C)):
        require(z**10*d**9 <= D**10*b**9 < (z+1)**10*d**9, 'tenth powers')
    f = make_f()
    low, high = (min(f), max(f)) if np is None else (int(f.min()), int(f.max()))
    require(len(f) == N and (low, high, int(f[3])) == (143558, 252757219, 868751),
            'test function')
    require(0 < low and high < 291*int(f[3]), 'normalization')
    gap = minimum_gap(f, high)
    require(gap == 34334908416 and gap > 0, 'lower pressure')
    require((3**2 > 2**3) and (3**5 < 2**8) and 2*31**12 > 32**12, 'band slack')
    print(f'CH11 pressure passed. {N:,} rows, minimum gap {gap:,}, '
          f'range [{low:,}, {high:,}], f(3) = {int(f[3]):,}.')


if __name__ == '__main__':
    main()
