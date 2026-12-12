"""Recompute the first visits and two-wait representatives for mixed orders."""
import sys
from ch04_geometry import (ROOT, paper, navy, ink, grey, rule, teal, mint,
                           blue, pale, gold, sand, text, line, dot, center,
                           right, label, rect, require)
from ch08_plate import head, finish, verify

sys.path.insert(0, str(ROOT/'Certificates'))
from ch08_mixed import representatives, stages


def first_visits(keys):
    head(9, 'Changing the order moves the first visit',
         'Start at u = 1. Count all V steps before and between the two letters. The second letter ends the word.',
         'The bars are the least V budgets giving each residue modulo 15 for XY and YX. '
         'At residue zero the first visits cost 9 and 35. At residue seven both orders reach 127 at cost two.')
    values = {w:[min(i+j for i,j in row) for row in rows] for w,rows in keys.items()}
    require(values['XY'][0] == 9 and values['YX'][0] == 35)
    require(values['XY'][7] == values['YX'][7] == 2)
    require(stages('XY',2,0) == stages('YX',2,0) == 127)
    label(41,164,'LEAST V BUDGET',grey)
    rect(254,149,16,16,blue,3)
    text(280,164,'X then Y',17,blue,600)
    rect(395,149,16,16,teal,3)
    text(420,164,'Y then X',17,teal,600)
    right(955,164,'V = 16u − 1      X = (2u − 1) / 3      Y = (4u − 1) / 5',17,ink,500)
    for z,col in ((0,sand),(7,'#E7ECEC')):
        rect(74+59*z,184,55,285,col,5)
    for k in range(0,51,10):
        y = 436-4.58*k
        right(59,y+5,k,14,grey)
        line(70,y,959,y,rule if k else grey)
    for z in range(15):
        x = 101.5+59*z
        center(x,459,z,16,gold if z == 0 else navy,700)
        for word, dx, col in [('XY',-12,blue),('YX',12,teal)]:
            v = values[word][z]
            bar = round(4.58*v,2)
            y = round(436-bar,2)
            rect(x+dx-10,y,20,bar,col,2)
            center(x+dx,y-6,v,14,col,700)
    center(515,484,'Target residue of the final u modulo 15',16,grey,500)
    finish('Residue 0 takes 9 or 35 waits. At residue 7 the two addresses meet at the same integer, 127.')


def wraps(keys):
    head(10, 'A complete block balances every phase',
         'Budget r runs from 0 to 224. A coloured square means the two waits adding to r hit the chosen residue.',
         'For output zero each grid begins at budget zero in the upper left and ends at 224 in the lower right. '
         'There are 112 hits for XY and 113 for YX. One pair of addresses reaches the same endpoint. '
         'The totals are identical for the other fourteen output phases.')
    label(42,160,'TARGET  0  MODULO  15',grey)
    right(637,160,'Budget r = row start + column',16,grey)
    for c, (w, colour, pale_col) in enumerate([('XY',blue,pale),('YX',teal,mint)]):
        x0 = 91+312*c
        rows = keys[w]
        marks = [[i<=r for r,(i,j) in enumerate(row)] for row in rows]
        total = sum(marks[0])
        require(all(sum(row)==total for row in marks))
        require(total==112+c)
        for col in range(15):
            center(x0+16*col,190,col,12,grey)
        for k in range(15):
            y = 207+16*k
            right(x0-17,y+5,15*k,13,grey)
            for col in range(15):
                r = 15*k + col
                rect(x0+16*col-7,y-7,14,14,colour if marks[0][r] else pale_col,2)
                if marks[0][r]:
                    i,j=rows[0][r]
                    require(i+j == r and stages(w,i,j)%15 == 0)
                    if j == 0:
                        dot(x0+16*col,y,3.8,paper)
        center(x0+112,472,f'{w}     ·     {total} hits',21,colour,700)
    line(668,151,668,477)
    label(692,165,'EACH TARGET',grey)
    text(692,210,'112 + 113 = 225',29,navy,700)
    text(692,237,'labelled paths',18,ink,500)
    line(692,256,957,256)
    rect(692,277,19,19,teal,3)
    dot(701.5,286.5,4,paper)
    text(721,292,'No wait between letters',16,navy,600)
    text(692,325,'The two orders then reach',17,ink)
    text(692,349,'one and the same endpoint.',17,ink)
    line(692,375,957,375)
    text(692,419,'225 − 1 = 224',29,navy,700)
    text(692,448,'distinct integers',18,ink,500)
    finish('The grids change when the target changes. Every target still receives exactly 224 distinct integers.')


if __name__ == '__main__':
    data = {w:representatives(w) for w in ('XY','YX')}
    first_visits(data)
    wraps(data)
    verify()
    print('PASS | 2 mixed-order plates, 30 first visits and 6,750 target representatives')
