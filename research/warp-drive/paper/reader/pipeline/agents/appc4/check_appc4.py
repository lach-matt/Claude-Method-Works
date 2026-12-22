"""A-APPC4 checks on P-APPC2.new.md against the source.  usage: check_appc4.py SRC NEW"""
import difflib, re, sys
SRC, NEW = sys.argv[1], sys.argv[2]
A = open(SRC, encoding='utf-8').read().split('\n'); B = open(NEW, encoding='utf-8').read().split('\n')
tsv = lambda l: '\t' in l and '@PENDING:' in l
bad = 0
# 1. lengths: every non-TSV line <= 121; every added or changed line (non-TSV) <= 120
long_ = [(i + 1, len(l)) for i, l in enumerate(B) if not tsv(l) and len(l) > 121]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
added = []
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op in ('replace', 'insert'): added += list(range(b0, b1))
added_long = [(i + 1, len(B[i])) for i in added if not tsv(B[i]) and len(B[i]) > 120]
added_tsv = [(i + 1, B[i].split('\t')[0].strip()) for i in added if tsv(B[i])]
print('non-TSV lines > 121:', long_); print('added/changed non-TSV lines > 120:', added_long)
print('added/changed lines:', len(added), '; of them TSV rows:', len(added_tsv))
print('longest added non-TSV line:', max((len(B[i]), i + 1) for i in added if not tsv(B[i])))
bad += bool(long_) + bool(added_long)
# 2. forbidden starts of wrapped lines (not displays: 4+ spaces; not the first line of a list item)
BAD = ('+ ', '- ', '* ', '> ', '#', '=', '|')
fs = []
for i in added:
    l = B[i]
    if l.startswith('    ') or tsv(l) or l == '': continue
    if l.startswith('- ') or l.startswith('#'):
        # a list item or a heading at column 0 is a line start by design, if it was one before
        if i > 0 and B[i - 1] != '' and not l.startswith('- [['):
            fs.append((i + 1, l[:40]))
        continue
    if l.lstrip().startswith(BAD): fs.append((i + 1, l[:40]))
print('forbidden starts in added lines:', fs); bad += bool(fs)
# whole file, same rule (wrapped prose lines only)
fsall = [(i + 1, l[:40]) for i, l in enumerate(B) if l.startswith('  ') and not l.startswith('    ') and l.lstrip().startswith(BAD)]
print('forbidden starts anywhere in 2-space continuation lines:', fsall)
# 3. labels lowercase
labs = re.findall(r'\[\[([^\]]+)\]\]', '\n'.join(B)) + re.findall(r'\{#([^}]+)\}', '\n'.join(B))
up = sorted(set(l for l in labs if l != l.lower()))
print('labels with capitals:', up); bad += bool(up)
# 4. pending markers and slots, before Placement
def stats(L):
    ip = L.index('### Placement'); body = '\n'.join(L[:ip])
    return ip + 1, body.count('[[pending:'), body.count('⟨to be entered⟩'), sorted(set(re.findall(r'\[\[pending:([^\]]+)\]\]', body)))
sa, sb = stats(A), stats(B)
print('source: Placement at %d, pending markers %d, slots %d' % sa[:3]); print('new:    Placement at %d, pending markers %d, slots %d' % sb[:3])
print('pending names equal:', sa[3] == sb[3]); bad += (sa[1:] != sb[1:])
# two pending markers on one line?
two = [(i + 1) for i, l in enumerate(B[:sb[0]]) if l.count('[[pending:') > 1]
print('lines with two pending markers before Placement:', two)
# 5. no file or program names, code or AI words in the appendix text (lines before Placement that were added/changed)
pat = re.compile(r'\.py\b|\.md\b|\.json\b|\.tsv\b|COMB27|ZSC|ZSY|XSC|P-GRD|SCOPE|DZ-FIX|levelM|evaluator|PROD-PREP|'
                 r'\bAI\b|\bClaude\b|\bmodel\b|\bagent\b|\bscript\b|\bcode\b|switch|SK_|SH_|DZ_|P27_|SL_', re.I)
hits = [(i + 1, m.group(0)) for i in added if i < sb[0] - 1 for m in [pat.search(B[i])] if m]
print('file/program/code/AI words in changed appendix lines:', hits); bad += bool(hits)
# 6. PENDING rows resolve to their labels
ip = B.index('### Placement'); pos = {}
for n, l in enumerate(B[:ip], 1):
    for lab in re.findall(r'\{#([^}]+)\}', l): pos[lab] = n
rows = [(m.group(1), int(m.group(2))) for l in B for m in [re.match(r'^    ([^\t]+)\tpaper/reader/proofs/P-APPC2\.md@PENDING:(\d+)\t', l)] if m]
wrong = [(l, n, pos.get(l)) for l, n in rows if pos.get(l) != n]
print('PENDING rows: %d, wrong: %s' % (len(rows), wrong)); bad += bool(wrong) + (len(rows) != 90)
print('RESULT', 'PASS' if not bad else 'FAIL (%d)' % bad)
