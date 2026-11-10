"""Word wrapping that preserves the indentation of each input line.

The policy is deliberately narrow: a line's leading whitespace (spaces and
tabs) is measured as a prefix width, and wrapped continuation lines are
indented with that same prefix. Words are never broken, so a single word
longer than the available width is emitted on its own line rather than split.

This keeps the implementation small and predictable. Callers who need
hyphenation or long-word splitting should pre-process the text.
"""

from __future__ import annotations

import re
from typing import Iterable, List

__all__ = ["wrap", "wrap_lines"]

_INDENT_RE = re.compile(r"^[ \t]*")
_WHITESPACE_RE = re.compile(r"\s+")


def _prefix_width(prefix: str, tab_width: int) -> int:
    """Return the display width of `prefix` using `tab_width` for tabs."""
    width = 0
    for ch in prefix:
        if ch == "\t":
            width += tab_width
        else:
            width += 1
    return width


def wrap_lines(text: str, width: int, *, tab_width: int = 8) -> List[str]:
    """Wrap `text` to `width` columns, returning a list of lines.

    Each input line's leading whitespace is preserved as the indent for that
    line and every continuation line it produces. The indent counts toward
    the width, so a line indented further than `width` still emits its first
    word (nothing is dropped). Blank lines are preserved as empty strings.

    `tab_width` controls how many columns a tab contributes when measuring
    the indent. It defaults to 8, matching the common terminal convention.
    """
    if width < 1:
        raise ValueError("width must be >= 1")
    if tab_width < 1:
        raise ValueError("tab_width must be >= 1")

    result: List[str] = []
    for raw in text.split("\n"):
        indent = _INDENT_RE.match(raw).group(0)
        body = raw[len(indent):]
        words = [w for w in _WHITESPACE_RE.split(body) if w]
        if not words:
            result.append(indent)
            continue

        indent_cols = _prefix_width(indent, tab_width)
        # A word longer than the remaining space is placed alone on a line;
        # the next word starts a fresh line rather than being glued on.
        current = indent
        used = indent_cols
        first_on_line = True
        for word in words:
            word_len = len(word)
            if first_on_line:
                current += word
                used += word_len
                first_on_line = False
                continue
            if used + 1 + word_len <= width:
                current += " " + word
                used += 1 + word_len
            else:
                result.append(current)
                current = indent + word
                used = indent_cols + word_len
        result.append(current)
    return result


def wrap(text: str, width: int, *, tab_width: int = 8) -> str:
    """Wrap `text` to `width` columns and join the lines with newlines.

    This is a thin convenience wrapper over :func:`wrap_lines`; see that
    function for the wrapping policy.
    """
    return "\n".join(wrap_lines(text, width, tab_width=tab_width))
