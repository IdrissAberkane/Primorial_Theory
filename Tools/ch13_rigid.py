"""A lifted congruence path and the two-dimensional Fourier tent."""
import sys
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, arrow, polygon)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_rigid import paths, route, packet


def label(x,y,t,col=navy):
    dot(x,y,21,col)
    center(x,y+6,t,18,paper,700)


def edge(x1,x2,y,t,color=teal):
    arrow(x1+26,y,x2-26,color)
    center((x1+x2)//2,y-9,t,16,color,700)


def graph():
    p, q = paths(0)
    a, n = route(72, 5, 24)
    require(n == 28 and p[-1]+1 == q[-1])
    head(15, 'How two legal paths force a unit shift',
        'The half-coordinate u makes consecutive odd outputs into neighbours. All words run left to right.',
        'Two branches from 4 give 25 and 26. Modulo 72, two V steps carry the unit shift to a shift of 16. '
        'Two such comparisons connect residues 5 and 24 in the undirected legal graph.')
    text(40,162,'A SINGLE INPUT',14,teal,700,sp=1)
    text(364,162,'CHRONOLOGICAL ACV MOVES',14,teal,700,sp=1)
    right(960,162,'ENDPOINTS',14,teal,700)
    label(74,244,4)
    for y,vals,xs,letters,col in [
            (207,p[1:],[370,580,825],'CVC',blue),
            (282,q[1:],[278,452,638,825],'VAVA',gold)]:
        line(100,244,151,y,col,2)
        arrow(151,y,xs[0]-26,col)
        center((151+xs[0]-26)//2,y-9,letters[0],16,col,700)
        for x,t in zip(xs,vals):
            label(x,y,t,col)
        for j in range(len(xs)-1):
            edge(xs[j],xs[j+1],y,letters[j+1],col)
        line(854,y,875,y,grey,1.8)
    line(875,207,875,282,grey,1.8)
    text(893,252,'+1',23,teal,700)
    line(40,324,960,324)
    text(40,350,'THE COMPARISON MODULO 72',14,teal,700,sp=1)
    right(960,350,'Two vertical steps multiply each shift by 16.',16,grey,500)
    xx=[72,208,344,480,616,752,928]
    for j,s in enumerate(xx):
        label(s,408,a[j],navy if j in [0,6] else teal)
    for j,step in enumerate(['V²','V','+16','V','−16','reverse V²']):
        c = gold if j in [2,4] else navy
        edge(xx[j],xx[j+1],408,step,c)
        center((xx[j]+xx[j+1])//2,465,['2 edges','1 edge','11 edges','1 edge','11 edges','2 edges'][j],15,c,500)
    finish('The 28-edge comparison bounds the change of an observable by 28 times its largest legal step.')


def colour(v,positive):
    p = (33,94,166) if positive else (167,64,36)
    mix = 0 if v == 0 else .19+.81*v
    return '#'+''.join(f'{round(x*(1-mix)+y*mix):02x}' for x,y in zip((240,242,239),p))


def grid(x,y,table):
    z = max(abs(v) for v in table.values())
    for i in range(1,18):
        for j in range(1,17):
            v = table.get((i,j),0)
            rect(x+16*(i-1),y+16*(16-j),15,15,colour(abs(v)/z,v>=0))
    for j in [1,4,8,12,16]:
        right(x-7,y+16*(16-j)+12,j,13,grey)
        center(x+16*(j-1)+7,y+274,j,13,grey)
    center(x+268,y+274,'i',14,teal,700)
    right(x-30,y+12,'j',14,teal,700)


def modes():
    c,d,w = packet(8)
    es = [sum(v*v for v in t.values()) for t in d]
    require(w == 344 and es == [10880,24992,19952])
    head(16, 'A nearly conserved Fourier sum',
        'The frequency at (i, j) is 2ⁱ · 3ʲ. Under C the two dilations shift the weights by (0, 1) and (2, 0).',
        'A blue tent on a fifteen by fifteen grid. The signed difference has positive and negative lobes. '
        'The squared differences before restoring phases are 10880 for A, 24992 for C and 19952 for V.')
    for x, title in [(70,'ORIGINAL WEIGHTS'),(400,'C DIFFERENCE'),(710,'SQUARED NORMS')]:
        text(x,164,title,14,teal,700,sp=1)
    grid(70,186,c)
    grid(400,186,d[1])
    center(201,484,'Peak weight 64 at (8, 8)',15,navy,600)
    lower=min(d[1].values())
    upper=max(d[1].values())
    rect(435,471,14,14,gold,2)
    text(458,484,str(lower).replace('-','−'),16,navy,600)
    rect(550,471,14,14,blue,2)
    text(573,484,'+'+str(upper),16,navy,600)
    line(690,151,690,485)
    text(710,197,'Before the phase correction',16,grey,500)
    for i,val in enumerate(es):
        y=234+57*i
        text(711,y,'ACV'[i],18,navy,700)
        right(951,y,f'{val:,}',18,navy,600)
        rect(711,y+9,240,9,mint,2)
        rect(711,y+9,240*val/max(es),9,teal,2)
    line(710,384,958,384)
    text(710,417,'Squared norm of the sum',16,grey,500)
    text(710,452,'344² = 118,336',22,navy,700)
    finish('At modulus 6³² + 1 the two phase corrections change these squared norms by less than one each.')


if __name__ == '__main__':
    graph()
    modes()
    verify()
    print('PASS | 28-edge comparison and 225 Fourier coefficients with three shifted energy sums')
