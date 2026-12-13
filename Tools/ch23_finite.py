"""Generate and check Figure 23.20 from the prime row for 529."""
from fractions import Fraction
from math import comb, isqrt

from ch23_plate import cells, finish, head, verify
from ch04_geometry import center, grey, line, mint, navy, pale, rect, require, teal, text, blue, gold


def finite():
    n = 529
    qs = [q for q in range(3, isqrt(n)+1, 2)
          if all(q % i for i in range(2, isqrt(q)+1))]
    ys = [int(2*(n % q) < q) for q in qs]
    K, A, k = len(qs), sum(ys), 4
    require(K == 8 and A == 4)
    p = [Fraction(comb(A,j)*comb(K-A,k-j), comb(K,k)) for j in range(k+1)]
    b = [Fraction(comb(k,j), 2**k) for j in range(k+1)]
    tv = sum(abs(x-y) for x,y in zip(p,b))/2
    require(tv == p[2]-b[2] == Fraction(39,280))
    head(20, 'Four questions for eight primes',
         'At n = 529, four angles lie in the first half of the circle. The angle at 23 is zero.',
         'The row is 10010101. Two yes answers occur in 36 of 70 four-prime sets '
         'and in 6 of 16 equiprobable words under sampling with replacement.')
    text(40, 165, 'Prime', 17, grey, 600)
    text(40, 204, 'Answer', 17, grey, 600)
    for i, q in enumerate(qs):
        center(210+i*100, 165, q, 17, navy)
    cells(160, 176, 800, ys, [(teal,mint) if y else (blue,pale) for y in ys], 38)
    line(40,233,960,233)
    text(40, 269, 'Probability of each count', 19, navy, 700)
    for x, name, c in [(440, 'Distinct primes', teal), (693, 'With replacement', gold)]:
        rect(x, 253, 17, 17, c, 2)
        text(x+26, 268, name, 17, c, 600)
    line(48, 449, 952, 449)
    for j in range(k+1):
        cx = 140 + 180*j
        center(cx, 479, f'{j} one' if j == 1 else f'{j} ones', 17, navy, 600)
        for x, val, c in [(cx-33,p[j],teal),(cx+33,b[j],gold)]:
            h = round(float(val*265),2)
            rect(x-26,449-h,52,h,c,1)
            center(x, 440-h, str(val),16,c,600)
    finish(f'The middle count gains {tv}. All four other counts lose mass.')


if __name__ == '__main__':
    finite()
    verify()
