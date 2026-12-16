"""Semantic checks on visible MathML, independent of the TeX converter."""
import xml.etree.ElementTree as ET


def check(ch, label, xml_text, *, historical=False):
    key = ch, label
    root = ET.fromstring(xml_text)
    ns = '{http://www.w3.org/1998/Math/MathML}'
    for node in root.iter():
        assert node.tag.startswith(ns), key
        node.tag = node.tag[len(ns):]
    assert root.tag == 'math' and root.get('display') == ('inline' if ch == 'CH19' else 'block'), key
    assert len(root) == 1 and root[0].tag == 'semantics' and len(root[0]) == 2, key
    body, annotation = root[0]
    assert annotation.tag == 'annotation' and annotation.get('encoding') == 'application/x-tex', key
    source = annotation.text
    if key == ('CH19', 'ratio'):
        assert source == ' (g+c+1)(t-c)/((g+2c-t+1)(g+2c-t+2))', key
    else:
        assert source.count(r'\tag{') == 1 and r'\tag{' + label + '}' in source, key
    assert body.find('.//merror') is None, key

    def glyphs(e):
        return ''.join(''.join(e.itertext()).split())

    def parts(tag):
        return [tuple(map(glyphs, e)) for e in body.iter(tag)]

    def one(tag):
        found = list(body.iter(tag))
        assert len(found) == 1, (key, tag)
        return found[0]

    text = glyphs(body)
    if key == ('CH08', '25'):
        assert len(parts('munder')) == 2, key
        outer, inner = body.iter('munder')
        assert [e.tag for e in outer] == ['mo', 'mtable'] and outer[0].text == '∑', key
        assert len(outer[1].findall('mtr')) == 2, key
        first, second = outer[1].findall('mtr')
        assert glyphs(first) == '𝐭∈𝒞b' and second.find('.//munder') is inner, key
        assert tuple(map(glyphs, inner)) == ('∑', 'i') and text.count('∑') == 2, key
        assert ('t', 'i') in parts('msub') and text.startswith('Cb(Ph+r)='), key
        if historical:
            assert r'\\[\sum_i t_i]_P=r' in source and glyphs(second) == '[∑iti]P=r', key
            assert ('[∑iti]', 'P') in parts('msub'), key
        else:
            assert r'\sum_i t_i\equiv r\pmod{P}' in source and glyphs(second) == '∑iti≡r(modP)', key
        assert parts('mfrac') == [('h+m−1−w', 'm−1')] and one('mfrac').get('linethickness') == '0', key
        assert text.endswith('(h+m−1−wm−1).'), key
    elif key == ('CH11', '66a'):
        assert one('menclose').get('notation') == 'box' and text == 'Mq𝟏=2𝟏,Mqrf=(∑x∈Drf(x))𝟏,|Dr|=2r.', key
        assert parts('msubsup') == [('M','q','r')] and parts('msup') == [('2','r')], key
        assert parts('munder') == [('∑','x∈Dr')] and parts('msub') == [('M','q'),('D','r'),('D','r')], key
    elif key == ('CH11', '67a'):
        assert parts('mfrac') == [('3y+1','2'),('3y+1','4')], key
        for frac in body.iter('mfrac'):
            assert frac.get('linethickness') != '0', key
            frac.clear()
            frac.text = '□'
        assert parts('msub') == [('M','q')] and glyphs(body) == '(Mqf)(y)=f(□)+f(□).', key
    elif key == ('CH23', '66a'):
        assert one('menclose').get('notation') == 'box' and text == '∥Pn−Qn∥TV=2n−1|∫tnd(μ−ν)(t)|≤21−n.', key
        assert parts('msub') == [('P','n'),('Q','n'),('∥','TV')], key
        assert parts('msup') == [('2','n−1'),('t','n'),('2','1−n')], key
    elif key == ('CH19', 'ratio'):
        assert len(one('mfrac')) == 2, key
        num, den = one('mfrac')
        assert tuple(map(glyphs,num)) == ('(g+c+1)', '(t−c)'), key
        assert tuple(map(glyphs,den)) == ('(g+2c−t+1)', '(g+2c−t+2)'), key
        assert one('mfrac').get('linethickness') != '0' and text == glyphs(num)+glyphs(den), key
    else:
        raise ValueError(f'No structural fixture for {key}')
