"""CH12.PROP004. An upper sum for X launch loss along every simple positive path."""
from math import comb
from fractions import Fraction as F


def fraction_bound(m):
    # Three slopes, respectively 6/4, 3/4 and 1/4. The table stores
    # (4^m times the slope product, 4^m times the cylinder fraction).
    rows = []
    for a in range(m+1):
        unit = 2**a*comb(m,a)
        for b in range(m+1-a):
            rows.append((2**a*3**(a+b),unit*comb(m-a,b)))
    rows.sort(reverse=True)
    total = 4**m
    above = 0
    best = 33*total
    for g,weight in rows:
        best = min(best,97*g+33*above)
        above += weight
    if above != total:
        raise ArithmeticError('Incomplete slope law')
    return F(best,48*total)


def estimate():
    r = F(9692,10000)
    early = F(22,9)*F(694,1000)
    middle = F(0)
    for m in range(8,170):
        f = fraction_bound(m)
        for j in (2*m+4, 2*m+5):
            n = 2**j
            x = 9*(m+n*f)/(6*n-15)
            # One trapezoid bounds log(1+x). Round the loss upwards.
            bound = x*(1+1/(1+x))/18
            middle += F(-((-10**8*bound.numerator)//bound.denominator),10**8)
    tail = F(17,100)*(F(1,100)+F(7,2)*r**172/(1-r))
    if not (early<F(17,10) and middle==F(394869588,10**8)
            and tail<F(1,10) and early+middle+tail<6):
        raise ArithmeticError('Loss inequality failed')


if __name__ == '__main__':
    estimate()
    print("PASS | CH12.PROP004 affine loss < 6, 324 blocks, rounded middle sum 3.94869588")
