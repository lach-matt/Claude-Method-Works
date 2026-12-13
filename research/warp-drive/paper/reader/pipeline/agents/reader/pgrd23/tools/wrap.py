#!/usr/bin/env python3
"""Wrap a source of one-line paragraphs at 120 columns.

Lines starting with four spaces (displays) and headings are kept verbatim. A paragraph is wrapped greedily; a break
is moved one word earlier while the next line would start with a Markdown marker or an ASCII hyphen-space.
Usage: wrap.py SRC OUT
"""
import re, sys

W = 120
BAD = re.compile(r"^(\+ |\* |> |#|=|\||- )")


def wrap(par):
    words = par.split(" ")
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > W:
            nxt = [w]
            while BAD.match(" ".join(nxt) + " ") and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(" ".join(cur))
            cur = nxt
        else:
            cur.append(w)
    lines.append(" ".join(cur))
    for ln in lines[1:]:
        if BAD.match(ln):
            raise SystemExit("cannot avoid a bad start: " + ln[:60])
    for ln in lines:
        if len(ln) > W:
            raise SystemExit("too long: " + ln[:60])
    return lines


def main(src, out):
    res = []
    for ln in open(src, encoding="utf-8").read().split("\n"):
        if ln.startswith("    ") or ln.startswith("#") or not ln.strip():
            res.append(ln)
        else:
            res.extend(wrap(ln))
    open(out, "w", encoding="utf-8").write("\n".join(res).replace("~", " "))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
