"""CH11. Exact response of the two-run AC cell with waits (1+9i, 1+3j)."""
from fractions import Fraction as F
from itertools import product
from math import comb

S = F(9,8)
ETA = F(1,16), F(3,128)
R = F(1,4**9), F(1,4**3)
CUT = 18


def require(ok):
    if not ok:
        raise ArithmeticError('Physical response check failed')


def terms(cut):
    z = F(1)
    for k in range(cut+1):
        layer = F(0)
        for i in range(k+1):
            j = k-i
            w = z * comb(k, i) * ETA[0]**i * ETA[1]**j
            layer += w
            yield k, j, w
        require(layer == z*sum(ETA)**k)
        z *= (S+k)/(k+1)


def tail(cut):
    # Successive total-degree layers have ratio at most 99/1024 < 1/10.
    require(S*sum(ETA) == F(99,1024) < F(1,10))
    return F(10,9*10**(cut+1))


def constant(which, cut=CUT):
    v = F(0)
    for k,j,w in terms(cut):
        if k and (1 if j == 0 else 2) == which:
            v += w / (1-R[0]**k) / (1-R[1]**j if j else 1)
    upper = v + tail(cut)/(1-R[0])/(1-R[1])
    return v, upper


def moments(p,q,cut=CUT):
    # Divide the partition by its affine-free counterpart before summing.
    mass = [F(0)]*6
    for k,j,w in terms(cut):
        x,y = p*R[0]**k, q*R[1]**j
        z = w*(1-p)*(1-q)/((1-x)*(1-y))
        a,b = x/(1-x), y/(1-y)
        inc = (1,a,b,a*b,a+2*a*a,b+2*b*b)
        mass = [v+z*c for v,c in zip(mass,inc)]
    z = mass[0]
    a,b = p/(1-p),q/(1-q)
    require(1 <= z and 0 < mass[1] < a*z and 0 < mass[2] < b*z)
    bounds = [(x/(z+tail(cut)),(x+g*tail(cut))/z)
              for x,g in zip(mass,(1,a,b,a*b,a+2*a*a,b+2*b*b))]
    A,B,C,X,Y = bounds[1:]
    cov = C[0]-A[1]*B[1], C[1]-A[0]*B[0]
    vx,vy = (X[0]-A[1]**2, X[1]-A[0]**2), (Y[0]-B[1]**2, Y[1]-B[0]**2)
    require(0 < cov[0] <= cov[1] and vx[0]*vy[0] > cov[1]**2)
    return (a-A[1],a-A[0]), (b-B[1],b-B[0]),cov,vx,vy


def raw(i,j):
    x = 1
    for t,b in ((1+9*i,2),(1+3*j,4)):
        x = (4**t*(3*x+1)-1)//3
        require((b*x-1) % 3 == 0)
        x = (b*x-1)//3
    return 3*x+1


def cell(i,j):
    U,W = 4**(9*i),4**(3*j)
    z = 512*U*W - 32*W - 12
    require(z == 9*raw(i,j))
    h = 1-ETA[0]*R[0]**i-ETA[1]*R[0]**i*R[1]**j
    require(512*U*W*h == z)
    return h


def rectangle():
    count = 0
    for i,j,p,q in product(range(8),range(8),range(1,5),range(1,5)):
        delta = cell(i+p,j)*cell(i,j+q)-cell(i,j)*cell(i+p,j+q)
        require(0 < delta == ETA[1]*R[0]**i*R[1]**j*(1-R[0]**p)*(1-R[1]**q))
        count += 1
    return count


def finite():
    # Separate direct two-dimensional enumeration from the finite degree mixture.
    checks = 0
    for k in range(1,7):
        for size in range(2,7):
            p,q = F(2,3), F(3,4)
            fields = ((0,0),(1,0),(0,1),(1,1),(2,0),(0,2))
            weights = list(terms(k))
            direct = [F(0)]*len(fields)
            for i,j in product(range(size),repeat=2):
                h = 1-cell(i,j)
                a = b = F(1)
                for d in range(1,k+1):
                    a *= h*(S+d-1)/d
                    b += a
                for c,(g,l) in enumerate(fields):
                    direct[c] += p**i*q**j*b*i**g*j**l
            for c,(g,l) in enumerate(fields):
                mixed = sum(w*sum((p*R[0]**k0)**i*i**g for i in range(size))*
                            sum((q*R[1]**j0)**j*j**l for j in range(size))
                            for k0,j0,w in weights)
                require(mixed==direct[c])
                checks += 1
    return checks


def rows():
    return [(n, moments(1-F(1,n),1-F(1,n))) for n in (2,4,8,16,32,64,128)]


if __name__ == '__main__':
    print('PASS | exact physical wait rectangles and independent moment sums',rectangle(),finite())
    vals = list(map(constant, (1,2)))
    for (lo, hi), floor in zip(vals,(753068747,315481475)):
        require(F(floor,10**10) < lo <= hi < F(floor+1,10**10))
    print('Constants', [float(lo) for lo,hi in vals])
    for n,M in rows():
        require(all(0 < hi-lo < F(1,10**12) for lo,hi in M))
        for low,high in M[:3]:
            require(round(low*10**6)==round(high*10**6))
        if n==2:
            require(F(71054,10**7) < M[2][0] <= M[2][1] < F(71055,10**7))
        print(n,*[round(float(lo),10) for lo,hi in M])
    print('PASS | two limiting coefficients and 35 moment enclosures')
