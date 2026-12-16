"""One local reading route with an explicit, independently testable origin."""
from html import escape


def routed(origin,target,text=None,html=False):
    label=target if text is None else text
    if not html:
        label=escape(label,quote=False)
    return f'<a data-origin="{escape(origin)}" href="#{escape(target)}">{label}</a>'
