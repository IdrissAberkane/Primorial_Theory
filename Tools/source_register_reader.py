"""Make one standalone editorial register, separate from the manuscript.

Usage: python3 -B Tools/source_register_reader.py /path/to/Source_Register.html
"""
import argparse
import base64
from collections import Counter, defaultdict
from html import escape as esc
from pathlib import Path
import re
from corpus import ROOT, META, require, sha
from registry import read_table
from register_notation import html_text as fmt
from source_register import chapter_pass, index
from project import derived, check_views

STYLES="""
:root{--ink:#172e42;--soft:#435965;--teal:#08695f;--rust:#9c441b;--line:#d5d9d3;--paper:#fcfbf6;--sand:#f3efe3;--bg:#e6f0ec}
*{box-sizing:border-box}
html{scroll-padding-top:4.7rem}
body{margin:0;color:var(--ink);background:var(--paper);font:1.04rem/1.58 ui-sans-serif,system-ui,sans-serif}
h1,h2,h3,.stand,.headline{font:normal 2.2rem/1.15 Georgia,serif;letter-spacing:-.02em;text-wrap:balance}
h1{font-size:clamp(3.2rem,7vw,5.9rem);margin:.42em 0 .24em;line-height:1}
h2{font-size:clamp(2rem,4vw,2.7rem);margin:.28em 0 .5em}
h3{font-size:1.5rem;margin:.5em 0}
a{color:var(--teal);text-underline-offset:.2em;text-decoration-thickness:1px}
a:hover,summary:hover{text-decoration:underline}
a:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,button:focus-visible{outline:3px solid #d88a21;outline-offset:3px}
main,.wrap{width:min(70rem,92%);margin:0 auto}
nav{background:#173449;color:white;position:sticky;z-index:5;top:0}
nav .wrap{display:flex;gap:1.25rem;align-items:center;padding:1rem 0;overflow:auto;white-space:nowrap;font-size:.88rem}
nav a{color:white;text-decoration:none}
nav a:first-child{margin-right:auto;letter-spacing:.08em;text-transform:uppercase;font-weight:650}
header{padding:3.3rem 0 2.5rem}
section{padding:2.6rem 0;border-top:1px solid var(--line)}
p{margin:.65em 0;max-width:79ch}
.eyebrow,dt,.badge,.label{font-size:.76rem;letter-spacing:.11em;text-transform:uppercase;font-weight:700;color:var(--teal)}
.stand{font-size:clamp(1.3rem,2.1vw,1.66rem);max-width:49ch;line-height:1.4;margin-bottom:1.45rem}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:1.3rem 3.2rem}
.matter{display:grid;grid-template-columns:1.2fr 1fr;align-items:center;gap:2.5rem}
.panel,aside{background:var(--bg);border-radius:.5rem;padding:1.25rem 1.5rem}
.panel h3{margin-top:0}
aside{background:var(--sand)}
.note,figcaption,.muted,small{font-size:.9rem;color:var(--soft)}
.scroll{overflow:auto}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:.94rem;margin:.5rem 0}
th,td{text-align:right;border-bottom:1px solid var(--line);padding:.5rem .48rem;white-space:nowrap}
th:first-child,td:first-child{text-align:left}
thead{color:var(--teal)}
tfoot{background:var(--sand);font-weight:bold}
.accent{color:var(--rust)}
.bits{display:grid;grid-template-columns:repeat(8,1fr);gap:3px;margin:1.2rem 0 .7rem}
.bits span{padding:.6rem 0;text-align:center;background:#12675f;color:white;font:1.3rem/1.4 Georgia,serif}
.bits .light{color:var(--ink);background:#d7dedb}
.bits small{color:inherit;display:block;font:normal .8rem/1.6 system-ui}
.chips{display:flex;flex-wrap:wrap;gap:.22rem .45rem;margin:.4rem 0 .8rem}
.chip,.chip:visited{display:inline-block;font:500 .84rem/1.6 ui-monospace,Menlo,monospace;text-decoration:none;padding:.11rem .36rem;border-radius:.2rem;background:#e6efec;color:#09564f;overflow-wrap:anywhere}
.chip:hover{background:#c9e5db}
.chip.attn{background:#f8eadd;color:#863c11}
.chip.mark{border:1px solid #c5ccc6;color:#293d49;background:#f9f8f2}
.plain{font-size:.91rem}
summary{cursor:pointer;line-height:1.45}
details{border-bottom:1px solid var(--line);padding:.82rem 0}
details[open]>summary{margin-bottom:1rem}
details[open].record,details[open].pass{padding-left:1rem;border-left:3px solid var(--teal)}
details:target,li:target{background:#fff5da}
.record>summary,.pass>summary{display:grid;grid-template-columns:1.1rem 7.5rem 1fr auto 3rem;gap:.52rem;align-items:baseline}
.pass>summary{grid-template-columns:1.1rem 5.2rem 1fr auto}
.record>summary::-webkit-details-marker,.pass>summary::-webkit-details-marker{display:none}
.record>summary:before,.pass>summary:before{content:'+';color:var(--teal);font-size:1.1rem}
.record[open]>summary:before,.pass[open]>summary:before{content:'−'}
.headline{font-size:1.26rem;font-weight:500;line-height:1.35;overflow-wrap:anywhere}
code{font: .85em/1.55 ui-monospace,Menlo,monospace;overflow-wrap:anywhere}
summary code{color:var(--teal);font-weight:bold}
.badge{font-size:.68rem;letter-spacing:.08em;text-align:right}
.partial,.corrected{color:var(--rust)}
.historical{color:var(--soft)}
.count{text-align:right;font-size:.85rem;color:var(--soft);font-variant-numeric:tabular-nums}
dl{margin:.4rem 0}
dt{margin-top:.95rem}
dd{margin:.27rem 0 .85rem}
main .check{padding:1rem;background:var(--sand);margin:0 0 .6rem;border-radius:.35rem}
.detailbody{padding:0 1.2rem 0 1.5rem;overflow-wrap:anywhere}
.detailbody p,.detailbody dd,.detailbody li{max-width:83ch}
ol,ul{padding-left:1.5rem}
li{margin:.6rem 0}
.filter{display:flex;gap:.6rem;flex-wrap:wrap;align-items:end;margin:1.4rem 0 .65rem}
[hidden]{display:none!important}
.filter label{font-size:.86rem;color:var(--soft);font-weight:600;flex:auto}
.filter label:first-child{flex:4 0 14rem}
input,select,button{display:block;color:var(--ink);background:white;border:1px solid #9facac;border-radius:.25rem;font:normal .94rem system-ui;min-height:2.6rem;padding:.45rem .6rem;width:100%;margin-top:.18rem}
button{color:white;background:var(--teal);width:auto;cursor:pointer}
output{display:block;color:var(--teal);font-size:.9rem}
img{display:block;max-width:100%;max-height:70vh;width:100%;object-fit:contain;background:white;margin:.6rem auto}
figure{margin:.5rem 0 1rem}
.mass{display:flex;color:white;margin:.4rem 0;line-height:3;text-align:center;font-size:.9rem}
.mass span{width:32.5%;background:#1168a6}
.mass span:nth-child(2){background:#197254}.mass span:nth-child(3){background:#ae4427}.mass span:last-child{width:2.5%;background:#4992ca}
.evidence{margin-top:.9rem}.evidence details{padding:.7rem 0;border-bottom:0;border-top:1px solid var(--line)}
.evidence summary{font-size:.92rem}
.loc{display:block;font-size:.8rem;color:var(--soft);margin:.28rem 0}
math{font-size:1.09em}
sup,sub{font-size:.76em;line-height:0}
footer{padding:1.4rem 0 4rem;border-top:1px solid var(--line)}
@media(max-width:800px){
 .grid,.matter{grid-template-columns:1fr;gap:1rem}
 .record>summary,.pass>summary{grid-template-columns:1rem 1fr auto auto;gap:.2rem .55rem}
 .headline{grid-row:2;grid-column:2/-1}
 .detailbody{padding:0 .4rem}
 details[open].record,details[open].pass{padding-left:.6rem}
 nav .wrap{gap:.9rem;font-size:.8rem}header,section{padding:1.8rem 0}
}
@media print{nav,.filter,button,output{display:none}body{font-size:10pt}details{break-inside:avoid}a{color:inherit}}
"""
SCRIPT="""
const byId=id=>document.getElementById(id);
const form=byId('filters'),records=[...document.querySelectorAll('.record')];
const txt=records.map(r=>r.textContent.toLowerCase());
function runFilter(){
 const words=byId('query').value.toLowerCase().trim().split(/\\s+/);
 const v=byId('verdict').value, s=byId('source').value, t=byId('kind').value, p=byId('lead').value;
 let count=0;
 records.forEach((r,i)=>{
  const keep=(!v||r.dataset.verdict===v)&&(!s||r.id.startsWith(s+'.'))&&
   (!t||r.dataset.kind===t||(t==='uncited'&&r.dataset.uncited==='1'))&&
   (!p||r.dataset.pass===p)&&words.every(w=>txt[i].includes(w));
  r.hidden=!keep;
  if(keep) count++;
 });
 byId('status').textContent=count+' of '+records.length+' entries displayed';
}
function reveal(hash){
 const el=byId(hash.slice(1)); if(!el)return;
 const r=el.closest('.record');
 if(r&&r.hidden){form.reset();runFilter()}
 for(let x=el;x;x=x.parentElement){if(x.tagName==='DETAILS')x.open=true}
 requestAnimationFrame(()=>el.scrollIntoView({block:'start'}));
}
form.hidden=false;
form.addEventListener('input',runFilter);
form.addEventListener('submit',e=>e.preventDefault());
byId('reset').addEventListener('click',()=>{form.reset();runFilter()});
byId('fold').addEventListener('click',()=>{records.forEach(r=>r.open=false)});
window.addEventListener('hashchange',()=>reveal(location.hash));
document.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.hash===location.hash)reveal(a.hash)});
runFilter();reveal(location.hash);
"""
NAMES={'DIA':'Diagonal hypercubes','GEN':'General theory','ISO':'Isotropic Haar','PFM':'Pascal–Muhammad',
       'VX':'VX histogram','ARC':'Conversation and roadmap'}
ORDER=['matched','equivalent','partial','corrected','historical']

def link(dest,label=None,style=''):
    return '<a class="chip '+style+'" href="#'+esc(dest)+'">'+esc(label or dest)+'</a>'

def chips(keys):
    return '<div class="chips">'+''.join('<span class="chip mark">'+esc(key)+'</span>' for key in keys.split())+'</div>'

def navgroup(keys,reg):
    return '<div class="chips">'+''.join(link(k,style='attn' if reg[k]['verdict'] in {'partial','corrected'} else '') for k in keys)+'</div>'

def proof_id(n):
    return link('pass-'+str(n),'Pass '+str(n))

def field(name,body):
    return '<dt>'+esc(name)+'</dt><dd>'+body+'</dd>'

def ranges(r):
    s=''
    for k,h in [('locator','sha256'),('parallel','parallel_sha256')]:
        if r.get(k):
            s+='<code class="loc">'+esc(r[k])+' · SHA-256 '+esc(r[h])+'</code>'
    return s

def evidence_row(e):
    key=e['id']
    media=''
    typ=e['kind']
    if typ=='svg':
        b=(ROOT/e['path']).read_bytes()
        require(sha(b)==e['sha256'],key+' SVG copy')
        media='<figure><img loading="lazy" decoding="async" alt="'+esc(e['reading'])+'" src="data:image/svg+xml;base64,'+base64.b64encode(b).decode()+'"></figure>'
    elif typ=='html-css':
        media='<figure><div class="mass"><span>32.5%</span><span>32.5%</span><span>32.5%</span><span></span></div><figcaption>Reconstruction of the source bar. Blue also takes the 2.5% segment at right.</figcaption></figure>'
    title=fmt(e['reading']) if typ!='lean' else 'Original Lean excerpt · '+esc(e['owner'])
    other=' · Also '+link(e['parallel']) if e['parallel'] else ''
    return f'''<details id="{key}"><summary><code>{key}</code> · {esc(e['form'])} &nbsp; {title}</summary>{media}
    <p class="note">{esc(typ)} &nbsp;·&nbsp; <code>{esc(e['path'])}</code>{other}</p>
    <code class="loc">{esc(e['locator'])} · Source SHA-256 {e['raw_sha256']}</code></details>'''

def review(r,assets,assign):
    key=r['id']
    v=r['verdict']
    p=r['pass']
    text='<dl>'
    for fieldname,k in [('Domain','domain'),('Statement under review','conclusion'),('Comparison','comparison')]:
        if r[k]:
            text+=field(fieldname,fmt(r[k]))
    text+=field('Manuscript destination',chips(r['destination']) if r['destination']!='NONE' else 'Preserve as project history.')
    text+='</dl><p class="check">'+proof_id(p)+' &nbsp;'+fmt(r['check'])+'</p>'
    if r['related']:
        text+='<p class="note">Related destinations &nbsp; '+''.join(proof_id(j) for j in r['related'].split())+'</p>'
    if assign:
        text+='<p class="label">Chapter assignments under review</p><ul>'
        for a in assign:
            ch=a['id'].split()[0]
            text+='<li id="route-'+ch+'-'+key+'"><code>'+ch+' → '+a['destination']+'</code> · <b>'+a['action']+'</b><br>'+fmt(a['check'])
            if a['cited_here']!='NONE':
                text+='<br>Now cited by '+esc(a['cited_here'])
            text+='</li>'
        text+='</ul>'
    text+='<details><summary>Source location and references · '+esc(r['type'])+'</summary>'+ranges(r)
    if r['assigned']:
        text+='<p class="note">Assigned chapters</p>'+chips(r['assigned'])
    if r['type']!='supplement':
        text+='<p class="note">Direct citations</p>'+(chips(r['citations']) if r['citations'] else 'No direct citation.')
    text+='</details>'
    if assets:
        text+='<div class="evidence"><p class="label">Source material · '+str(len(assets))+'</p>'+''.join(map(evidence_row,assets))+'</div>'
    uncited=int(r['type']=='discussion' and not r['citations'])
    return f'''<details class="record" id="{key}" data-verdict="{v}" data-kind="{r['type']}" data-pass="{p}" data-uncited="{uncited}">
    <summary><code>{key}</code><span class="headline">{fmt(r['title'])}</span><span class="badge {v}">{v}</span><span class="count">P{p}</span></summary>
    <div class="detailbody">{text}<p class="note"><a href="#{key}">Entry link</a> &nbsp;·&nbsp; <a href="#entries">Find another entry</a></p></div></details>'''
def body(reg,assets,queue):
    ch23=(ROOT/'Chapters/CH23.md').read_text(encoding='utf-8').split('#### I · The de Finetti Angle')[1]
    late=set(re.findall(r'^### (CH23\.\w+)',ch23,re.M))
    citation_passes={k:{str(chapter_pass(t,late)) for t in r['citations'].split()} for k,r in reg.items()}
    grouped=defaultdict(list)
    by_owner=defaultdict(list)
    by_pass=defaultdict(list)
    routes=defaultdict(list)
    overview={}
    for e in assets:
        by_owner[e['owner']].append(e)
    for k,r in reg.items():
        grouped[r['type']].append(r)
    for q in queue:
        p=q['prompt']
        if q['kind']=='pass':
            overview[p]=q
        else:
            by_pass[p].append(q)
        if q['kind']=='assignment':
            routes[q['id'].split()[1]].append(q)
    def row(label,rs):
        counts=Counter(r['verdict'] for r in rs)
        return '<tr><th scope="row">'+label+'</th>'+''.join('<td>'+str(counts[v])+'</td>' for v in ORDER)+f'<td>{len(rs)}</td></tr>'
    def chips_for(verdict,kind=None):
        return navgroup([k for k,r in reg.items() if r['verdict']==verdict and (not kind or r['type'] in kind)],reg)
    def opts(values):
        return ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k,v in values)
    gaps=[k for k,r in reg.items() if r['type']=='discussion' and not r['citations']]
    yield '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Primorial Theory · Source register</title><style>'''+STYLES+'''</style></head>
<body id="top"><nav aria-label="Contents"><div class="wrap"><a href="#top">Primorial Theory</a>
<a href="#findings">Findings</a><a href="#entries">Register</a><a href="#passes">Proof checks</a><a href="#evidence">Evidence</a></div></nav>
<main><header><div class="eyebrow">Editorial review &nbsp; / &nbsp; 16 of 40 &nbsp; / &nbsp; 15 December 2026</div>
<h1>Source register</h1>
<p class="stand">Where does each argument enter the manuscript, and under which hypotheses does it survive?</p>
<div class="matter"><div><p>All 160 numbered results have a citation in the manuscript. Fourteen still need part of the argument checked or supplied. Five of the 84 discussion headings raise the same question.</p>
<p>The register compares the six originals with the working chapters. Each entry gives the source location, a proposed destination or historical reason, and a test for the proof pass.</p>
<p><a href="#entries">Search the 276 entries</a> &nbsp;·&nbsp; <a href="#pass-17">Open Book I checks</a></p></div>
<aside><div class="eyebrow accent">A change of hypothesis · GEN.P31</div>
<h3>A balanced period can have a biased prefix</h3>
<div class="bits" role="img" aria-label="Four zeros of weight one followed by four ones of weight zero">'''
    yield ''.join('<span'+(' class="light"' if i>=4 else '')+'>'+str(int(i>=4))+'<small>w = '+str(int(i<4))+'</small></span>' for i in range(8))
    yield '''</div><p class="plain">The period gives each symbol four places. The weights put all four units on zero. Its excess above the balanced share is 4 − 2 = 2, twice the largest weight. A bound for the full cycle alone misses this prefix.</p>'''+link('GEN.P31','Read the correction')+'''</aside></div></header>
<section id="findings"><div class="eyebrow">01 &nbsp; / &nbsp; Coverage</div><h2>Which arguments need attention?</h2>
<div class="scroll"><table><thead><tr><th>Source material</th><th>Matched</th><th>Equivalent</th><th>Partial</th><th>Corrected</th><th>Historical</th><th>Total</th></tr></thead><tbody>'''
    for k,name in [('numbered','Numbered results'),('discussion','Discussion headings'),('supplement','Additional passages')]:
        yield row(name,grouped[k])
    yield '</tbody><tfoot>'+row('Total',reg.values())+'''</tfoot></table></div>
<p class="note">These judgments are provisional. “Matched” means the chapter states the result in the given setting. “Equivalent” requires a translation. “Partial” identifies a difference to resolve. “Corrected” records a repair or a restriction. “Historical” retains context, a proposal or a computation. The book passes check the proofs.</p>
<div class="grid"><div><h3>19 partial comparisons</h3>
<p>For example, the VX paper counts maximal runs and leaves the last layer without positive V tails. Chapter 24 counts individual X letters. A conversion is needed before comparing finite cutoffs.</p>'''
    yield chips_for('partial',('numbered','discussion'))
    yield '<div class="label">Nine further checks in unnumbered passages</div>'+chips_for('partial',('supplement',))
    yield '''</div><div><h3>12 corrections or qualifications</h3>
<p>For example, the cost of a launch in ISO.R05 is one bit higher than in the source display. The proof and decimals give the corrected bounds. The stated thresholds of five and eight survive.</p>'''
    yield chips_for('corrected',('numbered','discussion'))
    yield '<div class="label">One additional qualification</div>'+chips_for('corrected',('supplement',))
    same=sum(sum(any(c.startswith(ch+'.') for c in r['citations'].split()) for ch in r['assigned'].split())
             for r in reg.values())
    yield f'''</div></div><div class="panel"><h3>Where the original assignments changed</h3>
<p>In session 029, 549 of 622 chapter assignments had a direct citation at the assigned location. The mirror proofs restored three, bringing the count to 552. The current ledger records {same} of 622. Each of the 73 original differences is grouped by its session 045 assessment below.</p>'''
    for name,label in [('restored','Restored in the assigned chapter'),('relocated','Argument located elsewhere'),('scope','Change of scope'),('slice','Conditional slice'),('inspect','Inspect in the assigned chapter')]:
        qs=[q for q in queue if q['kind']=='assignment' and q['action']==name]
        yield f'<details><summary>{label} · {len(qs)}</summary><ol>'
        for q in qs:
            k=q['id'].replace(' ','-')
            yield '<li>'+link('route-'+k,q['id'])+' → <code>'+esc(q['destination'])+'</code> &nbsp;'+fmt(q['check'])+'</li>'
        yield '</ol></details>'
    history=sum(reg[k]['verdict']=='historical' for k in gaps)
    yield f'''<details><summary>{len(gaps)} discussion headings without a direct citation</summary>
<p>The first group contains {len(gaps)-history} substantive headings with destinations to check. The second contains {history} historical headings. These citation counts follow the current ledger.</p>'''
    for state in [False,True]:
        yield navgroup([k for k in gaps if (reg[k]['verdict']=='historical')==state],reg)
    yield '''</details></div></section>
<section id="entries"><div class="eyebrow">02 &nbsp; / &nbsp; Six originals</div><h2>Register by source</h2>
<p>Open a title to compare the argument and inspect its evidence. P17, P18 and the other numbers identify the lead proof pass. Chapter identifiers refer to the local manuscript.</p>
<form class="filter" id="filters" hidden><label>Find an argument<input type="search" id="query" placeholder="Mirror, VX.T02, CH08.LEM006…" autocomplete="off"></label>'''
    yield '<label>Source<select id="source"><option value="">All six</option>'+opts([(k,k) for k in NAMES])+'</select></label>'
    yield '<label>Comparison<select id="verdict"><option value="">All</option>'+opts([(v,v.title()) for v in ORDER])+'</select></label>'
    yield '<label>Type<select id="kind"><option value="">All entries</option>'+opts([('numbered','Numbered'),('discussion','Discussion'),('supplement','Supplement'),('uncited','Uncited discussion')])+'</select></label>'
    yield '<label>Pass<select id="lead"><option value="">Any</option>'+opts([(p,p) for p in overview])+'</select></label>'
    yield '''<button type="button" id="reset">Reset</button><button type="button" id="fold">Close entries</button></form>
<output id="status" aria-live="polite"></output><noscript>All entries are available. Use the browser’s Find command or follow an entry link and open its heading.</noscript>'''
    for name in NAMES:
        for key,r in reg.items():
            if key.startswith(name+'.'):
                yield review(r,by_owner[key],routes[key])
    yield '''</section><section id="passes"><div class="eyebrow">03 &nbsp; / &nbsp; Proof checks</div>
<h2>Review by book</h2><p>Each comparison has one lead pass. Revisit any related destinations when reading their chapters. The assignment checks follow the original chapter, even when the proof now sits elsewhere. Each count includes the test for the book as a whole.</p>'''
    for p,head in overview.items():
        todo=by_pass[p]
        yield f'''<details class="pass" id="pass-{p}"><summary><code>Pass {p}</code><span class="headline">{esc(head['id'])}</span><span class="count">{len(todo)+1} checks</span></summary>
        <div class="detailbody"><p class="check">{fmt(head['check'])}</p>'''
        for kind,name in [('work','Partial or corrected'),('other','Other comparisons'),('assignment','Chapter assignments')]:
            def group(q):
                if q['kind']=='assignment':return 'assignment'
                return 'work' if q['action'] in {'corrected','partial'} else 'other'
            subset=[q for q in todo if group(q)==kind]
            if not subset:continue
            yield '<p class="label">'+name+'</p><ul>'
            for q in subset:
                anchor='route-'+q['id'].replace(' ','-') if kind=='assignment' else q['id']
                yield '<li>'+link(anchor,q['id'])+' &nbsp;'+fmt(q['check'])+'</li>'
            yield '</ul>'
        used=[k for k in reg if p in citation_passes[k] and reg[k]['pass']!=p]
        if used:
            yield '<details><summary>Cited here with a different lead pass · '+str(len(used))+'</summary>'+navgroup(used,reg)+'</details>'
        yield '</div></details>'
    yield '''</section><section id="evidence"><div class="eyebrow">04 &nbsp; / &nbsp; Provenance</div>
<h2>What was checked</h2>
<div class="grid"><div><h3>Illustrations and computations</h3>
<p>The register indexes 433 occurrences. These include 207 original SVGs, one bar drawn in HTML, 66 tables, 150 proposed Lean excerpts, six Python blocks, two recorded outputs and one outline. Each illustration is embedded at its entry. Tables and code are indexed by location. Source programs never run in this reader.</p>
<p>Five distinct programs were replayed. The ISO transcript and the Pascal–Muhammad JSON matched, including 290,037 ray starts. The diagonal test covered 24 depth and precision pairs. The general theory program checked four interval lengths and the accompanying arithmetic tests.</p>
<p>''' +link('VX.U09')+''' The second VX renewal gave total mass 0.407609399845407… and a maximum discrepancy of 14.016889 percentage points. The estimate for omitted second-run mass is about 1.73 × 10<sup>−25</sup>. Rounding error was not certified.</p>
</div><div><h3>Reading the locations</h3>
<p>Each range uses UTF-8 bytes from the frozen source, with the right endpoint excluded. The SHA-256 digest identifies the exact fragment. Two locations for a VX passage refer to the standalone paper and the copy in PFM Appendix B.</p>
<p>The two copies share 14 numbered results, nine additional passages, five diagrams, six tables and one Python program. The register keeps every physical occurrence of the evidence. Both locations of an argument lead to a single review.</p>
<p>''' + link('DIA.L31')+' '+fmt('The historical exponent s = 3/2 gives an A share of 448/511 on the two A rails. At the working exponent s = 9/8 the share is about 79.72%.')+'''</p>
<p class="note">Source checks concern correspondence. The manuscript ledger retains 966 proved entries and three open entries. Its 3,193 declared uses are counted separately from the 366 source dependencies.</p></div></div>'''
    for k,name in NAMES.items():
        yield '<details><summary><code>'+k+'</code> &nbsp;'+name+'</summary><code class="loc">'+esc(META[k]['filename'])+'</code><code class="loc">SHA-256 '+META[k]['sha256']+'</code></details>'
    yield '''</section><footer>Primorial Theory &nbsp; / &nbsp; Session 045 &nbsp; · &nbsp; <a href="#top">Back to the register</a></footer>
</main><script>'''+SCRIPT+'''</script></body></html>'''

def render():
    check_views(derived()[0])
    reg=index(read_table('Ledger/source-review.tsv'))
    assets=read_table('Ledger/source-evidence.tsv')
    todo=read_table('Ledger/proof-queue.tsv')
    page='\n'.join(body(reg,assets,todo))
    ids=re.findall(r' id="([^"]+)"',page)
    links=set(re.findall(r' href="#([^"]+)"',page))
    require(len(ids)==len(set(ids)) and links<=set(ids),'Local navigation')
    require(set(reg)<=set(ids) and set(index(assets))<=set(ids),'Source and evidence navigation')
    require(page.count('<img ')==207 and page.count('class="record"')==276,'Reader inventory')
    return page+'\n'

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('output',type=Path)
    target=cli.parse_args().output.resolve()
    require(target.suffix=='.html' and ROOT not in target.parents,'Use a scratch HTML output outside the project.')
    document=render()
    target.write_text(document,encoding='utf-8')
    print(target,len(document.encode()),sha(document.encode()))
