"""Chapter 8. Exact coefficient extraction, phase lifts and coincident addresses.

All words are chronological. For the Laurent recurrence use the original odd x.
Only the example with X,Y,Z uses a different alphabet and the guard u >= 8.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, groupby
from math import comb


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def odd_path(word, x):
    """Test every guard, without reducing the C loop."""
    out = [x]
    for c in word:
        if c in 'AC':
            x, r = divmod((2 if c == 'A' else 4) * x - 1, 3)
            if r:
                return None
        elif c == 'V':
            x = 4*x + 1
        else:
            require(c in 'SG')
            x = 2*x + (1 if c == 'S' else -1)
        out.append(x)
    return out


def affine(word):
    """Return M,b,D so that D*y=M*x+b in odd coordinates."""
    M, b, D = 1, 0, 1
    for c in word:
        m, z, q = {'A': (2, -1, 3), 'C': (4, -1, 3), 'V': (4, 1, 1),
                   'S': (2, 1, 1), 'G': (2, -1, 1)}[c]
        M, b, D = m*M, m*b+D*z, D*q
    return M, b, D


@lru_cache(None)
def spectrum(e, k):
    """Formal Laurent polynomial in b, stored by exponent."""
    if e < 0 or k < 0 or k > e:
        return Counter()
    if not e:
        return Counter({0: 1})
    c = Counter()
    if k:
        for i in [1, 2]:
            for b, a in spectrum(e-i, k-1).items():
                c[(2**i)*b-3**(k-1)] += a
    for b, a in spectrum(e-2, k).items():
        c[4*b + 3**k] += a
    return c


def expressions(budget, prefix=''):
    yield prefix
    for c, cost in [('A', 1), ('C', 2), ('V', 2)]:
        if cost <= budget:
            yield from expressions(budget-cost, prefix+c)


def acv_spectra():
    spectra = defaultdict(Counter)
    binary = set()
    grouped = defaultdict(list)
    totals = Counter()
    for word in expressions(12):
        M, b, D = affine(word)
        k = len(word) - word.count('V')
        e = 2*len(word) - word.count('A')
        require((M, D) == (2**e, 3**k))
        spectra[e, k][b] += 1
        # The u-offset determines the ancestral binary cylinder.
        d, odd = divmod(M - D - b, 2)
        require(not odd)
        key = M, -d*pow(D, -1, M) % M
        require(key not in binary, word)
        binary.add(key)
        grouped[e, k].append((word, b))
        # One legal launch phase per word. Exponents are split at the midpoint.
        p, q = word[:len(word)//2], word[len(word)//2:]
        m, z, h = affine(p)
        n, t, g = affine(q)
        require((M, b, D) == (n*m, n*z+h*t, h*g))
        root = (-b*pow(M, -1, D)) % D
        root += D if root % 2 == 0 else 0
        legal = odd_path(word, root)
        require(legal and D*legal[-1] == M*root+b)
        if D > 1:
            require(odd_path(word, root+2) is None)
        totals['formal words'] += 1
    for e in range(13):
        for k in range(e+1):
            require(spectra[e, k] == spectrum(e, k))
            require(all(n == 1 for n in spectra[e, k].values()))
            totals['spectra'] += 1
    for (e, k), row in grouped.items():
        D, M = 3**k, 2**e
        for x in range(1, 90, 2):
            for prune in (False, True):
                selected = [(w, b) for w, b in row
                            if not (prune and x == 1 and w.startswith('C'))]
                actual = Counter()
                for w, b in selected:
                    path = odd_path(w, x)
                    if path is not None:
                        actual[path[-1]] += 1
                    totals['word tests'] += 1
                expected = Counter((M*x+b)//D for w, b in selected if (M*x+b) % D == 0)
                require(actual == expected)
                for Q in (1, 3, 5, 9):
                    direct = Counter(y % Q for y in actual.elements())
                    # Compute projected cells by grouping Laurent exponents in Z/(D*Q).
                    bins = Counter(b % (D*Q) for w, b in selected)
                    by_class = [bins[(D*r-M*x) % (D*Q)] for r in range(Q)]
                    require(by_class == [direct[r] for r in range(Q)])
                    totals['phase cells'] += Q
    print('PASS | ACV remainder and projection', dict(totals))


def blocks():
    # Chronological words from PFM.L18, checked on the actual inputs.
    tiles = [
        (7, 2, 6, 49, 'CVC VAVA'),
        (31, 4, 10, 387, 'CAVCVA VAACCV CVVCAA'),
        (133, 5, 13, 4481, 'CVVACCC VACAVCVA VAVAACCV VACVVCAA'),
        (3845, 8, 20, 614403, 'ACVCVCCCCVA ACVVACCCCCV ACVCVCVAVCAA ACVCVVAVCAAC '
         'ACVVACCVAVCA AVACAVCCCVAV ACVVACVAVVAAA AVACAVCCVAVC ACVVAVAVCAAVA '
         'AVAVAACCCCVV AVACAVCVAVVAA')
    ]
    n = 0
    for x, k, e, y, labels in tiles:
        for i, word in enumerate(labels.split()):
            M, b, D = affine(word)
            require((M, D) == (2**e, 3**k) and b == D*(y + 2*i) - M*x)
            for j in range(30):
                path = odd_path(word, x + 2*D*j)
                require(path and path[-1] == y + 2*i + 2*M*j, word)
                n += 1
    print('PASS | synchronized odd blocks of lengths 2, 3, 4, 11', n, 'paths')


def address(x):
    """Decode in reverse from the endpoint, retaining the chronological labels."""
    u = (x+1)//2
    word = ''
    while u != 1:
        require(len(word) < 70)
        if not u % 2:
            u, c = 3*u//2, 'A'
        elif u % 4 == 1:
            u, c = (3*u+1)//4, 'C'
        else:
            u, c = (u+1)//4, 'V'
        word = c + word
    return word


def bridge():
    w, w2 = address(31), address(27)
    require(w2 == w + 'CA')
    for x, a, b, v, sg, e, k, d in (
        (31, 27, 11, 8, 'SSSS', 65, 38, 15279860664651229808),
        (27, 28, 12, 8, 'SSGS', 68, 40, 124940588752555822642)):
        word = address(x)
        require(word.startswith('V') and odd_path(word, 1)[-1] == odd_path(sg, 1)[-1] == x)
        require([word.count(c) for c in 'ACV'] == [a,b,v])
        M, signed, D = affine(word)
        require((M, D, signed) == (2**e, 3**k, M - D - 2*d))
        for j in range(30):
            require(odd_path(word, 1 + 2*D*j)[-1] == x + 2*M*j)
            require(odd_path('CA', 31 + 18*j)[-1] == 27 + 16*j)
    print('PASS | SG and ACV at 31 and 27, with 30 lifts each')


def diagonal():
    entries = 0
    for k in range(6):
        for r in range(4):
            q = 3**r
            x = 1
            phases = Counter()
            for _ in range(3**(k+r)):
                x = 4*x+1
                y = x
                for _ in range(k):
                    if y % 3 == 0:
                        break
                    y = ((2 if y % 3 == 2 else 4)*y-1)//3
                else:
                    phases[y % q] += 1
                    entries += 1
            require(phases == Counter({j: 2**k for j in range(q)}))
    c = 1
    for j in range(90):
        x = (4**(3*j+1)-1)//3
        require(odd_path('C', x)[-1] == c and odd_path('VA', x)[-1] == 2*c+1)
        require((c%3, (2*c+1)%3) == [(1,0),(2,2),(0,1)][j%3])
        c = 64*c+49
    print('PASS | mixed horizontal diagonal outputs', entries, 'and 90 S-pairs')


DELTA = {'X':3, 'Y':0, 'Z':7}


def offset(word):
    d, q = 0, 1
    for c in word:
        d, q = 4*d + q*DELTA[c], 3*q
    return d


def path_xyz(w, u):
    path = [u]
    for c in w:
        y, r = divmod(4*u-DELTA[c], 3)
        if r:
            return None
        require(y > u >= 8)
        path.append(y)
        u = y
    return path


def tilings(canonical):
    """Count expansions by original YZ replacements and final letter."""
    p = Counter({(0, ''): 1})
    for c, items in groupby(canonical):
        n = len(list(items))
        if c != 'X':
            p = Counter({(h, c): v for h, v in sum_by_degree(p).items()})
            continue
        row = Counter()
        for h, v in sum_by_degree(p).items():
            for j in range(n//2+1):
                # If the last tile is a domino, choose j−1 more on n−2 sites.
                z = comb(n-j-1,j-1) if j else 0
                x = comb(n-j,j)-z
                row[h+j, 'Z'] += v*z
                row[h+j, 'X'] += v*x
        p = +row
    return p


def sum_by_degree(counter):
    row = Counter()
    for (h, _), v in counter.items():
        row[h] += v
    return row


def collisions():
    classes = total = multiple = 0
    for n in range(11):
        fibres = defaultdict(Counter)
        keys = {}
        for chars in product('XYZ', repeat=n):
            w = ''.join(chars)
            d = offset(w)
            m, q = 4**n, 3**n
            start = 8 + (pow(m, -1, q)*d-8) % q
            path = path_xyz(w, start)
            require(path and q*path[-1] == m*start - d)
            require(path_xyz(w, start+q)[-1] == path[-1]+m)
            norm = w.replace('YZ', 'XX')
            require('YZ' not in norm and offset(norm) == d)
            require(keys.setdefault(d, norm) == norm)
            fibres[norm][w.count('YZ'), w[-1:]] += 1
            total += 1
        for norm, counts in fibres.items():
            require(tilings(norm) == counts, norm, counts)
            multiple += sum(c > 1 for c in sum_by_degree(counts).values())
        require(len(fibres) == len(keys))
        classes += len(keys)
    require(path_xyz('XYZ', 30) == [30,39,52,67])
    require(path_xyz('YZX', 30) == [30,40,51,67])
    require(sum_by_degree(tilings('XXXXXX')) == Counter({0:1,1:5,2:6,3:1}))
    print('PASS | partial alphabet', total, 'words,', classes, 'canonical classes,',
          multiple, 'fibres with >1 word at identical budgets')


if __name__ == '__main__':
    acv_spectra()
    blocks()
    bridge()
    diagonal()
    collisions()
