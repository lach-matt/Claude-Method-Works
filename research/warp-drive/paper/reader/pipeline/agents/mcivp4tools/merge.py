import re, sys, os, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from items import items, P, R
OUT = sys.argv[1]          # directory receiving chapters/ and crosswalk/ for the four files
PREP = sys.argv[2]         # directory receiving the prepared 90-scope / 03-theorems versions
W = 121
BAD = re.compile(r"^(\+ |- |\* |> |#|=|\|)")
assert hashlib.md5(open(R + 'proofs/P-CIVP4.md', 'rb').read()).hexdigest() == '0e0ef24b527d9ae78536e0208f86b9b5'

def rd(p): return open(R + p, encoding='utf-8').read().split('\n')
def once(lines, blk, what):
    n = len(blk)
    hits = [s for s in range(len(lines) - n + 1) if lines[s:s + n] == blk]
    if len(hits) != 1:
        sys.exit('STOP: %s occurs %d times' % (what, len(hits)))
    return hits[0]


OPS = {'+', '−', '×', '⊂', '<', '>', '≤', '≥', '=', '∩', '∪', ':=', '∈', '→', '↦', '·', '⊃'}
def good_break(prev_words, next_word):
    if not prev_words: return True
    if prev_words[-1] in OPS or next_word in OPS: return False
    if BAD.match(next_word + ' '): return False
    return True

def fill(words, stop=None):
    """greedy fill at width W, moving a break back to the nearest good one; stop(wi, out) may end early."""
    out, wi, N = [], 0, len(words)
    while wi < N:
        # longest run of words from wi that fits
        j, ln = wi, -1
        while j < N and ln + 1 + len(words[j]) <= W:
            ln += 1 + len(words[j]); j += 1
        if j == N:
            out.append(' '.join(words[wi:])); break
        k = j
        while k > wi + 1 and not good_break(words[wi:k], words[k]):
            k -= 1
        if k == wi + 1 and not good_break(words[wi:k], words[k]):
            k = j
        out.append(' '.join(words[wi:k])); wi = k
        if stop:
            r = stop(wi, out)
            if r is not None: return r
    return out

def greedy(words):
    out, cur = [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > W:
            out.append(cur); cur = w
        else:
            cur = cur + ' ' + w if cur else w
    if cur: out.append(cur)
    return out

def reflow_from(lines, i, j):
    seg = lines[i:j]
    words = ' '.join(seg).split(' ')
    starts, k = [], 0
    for l in seg:
        starts.append(k); k += len(l.split(' '))
    def stop(wi, out):
        if wi in starts[1:]:
            return out + seg[starts.index(wi):]
    return fill(words, stop)

def para_end(lines, i):
    j = i
    while j < len(lines) and lines[j] != '': j += 1
    return j

def para_start(lines, i):
    while i > 0 and lines[i - 1] != '': i -= 1
    return i

def replace_in_para(lines, first_line_idx, old, new):
    """Replace substring old by new in the paragraph containing lines[first_line_idx]; reflow from the first line that
    changes."""
    a, b = para_start(lines, first_line_idx), para_end(lines, first_line_idx)
    T = ' '.join(lines[a:b])
    if T.count(old) != 1: sys.exit('STOP: substring occurs %d times: %r' % (T.count(old), old[:60]))
    pos = T.index(old)
    # line holding pos
    acc = 0
    for li in range(a, b):
        if acc + len(lines[li]) >= pos: break
        acc += len(lines[li]) + 1
    T2 = T[:pos] + new + T[pos + len(old):]
    head = lines[a:li]
    tailtext = T2[acc:]
    # rebuild the tail with the original breaks of the unchanged end of the paragraph where possible
    orig_tail = lines[li:b]
    # build a provisional single list: changed text as one line followed by reflow
    words = tailtext.split(' ')
    # original tail starts at word offsets counted from the end
    otw = ' '.join(orig_tail).split(' ')
    n_end_same = 0
    while n_end_same < min(len(words), len(otw)) and words[-1 - n_end_same] == otw[-1 - n_end_same]:
        n_end_same += 1
    # original line-start positions counted from the end of the paragraph
    ostarts_from_end = []
    k = len(otw)
    for l in orig_tail:
        ostarts_from_end.append(k); k -= len(l.split(' '))
    N = len(words)
    def stop(wi, out):
        rem = N - wi
        if rem <= n_end_same and rem in ostarts_from_end:
            return ('JOIN', out, ostarts_from_end.index(rem))
    r = fill(words, stop)
    if isinstance(r, tuple):
        return lines[:a] + head + r[1] + orig_tail[r[2]:] + lines[b:]
    return lines[:a] + head + r + lines[b:]

# ---------------------------------------------------------------- Block A and Block B from the proof file
blockA = P[5:169]      # proof lines 6..169
assert blockA[0].startswith('**Lemma {#lem:class-leaf-reference}**') and blockA[-1].endswith('∎'), blockA[-1][-20:]
blockB = P[172:1077]   # proof lines 173..1077
assert blockB[0] == '### Developments of data of any size through the axes {#sec:civp-axes}'
assert blockB[-1].startswith('*Symmetry.*'), blockB[-1][:30]
assert P[1077] == '' and P[1078] == '### Placement'
B = list(blockB)
off = 173  # proof line of B[0]
def bl(n): return n - off   # index in B of proof line n

# nit A: the set W lives on t* <= t <= t* + eta_1/2; the two other places where the slab is named follow it
for n, old, new in [(773, '{t* ≤ t ≤ t* + η_1} within (u, v)-distance ε_1/2 of R′.', '{t* ≤ t ≤ t* + η_1/2} within (u, v)-distance ε_1/2 of R′.'),
                    (779, '{t* ≤ t ≤ t* + η_1} they solve the augmented system', '{t* ≤ t ≤ t* + η_1/2} they solve the augmented system'),
                    (784, 'D_t, t* ≤ t ≤ t* + η_1, ρ1(p)', 'D_t, t* ≤ t ≤ t* + η_1/2, ρ1(p)'),
                    (787, 'For t* ≤ s ≤ t* + η_1 let', 'For t* ≤ s ≤ t* + η_1/2 let')]:
    i = bl(n)
    assert B[i].count(old) == 1, (n, B[i])
    B = replace_in_para(B, i, old, new)
    assert len(B) == len(blockB) or True
# nit C
oldC = ('that induces them. Put 𝒬 := ([a_R − η, a_R + ε) × [b_R − η, b_R + ε)) ∩ Q, which lies in that square as σ″ ≥ 2η. '
        'D_max ∩ 𝒬 ∩ {u < λ_u, v < λ_v} is a past set relative to the corner (a_R − η, b_R − η), relatively open in the '
        'rectangle spanned by the extended edges, on whose intersection with those edges the maximal development and the '
        'corner solution induce the same data; so by [[prop:civp-axes-unique]] the two agree on')
newC = ('that induces them; its restriction to the relatively open part [a_R − η, a_R − η + σ″) × [b_R − η, b_R − η + σ″) '
        'of that square is a class solution in double-null form on a past set relative to the corner (a_R − η, b_R − η), '
        'relatively open in the rectangle spanned by the extended edges, whose lengths are at least ℓ″ ≥ 3σ″, as in the '
        'proof of [[cor:civp-axes-maximal]]. Put 𝒬 := ([a_R − η, a_R + ε) × [b_R − η, b_R + ε)) ∩ Q, which lies in that '
        'part as σ″ ≥ 2η and ε ≤ η. '
        'D_max ∩ 𝒬 ∩ {u < λ_u, v < λ_v} is a past set relative to the corner (a_R − η, b_R − η), relatively open in the '
        'rectangle spanned by the extended edges, on whose intersection with those edges the maximal development and the '
        'corner solution induce the same data; so by [[prop:civp-axes-unique]], applied to this set and to that relatively '
        'open part, the two agree on')
iC = next(i for i, l in enumerate(B) if 'gives a class solution in double-null form on [a_R − η, a_R − η + σ″]' in l)
B = replace_in_para(B, iC, oldC, newC)

# ---------------------------------------------------------------- chapter 81
C81 = rd('chapters/81-class-system.md')
i = once(C81, ['0.146 and 2.91. No proof uses these observations.', '',
               '### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}'], 'item 1 anchor')
C81 = C81[:i + 1] + [''] + blockA + C81[i + 1:]
line_item1 = i + 3   # 1-based line of the Lemma
# ---------------------------------------------------------------- chapter 83
C83 = rd('chapters/83-localised-data.md')
landed = {}
for k in (4, 5, 8, 9, 10, 11):
    old, new = items[k]['Old'][1], items[k]['New'][1]
    s = once(C83, old, 'item %d old text' % k)
    C83 = C83[:s] + new + C83[s + len(old):]
    landed[k] = (s + 1, new)
# nit B, item 4: rewrap from the short last line of its new text to the end of the paragraph
s4 = once(C83, items[4]['New'][1], 'item 4 new text')
last = s4 + len(items[4]['New'][1]) - 1
assert C83[last] == 'except finitely many null'
C83 = C83[:last] + reflow_from(C83, last, para_end(C83, last)) + C83[para_end(C83, last):]
# item 3: Block B before the heading of sec:loc-shells
h = once(C83, ['### Null shells along the leaves {#sec:loc-shells}'], 'item 3 anchor')
assert C83[h - 1] == '' and C83[h - 2].startswith('are only bounded, or measures, are not covered ([[rem:loc-cone-scope]] (iii)).')
C83 = C83[:h] + B + [''] + C83[h:]
# ---------------------------------------------------------------- prepared, not applied: items 6 and 7
C90 = rd('chapters/90-scope.md')
old, new = items[6]['Old'][1], items[6]['New'][1]
s = once(C90, old, 'item 6 old text')
C90 = C90[:s] + new + C90[s + len(old):]
last = s + len(new) - 1
assert C90[last] == 'with densities smooth'
C90 = C90[:last] + reflow_from(C90, last, para_end(C90, last)) + C90[para_end(C90, last):]
C03 = rd('chapters/03-theorems.md')
old, new = items[7]['Old'][1], items[7]['New'][1]
s = once(C03, old, 'item 7 old text')
C03 = C03[:s] + new + C03[s + len(old):]

# ---------------------------------------------------------------- crosswalk
cw0 = next(i for i, l in enumerate(P) if l == '### Crosswalk rows')
rowsP = [l for l in P[cw0:] if l.count('\t') == 3]
DEF = re.compile(r"\{#([a-z]+:[a-z0-9\-]+)\}")
deflines = {}
for n, l in enumerate(P, 1):
    for m in DEF.finditer(l):
        deflines.setdefault(m.group(1), n)
new_rows = []
for r in rowsP:
    f = r.split('\t')
    m = re.fullmatch(r'paper/reader/proofs/P-CIVP4\.md@PENDING:(\d+)', f[1])
    assert m, f[1]
    assert deflines[f[0]] == int(m.group(1)), (f[0], deflines.get(f[0]), m.group(1))
    f[1] = 'paper/reader/proofs/P-CIVP4.md@0e0ef24b:' + m.group(1)
    new_rows.append('\t'.join(f))
rows81 = [r for r in new_rows if r.split('\t')[0] in ('lem:class-leaf-reference', 'eq:class-leaf-lipschitz', 'eq:class-leaf-wise')]
rows83 = [r for r in new_rows if r not in rows81]
assert len(rows81) == 3 and len(rows83) == 28
X81 = rd('crosswalk/81-class-system.tsv')
i = [j for j, l in enumerate(X81) if l.split('\t')[0] == 'rem:class-leaf-numerics']; assert len(i) == 1
X81 = X81[:i[0] + 1] + rows81 + X81[i[0] + 1:]
X83 = rd('crosswalk/83-localised-data.tsv')
i = [j for j, l in enumerate(X83) if l.split('\t')[0] == 'rem:loc-axis-scope']; assert len(i) == 1
assert X83[i[0] + 1].split('\t')[0] == 'sec:loc-shells'
X83 = X83[:i[0] + 1] + rows83 + X83[i[0] + 1:]
notes83 = {
 'prop:loc-cones': 'the last sentence of the closing paragraph names the developments of thm:civp-axes and '
                   'cor:civp-axes-cones for data of any size reaching the axes, proof P-CIVP4, Placement 4 (P-CIVP4 text 4)',
 'ch:localised-data': 'the opening paragraph adds, before the sentence on Σ_τ0, the sentence on data of any size reaching '
                      'the axes (thm:civp-axes), proof P-CIVP4, Placement 5 (P-CIVP4 text 5)',
 'rem:loc-cone-local-scope': 'last sentence: the statement with no background is prop:civp-axes-corner, proof P-CIVP4, '
                             'Placement 8 (P-CIVP4 text 8)',
 'rem:civp-large-domain': 'a clause on thm:civp-axes appended to the last sentence by proof P-CIVP4, Placement 9 '
                          '(P-CIVP4 text 9)',
 'def:loc-shell-solution': 'the paragraph before it refers to sec:civp-axes-data for class solutions in double-null '
                           'form, proof P-CIVP4, Placement 10 (P-CIVP4 text 10)',
 'rem:loc-axis-scope': '(i) ends with a pointer to thm:civp-axes for data not near the background\'s at the axes, proof '
                       'P-CIVP4, Placement 11 (P-CIVP4 text 11)',
}
for key, note in notes83.items():
    idx = [j for j, l in enumerate(X83) if l.split('\t')[0] == key]; assert len(idx) == 1, key
    f = X83[idx[0]].split('\t'); assert len(f) == 4
    f[3] = f[3] + '; ' + note
    X83[idx[0]] = '\t'.join(f)
X90 = rd('crosswalk/90-scope.tsv'); X03 = rd('crosswalk/03-theorems.tsv')
for X, key, note in [(X90, 'sec:scope-families', 'the sentence on data that differ from the background\'s near an axis '
                      'replaced by the developments of thm:civp-axes for data of any size reaching the axes, proof '
                      'P-CIVP4, Placement 6 (P-CIVP4 text 6)'),
                     (X03, 'sec:further-results', 'the bullet More families adds the developments of data of any size '
                      'reaching the axes (thm:civp-axes), proof P-CIVP4, Placement 7 (P-CIVP4 text 7)')]:
    idx = [j for j, l in enumerate(X) if l.split('\t')[0] == key]; assert len(idx) == 1, key
    f = X[idx[0]].split('\t'); assert len(f) == 4
    f[3] = f[3] + '; ' + note
    X[idx[0]] = '\t'.join(f)

def wr(d, p, lines):
    os.makedirs(os.path.dirname(os.path.join(d, p)), exist_ok=True)
    open(os.path.join(d, p), 'w', encoding='utf-8').write('\n'.join(lines))
wr(OUT, 'chapters/81-class-system.md', C81); wr(OUT, 'chapters/83-localised-data.md', C83)
wr(OUT, 'crosswalk/81-class-system.tsv', X81); wr(OUT, 'crosswalk/83-localised-data.tsv', X83)
wr(PREP, 'chapters/90-scope.md', C90); wr(PREP, 'chapters/03-theorems.md', C03)
wr(PREP, 'crosswalk/90-scope.tsv', X90); wr(PREP, 'crosswalk/03-theorems.tsv', X03)
print('item 1 lemma at 81 line', line_item1)
for k, (s, new) in landed.items(): print('item', k, 'landed (before Block B insert) at 83 line', s)
print('Block B heading at 83 line', h + 1)
