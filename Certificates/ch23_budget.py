"""CH23.COR011. Enumerate finite histories, keeping the same hidden row."""
from fractions import Fraction as F


def moments(weights, d):
    # Row j has price j/d. The nonnegative weights need not be normalized.
    mass = sum(weights)
    m = F(sum(j*w for j,w in enumerate(weights)), d*mass)
    second = F(sum(j*j*w for j,w in enumerate(weights)), d*d*mass)
    return m, second-m*m


def check(prior, horizon):
    d = len(prior)-1
    half = F(1,2)
    thresholds = [F(1,20), F(1,8), F(1,5), F(1,4), half]
    m0,v0 = moments(prior,d)
    budget = v0+(m0-half)**2
    sampling = sum(w*F(j*(d-j),d*d) for j,w in enumerate(prior))/sum(prior)
    # A node records the row weights, yes count and largest previous deviation.
    layer = [(prior,0,F(0))]
    spent = F(0)
    hits = {eta:F(0) for eta in thresholds}
    errors = []
    histories = 0
    for t in range(horizon+1):
        next_layer = []
        total = error = drift = cost = sample_error = F(0)
        crossed = {eta:F(0) for eta in thresholds}
        for weights,r,previous in layer:
            histories += 1
            prob = F(sum(weights),sum(prior)*d**t)
            m,v = moments(weights,d)
            total += prob
            error += prob*v
            drift += prob*(m-m0)**2
            if t:
                sample_error += prob*(v+(F(r,t)-m)**2)
            peak = max(previous,abs(m-half))
            for eta in thresholds:
                if peak >= eta:
                    crossed[eta] += prob
                    if previous < eta:
                        hits[eta] += prob
            if t == horizon:
                continue
            move = F(0)
            for bit in (0,1):
                child = [w*(j if bit else d-j) for j,w in enumerate(weights)]
                price = F(sum(child),d*sum(weights))
                assert price == (m if bit else 1-m)
                if price == 0:
                    continue
                new_m,_ = moments(child,d)
                assert new_m == (m+v/m if bit else m-v/(1-m))
                move += price*(new_m-m)**2
                next_layer.append((child,r+bit,peak))
            if 0 < m < 1:
                assert move == v**2/(m*(1-m))
            else:
                assert move == v == 0
            cost += prob*move
        assert total == 1
        assert spent == drift == v0-error
        for eta in thresholds:
            assert hits[eta] == crossed[eta] <= budget/eta**2
        if t:
            assert error <= sample_error == sampling/t <= F(1,4*t)
        errors.append(error)
        spent += cost
        layer = next_layer
    return histories,errors


if __name__ == '__main__':
    hist = [0]*6
    for n in range(14,170):
        hist[sum(2*(n%q) < q for q in (3,5,7,11,13))] += 1
    assert hist == [1,13,42,53,34,13]
    priors = [[0,1,0,1,0],hist,[1,0],[0,1],[1,1],[0,1,0],[3,0,7,2,1,0,5]]
    runs = [check(prior,8) for prior in priors]
    assert runs[0][1][:3] == [F(1,16),F(3,64),F(3,80)]
    assert runs[1][1][2] == F(15518297617,483574826475)
    print(f'PASS CH23.COR011 | {len(runs)} priors, {sum(n for n,_ in runs)} histories, '
          'horizons 0 through 8, five first-hit thresholds')
