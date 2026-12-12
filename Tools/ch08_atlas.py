"""Reproduce the collision and address plates of Chapter 8 by exact word evaluation."""
import sys
from itertools import permutations
from ch04_geometry import (paper, navy, ink, grey, teal, mint, gold, sand, blue, pale,
                           violet, lilac, line, rect, text, center, right, label, arrow,
                           ROOT, require)
from ch08_plate import head, finish, files, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch08_atlas import (address, odd_path, affine, path_xyz, offset, tilings,
                        sum_by_degree)


def collision():
    row = {w: offset(w) for w in map(''.join, permutations('XYZ'))}
    require([w for w in row if row[w] == 64*30 - 27*67] == ['XYZ','YZX'])
    head(11, 'Two orders, one budget, one endpoint',
         'Each letter sends u to (4u − d) / 3 when integral. Start at 30 and use each letter exactly once.',
         'The offsets of X, Y and Z are 3, 0 and 7. Both XYZ and YZX reach 67. '
         'They reduce to XXX by replacing YZ with XX. Each other permutation fails a division.')
    label(40,166,'LEGAL PATHS')
    label(555,166,'OFFSETS',grey)
    cols = {'X': (blue,pale,3), 'Y': (teal,mint,0), 'Z': (violet,lilac,7)}
    for j,(c,(col,bg,d)) in enumerate(cols.items()):
        x = 660 + 102*j
        rect(x,145,88,30,bg,5)
        center(x+44,166,f'{c}    d = {d}',16,col,600)
    for i, w in enumerate(['XYZ','YZX']):
        path = path_xyz(w,30)
        require(path[-1] == 67 and w.replace('YZ','XX') == 'XXX')
        y = 217+78*i
        for j,c in enumerate(w):
            col,bg,_ = cols[c]
            x = 56 + 46*j
            rect(x-16,y-18,33,36,bg,6)
            center(x,y+7,c,21,col,700)
        for j,u in enumerate(path):
            x = 247+205*j
            rect(x-37,y-21,74,42,teal if j==3 else pale,6)
            center(x,y+7,u,22,paper if j==3 else navy,700)
            if j < 3:
                col=cols[w[j]][0]
                arrow(x+48,y+5,x+157,col)
                center(x+102,y-4,w[j],18,col,700)
    line(40,337,960,337)
    line(484,354,484,479)
    label(40,370,'ONE RELATION')
    text(40,407,'YZ = XX',25,teal,700)
    text(175,407,'Both have offset 21.',17,ink,500)
    text(40,443,'XYZ and YZX both reduce to XXX.',18,ink,500)
    text(40,473,'Their common offset is 111.',18,ink,500)
    label(512,370,'REPLACING PAIRS IN SIX X LETTERS',blue)
    cells = sum_by_degree(tilings('XXXXXX'))
    require([cells[j] for j in range(4)] == [1,5,6,1])
    text(512,411,'Replacements',17,grey,500)
    text(512,459,'Word count',17,grey,500)
    for j in range(4):
        x=691+79*j
        rect(x-30,389,60,31,lilac,5)
        center(x,411,j,18,violet,700)
        rect(x-30,431,60,40,mint,5)
        center(x,458,cells[j],21,teal,700)
    finish('At 67 the two words have different final letters. Fixing the last letter to X selects YZX alone.')


def atlas():
    head(12,'Two charts for the odd integers 31 and 27',
         'SG changes one letter. ACV extends the same 46-letter prefix by C and A, with no extra V.',
         'SSSS gives 31 and SSGS gives 27. The unique reduced ACV address to 31 has 27 A, '
         '11 C and 8 V. It continues through 41 to 27. The suffix CA and a three-point '
         'tiling by CAVCVA, VAACCV, CVVCAA share the input progression 31 plus 162 times j.')
    label(40,168,'SG   /   FOUR LETTERS',blue)
    label(510,168,'ACV   /   ONE EXTENDED ADDRESS',teal)
    line(480,153,480,338)
    for i,w in enumerate(['SSSS','SSGS']):
        y = 213 + 63*i
        for j,c in enumerate(w):
            x = 62 + 57*j
            rect(x-22,y-20,44,40,sand if c=='G' else pale,5)
            center(x,y+7,c,22,gold if c=='G' else blue,700)
        arrow(269,y,333,grey)
        x = odd_path(w,1)[-1]
        rect(350,y-20,77,40,pale,5)
        center(388,y+7,x,22,navy,700)
    center(233,327,'One run for 31, three runs for 27.',17,ink,500)
    path=address(31)
    require(path+'CA' == address(27) and len(path) == 46)
    require([path.count(c) for c in 'ACV'] == [27,11,8])
    text(510,205,'To reach 31',17,grey,500)
    right(957,205,'27 A    +    11 C    +    8 V',19,teal,700)
    vals=odd_path('CA',31)
    require(vals==[31,41,27])
    for j,a in enumerate(vals):
        x=550+184*j
        rect(x-39,242,78,43,teal if j!=1 else mint,5)
        center(x,271,a,23,paper if j!=1 else teal,700)
        if j<2:
            arrow(x+49,264,x+135,ink)
            center(x+92,253,'CA'[j],18,ink,700)
    center(735,327,'The X count rises from 38 to 40.',17,ink,500)
    line(40,353,960,353)
    label(40,387,'COMMON INPUT',grey)
    label(284,387,'AFTER CA',teal)
    words=['CA','CAVCVA','VAACCV','CVVCAA']
    for i,w in enumerate(words):
        if i:
            center(563+168*(i-1),387,w,16,blue,700)
        M,b,D=affine(w)
        require((M,D)==((8,9) if i==0 else (1024,81)))
    for j in range(2):
        x=31+162*j
        ends=[odd_path(w,x)[-1] for w in words]
        require(ends==[27+144*j,387+2048*j,389+2048*j,391+2048*j])
        y=416+42*j
        center(106,y+7,x,21,navy,700)
        arrow(172,y,251,grey)
        rect(282,y-17,90,35,mint,5)
        center(327,y+7,ends[0],20,teal,700)
        for i,v in enumerate(ends[1:]):
            px=563+168*i
            rect(px-49,y-17,98,35,pale,5)
            center(px,y+7,v,20,blue,700)
    finish('Increasing the input by 162 adds 144 after CA and 2,048 in each of the three adjacent odd positions.')


if __name__ == '__main__':
    collision()
    atlas()
    require(list(files) == ['CH08-11.svg','CH08-12.svg'])
    verify()
    print('PASS | Chapter 8 atlas plates, two colliding orders and the 31-to-27 bridge')
