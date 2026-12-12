"""CH07. Phase steering versus exact numerical coverage in two 16-branch codes."""

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, teal, mint, gold, sand,
                           blue, pale, line, rect, text, center, right, label,
                           dot, arrow, polygon, ROOT, require)

from ch07_plate import head, finish, files, verify


def code(k):
    return [9 if j == k else 3 if j < 8 else 5 if j < 15 else 1 for j in range(16)]


def path(D, word):
    values = [1]
    for j in word:
        y, r = divmod(16*values[-1]-(-D[j]*j % 16), D[j])
        require(r == 0 and y > values[-1] and y % 16 == j)
        require((D[j]*y+15)//16 == values[-1])
        values.append(y)
    return values


def draw():
    good, trap = code(3), code(2)
    require(sorted(good) == sorted(trap))
    for D, roots in ((good,[1]), (trap,[1,2])):
        require([j for j in range(1,16) if (16-D[j])*j < 16] == roots)
        require([j for j in range(1,17) if (D[j%16]*j+15)//16 == j] == roots)
    require(path(good,[2,3]) == [1,2,3])
    word = [5,14,11,9,2]
    values = path(trap,word)
    require(values == [1,5,14,43,137,242])
    require(all(values[-1] % q == 2 for q in (16,3,5,240)))
    head(7, 'Swapping two denominators splits the tree',
         'Both codes have 16 output classes. Only the denominators at residues 2 and 3 change places.',
         'The code with denominator nine at residue three reaches every positive integer. '
         'At residue two, that same denominator makes two its own parent. '
         'The second code still takes one to 242, which agrees with two modulo 16, 3 and 5.')
    line(500,151,500,304)
    for x, j, col, fill, D in [(40,3,teal,mint,good), (525,2,gold,sand,trap)]:
        label(x,166,f'DENOMINATOR 9 AT RESIDUE {j}',col)
        rect(x,183,432,45,fill,6)
        center(x+216,212,f'(16 − {D[j]}) × {j} = {(16-D[j])*j} ' +
               ('≥ 16' if j == 3 else '< 16'),22,col,700)
    for i in range(3):
        x = 62+75*i
        dot(x,268,18,teal)
        center(x,275,i+1,19,paper,700)
        if i != 2:
            arrow(x+24,268,x+51,teal)
    text(252,263,'Every parent chain',17,ink,500)
    text(252,286,'ends at 1.',17,ink,500)
    dot(568,268,18,gold)
    center(568,275,2,19,paper,700)
    g.s.append(f'<path d="M 578 249 C 641 219 641 315 582 287" fill="none" stroke="{gold}" stroke-width="2.4"/>')
    polygon([(577,285),(591,285),(586,294)],gold,gold,0)
    text(654,263,'The only parent of 2 is 2.',17,ink,500)
    text(654,286,'It cannot be reached from 1.',17,ink,500)
    line(40,317,960,317)
    label(40,348,'SECOND CODE   /   ACTUAL ENDPOINTS',blue)
    right(960,348,'Each arrow gives the output residue modulo 16.',16,grey)
    for i,v in enumerate(values):
        x = 76+169*i
        rect(x-36,390,72,48,blue if i == 5 else pale,8)
        center(x,422,v,24,paper if i == 5 else blue,700)
        if i < 5:
            arrow(x+44,414,x+125,grey)
            center(x+85,401,word[i],17,grey,600)
    center(500,476,'242 ≡ 2  (mod 16)                 242 ≡ 2  (mod 3)                 242 ≡ 2  (mod 5)',19,blue,650)
    finish('The second code reaches the residue of 2 modulo 240, even though its tree from 1 misses 2 itself.')


if __name__ == '__main__':
    draw()
    require(list(files) == ['CH07-07.svg'])
    verify()
    print('PASS | Figure 7.7, two parent tests and the legal endpoint 242')
