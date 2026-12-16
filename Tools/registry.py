"""Approved briefs, numbered source material, research records and dependency checks."""
from collections import Counter
import csv
from graphlib import TopologicalSorter
import json
import re
from corpus import ROOT, SOURCES, D, RANGES, sha, archive_view, plain, first, require, serial, table

def read_table(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def expand(groups):
    ids=[]
    for group in groups.split():
        key,ranges=group.split(':')
        for pack in ranges.split(','):
            if pack[0].isalpha():
                ids.append(key+'.'+pack)
                continue
            ends=pack.split('-')
            ids += [key+'.'+RANGES[key][0]+f'{i:02}' for i in range(int(ends[0]),int(ends[-1])+1)]
    return ids

# Keep later plans outside the transcription and the frozen 24-brief registry.
PLANNED_CONTINUATION = r"""<a id="planned-continuation"></a>

## Planned continuation · Chapters 25–27

The [grand roadmap](GRAND_ROADMAP.md) gives the audit and numbered plan for the single-file edition. The original eight books end with Chapter 24. The [edition index](Ledger/edition.json) includes a continuation chapter when its manuscript begins. The [status page](ROADMAP_STATUS.md) records progress within each chapter.

### CH25 · Arithmetic volumes and the cost of a counterexample

For each conjecture, identify the candidate volume, the Haar reference, the deviation a failure would force and the information cost of that event. State when the costs can accumulate. Follow the [six-part plan](Sessions/026.md) with the [Sierpiński and Egyptian-fraction addendum](Sessions/026.1.md).

| Instalment | Question |
|---|---|
| I | What would a last twin prime pair force on the entire translated window? |
| II | How do Goldbach barycentres, Sophie Germain pairs and consecutive gaps in Polignac’s conjecture change the sieve? |
| III | How do the four Landau problems fit together, from gaps between squares to prime values of polynomials? |
| IV | How does the period-24 cover for the prime Sierpiński coefficient $k=271129$ compare with Proth rows and the Pierpont exponent plane? |
| V | How do opposite divisor residues test the Erdős–Straus and Sierpiński unit fractions? How does the signed three-cube test depend on height? |
| VI | What does a compulsory factor hit cost for Mersenne and Fibonacci numbers? Which bounds extend to other strong divisibility sequences? |

### CH26 · Riemann, Robin and the layers of a primorial

The [chapter plan](Sessions/027.md) starts with Robin’s criterion for $n>5040$. Express each Euler factor of $\sigma(n)/n$ as a finite train of ones in its prime base. Organize superabundant records into nested primorial layers and compare the gain from each extra digit with its cost in $\log n$.

Specify the arithmetic volume and its Haar measure. Recover the exact divisor sum, then compare the error in the prime product with the loss from truncating the digit trains and the change in the size threshold. The prime number theorem gives $\log(p\#)\sim p$. The Riemann hypothesis requires the strict sign of the full comparison at every required input.

### CH27 · The Primorial Conjecture and Primorial Logic

The [preparation](Sessions/028.md) asks whether every logical question admits an arithmetic volume whose Haar measure gives the negentropy required by each answer. Begin with a pair of complementary costs. Derive a continuous degree of truth from counting and preserve the joint events needed by the logical connectives.

Use two readings of the same prime coordinates to compare continuous range with exact recovery of the witness set. Recover first-order quantifiers by ordered limits and test which costs survive changes of presentation. Separate the countable construction from the conjecture that a question can determine its own arithmetic experiment.

Close with [Primorial Logic](Sessions/028.1.md). Read successive arithmetic refinements as a filtration, track how the symmetry of the unresolved addresses shrinks and distinguish a conditional measure of truth from an answer stable under every continuation. Compare this proposal with Woodin’s work on invariance under forcing."""

def continuation(approved):
    """Only live chapters belong here. The archived jobs keep their original provenance."""
    extra=json.loads((ROOT/'Tools/continuation.json').read_text(encoding='utf-8'))
    require(isinstance(extra,list) and extra,'Missing continuation chapters')
    earlier={row['id'] for row in approved}
    for n,row in enumerate(extra,len(approved)+1):
        ch=row['id']
        require(ch==f'CH{n:02}' and f'### {ch} · {row["title"]}\n' in PLANNED_CONTINUATION,
                'Continuation order or title '+ch)
        require(row['brief'].strip() and set(row['planned_inputs'])<=earlier,'Continuation scope or inputs '+ch)
        sessions=row['sessions']
        require(sessions and len(set(sessions))==len(sessions) and all(
            re.fullmatch(r'\d{3}(?:\.\d+)?',s) and (ROOT/f'Sessions/{s}.md').is_file()
            for s in sessions),ch+' preparation sessions')
        row.update(book='IX',book_name='Arithmetic volumes, counterexamples and truth')
        earlier.add(ch)
    return extra

def continuation_brief(row):
    refs=[f'[{"Chapter plan" if n==0 else "Addendum"}](../Sessions/{s}.md)' for n,s in enumerate(row['sessions'])]
    refs+=['[Roadmap](../GRAND_ROADMAP.md)','[Notation](../Foundations/NOTATION.md)',
           '[Ledger](../THEOREM_LEDGER.md)','[Audit](../PROOF_AUDIT.md)']
    return '\n'.join([f'# {row["id"]} · {row["title"]}','',f'Book {row["book"]} · {row["book_name"]}','',
                      ' · '.join(refs),'','## Scope','',row['brief'].strip(),'',
                      '<!-- END OF BRIEF -->','','## Manuscript','',''])

def plans(turns,items,out):
    content=turns['12']
    expected=['I']*3+['II']*3+['III']*3+['IV']*3+['V']*3+['VI']*4+['VII']*3+['VIII']*2
    books={x[1]:x[2] for x in re.finditer(r'<h1>Book ([IVX]+) — (.*?)</h1>',content)}
    require(list(books)==list(dict.fromkeys(expected)),'Book sequence')
    starts=list(re.finditer(r'<h3 id="prompt-(\d+)"><span class="prompt-no">(\d+)</span> (.*?)</h3>',content,D))
    require(len(starts)==24,'Prompt total')
    prompt1=first(r'(<h2 id="first-prompt">.*?)<p>This roadmap incorporates',content)
    require(prompt1.count('<p>')==6,'Detailed first prompt')
    jobs=read_table('Ledger/routes.tsv')
    require(len(jobs)==24,'Route count')
    result=[]
    for j,(m,job) in enumerate(zip(starts,jobs)):
        key=f'{j+1:02}'
        require(key==m[1]==m[2]==job['chapter'], 'Prompt order '+key)
        book=re.findall(r'<h1>Book ([IVX]+) — ',content[:m.start()])[-1]
        require(book==expected[j], 'Book mismatch '+key)
        end=re.search(r'<h3 id="prompt-|<h1>',content[m.end():]).start()+m.end()
        raw=content[m.start():end]
        body=archive_view(content[m.end():end],35+content[:m.end()].count('<svg '))
        title=archive_view(m[3],0).strip()
        match=re.search(r'\*\*Flagship result:\*\* (.+)',body)
        require(bool(match)==(j<23),'Flagship mismatch '+key)
        goal=match[1].removeprefix('the ').removesuffix('.') if match else 'applications, exact limits and classified inventory'
        inputs=expand(job['source_groups'])
        require(set(inputs)<=items.keys(), 'Unknown route links '+str(set(inputs)-items.keys()))
        require(all(a in turns for a in job['arc'].split()),'Missing archive reference')
        result.append(dict(id='CH'+key,book=book,book_name=books[book],title=title,objective=goal,
            source_anchor='prompt-'+key,source_sha256=sha(raw.encode()),brief=body,
            detailed=archive_view(prompt1,38) if j==0 else '',sections=job['arc'].split(),
            sources=inputs,planned_inputs=['CH'+a for a in job['uses_chapters'].split()],audit=job['audit_question']))
    require(set().union(*(set(x['sources']) for x in result))==items.keys(),'Unrouted result')
    TopologicalSorter({x['id']:x['planned_inputs'] for x in result}).prepare()
    require(all(t in [y['id'] for y in result[:n]] for n,x in enumerate(result) for t in x['planned_inputs']), 'Planning order')
    out['Ledger/roadmap.json']=serial(result)
    # Editions extend the approved list without modifying the source transcription.
    extra=continuation(result)
    edition=result+extra
    index=[]
    for row in edition:
        origins=([f'Sessions/{s}.md' for s in row['sessions']] if 'sessions' in row
                 else [SOURCES['ARC']+'#'+row['source_anchor']])
        index.append(dict(id=row['id'],book=row['book'],book_name=row['book_name'],title=row['title'],
                          path=f'Chapters/{row["id"]}.md',origins=origins,planned_inputs=row['planned_inputs']))
    out['Ledger/edition.json']=serial(index)
    lines=['# Primorial Theory · Master roadmap','',
        'The approved programme asks how closely a finite arithmetic population can approach Haar equilibrium at a specified resolution. Its main tests are arithmetic volumes, the Legendre window $(p,p^2]$, progressions and cancellation by cooperating symmetries.','',
        '[Section 12 in full](Archive/S12.md) · [Approval in §13](Archive/S13.md) · [Original with MathML]('+SOURCES['ARC']+'#s12) · [Audit](PROOF_AUDIT.md)','',
        'The first 24 chapters open with their approved briefs. CH01 also carries the expanded first assignment. Book IX follows the later session plans. The [ledger](THEOREM_LEDGER.md) records evidence separately. The earlier outlines in §§03 and 06 are preserved in the archive.','',
        '| Book | Chapters | Subject |','|---|---|---|']
    for b,title in {x['book']:x['book_name'] for x in edition}.items():
        chapters=[x['id'] for x in edition if x['book']==b]
        lines.append('| '+b+' | '+' · '.join(f'[{c}](Chapters/{c}.md)' for c in chapters)+' | '+title+' |')
    lines+=['',PLANNED_CONTINUATION,'','## Complete approved text','',
        'The following transcription includes the question, all eight book introductions and chapter briefs, the sequence table, the five prospective results and the detailed first assignment. It preserves the wording of the archive.','',
        '**User**\n\n'+out['Archive/S12.md'].split('**User**\n\n',1)[1].replace('../Figures/','Figures/')]
    out['ROADMAP.md']='\n'.join(lines)
    return edition

def link(item,base=''):
    return f'[{item["id"]}]({base}{SOURCES[item["source"]]}#{item["anchor"]})'

def chapter_plan(row,items):
    if 'sessions' in row:
        return continuation_brief(row)
    ch=row['id']
    ls=[f'# {ch} · {row["title"]}','',f'Book {row["book"]} · {row["book_name"]}','',
        f'[Approved brief](../{SOURCES["ARC"]}#{row["source_anchor"]}) · [Roadmap](../ROADMAP.md) · [Notation](../Foundations/NOTATION.md) · [Ledger](../THEOREM_LEDGER.md) · [Audit](../PROOF_AUDIT.md)','',
        '## Approved scope','',row['brief'].strip(),'']
    if row['detailed']:
        ls.extend([row['detailed'].strip(),''])
    ls+=['## Editorial notes','',row['audit'],'',
        '**Conversation**  '+' · '.join(f'[§{x}](../Archive/S{x}.md)' for x in row['sections']),'']
    if row['planned_inputs']:
        ls+=['**Related earlier chapters**  '+' · '.join(f'[{c}]({c}.md)' for c in row['planned_inputs']),'']
    ls+=['| Source | Results to consult |','|---|---|']
    for k in RANGES:
        refs=[link(items[u],'../') for u in row['sources'] if items[u]['source']==k]
        if refs:ls.append(f'| {k} | '+', '.join(refs)+' |')
    ls+=['','The links are reading assignments. Record every proof dependency by result ID when a claim is used.','','<!-- END OF BRIEF -->','','## Manuscript','','']
    return '\n'.join(ls)

def backlog(turns,out):
    index={}
    for n in range(1,12):
        ident=f'{n:02}'
        sec=turns[ident]
        hs=list(re.finditer(r'<h[1234]\b[^>]*>(.*?)</h[1234]>',sec,D))
        for j,h in enumerate(hs):
            title=archive_view(h[1],0).strip()
            key=f'ARC.S{ident}.{j:02}'
            kind='reconstruction' if n<3 else 'historical outline' if (n==3 and j==16) or (n==6 and j<=5) else 'discussion'
            if (n==7 and j in [3,4]) or (n==8 and j==1):
                kind='CCT audit required'
            if n==8 and j in (4,5,6,7):kind='check conditional steps'
            text=sec[h.start():hs[j+1].start() if j+1<len(hs) else len(sec)]
            index[key]=dict(section=ident,heading=title,role=kind,fragment_sha256=sha(text.encode()))
    out['Ledger/discussion.json']=serial(index)
    return index

def build_ledger(items,jobs,discussions,assets,out):
    claims=json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8'))
    require(isinstance(claims,list),'Claims must be an array')
    edges=[(i,x,'declared','Source dependency line') for i,m in items.items() for x in m['declared']]
    for r in read_table('Ledger/reading-links.tsv'):
        require(r['basis'] in ('explicit','inferred') and r['note'] and r['result'] in items and r['uses'] in items,'Bad reading link')
        edges.append(tuple(r[h] for h in ('result','uses','basis','note')))
    require(len({(i,x) for i,x,b,_ in edges})==len(edges),'Double edge')
    graph={key:[] for key in items}
    for i,x,_,_ in edges:
        require(x in items and i in items,'Unknown source dependency')
        graph[i].append(x)
    list(TopologicalSorter(graph).static_order())
    out['Ledger/source-results.json']=serial(items)
    out['Ledger/source-edges.tsv']=table([['result','uses','basis','note']]+edges)
    path_for={x[0]:x[4] for x in assets}
    grouped={j['id']:[] for j in jobs}
    live={j['id'] for j in jobs if 'sessions' in j}
    body={}
    for j in jobs:
        key=j['id']
        p=ROOT/f'Chapters/{key}.md'
        brief=chapter_plan(j,items)
        scope='continuation' if key in live else 'approved'
        require(p.is_file() and p.read_text(encoding='utf-8').startswith(brief),f'{key} missing or {scope} brief changed')
        body[key]=p.read_text(encoding='utf-8')[len(brief):]
    ids=[c['id'] for c in claims]
    require(len(set(ids))==len(ids),'Duplicate claim')
    status={c['id']:c['status'] for c in claims}
    audit=(ROOT/'PROOF_AUDIT.md').read_text(encoding='utf-8')
    for c in claims:
        i=c['id']
        ch=i[:4]
        require(ch in grouped and re.fullmatch(r'CH\d\d\.(DEF|LEM|THM|COR|PROP|CONJ|EX|OBS)\d{3}',i),i+' ID')
        segment=body[ch].split('### '+i+' ',1)
        require(len(segment)==2 and segment[1].split('\n### ',1)[0].strip(),i+' missing text')
        part=segment[1].split('\n### ',1)[0]
        if c['status'] in ('proved','conditional'):
            require(all(x in part.lower() for x in ('statement','proof','plain english','example')),i+' missing proof or explanation')
        require(c['status'] in {'draft','proved','conditional','open','finite','corrected','withdrawn','definition'},i+' status')
        require(i in body[ch] and i in audit and all(c[x] for x in ('title','hypotheses','review','lean_status')),i+' missing record')
        require(c['lean_status'] in {'proposed','partial','checked','none'},i+' Lean status')
        require(all(s in items or s in discussions for s in c['sources']),i+' unknown provenance')
        require(all(k in status for k in c['uses']),i+' undeclared manuscript dependency')
        if c['status']=='proved':
            require(all(status[x] in {'proved','definition'} for x in c['uses']),i+' depends on unresolved claim')
        if c['status'] in ('proved','conditional'):
            require(c['figures'] and c['lean'] and c['lean_status']!='none',i+' missing assets')
        for a in c['figures']+c['lean']+c['certificates']:
            p=(ROOT/a).resolve()
            require(ROOT in p.parents and p.is_file(),i+' missing or invalid '+a)
        if ch in live or ch in {'CH01','CH02','CH03','CH04','CH05','CH06','CH07','CH08','CH09','CH10','CH11','CH12','CH13','CH14','CH15','CH16','CH17','CH18','CH19','CH20','CH21','CH22','CH23','CH24'}:
            excerpts=re.findall(r'^```lean\n(.*?)\n```$',part,re.S|re.M)
            if c['status'] in ('proved','conditional','open'):
                require(excerpts,i+' missing inline Lean excerpt')
            units=[(ROOT/a).read_text(encoding='utf-8') for a in c['lean'] if a.startswith('Lean/Checked/') and a.endswith('.lean')]
            require(all(code.strip() and any(code in u for u in units) for code in excerpts),
                    i+' excerpt differs from assigned Lean source')
        if c['lean_status']=='checked':
            require(c['lean'] and all(x.startswith('Lean/Checked/') for x in c['lean']),i+' compiler scope')
        if c.get('supersedes'):
            require(c['supersedes'] in status and c['supersedes']!=i,i+' superseded ID')
        grouped[ch].append(c)
    list(TopologicalSorter({c['id']:c['uses'] for c in claims}).static_order())
    for ch,s in body.items():
        used=re.findall(r'^### (CH\d\d\.[A-Z]+\d{3})\b',s,re.M)
        require(ch not in live or used,ch+' has no manuscript records')
        require(Counter(used)==Counter(c['id'] for c in grouped[ch]),ch+' registered headings')
    counts=Counter(b for _,_,b,_ in edges)
    led=['# Primorial Theory · Theorem dependency ledger','',
         '[Proof audit](PROOF_AUDIT.md) · [Shared notation](Foundations/NOTATION.md) · [Master roadmap](ROADMAP.md) · [Record format](Templates/README.md)','',
         '## Manuscript claims','',
         'The live claim register is [claims.json](Ledger/claims.json). Each dependency points from the result to the claim it uses. The [forward references](Foundations/Edition/forward.tsv) give the outward and return routes, including the retired comparison. Imported references identify provenance. Only an explicit manuscript review can change the proof status.','']
    if not claims:
        led+=['Initialization only. No research claim has been signed off. [Three compiled checks](Lean/README.md) cover specific steps of GEN.P01 and a finite example.','']
    else:
        led+=['| ID | Claim | Status | Uses | Lean |','|---|---|---|---|---|']
        for c in claims:
            i=c['id']
            led.append(f'| [{i}](Chapters/{i[:4]}.md) | {c["title"]} | {c["status"]} | {", ".join(c["uses"]) or "—"} | {c["lean_status"]} |')
    led+=['','## Approved objectives','',
          'The proposed reading order below is editorial. A chapter link carries no proof status. CH24 is a synthesis. CH01–CH23 each have a named prospective result.','',
          '| Chapter | Objective | Planned inputs | Registered claims |','|---|---|---|---:|']
    for row in jobs:
        if row['id'] in live:continue
        ch=row['id']
        led.append(f'| [{ch}](Chapters/{ch}.md) | {row["objective"]} | {", ".join(row["planned_inputs"]) or "—"} | {len(grouped[ch])} |')
    led+=['','## Book IX · Continuation','',
          'The [edition index](Ledger/edition.json) records the source of each brief. Session plans establish scope. The claim register gives proof status.','',
          '| Chapter | Preparation | Planned inputs | Registered claims |','|---|---|---|---:|']
    for row in jobs:
        ch=row['id']
        if ch in live:
            refs=' · '.join(f'[{s}](Sessions/{s}.md)' for s in row['sessions'])
            led.append(f'| [{ch}](Chapters/{ch}.md) | {refs} | {", ".join(row["planned_inputs"]) or "—"} | {len(grouped[ch])} |')
    led+=['','## Source results','',
          f'The [source inventory](Ledger/source-results.json) preserves all {len(items)} indexed entries and byte locations. The [dependency table](Ledger/source-edges.tsv) records {counts["declared"]} edges declared by DIA and ISO, {counts["explicit"]} explicit links in other proofs and {counts["inferred"]} inferred reading links. An empty cell indicates no link recorded. The source graph is acyclic. Its edges still need mathematical review.','',
          'All entries below have intake status **imported**. Original labels describe the source’s own scope. PFM and DIA both use L-numbers. ISO’s references to the previous harvest refer to PFM. VX is counted once, including its eleven lemmas, one corollary and two theorems. VX code and figures link at section level.','']
    for k in RANGES:
        led+=['### '+k,'','| Result | Title | Source label | Inputs | Section assets |','|---|---|---|---|---|']
        for key,m in items.items():
            if m['source']!=k:continue
            objs=' · '.join(f'[{x}]({path_for[x]})' for x in m['section_assets'])
            led.append(f'| {link(m)} | {m["title"]} | {m["designation"]} | {", ".join(graph[key]) or "—"} | {objs or "—"} |')
        led+=['']
    led+=['## Conversation developments','','[Full conversation index](Archive/README.md) · [Heading inventory](Ledger/discussion.json)','',
          'These locators preserve the unnumbered arguments in §§01–11, including earlier roadmaps. Each label is a heading in the supplied conversation. A heading may contain several mathematical claims.','',
          '| ID | Original heading | Intake |','|---|---|---|']
    for key,m in discussions.items():
        led.append(f'| [{key}](Archive/S{m["section"]}.md) | {m["heading"]} | {m["role"]} |')
    rates=read_table('Ledger/rate-inputs.tsv')
    g={x:[] for x in discussions}
    appendix=['## Conditional uses of the CCT rate','',
        'These links identify the exact steps affected by the [CCT audit](PROOF_AUDIT.md). They are separate from the imported compendium graph.','',
        '| Discussion | Proposed input | Scope of dependence |','|---|---|---|']
    for edge in rates:
        a,b,note=edge['result'],edge['uses'],edge['scope']
        require(a in discussions and b in discussions and note,'Invalid CCT link')
        g[a].append(b)
        appendix.append(f'| [{a}](Archive/S{a[5:7]}.md) | [{b}](Archive/S{b[5:7]}.md) | {note} |')
    list(TopologicalSorter(g).static_order())
    if all(status.get(k)=='proved' for k in ('CH05.THM001','CH05.THM002','CH05.COR002')):
        appendix[2:2]=['**Chapter 5 review.** [The two angular estimates](Chapters/CH05.md) establish the proposed rate in CH05.THM001 and improve it in CH05.THM002. CH05.COR002 supplies uniform spin confinement with the complete odd-prime denominator. The labels below record intake status. The imported applications retain their separate proof obligations.','']
    pos=led.index('## Source results')
    led[pos:pos]=appendix+['']
    out['THEOREM_LEDGER.md']='\n'.join(led)+'\n'
    return counts,len(claims)
