"""Directed test of the cap in CH15.COR007, equation (56a).
Run with ch15_renewal.py beside this file. No floating-point arithmetic.
"""
from ch15_renewal import S, f, kernels, require

D = 10**14
LO, HI = 3008262444743, 3008262444744


def scaled(g, numerator, up):
    """Bound S*f_2049^10*S_10(numerator/D) from below or above."""
    require(up in (0,1) and 0 <= 3*numerator <= D and len(g) == 3**10)
    while len(g)>1:
        m = len(g)//3
        g = [(D*(x+y+z)+3*numerator*(max(x,y,z)-min(x,y,z))+(3*D-1)*up)//(3*D)
             for x,y,z in zip(g[:m],g[m:2*m],g[2*m:])]
    return (g[0]*(f+up)**10 + up*(S**10-1))//S**10


def check():
    bounds = []
    for up in (0,1):
        for _,g in kernels(10,up):
            pass
        bounds.append([scaled(g,i,up) for i in [3*D//100, LO, HI]])
    low,high = bounds
    require(all(x<=y for x,y in zip(low,high)))
    require((low[0],high[0]) == (999196097893568002,999196097893568087))
    require((high[1],low[2]) == (999999999999975785,1000000000000073038))
    require(high[1] < S < low[2] and HI == LO+1)
    print('CH15 threshold | lower-cap upper bound',high[1],'upper-cap lower bound',low[2],'scale',S)


if __name__ == '__main__':
    check()
