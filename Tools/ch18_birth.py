"""Compute the moving square-root horizon from the spin primitive at each end."""
from fractions import Fraction
from math import isqrt
from ch18_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, blue, mint, pale, rect, dot, right, gold, rule


def odd_primes(limit):
    marked = bytearray(limit + 1)
    for p in range(3, isqrt(limit) + 1, 2):
        if not marked[p]:
            marked[p*p::2*p] = bytes([1]) * (1 + (limit - p*p)//(2*p))
    return [p for p in range(3, limit + 1, 2) if not marked[p]]


def primitive(n, q):
    r = n % q
    return max(0, min(r-1, q-r))


def runs(n, primes):
    for q in primes:
        if q*q >= 2*n:
            break
        a = max(n, q*q)
        yield q, a, primitive(a, q), primitive(2*n, q)


def five_runs(primes):
    data = list(runs(100, primes))
    require(data == [(3,100,0,1), (5,100,0,0), (7,100,1,3),
                     (11,121,0,1), (13,169,0,4)])
    require(sum(200-a for q,a,u,v in data) == 410)
    head(5, 'Two primes enter the window',
         'At each odd prime q the run begins at a = max(100, q²). Subtract the two boundary values of G.',
         'The primes 3, 5 and 7 contribute 1, 0 and 2. At 121 and 169, primes 11 and 13 enter with zero initial primitive. Their contributions are 1 and 4.')
    for x,label in [(67,'q'),(342,'Integer run   [a, 200)'),(641,'G(a, q)'),
                    (775,'G(200, q)'),(909,'Change')]:
        center(x,167,label,17,navy,650)
    line(579,151,579,430)
    for i,(q,a,u,v) in enumerate(data):
        direct = sum(0 if t%q == 0 else (1 if 2*(t%q) < q else -1)
                     for t in range(a, 200))
        require(direct == v-u)
        y = 206 + 49*i
        c,bg = (blue,pale) if a > 100 else (teal,mint)
        center(67,y+7,q,21,c,700)
        x = 138 + 3.95*(a-100)
        line(138,y,533,y,rule,2,'4 4')
        line(x,y,533,y,c,7)
        dot(x,y,6,c)
        right(x-12,y+6,a,16,c,650)
        text(543,y+6,200,16,grey)
        center(641,y+7,u,21,navy,600)
        center(775,y+7,v,21,navy,600)
        rect(867,y-17,84,34,bg,6)
        center(909,y+7,f'+{direct}' if direct else '0',20,c,700)
    line(40,434,960,434)
    text(43,471,'Three existing primes   +3',19,teal,650)
    text(359,471,'Two new primes   +5',19,blue,650)
    right(941,471,'Total spin   +8',20,navy,700)
    finish('Over the 410 cells with 100 ≤ n < 200 and q² ≤ n, the mean spin is 8/410 = 4/205.')


def growing_windows(primes):
    values = []
    for power in range(2, 13):
        n = 10**power
        spin = k = total = 0
        for q,a,u,v in runs(n,primes):
            spin += v-u
            if a > n:
                require(u == 0)
                k += 1
                total += q
        require(total > 2*k)
        values.append(Fraction(4*spin, total-2*k))
    require(values[0] == Fraction(8,5) and values[1] == Fraction(88,115))
    require((k,total,spin) == (29610,35712749886,8947034002))
    head(6, 'Total spin compared with its leading term',
         'For [N, 2N), let T be the sum of the k odd primes with N < q² < 2N. Divide total spin by (T − 2k)/4.',
         'Each dot compares the spin over a full moving horizon with its leading term. The ratio starts at 1.6 for N equal to 100. It falls below one, fluctuates, and reaches 1.0021 at ten to the twelfth.')
    text(40,164,'Ratio',16,navy,650)
    for j in range(6):
        y = 430 - j*46
        right(81,y+5,f'{0.6+0.2*j:.1f}',15,navy if j==2 else grey,650 if j==2 else 500)
        line(93,y,955,y,navy if j==2 else rule,1.8 if j==2 else 1,'5 4' if j==2 else '')
    for i,val in enumerate(values):
        x = 127 + 79*i
        require(Fraction(3,5) <= val <= Fraction(8,5))
        y = round(338 - 230*float(val-1),3)
        color = teal if val >= 1 else blue
        line(x,338,x,y,color,3)
        dot(x,y,6,color)
        center(x+24 if i in (2,3) else x,y+(-13 if val>=1 or i in (2,3) else 23),f'{float(val):.3f}',15,color,650)
        center(x,455,i+2,16,navy,600)
    center(522,483,'Exponent j in N = 10^j',16,grey)
    finish('The dashed line is equality with the leading term. The correction can have either sign.')


if __name__ == '__main__':
    primes = odd_primes(isqrt(2*10**12-1))
    five_runs(primes)
    growing_windows(primes)
    verify()
    print('PASS | Chapter 18 · Figures 5 and 6 · 410 cells and 11 moving horizons')
