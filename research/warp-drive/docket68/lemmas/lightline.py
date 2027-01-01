"""lightline.py -- takes the line of item 1033 off a page's text again, exactly: what is left is the page as it read before.
The line tells which light the page means and what makes it (lightpages_1033.py writes and checks it). Programs of the record
that count a page's lines, or look a word up by the number of its line, read the page through unlit()."""
import re

MARK = "*[Item 1033, which light is meant here."
LINE = re.compile(r"\*\[Item 1033, which light is meant here\..*?\]\*\n", re.S)


def unlit(t):
    """with a blank line before it the line came with two blank lines of its own; without one, with none; at a page's top, with one"""
    m = LINE.search(t) if isinstance(t, str) else None
    if not m: return t
    a, b = m.span()
    if a == 0: return t[b + 1:]
    return t[:a - 1] + t[b + 1:] if t[:a].endswith("\n\n") else t[:a] + t[b:]
