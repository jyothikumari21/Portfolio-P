"""Small reusable, dependency-free Python web component renderer."""
from dataclasses import dataclass
from html import escape
from typing import Any

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}

@dataclass(frozen=True)
class Element:
    name: str
    children: tuple
    attrs: dict


def element(name: str, *children: Any, attrs=None) -> Element:
    return Element(name, children, attrs or {})


def render_declarations(declarations):
    return ';'.join(f'{key}:{value}' for key, value in declarations)


def render_styles(rules):
    return '\n'.join(f'{selector}{{{render_styles(values) if selector.startswith("@") else render_declarations(values)}}}' for selector, values in rules)


def render(node):
    if not isinstance(node, Element):
        return escape(str(node), quote=False)
    attrs = []
    for name, value in node.attrs.items():
        if value is None or value is False:
            continue
        if value is True:
            attrs.append(name)
            continue
        if name == 'style' and isinstance(value, (tuple, list)):
            value = render_declarations(value)
        attrs.append(f'{name}="{escape(str(value), quote=True)}"')
    opening = '<' + node.name + ((' ' + ' '.join(attrs)) if attrs else '') + '>'
    if node.name in VOID:
        return opening
    return opening + ''.join(render(child) for child in node.children) + '</' + node.name + '>'


def zoom_figure(src, alt, caption, zoom_id):
    """Native browser popover; no custom JavaScript or backend state needed."""
    return element('figure',
                   element('button', element('img', attrs={'src': src, 'alt': alt, 'class': 'zoomable', 'loading': 'lazy'}),
                           attrs={'class': 'image-link', 'type': 'button', 'popovertarget': zoom_id, 'aria-label': 'Enlarge: ' + alt}),
                   element('figcaption', caption),
                   element('div',
                           element('button', 'Close', attrs={'type': 'button', 'class': 'zoom-close', 'popovertarget': zoom_id, 'popovertargetaction': 'hide', 'aria-label': 'Close enlarged image'}),
                           element('img', attrs={'src': src, 'alt': alt, 'loading': 'lazy'}),
                           element('p', caption),
                           attrs={'id': zoom_id, 'popover': 'auto', 'class': 'image-popover', 'role': 'dialog', 'aria-label': alt}))
