"""Rehearse updates and intentional failures in an isolated disposable project copy."""
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from corpus import ROOT, require

def test(where):
    root=Path(where)/'copy'
    shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('.git','__pycache__','.DS_Store'))
    def check(cmd='check',failure=None):
        answer=subprocess.run([sys.executable,'-B','Tools/project.py',cmd],cwd=root,text=True,
                              stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if failure is not None:
            require(answer.returncode!=0 and failure in answer.stdout,answer.stdout)
        else:
            require(answer.returncode==0,answer.stdout)
    chapter=root/'Chapters/CH01.md'
    audit=root/'PROOF_AUDIT.md'
    db=root/'Ledger/claims.json'
    claims=json.loads(db.read_text(encoding='utf-8'))
    archived=(root/'Ledger/roadmap.json').read_bytes()
    extra=json.loads((root/'Tools/continuation.json').read_text(encoding='utf-8'))
    audit_before=audit.read_bytes()
    text_before=chapter.read_bytes()
    for ident in ('CH01.OBS998','CH01.OBS999'):
        with chapter.open('a',encoding='utf-8') as fp:
            fp.write(f'\n### {ident} · Test record\n\nFixture in temporary copy. Statement, Proof, Plain English, Example.\n')
        with audit.open('a',encoding='utf-8') as fp:fp.write(f'\n{ident} · Test only\n')
        claims.append(dict(id=ident,title='Fixture',hypotheses='Test context',status='draft',
                           uses=[] if ident.endswith('8') else ['CH01.OBS998'],sources=['GEN.P01'],
                           figures=[],lean=[],lean_status='none',certificates=[],review='Test'))
        db.write_text(json.dumps(claims),encoding='utf-8')
        check('refresh')
        require(chapter.read_bytes().startswith(text_before) and audit.read_bytes().startswith(audit_before),'Lost history')
        text_before=chapter.read_bytes()
        audit_before=audit.read_bytes()
    check()
    edition=json.loads((root/'Ledger/edition.json').read_text(encoding='utf-8'))
    require(len(json.loads(archived))==24 and (root/'Ledger/roadmap.json').read_bytes()==archived,
            'Archived roadmap changed')
    require([r['id'] for r in edition]==[r['id'] for r in json.loads(archived)+extra],
            'Edition list lost or reordered a chapter')
    claims[-2]['uses']=['CH01.OBS999']
    db.write_text(json.dumps(claims),encoding='utf-8')
    check('refresh','CycleError')
    claims[-2]['uses']=[]
    claims[-1]['status']='proved'
    db.write_text(json.dumps(claims),encoding='utf-8')
    check('refresh','depends on unresolved claim')
    claims[-1]['status']='draft'
    db.write_text(json.dumps(claims),encoding='utf-8')
    chapter.write_bytes(text_before.replace(b'Approved scope',b'Altered scope',1))
    check('check','approved brief changed')
    chapter.write_bytes(text_before)
    # A whole chapter can still have many excerpts after a single claim loses its own.
    for row in edition:
        page=root/row['path']
        original=page.read_bytes()
        block=original.split(b'```lean\n',1)[1].split(b'\n```',1)[0]
        # A single result may have several excerpts. Remove its entire set.
        before, sep, after=original.partition(b'```lean\n')
        claim, end, rest=after.partition(b'\n### ')
        empty=re.sub(rb'```lean\n.*?\n```',b'',sep+claim,flags=re.S)
        page.write_bytes(before+empty+end+rest)
        check('check','missing inline Lean excerpt')
        page.write_bytes(original.replace(block,b'-- altered excerpt\n'+block,1))
        check('check','excerpt differs from assigned Lean source')
        page.write_bytes(original)
    for numeral,prompt in [('I',17),('II',18),('III_7_8',19),('III_9',20),('IV_10_11',21),('IV_12',22),('V_13_14',23),('V_15',24),('VI_16',25),('VI_17',26),('VI_18_19',27),('VII_20_21',28),('VII_22',29),('VIII_23_A_H',30),('VIII_24',32),('IX_All',34)]:
        register=root/f'Foundations/Review/Book_{numeral}.tsv'
        original=register.read_bytes()
        register.write_bytes(b'\n'.join(original.splitlines()[:-1])+b'\n')
        check('check',f'Book {numeral} review differs from the prompt {prompt} queue')
        register.write_bytes(original)
    for row in edition[24:]:
        live=root/row['path']
        original=live.read_bytes()
        live.write_bytes(original.replace(b'## Scope',b'## Altered scope',1))
        check('check','continuation brief changed')
        live.write_bytes(original.replace(b'```lean\n',b'```lean\n-- Unregistered test excerpt\n',1))
        check('check','excerpt differs from assigned Lean source')
        live.write_bytes(original)
    p=root/'Sources/ACV_VX_Hurwitz_Histogram_Exact_Form.html'
    p.chmod(0o644)
    p.write_bytes(p.read_bytes()+b' ')
    check('check','VX integrity')
    print('PASS  Two updates retained. Preserved archive and edition order. Rejected cycles, unsupported promotion, changed briefs, missing and altered Lean excerpts in all 27 chapters, incomplete source reviews through prompt 34 and source corruption.')

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as where:
        test(where)
