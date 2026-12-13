"""Chapter 17, Part A. Check lifts, exact orders and two TV envelopes."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from random import Random


def require(test):
    if not test:
        raise ArithmeticError("tensor check failed")


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def mobius(n):
    value = 1
    for p in range(2, n+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            value = -value
    return value


def scaled(v):
    """Return W D_Q, W² C_Q and Q W E_Q as integers."""
    w, q = sum(v), len(v)
    d = [q*x-w for x in v]
    return d, q*sum(x*x for x in v)-w*w, sum(max(x,0) for x in d)


def project(v,q):
    return [sum(v[i::q]) for i in range(q)]


def test_laws():
    rng = Random(1701)
    profiles = rows = 0
    for p in range(1, 37):
        ds = divisors(p)
        # Exact primitive character sums by subtraction from the complete sum.
        roots = {}
        for d in ds:
            roots[d] = [(d if x % d == 0 else 0)
                        - sum(z[x] for b,z in roots.items() if d % b == 0) for x in range(p)]
        laws = [[1]*p, [1]+[0]*(p-1)]
        for _ in range(10):
            v = [rng.randrange(8) for _ in range(p)]
            v[0] += 1
            laws.append(v)
        for v in laws:
            profiles += 1
            data = {q:scaled(project(v,q)) for q in ds}
            parts, costs = {}, {}
            for q in ds:
                defect, energy, tv = data[q]
                sub = divisors(q)
                for d in sub:
                    coarse,cost,e = data[d]
                    m = q//d
                    variance = gain = 0
                    for a,t in enumerate(coarse):
                        children = defect[a::d]
                        dev = [x-t for x in children]
                        require(sum(dev) == 0)
                        var = sum(x*x for x in dev)
                        absolute = sum(map(abs,children))
                        g = absolute - m*abs(t)
                        cap = m*m*t*t + m*var
                        require(0 <= g and absolute**2 <= cap)
                        require((g == 0) == (min(children) >= 0 or max(children) <= 0))
                        require((absolute**2 == cap) == (len(set(map(abs,children))) == 1))
                        require(2*abs(t)*g <= var)
                        gain += g
                        variance += var
                        rows += 1
                    require(variance == q*(energy-cost) and gain == 2*(tv-m*e))
                parts[q] = [sum(mobius(q//b)*data[b][0][x % b] for b in sub)
                            for x in range(p)]
                costs[q] = sum(mobius(q//b)*data[b][1] for b in sub)
                require(sum(x*x for x in parts[q]) == p*costs[q])
                if q > 1:
                    primitive = sum(x*y*roots[q][(i-j) % p]
                                    for i,x in enumerate(v) for j,y in enumerate(v))
                    require(primitive == costs[q])
                require(all(sum(parts[d][x] for d in sub) == defect[x % q] for x in range(p)))
                require(sum(costs[d] for d in sub) == energy)
                require(sum(abs(sum(parts[d][x] for d in sub)) for x in range(q)) == 2*tv)
                # Take all mixed differences with square-free quotients.
                for d in sub:
                    if mobius(q//d) and gcd(d,q//d) == 1:
                        require(sum(mobius(q//b) * data[b][1] for b in sub if b % d == 0) >= 0)
            for a,b in combinations(ds,2):
                require(sum(x*y for x,y in zip(parts[a],parts[b])) == 0)
    return profiles, rows


def compositions(n, q):
    if q == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in compositions(n-i, q-1):
                yield (i,)+rest


def balanced(s,k):
    x,y = divmod(s,k)
    return k*x*x + y*(2*x+1)


def psi2(q,b):
    return max(min((q-k)**2,k*(q-k)*b) for k in range(1,q))/F(q*q)


def envelope_tests():
    laws = budgets = 0
    for q in range(2,8):
        for n in range(1,10):
            by_cost = {}
            for v in compositions(n,q):
                _,c,e = scaled(v)
                sq = sum(x*x for x in v)
                by_cost[sq] = max(e,by_cost.get(sq,0))
                # Test (5) and (6) by squaring and clearing all denominators.
                upper = max(min(((q-k)*n)**2,k*(q-k)*c) for k in range(1,q))
                require(e*e <= upper <= min(((q-1)*n)**2,(q*q//4)*c))
                laws += 1
            best = 0
            for cost in range(min(by_cost),n*n+1):
                best = max(best,by_cost.get(cost,0))
                formula = 0
                for k in range(1,q):
                    ok = [s for s in range(n+1) if balanced(s,k)+balanced(n-s,q-k) <= cost]
                    require(ok == list(range(ok[0],ok[-1]+1)))
                    formula = max(formula,q*ok[-1]-k*n)
                require(best == formula)
                budgets += 1
            require(min(by_cost) == balanced(n,q))
            require(by_cost[min(by_cost)] == (n%q)*(q-n%q))
    return laws, budgets


def examples():
    def stats(v,q):
        _,c,e = scaled(project(v,q))
        return F(c,sum(v)**2), F(e,q*sum(v))
    require(stats([3,1,4,0],4) == (F(5,8),F(3,8)))
    require(stats([3,1,4,0],2) == (F(9,16),F(3,8)))
    require(stats([3,1],2) == (F(1,4),F(1,4)))
    point = [1]+[0]*5
    require(sum(mobius(6//q)*stats(point,q)[1] for q in divisors(6)) == F(-1,3))
    for starts,expected in [([0,0,0],(1,F(1,2))), ([0,2,4],(F(1,9),F(1,6)))]:
        v = [sum((x-t)%6 < 3 for t in starts) for x in range(6)]
        require(stats(v,6) == expected)
        require(stats(v,2)[0] == F(1,9) and stats(v,3)[0] == 0)
    require(stats([3,3,0,0,0],5) == (F(3,2),F(3,5)))
    require(stats([4,1,1,0,0],5) == (F(3,2),F(7,15)))
    require(psi2(5,F(3,2)) == F(9,25) and psi2(5,F(1,2)) == F(3,25))
    require(stats([2,2,1,1,0],5) == (F(7,18),F(4,15)))
    require(balanced(5,2)+balanced(1,3) == 14)


if __name__ == '__main__':
    profiles, rows = test_laws()
    laws, budgets = envelope_tests()
    examples()
    print(f'PASS CH17 tensor | {profiles} profiles, {rows} parent rows, '
          f'{laws} integer histograms, {budgets} budgets')
