"""Reviewed line breaks in long pilot displays. Preserve a single annotation.

The right hand side of a break rule may change alignment or spacing only.
Compare every MathML token, script, fraction and enclosure after reflow.
"""
from html import escape
import re
import xml.etree.ElementTree as ET

from corpus import require
from edition_math import MATH, TAG, check_math, original
from physical_mirror_reader import NS, convert_math


def lines(ident,raw):
    key = TAG.findall(raw)
    label = key[0] if key else ''
    t = TAG.sub('',raw).strip()
    if ident=='Foreword' and t.startswith('T(n,q,j)='):
        t = t.replace(r'\qquad',r'\\')
    elif ident=='Foreword' and t.startswith(r'\mathcal N_Q'):
        t = t.replace(r'=\sum',r'\\{}=\sum')
    elif (ident,label)==('CH01','') and t.startswith(r'\widehat{\mathbb Z}'):
        t = t.replace(r'\qquad',r'\\')
    elif (ident,label)==('CH01','') and t.startswith(r'N_a=\sum_'):
        t = t.replace(r'\quad'+'\n p_a=',r'\\ p_a=')
    elif (ident,label)==('CH23','66'):
        t = t.replace(r'\qquad',r'\\').replace(r'\quad\text',r'\\ \text')
    elif ident=='CH24' and label in {'2a','51','65'}:
        t = t[7:-1].strip().removeprefix(r'\quad').removesuffix(r'\quad').strip()
        if label=='2a':
            t = t.replace(r'\le n^r',r'\\ \le n^r')
        else:
            t = t.replace(r'\qquad',r'\\')
        return r'\boxed{\begin{gathered}'+t+r'\end{gathered}}'
    elif ident=='CH24' and label in {'4','6','49','50','52'}:
        t = t.replace(r'\qquad',r'\\')
    elif ident=='CH25' and label in {'18','23'}:
        t = re.sub(r'\\q(?:uad|quad)\s+(?=P\(z\)|C_b\()',lambda _:r'\\ ',t)
    elif (ident,label)==('CH25','19'):
        return t.replace(r',\qquad',r',\\ &')
    elif (ident,label)==('CH08','') and t.startswith(r'r=[\textstyle'):
        t = t.replace(r'\qquad',r'\\')
    elif (ident,label)==('CH11','66a'):
        t = t.replace(r'\mathbf1',r'\;\mathbf1')
        t = t.replace(r'\qquad',r'\\')
        return r'\boxed{\begin{gathered}'+t[7:-1]+r'\end{gathered}}'
    elif (ident,label)==('CH19','41'):
        t = re.sub(r'\\qquad\s+(?=[ve]=)',lambda _:r'\\ ',t)
    elif (ident,label)==('CH19','42'):
        t = t.replace(r'\quad\text',r'\\ \text')
    elif (ident,label)==('CH23','66a'):
        return t.replace(r'\quad','')
    elif (ident,label) in [('CH27','135'),('CH27','150')]:
        t = t.replace(r'\qquad',r'\\')
    elif (ident,label)==('CH27','136'):
        t = t.replace('=2^',r'\\{}=2^')
        return r'\boxed{\begin{gathered}'+t[7:-1]+r'\end{gathered}}'
    elif (ident,label)==('CH27','151'):
        t = t.removeprefix(r'\begin{aligned}').removesuffix(r'\end{aligned}').replace('&','')
        t = t.replace(r'\qquad',r'\\')
    elif (ident,label)==('CH27','152'):
        t = t.replace(r'\longrightarrow',r'\\ \longrightarrow')
    else:
        return None
    return r'\begin{gathered}'+t+r'\end{gathered}'


def signature(xml):
    # Discard only row/column/spacing wrappers, then freeze the mathematics
    # beneath them. This distinguishes a superscript from a subscript or limit.
    def visit(e):
        kind = e.tag.removeprefix(NS)
        if kind in {'annotation','mspace'}:
            return []
        contents = [part for child in e for part in visit(child)]
        if kind in {'mrow','mtable','mtr','mtd','math','semantics'}:
            return contents
        if kind=='mi' and not e.text and not contents:
            return []
        attrs = tuple((k,v) for k,v in sorted(e.attrib.items()) if k not in ('lspace','rspace'))
        return [(kind,attrs,e.text or '',contents)]
    return visit(ET.fromstring(xml))


def reflow(ident,table):
    adapted = {}
    for token in table:
        if token.startswith('$$'):
            t = lines(ident,original(MATH.fullmatch(token)))
            if t:
                adapted[token] = '$$'+t+'$$'
    if not adapted:
        return
    formatted,count = convert_math('\n'.join(adapted.values()))
    require(count==len(adapted),ident+' display reflow count')
    for token,temp in adapted.items():
        new = re.search(r'<math\b.*?</math>',formatted[temp],re.S)[0]
        m = MATH.fullmatch(token)
        xml = re.sub(r'(<annotation encoding="application/x-tex">).*?(</annotation>)',
                     lambda q:q[1]+escape(original(m),quote=False)+q[2],new,flags=re.S)
        check_math(ident,m,xml)
        require(signature(xml)==signature(table[token]),ident+' changed mathematical structure '+original(m))
        table[token] = xml


def join_suffix(text):
    """Keep punctuation and ordinal suffixes attached to the preceding inline math."""
    return re.sub(r'(<math display="inline"[^>]*>(?:(?!</math>).)*</math>)(th\b|st\b|nd\b|[.,?!])',
                  r'<span class="pt-joined">\1\2</span>',text,flags=re.S)
