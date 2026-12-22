"""Verify the winning directions by an independent progression sieve.
Run as an optional companion to shift_extension.cpp. Standard Python 3.10+.
"""
from fractions import Fraction as F
from math import isqrt

# Each entry gives the direction, whether to clip, and the reported upper
# endpoint in units of 10^-8. The argument list includes both steps.
CASES = {
    43: [(1451,True,21530438), (1451,False,21530438),
         (-474,True,18242959), (-474,False,15429604)],
    250: [(-35330,True,10501551), (-58290,False,7895863),
          (-58290,True,9606751), (-58290,False,7895863)],
    1000: [(2,True,7323283), (2,False,3876327),
           (108840,True,4757932), (218010,False,2809039)],
    5000: [(-2,True,7696967), (-2,False,4799895),
           (10812690,True,2086441), (-18289830,False,802958)],
    8192: [(-2,True,8118677), (-2,False,5383607),
           (-4938468,True,1623127), (23636742,False,532250)]
}


def test(z):
    H = (z*z-1)//6-(z+1)//6
    v = 6*((z+1)//6+1)
    left = bytearray([1])*H
    right = left.copy()
    pair = left.copy()
    r, n = H, 2*H
    directions = {0} | {t for t,_,_ in CASES[z]}
    signed = {t:F(0) for t in directions}
    clipped = signed.copy()
    primes = [p for p in range(5,z+1) if all(p % i for i in range(2,isqrt(p)+1))]
    product = 1
    for p in primes:
        product *= p
        inv = pow(6, -1, p)
        zero_left = (inv*(1-v)) % p
        zero_right = (inv*(-1-v)) % p
        assert zero_left != zero_right
        if product > z:
            for t in directions:
                a = (zero_left+inv*t) % p
                b = (zero_right+inv*t) % p
                hit_pairs = pair[a::p].count(1)+pair[b::p].count(1)
                hit_ends = left[a::p].count(1)+right[b::p].count(1)
                score = F(hit_pairs,r)-F(2*hit_ends,n)
                signed[t] += score
                clipped[t] += max(F(0),score)
        for mask,a in ((left,zero_left),(right,zero_right)):
            drop = mask[a::p]
            n -= drop.count(1)
            r -= pair[a::p].count(1)
            mask[a::p] = pair[a::p] = bytes(len(drop))
        if product > z:
            assert 10*r*p > 7*H*p.bit_length()
    assert r == pair.count(1)
    assert n == left.count(1)+right.count(1)
    for t,clip,upper in CASES[z]:
        score = clipped[t] if clip else signed[t]
        assert upper-1 < score*10**8 <= upper, (z,t,clip,float(score))
    print("PASS",z,"pairs",r,"endpoints",n,"physical signed, clipped",
          float(signed[0]),float(clipped[0]),flush=True)


if __name__=="__main__":
    for z in CASES:
        test(z)
