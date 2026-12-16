"""Verify the saved reading copy, old and new formula spellings, and visible operators."""
import argparse
from html.parser import HTMLParser
from math import comb
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

from check_glyphs import check
from corpus import ROOT
from edition_math import MATH, TAG, RATIO, original, prepare, check_math
from math_reader import READINGS, data, selection
from math_breaks import signature
from physical_mirror_reader import NS


class Offline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
        self.labels = []
        self.images = 0

    def handle_starttag(self, name, attrs):
        info = dict(attrs)
        assert name not in {'script','link','iframe','object','embed'}
        assert 'srcset' not in info and not any(k.startswith('on') for k in info)
        if 'id' in info:
            key = info['id']
            assert key not in self.ids, key
            self.ids.add(key)
        for key in ('href','xlink:href'):
            if key in info:
                assert info[key].startswith('#')
                self.refs.append(info[key][1:])
        for key in ('for','aria-labelledby','aria-describedby'):
            self.labels.extend(info.get(key,'').split())
        if 'src' in info:
            assert name=='img' and info['src'].startswith('data:image/svg+xml;base64,') and info['alt']
            self.images+=1


def text(node):
    return ''.join(''.join(node.itertext()).split())


def bodies(html):
    return re.findall(r'<math\b.*?</math>',html,re.S)


def annotated(html,source,ident):
    nodes = bodies(html)
    matches = list(MATH.finditer(source))
    assert len(nodes)==len(matches),ident
    base = prepare(ident,source)
    labels = {}
    for value,m in zip(nodes,matches):
        check_math(ident,m,value)
        assert signature(value)==signature(base[m[0]]),ident
        tag = TAG.search(original(m))
        if tag:
            label = tag[1]
            assert label not in labels
            labels[label] = value
        elif m[2]==RATIO:
            labels['ratio'] = value
    return labels


def old_source(ch):
    return subprocess.check_output(['git','-C',str(ROOT),'show','session-029:Chapters/'+ch+'.md'],
                                  text=True).split('## Manuscript\n',1)[1]


def historical():
    older = old_source('CH08')
    expr, = (m[0] for m in MATH.finditer(older) if TAG.findall(m[0])==['25'])
    before = prepare('CH08',expr)[expr]
    check('CH08','25',before,historical=True)
    # This exact display used to lose an entire limit even with an intact annotation.
    assert r'\\[\sum_i t_i]_P=r' in before
    token, = [m[0] for m in MATH.finditer(old_source('CH19')) if m[2]==RATIO]
    check('CH19','ratio',prepare('CH19',token)[token])
    return before


def first_page(html):
    plates = re.findall(r'<svg class="pt-(?:pair|line)".*?</svg>',html,re.S)
    assert len(plates)==2
    for s in plates:
        svg = ET.fromstring(s)
        limit = int(svg.get('width'))
        assert all(14<=int(c.get('cx'))<=limit-14 for c in svg.findall('.//{*}circle'))
        pos = 0
        for group in svg.findall('{*}g'):
            cells = {(int(e.get('x')),int(e.get('y'))): e.text for e in group.findall('{*}text')}
            marks = {(int(e.get('cx')),int(e.get('cy'))) for e in group.findall('{*}circle')}
            for i in range(15 if limit<800 else 30):
                x = 56+32*i
                assert int(cells[x,24])==pos
                for j,q in enumerate([2,3,5]):
                    y = 52+40*j
                    assert int(cells[x,y+5])==pos%q
                    assert ((x,y) in marks)==(pos%q==j+1)
                pos+=1
        assert pos==30
    candidates = list(range(30))
    for q,r,n in [(2,1,15),(3,2,5),(5,3,1)]:
        candidates=[m for m in candidates if m%q==r]
        assert len(candidates)==n
    assert candidates==[23]


def front_matter(html):
    source = (ROOT/'Foundations/FOREWORD.md').read_text()
    assert not annotated(html,source,'Foreword')
    a,b,c,d,e = [ET.fromstring(t)[0][0] for t in bodies(html) if 'display="block"' in t]
    assert text(a)=='T(n,q,j)=⌊nqj⌋modq,n=∑j≥0T(n,q,j)qj.'
    assert tuple(map(text,a.find('.//'+NS+'mfrac')))==('n','qj')
    assert text(b)=='𝒮rP=log(rP)=𝒮P+logr.'
    assert text(c)=='R1R0(x)=x+1,R0R1(x)=x−1.'
    assert text(d)=='𝒩Q(μ)=logQ−𝒮Q(μ)=∑μ(a)>0μ(a)logμ(a)1/Q.'
    assert text(e)=='logσ(n)n−logloglogn<γ(n>5040).'
    assert tuple(map(text,e.find('.//'+NS+'mfrac')))==('σ(n)','n')
    assert any(r'\Sigma_p(n)=(n\bmod q)_{q\le p}' in t for t in bodies(html))


def test(path):
    raw = path.read_text()
    assert raw.count('<script>')==1 and "default-src 'none'" in raw
    static = re.sub(r'<script>.*?</script>','',raw,flags=re.S)
    assert '@import' not in static and not re.search(r'url\((?!#)',static)
    parser = Offline()
    parser.feed(static)
    parser.close()
    assert not (set(parser.refs+parser.labels)-parser.ids)
    assert parser.images==7
    prose = re.sub(r'<(?:math|svg)\b.*?</(?:math|svg)>','',static.split('<body>',1)[1],flags=re.S)
    assert not re.search(r'\$|\\(?:sum|frac|tag|begin)\b|\*\*|\]\(\.\./|[\ue000\ue001]',prose)
    first_page(static)
    front_matter(static.split('<article id="foreword"',1)[1].split('</article>')[0])
    chapters,nav,plates=data()
    targets = {}
    for ident in READINGS:
        part = static.split(f'<section class="pt-reading" id="{ident}">',1)[1].split('</section>',1)[0]
        source = '\n\n'.join(v for _,v in selection(ident,chapters[ident],nav))
        for label,node in annotated(part,source,ident).items():
            targets[ident,label]=node
            if label=='ratio':
                assert f'<span id="CH19-ratio"><span class="pt-joined">{node}.</span></span>' in part
                continue
            key = ident+'-eq-'+label
            assert key in nav and nav[key]['label']==label
            outer = part.split('id="'+key+'"',1)[1].split('</a>',1)[0]
            assert node in outer and outer.endswith('>('+label+')') and 'href="#'+key+'"' in outer
            assert outer.index('</math>')<outer.index('class="pt-number"')
    assert [k for k in targets if k[0]=='CH11']==[('CH11',t) for t in ('66','66a','67','67a')]
    assert static.count('class="pt-number"')==len(targets)-1==20
    h = historical()
    # Corrupt only visible glyphs. The source annotation still passes in each case.
    for ch,label,glyph in [('CH08','25','∑'),('CH11','66a','𝟏'),('CH11','67a','4'),
                           ('CH19','ratio','g'),('CH23','66a','∫'),('CH08','old','∑')]:
        v = h if label=='old' else targets[ch,label]
        key = '25' if label=='old' else label
        check(ch,key,v,historical=label=='old')
        before,tail=v.split('<annotation',1)
        damaged=before.replace('>'+glyph+'<','>0<',1)+'<annotation'+tail
        assert damaged!=v
        try:
            check(ch,key,damaged,historical=label=='old')
        except AssertionError:
            continue
        raise AssertionError('Undetected missing glyph in '+ch+' '+label)
    # Independently check the two complementary formula examples.
    for h in range(32):
        assert sum(t%3==1 for t in range(3*h+1))==h
    for g in range(1,21):
        for t in range(1,g+1):
            for c in range(t):
                assert comb(g+c+1,t-c-1)*(g+2*c-t+1)*(g+2*c-t+2)==comb(g+c,t-c)*(g+c+1)*(t-c)
    a = ET.fromstring(targets['CH27','151'])[0][0]
    assert text(a)=='Lk≤tk≤Rk,Lk↑𝟏intA,Rk↓𝟏A¯,{τ=∞}=∂A,U(τ>k)=∫X(Rk−Lk)dU→U(∂A).'
    assert 'qoddprime' in text(ET.fromstring(targets['CH27','153'])[0][0])
    print('PASS |',len(parser.ids),'IDs,',len(parser.refs),'links,',len(bodies(static)),
          'formulas,',static.count('<math display="block"'),'displays, 20 external labels.')
    print('PASS | Six corrupted formulas rejected, both historical fixtures, both residue charts and five foreword displays.')


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file',type=Path)
    test(p.parse_args().file)
