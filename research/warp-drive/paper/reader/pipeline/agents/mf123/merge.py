#!/usr/bin/env python3
"""Apply the Placement items of proofs/P-F123.md (pinned f4542afa) to chapters/.

Usage: merge.py PROOF CHAPTERS_DIR [--dry]
Every old text must occur exactly once as whole lines in its chapter and in all chapters, at its turn.
"""
import os, sys

proof_path, chdir = sys.argv[1], sys.argv[2]
dry = '--dry' in sys.argv
P = open(proof_path, encoding='utf-8').read().split('\n')


def pl(a, b):
    """proof lines a..b inclusive, 1-based"""
    return P[a - 1:b]


CH = {
    '87': '87-ten-l5.md', '90': '90-scope.md', '01': '01-introduction.md', '03': '03-theorems.md',
    '00': '00-front.md', '95': '95-standard-results.md', '98': '98-references.md',
}

files = sorted(f for f in os.listdir(chdir) if f.endswith('.md'))
text = {f: open(os.path.join(chdir, f), encoding='utf-8').read() for f in files}
lines = {f: t.split('\n') for f, t in text.items()}


def occurrences(seq, block):
    n = len(block)
    return [i for i in range(len(seq) - n + 1) if seq[i:i + n] == block]


def check_once(fname, block, what):
    own = occurrences(lines[fname], block)
    total = sum(len(occurrences(lines[f], block)) for f in files)
    ok = len(own) == 1 and total == 1
    print(f'{what}: {fname} own={len(own)} all={total} at line {own[0] + 1 if own else None}', 'OK' if ok else 'FAIL')
    if not ok:
        sys.exit(f'STOP: {what} fails')
    return own[0]


# (item, chapter, old range, new range)
REPL = [
    ('2', '87', (814, 822), (826, 838)),
    ('3', '87', (842, 843), (847, 848)),
    ('4', '87', (852, 858), (862, 869)),
    ('5a', '87', (874, 877), (881, 886)),
    ('5b', '87', (890, 891), (895, 897)),
    ('6', '87', (901, 904), (908, 914)),
    ('7', '87', (918, 919), (923, 925)),
    ('8', '87', (929, 954), (958, 974)),
    ('9', '87', (978, 993), (997, 1008)),
    ('10a', '87', (1013, 1014), (1018, 1019)),
    ('10b', '87', (1023, 1026), (1030, 1033)),
    ('10c', '87', (1037, 1038), (1042, 1044)),
    ('11', '87', (1048, 1057), (1061, 1071)),
    ('12', '90', (1075, 1086), (1090, 1105)),
    ('13', '01', (1109, 1111), (1115, 1117)),
    ('14', '03', (1121, 1122), (1126, 1128)),
    ('15', '00', (1132, 1133), (1137, 1138)),
    ('16i', '95', (1143, 1147), (1151, 1159)),
    ('17ii', '98', (1202, 1203), (1207, 1208)),
]

# sanity on the ranges: no blank at either end, neighbours blank
for it, ch, o, n in REPL:
    for a, b in (o, n):
        assert P[a - 1].strip() and P[b - 1].strip(), (it, a, b)
        assert P[a - 2] == '' and P[b] == '', (it, a, b)

# base check: every old text once, as whole lines, in its chapter and in all chapters
print('== base check')
base_pos = {}
for it, ch, o, n in REPL:
    base_pos[it] = check_once(CH[ch], pl(*o), f'item {it} old (base)')
# anchors at base
f87 = CH['87']
anchor1 = ['one these rules give; [[sec:tab-d-tables]] says where they differ.', '',
           '### Continuation beyond the seed {#sec:tl5-beyond}']
a1 = check_once(f87, anchor1, 'item 1 anchor (base)')
f95 = CH['95']
occ = [i for i, s in enumerate(lines[f95]) if s.startswith('**Theorem {#thm:std-ctg-neighbourhood}**')]
assert len(occ) == 1
j = occ[0]
while lines[f95][j + 1] != '':
    j += 1
print('item 16 anchor (base): last line of thm:std-ctg-neighbourhood at', j + 1, repr(lines[f95][j][-40:]))
assert lines[f95][j].endswith('(p. 3).')
assert lines[f95][j + 2].startswith('### Higher-dimensional black holes')
# the new labels are not defined anywhere
blk1 = pl(1, 787)
assert P[787] == '' and P[788] == '### Placement'
import re
newlabels = re.findall(r'\{#([a-z]+:[a-z0-9-]+)\}', '\n'.join(blk1)) + ['thm:std-cp-rendall']
for lab in newlabels:
    hits = [f for f in files if '{#' + lab + '}' in text[f]]
    assert not hits, (lab, hits)
print('new labels', len(newlabels), 'none defined in chapters')

if dry:
    sys.exit(0)

print('== apply in order')
report = []
for it, ch, o, n in REPL:
    f = CH[ch]
    i = check_once(f, pl(*o), f'item {it} old (at its turn)')
    lines[f][i:i + (o[1] - o[0] + 1)] = pl(*n)
    report.append((it, f, base_pos[it] + 1, o[1] - o[0] + 1, n[1] - n[0] + 1))
    if it == '11':
        # item 1 after all chapter-87 replacements before the insertion point? No: insert now, after item 11,
        # all chapter-87 items are applied; the insertion point is between items 6 and 7.
        pass

# item 1: insert the section (proof 1-787) after the anchor paragraph, one blank before and one after
i = check_once(f87, anchor1, 'item 1 anchor (at its turn)')
# lines[f87][i] is the anchor; i+1 blank; i+2 heading
lines[f87][i + 2:i + 2] = blk1 + ['']
print('item 1 inserted', len(blk1), 'lines at line', i + 3)

# item 16 (ii) and (iii)
occ = [k for k, s in enumerate(lines[f95]) if s.startswith('**Theorem {#thm:std-ctg-neighbourhood}**')]
assert len(occ) == 1
j = occ[0]
while lines[f95][j + 1] != '':
    j += 1
assert lines[f95][j].endswith('(p. 3).')
ext = pl(1164, 1177)
assert P[1162] == '' and P[1177] == ''
new_entry = pl(1181, 1192)
assert P[1179] == '' and P[1192] == ''
lines[f95][j + 1:j + 1] = ext + [''] + new_entry
print('item 16 (ii) appended', len(ext), 'lines after line', j + 1, '; (iii)', len(new_entry), 'lines at', j + 2 + len(ext) + 1)

for f in (CH[c] for c in CH):
    out = '\n'.join(lines[f])
    if out != text[f]:
        open(os.path.join(chdir, f), 'w', encoding='utf-8').write(out)
        print('wrote', f)

# after: each new text once; no old text left
print('== after')
for it, ch, o, n in REPL:
    f = CH[ch]
    nn = sum(len(occurrences(lines[g], pl(*n))) for g in files)
    oo = sum(len(occurrences(lines[g], pl(*o))) for g in files)
    own = occurrences(lines[f], pl(*n))
    print(f'item {it}: new at {f}:{own[0] + 1}-{own[0] + n[1] - n[0] + 1} (all={nn}), old left={oo}')
for name, blk in (('1', blk1), ('16ii', ext), ('16iii', new_entry)):
    for g in files:
        oc = occurrences(lines[g], blk)
        if oc:
            print(f'block {name}: {g}:{oc[0] + 1}-{oc[0] + len(blk)} count {len(oc)}')
