#!/usr/bin/env python3
"""Reflow the Comparison of rest.md (between '### Comparison' and '### Crosswalk rows') at 120 columns."""
import re, sys
W = 120
BAD = re.compile(r"^(\+ |\* |> |#|=|\||- )")
p = sys.argv[1]
L = open(p, encoding='utf-8').read().split('\n')
a = next(i for i, l in enumerate(L) if l.startswith('### Comparison'))
b = next(i for i, l in enumerate(L) if l.startswith('### Crosswalk rows'))
body = L[a + 1:b]
blocks = []  # (first_prefix, cont_prefix, words) or ('', None, None) for blank
for l in body:
    if not l.strip():
        blocks.append(None); continue
    m = re.match(r'^(\s*)(- |\d+\. )(.*)$', l)
    if m:
        ind, mk, rest = m.groups()
        blocks.append([ind + mk, ind + ' ' * len(mk), rest.split(' ')])
    elif blocks and blocks[-1] is not None:
        blocks[-1][2].extend(l.strip().split(' '))
    else:
        blocks.append(['', '', l.split(' ')])
out = []
for bl in blocks:
    if bl is None:
        out.append(''); continue
    fp, cp, words = bl
    words = [w for w in words if w != '']
    lines, cur, pre = [], [], fp
    for w in words:
        cand = pre + ' '.join(cur + [w])
        if cur and len(cand) > W:
            nxt = [w]
            while BAD.match(' '.join(nxt) + ' ') and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(pre + ' '.join(cur)); cur = nxt; pre = cp
        else:
            cur.append(w)
    lines.append(pre + ' '.join(cur))
    for ln in lines[1:]:
        if BAD.match(ln.strip()):
            raise SystemExit('bad start: ' + ln[:60])
    out.extend(lines)
L[a + 1:b] = out
open(p, 'w', encoding='utf-8').write('\n'.join(L))
