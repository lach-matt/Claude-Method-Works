#!/usr/bin/env python3
"""Dump assemble.py's label->number map of a reader tree as JSON (reader's own script).

usage: labelmap.py TREE OUT.json
"""
import json, os, sys

tree, out = sys.argv[1:3]
sys.path.insert(0, tree)
os.chdir(tree)
import assemble as a  # noqa: E402

numbered, labels, p1 = a.number(a.load())
final, cnum, order, p2 = a.resolve(numbered, labels)
json.dump(labels, open(out, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
print('labels', len(labels), 'problems', len(p1 + p2))
