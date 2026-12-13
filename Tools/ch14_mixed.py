"""Chapter 14. Mixed differences on a mask and the attaining profile."""
from fractions import Fraction
from ch14_plate import head, finish, verify, g, text, line, rect, teal, grey, navy, paper, require

def tint(n):
    return teal if n>0 else g.gold if n<0 else grey

def sign(n):
    return ('+' if n>0 else '−' if n<0 else '')+str(abs(n))

def mask():
    head(11, 'Eleven cells leave six signed corners',
        'The two forward differences of a periodic primitive recover the spin of each cell.',
        'On the seven-cycle label grid, an L has three positive and three negative mixed corners. The weighted corner sum is 42 divided by 7.')
    W = {(i,j) for i in range(5) for j in range(4) if j==0 or i<2}
    S = [0,1,1,1,-1,-1,-1]
    v = [9,0,-9,-11,-6,6,11]
    corner = lambda i,j: sum((-1)**(a+b)*(((i-a)%7,(j-b)%7) in W)
                             for a in range(2) for b in range(2))
    turns = [(i,j,corner(i,j)) for j in range(7) for i in range(7) if corner(i,j)]
    require(sum(s*v[(i+j)%7] for i,j,s in turns)==7*sum(S[(i+j)%7] for i,j in W)==42)
    text(44,168,'CELL SPIN',15,navy,700,sp=1.5)
    text(424,168,'q = 7',15,grey,500,'end')
    x=lambda i:92+62*i
    y=lambda j:445-62*j
    for i,j in W:
        spin=S[(i+j)%7]
        rect(x(i),y(j+1),62,62,g.mint if spin>0 else g.sand if spin<0 else '#E4E9ED')
        g.center(x(i)+31,y(j)-24,sign(spin),19,tint(spin),700)
    for i in range(6):
        line(x(i),y(0),x(i),y(4))
        g.center(x(i),476,i,15,grey)
    for j in range(5):
        line(x(0),y(j),x(5),y(j))
        g.center(58,y(j)+5,j,15,grey)
    text(426,476,'i',17,navy,600)
    text(39,201,'j',17,navy,600)
    outline=[(0,0),(5,0),(5,1),(2,1),(2,4),(0,4),(0,0)]
    for (i,j),(a,b) in zip(outline,outline[1:]):
        line(x(i),y(j),x(a),y(b),navy,2)
    for i,j,s in turns:
        g.dot(x(i),y(j),14,paper)
        g.dot(x(i),y(j),12,tint(s))
        g.center(x(i),y(j)+6,'+' if s>0 else '−',19,paper,700)
    line(465,158,465,468)
    text(503,168,'SIGNED CORNER SUM',15,navy,700,sp=1.5)
    for a,col in zip((553,671,790,900),('Site','Sign','7Ψ','Product')):
        g.center(a,204,col,16,grey,600)
    for row,(i,j,s) in enumerate(sorted(turns,key=lambda t:-t[2])):
        Y=217+34*row
        line(505,Y,948,Y)
        value=v[(i+j)%7]
        for x0,a,c in zip((553,671,790,900),(f'({i}, {j})',sign(s),sign(value),sign(value*s)),
                          (navy,tint(s),navy,tint(value*s))):
            g.center(x0,Y+24,a,17,c,600)
    line(505,421,948,421,navy,1.5)
    text(506,461,'Charge',20,navy,600)
    text(935,461,'42 / 7  =  6',22,teal,700,'end')
    finish('The re-entrant corner at (2, 1) supplies +11 to the scaled sum. Omitting it would change the charge.')

def pair():
    head(12, 'Spin attains the largest variation ratio',
         'Two unit steps on seven residues. The point sources at 2 and 5 are three steps apart.',
         'The profile is zero, 3, 6, 2, minus 2, minus 6, minus 3. The four ratios at distances zero to three are zero, 3/7, 9/14 and 11/14.')
    K=[4,1,-1,-2,-2,-1,1]
    F=[K[y-2]-K[(y+2)%7] for y in range(7)]
    charges=[2*f-F[i-1]-F[(i+1)%7] for i,f in enumerate(F)]
    costs=[Fraction(sum(abs(k-K[y-h]) for y,k in enumerate(K)),28) for h in range(4)]
    require(charges==[0,0,7,0,0,-7,0] and costs[-1]==Fraction(11,14))
    text(41,168,'DEVIATION FROM WEIGHT 6',15,navy,700,sp=1.5)
    text(41,198,'Each bar shows 7Y at one residue.',17,grey)
    X=lambda i:85+69*i
    for i,f in enumerate(F):
        h=abs(f)*14
        Y=319-h if f>0 else 319
        if f: rect(X(i)-21,Y,42,h,tint(f),3)
        else: g.dot(X(i),319,4,grey)
        g.center(X(i),319-14*f+(-10 if f>=0 else 21),sign(f),18,tint(f),700)
    line(51,319,534,319,navy,1.2)
    for i in range(7):
        if charges[i]: g.dot(X(i),454,15,tint(charges[i]))
        g.center(X(i),460,i,17,paper if charges[i] else grey,600)
    line(569,158,569,473)
    text(601,168,'TV RATIO BY SEPARATION',15,navy,700,sp=1.5)
    text(601,198,'One positive and one negative charge.',17,grey)
    for i,k in enumerate(costs):
        Y=249+i*57
        text(601,Y+6,f'h = {i}',16,navy,600)
        rect(662,Y-10,206,20,'#E7ECEF',4)
        if k: rect(662,Y-10,206*float(k/costs[-1]),20,g.blue if i<3 else teal,4)
        text(948,Y+6,str(k),18,teal if i==3 else navy,700,'end')
    text(601,465,'At distance 3 the spin ratio is 11/7.',17,teal,600)
    finish('The signed bars sum to zero. Their absolute sum is 22, and the two Laplacian charges are +7 and −7.')

if __name__ == '__main__':
    mask()
    pair()
    verify()
