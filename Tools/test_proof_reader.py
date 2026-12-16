"""Audit the proof reading copy from saved HTML, chapter sources and checked Lean."""
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

from corpus import ROOT, sha
from edition_math import MATH, TAG, check_math, prepare, spans
from math_breaks import signature
from navigation_plates import image
from proof_records import Records, clip_key, unit_key, ROLES


class Static(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.targets = set(), [], []
        self.images = 0
        self.csp = []

    def handle_starttag(self, name, attrs):
        info = dict(attrs)
        assert name not in {'script','link','iframe','object','embed','base','form'}, name
        assert 'srcset' not in info and not any(k.startswith('on') for k in info), name
        if name == 'meta' and 'http-equiv' in info:
            assert info['http-equiv'].lower() == 'content-security-policy'
            self.csp.append(info['content'])
        if 'id' in info:
            key = info['id']
            assert key and key not in self.ids, key
            self.ids.add(key)
        for key in ('href','xlink:href'):
            if key in info:
                assert info[key].startswith('#') and len(info[key])>1, info[key]
                self.refs.append(info[key][1:])
        for key in ('for','aria-labelledby','aria-describedby','aria-controls'):
            self.targets.extend(info.get(key,'').split())
        if 'src' in info:
            assert name=='img' and info['src'].startswith('data:image/svg+xml;base64,') and info['alt']
            self.images += 1


def destinations(html):
    return set(re.findall(r'<a\b[^>]*\bhref="#([^"]+)"',html))


def prose(s):
    """Compare prose independently of typography, links and separately checked math."""
    s = re.sub(r'<math\b.*?</math>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return ' '.join(unescape(s).split())


def arithmetic(fragment,source,ch):
    actual = re.findall(r'<math\b.*?</math>',fragment,re.S)
    expected = spans(source)
    assert len(actual)==len(expected), (ch,len(actual),len(expected))
    baseline = prepare(ch,source)
    for value,match in zip(actual,expected):
        check_math(ch,match,value)
        assert signature(value)==signature(baseline[match[0]]), (ch,match[0])
        for number in TAG.findall(match[0]):
            key = ch+'-eq-'+number
            field = fragment.split('id="'+key+'"',1)[1].split('</a>',1)[0]
            assert value in field and field.endswith('>('+number+')'),key
            assert field.index('</math>')<field.index('href="#'+key+'"'),key
    return len(actual)


def roles(reg,i,html):
    targets=destinations(html)
    for role in ROLES:
        key=role+'-'+i
        n=reg.index[i][role]
        assert bool(n)==(key in targets),key
        if not n:
            continue
        para=html.split('id="'+key+'"',1)[1].split('</p>',1)[0].split('>',1)[1]
        line=reg.lines[i[:4]][int(n)-1]
        wanted=MATH.sub(' ',line)
        wanted=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',wanted)
        wanted=' '.join(wanted.replace('*','').replace(chr(96),'').split())
        assert wanted and prose(para).startswith(wanted),(key,wanted[:90],prose(para)[:90])


def check_lean(reg,i,article):
    clips=reg.clips[i]
    found=re.findall(r'<aside class="pt-check" id="([^"]+)">(.*?)</aside>',article,re.S)
    assert [key for key,_ in found]==[clip_key(r) for r in clips],i
    assert clip_key(clips[0]) in destinations(article),i
    for (key,block),row in zip(found,clips):
        a,b=int(row['start']),int(row['end'])
        unit=row['unit']
        line=int(row['line'])
        source=''.join((ROOT/unit).read_text().splitlines(keepends=True)[a-1:b])
        transcript='\n'.join(reg.lines[i[:4]][line-1:line+b-a])+'\n'
        code,=re.findall(r'<pre\b[^>]*><code>(.*?)</code></pre>',block,re.S)
        assert '<' not in code and unescape(code)==source==transcript,key
        assert sha(source.encode())==row['sha256'],key
        assert reg.scope[i,row['ordinal']] in prose(block),key
        assert row['declarations'] in prose(block),key
        assert 'Lean '+reg.toolchain+' · Partial check' in block,key
        assert {unit_key(unit),i}<=destinations(block) and f'lines {a}–{b}' in block,key
    return len(found)


def experiment(static):
    from itertools import combinations
    for m in (35,55,77,385):
        panel=static.split(f'class="pt-panel view{m}"',1)[1].split('</svg>',1)[0]
        cells=[int(n) for n in re.findall(r'<text\b[^>]+>(\d+)</text>',panel)]
        assert len(cells)==16
        lists=[]
        for parity,part in enumerate((cells[:8],cells[8:])):
            nums=sorted(sum(group) for k in range(parity,4,2) for group in combinations((35,55,77),k))
            assert part[::2]==nums and part[1::2]==[x%m for x in nums]
            lists.append(part[1::2])
        edges=set(re.findall(r'<path d="M(\d+),73 C[^"]+? (\d+),151"',panel))
        positions=['118','258','398','538']
        assert edges=={(positions[i],positions[j]) for i,a in enumerate(lists[0])
                       for j,b in enumerate(lists[1]) if a==b}
        assert len(edges)==(0 if m==385 else 4)
        assert f'#mod{m}:checked~.view{m}' in static


def contexts(reg,selected,static):
    paths={c['unit'] for i in selected for c in reg.clips[i]}
    assert len(paths)==static.count('id="unit-')==19
    for path in paths:
        element=static.split('id="'+unit_key(path)+'"',1)[1].split('</section>',1)[0]
        code,=re.findall(r'<pre\b[^>]*><code>(.*?)</code></pre>',element,re.S)
        assert '<' not in code and unescape(code)==(ROOT/path).read_text(),path
        assert destinations(element)=={clip_key(c) for i in selected for c in reg.clips[i] if c['unit']==path}
    anchors=set(re.findall(r'id="note-(CH\d+\.\w+)"',static))
    assert anchors and not anchors.intersection(selected)
    for i in anchors:
        note=static.split('id="note-'+i+'"',1)[1].split('</section>',1)[0]
        assert destinations(note) and destinations(note)<=selected,i


def test(path):
    from proof_reader import CUTS, introductions
    reg=Records()
    selected={i for i,n in reg.scope}
    assert len(selected)==26 and len(reg.scope)==39
    raw=Path(path).read_text()
    script,=re.findall(r'<script>(.*?)</script>',raw,re.S)
    assert script.strip()==(ROOT/'Tools/primorial_tensor.js').read_text().strip()
    static=raw.replace('<script>'+script+'</script>','')
    assert not re.search(r'@import\b|url\(\s*[^#]|[\ue000-\ue003]',static,re.I)
    experiment(static)
    from test_foreword import parking
    parking(static)
    contexts(reg,selected,static)
    parser=Static()
    parser.feed(static)
    parser.close()
    assert len(parser.csp)==1 and "default-src 'none'" in parser.csp[0]
    missing=set(parser.refs+parser.targets)-parser.ids
    assert not missing,sorted(missing)
    results=re.findall(r'<article class="pt-result (\w+)" id="([^"]+)">(.*?)</article>',static,re.S)
    assert {i for state,i,body in results}==selected and len(results)==len(selected)
    body={i:v for _,i,v in results}
    tally=Counter()
    for state,i,article in results:
        expected='open' if i=='CH24.CONJ001' else 'conditional' if i=='CH24.THM007' else 'proved'
        assert state==expected and reg.state(i) in prose(article),i
        if state=='open':
            assert 'Restricted proof' in article and 'The conjecture is open.' in article
        if state=='conditional':
            assert 'The premise is a separate question.' in article
        roles(reg,i,article)
        source=reg.section(i,CUTS.get(i))
        tally['expressions']+=arithmetic(article,source,i[:4])
        tally['excerpts']+=check_lean(reg,i,article)
        tally[state]+=1
    assert tally['excerpts']==39
    for i,source in introductions(reg).items():
        block=static.split('id="setup-'+i+'">',1)[1].split('<article ',1)[0]
        tally['intro expressions']+=arithmetic(block,source,i[:4])
        assert 'setup-'+i in destinations(body[i])

    figures={key:block for key,block in re.findall(r'<figure\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</figure>',static,re.S)}
    paths={p for i in selected for p in reg.figures(i)}
    assert len(paths)==parser.images, (len(paths),parser.images)
    for p in paths:
        r=reg.plates[p]
        key='fig-'+r['label']
        fig=figures[key]
        assert image(r) in fig and fig.count('<img ')==1 and '<figcaption' in fig,key
        used=selected.intersection(r['claims'].split())
        assert used==destinations(fig).intersection(selected),key
        for i in used:
            assert key in destinations(body[i]),(i,key)
        tally['plate links']+=len(used)
        tally['shared plates']+=int(len(used)>1)
    assert tally['shared plates']>=1
    foreword=static.split('<article id="foreword"',1)[1].split('</article>',1)[0]
    sources=(ROOT/'Foundations/ASSEMBLY.md').read_text()
    routes=re.findall(r'^\| (fw-[a-z]+) \| (CH[^|]+) \|',sources,re.M)
    assert len(routes)==5
    for section,targets in routes:
        reading=foreword.split('id="'+section+'"',1)[1].split('<h2',1)[0]
        for i in targets.split(', '):
            assert i in destinations(reading) and section in destinations(body[i]),(section,i)
            tally['routes']+=1
    assert tally['routes']==19
    for key,chapter in [('fig-F.1','CH01'),('fig-F.2','CH10')]:
        for i in [i for i in selected if i.startswith(chapter+'.')]:
            assert i in destinations(figures[key]) and key in destinations(body[i]),(key,i)
    print('PASS |',len(parser.ids),'IDs,',len(parser.refs),'links,',parser.images,'chapter plates,',dict(tally))


if __name__=='__main__':
    test(sys.argv[1])
