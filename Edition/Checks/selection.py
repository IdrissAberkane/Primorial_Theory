"""Direct ACV census for SELECT.THM001. Each legal progression is checked separately."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def endpoint(u, word):
    for letter in word:
        if letter == 'V':
            u = 4*u - 1
        else:
            u, rem = divmod(2*u if letter == 'A' else 4*u-1, 3)
            if rem:
                return None
    return 2*u-1


def progression_tests():
    checks = 0
    for length in range(5):
        for word in map(''.join, product('ACV', repeat=length)):
            power = 3**(len(word)-word.count('V'))
            start, = (u for u in range(1, power+1) if endpoint(u, word) is not None)
            for P, mult in product((5, 7, 35, 55), (1, 2, 5, 7, 11, 35)):
                D = mult*power
                g = gcd(D, P)
                counts = Counter()
                for n in range(1, 2*P+3):
                    y = endpoint(start+(n-1)*D, word)
                    counts[y % P] += 1
                    # Positive deviations, in units of 1/(n P).
                    actual = sum(max(0, f*P-n) for f in counts.values())
                    j = n % P
                    expected = j*(P-j) if g == 1 else n*(P-min(n, P//g))
                    assert actual == expected, (word, P, D, n)
                    checks += 1
    return checks


def input_first():
    for per_input in (False, True):
        table = Counter()
        for u in range(1,16):
            legal = [(w, endpoint(u,w)) for w in 'AV' if endpoint(u,w) is not None]
            for w,y in legal:
                table[w,y%5] += Fraction(1, len(legal) if per_input else 1)
        total = sum(table.values())
        share = Fraction(1,6 if per_input else 4)
        for i in range(5):
            assert table['A',i] == total*share/5
            assert table['V',i] == total*(1-share)/5
    assert {endpoint(15*j,'A')%5 for j in range(1,101)} == {4}


if __name__ == '__main__':
    input_first()
    print('PASS conditional terminal laws, partial turns and common factors', progression_tests())
