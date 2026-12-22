"""Exact partial-label checks for the two affine signs, including composite cutoffs."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, prod


def retained(p, later):
    primes = tuple(q for q in range(3, p+1, 2)
                   if all(q % k for k in range(2, isqrt(q)+1)))
    assert set(later) <= set(primes) and len(later) == len(set(later))
    return tuple(q for q in primes if q not in later)


def sites(p):
    # Start with the inequalities. Put the longer row first in both orientations.
    Y = 1 << p.bit_length()
    plus, minus = ({i for i in range(p) if p < (2*i+1)*Y+s < p*p} for s in (1, -1))
    a, b = min(plus & minus), max(plus & minus)
    assert plus & minus == set(range(a, b+1))
    if p == Y-1:
        assert (a, b, plus-minus, minus-plus) == (1, Y//2-2, {0}, set())
        sign = 1
    else:
        assert p == Y//2+1
        assert (a, b, plus-minus, minus-plus) == (0, Y//8-1, set(), {Y//8})
        sign = -1
    end, = plus ^ minus
    rows = [[(2*i+1)*Y+s for i in range(a, b+1)] for s in (sign, -sign)]
    return 2*Y, -1-a-b, rows, (2*end+1)*Y+sign


def variation(h, k):
    """Total variation times the common denominator."""
    assert sum(h.values()) == sum(k.values())
    return sum((h-k).values())


def check_labels(p, later):
    """Compare the original and swapped records over a full period."""
    step, rho, (a, b), end = sites(p)
    L = prod(retained(p, later))
    M = L*prod(later)
    reflected = -step*rho-end
    assert abs(reflected-end) == step*(len(a)+1)-2
    law, middle, exchanged, passes = ([Counter() for _ in range(L)] for _ in range(4))
    for u in range(M):
        r = u % L
        x, y = (sum(gcd(v+step*u, M) == 1 for v in row) for row in (a, b))
        e, other = (gcd(v+step*u, M) == 1 for v in (end, reflected))
        law[r][x+e, y] += 1
        middle[r][x, y] += 1
        exchanged[r][x, y+other] += 1
        if e:
            passes[r][x, y] += 1

    def swap(h):
        return Counter({(y, x): n for (x, y), n in h.items()})

    def peak(h):
        first = Counter()
        for (x, y), n in h.items():
            first[x] += n
        return max(first.values(), default=0)

    for r in range(L):
        s = (rho-r) % L
        assert exchanged[r] == swap(law[s]) and middle[r] == swap(middle[s])
        h = passes[r]
        assert sum(h.values()) == (gcd(end+step*r, L) == 1)*prod(q-1 for q in later)
        moved = Counter({(x+1, y): n for (x, y), n in h.items()})
        assert variation(law[r], middle[r]) == variation(moved, h)
        cost = variation(law[r], exchanged[r])
        assert max(peak(h), peak(passes[s])) <= cost
        assert cost <= variation(law[r], middle[r]) + variation(law[s], middle[s])
        if not passes[s]:
            # The full-label loss for a single endpoint is the translation overlap.
            assert sum(h.values()) - cost == sum((h & moved).values())
        if p == 17 and later == (11,13,17) and r == 6:
            # Both retained endpoints pass. The conditional shift below is
            # distinct from the original exchange of records on this label.
            assert (sum(h.values()), sum(passes[s].values())) == (1920,1920)
            assert (variation(moved,h), cost, M//L) == (1120,1555,2431)
    return M


def variance(h):
    total = sum(h.values())
    first = sum(x*w for x,w in h.items())
    second = sum(x*x*w for x,w in h.items())
    return F(total*second-first*first, total**2)


def solve(p, early, later, r):
    """Fix a retained address and condition on the longer endpoint passing."""
    step, _, (a, b), end = sites(p)
    M = prod(early)
    assert 0 <= r < M
    if gcd(end+step*r, M) != 1:
        return
    a = [v for v in a if gcd(v+step*r, M) == 1]
    b = [v for v in b if gcd(v+step*r, M) == 1]
    targets = a+b
    all_masks, roots = [], []
    for q in later:
        roots.append(tuple(-v*pow(step, -1, q) % q for v in targets+[end]))
        masks = []
        for u in range(q):
            if (end+step*u) % q:
                masks.append(sum(1 << i for i,v in enumerate(targets) if (v+step*u)%q == 0))
        assert len(masks) == q-1
        all_masks.append(masks)

    row_one = (1 << len(a))-1

    def isolated(hits):
        return hits.bit_count() == 1 and bool(hits & row_one)

    def coordinates(hits):
        lost = (hits & row_one).bit_count()
        return len(a)-lost, len(b)-(hits.bit_count()-lost)

    def union(words):
        result = 0
        for w in words:
            result |= w
        return result

    direct = Counter(coordinates(union(v)) for v in product(*all_masks))
    first = Counter()
    for (x,y),w in direct.items():
        first[x] += w
    D = prod(q-1 for q in later)
    assert sum(direct.values()) == D
    shifted = Counter({(x+1,y): n for (x,y),n in direct.items()})
    cost = variation(shifted, direct)
    assert max(first.values()) <= cost
    # A no-hit outcome and one isolated strike give two adjacent atoms.
    # Any translation overlap requires a deletion on row one.
    misses = [words.count(0) for words in all_masks]
    singles = [sum(map(isolated, words)) for words in all_masks]
    one_hit = sum(k*prod(misses[:i]+misses[i+1:]) for i,k in enumerate(singles))
    assert direct[len(a),len(b)] == prod(misses)
    assert direct[len(a)-1,len(b)] >= one_hit
    assert min(prod(misses), one_hit) <= D-cost <= D-first[len(a)]
    if p == 127 and r == 208:
        # A strike on 1 and 60 at 59. At 61 the endpoint masks both rows.
        assert roots[0][0] == roots[0][a.index(121*128+1)] != roots[0][-1]
        assert roots[1][-1] in roots[1][:len(a)] and roots[1][-1] in roots[1][len(a):-1]
    # Efron-Stein bound with and without removing targets hit by the other primes.
    var = variance(first)
    cap, conditional = F(0), F(0)
    for i,words in enumerate(all_masks):
        cap += F(sum((len(a)-coordinates(w)[0])**2 for w in words), len(words))
        others = Counter(union(ws) for ws in product(*(all_masks[:i]+all_masks[i+1:])))
        conditional += sum(variance(Counter(coordinates(w|h)[0] for w in words))*n
                           for h,n in others.items()) / sum(others.values())
    assert var <= conditional <= cap

    rates = sum(F(1,q-1) for q in later)
    expected_single = sum(F(k,q-1) for k,q in zip(singles,later))
    expected_lost = sum(F((len(a)-x)*n,D) for x,n in first.items())
    sizes = []
    for g in (2,3,4):
        # A nonzero isolated strike on row one can be paired with g-1 no-hit phases.
        menus = []
        for words in all_masks:
            single = [w for w in words if isolated(w)]
            if words.count(0) < (g-1)*len(single):
                break
            menu = Counter((False,w) for w in words)
            for w in single:
                menu[True,w] += g
                menu[False,0] -= g-1
                menu[False,w] -= 1
            assert sum(menu.values()) == len(words) and min(menu.values()) >= 0
            menus.append([(flag,w,n) for (flag,w),n in menu.items() if n])
        if len(menus) != len(later):
            continue
        free, projected, centres = Counter(), Counter(), Counter()
        given_others = [defaultdict(Counter) for _ in menus]
        peak_bound = 0
        for draws in product(*menus):
            seen = shared = 0
            for _,w,_ in draws:
                shared |= seen & w
                seen |= w
            fixed = [(w,flag,n) for flag,w,n in draws if not flag or w & shared]
            B = len(draws)-len(fixed)
            weight = prod(n for _,_,n in draws)
            free[B] += weight
            for i, table in enumerate(given_others):
                table[draws[:i]+draws[i+1:]][B] += weight
            # Integrate every non-free draw exactly, including several groups
            # aimed at one site and a group blocked by a singleton.
            subtotal = weight // (g**B)
            choices = [[(0,g-1),(w,1)] if flag else [(w,n)] for w,flag,n in fixed]
            masses = [comb(B,j) * (g-1)**(B-j) for j in range(B+1)]
            peak_bound += subtotal * max(masses)
            check = 0
            for ws in product(*choices):
                w0 = prod(k for _,k in ws)
                check += w0
                x,y = coordinates(union(w for w,_ in ws))
                centres[g*x-B] += w0 * g**B
                for j, mass in enumerate(masses):
                    projected[x-j,y] += w0 * mass
            assert subtotal == check
        assert projected == direct and cost <= peak_bound <= D
        # Compare resampling B with the squared-size bound on potential targets.
        resampling = sum(variance(h)*sum(h.values()) for table in given_others
                         for h in table.values()) / D
        sizes2 = sum(F(sum(n*(len(a)-coordinates(w)[0])**2 for _,w,n in menu), q-1)
                     for menu,q in zip(menus, later))
        assert variance(free) <= resampling <= 2*sizes2 <= 2*g*cap
        expected_free_hits = F(sum(j*n for j,n in free.items()), g*D)
        assert (1-g*rates)*expected_single <= expected_free_hits <= expected_single
        assert expected_free_hits <= expected_lost <= len(a)*rates
        v0 = expected_free_hits * F(g-1,g)
        assert v0 + variance(centres)/g**2 == var
        sizes.append(g)
        if p == 17 and r == 6 and g == 3:
            assert roots == [(9,7,10,6),(4,2,6,1),(11,9,3,8)]
            assert [direct[x,y] for y in range(2) for x in range(3)] == [6,128,301,64,602,819]
            assert [free[j] for j in range(3)] == [654,906,360]
            assert (v0,var,cap) == (F(271,1440),F(3941,12288),F(59,120))
            assert (F(cost,D), F(peak_bound,D)) == (F(7,12), F(709,960))
    return D, sizes


def check():
    cases = [(5,()), (5,(5,)), (7,(7,)), (9,(7,)), (15,(11,13)), (17,(11,13,17))]
    addresses = sum(check_labels(p,later) for p,later in cases)
    n = laws = total = 0
    for p, later, labels in [
            (17,(11,13,17),range(105)),
            (31,(23,29,31),range(90)),
            (33,(23,29,31),range(90)),
            (127,(59,61),(208,))]:
        early = retained(p, later)
        for r in labels:
            result = solve(p,early,later,r)
            if (p,r) in ((17,6),(127,208)):
                assert result is not None and 3 in result[1]
            if result is None:
                continue
            D,sizes = result
            n += 1
            total += D
            laws += len(sizes)
    assert (n,total,laws) == (109,1204440,318)
    print('PASS |',len(cases),'label laws,',addresses,'full shifts,',n,'retained addresses,',
          total,'endpoint-conditioned completions,',laws,'exact binomial mixtures,',
          'resampling bounds and total variance decompositions.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check()
