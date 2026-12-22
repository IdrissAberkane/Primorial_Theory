"""Make a compact offline FINOGA reader from the verified edition beside it."""
import argparse
from html import escape
from pathlib import Path
import re
import build


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('book', type=Path, nargs='?', default=build.BUILD/'Primorial_Theory.html')
    args = parser.parse_args()
    book = args.book.read_text()
    label,metadata = build.edition_stamp(book)
    contents = []
    for key in ('census', 'finoga', 'pivots', 'giants', 'transport', 'wide', 'precision'):
        article = re.search(r'<article class="ax-text" id="'+key+r'".*?</article>',book,re.S)[0]
        contents.append(article.replace(build.header_links(), ''))
    chapters = '\n'.join(contents)
    ids = set(re.findall(r'\bid="([^"]+)"',chapters))
    whole = set(re.findall(r'\bid="([^"]+)"',book))
    # Keep every chart advertised by these chapters in the compact reader.
    rows = [r for r in build.lines()[0] if ids.intersection(r['references'].split())
            or 'href="#chart-'+r['key']+'"' in chapters]
    atlas = build.index(rows)
    atlas = atlas.replace('e.g. Collatz, deficit, Q14','e.g. mirror, menu, charge')
    for part in build.EXPERIMENTS:
        if not any(r['part']==part for r in rows):
            atlas = re.sub(r'<a href="#ax-'+part+'">.*?</a>', '', atlas)
            atlas = re.sub(r'<section class="ax-set" id="ax-'+part+r'">.*?</section>', '', atlas, flags=re.S)
    chapters += '\n'+atlas
    ids.update(re.findall(r'\bid="([^"]+)"',atlas))

    def route(m):
        assert m[1] in whole,m[1]
        return m[0] if m[1] in ids else f'href="{escape(args.book.name)}#{m[1]}"'
    chapters = re.sub(r'href="#([^"]+)"',route,chapters)
    nav = '''<nav aria-label="Read the argument"><a href="#census">The question</a>
<a href="#finoga">Two mirrors</a><a href="#pivots">After each strike</a><a href="#giants">The Giants</a>
<a href="#transport">Signed mixtures</a><a href="#FTR.PROP002">Joint bound</a>
<a href="#wide">Chosen weights</a><a href="#precision">Equal weights</a><a href="#atlas">Charts</a></nav>'''
    header = f'''<header class="fg-front"><div class="fg-stamp">Primorial Theory &nbsp; / &nbsp; Idriss J. Aberkane · {label}</div>
<h1>FINOGA</h1><p>De Finetti, Noether and Galois</p>
<div class="fg-lead">A complete wheel has perfect balance. How much survives in the window we actually see?</div></header>'''
    css = '''*{box-sizing:border-box}
:root{--ink:#172e3e;--teal:#08665d;--line:#c8d4cd;--rose:#973d28;--sans:system-ui,sans-serif;--serif:Georgia,serif}
body{margin:0;background:#fcfbf7;color:var(--ink)} a{color:var(--teal);text-underline-offset:.16em}
body>nav{display:flex;flex-wrap:wrap;justify-content:center;gap:.45rem 1.4rem;font:600 .93rem/1.45 var(--sans);padding:.95rem;background:#edf3eb;border-bottom:1px solid var(--line)}
body>nav a{text-decoration:none}a:hover{text-decoration:underline}
.fg-front{max-width:825px;width:92%;margin:auto;padding:2.4rem 0 1.6rem}
.fg-stamp{color:var(--teal);font:650 .83rem/1.5 var(--sans);letter-spacing:.085em;text-transform:uppercase}
.fg-front h1{font:500 clamp(3.35rem,12vw,6.6rem)/1.07 var(--serif);letter-spacing:-.043em;margin:.1em 0}
.fg-front p{margin:0;color:var(--teal);font:italic 500 clamp(1.25rem,3.8vw,2.1rem)/1.2 var(--serif)}
.fg-lead{margin-top:1.35rem;font:1.1rem/1.5 var(--sans);max-width:36em}
#census{padding-top:2.25rem}.ax-text h3:target{background:#ffefcf}.ax-text figure{break-inside:avoid}
.fg-end{font:1rem/1.5 var(--sans);padding:1.5em;text-align:center}
@media print{body>nav,.ax-lean,.fg-end,#ax-filter{display:none}.ax-text{font-size:11pt}}'''
    js = '\n'.join((build.HERE/f).read_text() for f in ('lab.js','finoga.js'))
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
{metadata}
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:">
<title>FINOGA · Primorial Theory · {label}</title><style>'''+(build.HERE/'reader.css').read_text()+css+'</style></head><body>'
    page += header+nav+'<main>'+chapters+'</main>'
    page += '<footer class="fg-end"><a href="#census">Back to the opening</a> · <a href="'+escape(args.book.name)+'#contents">Complete book</a></footer>'
    page += '<script>'+js+'</script></body></html>'
    build.verify(page.split('<body>',1)[1])
    args.book.with_name('FINOGA.html').write_text(page)


if __name__ == '__main__':
    main()
