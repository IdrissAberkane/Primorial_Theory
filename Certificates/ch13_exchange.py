"""Conservation of ACV word offsets, exchange cubes and synchronized runs.

The complete search compares two constructions of every remainder layer.
One strips the last letter, the other strips the first.  No numerical search
for a suitable starting value is involved.
"""
from collections import Counter
from itertools import product, combinations


def check(ok):
    if not ok:
        raise ArithmeticError('Exchange-law check failed')


def val(n, p):
    check(n != 0)
    d = 0
    while n % p == 0:
        n //= p
        d += 1
    return d


def step(x, w):
    for a in w:
        if a == 'V':
            x = 4*x+1
        else:
            x, r = divmod((2 if a == 'A' else 4)*x-1, 3)
            if r:
                return None
    return x


def params(w):
    M, D, b = 1, 1, 0
    for a in w:
        if a == 'V':
            M, b = 4*M, 4*b+D
        else:
            c = 2 if a == 'A' else 4
            M, b, D = c*M, c*b-D, D*3
    return M, D, b


def start(M, Q, b):
    x = -pow(M, -1, Q)*b % Q
    return x if x % 2 else x+Q


def wordlist(e, k):
    if k < 0 or e < k:
        return
    if e == 0:
        yield ''
    else:
        for a, v, j in [('A', 1, 1), ('C', 2, 1), ('V', 2, 0)]:
            for w in wordlist(e-v, k-j):
                yield a+w


def distances():
    count = filtered = 0
    for e in range(10):
        for k in range(e+1):
            words = list(wordlist(e, k))
            M, Q = 2**e, 3**k
            offsets = [params(w)[2] for w in words]
            aa = [start(M, Q, b) for b in offsets]
            check(len(set(b % (2*M) for b in offsets)) == len(words))
            for w, b, x in zip(words, offsets, aa):
                check(Q*step(x, w) == M*x + b)
                check(step(x+2*Q, w) == step(x, w)+2*M)
                filtered += 1
            for i, j in combinations(range(len(words)), 2):
                spent = 0
                for a, d in zip(reversed(words[i]), reversed(words[j])):
                    if a != d:
                        break
                    spent += 1 if a == 'A' else 2
                check(a != d)
                diff = offsets[i]-offsets[j]
                check(val(diff, 2) == 1+spent+int('A' not in (a, d)))
                check(min(val(diff, 3), k) ==
                      (val(aa[i]-aa[j], 3) if aa[i] != aa[j] else k))
                count += 1
    return count, filtered


def switch_cube(prefixes):
    base = ''.join(prefixes)
    family = (base+'CVC', base+'VAVA')
    M, Q, b = params(family[0])
    x = start(M, Q, b)
    y = step(x, family[0])
    check(step(x, family[1]) == y+2)
    shifts = []
    for i in range(len(prefixes)):
        m, q, _ = params(''.join(prefixes[:i]))
        t = -pow(8*m, -1, Q)*q % Q
        d, rem = divmod((M//(8*m))*(8*m*t+q), Q)
        check(rem == 0 and val(t, 3) == val(q, 3) and val(d, 2) == val(M//(8*m), 2))
        shifts.append((t, d))
    pairs = []
    bits = list(product((0, 1), repeat=len(prefixes)))
    for bit in bits:
        p = ''.join(w[::-1] if h else w for w, h in zip(prefixes, bit))
        X = x+2*sum(t*h for (t, d), h in zip(shifts, bit))
        Y = y+2*sum(d*h for (t, d), h in zip(shifts, bit))
        check((step(X, p+'CVC'), step(X, p+'VAVA')) == (Y, Y+2))
        pairs.append((X, Y))
    for i, j in combinations(range(len(bits)), 2):
        changed = [a for a in range(len(shifts)) if bits[i][a] != bits[j][a]]
        check(val(pairs[i][0]-pairs[j][0], 3) == val(shifts[changed[0]][0], 3))
        check(val(pairs[i][1]-pairs[j][1], 2) == 1+val(shifts[changed[-1]][1], 2))
    return pairs


def census():
    # Cost e−2, cost e−1. Initially the empty word is the only layer.
    old, prev = {}, {0: {0}}
    total, maxima, winners = 1, [1], {}
    profile = None
    for e in range(1, 21):
        M = 2**e
        top, best, layer = 0, [], {}
        for k in range(e+1):
            Q = 3**k
            A, C, V = prev.get(k-1, ()), old.get(k-1, ()), old.get(k, ())
            last = {2*b-Q//3 for b in A}
            last.update(4*b-Q//3 for b in C)
            last.update(4*b+Q for b in V)
            first = {3*b-M//2 for b in A}
            first.update(3*b-M//4 for b in C)
            first.update(b+M//4 for b in V)
            check(first == last and len(last) == len(A)+len(C)+len(V))
            layer[k] = last
            runs = Counter()
            for b in last:
                if b-2*Q in last:
                    continue
                n = 1
                while b+2*Q*n in last:
                    n += 1
                runs[n] += 1
                if n > top:
                    top, best = n, []
                if n == top:
                    best.append((k, b))
            check(sum(n*count for n, count in runs.items()) == len(last))
            if (e, k) == (20, 8):
                profile = [runs[i] for i in range(1, 12)]
        n = sum(map(len, layer.values()))
        check(3*n == 2**(e+1)+(-1)**e)
        total += n
        maxima.append(top)
        winners[e] = sorted(best)
        old, prev = prev, layer
    check(total == 1398101)
    check(maxima == [1]*6+[2]*4+[3]*3+[4]*2+[5,6,7,9,11,11])
    check(winners[19] == [(7,-50783)] and winners[20] == [(8,-676637),(8,-414493)])
    check(profile == [45635,10254,2940,506,182,34,23,3,4,1,2])
    return total, maxima, profile


def eleven():
    core = ('CVCVCCCCVA CVVACCCCCV CVCVCVAVCAA CVCVVAVCAAC CVVACCVAVCA '
            'VACAVCCCVAV CVVACVAVVAAA VACAVCCVAVC CVVAVAVCAAVA VAVAACCCCVV '
            'VACAVCVAVVAA').split()
    runs = [(2563,614403,19,7,-50783,core,'VAVCAACVCCACVCAAVCCVA'),
            (3845,614403,20,8,-676637,['A'+w for w in core],'VAVCAACVCCACVCAAVCCV'),
            (5485,876547,20,8,-414493,[w[:1]+'A'+w[1:] for w in core],
             'VAVVAAAVCVCCCVAAAAVAAAAACACAAAVCAAACAAVAAVCAVCAACAV')]
    for x, y, e, k, b, words, route in runs:
        check(step(1,route) == x)
        check(len(words) == 11)
        for i, w in enumerate(words):
            check(params(w) == (2**e,3**k,b+2*i*3**k))
            for j in range(3):
                check(step(x+2*3**k*j, w) == y+2*i+2**(e+1)*j)
    return runs


def grid():
    family = ('CVCVC', 'CVVAVA', 'VACAVV')
    check([step(25,w) for w in family] == [945,947,949])
    T = 564
    def launch(j):
        return step(1,'V'*(1+3*j)+'A'+'V'*(T-3*j))
    j0 = next(j for j in range(27) if launch(j) % 27 == 25)
    check(j0 == 23)
    xs = [launch(j0+81*h) for h in range(3)]
    ys = [step(x,w) for x in xs for w in family]
    check([y % 9 for y in ys] == [8,1,3,5,7,0,2,4,6])
    check(all(ys[i]<ys[j] and val(ys[i]-ys[j],3) == val(i-j,3)
              for i,j in combinations(range(9),2)))
    check([step(y,'A')%3 for y in ys if y%3 == 2] == [2,0,1])
    tests = 0
    for n in range(6):
        for w in map(''.join,product('ACV', repeat=n)):
            k = n-w.count('V')
            if k>2:
                continue
            zs = [z for y in ys if (z:=step(y,w)) is not None]
            m = 3**(2-k)
            check(sorted(z%m for z in zs) == list(range(m)))
            for a in range(m):
                for b in range(a+1,m+1):
                    for q in (1,3,9):
                        counts = Counter(z%q for z in zs[a:b])
                        check(all(abs(q*counts[i]-(b-a))<q for i in range(q)))
                        tests += 1
    return ys, tests


if __name__ == '__main__':
    a,b = distances()
    print('PASS | suffix distances and legal projection entries',a,b)
    pairs = sum(len(switch_cube(p)) for n in range(1,6) for p in product(('AC','AV'),repeat=n))
    check(switch_cube(('AC','AV')) == [(209,3505),(353,5937),(391,6577),(535,9009)])
    print('PASS | switched vertices', pairs)
    print('PASS | full word census, width profile and (20,8) run counts',*census())
    check(len(eleven()) == 3)
    print('PASS | three reached eleven-odd runs and clipped suffix tests',grid()[1])
