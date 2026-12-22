"""Build a source concordance. Evidence is entered separately, never inferred from titles."""
import csv, json, re
from collections import defaultdict, Counter
from pathlib import Path
from functools import lru_cache
import build

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'NextVersion'
# Ordered by source sections, including appendices. These are comparison targets.
SOURCES={
 'CRT':('Primorial_Theory_CRT_Haarness','Tensor','01 01 02 06 02 01 22 22 20 05 13 23 23 25 16 24 20 23 01 01 01'),
 'NPT':('Nested_Primorial_Tensors','Tensor','01 01 01 01 01 01 01 01 02 01 01 02 02 02 02 02 01 01 01 06 23 23 23 23 01 02 13 16 23 17 23 02 23 20 25 25 25 13 23 01'),
 'NEG':('Negentropy_Tariffs','Tariffs','25 22 06 22 20 25 25 06 25 25 05 25 24'),
 'MIX':('Primorial_Mixing_and_Discrepancy_Tariffs','Tariffs','25 01 22 20 05 01 25 25 22 25 13 25 17 20 22 23 25 25 27 06'),
 'ROB':('Robin_Superabundant_Sequence','Robin','26 '*10)}
types='theorem|proposition|lemma|corollary|definition|conjecture|failedclaim|principle|assumption|example|warning'
decl=re.compile(r'\\begin\{('+types+r')\}(?:\s*\[([^\]\n]*)\])?')
def write(name,rows):
    with (OUT/name).open('w',newline='',encoding='utf-8') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
def norm(s):
    return ' '.join(s.split())
def collect():
    entries=[]
    sections=[]
    for code,(stem,topic,route) in SOURCES.items():
        path=OUT/(stem+'.tex')
        text=path.read_text()
        sec=list(re.finditer(r'^\\section\*?\{(.*)\}(?:\\label\{.*?\})?\s*$',text,re.M))
        assert len(sec)==len(route.split()),(code,len(sec))
        counters=Counter()
        for i,(m,ch) in enumerate(zip(sec,route.split())):
            start=m.start()
            end=sec[i+1].start() if i+1<len(sec) else len(text)
            name=m.group(1).partition(r'}\label{')[0]
            key=f'{code}.S{i+1:02}'
            dest='Parking' if (code=='NPT' and i+1>=29) or (code=='CRT' and i+1 in (9,10,12,14,15)) else topic
            target='CH'+ch
            sections.append((key,path.name,text.count('\n',0,start)+1,text.count('\n',0,end),name,target,dest))
            for b in decl.finditer(text,start,end):
                kind=b[1]
                close=text.find(r'\end{'+kind+'}',b.end())
                assert close>=0
                body=text[b.end():close]
                label=re.search(r'\\label\{([^}]+)\}',body)
                title=norm(b[2] or re.sub(r'\\label\{.*?\}','',body))[:145]
                counters[kind]+=1
                uid=f'{code}.{kind.upper()}{counters[kind]:03}'
                entries.append((uid,key,kind,text.count('\n',0,b.start())+1,text.count('\n',0,close)+1,
                                title,label[1] if label else '',target,dest))
    return sections,entries
def main():
    sections,entries=collect()
    write('sections.tsv',[('key','file','first','last','section','compare','destination'),*sections])
    write('manuscripts.tsv',[('key','section','kind','first','last','title_or_incipit','source_label','compare','destination'),*entries])
    claims=json.loads((ROOT/'Ledger/claims.json').read_text())
    ids={c['id'] for c in claims}
    assert len(ids)==len(claims)
    uses={c['id']:c['uses'] for c in claims}
    dependents=defaultdict(set)
    for k,deps in uses.items():
        for d in deps:
            assert d in ids
            dependents[d].add(k)
    @lru_cache(None)
    def reach(k):
        return set().union(dependents[k],*(reach(d) for d in dependents[k]))
    questions=list(csv.DictReader((ROOT/'Foundations/Edition/questions.tsv').open(),delimiter='\t'))
    chapter_lines={}
    for path in sorted((ROOT/'Chapters').glob('CH*.md')):
        for j,line in enumerate(path.read_text().splitlines(),1):
            m=re.match(r'^### (CH\d\d\.[A-Z]+\d{3})\b',line)
            if m:
                assert m[1] not in chapter_lines
                chapter_lines[m[1]]=j
    assert set(chapter_lines)==ids
    result=[]
    for c in claims:
        k=c['id']
        chosen=[q['key'] for q in questions if (reach(k)|{k}).intersection(q['uses'].split())]
        result.append((k,chapter_lines[k],c['title'],c['status'],len(uses[k]),len(dependents[k]),len(reach(k)),
                       ' '.join(chosen),c['lean_status']))
    write('dependency-priority.tsv',[('claim','line','title','ledger_status','inputs','direct_uses','downstream','question_routes','lean_scope'),
                                    *sorted(result,key=lambda r:(-r[6],-r[5],r[0]))])
    keys=ids|{e[0] for e in entries}
    # Keep the new results in a companion register. The existing book's ledger
    # has a closed chapter schema and retains its stable identifiers.
    atlas,refs=build.lines()
    write('chart-index.tsv',[('key','group','question','status','references'),*[
        (r['key'],r['part'],r['problem'],r['status'],r['references']) for r in atlas]])
    extra={}
    files=[ROOT/'Edition/Chapters'/(name+'.md') for name in build.SECTIONS]
    for path in files+sorted((ROOT/'Edition/Inserts').glob('*.md')):
        name=path.stem if path in files else 'Inserts/'+path.stem
        body=path.read_text().splitlines()
        for i,line in enumerate(body,1):
            m=re.match(r'^#{2,4} ([A-Z]+\.[A-Z]+\d{3}) · (.+?)(?: \{#.*\})?$',line)
            if m:
                assert m[1] not in ids and m[1] not in extra
                extra[m[1]]=(name,i,m[2])
    write('new-results.tsv',[('claim','chapter','line','title','direct_charts'),
        *((k,*v,' '.join(r['key'] for r in refs[k]) or '-') for k,v in extra.items())])
    # A missing direct reference is a prompt to inspect the argument. A
    # supporting lemma can serve several charts without stating a new problem.
    unrouted=[]
    for k,line,title,_,_,_,downstream,qs,_ in result:
        if not refs[k]:
            nearby=sorted(d for d in dependents[k] if refs[d])
            unrouted.append((k,'Chapters/'+k[:4]+'.md',line,title,downstream,qs or '-',' '.join(nearby) or '-'))
    for k,(name,line,title) in extra.items():
        if not refs[k]:
            source='Edition/'+(name if '/' in name else 'Chapters/'+name)+'.md'
            unrouted.append((k,source,line,title,'-','-','-'))
    write('chart-review.tsv',[('claim','source','line','title','downstream','question_routes','charted_direct_dependents'),
                              *unrouted])
    print(len(unrouted),'results for direct evidence review.')
    seen={}
    for path in sorted((ROOT/'Edition/Review').glob('*.tsv')):
        with path.open() as f:
            rd=csv.DictReader(f,delimiter='\t')
            if rd.fieldnames!=['key','decision','destination','evidence']: continue
            for r in rd:
                assert r['key'] in keys and r['key'] not in seen and all(r.values()),r
                assert r['destination'] in ids|extra.keys(),(path.name,r)
                seen[r['key']]=path.name
    write('review-queue.tsv',[('claim','chapter_line','downstream','question_routes','decision_file'),
        *((r[0],r[1],r[6],r[7] or '-',seen.get(r[0],'PENDING'))
          for r in sorted(result,key=lambda r:(r[0] in seen,-r[6],-r[5],r[0])))])
    write('coverage.tsv',[('input','items','mapped','remaining'),
        *((pre,len(group),len(group&seen.keys()),len(group-seen.keys()))
          for pre in [*SOURCES,*(f'CH{j:02}' for j in range(1,28))]
          for group in [{k for k in keys if k.startswith(pre+'.')}])])
    print(f'{len(sections)} sections, {len(entries)} source declarations, {len(claims)} ledger entries, {sum(map(len,uses.values()))} dependency references.')
    print('Recorded decisions:',len(seen.keys()-ids),'source and',len(seen.keys()&ids),'book.')
    print(len(extra),'new result locators and',len(atlas),'individually linked charts.')
if __name__=='__main__':main()
