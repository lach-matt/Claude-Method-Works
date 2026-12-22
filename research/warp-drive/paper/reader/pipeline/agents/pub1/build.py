import os, re, subprocess, hashlib, sys
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
W = os.path.dirname(os.path.abspath(__file__)) + '/'
C71 = R + 'chapters/71-explicit-constants.md'; C96 = R + 'chapters/96-tables.md'
L71 = open(C71, encoding='utf-8').read().split('\n'); L96 = open(C96, encoding='utf-8').read().split('\n')
# (id, chapter, first line, last line (1-based, inclusive), title, file)
ITEMS = [
 ('T1', 71, 169, 170, 'rem:gap-sums, its last sentence', 'T01'),
 ('T2', 71, 2834, 2846, 'sec:is, the opening paragraph after the list of results', 'T02'),
 ('T3', 71, 2587, 2587, 'def:uc-choice, the display eq:uc-choice', 'T03'),
 ('T4', 71, 2604, 2604, 'lem:uc-admissible, the display eq:uc-deltas', 'T04'),
 ('T5', 71, 2610, 2615, 'lem:uc-admissible, proof: the constants, (G) and (G⁺)', 'T05'),
 ('T6', 71, 2625, 2627, 'lem:uc-admissible, proof: ε and α', 'T06'),
 ('T7', 71, 3214, 3232, 'new sec:is-z (lem:is-disc, lem:is-z3) and the new prop:is-lambda', 'T07'),
 ('T8', 71, 3250, 3262, 'new lem:is-gap-z; thm:is-gap, statement and first lines of the proof', 'T08'),
 ('T9', 71, 3322, 3325, 'thm:is-gap, end of the proof; new cor:is-lower', 'T09'),
 ('T10', 71, 3329, 3329, 'prop:is-count (a), statement', 'T10'),
 ('T11', 71, 3335, 3348, 'prop:is-count (a), proof', 'T11'),
 ('T12', 71, 3446, 3465, 'cor:is-flat, statement and proof', 'T12'),
 ('T13', 71, 3469, 3487, 'rem:is-summary', 'T13'),

 ('T14', 96, 260, 260, 'new sec:tab-is with sec:tab-is-real and sec:tab-is-complex, before sec:tab-t49', 'T15'),
]
def chap(c): return L71 if c == 71 else L96
blocks = []
for tid, c, a, b, title, f in ITEMS:
    old = chap(c)[a-1:b]
    new = open(W + 'new/' + f + '.txt', encoding='utf-8').read().rstrip('\n').split('\n')
    blocks.append((tid, c, a, b, title, old, new))
# checks: each old text occurs exactly once as whole lines; blocks disjoint
def count_occ(lines, blk):
    n = len(blk); return sum(1 for i in range(len(lines)-n+1) if lines[i:i+n] == blk)
for tid, c, a, b, title, old, new in blocks:
    k = count_occ(chap(c), old)
    assert k == 1, (tid, k)
spans = sorted((c, a, b, tid) for tid, c, a, b, *_ in blocks)
for x, y in zip(spans, spans[1:]):
    if x[0] == y[0]: assert x[2] < y[1], (x, y)
# apply
def apply(lines, items):
    out = list(lines)
    for tid, c, a, b, title, old, new in sorted(items, key=lambda t: -t[2]):
        assert out[a-1:b] == old
        out[a-1:b] = new
    return out
M71 = apply(L71, [x for x in blocks if x[1] == 71]); M96 = apply(L96, [x for x in blocks if x[1] == 96])
os.makedirs(W + 'merged', exist_ok=True)
open(W + 'merged/71-explicit-constants.md', 'w', encoding='utf-8').write('\n'.join(M71))
open(W + 'merged/96-tables.md', 'w', encoding='utf-8').write('\n'.join(M96))
# line lengths and wrapped-line starts in new texts
bad = []
for tid, c, a, b, title, old, new in blocks:
    for i, l in enumerate(new):
        if len(l) > 121: bad.append((tid, i+1, 'len', len(l)))
        if i > 0 and new[i-1].strip() and not l.startswith('    ') and re.match(r'(\+ |- |\* |> |#|=|\|)', l) \
           and not l.startswith('|') and not l.startswith('####') and not l.startswith('###'):
            bad.append((tid, i+1, 'start', l[:20]))
print('problems:', bad)
md5 = lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
print('HEAD md5', md5(C71), md5(C96))
pickle_out = W + 'blocks.pkl'
import pickle; pickle.dump(blocks, open(pickle_out, 'wb'))
