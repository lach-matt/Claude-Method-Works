#!/usr/bin/env python3
"""R2-H: label dependency analysis for the non-circularity claim of Ch 32 (40-s21-parameters.md, lines 84-86).

Blocks: a result block runs from the line carrying its {#label} (a bold result header) to the line before the next
bold result header or heading. For each block we list the [[refs]] it contains. Chapter order follows the file order
of chapters/ (38a sorts after 38, as printed: Ch 30 is between Ch 29 and Ch 31).
Usage: python3 deps.py
"""
import os, re, sys
C = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
files = sorted(f for f in os.listdir(C) if f.endswith('.md'))
order = {f: i for i, f in enumerate(files)}
HDR = re.compile(r'^\*\*(Lemma|Proposition|Theorem|Corollary|Definition|Remark)\b')
HEAD = re.compile(r'^#{2,6} ')
DEF = re.compile(r'\{#([a-z]+:[a-z0-9\-]+)\}')
REF = re.compile(r'\[\[([a-z]+:[a-z0-9_\-]+)\]\]')
where = {}      # label -> (file, line)
block = {}      # label of a result -> (file, start, end, refs list with line numbers)
sect = {}       # label -> enclosing section label (### level)
for f in files:
    L = open(os.path.join(C, f), encoding='utf-8').read().split('\n')
    cur_sec = None
    starts = []
    for i, l in enumerate(L):
        for m in DEF.finditer(l):
            where[m.group(1)] = (f, i + 1)
        if HEAD.match(l):
            m = DEF.search(l)
            if l.startswith('### ') and m:
                cur_sec = m.group(1)
            starts.append((i, None))
        elif HDR.match(l):
            m = DEF.search(l)
            starts.append((i, m.group(1) if m else None))
        for m in DEF.finditer(l):
            sect[m.group(1)] = cur_sec
    starts.append((len(L), None))
    for (a, lab), (b, _) in zip(starts, starts[1:]):
        if lab:
            refs = [(j + 1, m.group(1)) for j in range(a, b) for m in REF.finditer(L[j])]
            block[lab] = (f, a + 1, b, refs)
            # equations and items defined inside the block belong to it
            for j in range(a, b):
                for m in DEF.finditer(L[j]):
                    if m.group(1) != lab:
                        block.setdefault(m.group(1), (f, a + 1, b, refs))

U = '40-s21-parameters.md'
own = {lab for lab, (f, _) in where.items() if f == U}
if __name__ == '__main__':
    print('== forward citations from Ch 32 (labels defined in a later file)')
    L = open(os.path.join(C, U), encoding='utf-8').read().split('\n')
    fwd = {}
    for i, l in enumerate(L):
        for m in REF.finditer(l):
            lab = m.group(1)
            if lab in where and order[where[lab][0]] > order[U]:
                fwd.setdefault(lab, []).append(i + 1)
    for lab, ls in sorted(fwd.items(), key=lambda kv: (order[where[kv[0]][0]], where[kv[0]][1])):
        print(f'{lab:28} defined {where[lab][0]}:{where[lab][1]} (section {sect.get(lab)}); cited at lines {ls}')
    print()
    print('== for each forward-cited result: its block, and the Ch 32 labels and later-chapter labels it cites')
    for lab in sorted(fwd, key=lambda k: (order[where[k][0]], where[k][1])):
        if lab not in block:
            print(lab, '(not a result block)'); continue
        f, a, b, refs = block[lab]
        in32 = sorted({r for _, r in refs if r in own})
        later = sorted({r for _, r in refs if r in where and order[where[r][0]] > order[U]})
        print(f'-- {lab} [{f}:{a}-{b}]')
        print('   cites Ch 32:', ', '.join(in32) or '(none)')
        print('   cites later than Ch 32:', ', '.join(later) or '(none)')
