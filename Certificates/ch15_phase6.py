"""CH15. Six renewals on the actual 729 residual masses of PFM.L26.

All inequalities use integers in units of 10^-24. This calculation starts
in odd coordinates and enumerates one X step at a time. The 32-run ceiling
and twelve V budget apply before stripping off the free terminal V tail.
"""
from math import isqrt

S = 10**24
M = 3**6


def upper(n, d):
    return -(-n//d)


def lower_power(n, d, p=9):
    """Floor S*(n/d)^(p/8) for p equal to 9 or 1."""
    u, v = S**8 * n**p, d**p
    k = isqrt(isqrt(isqrt(u//v)))
    assert k**8*v <= u < (k+1)**8*v
    return k


rho = lower_power(1,4)


def births():
    # A new run starts on a letter change or after a positive V wait.
    # An immediate repeat uses the same run, also at the run ceiling.
    todo = [(1,0,0,0)]
    while todo:
        y, last, runs, used = todo.pop()
        yield y
        for wait in range(13-used):
            r = y % 3
            if r and y != 1:
                length = runs + int(wait > 0 or r != last)
                if length <= 32:
                    child = ((4 if r == 1 else 2)*y-1)//3
                    todo.append((child,r,length,used+wait))
            y = 4*y+1


def ray(lo, hi, forward):
    """Enclose the sum of geometric shifts. Transport uses V inverse."""
    n = len(lo)
    a, b = [0]*n, [2*max(hi)]*n
    assert 2*(rho+1) <= S
    path = [(4*i+1)%n for i in range(n)]
    if not forward:
        reverse = [None]*n
        for i,j in enumerate(path):
            reverse[j] = i
        path = reverse
    for _ in range(64):
        a = [z+rho*a[j]//S for z,j in zip(lo,path)]
        b = [z+upper((rho+1)*b[j],S) for z,j in zip(hi,path)]
    return a,b


def outstanding():
    lo, hi = [0]*M, [0]*M
    covered = set()
    for count,x in enumerate(births(),1):
        k = lower_power(1,3*x+1)
        lo[x%M] += k
        hi[x%M] += k+1
        while x <= 667:
            covered.add(x)
            x = 4*x+1
    assert count == 290037 and covered == set(range(1,667,2))
    r,s = ray(lo,hi,False)
    assert sum(r) == 949594582832286427414608 and sum(s) == 949594582832286427782788
    # In each residue take the least positive odd, then advance by 2M.
    # For the decreasing tail, the integral starts at the first unused Z.
    for i in range(M):
        z, step = 3*(i if i%2 else i+M)+1, 6*M
        head = sum(lower_power(1,t) for t in range(z,z+1000*step,step))
        z += 1000*step
        tail = lower_power(1,z,1)
        lo[i] = max(0,head+8*tail//step-s[i])
        hi[i] = head+1000+upper(8*(tail+1),step)+lower_power(1,z)+1-r[i]
        assert hi[i] >= lo[i]
    return lo,hi


def verify():
    lo,hi = outstanding()
    assert sum(lo) == 302043771735708513297792
    assert sum(hi) == 302068403448060634278767
    factor = lower_power(2002,2001)+1
    f = S
    coeff = (0,lower_power(3,4),lower_power(3,2))
    kl,kh = [S],[S]
    for j in range(1,7):
        a,b = ray(kl,kh,True)
        n = len(a)
        kl,kh = [0]*(3*n),[0]*(3*n)
        for i in range(3*n):
            r = i%3
            if r:
                child = (((4 if r==1 else 2)*i-1)//3)%n
                kl[i] = coeff[r]*a[child]//S
                kh[i] = upper((coeff[r]+1)*b[child],S)
        f = upper(f*factor,S)
        measured = sum(upper(mass*kh[i%(3*n)],S) for i,mass in enumerate(hi))
        bound = upper(f*measured,S)
        ratio = upper(S*bound,sum(lo))
        assert ratio < S
    assert (sum(kl)//M,upper(sum(kh),M)) == (840054442315786097803294,840054442315786097803315)
    assert bound == 253030972933700887037609
    assert ratio == 837729483642872986382441 and 10**6*ratio < 837730*S
    print('CH15 | 290037 births, 729 residual classes, six-renewal upper mass and ratio in units 10^-24',bound,ratio)


if __name__ == '__main__':
    verify()
