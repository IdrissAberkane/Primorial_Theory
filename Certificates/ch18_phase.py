"""Finite tests of shared column phases, all integral in units of 1/15 or finer."""
from itertools import product

PAIRS = list(product(range(3), range(5)))
ROWS = range(3)
BANDS = [(0,), (1,), (0, 1)]


def require(ok):
    if not ok:
        raise ValueError('Phase check failed')


def ticks(a, b, j):
    return (5*((a+j) % 3), 3*((b+j) % 5))


def score(a, b):
    def spin(x):
        return int(x > 0) - 2*int(x > 7)
    return sum(map(spin, ticks(a,b,1)))+spin(ticks(a,b,2)[1])


def discrepancy(law, j, band=(0, 1)):
    """Input integers sum to 15*m. Return the error multiplied by 15*m."""
    size = sum(law.values())
    require(size > 0 and size%15 == 0 and min(law.values()) >= 0)
    slope = len(band)*(size//15)
    hist = [0]*15
    for (a,b), count in law.items():
        for k in band:
            hist[ticks(a,b,j)[k]] += count
    prefix = 0
    trace = []
    for mass in hist:
        trace.extend([prefix, prefix+mass])
        prefix += mass-slope
    require(prefix == 0)
    # Independent sweep of circular arcs. A singleton has zero limiting length.
    points = [x for x,v in enumerate(hist) if v]
    arcs = max(sum(hist[i] for i in points if (i-x)%15 <= (y-x)%15)
               -slope*((y-x)%15) for x in points for y in points)
    require(max(trace)-min(trace) == arcs)
    return arcs


def profile(law):
    return [discrepancy(law,j) for j in ROWS]


def check():
    profiles = {z:profile({z:15}) for z in PAIRS}
    require(profiles[0,4] == [24,20,16] and score(0,4) == 2)
    require([profiles[z][0] for z in [(0,1),(1,1),(2,1)]] == [24,26,16])
    require(profiles[0,0] == [30,26,22] and profiles[1,2] == [28,28,24])
    require(profile({(0,0):11,(2,0):4}) == [26,22,20])
    require(profile({(1,2):13,(2,2):2}) == [26,26,22])
    for a,b in PAIRS:
        require(score(a,b) <= 1+(a==0)+(b==0))
        require(-score(a,b) <= 1+(a==1)+(b==2))
    feasible = [score(*z) for z,v in profiles.items() if max(v)<=26]
    require(min(feasible)==-2 and max(feasible)==2)
    require(max(score(*z) for z in PAIRS)==3)
    separate = []
    for first, middle, last in product(PAIRS, repeat=3):
        if all(profiles[z][0] <= 26 for z in [first, middle, last]):
            x,y = middle
            a,b = last
            separate.append(sum(0<t<8 for t in (*ticks(x,y,0),ticks(a,b,0)[1])))
    require(max(separate)==3)
    # Check every 1/15 mixture of two distinct starts at all bands and rows.
    mixtures = 0
    for i,z in enumerate(PAIRS):
        for y in PAIRS[i+1:]:
            for p in range(1,15):
                law = {z:p,y:15-p}
                val = sum(v*score(*pair) for pair,v in law.items())
                cap = max(discrepancy(law,j,band) for j in ROWS for band in BANDS)
                require(val <= 15+cap and -val <= min(45,17+cap))
                mixtures += 1
    # Positive and negative extremizers across a fine mesh of possible caps.
    m = 100
    size = 15*m
    k = 0
    for h in range(26*m,30*m+1):
        loss = max(0,28*m-h)
        for law, value in [({(0,0):h-size,(2,0):2*size-h},size+h),
                           ({(1,2):size-loss,(2,2):loss},loss-3*size)]:
            require(max(discrepancy(law,j,band) for j in ROWS for band in BANDS)<=h)
            require(sum(w*score(*z) for z,w in law.items())==value)
            k += 1
    require(sum((s+j)%5==0 for j in (0,1) for s in range(5))==2)
    print(f'PASS CH18 phase | {len(PAIRS)} fixed starts, {len(PAIRS)**3} independent row triples, {mixtures} two-start laws, {k} extremizers')


if __name__ == '__main__':
    check()
