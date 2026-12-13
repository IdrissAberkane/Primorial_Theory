"""Rebuild the self-contained V4 from the supplied V3 and local companion sources."""
import sys, re, hashlib
from pathlib import Path
src=Path(__file__).resolve().parent
target=Path(sys.argv[1]).resolve()
v3=(target/'Pascal_Polytope_V3.html').read_text(encoding="utf-8")
assert hashlib.sha256(v3.encode()).hexdigest()=="1b543cc72b14a3fe5f7d3acad31f2a62f12d68fa8a1e1f2c45ea550afc879eb3"
original=v3.split('<script>',1)[1]
lib,arithmetic=original.split('/* Exact affine arithmetic.',1)
assert 'The MIT License' in lib and len(lib)>610000 and '</script>' not in lib
engine='const PascalEngine = '+arithmetic.split('const PascalEngine = ',1)[1].split('// Infinite mass engine.',1)[0]
mass=original.split('const InfiniteHurwitz = (() => {',1)[1].split('})();',1)[0]
mass=mass.replace('const r=1/8, D=8/7, p=(3/2)**1.5, q=(3/4)**1.5;', 'const r=4**(-s0), D=1/(1-r), p=(3/2)**s0, q=(3/4)**s0;')
mass=mass.replace('const Z=[','const Z=s0===9/8 ? [0.38116446868796348425,0.34058219820530877089,0.52990400583896737046] : [')
mass=mass.replace('(1/8)*2**(1.5*j)','r*2**(s0*j)').replace('**(-1.5)','**(-s0)').replace('point(1n,1/8)','point(1n,r)')
mass='function infiniteMass(s0){'+mass+'}\n'
page=(src/'page.tpl').read_text()
parts={'THREE':lib,'V3':engine+mass,**{n.upper():(src/(n+('.css' if n=='style' else '.js'))).read_text() for n in ('style','phase','scene','app')}}
for key,item in parts.items():
    marker='/*'+key+'*/'
    assert page.count(marker)==1
    page=page.replace(marker,item)
assert page.count('<script>') == page.count('</script>') == 2
assert not re.search(r'<(?:script|link|img|iframe|video|audio)\b[^>]*\b(?:src|href)\s*=',page,re.I)
dest=target/'Pascal_Polytope_V4.html'
dest.write_text(page,encoding='utf-8')
print(dest, dest.stat().st_size)
