"""Chapter 9. Small universal budgets and an independent audit of PFM.U04.

Run python3 -B Certificates/book3_precision.py. All computations use integers.
"""
from collections import Counter
from itertools import combinations, product


def check(ok):
    if not ok:
        raise ArithmeticError("Chapter 9 precision mismatch")


def matching(options, Q):
    """Place Q/D children per parent by augmenting paths on all legal slots."""
    owner = [-1]*Q

    def place(i, seen):
        if i < 0:
            return True
        for b in options[i]:
            if b not in seen:
                seen.add(b)
                if place(owner[b], seen):
                    owner[b] = i
                    return True
        return False

    return all(place(i, set()) for i in range(len(options))
               for _ in range(Q//len(options)))


def blind(table, Q, quota):
    """Enumerate choices that survive changing any one hidden parent digit string."""
    choices = []
    for row in table:
        fixed = []
        for indices in combinations(range(len(row[0])), quota):
            images = {tuple(sorted(slot[j] for j in indices)) for slot in row}
            if len(images) == 1:
                fixed.append(images.pop())
        choices.append(fixed)
    need = Counter({b:len(table)*quota//Q for b in range(Q)})
    return any(Counter(b for row in policy for b in row) == need
               for policy in product(*choices))


def precision(p, B, M, d, r, g):
    """(24)–(26). Evaluate every possible prewait by direct substitution."""
    D, Q, L = p**r, p**(r+g), p**(g+1)
    H, T0 = D//p, D*(L-1)

    def options(u, T):
        slots = []
        for t in range(T+1):
            y, rem = divmod(M*u-d, p)
            if rem == 0:
                for _ in range(T-t):
                    y = B*y-1
                slots.append((t, y % Q))
            u = B*u-1
        return slots

    for T in range(p*Q):
        table, digits = [], set()
        for a in range(D):
            row = []
            for h in range(L):
                slots = options(a+D*(h-L//2), T)
                check(len(set(y for _,y in slots)) == len(slots))
                if T >= p-1:
                    t, y = slots[0]
                    if not h:
                        code = t, y % H
                        digits.add(code)
                    check(code == (t,y % H))
                row.append([y for _,y in slots])
            table.append(row)
        if T >= p-1:
            check(len(digits) == D)
        check(all(len(s) == Q for row in table for s in row) == (T == p*Q-1))
        if T < T0:
            # One independent choice per parent can exclude a whole fine cell.
            check(all(any(0 not in s for s in row) for row in table))
        if T == T0:
            check(all(matching(rows,Q) for rows in product(*table)))
        if T0 <= T <= T0+p-1:
            for quota in range(Q//D,L+1,Q//D):
                check(blind(table,Q,quota) == (T == T0+p-1 and quota == L))
    return L**D


def decode(u):
    """(30). Recover all blocks of each reached half-coordinate."""
    rev = []
    for _ in range(49):
        if u == 1:
            return ''.join(reversed(rev))
        h = (u & -u).bit_length()-1
        z = (u >> h)*3**h
        c = z % 4 == 1
        rev.append(('C' if c else 'V')+'A'*h)
        u = ((3*z if c else z)+1)//4
    raise ArithmeticError("decoder did not reach 1")


def integer_rows():
    """Cut at the last V. Grow every horizontal run to its actual stop."""
    rows = {1:''}
    seen = dict(rows)
    for v in range(1,9):
        nxt = {}
        for x,w in rows.items():
            x, w = 4*x+1, w+'V'
            while True:
                check(len(w) <= 48 and x not in seen and x not in nxt)
                check(decode((x+1)//2) == w)
                nxt[x] = w
                if x % 3 == 0:
                    break
                a = x % 3 == 2
                x, w = ((2 if a else 4)*x-1)//3, w+('A' if a else 'C')
        seen.update(nxt)
        rows = nxt
    check(len(seen) == 5374)
    for x, v, k, letter in [(3077,6,8,'V'),(1619,7,13,'A'),(161,8,34,'C')]:
        hits = [(w.count('V'), y) for y,w in seen.items() if (x-y) % 2187 == 0]
        check(min(hits) == (v,x))
        check(len(seen[x]) == v+k and seen[x][-1] == letter)
        check(seen[27].startswith(seen[x]+'AAAA'))
    return seen


def spectrum(k, r, fuel, start=3):
    """PFM.U04 after the compulsory V. Return birth multiplicities at V cap 8."""
    out = Counter()
    stack = [(start,k,7,2,fuel)]
    while stack:
        a, j, v, e, f = stack.pop()
        if j == 0:
            out[e,a % (3**r)] += 1
        elif f:
            a %= 3**(j+r)
            if v:
                stack.append((4*a-1,j,v-1,e+2,f-1))
            if a % 3 != 2:
                c = a % 3
                num = ((2*a) << c)-c
                stack.append((num//3,j-1,v,e+1+c,f-1))
    return out


def audit():
    seen = integer_rows()
    births = [(len(w)-w.count('V'), w.count('V'), 2*len(w)-w.count('A'), (x+1)//2)
              for x,w in seen.items() if w and w[-1]!='V']
    for r in (0,3,7):
        q = 3**r
        for k in range(1,42):
            cells = Counter((e,u%q) for j,v,e,u in births if j == k)
            earlier = Counter((e,u%q) for j,v,e,u in births if j == k and v < 8)
            check(spectrum(k,r,k+7) == cells)
            check(spectrum(k,r,k+6) == earlier)
            for (e,b),n in cells.items():
                cap = (1 << e)//3**k
                check(n <= max(0,1+(cap-(b or q))//q))
    check(spectrum(40,3,47) == {(68,14):1} and not spectrum(40,3,46))
    check(not spectrum(41,3,48))
    # Two distinct half-coordinate starts, 1 and 1+3^42. After the same first
    # V their low 42 trits agree, yet the 40-X birth phases differ modulo 27.
    check(spectrum(40,3,47,3+4*3**42) == {(68,23):1})
    return len(births)


if __name__ == '__main__':
    cases = [(2,5,3,0,2,1)]
    cases += [(3,4,M,d,r,g) for M,d in [(2,0),(4,1)] for r,g in [(1,1),(2,0)]]
    print('PASS | adaptive matching for every hidden row, blind quotas and thresholds',
          [precision(*case) for case in cases])
    print('PASS | 5374 states, three phase minima, 123 full and 123 shorter scans, births', audit())
