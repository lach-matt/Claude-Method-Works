"""R-CX: build patches.final.json from C-X's set, changing only the new text of RR45-M1.

Changes (all in RR45-M1's new text; the other six entries are carried unchanged):
  n1  the slice name E_tau (clashes with the extension operator E_tau0 of def:class-adapted, used in the same
      theorem) becomes the tube's own slice notation, written T'_A(tau) below;
  n2  the reason only the first two terms of the proof of lem:class-leaf-states (b) arise is stated: sigma_u(x) is the
      Step 6 shear function at the point x itself, with the slope w(r_x)/r_x of the level set;
  n3  'within C (delta1 + eps) of T_A and of these sets K_B' -> 'of the union of ...';
  n4  the smallness C (delta_* + eps) <= delta1 that O_B in the slice needs is written where it is used;
and one entry is added (n5): Chapter 52's list of the changes the axes proof makes to Step 6 gains the clause of
C-X's Step 6 (the adapted family's cut-off equal to 1 near K_B), which the labels meet trivially.
The paragraph is then refilled greedily at 120 characters, no line starting with a Markdown marker or 'N.'.
Run: python3 build_final.py   (writes ../patches.final.json and prints the changed phrases)
"""
import json, re, sys, os
S = '/tmp/claude-0/s/973586964190/scratchpad'
CX = json.load(open(S + '/fullread/C-X/patches.final.json'))
OUT = S + '/fullread/R-CX/patches.final.json'
assert [p['id'] for p in CX] == ['RR45-M1', 'RR45-M1-s6', 'RR45-m1', 'RR45-m2', 'RR45-n1', 'RR45-n2', 'RR45-r2-1']
new = CX[0]['new']
flat = ' '.join(new.split('\n'))
assert '  ' not in flat

def rep(text, old, newp, count=1):
    n = text.count(old)
    if n != count:
        sys.exit('expected %d of %r, found %d' % (count, old, n))
    return text.replace(old, newp)

SL = '𝒯′_A(τ)'
# n1: the slice name.  First its definition, then every use (12 occurrences in all).
assert flat.count('E_τ') == 12 and flat.count('E_τ0') == 0
flat = rep(flat, 'Let E_τ := 𝒯′_A ∩ Σ_τ.', 'Let ' + SL + ' := 𝒯′_A ∩ Σ_τ, the slice of the tube.')
flat = flat.replace('E_τ', SL)
assert 'E_τ' not in flat
# n4: the smallness used for O_B in the slice
flat = rep(flat, 'the axis point of that leaf lies within C (δ_* + ε) of 𝒦̊_B ∩ Σ_τ0,',
           'the axis point of that leaf lies within C (δ_* + ε) ≤ δ1 of 𝒦̊_B ∩ Σ_τ0,')
# n3: the union
flat = rep(flat, 'which lies within C (δ1 + ε) of 𝒯̊_A and of these sets 𝒦̊_B,',
           'which lies within C (δ1 + ε) of the union of 𝒯̊_A and these sets 𝒦̊_B,')
# n2: why only the first two terms
old2 = ('The proof of [[lem:class-leaf-states]] (b), with w in place of the slope of the leaf of U′ from the same axis '
        'point and with only its first two terms, then gives [[eq:class-leaf-pointwise]] for σ_A[U](x) − σ_u(x),')
new2 = ('As the level set through x solves (r h′)′ = G_(U′)(r, h, h′) near x, [[eq:class-leaf-shear-s]] and its '
        'derivation, in which every quantity is a smooth function of s, give σ_u(x) = 𝔖(x, W_(U′)(x), w(r_x)/r_x), '
        'r_x := |y(x)|, as they give σ_A[U](x) = 𝔖(x, W_U(x), ĥ′(r_x)/r_x). So the proof of (b) of '
        '[[lem:class-leaf-states]], with w in place of the slope of the leaf of U′ from the same axis point, needs '
        'only its first two terms, both read at x, and gives [[eq:class-leaf-pointwise]] for σ_A[U](x) − σ_u(x),')
flat = rep(flat, old2, new2)

BAD_START = re.compile(r'^(\+ |\* |> |#|=|\||- |\d+\.|:=)')
def fill(text, width=120):
    """Greedy fill; when a break would start the next line with a marker, break earlier, carrying words down."""
    words = text.split(' ')
    lines, cur = [], []
    for wd in words:
        if not cur or len(' '.join(cur + [wd])) <= width:
            cur.append(wd); continue
        nxt = [wd]
        while BAD_START.match(' '.join(nxt)) and len(cur) > 1:
            nxt.insert(0, cur.pop())
        assert not BAD_START.match(' '.join(nxt)), nxt
        lines.append(' '.join(cur)); cur = nxt
        assert len(' '.join(cur)) <= width
    lines.append(' '.join(cur))
    return lines

# keep short formulas on one line (typography only): their inner spaces become a sentinel while filling
KEEP = ['‖σ_A[U] − σ_u‖', 'e^(L (τ1 − τ0))', 'e^(L |τ − τ0|)', 'C (δ_* + ε)', 'C (δ1 + ε)', '(z, (r, 0))',
        'G_(U′)(r, h, h′)', 'G_U(r, ĥ, ĥ′)', 'G_(U′)(r, ĥ, w)', '𝔖(x, W_(U′)(x), w(r_x)/r_x)',
        '𝔖(x, W_U(x), ĥ′(r_x)/r_x)', 'ς(r, ĥ(r))', '(M, c)', 'w(r) :=', 'r_x := |y(x)|', 'x ∈ O_B ∩ 𝒰_(2δ_*)',
        '|ς| ≤ C r', '|∂_z ς| ≤ C', 'C ‖Δ_A‖', 'q(0) = 0']
SENT = '\x00'
prot = flat
for k in KEEP:
    assert k in prot, k
    prot = prot.replace(k, k.replace(' ', SENT))
lines = [l.replace(SENT, ' ') for l in fill(prot)]
assert ' '.join(lines) == flat
assert all(len(l) <= 120 for l in lines), [len(l) for l in lines if len(l) > 120]
assert not any(BAD_START.match(l) for l in lines[1:])
final = [dict(p) for p in CX]
final[0]['new'] = '\n'.join(lines)
# n5: Chapter 52 lists the changes the axes proof makes to Step 6; C-X's Step 6 adds a clause it does not list.
V = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/82-vlasov.md'
vl = open(V, encoding='utf-8').read().split('\n')
old82 = '\n'.join(vl[2201:2205])
assert old82.startswith('which a boundary B is adapted vanishing') and old82.endswith('as in [[cor:class-two-dust]].')
flat82 = ' '.join(old82.split('\n'))
flat82 = rep(flat82, 'about the points where B meets an axis; here the sets',
             'about the points where B meets an axis, and the cut-off of that family equal to 1 near the set 𝒦̊_B of '
             'that step; here the sets')
flat82 = rep(flat82, 'so they meet this, and those of the pair',
             'so they meet this, no boundary being adapted to a label, and those of the pair')
prot82 = flat82
for k in ['𝒰_(r_B), r_B ≤ δ_B ≤ δ/4', 'δ_B ≤ δ/4', '[[cor:class-two-dust]].']:
    prot82 = prot82.replace(k, k.replace(' ', SENT))
new82 = '\n'.join(l.replace(SENT, ' ') for l in fill(prot82))
assert all(len(l) <= 120 for l in new82.split('\n'))
final.append({'id': 'RR45-RCX-n5', 'file': '82-vlasov.md', 'old': old82, 'new': new82})
json.dump(final, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', OUT, '(%d entries); RR45-M1 new: %d lines, %d chars (C-X: %d chars)'
      % (len(final), len(lines), len(final[0]['new']), len(CX[0]['new'])))
for i, p in enumerate(final[1:7], 1):
    assert p == CX[i]
print('entries 2-7 identical to C-X; entry 8 (Chapter 52):')
print(final[7]['new'])
