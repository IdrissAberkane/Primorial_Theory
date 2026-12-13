"""Recompute both recursive volume diagrams from integer examples."""
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, pale, mint, blue, paper, gold, sand, rule, violet, lilac


def quota():
    head(15, 'How many hits can a prefix deletion erase?',
         'Four ternary digits, seven phases, at most one deletion per parent. The global caps are 1, 2, 2, 1.',
         'The row minima for the least frequent phase go from 11 to 7 to 4 to 2 to 1. '
         'At the second level the four live parents each force at least one potential hit.')
    for x, label in ((72, 'Level'), (186, 'Deleted'), (294, 'Live'), (399, 'Floor')):
        center(x, 168, label, 15, grey, 700)
    text(500, 168, 'Minimum hits before any later cuts', 16, navy, 600)
    parents, hit = 1, 11
    for i, cap in enumerate([0, 1, 2, 2, 1]):
        y = 206 + 53*i
        low = 3**(4-i)//7
        if i:
            deleted = min(parents, cap)
            parents = 3*parents-deleted
            hit = max(low*parents, hit-deleted*(low+1))
        require(hit == (11, 7, 4, 2, 1)[i])
        for x, value in ((72, i), (186, cap if i else '–'), (294, parents), (399, low*parents)):
            center(x, y+7, value, 20, teal if x == 399 else navy, 600)
        for t in range(11):
            rect(500+36*t, y-13, 30, 26, (teal if t < low*parents else blue) if t < hit else lilac, 4)
        center(930, y+7, hit, 21, navy, 700)
    for x, color, label in ((45, teal, 'Floor from complete periods'), (359, blue, 'Additional forced hits'),
                            (645, lilac, 'Hits lost from the initial eleven')):
        rect(x, 459, 18, 15, color, 3)
        text(x+26, 473, label, 15, navy, 500)
    finish('All 29 leaves together cover every phase. With one further final cut, 28 leaves can miss a phase.')


def threshold():
    head(16, 'One more digit protects all five phases',
         'Target 4 modulo 5 from zero. Delete one first digit and one final digit in each remaining row.',
         'Two tables of residues at depth two. In base six all hits of four can be deleted. '
         'In base seven two rows each have two hits. At least one hit remains.')
    line(500, 152, 500, 479, rule, 1)
    for b, x, killed in ((6, 74, 4), (7, 559, 4)):
        text(x-25, 167, f'BASE {b}    /    {b-1} DIGITS RETAINED PER PARENT', 14, teal, 700, sp=0.6)
        center(x+184, 197, 'Second digit', 15, grey)
        shift = (7-b)*24
        for j in range(b):
            center(x+shift+24+48*j, 222, j, 14, grey)
        hits = 0
        for i in range(b):
            y = 247+31*i
            center(x+shift-19, y+5, i, 14, grey)
            row = [(i*b+j) % 5 for j in range(b)]
            remove = row.index(4)
            for j, v in enumerate(row):
                xx = x+shift+24+48*j
                gone = i == killed or j == remove
                if gone:
                    fg, bg = (gold, sand) if v == 4 else (grey, '#ECEEEB')
                elif v == 4:
                    fg, bg = paper, teal
                    hits += 1
                else:
                    fg, bg = navy, pale
                rect(xx-21, y-13, 42, 26, bg, 4)
                center(xx, y+6, v, 16, fg, 700 if v == 4 else 500)
                if gone:
                    line(xx-16, y+9, xx+16, y-9, fg, 1.5)
        require(hits == b-6)
        center(x+168, 476, 'No hit left' if not hits else 'One hit must survive', 18, gold if not hits else teal, 700)
    finish('Rows give the first digit. A slash marks a deleted leaf. In base seven, rows 2 and 4 each start with two hits.')


if __name__ == '__main__':
    quota()
    threshold()
    verify()
    print('PASS | recursive volume diagrams CH16-15 and CH16-16')
