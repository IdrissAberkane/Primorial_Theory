"""Generate the standalone ACV game outside the manuscript."""
from pathlib import Path
import sys
here = Path(__file__).resolve().parent
target = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parents[2]
assert here.parents[1] not in [target, *target.parents]
doc = (here/'game.tpl').read_text()
for part in ['style.css', 'math.js', 'field.js', 'app.js', 'fork.svg']:
    doc = doc.replace('@@'+part+'@@', (here/part).read_text())
assert '@@' not in doc
target.mkdir(exist_ok=True, parents=True)
out = target/'ACV_Graft.html'
out.write_text(doc)
print(out)
