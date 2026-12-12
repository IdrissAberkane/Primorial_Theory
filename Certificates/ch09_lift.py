"""Sharp one-letter precision costs and memory of fixed-budget exchanges.

Use exact residue arithmetic and retain the extra p-factor before dividing.
Finite samples support the three Chapter 9 proofs.
"""
from collections import Counter, defaultdict
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("phase-lift certificate failed")


# (prime, multiplier of the V clock, horizontal numerator, offset)
A = (3, 4, 2, 0)
C = (3, 4, 4, 1)
letters = (A, C, (2, 5, 3, 0), (5, 16, 4, 1))


def clock(u, n, B, Q):
    check(n >= 0)
    # The numerator is computed mod (B-1)*Q before exact division.
    b = B - 1
    return ((pow(B, n, Q*b)*(b*u-1)+1) % (Q*b))//b


def exchange(letter, u, T, t, Q):
    p, B, M, d = letter
    num = M*clock(u, t, B, p*Q)-d
    check(num % p == 0)
    return clock(num//p, T-t, B, Q)


def first(letter, u):
    p, B, M, d = letter
    t = next(i for i in range(p) if (M*clock(u, i, B, p)-d) % p == 0)
    check((M*(u-t)-d) % p == 0)
    return t


def rows(letter, r, g, T, parents):
    p = letter[0]
    D, L = p**r, p**(1+g)
    H, Q = D//p, p**(r+g)
    groups = defaultdict(dict)
    for u in parents:
        t = first(letter, u)
        ys = [exchange(letter, u, T, t+j*D, Q)
              for j in range(L) if t+j*D <= T]
        z = ys[0] % H
        check(len(ys) == len(set(ys)) and all(y % H == z for y in ys))
        check(t not in groups[z])
        groups[z][t] = (u, ys)
    check(len(groups) == H and all(len(row) == p for row in groups.values()))
    return groups


def assignments(letter, r, g, parents):
    p = letter[0]
    D, L = p**r, p**(1+g)
    H, Q, q = D//p, p**(r+g), p**g
    T = D*(L-1)
    groups = rows(letter, r, g, T, parents)
    selected = []
    for z, row in groups.items():
        seen = set()
        for t in list(range(1, p))+[0]:
            u, ys = row[t]
            check(len(ys) == (L-1 if t else L))
            new = sorted(set(ys)-seen)[:q]
            check(len(new) == q)
            seen.update(new)
            selected.extend(new)
        check(seen == set(range(z, Q, H)))
    check(sorted(selected) == list(range(Q)))
    independent = rows(letter, r, g, T+p-1, parents)
    all_outputs = []
    for z, row in independent.items():
        for u, ys in row.values():
            check(sorted(ys) == list(range(z, Q, H)))
            all_outputs.extend(ys)
    check(Counter(all_outputs) == Counter({a:p for a in range(Q)}))
    return len(selected), len(all_outputs)


def denial(letter, r, g, target):
    """Build hidden representatives making the target impossible one V below
    the adaptive optimum. Exhaust all legal prewaits from those representatives."""
    p, B, M, d = letter
    D, L = p**r, p**(1+g)
    H, Q = D//p, p**(r+g)
    T = D*(L-1)-1
    seen = 0
    for u in range(D+1, 2*D+1):
        times = range(first(letter, u), T+1, p)
        ys = [exchange(letter, u, T, t, Q) for t in times]
        all_shifts = [M*pow(B,T,Q)*H*h % Q for h in range(L)]
        check(len(set(all_shifts)) == L)
        check(sum((a-target) % H == 0 for a in ys) == L-1)
        h = next(i for i,delta in enumerate(all_shifts)
                 if (target-delta) % Q not in ys)
        lifted = [exchange(letter, u+D*h, T, t, Q) for t in times]
        check(target not in lifted)
        check(lifted == [(a+all_shifts[h]) % Q for a in ys])
        seen += len(lifted)
    return seen


def blind_obstruction(letter, r, g):
    p = letter[0]
    D, L = p**r, p**(g+1)
    H, Q = D//p, p**(r+g)
    T = D*(L-1)+p-2
    checks = 0
    for u in range(D+1, 2*D+1):
        t = first(letter, u)
        if t != p-1:
            continue
        ys = [exchange(letter, u, T, s, Q) for s in range(t,T+1,p)]
        check(len(set(ys)) == len(ys))
        check(Counter(y % H for y in ys) == Counter({z:L-1 for z in range(H)}))
        checks += len(ys)
    return checks


def memory(letters_, u, r, g):
    p = letters_[0][0]
    states = [u]
    anchors = 0
    for i, w in enumerate(letters_, 1):
        check(w[0] == p)
        D, L = p**(r+(i-1)*g), p**(1+g)
        T, Q = p-1 + D*(L-1), p**(r+i*g)
        us = []
        for x in states:
            t = first(w,x)
            # Retain enough digits for the rest of the trajectory.
            R = p**(r+len(letters_)*g+len(letters_)-i)
            us.extend(exchange(w, x, T, t+D*j, R) for j in range(L))
        states = us
        h = p**max(0,r-i)
        residues = Counter(x % Q for x in states)
        expected = Counter({y:p**max(0,i-r) for y in range(states[0]%h,Q,h)})
        check(residues == expected)
        anchors += len(states)
    return anchors


def main():
    totals = Counter()
    for w in letters:
        p = w[0]
        for r in range(1,4):
            for g in range(3 if p != 5 else 2):
                D, L = p**r, p**(1+g)
                Q = p**(r+g)
                for c in range(3):
                    parents = [u+D*(1+(c*u*u+2*c*u+c)%L) for u in range(D)]
                    a,b = assignments(w,r,g,parents)
                    totals['rows'] += 1
                    totals['adaptive'] += a
                    totals['blind'] += b
                for target in sorted({0,1,Q-1}):
                    totals['obstructions'] += 1
                    totals['adversarial waits'] += denial(w,r,g,target)
                totals['blind waits'] += blind_obstruction(w,r,g)
    for wset in ((A,C), (letters[2],), (letters[3],)):
        p = wset[0][0]
        for r in (1,2,3):
            for g in (0,1):
                for pattern in product(wset,repeat=r+1):
                    for u in range(3,3+p):
                        totals['histories'] += 1
                        totals['phase checks'] += memory(pattern,u,r,g)
    print("PASS | adaptive and blind phase lifts",dict(totals))


if __name__ == '__main__':
    main()
