#!/usr/bin/env python3
"""Check all sources and derived views, update indexes, or trace a result. No HTML build."""
import argparse
import ast
import shutil
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote
from corpus import ROOT, META, NS, SOURCES, archive, load, import_assets, source_results, require, sha, D, make_svg
from registry import plans, backlog, build_ledger, read_table
from plate import render
import source_register
import source_resolution
import edition_evidence
import edition_register
import navigation

def derived():
    out={}
    src=load()
    assets=import_assets(src,out)
    turns=archive(src,out)
    items=source_results(src,assets)
    edition=plans(turns,items,out)
    plan=json.loads(out['Ledger/roadmap.json'])
    discussions=backlog(turns,out)
    edges,claims=build_ledger(items,edition,discussions,assets,out)
    source_register.derive(src,items,discussions,plan,assets,out)
    source_resolution.derive(out)
    out['Figures/Original/CRT-progression.svg']=render()
    edition_evidence.derive(out)
    edition_register.derive(out)
    navigation.derive(out)
    # Independent byte checks including the canonical VX copy, SVGs and code fragments.
    raw={k:v.encode() for k,v in src.items()}
    for key,text in out.items():
        if key.endswith('.python.txt'):
            ast.parse(text,filename=key)
        if key.endswith('.json.txt'):
            json.loads(text)
    require(out['Certificates/Source/PFM-B030.python.txt']==out['Certificates/Source/VX-B001.python.txt'],'VX code copy')
    for item in items.values():
        chunk=raw[item['source']][item['start_byte']:item['end_byte_exclusive']]
        require(sha(chunk)==item['fragment_sha256'],'Damaged statement '+item['id'])
    counts=Counter(a[3] for a in assets)
    require(counts==dict(svg=207,lean=150,python=6,json=1,output=1,outline=1,**{'html-css':1}),'Asset totals')
    require(sum(len(x['declared']) for x in items.values())==270,'Declared edge count')
    require(len(discussions)==84 and len(plan)==24,'Archive coverage')
    for s in plan:
        require(s['brief'].strip() in out['Archive/S12.md'] and s['title'] in out['ROADMAP.md'],s['id']+' scope')
    require(plan[0]['detailed'].strip() in out['Archive/S12.md'],'First assignment')
    require(all(x['tex'] in out['ROADMAP.md'] for x in json.loads(out['Archive/equations.json']) if x['section']=='12'),'Missing roadmap math')
    require(out['ROADMAP.md'].count('**Flagship result:**')==23,'Goal count')
    return out,items,edges,claims

def write_views(out):
    for name,val in out.items():
        path=ROOT/name
        if path.exists() and path.read_bytes()==val.encode():
            continue
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_name(path.name+'.updating')
        tmp.write_bytes(val.encode())
        tmp.replace(path)
        print('Updated',name)

def check_views(out):
    bad=[k for k,v in out.items() if not (ROOT/k).is_file() or (ROOT/k).read_bytes()!=v.encode()]
    require(not bad,'Missing or changed view(s) '+', '.join(bad[:10])+'. Inspect changes before refresh.')
    expected={row['path'] for row in json.loads(out['Ledger/edition.json'])}
    actual={p.relative_to(ROOT).as_posix() for p in (ROOT/'Chapters').glob('CH*.md')}
    require(actual==expected,'Chapter inventory differs from edition '+str(sorted(actual^expected)))
    for path in ('README.md','AGENTS.md','STATE.md','RECOVERY.md','PROOF_AUDIT.md','THEOREM_LEDGER.md',
                 'Templates/README.md','Foundations/NOTATION.md','Sessions/000.md','Lean/README.md'):
        require((ROOT/path).is_file(),path+' missing')
    for p in (ROOT/'Figures').rglob('*.svg'):
        require(not p.is_symlink(),'Unexpected SVG link')
        s=p.read_text(encoding='utf-8')
        require(ET.fromstring(s).tag=='{'+NS+'}svg' and 'viewBox=' in s,'Invalid standalone SVG '+str(p))
        make_svg(s)
    for p in (ROOT/'Lean/Checked').rglob('*.lean'):
        s=p.read_text(encoding='utf-8')
        require(not re.search(r'\b(sorry|admit|axiom|unsafe)\b',s) and '#print axioms' in s,'Review Lean trust '+str(p))
    for path in (ROOT/'Lean'/'Checked').glob('*.lean'):
        if path.stem=='Boundary':continue  # Intake record is in Lean/README.md.
        report=(ROOT/'Lean'/(path.stem+'.md')).read_text(encoding='utf-8')
        require(sha(path.read_bytes()) in report,path.name+' verification record')
    units=[p.read_text(encoding='utf-8') for p in (ROOT/'Lean/Checked').glob('*.lean')]
    for ch,minimum in (('CH01',13),('CH02',19),('CH03',19),('CH04',28),('CH05',17),('CH06',20),('CH07',28),('CH08',36),('CH09',49),('CH10',31),('CH11',37),('CH12',35),('CH13',33),('CH14',33),('CH15',36),('CH16',35),('CH17',36),('CH18',34),('CH19',35),('CH20',34),('CH21',36),('CH22',37),('CH23',107),('CH24',39),('CH25',140),('CH26',155),('CH27',105)):
        chapter=(ROOT/'Chapters'/(ch+'.md')).read_text(encoding='utf-8')
        snippets=re.findall(r'^```lean\n(.*?)\n```$',chapter,re.S|re.M)
        require(len(snippets)>=minimum and all(any(code in unit for unit in units) for code in snippets),
                ch+' excerpt differs from checked Lean source')
    for folder in ('Archive','Figures/Source','Lean/Source','Certificates/Source'):
        actual={x.relative_to(ROOT).as_posix() for x in (ROOT/folder).rglob('*') if x.is_file() and not x.name.startswith('.')}
        want={k for k in out if k.startswith(folder+'/')}
        require(actual==want,folder+' has a missing or unindexed file')
    require(all(p.parent==ROOT/'Sources' for p in ROOT.rglob('*.html')),'Unexpected HTML output in working project')
    require({p.name for p in (ROOT/'Sources').glob('*.html')}=={v['filename'] for v in META.values()},'Unexpected source HTML')
    require(sha((ROOT/'Lean/Checked/Boundary.lean').read_bytes()) in (ROOT/'Lean/README.md').read_text(encoding='utf-8'),'Boundary.lean record')
    require(sha((ROOT/'Certificates/boundary.py').read_bytes()) in (ROOT/'Lean/README.md').read_text(encoding='utf-8'),'boundary.py record')

def local_links():
    linked=0
    anchors={k:set(re.findall(r'\bid="([^"]+)"',(ROOT/k).read_text(encoding='utf-8'))) for k in SOURCES.values()}
    for p in ROOT.rglob('*.md'):
        text=p.read_text(encoding='utf-8')
        links=re.findall(r'\]\(([^)\s]+)\)',text)+re.findall(r'^\[[^]\n]+\]: (\S+)',text,re.M)
        for link in links:
            if link.startswith(('#','https:','http:','mailto:')):continue
            base,_,anchor=unquote(link).partition('#')
            if not re.search(r'\.(md|json|lean|tsv|svg|txt|py|html)$|/.*|lean-toolchain$',base):continue
            dest=(p.parent/base).resolve()
            require(ROOT in dest.parents and dest.exists(), f'{p.name} unresolved {link}')
            if anchor and base.endswith('.html'):
                require(anchor in anchors[dest.relative_to(ROOT).as_posix()],f'{p.name} anchor {anchor}')
            linked+=1
    return linked

def trace(key):
    data=json.loads((ROOT/'Ledger/source-results.json').read_text(encoding='utf-8'))
    claims=json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8'))
    graph={i:[] for i in data}
    for r in read_table('Ledger/source-edges.tsv'):
        graph[r['result']].append(r['uses'])
    for r in read_table('Ledger/rate-inputs.tsv'):
        graph.setdefault(r['result'],[]).append(r['uses'])
    for c in claims:graph[c['id']]=c['uses']+c['sources']
    require(key in graph or key.startswith('ARC.') and key in json.loads((ROOT/'Ledger/discussion.json').read_text(encoding='utf-8')),'Unknown result')
    if key in data:
        info=data[key]
        print(info['title'],'|',SOURCES[info['source']]+'#'+info['anchor'],'|',info['designation'])
        print('Bytes',info['start_byte'],info['end_byte_exclusive'],'(exclusive)')
        for edge in read_table('Ledger/source-edges.tsv'):
            if edge['result']==key:print(' ',edge['uses'],edge['basis'],edge['note'])
    print('Direct inputs',graph.get(key,[]))
    closure={key}
    while True:
        prev=len(closure)
        closure.update(k for k,deps in graph.items() if any(d in closure for d in deps))
        if prev==len(closure):break
    print('Review downstream',sorted(closure-{key}))
    print('Manuscript chapters',sorted({x[:4] for x in closure if x.startswith('CH')}))
    print('Reading assignments', [j['id'] for j in json.loads((ROOT/'Ledger/roadmap.json').read_text(encoding='utf-8'))
          if set(j['sources']) & closure or any(k.startswith('ARC.') and k[5:7] in j['sections'] for k in closure)])

def history_check():
    """Catch dropped IDs and missing or rewritten session records in an existing checkout."""
    if not (ROOT/'.git').exists() or not shutil.which('git'):
        return
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=ROOT)
    if subprocess.run(['git','rev-parse','--verify','--quiet','HEAD'],cwd=ROOT,stdout=subprocess.DEVNULL).returncode:
        return
    old=json.loads(git('show','HEAD:Ledger/claims.json'))
    now=json.loads((ROOT/'Ledger/claims.json').read_text(encoding='utf-8'))
    dropped={c['id'] for c in old}-{c['id'] for c in now}
    require(not dropped,'Preserve earlier results and supersede by ID '+str(dropped))
    for p in git('ls-tree','-r','--name-only','HEAD','--','Sessions').decode().splitlines():
        require((ROOT/p).is_file() and git('show','HEAD:'+p)==(ROOT/p).read_bytes(),'Log corrections in a new session. Check '+p)

def run_checks(runners,jobs):
    """Keep the original serial behavior or group combined output by completed runner."""
    if jobs==1:
        for runner in runners:
            subprocess.run([sys.executable,'-B',runner],cwd=ROOT,check=True)
        return
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        pending={pool.submit(subprocess.run,[sys.executable,'-B',runner],cwd=ROOT,
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True):runner
                 for runner in runners}
        try:
            for done in as_completed(pending):
                result=done.result()
                print('Checking',pending[done])
                print(result.stdout,end='',flush=True)
                result.check_returncode()
        finally:
            for job in pending:
                job.cancel()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['check','refresh','trace'],nargs='?',default='check')
    parser.add_argument('claim',nargs='?')
    parser.add_argument('--full',action='store_true',help='Also run local Lean, numerical checks and figure reproduction')
    parser.add_argument('--jobs',type=int,default=1,help='Number of independent --full checks to run concurrently (default 1)')
    args=parser.parse_args()
    if args.jobs<1 or (not args.full and args.jobs!=1):
        parser.error('--jobs requires --full and a positive integer')
    history_check()
    out,items,edges,claims=derived()
    if args.action=='refresh':write_views(out)
    check_views(out)
    number=local_links()
    print('PASS  Six source files. Five companion SHA-256 values match ARC §A.')
    print('PASS  Archive with 14 sections, 567 TeX annotations, eight books, 24 briefs, expanded CH01 and approval.')
    edition=json.loads(out['Ledger/edition.json'])
    print(f'PASS  Edition with {len({x["book"] for x in edition})} books and {len(edition)} chapter files.')
    print(f'PASS  {len(items)} source entries, 84 discussion headings, {sum(edges.values())} acyclic links and {claims} manuscript records.')
    print(f'PASS  207 imported SVGs, one HTML bar, 150 Lean text blocks and {number} local links. No manuscript built.')
    if args.action=='trace':
        require(args.claim,'Supply an ID, for example GEN.P01')
        trace(args.claim)
    if args.full:
        sys.stdout.flush()
        runners=('Lean/check.py','Certificates/boundary.py','Certificates/ch01.py',
                       'Certificates/ch01_interaction.py','Certificates/ch01_words.py','Tools/ch01_figures.py',
                       'Certificates/ch02_mirrors.py','Certificates/ch02_algebra.py',
                       'Certificates/ch02_structure.py','Tools/ch02_figures.py',
                       'Certificates/ch03_atlas.py','Certificates/ch03_addresses.py',
                       'Certificates/ch03_blocks.py','Certificates/ch03_clocks.py',
                       'Tools/ch03_figures.py','Certificates/book1_contrasts.py','Certificates/book1_sources.py',
                       'Certificates/ch04_orientation.py','Certificates/ch04_slices.py',
                       'Certificates/ch04_spectra.py','Certificates/ch04_cascade.py',
                       'Certificates/ch04_products.py','Certificates/ch04_wheel.py',
                       'Certificates/ch04_midpoint.py','Certificates/ch04_semicircle.py',
                       'Certificates/ch04_phasecomb.py','Certificates/ch04_matrix.py',
                       'Certificates/ch04_roots.py','Certificates/ch04_topes.py',
                       'Tools/ch04_geometry.py',
                       'Tools/ch04_spectra.py',
                       'Certificates/ch05_cells.py','Certificates/ch05_differences.py',
                       'Certificates/ch05_dual.py','Certificates/ch05_pegging.py',
                       'Certificates/ch05_rows.py','Certificates/ch05_vaughan.py',
                       'Tools/ch05_analysis.py','Tools/ch05_dual.py','Tools/ch05_rows.py','Tools/ch05_half_turn.py',
                       'Certificates/ch06_abel.py','Certificates/ch06_boxes.py',
                       'Certificates/ch06_faces.py','Certificates/ch06_gate.py',
                       'Certificates/ch06_inherited.py','Certificates/ch06_residual.py',
                       'Certificates/ch06_switches.py','Certificates/ch06_tilting.py',
                       'Tools/ch06_boundary.py','Tools/ch06_geometry.py',
                       'Tools/ch06_physical.py','Tools/ch06_transport.py',
                       'Certificates/book2_clocks.py','Certificates/book2_angles.py','Certificates/book2_switches.py',
                       'Certificates/book3_baker.py','Certificates/book3_budgets.py','Tools/ch08_digits.py',
                       'Certificates/book3_precision.py','Certificates/book3_clocks.py','Tools/ch09_windows.py',
                       'Certificates/ch07_backwards.py','Certificates/ch07_descent.py',
                       'Certificates/ch07_graft.py','Tools/ch07_graft.py',
                       'Certificates/ch07_exchange.py','Certificates/ch07_grid.py',
                       'Certificates/ch07_regeneration.py','Certificates/ch07_seams.py',
                       'Certificates/ch07_steering.py','Tools/ch07_descent.py',
                       'Tools/ch07_grid.py','Tools/ch07_inverse.py','Tools/ch07_seams.py',
                       'Tools/ch07_steering.py','Tools/ch07_windows.py',
                       'Certificates/ch08_directions.py','Certificates/ch08_phasecensus.py',
                       'Certificates/ch08_dual.py','Certificates/ch08_heights.py',
                       'Certificates/ch08_mixed.py','Certificates/ch08_atlas.py',
                       'Certificates/ch08_banderror.py','Certificates/ch08_renewal.py',
                       'Certificates/ch08_launches.py',
                       'Tools/ch08_directions.py','Tools/ch08_phasecensus.py',
                       'Tools/ch08_dual.py','Tools/ch08_heights.py',
                       'Tools/ch08_mixed.py','Tools/ch08_atlas.py',
                       'Tools/ch08_banderror.py','Tools/ch08_renewal.py',
                       'Certificates/ch09_access.py','Certificates/ch09_costs.py',
                       'Certificates/ch09_cuts.py','Certificates/ch09_extremum.py',
                       'Certificates/ch09_geometry.py','Tools/ch09_geometry.py',
                       'Certificates/ch09_conics.py','Tools/ch09_conics.py',
                       'Certificates/ch09_orthogonal.py','Tools/ch09_orthogonal.py',
                       'Certificates/ch09_lift.py','Certificates/ch09_mountain.py',
                       'Certificates/ch09_potential.py','Certificates/ch09_radius.py',
                       'Certificates/ch09_rowphases.py','Tools/ch09_rowphases.py',
                       'Certificates/ch08_joint.py','Certificates/ch09_fold.py','Tools/ch09_fold.py','Tools/ch09_steering.py',
                       'Certificates/ch09_mirror_laps.py','Tools/ch09_mirror_laps.py',
                       'Certificates/ch09_roll.py','Certificates/ch09_signed.py',
                       'Certificates/ch09_moments.py','Tools/ch09_roll.py',
                       'Certificates/ch09_runway.py','Certificates/ch09_flight.py','Tools/ch09_flight.py',
                       'Certificates/ch09_rank.py','Tools/ch09_costs.py',
                       'Tools/ch09_cuts.py','Tools/ch09_extremum.py',
                       'Tools/ch09_lift.py','Tools/ch09_mountain.py',
                       'Tools/ch09_potential.py','Tools/ch09_radius.py',
                       'Tools/ch09_rank.py',
                       'Certificates/ch10_baker.py','Certificates/ch10_capacity.py',
                       'Certificates/ch10_census.py','Certificates/ch10_first.py',
                       'Certificates/ch10_mix.py','Certificates/ch10_occupancy.py',
                       'Certificates/ch10_refine.py','Certificates/ch10_schedule.py',
                       'Tools/ch10_baker.py','Tools/ch10_capacity.py',
                       'Tools/ch10_census.py','Tools/ch10_first.py',
                       'Tools/ch10_mix.py','Tools/ch10_occupancy.py',
                       'Tools/ch10_refine.py','Tools/ch10_schedule.py',
                       'Certificates/ch11_gibbs.py','Certificates/ch11_exchange.py',
                       'Certificates/ch11_mean.py','Certificates/ch11_pascal.py',
                       'Certificates/ch11_physical.py','Certificates/ch11_muhammad.py',
                       'Certificates/ch11_flux.py','Certificates/ch11_pressure.py',
                       'Certificates/ch11_reproduce.py',
                       'Tools/ch11_gibbs.py','Tools/ch11_exchange.py',
                       'Tools/ch11_mean.py','Tools/ch11_pascal.py',
                       'Tools/ch11_physical.py','Tools/ch11_muhammad.py',
                       'Tools/ch11_flux.py','Tools/ch11_pressure.py',
                       'Tools/ch11_suffix_entropy.py','Certificates/book4_normalization.py',
                       'Certificates/ch12_spin.py','Certificates/ch12_action.py',
                       'Certificates/ch12_words.py','Certificates/ch12_gauge.py',
                       'Certificates/ch12_cylinder.py','Certificates/ch12_row.py',
                       'Certificates/ch12_time.py','Certificates/ch12_branch.py',
                       'Tools/ch12_spin.py','Tools/ch12_action.py',
                       'Tools/ch12_words.py','Tools/ch12_gauge.py',
                       'Tools/ch12_cylinder.py','Tools/ch12_row.py',
                       'Tools/ch12_time.py','Tools/ch12_branch.py',
                       'Certificates/ch12_affine_loss.py','Certificates/ch12_records.py','Tools/ch12_rankings.py',
                       'Certificates/ch13_flow.py','Certificates/ch13_cube.py',
                       'Certificates/ch13_change.py','Certificates/ch13_mirror.py',
                       'Certificates/ch13_strip.py','Certificates/ch13_exchange.py',
                       'Certificates/ch13_charge.py','Certificates/ch13_rigid.py',
                       'Tools/ch13_flow.py','Tools/ch13_cube.py',
                       'Tools/ch13_change.py','Tools/ch13_mirror.py',
                       'Tools/ch13_strip.py','Tools/ch13_exchange.py',
                       'Tools/ch13_charge.py','Tools/ch13_rigid.py',
                       'Certificates/ch14_curl.py','Certificates/ch14_bands.py',
                       'Certificates/ch14_hybrid.py','Certificates/ch14_tide.py',
                       'Certificates/ch14_volume.py','Certificates/ch14_mixed.py',
                       'Certificates/ch14_rails.py','Certificates/ch14_window.py',
                       'Tools/ch14_curl.py','Tools/ch14_bands.py',
                       'Tools/ch14_hybrid.py','Tools/ch14_tide.py',
                       'Tools/ch14_volume.py','Tools/ch14_mixed.py',
                       'Tools/ch14_rails.py','Tools/ch14_window.py',
                       'Certificates/ch13_repairs.py','Certificates/ch14_turns.py','Tools/book5_turns.py',
                       'Certificates/ch15_safety.py','Certificates/ch15_inverse.py',
                       'Certificates/ch15_forward.py','Certificates/ch15_spectrum.py',
                       'Certificates/ch15_binary.py','Certificates/ch15_packets.py',
                       'Certificates/ch15_renewal.py','Certificates/ch15_shield.py',
                       'Tools/ch15_safety.py','Tools/ch15_inverse.py',
                       'Tools/ch15_forward.py','Tools/ch15_spectrum.py',
                       'Tools/ch15_binary.py','Tools/ch15_packets.py',
                       'Tools/ch15_renewal.py','Tools/ch15_shield.py',
                       'Certificates/ch15_phase6.py','Certificates/ch15_threshold.py',
                       'Certificates/ch15_paired.py','Tools/ch15_pair_figure.py',
                       'Certificates/ch16_counts.py','Certificates/ch16_energy.py',
                       'Certificates/ch16_tiling.py','Certificates/ch16_gaps.py',
                       'Certificates/ch16_slices.py','Certificates/ch16_divisors.py',
                       'Certificates/ch16_baker.py','Certificates/ch16_recursive.py',
                       'Tools/ch16_counts.py','Tools/ch16_energy.py',
                       'Tools/ch16_tiling.py','Tools/ch16_gaps.py',
                       'Tools/ch16_slices.py','Tools/ch16_divisors.py',
                       'Tools/ch16_baker.py','Tools/ch16_recursive.py',
                       'Certificates/ch16_conditioning.py','Certificates/ch16_regression.py',
                       'Tools/ch16_slice_figure.py',
                       'Certificates/ch17_tensor.py','Certificates/ch17_transport.py',
                       'Certificates/ch17_gram.py','Certificates/ch17_cube.py',
                       'Certificates/ch17_mirror.py','Certificates/ch17_spiral.py',
                       'Certificates/ch17_pascal.py','Certificates/ch17_placement.py',
                       'Tools/ch17_tensor.py','Tools/ch17_transport.py',
                       'Tools/ch17_gram.py','Tools/ch17_cube.py',
                       'Tools/ch17_mirror.py','Tools/ch17_spiral.py',
                       'Tools/ch17_pascal.py','Tools/ch17_placement.py',
                       'Certificates/ch17_corners.py','Certificates/ch17_regression.py',
                       'Tools/ch17_corner_figure.py','Tools/ch17_six_layers.py',
                       'Certificates/ch18_masks.py','Certificates/ch18_endpoints.py',
                       'Certificates/ch18_birth.py','Certificates/ch18_zero.py',
                       'Certificates/ch18_tuples.py','Certificates/ch18_waves.py',
                       'Certificates/ch18_digits.py','Certificates/ch18_phase.py',
                       'Tools/ch18_masks.py','Tools/ch18_endpoints.py',
                       'Tools/ch18_birth.py','Tools/ch18_zero.py',
                       'Tools/ch18_tuples.py','Tools/ch18_waves.py',
                       'Tools/ch18_digits.py','Tools/ch18_phase.py',
                       'Certificates/ch19_cover.py','Certificates/ch19_siblings.py',
                       'Certificates/ch19_exchange.py','Certificates/ch19_physical.py',
                       'Certificates/ch19_cuts.py','Certificates/ch19_fertile.py',
                       'Certificates/ch19_entropy.py','Certificates/ch19_cooperation.py',
                       'Tools/ch19_cover.py','Tools/ch19_siblings.py',
                       'Tools/ch19_exchange.py','Tools/ch19_physical.py',
                       'Tools/ch19_cuts.py','Tools/ch19_fertile.py',
                       'Tools/ch19_entropy.py','Tools/ch19_cooperation.py',
                       'Certificates/book6_windows.py','Certificates/book6_regression.py',
                       'Tools/book6_figure.py',
                       'Certificates/ch20_pairs.py','Certificates/ch20_conductors.py',
                       'Certificates/ch20_mirrors.py','Certificates/ch20_rows.py',
                       'Certificates/ch20_angles.py','Certificates/ch20_sieve.py',
                       'Certificates/ch20_circulation.py','Certificates/ch20_sectors.py',
                       'Tools/ch20_pairs.py','Tools/ch20_conductors.py',
                       'Tools/ch20_mirrors.py','Tools/ch20_rows.py',
                       'Tools/ch20_angles.py','Tools/ch20_sieve.py',
                       'Tools/ch20_circulation.py','Tools/ch20_sectors.py',
                       'Certificates/ch21_projection.py','Certificates/ch21_spectrum.py',
                       'Certificates/ch21_sectors.py','Certificates/ch21_rows.py',
                       'Certificates/ch21_interactions.py','Certificates/ch21_directions.py',
                       'Certificates/ch21_transition.py','Certificates/ch21_placement.py',
                       'Tools/ch21_projection.py','Tools/ch21_spectrum.py',
                       'Tools/ch21_sectors.py','Tools/ch21_rows.py',
                       'Tools/ch21_interactions.py','Tools/ch21_directions.py',
                       'Tools/ch21_transition.py','Tools/ch21_placement.py',
                       'Certificates/book7_clocks.py','Certificates/book7_regression.py',
                       'Tools/book7_figure.py',
                       'Certificates/ch22_moments.py','Certificates/ch22_phases.py',
                       'Certificates/ch22_variance.py','Certificates/ch22_blocks.py',
                       'Certificates/ch22_rough.py','Certificates/ch22_poisson.py',
                       'Certificates/ch22_extremes.py','Certificates/ch22_rigidity.py',
                       'Tools/ch22_moments.py','Tools/ch22_phases.py',
                       'Tools/ch22_variance.py','Tools/ch22_blocks.py',
                       'Tools/ch22_rough.py','Tools/ch22_poisson.py',
                       'Tools/ch22_extremes.py','Tools/ch22_rigidity.py',
                       'Certificates/ch22_threshold.py','Certificates/ch22_regression.py',
                       'Tools/ch22_threshold.py',
                       'Certificates/ch23_precision.py','Certificates/ch23_windows.py',
                       'Certificates/ch23_boxes.py','Certificates/ch23_fibres.py',
                       'Certificates/ch23_weights.py','Certificates/ch23_legal.py',
                       'Certificates/ch23_observers.py','Certificates/ch23_envelopes.py',
                       'Tools/ch23_precision.py','Tools/ch23_windows.py',
                       'Tools/ch23_boxes.py','Tools/ch23_fibres.py',
                       'Tools/ch23_weights.py','Tools/ch23_legal.py',
                       'Tools/ch23_observers.py','Tools/ch23_envelopes.py',
                       'Certificates/ch23_resolution.py','Certificates/ch23_regression.py',
                       'Tools/ch23_resolution.py',
                       'Certificates/ch23_readings.py','Tools/ch23_readings.py',
                       'Certificates/ch23_review_i.py',
                       'Certificates/ch23_review_jk.py',
                       'Certificates/ch23_review_lm.py',
                       'Certificates/ch23_review_n.py',
                       'Certificates/ch23_review_o.py',
                       'Certificates/ch23_review_p.py',
                       'Certificates/ch23_prices.py','Certificates/ch23_ordered.py',
                       'Certificates/ch23_finite.py','Tools/ch23_prices.py',
                       'Tools/ch23_ordered.py','Tools/ch23_finite.py',
                       'Certificates/ch23_budget.py','Tools/ch23_budget.py',
                       'Certificates/ch23_stirring.py','Tools/ch23_stirring.py',
                       'Certificates/ch23_public.py','Tools/ch23_public.py',
                       'Certificates/ch23_parking.py','Tools/ch23_parking.py',
                       'Certificates/ch23_diagonal.py','Tools/ch23_diagonal.py',
                       'Certificates/ch23_mersenne.py','Tools/ch23_mersenne.py',
                       'Certificates/ch23_synergies.py','Tools/ch23_synergies.py',
                       'Certificates/ch23_overshoot.py','Tools/ch23_overshoot.py',
                       'Certificates/ch24_recovery.py','Certificates/ch24_primes.py',
                       'Certificates/ch24_sieve.py','Certificates/ch24_rigidity.py',
                       'Certificates/ch24_dynamics.py','Certificates/ch24_phases.py',
                       'Certificates/ch24_hurwitz.py','Certificates/ch24_detection.py',
                       'Tools/ch24_recovery.py','Tools/ch24_primes.py',
                       'Tools/ch24_sieve.py','Tools/ch24_rigidity.py',
                       'Tools/ch24_dynamics.py','Tools/ch24_phases.py',
                       'Tools/ch24_hurwitz.py','Tools/ch24_detection.py',
                       'Certificates/ch24_frontier.py','Tools/ch24_frontier.py',
                       'Certificates/ch24_review_ab.py',
                       'Certificates/ch24_review_cd.py',
                       'Certificates/ch24_review_ef.py',
                       'Certificates/ch24_review_gh.py',
                       'Certificates/wheel30.py','Tools/wheel30.py',
                       'Certificates/ch25_window.py','Tools/ch25_window.py',
                       'Certificates/ch25_pairs.py','Tools/ch25_pairs.py',
                       'Certificates/ch25_landau.py','Tools/ch25_landau.py',
                       'Certificates/ch25_exponential.py','Tools/ch25_exponential.py',
                       'Certificates/ch25_mirrors.py','Tools/ch25_mirrors.py',
                       'Certificates/ch25_witnesses.py','Tools/ch25_witnesses.py',
                       'Certificates/ch26_layers.py','Tools/ch26_layers.py',
                       'Certificates/ch26_window.py','Tools/ch26_window.py',
                       'Certificates/ch26_optimum.py','Tools/ch26_optimum.py',
                       'Certificates/ch26_margin.py','Tools/ch26_margin.py',
                       'Certificates/ch27_costs.py','Tools/ch27_costs.py',
                       'Certificates/ch27_readings.py','Tools/ch27_readings.py',
                       'Certificates/ch27_trials.py','Tools/ch27_trials.py',
                       'Certificates/ch27_filtration.py','Tools/ch27_filtration.py',
                       'Certificates/robin_preflight.py',
                       'Certificates/ch25_review_early.py','Certificates/ch25_review_late.py',
                       'Certificates/ch26_review_early.py','Certificates/ch26_review_late.py',
                       'Certificates/ch27_review_early.py','Certificates/ch27_review_late.py',
                       'Certificates/ch27_orbits.py','Tools/book9_plates.py',
                       'Certificates/physical_mirrors.py','Tools/physical_mirrors.py')
        run_checks(runners,args.jobs)
if __name__=='__main__':
    main()
