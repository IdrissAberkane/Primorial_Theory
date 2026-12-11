"""Generate the orientation plate directly from the progression. All ratios exact."""
from collections import Counter
from fractions import Fraction
from html import escape
from corpus import require

def render():
    xs=[7+2*t for t in range(18)]
    bins={q:Counter(x%q for x in xs) for q in (3,5,15)}
    errors={q:sum(abs(Fraction(bins[q][r],len(xs))-Fraction(1,q)) for r in range(q))/2 for q in bins}
    require(errors=={3:0,5:Fraction(1,15),15:Fraction(2,15)},'Plate data')
    require(len(set(x%15 for x in xs[:15]))==15,'First cycle')
    navy='#122d44'; ink='#203e58'; teal='#006d65'; clay='#a54329'; dim='#506578'
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt0-title pt0-desc">',
        '<title id="pt0-title">One progression at three resolutions</title>',
        '<desc id="pt0-desc">The 18 terms 7, 9, …, 41 visit all 15 residues once, then 7, 9 and 11 again. Rows give the residue modulo 3 and columns modulo 5. Total variation from uniform is zero, one fifteenth and two fifteenths at moduli 3, 5 and 15.</desc>',
        '<rect width="1000" height="560" fill="#fbfcfa"/>',
        '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def text(x,y,s,size=16,color=ink,w=400,anchor='start',extra=''):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{w}" {extra}>{escape(str(s))}</text>')
    def line(x,y,z,t,c='#c8d4d7'):
        parts.append(f'<path d="M{x} {y} L{z} {t}" stroke="{c}" fill="none"/>')
    def dot(x,y,c):
        parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
    text(43,38,'PRIMORIAL THEORY     /     FINITE POPULATIONS',13,teal,700,extra='letter-spacing="1.8"')
    text(955,38,'GEN  P01     ·     ISO  R38',13,dim,600,'end')
    text(41,88,'One progression at three resolutions',37,navy,700)
    text(43,124,'The 18 terms of 7 + 2t, for t = 0 to 17, complete one cycle modulo 15 and repeat 7, 9 and 11.',19,ink)
    line(43,147,956,147)
    text(43,185,'Residue',15,dim,600)
    text(43,204,'mod 3',15,dim,600)
    text(145,182,'COLUMNS   /   MOD 5',12,dim,700,extra='letter-spacing="1.3"')
    text(612,210,'Total',15,teal,600,'middle')
    for col in range(5):
        cx=186+86*col
        text(cx,211,col,18,ink,600,'middle')
        text(cx,441,bins[5][col],19,teal,700,'middle')
    for row in range(3):
        cy=250+66*row
        text(80,cy+6,row,18,ink,600,'middle')
        text(612,cy+6,bins[3][row],19,teal,700,'middle')
        for col in range(5):
            n,=[n for n in range(15) if (n%3,n%5)==(row,col)]
            cx=186+86*col
            extra=bins[15][n]==2
            bg='#fbe3d3' if extra else '#e4f1ef'
            parts.append(f'<rect x="{cx-40}" y="{cy-29}" width="80" height="58" rx="5" fill="{bg}"/>')
            text(cx,cy-2,n,19,navy,600,'middle')
            dot(cx-(9 if extra else 0),cy+14,teal)
            if extra:dot(cx+9,cy+14,clay)
    text(43,441,'Total',16,teal,600)
    text(612,441,len(xs),19,navy,700,'middle')
    line(658,178,658,447)
    text(690,194,'Total variation',22,navy,700)
    text(690,219,'Distance from uniform',16,dim)
    for idx,(q,e) in enumerate(errors.items()):
        y=271+66*idx
        text(690,y,f'mod {q}',17,ink,500)
        line(786,y-5,875,y-5)
        if e:
            parts.append(f'<rect x="786" y="{y-11}" width="{int(640*e)}" height="12" rx="2" fill="{clay}"/>')
        else:line(786,y-11,786,y+1,teal)
        text(955,y+1,str(e),21,teal if not e else clay,700,'end')
    line(43,469,956,469)
    dot(50,498,teal)
    text(65,504,'First visit',16,ink,500)
    dot(179,498,clay)
    text(194,504,'Repeat visit',16,ink,500)
    text(955,504,'Each cell shows its residue modulo 15. Dots count visits.',16,dim,400,'end')
    text(43,539,'Every row receives six visits. The columns and individual cells retain a measurable imbalance.',18,navy,600)
    parts+=['</g>','</svg>']
    return '\n'.join(parts)+'\n'
