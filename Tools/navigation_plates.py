"""One numbered illustration per entry of the offline navigation atlas.

Run python3 -B Tools/navigation_plates.py to audit every embedded SVG.
The register supplies the alternative text. Each intrinsic size comes from
the viewBox, including the three source drawings without width and height.
"""
from base64 import b64decode, b64encode
import csv
from html import escape
from html.parser import HTMLParser
import re
import xml.etree.ElementTree as ET
from corpus import ROOT, NS, require, sha


# Reviewed static SVG vocabulary. No CSS, external resources or event attributes.
ELEMENTS = set('svg g title desc text rect line circle polygon polyline path'.split())
ATTRS = set(('viewBox width height role aria-labelledby aria-label font-family id '
             'x y x1 y1 x2 y2 fill rx font-size font-weight text-anchor letter-spacing '
             'stroke stroke-width cx cy r stroke-dasharray points d stroke-linejoin '
             'stroke-linecap transform').split())
URI = 'data:image/svg+xml;base64,'


def image(row):
    """Return one self-contained img for an edition-evidence figure or supplement."""
    label = row['label']
    path = row['path']
    require(row['kind'] in {'figure', 'supplement'} and re.fullmatch(r'\d+\.\d+[a-z]?',label),
            'Unexpected illustration '+path)
    require((path.startswith('Figures/Original/') or path=='Tools/Graft/fork.svg')
            and '..' not in path.split('/') and path.endswith('.svg'), 'Unexpected SVG path '+path)
    src = (ROOT/path).read_bytes()
    require(sha(src)==row['sha256'], 'Stale illustration '+path)
    require(b'<!' not in src and b'<?' not in src, 'Unexpected SVG declaration '+path)
    root = ET.fromstring(src)
    require(root.tag=='{'+NS+'}svg' and root.get('role')=='img', 'Unexpected SVG root '+path)
    prefix = 'plate-'+label.replace('.','-')+'-'
    ids = {}
    for node in root.iter():
        kind = node.tag.removeprefix('{'+NS+'}')
        require(node.tag=='{'+NS+'}'+kind and kind in ELEMENTS and set(node.attrib)<=ATTRS,
                'Unreviewed SVG content '+path)
        require(not any(re.search(r'url\s*\(|\\|@import', value, re.I) for value in node.attrib.values()),
                'Unexpected SVG resource '+path)
        # Restore the common default namespace locally without affecting other renderers.
        node.tag = kind
        if 'id' in node.attrib:
            old = node.get('id')
            require(old not in ids and re.fullmatch(r'[\w.-]+',old), 'Invalid SVG ID '+path)
            ids[old] = prefix+old
            node.set('id',ids[old])
    root.set('xmlns', NS)
    for node in root.iter():
        if 'aria-labelledby' in node.attrib:
            refs = node.get('aria-labelledby').split()
            require(refs and set(refs)<=ids.keys(), 'Unresolved SVG label '+path)
            node.set('aria-labelledby',' '.join(ids[k] for k in refs))
    labels = []
    for kind, field in (('title','title'),('desc','description')):
        part = root.find(kind)
        require(part is not None and ' '.join(''.join(part.itertext()).split())==row[field],
                'Unexpected '+kind+' '+path)
        # The two hand-drawn Chapter 8 examples originally used aria-label alone.
        if not ids:
            part.set('id',prefix+kind)
        labels.append(part.get('id'))
    if not ids:
        require(root.attrib.pop('aria-label',None)==row['title'], 'Mismatched SVG title '+path)
        root.set('aria-labelledby',' '.join(labels))
    require(root.get('aria-labelledby','').split()==labels, 'Check label order '+path)
    x,y,w,h = root.get('viewBox','').split()
    require(x==y=='0' and int(w)>0 and int(h)>0 and root.get('width',w)==w and
            root.get('height',h)==h, 'Unmatched intrinsic size '+path)
    alt = row['alt']
    require(alt.strip() and not re.search(r'[\x00-\x1f$\\^_\x60]|\]\(',alt),
            'Unrendered alternative text '+path)
    uri = URI+b64encode(ET.tostring(root, encoding='utf-8')).decode('ascii')
    return (f'<img src="{uri}" width="{w}" height="{h}" alt="{escape(alt)}" '
            'loading="lazy" decoding="async">')


def check():
    """Independently decode the output and compare the drawing with its source."""
    class Parse(HTMLParser):
        def handle_starttag(self, tag, attrs):
            require(tag=='img' and not hasattr(self,'attributes'), 'Expected one image')
            self.attributes = dict(attrs)

    checked, ids = set(), set()
    total = 0
    with (ROOT/'Ledger/edition-evidence.tsv').open(encoding='utf-8',newline='') as fp:
        for row in csv.DictReader(fp,delimiter='\t'):
            if row['kind'] not in {'figure','supplement'}:
                continue
            key = row['label']
            require(key not in checked, 'Duplicate label '+key)
            checked.add(key)
            markup = image(row)
            parser = Parse()
            parser.feed(markup)
            parser.close()
            attrs = parser.attributes
            require(attrs['src'].startswith(URI) and attrs['alt']==row['alt'] and
                    attrs['loading']=='lazy' and attrs['decoding']=='async', key+' image metadata')
            svg = ET.fromstring(b64decode(attrs['src'][len(URI):],validate=True))
            require(svg.get('viewBox').split()[2:]==[attrs['width'],attrs['height']],key+' dimensions')
            local = [node.get('id') for node in svg.iter() if 'id' in node.attrib]
            require(len(set(local))==len(local) and not ids.intersection(local),key+' duplicate IDs')
            ids.update(local)
            require(set(svg.get('aria-labelledby').split())==set(local),key+' labels')
            source = ET.parse(ROOT/row['path']).getroot()
            for node in (svg,source):
                for part in node.iter():
                    for field in ('id','aria-label','aria-labelledby'):
                        part.attrib.pop(field,None)
            require(ET.tostring(svg)==ET.tostring(source),key+' drawing changed')
            total += len(markup.encode('utf-8'))
    print(len(checked),'SVGs,',len(ids),'isolated IDs,',total,'HTML bytes')


if __name__=='__main__':
    check()
