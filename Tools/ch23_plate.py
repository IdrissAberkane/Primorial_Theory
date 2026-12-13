"""Shared layout and deterministic SVG comparison for Chapter 23."""
from html import escape
import sys
import xml.etree.ElementTree as ET
import ch04_geometry as g
from ch04_geometry import ROOT, paper, teal, grey, navy, rect, text, line, require

files = {}


def head(index, title, sub, desc):
    global number
    number = index
    key = f'pt23-{number}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK VIII', 13, teal, 700, sp=1.6)
    text(960, 34, f'CHAPTER 23      ·      FIG. 23.{index}', 13, grey, 600, 'end', 1)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    g.s.extend(['</g>', '</svg>'])
    val = '\n'.join(g.s)+'\n'
    doc=ET.fromstring(val)
    for node in doc.iter():
        for k in ("x", "y", "cx", "cy", "x1", "x2", "y1", "y2", "width", "height"):
            if k in node.attrib:
                float(node.attrib[k])
    files[f'CH23-{number:02}.svg'] = val


def verify():
    for name, val in files.items():
        path=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val,encoding='utf-8')
        require(path.read_text(encoding='utf-8')==val)


def cells(x,y,span,values,colors=None,height=44):
    """Equal widths, centred values, optional colour pairs for each entry."""
    from ch04_geometry import center, mint
    w=span/len(values)
    for i,v in enumerate(values):
        fg,bg=colors[i] if colors else (teal,mint)
        cx=x+(i+.5)*w
        rect(round(cx-w/2)+3,y,round(w)-6,height,bg,6)
        center(round(cx),y+height/2+7,v,21,fg,650)
