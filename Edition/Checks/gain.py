"""One conditional row at a time. Compare all masses using integers."""
from itertools import product


def check(q, counts):
    n = sum(counts)
    row = sorted(counts)
    # TV multiplied by q*n. The raw expression uses positive differences.
    a = sum(max(i-j, 0) for i in counts for j in counts)
    assert a == sum((2*i+1-q)*x for i,x in enumerate(row))
    assert 0 <= a <= (q-1)*n
    # Decompose into uniform distributions on the largest k entries.
    weights = [(q-i)*(x-(row[i-1] if i else 0)) for i,x in enumerate(row)]
    assert sum(weights) == n
    assert sum(i*x for i,x in enumerate(weights)) == a
    assert row == [sum(weights[i]//(q-i) for i in range(j+1)) for j in range(q)]
    # Clear the logarithms in the chord bound.
    c = 1
    for x in row:
        c *= x**x
    left = q**((q-1)*n-a)*c**(q-1)
    right = n**((q-1)*n)
    assert left <= right
    assert (left == right) == (min(row)==max(row) or max(row)==n)
    # Compare against tilts proportional to b**i.
    for b in (1, 2, 3):
        mass = sum(b**i for i in range(q))
        moment = sum(i*x for i,x in enumerate(row))
        left = mass**n*c
        right = n**n*b**moment
        assert left >= right
        assert (left == right) == all(x*mass == n*b**i for i,x in enumerate(row))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    samples = 0
    for q in range(2, 7):
        for row in product(range(5), repeat=q):
            if sum(row):
                check(q, row)
                samples += 1
        for b in (2, 3):
            check(q, [b**i for i in range(q)])
            samples += 1
    for q in (2,3,5,7):
        # The uniform second moment gives the sharp quadratic coefficient.
        assert (sum((2*i+1-q)**2 for i in range(q)))*3 == q*(q*q-1)
    print('PASS', samples, 'digit tables including sharp tilts, endpoints and mixtures')
