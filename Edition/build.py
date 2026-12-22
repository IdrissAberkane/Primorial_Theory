"""Build a self-contained reading copy with a complete mathematical index."""
from pathlib import Path
from html import escape, unescape
from collections import Counter, defaultdict
from datetime import date
import argparse, base64, csv, json, re, subprocess, sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
BUILD=ROOT.parent/'Build'
SECTIONS={'Census':'From perfect Haar to micro-Haar','Finoga':'FINOGA · What changes when a prime enters?','Transport':'The cost of finite exchangeability','Giants':'The Giants','Blowout':'The price of a void','Tensor':'The Euclidian layer',
          'Digits':'Reading a path','Stride':'Forward progressions','Law':'Uniform proper projections','Encoding':'Descriptions and motions','Pivots':'Follow the same eighteen centres through division','Wide':'Let the demon choose the sampling weights','Precision':'The signed cost of a complete Legendre window','Faces':'Missing intersections','Parking':'Gaps and parking','Layers':'Certification decay','Sieve':'Nearly empty sieves',
          'Stability':'What small errors hide','Signs':'Two signs on one slice','Thinning':'When all sites become exchangeable','Labels':'Every permutation from a pair table','Cells':'What the next prime sees','Scans':'Several windows on one address','Choices':'Which answers can the demon choose?','Profiles':'What two counts reveal','Tariffs':'Masks and tariffs','Progressions':'The cost of a long gap','Fluctuations':'Fluctuations across lengths','Witness':'Actual divisor tests','Weights':'Weighted windows','Powers':'Powers and radicals','Moments':'Counting repeated strikes','Budget':'The minimum number of classes','Prices':'Early phases and late losses','Exchange':'The group of the twin wheel','Static':'The stopped twin window','Terminal':'Paying for peaks','Shifts':'One short direction','Readings':'Reading a late clock','Partners':'Which readings came from the same centre?','Heights':'The cost of changing directions','Orders':'Changing the order','Alignment':'If every exceptional set contains zero','Reuse':'Can the same primes cover every scale?','Zero':'Can we force a strict variance excess at zero?','Factors':'Extending an exchange of actual factors','Indices':'Can one new prime serve two rows?','Matching':'When two assignments describe one success','Orientations':'How many different witnesses did the demon have?','Compatibility':'Can two Fibonacci rows ask for the same digit?','Forest':'Mersenne Forest · Primorial adapter for k-multiperfect numbers','Robin':'The Robin margin','Exponents':'The price of an exponent','Recursion':'The record census','Optima':'Which support wins?','Harmonics':'Missing harmonic cells','Bands':'Bands at fourth powers'}
EXPERIMENTS={'Primes':'Prime constellations and windows','Families':'Structured prime families',
 'Arithmetic':'Arithmetic obstructions','Logic':'Logic and computation','Dynamics':'Dynamics and reach',
 'Geometry':'Geometry and information'}

def convert(s):
    p=subprocess.run(['pandoc','-f','markdown+tex_math_dollars-auto_identifiers-smart','-t','html5','--wrap=none',
                      '--mathml','--no-highlight','--fail-if-warnings'],input=s,text=True,capture_output=True)
    if p.stderr.strip(): print(p.stderr[:1800],file=sys.stderr)
    p.check_returncode()
    return p.stdout

def supplements():
    for path in sorted((HERE/'Charts').glob('CH*.md')):
        raw=path.read_text()
        key=re.search(r'^### .+ \{#([a-z0-9-]+)\}$',raw,re.M)[1]
        yield path.stem,key,raw

def lines():
    with (HERE/'atlas.psv').open() as f:
        rows=list(csv.DictReader(f,delimiter='|',quoting=csv.QUOTE_NONE))
    pages=list(supplements())
    for name in ('Tensor','Parking','Forest','Robin'):
        pages.append((name,name.lower(),(HERE/'Chapters'/f'{name}.md').read_text()))
    for ch,key,raw in pages:
        group={'CH01':'Geometry','CH02':'Geometry','CH03':'Dynamics','CH04':'Geometry','CH05':'Geometry',
               'CH06':'Dynamics','CH07':'Dynamics','CH08':'Dynamics','CH09':'Dynamics',
               'CH10':'Geometry','CH11':'Dynamics','CH12':'Geometry',
               'CH13':'Geometry','CH14':'Geometry','CH15':'Dynamics',
               'CH16':'Geometry','CH17':'Geometry','CH18':'Geometry',
               'CH19':'Dynamics','CH20':'Primes','CH21':'Primes','CH22':'Primes','CH23':'Geometry',
               'CH24':'Geometry','CH25':'Primes','CH26':'Arithmetic','CH27':'Logic',
               'Tensor':'Geometry','Parking':'Geometry','Forest':'Arithmetic','Robin':'Arithmetic'}[ch]
        count=0
        for i,m in enumerate(re.finditer(r'^\| \[(.*?)\]\(#([A-Z0-9.]+)\)(?: · (Proved|Open|Necessary|Conditional|Refuted))? \| (.*) \|$',raw,re.M),1):
            problem,claim,explicit,payload=m.groups()
            vals=payload.split(' | ')
            shared={('CH08','CH09.THM011'),('CH14','CH05.THM002'),('CH20','CH21.PROP007'),
                    ('CH25','CH22.COR003')}
            assert len(vals)==5 and (not claim.startswith('CH') or claim.startswith(ch+'.') or (ch,claim) in shared),(claim,vals)
            count+=1
            part='Dynamics' if (ch=='CH02' and 6<=i<=7) else group
            if ch.startswith('CH'):
                sections=re.findall(r'^### .+ \{#([a-z0-9-]+)\}$',raw[:m.start()],re.M)
                key=sections[-1]
            if ch in ('CH24','CH25'):
                heading=re.findall(r'^#### (.+)$',raw[:m.start()],re.M)[-1]
                if ch=='CH24':
                    if heading.startswith(('B ·','C ·')):part='Primes'
                    elif heading.startswith(('D ·','E ·','F ·','G ·','H ·')):part='Dynamics'
                    elif claim in ('CH24.CONJ002','DETECT.COR002'):part='Dynamics'
                elif heading.startswith(('G ·','IV · Pierpont','VI ·')):part='Families'
                elif heading.startswith('V ·'):part='Arithmetic'
            where=SECTIONS.get(ch) or 'Chapter '+str(int(ch[-2:]))
            # RH settles the Robin bounds. Monotonicity is a separate, refuted claim.
            status='Refuted' if claim=='ROB.THM003' else 'Proved'
            if ch=='Forest':
                status={'MF.OBS001':'Open','MF.THM002':'Necessary','MF.LEM002':'Necessary',
                        'MF.THM003':'Necessary','MF.THM004':'Necessary'}.get(claim,'Proved')
            if problem in ('Select legal suffixes','Transmit a final trit','Shrinking mean square target'):status='Conditional'
            if problem in ('Rare pattern bias','Moving prime mirror test'):status='Conditional'
            if problem in ('Conditional contraction','Fully covered root-1 band','Launch density under convergence'):status='Conditional'
            if problem in ('Persistent omission','Permanent omission'):status='Necessary'
            if problem=='Actual occupation of the odd integers':status='Open'
            if problem in ('Physical twin-prime void','Zero-bill twin evacuation'):status='Necessary'
            if explicit:status=explicit
            vals=['None' if t=='—' else t for t in vals]
            data=[ch.lower()+'-'+str(i),part,problem,*vals,status,
                  f'[Local notation and hypotheses · {where}](#{key})',claim]
            rows.append(dict(zip(rows[0],data)))
        assert count>0,ch
    assert len({r['key'] for r in rows})==len(rows)
    assert all(len(r)==11 and all(r.values()) and r['part'] in EXPERIMENTS for r in rows)
    refs=defaultdict(list)
    for r in rows:
        for x in r['references'].split(): refs[x].append(r)
    assert {f'Q{i:02}' for i in range(1,31)}<=refs.keys()
    return rows,refs

def index(rows):
    # Convert fields together. A line consists only of a detached inline expression or text.
    def fields(r): return [r[k] for k in ('window','density','log','budget','blowout','interpretation')]
    packed='\n\n'.join(v for r in rows for v in fields(r))
    cells=re.findall(r'<p>(.*?)</p>',convert(packed),re.S)
    assert len(cells)==6*len(rows),(len(cells),len(rows))
    formatted={r['key']:cells[i*6:i*6+6] for i,r in enumerate(rows)}
    a=['<section id="atlas" class="ax" data-find="Discrepancy blowout charts"><div class="ax-head"><div class="ax-kicker">Discrepancy blowout charts</div><h2>Which failure are we testing?</h2>']
    a.append(convert(r"""Each row names the experiment, the required loss or excess and the evidence behind it. The status identifies what is known about the question in that row. **Open** means the arithmetic conclusion is unsettled even when its necessary cost is proved.

For a prime cutoff $z$ let $P(z)=\prod_{q\le z} q$, $H_z=\lceil\log_2 P(z)\rceil$ and $V_1(z)=\prod_{q\le z}(1-1/q)$. Here $q$ runs through primes. Use $V_2(z)=\frac12\prod_{3\le q\le z}(1-2/q)$ and $V_f(z)=\prod_{q\le z}(1-\nu_q/q)$ for $\nu_q$ forbidden residues. The twin constant is $C_2=\prod_{q>2}(1-1/(q-1)^2)$. Write $L$ for the number of labelled trials. Logs without a base are natural.

The log column names a scale when one enters the calculation. It need not multiply the budget. A fixed wheel allows an exact [adjacent-window test](#ATLAS.THM001). For other experiments the budget may instead count witnesses, bits, or energy. A proof of a necessary price does not prove that the price cannot be paid."""))
    a.append('</div><nav class="ax-choices" aria-label="Chart groups">'+''.join(f'<a href="#ax-{k}">{k} <small>{sum(r["part"]==k for r in rows)}</small></a>' for k in EXPERIMENTS)+'</nav>')
    a.append('<div hidden id="ax-filter"><label for="ax-key">Find a chart</label><input id="ax-key" type="search" placeholder="e.g. Collatz, deficit, Q14" autocomplete="off"><button type="button" id="ax-reset">Show all</button><output id="ax-total" aria-live="polite"></output></div>')
    cols=['Problem','Window','Reference','Log term','Budget','Blowout scale']
    for group,title in EXPERIMENTS.items():
        a.append(f'<section class="ax-set" id="ax-{group}"><h3>{title}</h3>')
        a.append('<table><thead><tr>'+''.join(f'<th scope="col">{v}</th>' for v in cols)+'</tr></thead>')
        for r in rows:
            if r['part']!=group:continue
            key=r['key']
            vals=formatted[key]
            name=escape(r['problem'].replace('$',''))
            title=convert(r['problem']).strip()[3:-4] if '$' in r['problem'] else name
            links=''.join(f'<a href="#{ref}">{SECTIONS.get(ref.capitalize(),ref)}</a>' for ref in r['references'].split())
            a.append(f'<tbody id="chart-{key}" data-find="Chart · {name}"><tr><th scope="row"><a href="#chart-{key}">{title}</a><span class="ax-status">{r["status"]}</span></th>')
            for c,v in zip(cols[1:],vals[:5]):
                a.append(f'<td data-cap="{c}">{v}</td>')
            a.append(f'</tr><tr class="ax-read"><td colspan="6"><div>{vals[5]}</div><nav aria-label="Evidence for {name}">{links}<a href="#atlas">Atlas ↑</a></nav></td></tr></tbody>')
        a.append('</table></section>')
    return '\n'.join(a)+'</section>'

def header_links():
    route=['<nav class="ax-routes" aria-label="Chart reading route">']
    for key,label in [('atlas','All charts'),*((k.lower(),v) for k,v in SECTIONS.items()),('contents','The nine books')]:
        route.append(f'<a href="#{key}">{label}</a>')
    return ''.join(route)+'</nav>'

def img(m):
    p=(HERE/'Chapters'/m[1]).resolve()
    kinds={(HERE/'Figures','.svg'):'svg+xml',(HERE/'Portraits','.jpg'):'jpeg'}
    kind=kinds[p.parent,p.suffix]
    return f'src="data:image/{kind};base64,'+base64.b64encode(p.read_bytes()).decode()+'"'

def certificate(key,title,source):
    return (f'<details class="ax-lean" id="{key}"><summary>Python · {escape(title)}</summary>'
            f'<pre>{escape(source.read_text())}</pre></details>')

def chapter(name,refs,formulas):
    path=HERE/'Chapters'/f'{name}.md'
    md=path.read_text().strip()
    first,rest=md.split('\n',1)
    assert first.startswith('# '),name
    def aid(m):
        return m[0] if '{#' in m[0] else m[0]+' {#'+m[1]+'}'
    rest=re.sub(r'^#{2,4} (?:Theorem |Lemma )?([A-Z]+\.[A-Z]+\d{3})\b.+$',aid,rest,flags=re.M)
    body=formulas.render(path,convert(rest))
    body=re.sub(r'src="(\.\./(?:Figures|Portraits)/[^"]+)"',img,body)
    if name=='Census':
        body=splice(body,'<!-- wheel-lab -->',(HERE/'lab.html.in').read_text())
    if name=='Finoga':
        body=splice(body,'<!-- finoga-lab -->',(HERE/'finoga.html.in').read_text())
        body=splice(body,'<!-- window-flags -->',(HERE/'window-flags.html.in').read_text())
        body+=certificate('flags-certificate','Check exchanges and reconstruct all matching phases through 313',HERE/'Checks/window_flags.py')
        body+='<details class="ax-lean" id="envelope-lean"><summary>Lean · three windows, the eight signs and the overlap inequality</summary><pre>'+escape((HERE/'Checks/window_flags.lean').read_text())+'</pre></details>'
        body+=certificate('finoga-certificate','Check the two mirrors, the boundary and the best order',HERE/'Checks/finoga.py')
    if name=='Pivots':
        body+=certificate('pivots-certificate','Check the phase, carries, old classes and physical endpoints',HERE/'Checks/pivots.py')
    if name=='Signs':
        body=splice(body,'<!-- signs-lab -->',(HERE/'signs.html.in').read_text())
        body+=certificate('signs-certificate','Check exchanges, conditional moments and the last hidden primes',HERE/'Checks/signs.py')
        body+=certificate('proth-enclosure','Enclose the minimum over every dyadic position using rational arithmetic',HERE/'Checks/proth_enclosure.py')
        body+=certificate('hidden-certificate','Check hidden choices, the endpoint table and the resampling bounds',HERE/'Checks/hidden.py')
    if name=='Labels':
        body=splice(body,'<!-- labels-lab -->',(HERE/'labels.html.in').read_text())
        body+=certificate('signed-pairs-certificate','Check signed changes, pair tables, supports and cycles',HERE/'Checks/signed_pairs.py')
    if name=='Thinning':
        body+=certificate('thinning-certificate','Check all labelled outcomes, prime histories and pair charges',HERE/'Checks/thinning.py')
    if name=='Cells':
        body+=certificate('cells-certificate','Check all cell counts and adaptive readings',HERE/'Checks/cells.py')
    if name=='Choices':
        body=splice(body,'<!-- choices-lab -->',(HERE/'choices.html.in').read_text())
        body+=certificate('choices-certificate','Check the 384 policies, costs and changes of law',HERE/'Checks/choices.py')
        body+=certificate('biased-certificate','Check the coupling with a nonuniform reference law',HERE/'Checks/biased_replies.py')
        body+=certificate('replies-certificate','Check the conditional exchange and the uniform comparison word',HERE/'Checks/replies.py')
    if name=='Scans':
        body=splice(body,'<!-- scans-lab -->',(HERE/'scans.html.in').read_text())
        body+=certificate('scans-certificate','Check actual scans, folded weights, shared prices and the extra band',HERE/'Checks/scans.py')
    if name=='Profiles':
        body=splice(body,'<!-- profiles-lab -->',(HERE/'profiles.html.in').read_text())
        body+=certificate('profiles-certificate','Check exchanges, profiles, rectangles and extreme placements',HERE/'Checks/profiles.py')
    if name=='Wide':
        body+=certificate('wide-certificate','Check signed prices, occupied counts and uniform constants',HERE/'Checks/wide.py')
    if name=='Precision':
        body+=certificate('precision-certificate','Check the full window and integer recurrence example',HERE/'Checks/precision.py')
    if name=='Transport':
        body+=certificate('transport-certificate','Check the finite signed laws and the prime menus',HERE/'Checks/transport.py')
    if name=='Giants':
        body+=certificate('giants-lift-certificate','Check the exchange of two offsets on successive wheels',HERE/'Checks/giants_lift.py')
        body+='<details class="ax-lean"><summary>Lean · finite exchanges</summary><pre>'+escape((HERE/'Checks/giants_lift.lean').read_text())+'</pre></details>'
    if name=='Forest':
        body=splice(body,'<!-- forest-lab -->',(HERE/'forest.html.in').read_text())
        body=splice(body,'<!-- forest-spectrum -->',(HERE/'forest-spectrum.html.in').read_text())
        body=splice(body,'<!-- forest-answers -->',(HERE/'forest-answers.html.in').read_text())
        body+=certificate('forest-exchange-certificate','Check the two reports, anonymous words and divisor masks',HERE/'Checks/forest_exchange.py')
        body+='<details class="ax-lean"><summary>Lean · the two columns and the sharp envelope for nested tests</summary><pre>'+escape((HERE/'Checks/forest_digits.lean').read_text())+'</pre></details>'
        body+=certificate('forest-lengths-certificate','Check the divisor count, interpolation and entropy minimum',HERE/'Checks/forest_lengths.py')
        body+=certificate('forest-exceptions-certificate','Check finite prefix and divisor estimates',HERE/'Checks/forest_exceptions.py')
    body=re.sub(r'<h([2-5])(?: id="([^"]+)")?>([^<]+)</h\1>',
                lambda m: f'<h{int(m[1])+1}'+(f' id="{m[2]}" data-find="{m[3]}"' if m[2] else '')+'>'+m[3]+f'</h{int(m[1])+1}>',body)
    body=body.replace('<table','<div class="ax-tbl" tabindex="0"><table').replace('</table>','</table></div>')
    body=re.sub(r'<h[3-6] id="([A-Z]+\.[A-Z]+\d+)"[^>]*>.*?</h[3-6]>',
                lambda m:m[0]+backlinks(refs.get(m[1],[])),body)
    if name=='Sieve':
        body=splice(body,'<!-- sieve-lab -->',(HERE/'sieve.html.in').read_text())
        body=splice(body,'<!-- width-lab -->',(HERE/'widths.html.in').read_text())
        body+=certificate('width-certificate','Check all 512 widths and the constants in the singleton bound',HERE/'Checks/sieve_constant.py')
        body+='<details class="ax-lean"><summary>Lean · shifted bounds and real progression lengths</summary><pre>'+escape((HERE/'Checks/shifted_square.lean').read_text())+'</pre></details>'
    if name=='Stability':
        body=splice(body,'<!-- plane-lab -->',(HERE/'plane.html.in').read_text())
        body+=certificate('plane-certificate','Fano cells, reconstruction costs and finite checks',HERE/'Checks/stability.py')
    if name=='Robin':
        body+=certificate('robin-certificate','Divisor sieve, direct profiles and plot functions for robin.py',HERE/'Checks/robin.py')
    if name=='Recursion':
        sys.path.insert(0,str(HERE/'Checks'))
        from recursion import panel, search
        ps,_,_,_,runs=search(10**10000)
        data=json.dumps(panel(ps,runs),separators=(',',':'))
        lab=splice((HERE/'records.html.in').read_text(),'__RECORDS__',data)
        body=splice(body,'<!-- records-lab -->',lab)
        body+=certificate('recursion-certificate','Verify both record censuses and the first support optima with recursion.py',HERE/'Checks/recursion.py')
    if name=='Optima':
        body+=certificate('record-primes-certificate','Prime sieve and digit prices for records.py',HERE/'Checks/records.py')
        body+=certificate('record-intervals-certificate','Save as record_intervals.py beside records.py and recursion.py to check both ends of all 731 winning intervals',HERE/'Checks/record_intervals.py')
    if name=='Exponents':
        body+=certificate('exponents-certificate','Check finite exchanges and moment comparisons',HERE/'Checks/exponents.py')
    if name=='Bands':
        body+=certificate('bands-certificate','Check band weights and the error recurrence',HERE/'Checks/bands.py')
        body+=certificate('band-exchange-certificate','Check all 1120 permutations and the signed extension prices',HERE/'Checks/band_exchange.py')
    if name=='Harmonics':
        body=splice(body,'<!-- robin-exchange-lab -->',(HERE/'robin-exchange.html.in').read_text())
        body+=certificate('robin-exchange-certificate','Compare the two reports, signed prices and hidden-prime queries',HERE/'Checks/robin_exchange.py')
        body+='<details class="ax-lean"><summary>Lean · exact prices on three and four positions</summary><pre>'+escape((HERE/'Checks/robin_shuffle.lean').read_text())+'</pre></details>'
        body+=certificate('harmonics-certificate','Check harmonic cells and lost labels',HERE/'Checks/harmonics.py')
    if name=='Progressions':
        body=splice(body,'<!-- rates-lab -->',(HERE/'rates.html.in').read_text())
        body+=certificate('rates-certificate','Check step costs and the five-clock thresholds',HERE/'Checks/progressions.py')
    if name=='Fluctuations':
        body+=certificate('noise-certificate','Check both square means and the optimal deletions',HERE/'Checks/fluctuations.py')
    if name=='Witness':
        body+=certificate('witness-certificate','Check the recurrence pairs and the elliptic witnesses',HERE/'Checks/witness.py')
    if name=='Weights':
        body+=certificate('weights-certificate','Check weighted extrema and prime deletions',HERE/'Checks/weights.py')
    if name=='Powers':
        body+=certificate('powers-certificate','Check the two arms and the three-term labels',HERE/'Checks/powers.py')
    if name=='Digits':
        body=splice(body,'<!-- digits-lab -->',(HERE/'digits.html.in').read_text())
        body=splice(body,'<!-- digit-windows -->',(HERE/'digit-windows.html.in').read_text())
        body+=certificate('digits-certificate','Check prefixes, offsets and cyclic losses',HERE/'Checks/digits.py')
    if name=='Stride':
        body+=certificate('stride-certificate','Check conditional rows, prices and start counts',HERE/'Checks/stride.py')
    if name=='Law':
        body+=certificate('law-certificate','Check projected and full laws',HERE/'Checks/law.py')
    if name=='Encoding':
        body+=certificate('encoding-certificate','Check encoders and window repairs',HERE/'Checks/encoding.py')
    if name=='Moments':
        body=splice(body,'<!-- moments-lab -->',(HERE/'moments.html.in').read_text())
        body+=certificate('moments-certificate','Verify the eleven boundary laws and finite counts',HERE/'Checks/moments.py')
    if name=='Static':
        body+=certificate('stop-certificate','Check the product bound and the calibrated sums',HERE/'Checks/stop.py')
        body+=certificate('joint-certificate','Check the two calibrated inequalities together',HERE/'Checks/joint.py')
    if name=='Terminal':
        body=splice(body,'<!-- terminal-lab -->',(HERE/'terminal.html.in').read_text())
        body+=certificate('terminal-certificate','Check the capacity, price and rank bounds',HERE/'Checks/terminal.py')
    if name=='Partners':
        body=splice(body,'<!-- partner-lab -->',(HERE/'partners.html.in').read_text())
        body+=certificate('partner-certificate','Check the two draws and the permutation group',HERE/'Checks/partners.py')
        body+=certificate('partner-weights','Check the pretest allocations and the two-prime weights',HERE/'Checks/terminal_weights.py')
    if name=='Heights':
        body+=certificate('direction-certificate','Check the root words, two penalties and conditional exchanges',HERE/'Checks/terminal_directions.py')
    if name=='Shifts':
        body+=certificate('shifts-certificate','Check the common directions and dual prices',HERE/'Checks/shifts.py')
        body+=certificate('winners-certificate','Check the scores at the reported directions',HERE/'Checks/shift_winners.py')
    if name=='Indices':
        body=splice(body,'<!-- index-lab -->',(HERE/'indices.html.in').read_text())
        body+=certificate('index-certificate','Check the four decisions and all exchanges at 173',HERE/'Checks/indices.py')
        body+='<details class="ax-lean"><summary>Lean · keeping or erasing history</summary><pre>'+escape((HERE/'Checks/index_switch.lean').read_text())+'</pre></details>'
    if name=='Matching':
        body+=certificate('match-certificate','Check the count of compatible assignments',HERE/'Checks/fibonacci_matching.py')
    if name=='Orientations':
        body+=certificate('orientation-certificate','Count private choices and cycle reversals together',HERE/'Checks/assignment_count.py')
        body+=certificate('essential-certificate','Check every release path and the fresh exchanges',HERE/'Checks/essential_primes.py')
    if name=='Compatibility':
        body+=certificate('compatibility-certificate','Verify the shared primes, compatible digits and inverse pairs',HERE/'Checks/fibonacci_weight.py')
    if name=='Factors':
        body=splice(body,'<!-- factor-lab -->',(HERE/'factors.html.in').read_text())
        body+=certificate('factor-extension','Check the ten triples, their marks and the saving at ninety-seven',HERE/'Checks/factor_extension.py')
        body+=certificate('factor-payoff','Check the finite payoffs, balanced lists and signed weights',HERE/'Checks/factor_payoff.py')
    if name=='Zero':
        body+=certificate('zero-certificate','Check the histories, cubic strips, parity tests and sixteen twin centres',HERE/'Checks/zero.py')
    if name=='Reuse':
        body+=certificate('reuse-certificate','Check physical shares, the onset curve and the polynomial estimates',HERE/'Checks/reuse.py')
    if name=='Alignment':
        body+=certificate('alignment-certificate','Check the three sites, the collision bound and the weighted sieve',HERE/'Checks/alignment.py')
    if name=='Orders':
        body+=certificate('rotor-certificate','Check the step and order examples',HERE/'Checks/rotor.py')
    if name=='Budget':
        body=splice(body,'<!-- budget-lab -->',(HERE/'budget.html.in').read_text())
        body+=certificate('budget-certificate','Check finite gaps, angle covers and the sign of the square-window excess',HERE/'Checks/budget.py')
        body+=certificate('returns-certificate','Check first-site costs, smoothing and shared strikes across returns',HERE/'Checks/returns.py')
    if name=='Exchange':
        body=splice(body,'<!-- exchange-lab -->',(HERE/'exchange.html.in').read_text())
        body+=certificate('exchange-certificate','Check the group, the extremal comparison and the window at seventeen',HERE/'Checks/exchange.py')
    if name=='Prices':
        body=splice(body,'<!-- prices-lab -->',(HERE/'prices.html.in').read_text())
        body+=certificate('pair-certificate','Rational enclosures for the sieve tables',HERE/'Checks/pair.py')
    k=name.lower()
    evidence=HERE/'Checks'/f'{k}.lean'
    if evidence.exists():
        body+='<details class="ax-lean"><summary>Lean · partial formal checks</summary><p>The declarations below check only the statements in their types. The surrounding mathematical argument requires its own proof.</p><pre>'+escape(evidence.read_text())+'</pre></details>'
    return (f'<article class="ax-text" id="{k}" data-find="{escape(first[2:])}"><div class="ax-kicker"><a href="#atlas">Discrepancy atlas</a> &nbsp; / &nbsp; {SECTIONS[name]}</div><h2>{escape(first[2:])}</h2>'
            +body+backlinks(refs.get(k,[]))+header_links()+'</article>')

def backlinks(rows):
    if not rows:return ''
    return '<nav class="ax-links" aria-label="Related discrepancy charts"><strong>Blowout charts</strong>'+''.join(
        f'<a href="#chart-{r["key"]}">{escape(r["problem"].replace("$",""))}</a>' for r in rows)+'</nav>'

def splice(s,old,new):
    if s.count(old)!=1: raise ValueError(f'Expected unique marker {old[:72]}')
    return s.replace(old,new,1)

def chapter_routes(text):
    """Keep the reader's question beside each chapter, including future chapters."""
    guide=(HERE/'Routes.md').read_text()
    parts=re.split(r'^## (CH\d+)\s*$',guide,flags=re.M)
    keys=parts[1::2]
    chapters=re.findall(r'<section class="pt-reading ed-chapter" id="(CH\d+)"',text)
    if not chapters or keys!=chapters:
        raise ValueError(f'Align Routes.md with the numbered chapters: {chapters}, got {keys}')
    rendered=convert('\n\n'.join(p.strip() for p in parts[2::2]))
    paragraphs=re.findall(r'<p>.*?</p>',rendered,re.S)
    if len(paragraphs)!=len(keys):
        raise ValueError('Each chapter needs one short paragraph in Routes.md')
    for key,para in zip(keys,paragraphs):
        links=re.findall(r'href="#([^"]+)"',para)
        if not (any(t.startswith('chart-') for t in links) and
                any(not t.startswith('chart-') for t in links)):
            raise ValueError(f'{key} needs a discrepancy chart and a related reading in Routes.md')
    routes=iter(paragraphs)
    def lead(match):
        return (match[1]+'<aside class="ax-route" aria-label="Connection to the opening problem">'+
                next(routes)+'<a href="#census">Back to Maxwell’s demon ↑</a></aside>'+match[2])
    text,n=re.subn(r'(</h2>)(<details class="ed-list">)',lead,text)
    if n!=len(chapters):raise ValueError('Missing chapter opening')
    return text

def edition_stamp(book):
    """Keep the compact readers on the same release as their parent book."""
    head=book.split('</head>',1)[0]
    versions=re.findall(r'<meta name="version" content="(v\d+\.\d+(?:\.\d+)?)">',head)
    dates=re.findall(r'<meta name="date" content="([\d-]+)">',head)
    if len(versions)!=1 or len(dates)!=1:
        raise ValueError('Rebuild the book with an edition version and date.')
    version,iso=versions[0],dates[0]
    stamp=date.fromisoformat(iso).strftime('%d %B %Y').lstrip('0')
    label=f'{version} · {stamp}'
    cover=book.split('<header class="ed-title">',1)[1].split('</header>',1)[0]
    if (version not in cover or f'<time class="ed-date" datetime="{iso}">{stamp}</time>' not in cover
            or f'<title>Primorial Theory · {label}</title>' not in head):
        raise ValueError('The cover and HTML metadata must agree on version and date.')
    return label,f'<meta name="version" content="{version}">\n<meta name="date" content="{iso}">'


def compose(source):
    rows,refs=lines()
    from formulas import Formulas
    from citations import route
    text=route(source.read_text())
    formulas=Formulas(text)
    text=splice(text,'</style>',(HERE/'reader.css').read_text()+'</style>')
    scripts='\n'.join((HERE/f).read_text() for f in ('lab.js','finoga.js','profiles.js','scans.js','choices.js','signs.js','labels.js','gap.js','horizon.js','sieve.js','widths.js','factors.js','partners.js','indices.js','prices.js','exchange.js','plane.js','records.js','robin-exchange.js','rates.js','digits.js','moments.js','terminal.js','budget.js','seat.js'))
    text=splice(text,'</body>','<script>'+scripts+'</script></body>')
    text=splice(text,'Books I–IX &nbsp; · &nbsp; ','From perfect Haar to micro-Haar &nbsp; · &nbsp; Books I–IX &nbsp; · &nbsp; ')
    text=splice(text,'<nav aria-label="Begin reading">','<nav aria-label="Begin reading"><a href="#census">Maxwell’s demon</a><a href="#finoga">FINOGA</a><a href="#lab">Try a window</a><a href="#layer-census">The layers</a><a href="#giants">The Giants</a><a href="#atlas">Discrepancy atlas</a>')
    text=splice(text,'<a href="#contents">Contents</a><a href="#theorems">','<a href="#atlas">Charts</a><a href="#contents">Contents</a><a href="#theorems">')
    text=re.sub(r' That is why this book bears the version number .*?change the map of the book\.', '',text,count=1)
    text=text.replace(', as corrected in ISO.U02','').replace('The manuscript’s larger Legendre window','The larger Legendre window')
    text=text.replace("With the manuscript's ","With ").replace('The three manuscript conjectures','Three conjectures')
    # The source concordance remains in the working files. The reader needs subject routes.
    begin=text.index('<section class="eb-index" id="provenance"')
    end=text.index('</section>',begin)
    prov=text[begin:end]
    prov=re.sub(r'<p>.*?</p>|<div class="eb-locator">.*?</div>','',prov,flags=re.S)
    prov=re.sub(r'(<div class="eb-label">[^<]+) · (?:historical|checked|qualified|translated|qualification|translation)</div>',r'\1</div>',prov)
    prov=prov.replace('The revised research programme','Research programme').replace('Sources and parallel passages','Thematic concordance')
    text=text[:begin]+prov+text[end:]
    def additions(m):
        return m[0]+backlinks(refs.get(m[1],[]))
    text=re.sub(r'<article [^>]*id="(Q\d\d|CH\d\d\.[A-Z]+\d+)"[^>]*>',additions,text)
    # Resolve the original locations once. Assemble in document order so
    # every insert stays with its result without repeatedly copying the book.
    positions={}
    for m in re.finditer(r'<article class="pt-result (?:proved|conditional|open)" id="(CH\d+\.[A-Z]+\d+)"',text):
        assert m[1] not in positions,m[1]
        positions[m[1]]=text.index('</article>',m.end())+len('</article>')
    inserts={}
    for path in sorted((HERE/'Inserts').glob('CH*.md')):
        end=positions[path.stem]
        raw=path.read_text()
        # A heading touching the previous paragraph is ordinary text in Pandoc.
        headings=re.findall(r'^### ([A-Z]+\.[A-Z]+\d{3}) · ',raw,re.M)
        body=formulas.render(path,convert(raw))
        assert headings==re.findall(r'<h3 id="([A-Z]+\.[A-Z]+\d{3})">',body),(path,headings)
        body=body.replace('<table','<div class="ax-tbl" tabindex="0"><table').replace('</table>','</table></div>')
        body=re.sub(r'src="(\.\./(?:Figures|Portraits)/[^"]+)"',img,body)
        if path.stem=='CH08.THM011':
            body+=certificate('launch-swap-certificate','Compare the height exchange and enclose its limiting constant',HERE/'Checks/launch_swap.py')
        if path.stem=='CH09.THM020':
            body=splice(body,'<!-- seat-lab -->',(HERE/'seat.html.in').read_text())
            body+=certificate('seat-certificate','Ternary schedules, carries and exact forward steps',HERE/'Checks/seats.py')
            evidence=(HERE/'Checks'/'seats.lean').read_text()
            body+='<details class="ax-lean"><summary>Lean · local arithmetic of the schedule</summary><p>These checks cover order, valuation margins and the common expenditure. The full phase argument uses the factorization above.</p><pre>'+escape(evidence)+'</pre></details>'
        if path.stem=='CH09.THM010':
            body+=certificate('carrier-certificate','Birth potentials and exact carrier tests',HERE/'Checks/carriers.py')
        if path.stem=='CH10.THM002':
            body+=certificate('gain-certificate','Check the digit swap and entropy bounds on integer rows',HERE/'Checks/gain.py')
            body+='<details class="ax-lean" id="exchange-book-four"><summary>Lean · the trit calculation and related exchanges in this book</summary><pre>'+escape((HERE/'Checks/book_four.lean').read_text())+'</pre></details>'
        if path.stem=='CH11.COR007':
            body+=certificate('balance-certificate','Ancestor laws and exact arithmetic examples',HERE/'Checks/balances.py')
            body+=certificate('ancestor-certificate','Check the ancestor ratios and the exchanged bits',HERE/'Checks/ancestor.py')
        if path.stem=='CH12.PROP008':
            body+=certificate('ray-exchange-certificate','Verify reversals, adjacent exchanges and all three comparisons on the prime row',HERE/'Checks/ray_exchange.py')
            body+='<p><a href="#exchange-book-four">Lean checks for the three comparisons</a></p>'
        if path.stem=='CH14.THM001':
            body+=certificate('fold-certificate','Check the two mirrors, the boundary sums and the physical guarantees',HERE/'Checks/fold.py')
            body+='<details class="ax-lean" id="fold-lean"><summary>Lean · the wrap, the signed edge sum and the physical row</summary><pre>'+escape((HERE/'Checks/fold.lean').read_text())+'</pre></details>'
        if path.stem=='CH15.LEM004':
            body+=certificate('vote-certificate','Replay the two branches and the signed boundaries at 210',HERE/'Checks/vote.py')
        if path.stem=='CH18.THM002':
            body+=certificate('spin-label-certificate','Check the four label choices and both divisor populations',HERE/'Checks/charged_labels.py')
        if path.stem=='CH18.COR003':
            body+=certificate('spin-cost-certificate','Compare the old and new columns under both conventions',HERE/'Checks/spin_cost.py')
            body+='<details class="ax-lean" id="spin-cost-lean"><summary>Lean · the triangle, column totals and divisor weights</summary><pre>'+escape((HERE/'Checks/spin_cost.lean').read_text())+'</pre></details>'
        if path.stem=='CH23.THM031':
            body+=certificate('split-certificate','Check the two-label optimum and the guarantees at 19, 23 and 41',HERE/'Checks/split.py')
        if path.stem=='CH24.LEM008':
            body+=certificate('role-certificate','Measure the exchange on two residue tables',HERE/'Checks/role.py')
            body+='<details class="ax-lean"><summary>Lean · the overlap and the rate comparison</summary><pre>'+escape((HERE/'Checks/role.lean').read_text())+'</pre></details>'
        if path.stem=='CH25.THM005':
            body+=certificate('profile-certificate','Replay the translated Goldbach counts and check the profile',HERE/'Checks/profile.py')
            body+='<details class="ax-lean"><summary>Lean · coordinates, exponents and the five shifts</summary><pre>'+escape((HERE/'Checks/profile.lean').read_text())+'</pre></details>'
        if path.stem=='CH27.COR011':
            body+=certificate('answer-certificate','Check every order and recover all twenty-four empty windows',HERE/'Checks/answer.py')
            body+='<details class="ax-lean"><summary>Lean · the marked path, two directions and the split at nineteen</summary><pre>'+escape((HERE/'Checks/answers.lean').read_text())+'</pre></details>'
        if path.stem=='CH24.COR007':
            body+=certificate('colour-certificate','Paired weights and the finite mass bounds',HERE/'Checks/ch24.py')
        if path.stem=='CH24.CONJ002':
            body+=certificate('late-certificate','The late population at eleven trits',ROOT/'Certificates/ch24_frontier.py')
        if path.stem=='CH20.LEM006':
            body=splice(body,'<!-- horizon-lab -->',(HERE/'horizon.html.in').read_text())
            evidence=(HERE/'Checks'/'horizon.lean').read_text()
            body+='<details class="ax-lean"><summary>Lean · pair counts and finite variance</summary><p>The integer identities check the balanced counts, the two-term union bound per point and the variance given the histogram at thirteen.</p><pre>'+escape(evidence)+'</pre></details>'
        if path.stem=='CH17.THM001':
            from Checks.arc import curve
            data=[[str(x) for x in word] for _,word in curve()[42:]]
            lab=splice((HERE/'gap.html.in').read_text(),'GAP_WEIGHTS',json.dumps(data,separators=(',',':')))
            body=splice(body,'<!-- gap-lab -->',lab)
            evidence=(HERE/'Checks'/'arc.lean').read_text()
            body+='<details class="ax-lean"><summary>Lean · the six sites and the price comparison</summary><p>The six inequalities refer to the displayed coefficients after clearing rational denominators. The real polynomial argument follows by addition.</p><pre>'+escape(evidence)+'</pre></details>'
        if path.stem=='CH14.LEM001':
            evidence=(HERE/'Checks'/'flow.lean').read_text()
            body+='<details class="ax-lean"><summary>Lean · cut and rounding inequalities</summary><p>The integer statements check inequalities after clearing denominators. The last comparison verifies the numerical constant in <a href="#TILT.COR001">the cylinder bound</a>.</p><pre>'+escape(evidence)+'</pre></details>'
        def proof_nav(m):
            anchor,heading=m.groups()
            return (f'<h3 id="{anchor}" data-find="{escape(unescape(heading))}">{heading}</h3>'
                    +f'<div class="ax-kicker"><a href="#{path.stem}">Following {path.stem}</a></div>'
                    +backlinks(refs.get(anchor,[])))
        body=re.sub(r'<h3 id="(\w+\.[A-Z]+\d+)">([^<]+)</h3>',proof_nav,body)
        inserts[end]='<section class="ax-text ax-supp">'+body+'</section>'
    for ch,key,raw in supplements():
        end=text.index(f'</section><!-- end {ch} -->')
        turn=text.rindex('<nav class="pt-turn"',0,end)
        body=convert(raw).replace('<table','<div class="ax-tbl" tabindex="0"><table').replace('</table>','</table></div>')
        labels=re.findall(r'^\| \[.*?\]\(#([A-Z0-9.]+)\)(?: · [A-Za-z]+)? \|',raw,re.M)
        rendered=re.findall(r'<td[^>]*>\s*<a href="#([A-Z0-9.]+)">',body)
        assert labels==rendered,(ch,labels,rendered)
        more=f'<section class="ax-text ax-supp">{body}<a href="#atlas">All discrepancy charts ↑</a></section>'
        assert turn not in inserts,ch
        inserts[turn]=more
    pieces=[]
    start=0
    for end,block in sorted(inserts.items()):
        pieces.extend((text[start:end],block))
        start=end
    pieces.append(text[start:])
    text=''.join(pieces)
    del pieces, inserts
    for name in ('Tensor','Pivots','Digits','Stride','Law','Faces','Parking','Encoding','Wide','Precision','Layers','Sieve','Stability','Tariffs','Signs','Thinning','Labels','Progressions','Fluctuations','Witness','Weights','Powers','Moments','Budget','Prices','Cells','Scans','Choices','Exchange','Static','Terminal','Shifts','Readings','Partners','Heights','Orders','Alignment','Reuse','Zero','Factors','Indices','Matching','Orientations','Compatibility','Forest','Robin','Exponents','Recursion','Optima','Harmonics','Bands','Profiles'):
        ch={'Tensor':'01','Digits':'02','Stride':'02','Law':'02','Encoding':'20','Pivots':'01','Wide':'20','Precision':'20','Faces':'02','Parking':'20','Layers':'21','Sieve':'23','Stability':'25','Tariffs':'25','Signs':'25','Thinning':'25','Labels':'25','Progressions':'25','Fluctuations':'25','Witness':'25','Weights':'25','Powers':'25','Moments':'25','Budget':'25','Prices':'25','Cells':'25','Scans':'25','Choices':'25','Exchange':'25','Static':'25','Terminal':'25','Shifts':'25','Readings':'25','Partners':'25','Heights':'25','Orders':'25','Alignment':'25','Reuse':'25','Zero':'25','Factors':'25','Indices':'25','Matching':'25','Orientations':'25','Compatibility':'25','Forest':'26','Robin':'26','Exponents':'26','Recursion':'26','Optima':'26','Harmonics':'26','Bands':'26','Profiles':'27'}[name]
        mark=f'<section class="pt-reading ed-chapter" id="CH{ch}"'
        text=splice(text,mark,chapter(name,refs,formulas)+'\n'+mark)
    marker='<article id="foreword"'
    text=splice(text,marker,chapter('Census',refs,formulas)+chapter('Finoga',refs,formulas)+chapter('Giants',refs,formulas)+chapter('Transport',refs,formulas)+chapter('Blowout',refs,formulas)+marker)
    # Keep the atlas one link away without interrupting the opening with every row.
    text=splice(text,'</main>',index(rows)+'</main>')
    text=splice(text,'<div class="eb-head" id="toc">',header_links()+'<div class="eb-head" id="toc">')
    # The Forest is a Book IX application between the two numbered chapters.
    next_chapter='<li><a href="#CH26"><span>26</span>'
    forest_toc=(
        '<li class="ax-forest-toc"><a href="#forest"><span>MF</span>'
        '<span>The Mersenne Forest</span></a>'
        '<a href="#forest-adapter"><strong>Primorial adapter</strong>'
        'Testing the existence of <i>k</i>-multiperfect numbers up to a given bound</a></li>\n')
    text=splice(text,next_chapter,forest_toc+next_chapter)
    formulas.verify()
    from dependencies import navigation
    proof_links=navigation()
    def proof_inputs(m):
        return m[0]+proof_links.pop(m[1],'')
    text=re.sub(r'<h[3-6] id="([A-Z]+\.[A-Z]+\d{3})"[^>]*>[^<]+</h[3-6]>'
                r'(?:<div class="ax-kicker">.*?</div>)?<nav class="ax-links"[^>]*>.*?</nav>',
                proof_inputs,text)
    if proof_links:
        raise ValueError(('Missing proof links',list(proof_links)))
    return chapter_routes(text)

def verify(s):
    ids=Counter(re.findall(r'\bid="([^"]+)"',s))
    links=re.findall(r'\bhref="#([^"]+)"',s)
    issues=[k for k,n in ids.items() if n>1]
    missing=sorted(set(links)-ids.keys())
    if issues or missing:raise ValueError((issues[:30],missing[:60]))
    assert 'v.0.1' not in s and 'That is why this book bears' not in s
    assert not re.findall(r'<(?:img|script)\b[^>]*\bsrc="(?!data:)',s)
    print(len(ids),'unique anchors,',len(links),'resolved links,',sum(k.startswith('chart-') for k in ids),'chart rows.')
    print('Native math:',s.count('<math '),'Unconverted notation:',s.count('class="math inline"')+s.count('class="math display"'))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--reuse-base',action='store_true',help='Use an already validated local base build')
    opts=p.parse_args()
    BUILD.mkdir(exist_ok=True)
    src=BUILD/'Source.html'
    if not opts.reuse_base:
        subprocess.run([sys.executable,'-B',str(ROOT/'Tools/edition_reader.py'),str(src)],cwd=ROOT,check=True)
    s=compose(src)
    edition_stamp(s)
    verify(s)
    tmp=BUILD/'candidate.tmp'
    tmp.write_text(s)
    tmp.replace(BUILD/'Primorial_Theory.html')
