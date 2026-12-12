"""Reconstruct the signed turns by walking V. Compare with the formulas in CH04.PROP003."""


def check(k, previous):
    q = 3**k
    n = 3*q
    pos = {}
    z = 0
    for t in range(q):
        pos[z] = t
        z = (4*z+1) % q
    assert len(pos) == q and z == 0
    row = {}
    for h, sign, first in [(2, -1, 2), (4, 1, 1)]:
        turns = {}
        for a in range(first, n, 3):
            # Select an odd representative, including the root loop as a phase.
            x = a if a % 2 else a + n
            y, rem = divmod(h*x-1, 3)
            assert rem == 0
            d = sign*(pos[y % q] - pos[x % q]) % q
            turns[a] = d
            assert pow(4, sign*d, n)*(3*x+1) % n == h*x % n
            if previous:
                assert d % (q//3) == previous[h][a % q]
        assert sorted(turns.values()) == list(range(q))
        row[h] = turns
        for a, d in turns.items():
            # One child step in the input adds one digit to the unsigned turn.
            assert (turns[(a+q) % n] - d) % q == q//3
    for x, d in row[2].items():
        r = pow(4, d, n)
        y = (8*pow(x+3, -1, n)-3) % n
        assert row[4][y] == d
        assert x == pow(2*r-3, -1, n) and y == r*pow(4-3*r, -1, n) % n
        assert (8*pow(y+3, -1, n)-3) % n == x
    for u in range(3):
        assert row[2][(q*u-1) % n] == row[4][(q*u+1) % n] == (q//3)*u
    if k == 2:
        assert row[2][11] == row[4][13] == 1
        assert row[2][5] == row[4][25] == 8
    return row


if __name__ == '__main__':
    last = None
    pairs = 0
    for level in range(1, 11):
        last = check(level, last)
        pairs += len(last[2])
    print(f'PASS | CH04.PROP003 | {pairs:,} opposite pairs, {2*pairs:,} signed turns on wheels 3 through {3**level:,}')
