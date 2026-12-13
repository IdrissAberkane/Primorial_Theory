"""Exact cubical incidence and integer packet plots for CH14. Run with --write to author."""
from ch04_geometry import (rect, text, line, dot, center, navy, ink, teal, mint, blue, pale,
                           grey, paper, gold, sand, rule, violet, require)
from ch14_plate import head, finish, verify


def spin(n, q):
    r = n % q
    return (r > 0) - 2 * (2*r > q)


def tile(x, y, value, width):
    c, bg, symbol = {1:(teal,mint,'+'), 0:(blue,pale,'0'), -1:(gold,sand,'−')}[value]
    rect(x-width//2, y-width//2, width, width, bg, 3)
    center(x, y+7, symbol, 22, c, 700)


head(9, 'A cavity and a diagonal cut',
     'A missing cube exposes six faces. On a prime slice, a diagonal step joins cells into longer runs.',
     'Three horizontal layers have nine, eight and nine cells. The cavity flux is minus one. '
     'The spin sums on the two five-cell diagonals at prime seven are zero and one.')
line(515, 155, 515, 477)
text(40, 171, 'The 26 occupied cells', 21, navy, 700)
text(545, 171, 'Two runs at q = 7', 21, navy, 700)
for z in range(3):
    left=49+153*z
    center(left+58, 210, 'Layer '+str(z), 16, grey)
    for x in range(3):
        for y in range(3):
            missing=x==y==z==1
            X,Y=left+39*x,228+39*y
            rect(X, Y, 37, 37, sand if missing else mint, 2)
            if missing:
                line(X, Y, X, Y+37, gold, 3)
                line(X+37, Y, X+37, Y+37, gold, 3)
                center(X+18, Y+25, '∅', 19, gold, 700)
    line(left+115, 228, left+115, 343, teal, 3)
    center(left+58, 376, '+8' if z==1 else '+9', 20, navy, 700)
text(40, 420, 'Exterior', 17, teal, 700)
text(174, 420, '9 faces × 3   +   9 faces × 0   =   27', 17)
text(40, 453, 'Cavity', 17, gold, 700)
text(174, 453, '1 face × 1   −   1 face × 2   =   −1', 17)
for y in range(6):
    center(564, 423-40*y, y, 15, grey)
    for x in range(5):
        cx,cy=598+40*x,418-40*y
        if y-x in (0,1):
            tile(cx,cy,spin(50+x+2*y,7),36)
        else:
            dot(cx,cy,2,rule)
for x in range(5):
    center(598+40*x, 460, x, 15, grey)
text(563, 197, 't₂', 16, ink, 600, 'middle')
text(797, 460, 't₁', 16, ink, 600)
for j in range(2):
    y=258-40*j
    line(783,y,814,y,blue if j else teal,2)
    text(825,y+6,'Sum  +1' if j else 'Sum     0',18,blue if j else teal,700)
text(809, 329, 'Step (1, 1)', 17, navy, 600)
text(809, 358, 'adds 3 to n.', 17)
text(809, 396, 'Cost ≤ 2', 17, violet, 700)
finish('For F = (z₁, 0, 0) the flux is 27 − 1 = 26. The diagonal packet has total spin +1 on ten cells.')


head(10, 'Ordering residues to control the boundary',
     'The stride changes the height of a partial sum. The shape of the cut changes how often we pay for it.',
     'At eleven the spin paths for steps one and five reach heights five and one. The legal packet '
     'at seven has total spin minus one before removing the central plus, minus two afterwards.')
line(555,155,555,477)
text(40,171,'Cumulative spin at q = 11',21,navy,700)
text(585,171,'Legal outputs at q = 7',21,navy,700)
for y in range(6):
    Y=394-36*y
    center(53,Y+5,y,15,grey)
    line(75,Y,515,Y)
for i in range(12):
    center(75+40*i,421,i,15,grey)
for step,c in [(1,gold),(5,teal)]:
    z=0
    for i in range(11):
        znew=z+spin(step*i,11)
        line(75+40*i,394-36*z,115+40*i,394-36*znew,c,3)
        dot(75+40*i,394-36*z,5 if step==1 else 3,c)
        z=znew
    dot(515,394-36*z,5 if step==1 else 3,c)
    require(z==0)
text(346,225,'Step 1',17,gold,700)
text(270,347,'Step 5',17,teal,700)
center(295,460,'Number of observations from residue 0',16,grey)
text(586,207,'n = 59 + 32 t₁ + 172 t₂',18,grey)
for i in range(5):
    center(623+56*i,237,i,15,grey)
text(882,237,'t₁',16,ink,600)
for j in range(3):
    center(586,389-56*j,j,15,grey)
    total=0
    for i in range(5):
        s=spin(59+32*i+172*j,7)
        tile(623+56*i,383-56*j,s,50)
        total+=s
    center(911,389-56*j,str(total).replace('-','−'),19,navy,700)
text(586,237,'t₂',16,ink,600,'middle')
for delta in (-26,26):
    line(735+delta,301,735+delta,353,violet,3)
    line(709,327+delta,761,327+delta,violet,3)
text(585,451,'Remove the marked positive cell.',17,violet,700)
finish('The middle run splits. Three runs become four and the packet sum at 7 changes from −1 to −2.')
verify()
