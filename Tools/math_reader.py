"""Build the offline mathematics reading copy from the foreword and six chapters."""
import argparse
import csv
from html import escape
import json
from pathlib import Path
import re

from edition_register import edition_stamp
from corpus import ROOT, require, sha
from edition_math import MATH, TAG, RATIO, prepare
from foreword_reader import fragment
from navigation_plates import image
from math_breaks import reflow, join_suffix

TOOLS = ROOT/'Tools'
# Coordinates refer to the current edition. Verify the owner of every borrowed
# display, the opening text of each selection, and the figure registration.
READINGS = {
 'CH01': ('Which integer fits all three clues?',
    'In the foreword each column represents one integer. Here we turn the table on its side. A row now holds all the readings of that integer.',
    [('CH01.LEM001',71,97,'**Definitions.'),('',103,109,'**Worked example.')]),
 'CH08': ('How many ways can we spend a fixed wait?',
    'Imagine a clock that may tick any number of times before each prescribed move. For a fixed total, the order of the waits matters. In the example the clock sends a number to four times itself minus one. The move A multiplies by two thirds and requires an integral result.',
    [('CH08.LEM004',571,605,'**Statement.'),('',237,239,'![')]),
 'CH11': ('When do the rows become identical?',
    'Use the odd integers here. V sends an input to four times itself plus one. For A, double the input and subtract one. For C, quadruple it and subtract one. In either case divide by three, keeping only integral outputs. The letter X stands for either A or C.',
    [('CH11.PROP009',1641,1686,'**Statement.')]),
 'CH19': ('How many complete packets can we take?',
    'Put each arrival in the cell determined by its binary and ternary readings. To fill a packet, take one distinct integer from every cell. The smallest pile decides how many packets we can fill.',
    [('',1000,1002,'One prescribed'),('CH19.LEM006',1008,1033,'**Statement.'),
     ('CH19.THM006',1056,1093,'**Statement.')]),
 'CH23': ('When does the third answer matter?',
    'Hide one row and keep it fixed. Each draw samples a fresh column. The price of a yes is the fraction of that row giving yes. The two models differ in how often each hidden price occurs. Can two models agree on every pair and still disagree on triples?',
    [('CH23.LEM009',1839,1859,'**How many')]),
 'CH27': ('Can a perfect score leave us undecided?',
    'The last reading returns to the first. Every finite prescription of residues at different primes admits an integer. When the test concerns an infinite address, that same fact can keep a decision out of reach.',
    [('',2569,2589,'Is the integer'),('CH27.LEM008',2595,2601,'**Statement.'),
     ('CH27.COR011',2780,2788,'**Statement.'),('CH27.LEM009',2908,2927,'**Statement.'),
     ('CH27.PROP009',2975,2998,'**Statement.')])
}
# These are short editorial introductions, not additional numbered claims.
CLARIFY = {
 'CH19.LEM006':'A leaf is a terminal segment read backwards until its binary cost first reaches the chosen depth. A costs one bit, C and V two each. A trit is a base-three digit.',
 'CH27.COR011':'Read one more prime at each round. The score at a given stage is the conditional fraction of the current cell that passes the test.',
 'CH27.PROP009':'Here the modulus at each stage is the product of the odd primes already read. A bar over a set denotes its closure.'
}


def data():
    manifest = json.loads((ROOT/'Ledger/edition-manifest.json').read_text())
    chapters = {}
    for entry in manifest['chapters']:
        ident = entry['id']
        if ident not in READINGS:
            continue
        source = (ROOT/entry['path']).read_text()
        body = source.split('## Manuscript\n',1)[1]
        require(sha(body.encode())==entry['sha256'],ident+' needs a refreshed manifest')
        chapters[ident] = source.splitlines()
    def rows(name):
        with (ROOT/'Ledger'/name).open() as f:
            yield from csv.DictReader(f,delimiter='\t')
    nav = {r['id']:r for r in rows('navigation.tsv')}
    plates = {r['path']:r for r in rows('edition-evidence.tsv') if r['kind']=='figure'}
    return chapters,nav,plates


def selection(ident,lines,nav):
    parts = []
    for owner,start,end,opening in READINGS[ident][2]:
        source = '\n'.join(lines[start-1:end])
        require(source.startswith(opening) and not lines[start-2].strip() and not lines[end].strip(),
                f'Review cut {ident} {start}–{end}')
        require('**Inputs.' not in source and chr(96)*3 not in source,ident+' unexpected editorial matter')
        if owner:
            require(nav[owner]['chapter']==ident and int(nav[owner]['line'])<start,owner+' location')
        for tag in TAG.findall(source):
            row = nav[ident+'-eq-'+tag]
            require(start<=int(row['line'])<=end and (not owner or row['owner']==owner),row['id'])
        parts.append((owner,source))
    return parts


def typeset(ident,parts,plates,nav):
    source = '\n\n'.join(text for _,text in parts)
    math = prepare(ident,source)
    reflow(ident,math)
    tags = set(TAG.findall(source))
    rendered, tokens = [], []
    def protect(m):
        tokens.append(m)
        return '\ue000'+str(len(tokens)-1)+'\ue001'
    slot = r'\ue000(\d+)\ue001'
    def inline(text):
        # Protect all TeX, including Markdown punctuation, before parsing emphasis
        # and table cells. Keep the punctuation surrounding inline expressions.
        text = re.sub(r'\[([^\]]+)\]\(\.\./[^)]+\)',r'\1',text)
        text = escape(' '.join(text.splitlines()),quote=False)
        text = re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',text)
        text = re.sub(r'\*([^*]+)\*',r'<em>\1</em>',text)
        def local(m):
            return f'<a href="#{ident}-eq-{m[1]}">{m[0]}</a>' if m[1] in tags else m[0]
        text = re.sub(r'(?<![\w])\((\d+[a-z]?)\)',local,text)
        def value(m):
            expr = tokens[int(m[1])]
            require(expr[2] is not None,ident+' display in paragraph')
            s = math[expr[0]]
            if expr[2]==RATIO:
                s = '<span id="CH19-ratio">'+s+'</span>'
            return s
        html = re.sub(slot,value,text)
        if 'id="CH19-ratio"' in html:
            html = html.replace('</math></span>.','</math>.</span>')
        return join_suffix(html)

    def display(m):
        node = math[m[0]]
        label = TAG.search(m[1])
        attr,number,desc = '','','Displayed formula'
        if label:
            key = ident+'-eq-'+label[1]
            attr = ' id="'+key+'"'
            desc = 'Chapter '+str(int(ident[2:]))+', equation '+label[1]
            number = f'<a class="pt-number" href="#{key}" aria-label="{desc}">({label[1]})</a>'
        style = 'pt-eq' + (' pt-key' if r'\boxed' in m[1] else '')
        return (f'<div class="{style}"{attr}><div class="pt-scroll" tabindex="0" role="group" '
                f'aria-label="{desc}">{node}</div>{number}</div>')

    for owner,text in parts:
        if owner:
            rendered.append(f'<h3 id="{owner}">{escape(nav[owner]["label"])}</h3>')
            if owner in CLARIFY:
                rendered.append('<p class="pt-note">'+escape(CLARIFY[owner])+'</p>')
        safe = MATH.sub(protect,text)
        blocks = re.split(r'\n{2,}',safe)
        while blocks:
            b = blocks.pop(0)
            if b.startswith('!['):
                path = re.fullmatch(r'!\[.*?\]\(\.\./(.*?\.svg)\)',b)[1]
                row = plates[path]
                caption = blocks.pop(0)
                require(caption==row['caption'],path+' caption changed')
                rendered.append(f'<figure id="fig-{row["label"]}">'
                                f'<input class="pt-zoom" type="checkbox" id="zoom-{row["label"]}" '
                                f'aria-label="Enlarge figure {row["label"]}">'
                                f'<label for="zoom-{row["label"]}">Enlarge figure</label>'
                                f'<div class="pt-drawing" tabindex="0" '
                                f'role="group" aria-label="Figure {row["label"]}">{image(row)}</div>'
                                f'<figcaption>{inline(caption)}</figcaption></figure>')
            elif b.startswith('| '):
                rows = b.splitlines()
                require(rows[1]=='|---|---|','Unexpected table format')
                def line(s,tag):
                    cells = s.strip('|').split('|')
                    require(len(cells)==2,'Cell boundary')
                    attr = ' scope="col"' if tag=='th' else ''
                    return '<tr>'+''.join(f'<{tag}{attr}>{inline(v.strip())}</{tag}>' for v in cells)+'</tr>'
                rendered.append('<table><thead>'+line(rows[0],'th')+'</thead><tbody>'+
                                ''.join(line(s,'td') for s in rows[2:])+'</tbody></table>')
            else:
                pending = []
                def flush():
                    if pending:
                        rendered.append('<p>'+inline('\n'.join(pending))+'</p>')
                        pending.clear()
                for ln in b.splitlines():
                    marker = re.fullmatch(slot,ln.strip())
                    if marker and tokens[int(marker[1])][1] is not None:
                        flush()
                        rendered.append(display(tokens[int(marker[1])]))
                    else:
                        pending.append(ln)
                flush()
    html = '\n'.join(rendered)
    require('\ue000' not in html and html.count('<math ')==len(tokens),ident+' missing math')
    return html


def strip(split=False):
    """The matching residues narrow thirty integers to fifteen, then five, then one."""
    width,height = (530,344) if split else (1010,166)
    variant = 'pt-pair' if split else 'pt-line'
    out=[f'<svg class="{variant}" xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
         f'viewBox="0 0 {width} {height}" role="img" aria-label="From zero to twenty-nine, '
         'only twenty-three has residues one, two, three at primes two, three, five.">',
         '<title>The address of twenty-three</title>']
    def text(x,y,s,fill,size=15):
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{fill}" '
                   f'font-family="Menlo,monospace" font-size="{size}">{s}</text>')
    for start in ([0,15] if split else [0]):
        out.append(f'<g transform="translate(0 {178 if start else 0})">')
        limit = start+(15 if split else 30)
        if start<=23<limit:
            out.append(f'<rect x="{39+32*(23-start)}" y="2" width="34" height="160" fill="#192f41" rx="5"/>')
        text(24,24,'n','#172c3c')
        for n in range(start,limit):
            x = 56+32*(n-start)
            text(x,24,n,'#ffffff' if n==23 else '#415361',15)
        for j,(q,target,colour) in enumerate(((2,1,'#006c69'),(3,2,'#ac245f'),(5,3,'#905e1d'))):
            y = 52+40*j
            text(24,y+6,q,colour,18)
            for n in range(start,limit):
                x = 56+32*(n-start)
                r = n%q
                if r==target:
                    out.append(f'<circle cx="{x}" cy="{y}" r="14" fill="{colour}" '
                               f'stroke="{"white" if n==23 else colour}" stroke-width="1"/>')
                text(x,y+5,r,'white' if r==target else '#586773',16)
        out.append('</g>')
    return ''.join(out)+'</svg>'


def reader():
    chapters,nav,plates = data()
    links,sections = [],[]
    for i,(ident,(title,note,_)) in enumerate(READINGS.items()):
        no = int(ident[2:])
        links.append(f'<a href="#{ident}"><span>{no:02d}</span>{escape(title)}</a>')
        passages = typeset(ident,selection(ident,chapters[ident],nav),plates,nav)
        sections.append(f'''<section class="pt-reading" id="{ident}">
<div class="pt-byline"><span>Chapter {no}</span> <a href="#contents">Contents ↑</a></div>
<h2>{escape(title)}</h2><p class="pt-lead">{escape(note)}</p>
{passages}</section>''')
    css = '\n'.join((TOOLS/name).read_text() for name in ('foreword.css','math_reader.css'))
    js = (TOOLS/'primorial_tensor.js').read_text()
    version,stamp,iso=edition_stamp()
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="version" content="{version}">
<meta name="date" content="{iso}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · {version} · Six readings in arithmetic</title><style>{css}</style></head>
<body><main id="contents">
<div class="fw-mast"><strong>Primorial Theory</strong><span>{version} · Selected readings</span></div>
<header class="pt-cover"><p>One integer leaves a clue at every prime.</p>
<h1>How much does a digit tell us?</h1>
<figure><div class="pt-drawing" tabindex="0" role="group" aria-label="Residues of zero through twenty-nine">{strip()}{strip(True)}</div>
<figcaption>In this block, fifteen integers end in 1 in base 2. Five of those end in 2 in base 3. Only <strong>23</strong> also ends in 3 in base 5.</figcaption></figure>
</header>
<nav class="pt-links" aria-label="Selected readings"><a href="#foreword"><span>Foreword</span>Before Euclid added one</a>
<div>{''.join(links)}</div></nav>
{fragment()}
<div class="pt-turn"><a href="#contents">Contents ↑</a><a href="#CH01">Chapter 1 ↓</a></div>
{''.join(sections)}
<footer class="fw-mast"><span>Primorial Theory · {version} · {stamp}</span><a href="#contents">Contents ↑</a></footer>
</main><script>{js}</script></body></html>
'''


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    target=parser.parse_args().output.resolve()
    require(not target.is_relative_to(ROOT),'Build outside the source tree')
    body = reader()
    target.write_text(body,encoding='utf-8')
    print(target,len(body.encode()),sha(body.encode()))
    print(body.count('<math '),'math nodes,',body.count('<img '),'chapter figures')
