"""Generate the comparison of sufficient physical ceilings at precision three."""
from math import log2
import sys
import ch04_geometry as g
from ch09_plate import head, finish, verify, text, line, require, ROOT
sys.path.insert(0, str(ROOT/'Certificates'))
from ch09_radius import heights

head(12, 'Two sufficient heights for counting balance',
     'At most 1% total variation modulo three. Above each curve the full physical section meets this tolerance.',
     'The blue quadratic bound costs more per horizontal letter from K equal to 2 to the power 17 '
     'onward. At depth 2 to the power 24 its sufficient height is over 78 times larger.')
g.label(40, 166, 'HEIGHT PER LETTER   ·   log₂(H / K)')
for pos, title, hue in [(532, 'Quadratic', g.blue), (728, 'Repeated halving', g.teal)]:
    line(pos, 160, pos+28, 160, hue, 3)
    text(pos+38, 166, title, 16, hue, 600)

def xx(j):
    return round(86+37*(j-8),2)

def yy(z):
    return round(427-9.75*(z-10),2)

for z in range(10,35,4):
    g.right(72, yy(z)+5, z, 15, g.grey)
    line(86, yy(z), 900, yy(z))
for j in range(8,31,2):
    g.center(xx(j), 449, j, 15, g.grey)
    line(xx(j), 427, xx(j), 432, g.grey)
g.center(494, 480, 'Horizontal depth K = 2ʲ     ·     exponent j', 17, g.navy, 600)
for j in [17,24]:
    line(xx(j), 200, xx(j), 381, g.grey, 1, '4,4')
for i,col in enumerate((g.blue,g.teal)):
    pts=[(xx(j),yy(log2(heights(j)[i])-j)) for j in range(8,31)]
    for p,r in zip(pts,pts[1:]):
        line(*p,*r,col,3)
    for x,y in pts:
        g.dot(x,y,3.8 if x in (xx(17),xx(24)) else 2.6,col)
g.center(xx(17),402,'j = 17',16,g.navy,600)
g.center(xx(24),402,'j = 24',16,g.navy,600)
a,b=heights(24)
require(78*b < a < 79*b and heights(16)[0]<heights(16)[1] and heights(17)[0]>heights(17)[1])
g.rect(708,250,146,37,g.mint,5)
g.center(781,275,'Ratio 78.64',17,g.teal,600)
finish('At K = 2²⁴, repeated halving gives a sufficient ceiling of 42,949,692,297,218 bits.')
verify()
print('PASS | Figure 9.12, two height bounds at 23 powers of two')
