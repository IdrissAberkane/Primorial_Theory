"""Independent arithmetic and offline checks on the actual saved foreword."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from math_probe import MATH

ROOT = Path(__file__).resolve().parents[1]
PRIMES = (2,3,5,7,11,13)


class Static(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.text = set(), set(), []

    def handle_starttag(self, name, attrs):
        info = dict(attrs)
        if 'id' in info:
            assert info['id'] not in self.ids
            self.ids.add(info['id'])
        assert name not in ('iframe','object','link','script','embed')
        assert 'src' not in info and 'srcset' not in info
        for k,v in attrs:
            if k in ('href','xlink:href'):
                assert v.startswith('#')
                self.refs.add(v[1:])
            if k in ('aria-labelledby','aria-describedby'):
                self.refs.update(v.split())

    def handle_data(self,data):
        self.text.append(data)


def parking(html):
    from math import comb
    assert 'Euclid wanted to prove that there are infinitely many primes.' in html
    for term in ('Peano rigidity','parking bill','Kolmogorov layer','lookup table'):
        assert term in html
    block=html.split('<fieldset class="fw-parking"',1)[1].split('</fieldset>',1)[0]
    assert block.count('<table')==3 and block.count(' checked')==1
    for a in (0,7,28):
        tag='fw-at-'+str(a)
        assert f'#{tag}:checked~.{tag}' in html and f'for="{tag}"' in block
        table=block.split('class="fw-case '+tag+'">',1)[1].split('</table>',1)[0]
        cells=re.findall(r'<td>(.*?)</td>',table)
        assert [int(re.sub('<.*?>','',x)) for x in cells]==list(range(30))
        marks=[i for i,x in enumerate(cells) if x.startswith('<strong ')]
        assert marks==sorted((a+j)%30 for j in range(6))
        assert sorted(n%6 for n in marks)==list(range(6))
        for n in marks:
            assert sum((n+j)%30 not in marks for j in range(0,30,6))==4
    n=comb(30,6)
    assert 30*2**14==491520<n==593775<=30*2**15 and 2**19<n<=2**20
    # All rotations and all cyclic intervals, including empty and full intervals.
    for a in range(30):
        marks={(a+j)%30 for j in range(6)}
        for left in range(30):
            hits=0
            for length in range(31):
                assert 6*length-30*hits==30*(6-hits)-6*(30-length)
                hits+=((left+length)%30 in marks)


def check(path):
    raw = path.read_text()
    if '<section class="pt-reading ed-chapter"' in raw:
        # Audit the embedded plates and prose under the same conditions as
        # the standalone foreword. The full edition checks the outward links.
        assert raw.count('<script>') == 2 and 'default-src \'none\'' in raw
        article = raw[raw.index('<article id="foreword"'):].split('</article>',1)[0]+'</article>'
        html = raw.split('</head>',1)[0]+'</head><body>'+re.sub(
            r'<nav class="pt-tools pt-forward".*?</nav>', '', article, flags=re.S)+'</body></html>'
    else:
        assert raw.count('<script>') == 1 and 'default-src \'none\'' in raw
        html = re.sub(r'<script>.*?</script>', '', raw, flags=re.S)
    assert '@import' not in html and not re.search(r'url\((?!#)',html)
    parking(html)
    parser = Static()
    parser.feed(html)
    parser.close()
    assert parser.refs <= parser.ids
    assert {'foreword','fig-F.1','fig-F.2','fw-tensor','fw-logic'} <= parser.ids
    source = (ROOT/'Foundations/FOREWORD.md').read_text()
    math = [ET.fromstring(t) for t in re.findall(r'<math .*?</math>',html,re.S)]
    expected = [(m[1] or m[2]).strip() for m in MATH.finditer(source)]
    assert [m.find('.//{*}annotation').text for m in math] == expected
    assert sum(m.get('display')=='block' for m in math) == 5
    prose = re.sub(r'<math .*?</math>','',html.split('<article')[1],flags=re.S)
    assert '$' not in prose and '\\frac' not in prose and 'noemata' in prose
    assert html.count('<figure ')==2 and html.count('<h2 ')==7
    svg = [ET.fromstring(t) for t in re.findall('<svg .*?</svg>',html,re.S)]
    assert len(svg)==3
    for full,plate in zip((True,False),svg[:2]):
        for y,q in zip((124,179,234),PRIMES):
            labels = [x for x in plate.findall('{*}text') if int(x.get('y'))==y]
            assert labels[0].text==str(q)
            for x,n in zip(([172,324,476] if full else [121,209,297]),(29,30,31)):
                group = sorted((t for t in labels[1:] if abs(int(t.get('x'))-x)<70),
                               key=lambda v:int(v.get('x')))
                assert int(''.join(i.text for i in group),q)==(n if full else n%q)
                assert int(group[-1].text)==n%q

    def pixels(key):
        d = svg[2].find(f".//*[@id='fw-{key}']").get("d")
        commands = re.findall(r'M(\d+) (\d+)h4v4h-4z',d)
        assert ''.join(f'M{x} {y}h4v4h-4z' for x,y in commands)==d
        values = set()
        for x,y in commands:
            a,r = int(x),int(y)
            assert a%4==r%4==0 and a<840 and r<572
            values.add(210*(r//4)+a//4)
        assert len(values)==len(commands)
        return values

    keep,lose = pixels('keep'),pixels('lose')
    old = {n for n in range(30030) if all(n%q for q in PRIMES[:-1])}
    assert keep.isdisjoint(lose) and keep|lose==old and lose=={n for n in old if n%13==0}
    assert (len(old),len(keep))==(6240,5760)
    rows = [sum(n in keep for n in range(j,j+210)) for j in range(0,30030,210)]
    cols = [sum(n in keep for n in range(a,30030,210)) for a in range(210)]
    assert (min(rows),max(rows),rows[71])==(36,44,36)
    assert cols.count(120)==48 and cols.count(0)==162
    for q in PRIMES:
        row = re.search(f'<tr id="fw-row-{q}">(.*?)</tr>',html)[1]
        q0 = re.search(r'<th scope="row">([0-9]+)</th>',row)[1]
        num = re.search('<code>(.*?)</code>',row)[1]
        last = re.findall(r'>([0-9]+)</td>',row)[-1]
        assert int(q0)==q and int(re.sub('<[^>]+>','',num),q)==15015 and int(last)==15015%q
        strip = re.search(f'<tr id="fw-band-{q}">(.*?)</tr>',html)[1]
        assert [int(t,q) for t in re.findall(r'>([0-9ABC])</td>',strip)]==[m%q for m in range(15010,15021)]
    assert 59*509==30031 and [210//q%q for q in PRIMES[:4]]==[1,1,2,2]
    passes = {n for n in range(210) if all(n%q and (n+2)%q for q in PRIMES[:4])}
    voids = lambda k:[n for n in range(210) if not any((n+j)%210 in passes for j in range(k))]
    assert voids(29)==[72,108] and voids(30)==[]
    print('PASS |',len(parser.ids),'static IDs,',len(math),'annotated formulas, 3 SVGs, 30,030 cells, both cuts, centre and twin voids.')


if __name__=='__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('file',type=Path)
    check(args.parse_args().file)
