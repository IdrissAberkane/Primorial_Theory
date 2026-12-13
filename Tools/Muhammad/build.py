from pathlib import Path
import sys
import re
root=Path(__file__).resolve().parent
target=Path(sys.argv[1]).resolve()
source=(target/'Pascal_Polytope_V3.html').read_text(encoding="utf-8")
three=source.split('<script>',1)[1].split('/* Exact affine arithmetic.',1)[0].strip()
assert 'The MIT License' in three and len(three)>610000 and '</script>' not in three
page=(root/'page.tpl').read_text()
for name in ['style.css','engine.js','hull.js','chart.js','gestures.js','cone.js','cumulative.js','diagonals.js','power.js','launches.js','launchdraw.js','launchui.js','render.js','app.js']:
    key=name.split('.')[0].upper()
    assert page.count('/*'+key+'*/')==1
    page=page.replace('/*'+key+'*/',(root/name).read_text())
page=page.replace('/*THREE*/',three)
assert page.count('<script>') == page.count('</script>') == 2
assert not re.search(r'<(?:script|link|img|iframe|video|audio)\b[^>]*\b(?:src|href)\s*=',page,re.I)
dest=target/'Muhammad_Polytopes_V5.html'
dest.write_text(page,encoding='utf-8')
print(dest, dest.stat().st_size)
