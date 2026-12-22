"""Finite projected-unit checks. Run python3 -B Edition/Checks/forest_loss.py.

Work in Y=X^{-1}, a permutation of the units at every precision. The
two-prime examples store exponents and scaled probabilities, never N.
"""
from collections import Counter
from fractions import Fraction
from math import comb, gcd


def repunit(y, m, modulus):
    """Divide exactly before reduction, including noninvertible y-1."""
    if y == 1:
        return m % modulus
    return (pow(y, m, (y-1)*modulus)-1) // (y-1)


def coefficients(m, depth):
    """G(z)=(R_{1+3z}(m)/m-1)/3 modulo 3^depth when 3 divides m."""
    assert m % 3 == 0
    modulus = 3**depth
    c = [0]
    # For n >= 2*depth+4, n-2-v_3(n) >= depth.
    for n in range(2, min(m+1, 2*depth+4)):
        unit, power = n, n-2
        while unit % 3 == 0:
            unit //= 3
            power -= 1
        assert power >= 0
        term = comb(m-1, n-1) * 3**power * pow(unit, -1, modulus)
        c.append(term % modulus)
    assert [v % 3 for v in c] == [0, 1, 1] + [0]*(len(c)-3)
    return c


def evaluate(c, z, modulus):
    value = 0
    for v in reversed(c):
        value = (value*z + v) % modulus
    return value


def critical(c, depth):
    derivative = [i*c[i] for i in range(1, len(c))]
    z, modulus = 0, 1
    for _ in range(depth):
        choices = [z+t*modulus for t in range(3)]
        modulus *= 3
        z, = [v for v in choices if evaluate(derivative, v, modulus) == 0]
    assert z % 3 == 1
    return z


def check_collisions():
    cases = 0
    for m in (3, 6, 9, 12, 27, 45, 54, 81, 162):
        c = coefficients(m, 7)
        power = gcd(m, 3**7)
        for n in range(1, 8):
            modulus = 3**n
            fibres = Counter()
            for z in range(modulus):
                g = evaluate(c, z, modulus)
                # Clear only the 3-part of the denominator.
                r = repunit(1+3*z, m, power*3*modulus)
                assert (r-m*(1+3*g)) % (power*3*modulus) == 0
                fibres[g] += 1
            counts = {3**(n//2), *(2*3**d for d in range((n+1)//2))}
            assert set(fibres.values()) <= counts
            # The exact two-sample collision fraction is (1 + 2n/3)/3^n.
            assert 3 * sum(v*v for v in fibres.values()) == (3 + 2*n)*modulus
            assert max(fibres.values())**2 * 3**(n+1) <= 4*modulus**2
            cases += 1
    return cases


def projected(q, a, length):
    """Enumerate all long lifts and project onto short residues for k=2."""
    short, modulus = q**(a+1), q**(2*a)
    diagonal = repunit(q, a+1, modulus)
    hits = {y % short for y in range(1, modulus) if y % q and
            (diagonal*repunit(y, length, modulus)-2*q**a) % modulus == 0}
    return hits


def example(b):
    assert b % 6 == 2
    power = 3**b
    c = coefficients(power, b)
    z = critical(c, b)
    F = (1+3*evaluate(c, z, power)) % power
    diagonal = repunit(3, b+1, power)
    w = 2*pow(diagonal*F, -1, power) % power
    while w % 4 != 2:
        w += power
    m = power*w
    assert w % 3 and m % 4 == 2
    assert repunit(13, m, 3*power) in (power, 2*power)
    # The critical class in z has radius 3^(-b/2).
    radius = 3**(b//2)
    for j in (0, 1, 2, 3*radius, radius+1):
        y = 1+3*(z+j*radius)
        assert (diagonal*repunit(y, m, power**2)-2*power) % power**2 == 0
    beta3 = Fraction(1, 2*radius)
    if b <= 8:
        # On the identity class normalized values retain all short digits.
        # On the other class the even length forces overflow.
        expected = {1+3*t for t in range(power) if (t-z) % radius == 0}
        hits = {y for y in range(1, 3*power) if y % 3 and
                (diagonal*repunit(y, m, power**2)-2*power) % power**2 == 0}
        assert hits == expected
        assert Fraction(len(hits), 2*power) == beta3
        if b == 2:
            assert projected(3, b, m) == expected
    # Only nonidentity roots can pay this target. When 13 divides b+1,
    # even these have vanishing derivative before removing the 13-part.
    roots = [y for y in range(2, 13) if repunit(y, b+1, 13) == 0]
    assert roots == [3, 9]
    power13 = 1
    while (b+1) % (13*power13) == 0:
        power13 *= 13
    assert power13 < 13**min(10, m-1)
    for y in roots:
        # Each divided polynomial permutes the multiples of 13 on the disc.
        assert sorted(repunit(y+13*j, b+1, power13*13**3)
                      for j in range(13**2)) == [13*power13*j for j in range(13**2)]
    # At target a=m-1, pivot mass 12/13^(a-u) times unit fraction
    # 1/(12*13^u) equals 13^(-a), with 13^u = power13.
    scaled13 = Fraction(len(roots), 12)*12*power13*Fraction(1, 12*power13)
    assert scaled13 == Fraction(1, 6)
    if b == 2:
        # Exhaust the residue tree to depth 34 for the actual m=18 case.
        a = m-1
        scale = 13
        for _ in range(1, 2*a):
            old, scale = scale, 13*scale
            r = repunit(13, m, scale)
            roots = [x for y in roots for x in range(y, scale, old)
                     if (r*repunit(x, b+1, scale)-2*13**a) % scale == 0]
            assert len(roots) == 2
        short_roots = {y % (13**(a+1)) for y in roots}
        assert Fraction(len(short_roots), 12*13**a)*13**a == scaled13
    assert power*beta3*scaled13 == Fraction(radius, 12)
    return w, m


def check_double_pivot():
    # Both lengths are two. Lifting the two factors u=1+Y, v=1+Y'
    # adds short*(u*s+v*t) mod q^(2a). A gcd decides existence exactly.
    cases = 0
    for q in (3, 5):
        for a in range(1, 5):
            short, modulus = q**(a+1), q**(2*a)
            terms = range(q, short+1, q)
            count = sum((u*v-q**a) % gcd(modulus, short*gcd(u, v)) == 0
                        for u in terms for v in terms)
            fraction = Fraction(count, len(terms)**2)
            predicted = sum(Fraction((q-1)**2, q**a) /
                            ((q-1)*q**(a-max(j, a-j))) for j in range(1, a))
            assert fraction == predicted and fraction*q**a <= 2
            cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("PASS identity fibre tables:", check_collisions())
    print("PASS two-pivot projections:", check_double_pivot())
    for a in (1, 2):
        hits = projected(13, a, 3)
        assert len(hits) == 2 and {y % 13 for y in hits} == {3, 9}
    print("PASS small 13-adic projections at depths 1, 2")
    for b in (2, 8, 14, 20, 38, 80, 158):
        w, m = example(b)
        label = f"w={w}, m={m}" if b <= 20 else f"{len(str(m))} digits in m"
        print(f"PASS b={b}, {label}, scaled volume={Fraction(3**(b//2), 12)}")
