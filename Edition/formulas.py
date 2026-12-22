"""Give supplemental displays visible numbers and link their textual references.

Namespaces are local. A return to (94) may mean the six-prime cover in
Chapter 25 or a prime number theorem in Chapter 26. The exceptions include
references to another chapter with an identically numbered local result.
"""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
LABEL = r'[A-Z]*\d{1,3}[a-z]{0,2}'
REFERENCE = re.compile(r'\((' + LABEL + r')\)')
NUMBER = re.compile(r'\\tag\{(' + LABEL + r')\}')
PRINTED = re.compile(r'\\text\{\((' + LABEL + r')\)\}')
# Match an element as a whole before matching single tags or prose. Work
# only on the short rendered passage before controls or code are attached.
PARTS = re.compile(r'<math\b.*?</math>|<(a|pre|code|h[1-6])\b.*?</\1>|<[^>]+>|[^<]+', re.S)


class Formulas:
    def __init__(self, base, *, standalone=None):
        self.targets = {}
        for address, space, label in re.findall(
                r'id="((CH\d\d)-eq-(' + LABEL + r'))"', base):
            self.targets[space, label] = address
        self.extra = set()
        for folder in ('Inserts', 'Chapters'):
            for path in (HERE/folder).glob('*.md'):
                space = path.stem[:4] if folder == 'Inserts' else path.stem
                if standalone and space != standalone:
                    continue
                tags = PRINTED if space == 'Forest' else NUMBER
                for label in tags.findall(path.read_text()):
                    if (space, label) in self.targets:
                        raise ValueError(f'Ambiguous equation {space} ({label})')
                    target = f'ax-eq-{space}-{label}'
                    self.targets[space, label] = target
                    self.extra.add(target)
        self.written = set()
        self.references = []
        self.unclear = []
        self.redirects = {}
        for line in (HERE/'Review/equations.tsv').read_text().splitlines()[1:]:
            name, label, owner = line.split('\t')
            if standalone and name != standalone:
                continue
            assert (owner, label) in self.targets and (name, label) not in self.redirects, line
            self.redirects[name, label] = owner
        self.used = set()

    def render(self, path, body):
        name = path.stem
        space = name[:4] if path.parent.name == 'Inserts' else name

        def link(match):
            label = match[1]
            context = match.string[max(0, match.start()-40):match.end()+30]
            origin = self.redirects.get((name, label), space)
            if (name, label) in self.redirects:
                self.used.add((name, label))
            target = self.targets.get((origin, label))
            if not target:
                self.unclear.append((name, label, context))
                return match[0]
            self.references.append((name, label, target, context))
            return f'<a class="ax-cite" href="#{target}">({label})</a>'

        def visit(m):
            part = m[0]
            if part.startswith('<math display="block"'):
                labels = (PRINTED if space == 'Forest' else NUMBER).findall(part)
                if not labels:
                    return part
                assert len(labels) == 1, (name, labels)
                label = labels[0]
                target = self.targets[space, label]
                assert target not in self.written, target
                self.written.add(target)
                if space == 'Forest':
                    # These labels are typeset explicitly in the display itself.
                    return part.replace('<math ', f'<math id="{target}" ', 1)
                return (f'<span class="ax-formula" id="{target}">{part}'
                        f'<a class="ax-number" href="#{target}" aria-label="Equation {label}">'
                        f'({label})</a></span>')
            if part.startswith('<'):
                return part
            return REFERENCE.sub(link, part)

        return PARTS.sub(visit, body)

    def verify(self):
        if self.unclear:
            raise ValueError(('Unresolved formula citations', self.unclear[:12]))
        if self.used != self.redirects.keys():
            raise ValueError(('Unused formula routing', self.redirects.keys() - self.used))
        if self.written != self.extra:
            raise ValueError(('Missing display numbers', self.extra - self.written))
        print(len(self.extra), 'numbered supplemental formulas,',
              len(self.references), 'resolved citations.')
