#!/usr/bin/env python3
"""Wrap a Markdown review greedily at 120: one logical line per paragraph or list item in, wrapped lines out.
A list item's continuation is indented to its text; headings, blank lines and fenced blocks are copied.
No wrapped line may start with a forbidden string: a break before such a word moves one word down. Usage: wrapmd.py IN OUT"""
import sys, re
W = 120
BAD = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
def bad(words, k):
    return bool(BAD.match(" ".join(words[k:k + 2])))
out = []; fence = False
for line in open(sys.argv[1], encoding="utf-8").read().split("\n"):
    if line.startswith("```"):
        fence = not fence; out.append(line); continue
    if fence or not line.strip() or line.startswith("#") or len(line) <= W:
        out.append(line); continue
    m = re.match(r"^(\s*(?:- |\d+\. )?)", line)
    first = m.group(1); cont = " " * len(first)
    words = line[len(first):].split(" ")
    assert all(words), ("double space", line[:60])
    lines, cur, n = [], [words[0]], len(first) + len(words[0])
    pre = first
    for k in range(1, len(words)):
        w = words[k]
        if n + 1 + len(w) > W:
            if bad(words, k) and len(cur) > 1:
                moved = cur.pop()
                lines.append(pre + " ".join(cur)); pre = cont
                cur = [moved, w]; n = len(cont) + len(moved) + 1 + len(w)
            else:
                lines.append(pre + " ".join(cur)); pre = cont
                cur = [w]; n = len(cont) + len(w)
        else:
            cur.append(w); n += 1 + len(w)
    lines.append(pre + " ".join(cur))
    for l in lines[1:]:
        assert not BAD.match(l[len(cont):]), l
    out.extend(lines)
txt = "\n".join(out)
open(sys.argv[2], "w", encoding="utf-8").write(txt)
L = txt.split("\n")
print("lines", len(L), "max", max(len(l) for l in L), "over", [i + 1 for i, l in enumerate(L) if len(l) > W][:10])
