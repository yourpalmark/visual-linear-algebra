"""
Utilities for generating <details> HTML blocks in notebooks.

Usage
-----
from _html import h, p, c, pre, wrap, details

content = wrap(
    h("What magnitude() does") +
    p(f"The formula is {c('sqrt(x² + y²)')}") +
    pre("np.linalg.norm(v)  # → 5.0")
)
cell_source = details(f"💻 Under the hood — how magnitude() works", content)
"""

import re

# ── Styles ────────────────────────────────────────────────────────────────────
# Use <p> for headers, never <h4> — Jupyter's CSS makes heading tags oversized.
# Use monospace-only for inline code — dark backgrounds look like black boxes
# against JupyterLab's light UI.
# Keep <pre> dark — it's intentional and visually separates code from prose.

_HDR = "font-weight:600;font-size:14px;color:#b8860b;margin:16px 0 4px 0;"
_P   = "margin:4px 0 10px 0;line-height:1.7;"
_C   = "font-family:monospace;font-size:0.9em;"
_PRE = ("background:#1a2228;color:#c8d8e0;padding:12px 16px;"
        "border-left:3px solid #c8a800;border-radius:0 6px 6px 0;"
        "font-size:12px;line-height:1.6;overflow-x:auto;font-family:monospace;")


def esc(code: str) -> str:
    """
    HTML-escape code content for safe use inside <pre> blocks.

    Jupyter's markdown renderer processes content inside <pre> tags, causing:
      - # at the start of a line → rendered as an H1 heading (giant text)
      - < and >                  → interpreted as HTML tags (breaks rendering)
      - ** around text           → rendered as bold (e.g. x**2 becomes x2)
    This function prevents all three.
    """
    code = code.replace('&', '&amp;')
    code = code.replace('<', '&lt;')
    code = code.replace('>', '&gt;')
    code = code.replace('*', '&#42;')
    code = re.sub(r'^#', '&#35;', code, flags=re.MULTILINE)
    return code


def h(text: str) -> str:
    """Section header — styled <p>, not a heading tag."""
    return f'<p style="{_HDR}">{text}</p>'


def p(text: str) -> str:
    """Body paragraph."""
    return f'<p style="{_P}">{text}</p>'


def c(text: str) -> str:
    """Inline code — monospace only, no background."""
    return f'<code style="{_C}">{text}</code>'


def pre(code: str) -> str:
    """Dark code block. Escapes content automatically."""
    return f'<pre style="{_PRE}">{esc(code)}</pre>'


def wrap(content: str) -> str:
    """Indented content container inside a <details> block."""
    return f'<div style="padding:4px 0 4px 16px;">{content}</div>'


def details(summary: str, content: str) -> str:
    """
    A collapsed <details> block. Collapsed by default; click to expand.
    Pass the summary label and pre-wrapped content.
    """
    return f"<details>\n<summary><b>{summary}</b></summary>\n{content}\n</details>"
