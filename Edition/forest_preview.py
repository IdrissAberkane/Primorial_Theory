"""Write the offline Mersenne Forest chapter alongside the complete reader."""
import build
from formulas import Formulas

formulas=Formulas('', standalone='Forest')
book=build.chapter('Forest',{},formulas).replace(build.header_links(),'')
formulas.verify()
book=book.replace('href="#CH23.', 'href="Primorial_Theory.html#CH23.')
book=book.replace('href="#CH05.', 'href="Primorial_Theory.html#CH05.')
book=book.replace('href="#chart-', 'href="Primorial_Theory.html#chart-')
book=book.replace('<a href="#atlas">Discrepancy atlas</a> &nbsp; / &nbsp; Mersenne Forest','<a href="Primorial_Theory.html#forest">Primorial Theory</a> &nbsp; / &nbsp; Book IX')
book=book.replace('<h2>The Mersenne Forest</h2>','<h1>The Mersenne Forest</h1>')
nav='''<nav class="mini" aria-label="Chapter navigation"><a href="#forest">Chapter</a><a href="#forest-adapter">Primorial adapter</a><a href="#MF.THM003">Valuations</a><a href="#MF.THM006">Unit test</a><a href="#forest-exchange">Two reports</a><a href="#MF.EX003">Divisor loss</a><a href="#MF.LEM004">Allocation</a><a href="#forest-lab">Grow the forest</a><a href="#forest-lattice">Divisors</a><a href="#forest-spectrum">CRT lab</a><a href="#MF.THM018">Optimal weights</a><a href="#MF.THM019">Mixed lengths</a><a href="#MF.THM022">Exceptions</a><a href="#MF.THM024">Length diversity</a><a href="#MF.COR010">Moment bound</a><a href="#forest-charts">Blowout chart</a></nav>'''
css='''*{box-sizing:border-box} :root{--ink:#163442;--teal:#08665d;--rose:#98412d;--line:#c6d6d3;--serif:Georgia,serif;--sans:system-ui,sans-serif}
html{scroll-padding-top:9rem}body{margin:0;background:#fffef9;color:var(--ink)} a{color:var(--teal);text-underline-offset:.18em}
h1{font:500 clamp(2.5rem,5.7vw,4.35rem)/1.08 var(--serif);letter-spacing:-.043em;margin:.3em 0 .45em}
.mini{position:sticky;z-index:5;top:0;display:flex;align-items:center;justify-content:center;gap:.45rem 1.55rem;flex-wrap:wrap;background:#173846;padding:1rem;font:600 clamp(.78rem,1.3vw,.96rem) var(--sans)}
.mini a{color:#f7fcfa;text-decoration:none}.mini a:last-child{color:#a8e1ce}.mini a:hover{text-decoration:underline}
.ax-text :is(h3,h4){line-height:1.28}.ax-text h4{border-top:1px solid var(--line);padding-top:1em}
.ax-text details{margin-top:2rem}.ax-text>p:first-of-type{font-size:1.12em}
.ax-text math{font-size:1.055em}.ax-text math[display="block"]{padding-block:.8rem}
.ax-text :is(h3,h4):target{background:#ffefcf}.ax-text img{border-radius:8px}
.ax-tbl thead th{padding:.75rem}.ax-tbl tr:nth-child(even){background:#f3f6f1}.ax-tbl table td{overflow-wrap:anywhere}
#forest-charts+.ax-tbl table,#forest-charts~.ax-tbl table{min-width:50rem}
@media(min-width:1100px){#forest-charts~.ax-tbl{width:1070px;max-width:none;position:relative;left:50%;transform:translateX(-50%)}}
@media(max-width:900px){.mini{position:static}html{scroll-padding-top:.7rem}}
@media(max-width:540px){.mini{justify-content:space-around;gap:.45rem .7rem;padding:.7rem}.ax-text h4{font-size:1.16em}.ax-text h4,.ax-text p,.ax-text li{overflow-wrap:anywhere}}
@media print{.mini,.ax-lean{display:none}figure,.ax-text math[display="block"],tr{break-inside:avoid}
h3,h4{break-after:avoid}.ax-text{font-size:10pt}#forest-charts~.ax-tbl table{min-width:0}}'''
text='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Mersenne Forest · Primorial Theory</title><style>'+(build.HERE/'reader.css').read_text()+'\n'+css+'</style></head><body>'+nav+'<main>'+book+'</main></body></html>'
# Verify links in the document body. CSS selectors may contain fragments.
build.verify(text.split('<body>', 1)[1])
build.BUILD.mkdir(exist_ok=True)
(build.BUILD/'Mersenne_Forest.html').write_text(text)
