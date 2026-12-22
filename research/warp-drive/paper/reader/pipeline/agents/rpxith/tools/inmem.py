#!/usr/bin/env python3
"""Assemble a reader tree in memory and lint the assembled text, writing nothing (reader's own script).
usage: inmem.py TREE"""
import os, sys
tree = sys.argv[1]; sys.path.insert(0, tree); os.chdir(tree)
import assemble as a
import lint
numbered, labels, p1 = a.number(a.load())
final, cnum, order, p2 = a.resolve(numbered, labels)
body, p3 = a.appendix_a(order, cnum)
text = "\n".join(final)
if "{{APPENDIX-A}}" in text:
    text = text.replace("{{APPENDIX-A}}", "\n".join(body))
hits = lint.scan_text("PAPER.md", text, assembled=True)
print(p1 + p2 + p3, len(hits))
for h in hits[:20]:
    print(h)
