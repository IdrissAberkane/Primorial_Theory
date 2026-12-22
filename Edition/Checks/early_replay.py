"""Replay the clock, address and timing examples in the first two books."""
from collections import Counter
from itertools import product
from math import gcd


def powers_and_signs():
    assert {u for u in range(30) if u*u%30 == 1} == {1,11,19,29}
    assert gcd(7,30)==1
    # Legal odd inputs in increasing order for a pincer of depth ell.
    for ell in range(1,13):
        m = 3**ell
        x = (m-1)//2
        if not x%2:
            x += m
        values = [(2*(x+2*m*j)+1)//m for j in range(81)]
        assert all(b-a==4 for a,b in zip(values,values[1:]))
        for j in range(0,81,3):
            assert {a%3 for a in values[j:j+3]} == {0,1,2}
    # Fix the two centres modulo 30 and move them on the seven-clock.
    hits = []
    for j in range(7):
        a = 12+30*j
        old = [x for x in range(a+1,a+19) if gcd(x*x-1,30)==1]
        assert old == [a+6,a+18]
        new = [x%7 for x in old]
        assert sorted((2*(3+2*j)-x)%7 for x in new)==sorted(new)
        hits.append(sum(gcd(x*x-1,7)==1 for x in old))
    assert hits == [2,1,0,1,2,2,2]


def odd_histories():
    m = 3**10
    def read(x,actions):
        history = []
        for b in actions:
            history.append(x%(3*m))
            assert x>1 and x%2 and (2**b*x-1)%9 in (3,6)
            x = (2**b*x-1)//3
        return history,x
    count = 0
    for root in (5,7,31,8543,116623,230309,371665):
        actions = []
        for step in range(22):
            history,y = read(root,actions)
            lift = [read(root+2*j*m*3**step,actions) for j in range(3)]
            assert all(past==history for past,z in lift)
            assert [z-y for past,z in lift]==[j*m*2**(1+sum(actions)) for j in range(3)]
            assert {z//m%3 for past,z in lift}=={0,1,2}
            legal = [b for b in range(1,7) if (2**b*y-1)%9 in (3,6)]
            assert len(legal)==2
            actions.append(legal[step%2])
            count += 1
    return count


def timings():
    def block(x,b,length,extra):
        wait = 0
        while (b*x-1)%3:
            x = 4*x+1
            wait += 1
            assert wait<=2
        assert wait+extra<=length
        for _ in range(extra):
            x = 4*x+1
        assert (b*x-1)%3==0
        x = (b*x-1)//3
        for _ in range(length-wait-extra):
            x = 4*x+1
        return x
    grid = list(product(range(3),repeat=2))
    outputs = set()
    for b,c in product((2,4),repeat=2):
        law = Counter()
        for i,j in grid:
            x = block(block(5,b,20,9*i),c,8,3*j)
            outputs.add(x)
            law[i,j,x%3] += 1
        assert Counter((i,y) for i,j,y in law)==Counter(grid)
        assert Counter((j,y) for i,j,y in law)==Counter(grid)
        if b==c==2:
            assert all(y==(1+i-j)%3 for i,j,y in law)
            swapped = Counter((j,i,y) for i,j,y in law)
            assert sum((law-swapped).values()) == 6
    assert len(outputs)==36


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    powers_and_signs()
    timings()
    print('PASS 324 pincer triples, seven pivots, 36 schedules, AA swap 6/9,',
          odd_histories(), 'odd histories')
