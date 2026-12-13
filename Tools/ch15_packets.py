"""Two exact ACV packet plates. Rounded placements use integer arithmetic."""
from ch15_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, pale, mint, blue, paper, violet, lilac, rule

red, rose = '#B83D34', '#F6E2DC'
palette = [(red, rose), (teal, mint), (blue, pale)]


def phase(x, y, value, mod=9):
    fg, bg = palette[value % 3]
    rect(x-32, y-21, 64, 42, bg, 6)
    center(x, y+7, value % mod, 21, fg, 700)


def tile():
    head(11, 'Three triples, nine distinct phases',
         'The same three ACV words at every legal input give a block of consecutive odd integers.',
         'The first panel shows three reached triples with the same step. The second uses selected lifts whose first residues are 1, 4 and 7. Together the nine entries cover all residues modulo nine.')
    text(40, 170, 'ONE LEGAL INPUT CLASS', 14, teal, 700, sp=1.2)
    text(534, 170, 'SELECTED LIFTS MODULO 9', 14, teal, 700, sp=1.2)
    line(506, 156, 506, 471)
    text(40, 205, 'x = 25 + 54t', 21, navy, 600)
    text(534, 205, 'The same words in the same order', 19, navy, 600)
    for dx in (0, 495):
        for x, label in zip((86, 191, 301, 415), ('Input' if not dx else 't mod 9', 'CVCVC', 'CVVAVA', 'VACAVV')):
            center(x+dx, 251, label, 15, grey, 600)
    for row in range(3):
        y = 291+59*row
        a = 25+54*row
        b = 945+2048*row
        c = 2+6*row
        require((945+2048*c) % 9 == 1+3*row)
        center(86, y+6, a, 19, navy, 700)
        center(581, y+6, c%9, 19, navy, 700)
        for i, x in enumerate((191,301,415)):
            val = b+2*i
            fg, bg = palette[val%3]
            rect(x-42, y-21, 84, 42, bg, 6)
            center(x, y+7, f'{val:,}', 19, fg, 700)
            phase(x+495, y, 945+2048*c+2*i)
    text(40, 469, 'Input step 54 gives output step 2,048.', 17, navy, 500)
    text(534, 469, 'The row starts advance by three modulo nine.', 17, navy, 500)
    finish('Colours show the residue modulo three. Each row has one B, one C and one A.')


def transfer():
    head(12, 'A complete packet after one A step',
         'The nine selected outputs share one height band. Each triple supplies one legal A start.',
         'At slots 26, 107 and 188 the three output triples together fill the nine residues. The legal A starts are 5, 8 and 2 modulo nine. Their daughters are 0, 2 and 1 modulo three.')
    texts = ((75,'SLOT'), (255,'MODULO 9'), (485,'LEGAL START'), (696,'AFTER A'), (875,'MODULO 3'))
    for x, title in texts:
        center(x, 176, title, 14, grey, 700)
    for i, p in enumerate((26,107,188)):
        y = 230 + i*77
        center(75, y+7, p, 20, navy, 600)
        vals = [(1+3*i+2*j) % 9 for j in range(3)]
        for j, val in enumerate(vals):
            phase(177+78*j, y, val)
        x = vals[-1]
        z = (2*x-1)//3
        require(x%3 == 2 and z%3 == [0,2,1][i])
        line(367,y,417,y,blue,2)
        center(487, y+7, f'x ≡ {x}', 19, blue, 600)
        line(540,y,574,y,rule,2)
        center(696, y+7, f'({2*x} − 1) / 3  =  {z}', 18, navy, 500)
        line(811,y,841,y,rule,2)
        phase(875,y,z,3)
    line(40,435,960,435)
    text(40,469,'The largest daughter height divided by the smallest is less than 1 + 2⁻²⁰⁰.',19,teal,600)
    finish('The common suffix spends one trit. The selected daughters keep one exact copy of every phase.')


if __name__ == '__main__':
    tile()
    transfer()
    verify()
