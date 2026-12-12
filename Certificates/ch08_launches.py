"""Direct integer checks of ray starts and physical height conditioning."""
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'Figures/Original/CH08-15.svg'


def pure(root, N):
    # Every positive wait contributing to a band through N is at most N.
    a = defaultdict(list)
    x = root
    for t in range(1, N+1):
        x = 4*x+1
        b = (0, 4, 2)[x%3]
        y = x
        d = 0
        while b*y % 3 == 1:
            y = (b*y-1)//3
            d += 1
            if abs(y).bit_length() <= N:
                a[abs(y).bit_length()].append((t, d, y%3))
            if root == 1 and d == 1:
                j = t//3
                assert y.bit_length() == 6*j+1+t%3
                assert y%3 == ((j+1) if b == 4 else 2*j)%3
    return a


def two(limit):
    a = defaultdict(list)
    for t in range(1,limit+1):
        x = (4**(t+1)-1)//3
        b = (0,4,2)[x%3]
        if b == 0:
            continue
        z = (b*x-1)//3
        for v in range(t,limit+1):
            c = (0,4,2)[z%3]
            if c:
                y = (c*z-1)//3
                n = y.bit_length()
                assert n == 2*v+(b==4)+(c==4)
                a[n].append(y)
            z = 4*z+1
    return a


def expense(root, limit):
    T = [[] for _ in range(limit+3)]
    B = [Counter() for _ in T]
    T[0].append(root)
    for e in range(limit+1):
        for x in T[e]:
            T[e+2].append(4*x+1)
            b = (0,4,2)[x%3]
            if b and (y := (b*x-1)//3) != root:
                i = e + 1 + (b==4)
                T[i].append(y)
                B[i][y%3] += 1
    X = [Counter(x%3 for x in row) for row in T]
    for e in range(7,limit+1):
        assert len(T[e]) == len(T[e-2])+X[e-2][1]+X[e-1][2]
        for r in range(3):
            assert X[e][r]-X[e-6][r] == sum(B[e-2*j][(r-j)%3] for j in range(3))
    return B


def check():
    for root in (1,-1):
        for N in (120,480,1920,4096):
            a = pure(root,N)
            assert abs(sum(map(len,a.values()))-N/2) < 3*N.bit_length()
            assert sum(len(row)==1 for row in a.values()) >= N/6-3*N.bit_length()
        expense(root,36)
    bands = pure(1,1028)
    data = {n:[r for _,_,r in bands[n]] for n in range(1011,1029) if bands[n]}
    assert data == {1015:[2],1016:[2,0],1021:[0],1022:[1],1027:[1],1028:[1,2,0]}
    assert Counter(sum(data.values(),[])) == {0:3,1:3,2:3}
    a = two(360)
    rows = []
    for m in range(13):
        n = 23+54*m
        counts = Counter(x%3 for x in a[n])
        assert [counts[r] for r in range(3)] == [2*m,2*m+1,2*m+2]
        rows.append((n, [counts[r] for r in range(3)]))
    for q in (3,9,27):
        P = 18*q
        for n in range(23,125):
            z = Counter(x%q for j in range(n,n+P) for x in a[j])
            assert len(z)==q and len(set(z.values()))==1
    for n in range(4,20):
        m = 2**(n-4)
        counts = Counter(y%3 for y in range(2**(n-1)+1,2**n,2) if y%8 != 5)
        assert [counts[r] for r in range(3)] == [m+(-1)**n, m-(-1)**n, m]
    return data,rows


def figure(data,rows):
    ink,muted,teal = '#102D45','#466277','#086C61'
    col = ['#22749B','#A24515','#7051A9']
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="820" viewBox="0 0 1360 820" role="img" aria-labelledby="birth-title birth-desc">',
         '<title id="birth-title">When does a V-ray start?</title>',
         '<desc id="birth-desc">All pure launches from one between 1011 and 1028 bits give three of each residue. Four occupied bands have only one launch. At two horizontal actions each extra 54 bits adds two of each colour along the displayed progression.</desc>',
         '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def box(x,y,w,h,fill,r=0):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def label(x,y,t,z=22,f=ink,weight=500,anchor='start'):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{z}" fill="{f}" font-weight="{weight}">{escape(str(t))}</text>')
    def dot(x,y,c,r=12):
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col[c]}"/>')
    box(0,0,1360,820,'#F9FAF6')
    label(44,40,'PRIMORIAL THEORY     /     ACV FROM 1',17,teal,700)
    label(1314,40,'CHAPTER 08     ·     FIG. 8.15',17,muted,600,'end')
    label(42,94,'How launch height predicts the trit',44,ink,700)
    for i,desc in enumerate(('0   B','1   C','2   A')):
        dot(960+i*130,80,i)
        label(982+i*130,88,desc,22,col[i],700)
    box(42,124,1276,281,'#EAF0F2',16)
    label(69,168,'All pure words after the first V run',30,ink,700)
    label(69,202,'Each dot starts a V-ray. Only occupied bit lengths from 1011 to 1028 are shown.',22,muted)
    for j,(n,ys) in enumerate(data.items()):
        x=133+154*j
        for k,r in enumerate(ys):
            dot(x,306-36*k,r,15)
        label(x,356,n,24,ink,650,'middle')
    box(978,223,306,150,'#FFFFFF',12)
    label(1131,256,'18 heights pooled',22,ink,650,'middle')
    for j in range(3):
        for k in range(3):
            dot(1061+70*j,287+27*k,j,11)
    label(69,388,'Four heights give a single trit with certainty. The pooled counts are equal.',20,teal,600)
    label(45,463,'Exactly two horizontal actions, with any V gap between them',30,ink,700)
    label(47,500,'At 23 + 54m bits, each step adds two launches to every class. The gap stays fixed.',22,muted)
    for pos,txt in ((110,'BITS'),(478,'LAUNCHES BY TRIT'),(934,'COUNTS  (0, 1, 2)'),(1190,'TV FROM HAAR')):
        label(pos,553,txt,17,muted,700,'middle')
    for i,(n,counts) in enumerate(rows[:4]):
        y=594+54*i
        if not i%2:
            box(42,y-26,1276,52,'#EAF0F2',8)
        label(110,y+8,n,23,ink,700,'middle')
        for r,count in enumerate(counts):
            for j in range(count):
                dot(211+199*r+21*j,y,r,9)
            label(869+r*65,y+8,count,24,col[r],700,'middle')
        label(1190,y+8,'1 / '+str(sum(counts)),23,ink,600,'middle')
    return '\n'.join(s+['</g></svg>',''])


def transfer():
    for n in range(1,19):
        L = 2**(n-1)
        seen = set()
        for x in range(-2*L+1, 2*L, 2):
            if abs(x) < L or x%9 != 3:
                continue
            y = (4*(4*x+1)-1)//3
            z = (2*y-1)//3
            assert y%3 == 2 and y%8 == 1 and z%8 == 3
            out = y if abs(y)<8*L else z
            assert 4*L <= abs(out) < 8*L and out not in seen
            seen.add(out)
    ink,muted,teal,copper,violet = '#102D45','#466277','#086C61','#A24515','#7051A9'
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="580" viewBox="0 0 1360 580" role="img" aria-labelledby="tr-title tr-desc">',
         '<title id="tr-title">Every input congruent to three modulo nine gives a new ray two bits higher</title>',
         '<desc id="tr-desc">Thirty-nine goes by V and C to 209. Fifty-seven goes by V and C to 305, then A brings it to 203. Both outputs lie in the eight-bit band.</desc>',
         '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def box(x,y,w,h,fill,r=0):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def label(x,y,t,z=22,f=ink,weight=500,anchor='start'):
        s.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{z}" fill="{f}" font-weight="{weight}">{escape(str(t))}</text>')
    def arrow(x,y,t,c):
        s.append(f'<path d="M{x} {y}h122m-11 -9l11 9 -11 9" stroke="{c}" fill="none" stroke-width="3"/>')
        label(x+59,y-10,t,21,c,700,'middle')
    box(0,0,1360,580,'#F9FAF6')
    label(44,40,'PRIMORIAL THEORY     /     ALL HORIZONTAL DEPTHS',17,teal,700)
    label(1314,40,'CHAPTER 08     ·     FIG. 8.16',17,muted,600,'end')
    label(42,102,'One new V-ray exactly two bits higher',45,ink,700)
    label(45,147,'For every odd input congruent to 3 modulo 9, apply V then C. If C overshoots, apply A.',25,muted)
    for x,txt in ((134,'6 BITS'),(462,'AFTER V'),(790,'AFTER C'),(1118,'AFTER A')):
        label(x,213,txt,19,muted,700,'middle')
    for i,x in enumerate((39,57)):
        y = 287 + 131*i
        v = 4*x+1
        c = (4*v-1)//3
        a = (2*c-1)//3
        vals = [x,v,c]+([a] if c>=256 else [])
        assert 128<=vals[-1]<256
        for j,t in enumerate(vals):
            u = 134 + j*328
            end = j==len(vals)-1
            color = teal if end else ('#F5E3D7' if j==2 else '#E4EDF2')
            box(u-90,y-47,180,94,color,12)
            label(u,y+4,t,36,'#FFFFFF' if end else ink,700,'middle')
            sub = ['input','V child','9 bits',''][j]
            label(u,y+31,'8-bit launch' if end else sub,17,'#FFFFFF' if end else muted,600,'middle')
            if j:
                arrow(u-226,y,'VCA'[j-1],[ink,muted,copper,violet][j])
        if i==0:
            label(958,y-2,'Already in the band',23,teal,650)
            label(958,y+29,'128 ≤ 209 < 256',21,muted,500)
    box(44,503,1270,2,'#D6E4E5')
    label(44,548,'The C outputs are 1 modulo 8. The A outputs here are 3 modulo 8. No launches collide.',23,ink,600)
    return '\n'.join(s+['</g></svg>',''])


if __name__ == '__main__':
    for path,svg in ((OUT,figure(*check())),(OUT.with_name("CH08-16.svg"),transfer())):
        if '--write' in sys.argv:
            path.write_text(svg,encoding='utf-8')
        assert path.read_text(encoding='utf-8') == svg
    print('PASS | Signed pure starts, 13 two-X rows, 306 pooled windows, expenditure, odd benchmark, signed transfer and Figures 8.15–16')
