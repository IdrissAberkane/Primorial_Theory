"""CH07. Verify the steering figures by exhaustive positive ACV words."""
from collections import Counter

from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)

from ch07_plate import head, finish, files, verify


def decode(y, m):
    word = ''
    while m > 0:
        if y % 2 == 0:
            y, m, word = 3*y//2, m-1, 'A'+word
        elif y % 4 == 1:
            y, m, word = (3*y+1)//4, m-2, 'C'+word
        else:
            y, m, word = (y+1)//4, m-2, 'V'+word
    return word


def run(u, w):
    for ch in w:
        if ch == 'A':
            if u % 3:
                return None
            u = 2*u//3
        elif ch == 'C':
            if u % 3 != 1:
                return None
            u = (4*u-1)//3
        else:
            require(ch == 'V')
            u = 4*u-1
    return u


def grid(u, q):
    choices = [sorted({decode(b+8*j, 3) for j in (1, 2)}) for b in range(8)]
    hits = {}
    for t in range(27*q):
        for b, words in enumerate(choices):
            for word in words:
                y = run(u, word)
                if y is not None:
                    require(y % 8 == b)
                    hits.setdefault((b, y % q), t)
        u = 4*u-1
    require(len(hits) == 8*q)
    return choices, hits


def joint():
    words, hits = grid(1, 3)
    require(max(hits.values()) == hits[0, 1] == 67)
    require(sorted(hits[0, a] for a in range(3)) == [13,40,67])
    require(max(t for (b, a), t in hits.items() if b) < 27)
    head(5, 'The first wait for every joint phase',
         'Start at u = 1. Each cell gives the least initial V count t before a stopping suffix for three bits.',
         'The eight rows are output residues modulo 8 and the columns are residues modulo 3. '
         'Among 24 target pairs the last to appear is zero modulo 8 and one modulo 3, at 67 steps. '
         'The all-A row in column order reads 40, 67, 13.')
    x = lambda a: 257 + a*129
    center(85,163,'mod 8',16,grey,650)
    center(172,163,'Suffix',16,grey,650)
    for a in range(3):
        center(x(a)+56,163,f'{a} mod 3',16,grey,650)
    def shade(t):
        if t == 67:
            return gold,paper
        if t >= 27:
            return navy,paper
        if t >= 16:
            return blue,paper
        if t >= 7:
            return '#B7D7F6',navy
        if t >= 1:
            return pale,blue
        return '#E9EEEA',grey
    for b in range(8):
        y = 178+39*b
        rect(40,y,88,34,sand if b == 0 else '#EEF2F1',5)
        center(84,y+24,b,19,gold if b == 0 else navy,700)
        center(182,y+23,' / '.join(words[b]),16,gold if b == 0 else ink,650)
        for a in range(3):
            t = hits[b,a]
            bg,fg = shade(t)
            rect(x(a),y,112,34,bg,5)
            center(x(a)+56,y+24,t,20,fg,700)
    line(656,151,656,483)
    label(681,165,'THE ZERO ROW',gold)
    text(681,198,'Only AAA can supply it.',18,ink,600)
    text(681,226,'It needs an input divisible by 27.',16,grey)
    text(681,253,'The first such wait is 13.',16,grey)
    for i,(a,t) in enumerate(sorted(((a,hits[0,a]) for a in range(3)),key=lambda p:p[1])):
        x0=681+99*i
        bg,fg=shade(t)
        rect(x0,280,77,43,bg,6)
        center(x0+38.5,309,t,21,fg,700)
        center(x0+38.5,347,f'{a} mod 3',15,grey,550)
        if i<2: center(x0+88,307,'→',18,grey,650)
    line(681,371,956,371)
    label(681,404,'INITIAL V BUDGET')
    text(681,455,'67',45,gold,700)
    text(749,438,'covers all 24 targets',17,ink,600)
    text(749,464,'with at most 3 more actions.',15,grey)
    finish('If two suffixes fit, take the earlier hit. The suffix is read left to right. At root 1, erase any initial C loop.')


def binary():
    times={}
    z=0
    for j in range(9):
        times[z]=j
        z=(4*z-1)%9
    S=sorted({0,*[times[(3**i * pow(2,-i-2,9))%9] for i in range(2)]})
    gaps=[b-a for a,b in zip(S,S[1:]+[9])]
    require(S==[0,3,8] and gaps==[3,5,1])
    points={}
    for root in range(1,28):
        _,hits=grid(root,1)
        t=hits[0,0]
        other=max((t+s)%9 for s in S)
        radius=max(hits.values())
        require(radius==max(t,other))
        points[t]=(root,other,radius)
    require(len(points)==27 and points[2]==(2,5,5))
    hist=Counter(z for u,d,z in points.values())
    require(all(hist[z]==sum(g >= 9-z for g in gaps) for z in range(9)))
    head(6, 'Which suffix sets the binary radius?',
         'Three bits, no ternary target. Each column represents one root class, sorted by its first AAA wait.',
         'The blue bars give the wait for AAA. Gold extensions show when a different suffix forces '
         'a longer wait. At root two the wait rises from two to five. From nine onwards AAA wins. '
         'The three offsets zero, three and eight modulo nine have cyclic gaps three, five and one.')
    x=lambda t: 85+24*t
    y=lambda v: 435-9*v
    rect(70,187,218,248,'#F9EFE5',5)
    rect(43,156,14,14,blue,3)
    text(67,169,'First AAA wait',16,ink,600)
    rect(220,156,14,14,gold,3)
    text(244,169,'Extra wait forced by another suffix',16,ink,600)
    dot(545,163,4,navy)
    text(557,169,'Radius',16,ink,600)
    for tick in (0,5,10,15,20,25):
        line(70,y(tick),728,y(tick),rule if tick else grey,1.1)
        right(59,y(tick)+5,tick,15,grey,550)
    for t in range(27):
        u,d,z=points[t]
        if t: rect(x(t)-7,y(t),14,9*t,blue,1)
        if z>t: rect(x(t)-7,y(z),14,9*(z-t),gold,1)
        dot(x(t),y(z),3.7,navy)
        if t==2: ring(x(t),y(z),6,gold,2.4)
        center(x(t),456,t,14,gold if t==2 else grey,700 if t==2 else 500)
    center(400,484,'First AAA wait in V steps',16,grey,550)
    line(x(2),y(5)-11,x(2),302,gold,1.5,'4 4')
    rect(76,197,204,107,'#F9EFE5',4)
    center(178,219,'Root u = 2',18,gold,700)
    center(178,248,'AAA needs 2 steps.',16,ink,500)
    center(178,273,'AC needs 5 steps.',16,ink,500)
    center(178,296,'Radius = 5',17,gold,700)
    line(745,150,745,480)
    label(764,168,'OFFSETS MOD 9')
    text(764,201,'0, 3, 8',23,teal,650)
    text(764,229,'Cyclic gaps of 3, 5, 1',16,grey)
    line(764,247,956,247)
    label(764,276,'WAITS 0 THROUGH 8')
    text(764,303,'Radius',15,grey,600)
    right(955,303,'Count',15,grey,600)
    for i,v in enumerate(range(4,9)):
        yy=330+26*i
        center(786,yy,v,16,ink,650)
        rect(818,yy-13,33*hist[v],15,teal,3)
        right(952,yy,hist[v],16,teal,650)
    text(764,474,'All larger radii occur once.',15,grey)
    finish('The radius is the larger of the AAA wait and the largest of its three shifted residues modulo 9.')


if __name__ == '__main__':
    joint()
    binary()
    require(len(files)==2)
    verify()
    print('PASS | 2 Chapter 7 steering plates, 24 joint cells and 27 root classes')
