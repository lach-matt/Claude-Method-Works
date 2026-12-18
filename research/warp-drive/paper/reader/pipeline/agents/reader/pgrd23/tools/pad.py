#!/usr/bin/env python3
"""Re-pad display lines that end in a label so that they are at most 120 characters. Usage: pad.py FILE"""
import re, sys
p = sys.argv[1]
L = open(p, encoding='utf-8').read().split('\n')
for i, l in enumerate(L):
    m = re.match(r'^(    .*?\S)\s+(\{#eq:[a-z0-9\-]+\})$', l)
    if m:
        body, lab = m.group(1), m.group(2)
        gap = max(2, 120 - len(body) - len(lab))
        new = body + ' ' * gap + lab
        if len(new) > 120:
            raise SystemExit('too long at %d: %d' % (i + 1, len(new)))
        L[i] = new
open(p, 'w', encoding='utf-8').write('\n'.join(L))
