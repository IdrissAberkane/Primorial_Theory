"""Reproduce the phase and row comparisons in Figures 18.15 and 18.16."""
from math import cos, sin, tau
from ch18_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, mint, rule, dot, pale, ring, paper


def step():
    head(15, 'Five starts for one pair of visits',
         'Two successive integers earn one point for each visit to zero on the clock modulo five.',
         'Each circle shows two occupied ticks. The first is a filled dot, the second is hollow. Only starts zero and four score a point. Every other start scores zero.')
    for x, col, full, label in [(56,teal,True,'First residue'),(257,blue,False,'Next residue')]:
        if full:
            dot(x,168,7,col)
        else:
            ring(x,168,7,col,3)
        text(x+16,174,label,17,navy,570)
    text(945,174,'Each step turns clockwise',16,grey,500,'end')
    values = []
    for a in range(5):
        cx,cy = 130+185*a,292
        ring(cx,cy,57,rule,2)
        for t in range(5):
            def pos(r):
                return (round(cx+r*sin(tau*t/5),2),round(cy-r*cos(tau*t/5),2))
            if t==a:
                dot(*pos(57),8,teal)
            elif t==(a+1)%5:
                ring(*pos(57),7,blue,3)
            else:
                dot(*pos(57),4,grey)
            x,y = pos(78)
            center(x,y+5,t,17,navy if t else gold,650)
        center(cx,cy+6,f'{a} → {(a+1)%5}',19,navy,650)
        total = sum((a+j)%5==0 for j in (0,1))
        values.append(total)
        rect(cx-72,399,144,61,mint if total else pale,7)
        center(cx,437,f'{total} point' if total else '0 points',20,teal if total else grey,680)
    require(values==[1,0,0,0,1])
    finish('The column maximum is one. Allowing a different starting phase on each visit would give two.')


def hidden():
    head(16, 'The row that never enters the score',
         'Every cell shows its residue. Only the three outlined cells count towards the spin total in each panel.',
         'To score three all spin cells must be positive. On the first row that forces both residues to be zero, breaking the row bound. The actual residues give a total of two.')
    line(500,151,500,473)
    for k,(a,b,title) in enumerate([(0,0,'THREE POSITIVE SPINS'),(39%3,39%5,'ACTUAL RESIDUES')]):
        x = 40+475*k
        text(x,172,title,14,gold if not k else teal,700,sp=1)
        for offset,label in [(27,'Row'),(119,'q = 3'),(224,'q = 5'),(356,'15 × error')]:
            center(x+offset,211,label,17,grey,570)
        score=0
        for j in range(3):
            y=250+66*j
            center(x+27,y+7,39+j,20,navy,600)
            r,s=(a+j)%3,(b+j)%5
            for off, q, t in [(119,3,r),(224,5,s)]:
                active = j==1 or (j==2 and q==5)
                sign = (t>0)-2*(2*t>q)
                if active:
                    rect(x+off-48,y-28,96,56,navy,7)
                    score += sign
                bg=(mint if sign else pale) if active else paper
                if not active and not k and not j:
                    bg=sand
                rect(x+off-45,y-25,90,50,bg,5)
                center(x+off,y+7,t,22,navy,650 if active else 440)
                if active:
                    center(x+off+29,y+6,'+' if sign==1 else '·',19,teal if sign else blue,680)
            delta = abs(5*r-3*s)
            err = 30-2*min(delta,15-delta)
            if err>26:
                rect(x+291,y-25,130,50,sand,5)
            center(x+356,y+7,err,21,gold if err>26 else teal,650)
            require((err>26)==(not j and not k))
        require(score==3-k)
        line(x,420,x+436,420)
        text(x,457,'Spin total',19,navy,630)
        center(x+171,457,f'+{score}',23,navy,650)
        center(x+356,457,'Over cap' if not k else 'Within cap',18,gold if not k else teal,650)
    finish('The scaled cap is 26. The two zeros on row 39 would give 30, ruling out the score of three.')


if __name__ == '__main__':
    step()
    hidden()
    verify()
    print('PASS CH18 phase figures | 18.15 and 18.16')
