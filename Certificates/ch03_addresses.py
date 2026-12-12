#!/usr/bin/env python3
"""CH03 finite address census. Run python3 -B Certificates/ch03_addresses.py.

Only the starting odds lie below LIMIT. Parent heights and affine integers
are unrestricted. A repeated vertex or a step limit is reported separately
and prevents a pass. No conclusion about all positive odds is inferred.
"""
from collections import Counter
from math import comb

LIMIT = 1 << 15
STEP_LIMIT = 10_000
W31 = 'VAVVAAAVCVCCCVAAAAVAAAAACACAAAVCAAACAACACCAAAA'
EXAMPLES = {
    # SG, chronological ACV, A, C, V, k, e, offset in u
    31: ('SSSS', W31, 27, 11, 8, 38, 65, 15279860664651229808),
    27: ('SSGS', W31 + 'CA', 28, 12, 8, 40, 68, 124940588752555822642),
}


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def sg_word(x):
    z = (x - 1) // 2
    return bin(z)[2:].replace('1', 'S').replace('0', 'G') if z else ''


def runs(s):
    return int(bool(s)) + sum(i != j for i, j in zip(s, s[1:]))


def parent(x):
    """Last letter and predecessor in the odd coordinate, for x > 1."""
    if x % 4 == 3:
        return 'A', (3*x + 1)//2
    if x % 8 == 1:
        return 'C', (3*x + 1)//4
    return 'V', (x - 1)//4


def rooted_word(x, budget=STEP_LIMIT):
    seen, reverse = set(), []
    while x != 1:
        if x in seen:
            return None, 'repeat', x
        if len(reverse) == budget:
            return None, 'budget', x
        seen.add(x)
        letter, x = parent(x)
        reverse.append(letter)
    return ''.join(reversed(reverse)), 'root', max(seen, default=1)


def decode(code):
    """Read the ancestry residue in u until the leading sentinel is reached."""
    e = code.bit_length() - 1
    u, reverse = code - (1 << e), []
    while e:
        if u % 2 == 0:
            reverse.append('A')
            u, e = 3*u//2, e - 1
        elif e < 2:
            return None
        elif u % 4 == 1:
            reverse.append('C')
            u, e = (3*u + 1)//4, e - 2
        else:
            reverse.append('V')
            u, e = (u + 1)//4, e - 2
        u %= 1 << e
    return ''.join(reversed(reverse))


def replay(word, u):
    """Algebraic prefix integrality only. Signed lifts need not be positive."""
    for letter in word:
        if letter == 'V':
            u = 4*u - 1
        else:
            u, rem = divmod(2*u if letter == 'A' else 4*u - 1, 3)
            if rem:
                return None
    return u


def certify(x, word):
    """Replay on positive odds and independently compose (M*u-d)/D."""
    y, M, D, d = 1, 1, 1, 0
    for letter in word:
        if letter == 'A':
            require(y % 3 == 2, x, y, letter)
            y = (2*y - 1)//3
            M, D, d = 2*M, 3*D, 2*d
        elif letter == 'C':
            require(y != 1 and y % 3 == 1, x, y, letter)
            y = (4*y - 1)//3
            M, D, d = 4*M, 3*D, 4*d + D
        else:
            require(letter == 'V', x, word)
            y = 4*y + 1
            M, d = 4*M, 4*d + D
        require(y > 1 and y % 2 and D*((y+1)//2) == M-d, x, y, letter)
    a, c, v = map(word.count, 'ACV')
    k, e = a+c, a+2*c+2*v
    require(y == x and M == 1 << e and D == 3**k, x, word)
    u = (x+1)//2
    alpha = d*pow(M, -1, D) % D
    beta = -d*pow(D, -1, M) % M
    require(alpha == 1 % D and beta == u % M, x, alpha, beta)
    require(not word or (d > 0 and beta == u), x, d, beta)
    require(decode(M + beta) == word, x, M + beta)
    for j in (-1, 0, 1):
        require(replay(word, 1+j*D) == u+j*M, x, j)
    if D > 1:
        require(replay(word, 2) is None, x, 'wrong launch')
    # Independently compress every odd step by stripping all powers of 2.
    y, exponent = x, 0
    for _ in range(k):
        require(y != 1, x, 'early root')
        n = 3*y + 1
        r = (n & -n).bit_length() - 1
        y, exponent = n >> r, exponent + r
    # Pure V tails at the root need no X. They survive these k steps.
    leading = len(word) - len(word.lstrip('V'))
    require(y == (4**(leading+1)-1)//3 and exponent + 2*leading == e,
            x, y, exponent, leading)
    return a, c, v, k, e, d


def check_tails(x, s, r):
    """Append t V's and recover them from the endpoint before returning to x."""
    for t in range(1, 9):
        endpoint = 4**t*x + (4**t - 1)//3
        extended = sg_word(endpoint)
        require(extended == s + 'SG'*t, x, t)
        require(runs(extended) == r + 2*t - int(s.endswith('S')), x, t)
        for _ in range(t):
            letter, endpoint = parent(endpoint)
            require(letter == 'V', x, t)
        require(endpoint == x, x, t)


def main():
    histogram, codes, unresolved = Counter(), set(), []
    max_height = max_length = max_k = max_e = visits = 0
    table = []
    require(rooted_word(3, 0) == (None, 'budget', 3), 'budget safeguard')
    for x in range(1, LIMIT, 2):
        s = sg_word(x)
        m, r = len(s), runs(s)
        y = 1
        for letter in s:
            y = 2*y + (1 if letter == 'S' else -1)
        require(y == x and (not s or s.startswith('S')), x, s)
        histogram[m, r] += 1
        check_tails(x, s, r)
        word, status, height = rooted_word(x)
        if word is None:
            unresolved.append((x, status, height))
            continue
        a, c, v, k, e, d = certify(x, word)
        code = (1 << e) + ((x+1)//2) % (1 << e)
        require(code not in codes, x, code)
        codes.add(code)
        if x == 2**(m+1)-1:
            require(s == 'S'*m and word.endswith('A'*m) and k >= m, x, word)
        if x in EXAMPLES:
            require((s, word, a, c, v, k, e, d) == EXAMPLES[x], x, word, d)
        if 17 <= x <= 31:
            table.append((x, s, r, k, v, e))
        max_height = max(max_height, height)
        max_length, max_k, max_e = max(max_length, len(word)), max(max_k, k), max(max_e, e)
        visits += len(word)
    expected = Counter({(0, 0): 1})
    for m in range(1, LIMIT.bit_length()-1):
        for r in range(1, m+1):
            expected[m, r] = comb(m-1, r-1)
    require(histogram == expected, 'SG histogram')
    for t in range(129):
        x = (4**(t+1) - 1)//3
        require(sg_word(x) == 'SG'*t and runs(sg_word(x)) == 2*t, t)
        require(rooted_word(x)[0] == 'V'*t, t)
        certify(x, 'V'*t)
    print(f'ACV | {len(codes)} reached of {LIMIT//2} odd starts, {len(unresolved)} unresolved')
    for x, reason, stopped in unresolved:
        print(f'UNRESOLVED | start {x}, {reason} at {stopped}')
    require(not unresolved, 'incomplete finite window')
    print(f'ACV | {visits} steps, maxima x={max_height}, length={max_length}, k={max_k}, e={max_e}')
    print(f'SG | {len(histogram)} run cells including root, {8*len(codes)} appended tails, V^t(1) t=0..128')
    print('x SG runs k v e')
    for row in table:
        print(*row)
    print('PASS | CH03 finite address census and signed affine lifts')


if __name__ == '__main__':
    main()
