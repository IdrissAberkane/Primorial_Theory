"""One-based V phases, nested displays and the paired permutation. CH04.20."""
from collections import Counter
from html import escape
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parents[1] / 'Figures/Original/CH04-20.svg'


def wheel(q):
    y = 1
    phase = {}
    for i in range(1, q + 1):
        phase[y] = i
        y = (4*y + 1) % q
    assert y == 1 and len(phase) == q
    return phase


def pairs(q):
    label = wheel(q)
    x = 1
    result = []
    for j in range(q):
        y = (4*x + 1) % (3*q)
        assert x % 3 == 1 and y % 3 == 2
        a, b = (4*x - 1)//3, (2*y - 1)//3
        assert (2*a + 1 - b) % q == 0
        result.append((label[a % q], label[b % q]))
        x = (16*y + 5) % (3*q)
    return result


def display(y, label, r):
    """First three launch sites at every level, with blocked sites retained."""
    m = label[y % len(label)]
    if not r:
        return m
    launches = []
    for t in range(3):
        b = (0, 4, 2)[y % 3]
        launches.append(display((b*y - 1)//3, label, r-1) if b else None)
        y = 4*y + 1
    return m, tuple(launches)


def verify():
    for k in range(1, 9):
        q = 3**k
        lab, fine = wheel(q), wheel(3*q)
        for x, m in fine.items():
            assert m % 3 == x % 3
            assert lab[x % q] == 1 + (m-1) % q
            assert fine[(4*x + 1) % (3*q)] == 1 + m % (3*q)
        ps = pairs(q)
        g = dict(ps)
        assert len(g) == len(set(g.values())) == q
        assert [(i, u) for i, (u, v) in enumerate(ps) if u == v] == [((q-1)//2, (q+1)//2)]
        for i, (u, v) in enumerate(ps):
            a, b = ps[(i + q//3) % q]
            assert (a-u) % q == q//3 and (b-v) % q == 2*q//3
        unseen = set(g)
        periods = []
        while unseen:
            first = p = next(iter(unseen))
            steps = 0
            while p in unseen:
                unseen.remove(p)
                steps += 1
                p = g[p]
            assert p == first
            periods.append(steps)
        assert sorted(periods) == [1] + [2*3**j for j in range(k)]
    for k in range(1, 5):
        lab = wheel(3**k)
        for r in range(5):
            n = 3**(k+r)
            states = [display(y, lab, r) for y in range(1, 4*n, 2)]
            assert states[:n] == states[n:] and len(Counter(states)) == n
    assert list(wheel(9)) == [1,5,3,4,8,6,7,2,0]
    assert pairs(9) == [(1,3),(2,8),(9,1),(4,9),(5,5),(3,7),(7,6),(8,2),(6,4)]


def plate():
    navy, muted, rule = '#112E47', '#486078', '#C6D6D9'
    red, green, blue = '#BD4236', '#047556', '#2264A8'
    def colour(m):
        return (red, green, blue)[m % 3]
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt420title pt420desc">',
        '<title id="pt420title">The phases of the embedded triangles</title>',
        '<desc id="pt420desc">The modulo-nine wheel has one-based phases. On a parent line starting at phase one, each of nine C and A pairs has distinct child phases except the centre pair with labels five and five.</desc>',
        '<rect width="1000" height="560" fill="#FCFCF8"/>',
        '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def text(x, y, value, size=17, col=navy, weight=500, mid=False):
        anchor = 'middle' if mid else 'start'
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col}" font-weight="{weight}">{escape(str(value))}</text>')
    def line(x,y,a,b,col=rule,w=1):
        svg.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{col}" stroke-width="{w}"/>')
    text(36,33,'PRIMORIAL THEORY     /     BOOK II',14,green,700)
    text(770,33,'CHAPTER 04     ·     FIG. 4.20',14,muted,700)
    text(35,78,'Which triangles start in the same phase?',33,navy,700)
    text(36,111,'At precision two, each label gives a position on the nine-step V cycle.',19,muted)
    line(36,133,963,133)
    text(36,169,'Phase',19,navy,700)
    text(36,204,'Residue mod 9',18,muted)
    for x, m in wheel(9).items():
        pos = 139 + 87*m
        text(pos,169,m,24,colour(m),700,True)
        text(pos,204,x,21,muted,500,True)
    line(36,225,963,225)
    text(36,261,'First 27 launches from 1',23,navy,700)
    for i,(name,col) in enumerate([('C  ·  1',green),('A  ·  2',blue),('B  ·  0',red)]):
        text(670+i*108,261,name,17,col,700)
    text(36,293,'Each pair starts with C, then A. The third site is blocked. Colour gives the child residue mod 3.',18,muted)
    svg.append('<rect x="463" y="310" width="100" height="162" rx="12" fill="#E2EEFC"/>')
    line(56,345,962,345,green,4)
    svg.append(f'<path d="M 949 338 L 963 345 L 949 352" fill="none" stroke="{green}" stroke-width="4"/>')
    text(34,353,1,25,green,700)
    for j, pair in enumerate(pairs(9)):
        cx = 108 + 101*j
        text(cx,334,f'{3*j}, {3*j+1}',16,navy if j==4 else muted,700 if j==4 else 500,True)
        for i, m in enumerate(pair):
            x = cx-22 + i*44
            line(x,347,x,364,muted,1.5)
            svg.append(f'<path d="M {x} 361 L {x-21} 421 L {x+21} 421 Z" fill="{colour(m)}"/>')
            text(x,413,m,20,'#FFFFFF',700,True)
            text(x,450,'CA'[i],15,muted,700,True)
    line(36,486,963,486)
    text(36,527,'Only the pair at 12 and 13 agrees. Both triangles start at phase 5, which represents residue 8.',18,navy,600)
    result = '\n'.join(svg + ['</g></svg>', ''])
    ET.fromstring(result)
    return result


if __name__ == '__main__':
    verify()
    svg = plate()
    if '--write' in sys.argv:
        OUT.write_text(svg, encoding='utf-8')
    assert OUT.read_text(encoding='utf-8') == svg
    print('PASS | CH04.20, V labels and paired cycles through k=8, nested labels for k=1..4 and r=0..4')
