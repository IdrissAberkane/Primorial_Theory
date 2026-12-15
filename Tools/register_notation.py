"""Offline inline notation for the source register. Input is plain prose, never markup.

Recognize the register's explicit scripts, complete numerical fractions, binomials,
sum signs and short math titles. Leave ambiguous products and symbolic quotients
linear. This is a formatter for this vocabulary, not a general TeX interpreter.
"""
import re
import unicodedata
from html import escape


_SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱʰʲʳˢʷᵃᵇᶜᵈᵉᶠᵍᵏˡᵐᵒᵖᵗᵘᵛˣʸᶻᴬᴮᴰᴱᴴᴵᴶᴷᴸᴹᴺᴼᴾᴿᵀᵁⱽᵂ'
_SUB = '₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥᵦᵧᵨᵩᵪ'
# At most two nested pairs occur inside a grouped exponent in this register.
_GROUP = r'\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)'
_TOKEN = re.compile(
    r'(?P<literal>(?:https?://|www\.)\S+|\b[0-9]{1,4}/[0-9]{1,2}/[0-9]{1,4}\b)'
    r'|(?P<tex>\$[^$\n]+\$)'
    r'|(?P<binom>binom\(([^,()]+),([^,()]+)\))'
    r'|(?P<sum>[Σ∑]_\{([^{}]+)\}\^\{([^{}]+)\})'
    r'|(?P<op>[Σ∑∏])'
    r'|(?P<frac>(?<![\w/\.])[0-9]+/[0-9]+(?![\w/^]|\.[0-9]))'
    r'|(?P<label>νq(?!\w)|Fᵦ)'
    rf'|(?P<sup>[{_SUP}]+(?:⁄[{_SUP}]+)?′?)'
    rf'|(?P<sub>[{_SUB}]+)'
    rf'|(?P<script>(?<=\S)[_^](?:{_GROUP}|\{{[^{{}}]+\}}|\[[^\]]+\][{_SUB}]*'
    rf'|(?<=\^)[πek]\([A-Za-z]\)|[−-]?[0-9]+|[A-Za-zα-ωΑ-Ωℓ][{_SUB}]*))'
)
_MATH = '<math xmlns="http://www.w3.org/1998/Math/MathML">{}</math>'


def _row(source):
    """MathML for simple limits, binomial entries and title math such as p^2."""
    tokens = re.findall(r'[0-9]+|[^\s]', source)
    parts = []
    for token in tokens:
        if token in ('^', '_') and parts:
            parts.append(token)
            continue
        tag = 'mn' if token.isdecimal() else 'mi' if token.isalpha() else 'mo'
        item = '<{0}>{1}</{0}>'.format(tag, escape(token))
        if parts and parts[-1] in ('^', '_'):
            tag = 'msup' if parts.pop() == '^' else 'msub'
            item = '<{0}>{1}{2}</{0}>'.format(tag, parts.pop(), item)
        parts.append(item)
    return '<mrow>' + ''.join(parts) + '</mrow>'


def _format(match, nested):
    token = match.group()
    kind = match.lastgroup
    if kind == 'literal':
        return escape(token)
    if kind == 'tex':
        body = token[1:-1]
        if re.fullmatch(r'[A-Za-z0-9.,()+−=<>\[\] ]+(?:\^[0-9]+|_[a-z])?[\]\)]?', body):
            return _MATH.format(_row(body))
        return escape(token)
    if kind == 'binom':
        top, bottom = token[6:-1].split(',')
        return _MATH.format('<mrow><mo>(</mo><mfrac linethickness="0">'
                            + _row(top) + _row(bottom) + '</mfrac><mo>)</mo></mrow>')
    if kind == 'sum':
        lower, upper = token[3:-1].split('}^{')
        return _MATH.format('<msubsup><mo>∑</mo>' + _row(lower) + _row(upper) + '</msubsup>')
    if kind == 'op':
        return _MATH.format('<mo>' + ('∑' if token == 'Σ' else token) + '</mo>')
    if kind == 'frac':
        if nested:
            return token
        a, b = token.split('/')
        return _MATH.format('<mfrac><mn>' + a + '</mn><mn>' + b + '</mn></mfrac>')
    if kind == 'label':
        # The two plain indices in the archive and GEN's taboo sets.
        return {'νq': 'ν<sub>q</sub>', 'Fᵦ': 'F<sub>B</sub>'}[token]
    if kind == 'script':
        tag = 'sup' if token[0] == '^' else 'sub'
        body = token[1:]
        if body.startswith(('(', '{')):
            body = body[1:-1]
        content = _inline(body, nested=True)
    else:
        tag = kind
        content = escape(unicodedata.normalize('NFKC', token).replace('⁄', '/'))
    return '<{0}>{1}</{0}>'.format(tag, content)


def _inline(s, nested=False):
    pieces = []
    start = 0
    for match in _TOKEN.finditer(s):
        pieces.append(escape(s[start:match.start()]))
        pieces.append(_format(match, nested))
        start = match.end()
    pieces.append(escape(s[start:]))
    return ''.join(pieces)


def html_text(s):
    """Return an HTML-safe fragment for a prose or title field, with no external assets."""
    return _inline(s)
