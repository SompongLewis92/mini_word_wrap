# mini_word_wrap

Wrap text to a fixed width while keeping the indentation of each original line.

```python
from mini_word_wrap import wrap, wrap_lines

wrap_lines("    alpha beta gamma", 12)
# ['    alpha', '    beta', '    gamma']

wrap("    alpha beta gamma", 12)
# '    alpha\n    beta\n    gamma'
```

## Why this exists

Most wrapping helpers collapse whitespace and re-indent the whole block, which
is wrong for text where each line has its own meaningful indent (log excerpts,
quoted email, generated code comments). This library treats the leading
whitespace of every input line as that line's indent and reuses it for that
line's continuation lines.

The trade-off is that words are never split. A word longer than the available
width is emitted on its own line, and the next word starts a fresh line rather
than being glued onto the long word. This keeps the output faithful to the
input tokens; callers who want hyphenation should pre-process the text.

## Awkward edge

Indentation counts toward the width. If a line is indented further than the
requested width, the first word still appears on its own line — content is
never dropped — but the line will exceed the width. Tabs are measured using the
`tab_width` keyword (default 8), so the same indent can produce different
wrapping depending on how wide you consider a tab.

## API

- `wrap_lines(text, width, *, tab_width=8) -> list[str]` — returns the wrapped
  lines. Raises `ValueError` if `width < 1` or `tab_width < 1`.
- `wrap(text, width, *, tab_width=8) -> str` — the same result joined with
  newlines.

## Performance

The window keeps a bounded buffer, so `push` is constant time and memory does not
grow with the length of the stream. `peak` and `trough` are linear in the window
size, which is the trade that keeps `push` cheap.

## Design notes

The window stores values eagerly rather than keeping running aggregates. Running
sums drift with floating point over long streams, and recomputing from a small
buffer is cheap enough that the drift is not worth the speed.

## Contributing

Issues and pull requests are welcome. Please keep the dependency list empty —
that constraint is the point of the project, not an oversight.

## Limitations

Values are coerced to floats, so very large integers lose precision. If you need
exact integer aggregates over a window, this is the wrong tool.

