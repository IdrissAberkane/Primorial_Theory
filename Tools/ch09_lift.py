"""Recompute the nine matched children and all 27 histories as integers."""
from ch09_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, teal, ink, gold, blue, rule,
                           palette, text, line, rect, center, require, right)


def V(u, steps):
    require(steps >= 0)
    return (4**steps * (3*u-1)+1)//3


def apply(u, x, T, j, D):
    m, d = (2,0) if x == 'A' else (4,1)
    t = (u-d) % 3
    a = t+j*D
    v = m*V(u,a)-d
    require(v%3 == 0)
    return V(v//3, T-a)


def matching():
    head(7,'Nine parents keep two trits in 18 waits',
         'Split 18 Vs around A. The least prewait is t. The three coloured columns try t, t + 9 and t + 18.',
         'For each coarse output there are three parents. Choose one dark square in every row. '
         'The nine selected outputs occupy the nine phases modulo nine once each.')
    groups = {}
    for u in range(3,12):
        t = u % 3
        ys = [apply(u,'A',18,j,9)%9 for j in range(3) if t+9*j <= 18]
        z = ys[0]%3
        require(all(y%3 == z for y in ys))
        groups[z,t] = (u,ys)
    require(len(groups)==9)
    text(40,161,'OUTPUT  u′ MOD 9    /    The dark square is the chosen phase.  A dash exceeds the budget.',16,grey,600)
    chosen = []
    for z in range(3):
        x = 40+316*z
        strong, pale = palette[z]
        rect(x,180,288,39,pale,6)
        center(x+144,206,f'u′ = {z}  mod 3',19,strong,700)
        for k,name in enumerate(('u','min','t','t + 9','t + 18')):
            center(x+(26,76,127,188,249)[k],243,name,15,grey,600)
        line(x+100,227,x+100,389,rule)
        seen = set()
        for row,t in enumerate((1,2,0)):
            y = 253+46*row
            u,ys = groups[z,t]
            picked = min(set(ys)-seen)
            chosen.append(picked)
            seen.add(picked)
            center(x+26,y+24,u,19,navy,700)
            center(x+76,y+24,t,18,grey)
            for j in range(3):
                cx = x+127+61*j
                if j>=len(ys):
                    center(cx,y+24,'—',18,grey)
                    continue
                chosen_here = ys[j]==picked
                rect(cx-26,y,52,36,strong if chosen_here else pale,6)
                center(cx,y+24,ys[j],19,paper if chosen_here else strong,700)
        require(len(seen)==3)
    require(sorted(chosen)==list(range(9)))
    line(40,402,960,402)
    for i,(tag,cost) in enumerate((('Using actual parents',18),('Using two trits only',20),('Full cycle per parent',26))):
        x = 40+316*i
        text(x,432,tag,17,navy,500)
        right(x+288,432,cost,21,teal,700)
        for j in range(26):
            rect(x+11*j,446,9,21,teal if j < cost else rule,1)
    finish('Choose the two shorter rows first. The row with t = 0 can supply the last missing phase in its group.')


def tree():
    head(8,'A fresh phase every three blocks',
         'Start at u = 3. Use A, C, A with 56 waits per block. Labels give each output modulo 27.',
         'Settings differ by 27 waits. The first generation has outputs 0, 9 and 18. '
         'The second reaches nine phases congruent to two modulo three. The third reaches every phase once.')
    xs = [[3]]
    for x in 'ACA':
        xs.append([apply(u,x,56,j,27) for u in xs[-1] for j in range(3)])
    require([u%27 for u in xs[1]] == [0,9,18])
    require(sorted(u%27 for u in xs[2]) == list(range(2,27,3)))
    require(sorted(u%27 for u in xs[3]) == list(range(27)))
    def point(depth,j):
        return round(500+33*(j-(3**depth-1)/2)*3**(3-depth))
    yy = (173,251,329,408)
    text(40,166,'PHASES REACHED',14,teal,700,sp=1)
    right(960,166,'27 POSSIBLE PHASES',14,grey,600)
    for i in range(1,4):
        for j in range(3**i):
            c = palette[j//3**(i-1)][0]
            line(point(i-1,j//3),yy[i-1]+12,point(i,j),yy[i]-12,c,1.7)
    rect(468,yy[0]-19,64,38,navy,8)
    center(500,yy[0]+7,3,21,paper,700)
    for i in range(1,4):
        for j,u in enumerate(xs[i]):
            c,pale = palette[j//3**(i-1)]
            cx,cy = point(i,j),yy[i]
            w = (0,66,56,30)[i]
            rect(cx-w/2,cy-16,w,32,c,6)
            center(cx,cy+6,u%27,16 if i==3 else 18,paper,700)
    for i,op in enumerate(('A','C','A'),1):
        cx = 40+(i-1)*316
        text(cx,468,f'After {op}   ·   {3**i} phases',17,navy,600)
        right(cx+284,468,('','TV  8/9','TV  2/3','TV  0')[i],17,teal,700)
    finish('Colour marks the first timing choice. With equal counts, the third output is uniform from any start.')


if __name__ == '__main__':
    matching()
    tree()
    verify()
    print('PASS | 9 parents matched to 9 phases, 27 distinct three-block residues')
