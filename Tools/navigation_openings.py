"""Locate short, verbatim passages for the navigation preview only.

Offsets count Unicode characters from the first character after the Manuscript
heading line. Each range is contiguous. These ranges do not replace the full
introductory matter or decide which text goes into the eventual edition.
"""
import re

from corpus import require
from math_probe import CLAIM, MATH


# Starting text and number of blank-line-separated blocks. In Chapter 24 the
# two integer lists sit in a display between the question and its explanation.
_STARTS = {
    'CH01': ('Take the twenty integers', 2),
    'CH02': ('Reflect the integers', 1),
    'CH03': ('**Why does 31', 1),
    'CH04': ('**Why does 13', 1),
    'CH05': ('**How far can a single integer', 1),
    'CH06': ('**How far does a second', 1),
    'CH07': ('**Can the last integer', 1),
    'CH08': ('**How can two expansions', 1),
    'CH09': ('**How many different paths', 2),
    'CH10': ('**Does a larger Primorial', 2),
    'CH11': ('**Does an extra V', 2),
    'CH12': ('**How much of a path', 2),
    'CH13': ('**What can stay unchanged', 1),
    'CH14': ('**What can we learn about a region', 1),
    'CH15': ('**How much of a good distribution', 1),
    'CH16': ('**Nine addresses', 2),
    'CH17': ('**What changes when the starts', 1),
    'CH18': ('**Where does the extra spin', 2),
    'CH19': ('What does one symmetry buy', 1),
    'CH20': ('How much can we learn about the cutoff', 1),
    'CH21': ('Take the first seventeen', 2),
    'CH22': ('At cutoff thirteen', 1),
    'CH23': ('Four launch sites', 2),
    'CH24': ('Consider two lists of integers.', 4),
    'CH25': ('#### I · What would a last pair of twin primes cost?', 3),
    'CH26': ("Robin's criterion starts", 1),
    'CH27': ('Of the 210 possible starts', 2),
}
_BRIDGE = 'The [master theorem](CH23.md) began with the observation'
_ENDING = 'The opening lists differed at every site'
_PLAN = ' The [chapter plan and references](../Sessions/027.md)'


def select(chapter_id, body):
    """Return (kind, character offset, unmodified text) in reading order."""
    first = CLAIM.search(body)
    require(first and first[1].startswith(chapter_id+'.') and '## Manuscript\n' not in body,
            chapter_id+' needs just the Manuscript body')
    opening = body[:first.start()].rstrip()
    chunks = list(re.finditer(r'\S.*?(?=\n\n|\Z)', opening, re.S))
    prefix, size = _STARTS[chapter_id]
    matches = [j for j, chunk in enumerate(chunks) if chunk[0].startswith(prefix)]
    require(len(matches)==1 and matches[0]+size<=len(chunks),chapter_id+' introduction changed')
    i = matches[0]
    j = i+size-1
    ranges = [('intro',chunks[i].start(),chunks[j].end())]
    if chapter_id=='CH24':
        # This closing sentence group is beyond the final formal check.
        end = len(body.rstrip())
        start = body.rfind('\n\n', 0, end)+2
        require(start>first.start() and body.startswith(_ENDING,start), 'Chapter 24 conclusion changed')
        ranges.append(('bridge',start,end))
    if chapter_id=='CH25':
        require(chunks[j+1][0].startswith(_BRIDGE), 'Missing transition into Book IX')
        ranges.append(('bridge',chunks[j+1].start(),chunks[j+1].end()))
    if chapter_id=='CH26':
        # Retain the criterion and its definitions. The last sentence only
        # points to an internal planning file. Resume at the numerical example.
        end = body.find(_PLAN,chunks[i].start(),chunks[i].end())
        require(end>0 and body[:end].endswith('as a theorem.') and
                chunks[j+1][0].startswith('The first integer outside the test'),
                'Chapter 26 boundary changed')
        ranges = [('intro',chunks[i].start(),end),
                  ('intro',chunks[j+1].start(),chunks[j+1].end())]
    result = []
    for kind, a, b in ranges:
        text = body[a:b]
        # Only the internal Chapter 23 reference may survive as Markdown.
        plain = MATH.sub('',text).replace('[master theorem](CH23.md)','master theorem')
        require(text and text==text.strip() and
                not re.search(r'\$|!\[|\]\(|<|[\x60]|\.md\b|\.\./|\b(?:ARC|Sessions|Archive|Sources)\b',
                              plain), chapter_id+' review introductory passage')
        result.append((kind,a,text))
    return result
