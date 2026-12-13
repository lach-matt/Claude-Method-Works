#!/bin/bash
# Scratch merge of P-I11: fresh copy of the reader directory, items 1-13, crosswalk row and notes, then the checks.
set -e
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/scratch/pi11
C=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pi11calc
REAL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader
rm -rf "$S/reader"
cp -r "$REAL" "$S/reader"
rm -rf "$S/reader/.git"
cp "$C/P-I11.md" "$S/reader/proofs/P-I11.md"
cd "$C"
python3 -I items.py "$S/reader" | tail -2
python3 -I - "$S/reader" <<'EOF'
import sys, os, re
S = sys.argv[1]
P = open(os.path.join(S, 'proofs/P-I11.md'), encoding='utf-8').read().split('\n')
N = [i + 1 for i, l in enumerate(P) if '{#lem:s22-c-roots}' in l][0]
row = [l for l in P if l.startswith('lem:s22-c-roots\t')][0]
assert len([l for l in P if 'lem:s22-c-roots\t' in l]) == 1
assert ('PENDING:%d' % N) in row, (N, row[:80])
notes, cur = {}, None
for l in P:
    m = re.match(r'- (crosswalk/\S+\.tsv), (\S+): "(.*)', l)
    if m:
        cur = [m.group(1), m.group(2), m.group(3)]
        notes.setdefault(cur[0], {})
    elif cur is not None:
        cur[2] += ' ' + l.strip()
    if cur is not None and cur[2].endswith('".'):
        notes[cur[0]][cur[1]] = cur[2][:-2]
        cur = None
for f, d in notes.items():
    p = os.path.join(S, f)
    L = open(p, encoding='utf-8').read().split('\n')
    out = []
    for ln in L:
        fs = ln.split('\t')
        if fs and fs[0] in d and d[fs[0]] is not None:
            assert len(fs) == 4
            fs[3] = (fs[3] + "; " if fs[3].strip() else "") + d[fs[0]]
            d[fs[0]] = None
            ln = '\t'.join(fs)
        out.append(ln)
        if f.endswith('41-s22-kerr-face.tsv') and fs and fs[0] == 'lem:iii-i11-2-1':
            out.append(row)
    assert all(v is None for v in d.values()), d
    open(p, 'w', encoding='utf-8').write('\n'.join(out))
print("crosswalk: label line", N, {k: len(v) for k, v in notes.items()})
EOF
cd "$S/reader"
awk -F'\t' 'NF!=4 && NF!=0 {print "BAD FIELDS", FILENAME, NR, NF}' crosswalk/41-s22-kerr-face.tsv crosswalk/42-s23-augmentation.tsv crosswalk/43-s24-tame.tsv
echo "--- lint --chapters"; python3 lint.py --chapters | tail -1
echo "--- assemble --check"; python3 assemble.py --check | tail -1
echo "--- assemble"; python3 assemble.py | tail -1
echo "--- lint --paper"; python3 lint.py --paper | tail -1
echo "--- lint on the three changed chapters"; python3 lint.py chapters/41-s22-kerr-face.md chapters/42-s23-augmentation.md chapters/43-s24-tame.md | tail -1
