"""Write a short reading copy with cross-references to the adjacent offline book."""
import argparse
from html import escape
from pathlib import Path
import re
import build

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('book',nargs='?',type=Path,default=build.BUILD/'Primorial_Theory.html')
    args=parser.parse_args()
    book=args.book.read_text()
    chapter=re.search(r'<article class="ax-text" id="exchange".*?</article>',book,re.S)[0]
    chapter=chapter.replace(build.header_links(),'')
    chapter=chapter.replace('<h2>The group of the twin wheel</h2>','<h1>The group of the twin wheel</h1>')
    chapter=chapter.replace('<a href="#atlas">Discrepancy atlas</a> &nbsp; / &nbsp; The group of the twin wheel',
                            '<a href="#census">Primorial Theory</a> &nbsp; / &nbsp; <a href="#atlas">Discrepancy atlas</a>')
    ids=set(re.findall(r'\bid="([^"]+)"',chapter))
    whole=set(re.findall(r'\bid="([^"]+)"',book))
    def route(m):
        assert m[1] in whole,m[1]
        return m[0] if m[1] in ids else f'href="{escape(args.book.name)}#{m[1]}"'
    chapter=re.sub(r'href="#([^"]+)"',route,chapter)
    nav='''<nav aria-label="In this chapter">
<a href="#EXCH.THM001">The group</a><a href="#EXCH.PROP001">The marked interval</a>
<a href="#EXCH.EX001">Try seventeen</a><a href="#EXCH.THM002">One population</a>
<a href="#EXCH.COR001">Forced losses</a><a href="#exchange-open">The open question</a></nav>'''
    css='''*{box-sizing:border-box}
:root{--ink:#172e3e;--teal:#08665d;--line:#c8d4cd;--sans:system-ui,sans-serif;--serif:Georgia,serif}
body{margin:0;background:#fcfbf7;color:var(--ink)} a{color:var(--teal);text-underline-offset:.16em}
h1{font:500 clamp(2.1rem,6vw,3.7rem)/1.1 var(--serif);letter-spacing:-.04em;margin:.4em 0}
body>nav{display:flex;flex-wrap:wrap;justify-content:center;gap:.45rem 1.3rem;font:500 .9rem/1.45 var(--sans);padding:1rem;border-bottom:1px solid var(--line)}
body>nav a{text-decoration:none}a:hover{text-decoration:underline}
#exchange{padding-top:2rem}#exchange h3:target{background:#ffefcf}#exchange figure{break-inside:avoid}
@media print{body>nav,.ax-lean{display:none}#exchange{font-size:11pt}}'''
    page='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The group of the twin wheel · Primorial Theory</title><style>'+(build.HERE/'reader.css').read_text()+css+'</style></head><body>'+nav+'<main>'+chapter+'</main><script>'+(build.HERE/'exchange.js').read_text()+'</script></body></html>'
    build.verify(page.split('<body>',1)[1])
    args.book.with_name('Twin_Wheel.html').write_text(page)

if __name__=='__main__':
    main()
