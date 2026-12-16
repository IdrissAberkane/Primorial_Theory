"""Reader-facing wording for references to private working files.

Replace complete phrases on their original source lines. The manuscript, its
formulae and all line addresses stay intact. The bibliography and sequence
descriptions follow the references in section IX of the Robin chapter plan.
"""

import re

REPLACEMENTS = {
    'CH01': (
        ('The source passages locate the corresponding questions and formulas in the '
         '[discussion](../Ledger/discussion.json) and [compendia](../THEOREM_LEDGER.md).',
         'The [source references](../Ledger/discussion.json) trace each question or '
         'formula back to the original discussion or to one of the compendia.'),
    ),
    'CH07': (
        ('**Interactive example · ACV Graft.**', '**Worked example · ACV Graft.**'),
        (' See the [companion record](../Sessions/020.1.md) for the numerical test.', ''),
        ('The [offline game](../Sessions/020.1.md) asks', 'The game ACV Graft asks'),
        ('checks the two orders in the shipped engine.', 'checks the two orders in the game engine.'),
    ),
    'CH14': (
        ('The [approved question](../Archive/S08.md) asks',
         'The [question in ARC §08](../Archive/S08.md) asks'),
    ),
    'CH26': (
        (' The [chapter plan and references](../Sessions/027.md) give the sources for '
         'the criterion, the reduction to records and the classical ordering of their exponents.', ''),
        ('Akbary and Friggstad, cited in [the preparation](../Sessions/027.md).',
         'A. Akbary and Z. Friggstad, *Superabundant Numbers and the Riemann Hypothesis*, '
         'Theorems 2–3.'),
        ('Alaoglu and Erdős, cited in [the chapter plan](../Sessions/027.md).',
         'L. Alaoglu and P. Erdős, *On highly composite and similar numbers*, '
         'Transactions of the American Mathematical Society 56 (1944), 448–469, Theorem 1.'),
        ('The [preparation](../Sessions/027.md) identifies the OEIS lists A004394, '
         'A293635 and A340014 for comparison.',
         'Compare the records with OEIS A004394, their positions among primorial products '
         'with A293635 and their quotients by the largest primorial with A340014.'),
        ('The [bibliography in the chapter plan](../Sessions/027.md) gives the Robin '
         'criterion, the classical record results and the sequence cross-checks.',
         'The criterion is due to G. Robin, *Grandes valeurs de la fonction somme des '
         'diviseurs et hypothèse de Riemann*, Journal de Mathématiques Pures et Appliquées '
         '63 (1984), 187–213. For the factorization of factorials into primorials, '
         'compare OEIS A307035.'),
        ('[Chapter 27](../Sessions/028.md)', '[Chapter 27](CH27.md)'),
    ),
    'CH27': (
        ('The [chapter plan](../Sessions/028.md) asks how much of a predicate a single '
         'real number can encode.',
         'How much of a predicate can a single real number encode?'),
    ),
}


def clean(ch, src):
    """Apply the same wording to a whole chapter, its opening or a result."""
    for old, new in REPLACEMENTS.get(ch, ()):
        src = src.replace(old, new)
    return src


# Read the whole citation before the renderer separates link labels from prose.
# Chapter 27, for instance, names Chapter 26 in a link and then cites its (2).
_CHAPTER = (r'(?:\[Chapter \d+\]\(CH\d{2}\.md(?:#[\w-]+)?\)'
            r'|(?<!\[)\bChapter \d+|\bCH\d{2}\.[A-Z]+\d{3})')
_LABEL = r'(?:\(\d+[a-z]?\)|\d+[a-z]?\b)'
_LABELS = rf'(?:[Ee]quations? {_LABEL}(?:–{_LABEL})?|\(\d+[a-z]?\)(?:–\(\d+[a-z]?\))?)'
_CITATION = re.compile(
    rf'(?P<left>{_CHAPTER})(?:,? | gave one vote to each cell in its )(?P<after>{_LABELS})'
    rf'|(?P<before>{_LABELS}) (?:of|in) (?P<right>{_CHAPTER})')


def equation_links(text, nav):
    """Bind explicit equation citations to the named chapter, including ranges."""
    def cite(m):
        context = m['left'] or m['right']
        chapter = 'CH' + re.search(r'\d+', context)[0].zfill(2)
        labels = m['after'] or m['before']

        def link(token):
            number = token[0]
            key = chapter + '-eq-' + number.strip('()')
            if key not in nav or (context.startswith('CH') and nav[key]['owner'] != context):
                raise ValueError('Equation citation does not match the register: ' + m[0])
            return f'[{number}](#{key})'

        return m[0].replace(labels, re.sub(_LABEL, link, labels))

    return _CITATION.sub(cite, text)
