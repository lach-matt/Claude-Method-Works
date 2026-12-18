"""R2-Z: build RR49/patches.final.json from the referee's patches.json and the second reader's changes, and test it.

Changes: (1) the radius of RR49-m2 is renamed r_A (the referee's M1 route uses delta_A for the Borel scale);
(2) RR49-r2-1, -r2-2 and -r2-4 added; r2-3 is carried by the writer's W-RR49-3 and left out (KEEP_R2_3=1 adds it);
WITH_W=1 also applies the writer's draft and does not write the patch file (see REVIEW.md).  Tests: every old text occurs exactly once in the file as it
stands when applied, in order, after the patches of the neighbouring units (RR45, RR47, RR48 final, R2-V
cross-unit, RR50); no two old texts of this unit overlap; new lines at most 120 characters; every [[label]]
in a new text is defined in some chapter.  Writes the patched copy under the scratch tree given as argv[1].
Run: python3 build_final.py <scratch copy of P>
"""
import json
import os
import re
import sys

FR = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
F = 'chapters/83-localised-data.md'

ref = json.load(open(os.path.join(FR, 'RR49/patches.json'), encoding='utf-8'))
final = []
for e in ref:
    e = dict(e)
    if e['id'] == 'RR49-m2':
        e['new'] = e['new'].replace('δ_A', 'r_A')
        e['new'] = e['new'].replace('(0, δ/2], at most every r_A, and', '(0, δ/2] with δ_* ≤ r_A for every A, and')
    final.append(e)
assert sum('δ_* ≤ r_A for every A' in e['new'] for e in final) == 1


def add(i, old, new):
    final.append({'id': i, 'file': F, 'old': old, 'new': new})


add('RR49-r2-1',
    'supremum over supp ψ_A^(i) ∩ 𝒰_3 ∩ {ρ_i ≤ δ}, Ĝ̊_A^(i) the function',
    'supremum over supp ψ_A^(i) ∩ 𝒰_3 ∩ {ρ_i ≤ r_A}, Ĝ̊_A^(i) the function')
add('RR49-r2-2',
    'to 1 near 0 and to 0 beyond a length ℓ_A ≤ δ_1 so small that (F-a) and (F-b) hold for the extended data with the\n'
    'extended supports; their sizes are then at most Cε in C^(m_0).',
    'to 1 near 0 and to 0 beyond a length ℓ_A ≤ δ_1 so small that (F-a) and (F-b) hold for the extended data with the\n'
    'extended supports, which lie in the interior of 𝒦_A′ and are again denoted 𝒦_A; their sizes are then at most Cε\n'
    'in C^(m_0).')
add('RR49-r2-2',
    'vanish; the crossing sets are open and contain the compact set 𝒦_A ∩ {v = v_1}, so for ℓ_A small the extended support\n'
    'lies in them and away from S_c. (b) In the double-null form [[eq:loc-double-null]], g^(uu) = g^(ua) = g^(vv) = 0, so on',
    'vanish; the crossing sets are open and contain the compact set 𝒦_A ∩ {v = v_1}, so for ℓ_A small the extended support\n'
    'lies in them, away from S_c and, lying within ℓ_A of 𝒦_A, in the interior of 𝒦_A′. (b) In the double-null form\n'
    '[[eq:loc-double-null]], g^(uu) = g^(ua) = g^(vv) = 0, so on')
if os.environ.get('KEEP_R2_3'): add('RR49-r2-3',
    'conditions depend only on k, u_1, v_1, δ_1, the background, the background phases of the further families and the\n'
    'numbers fixed below in terms of these, and not on ε.',
    'conditions depend only on k, u_1, v_1, δ_1, the background, the background phases of the further families, the sets\n'
    '𝒦_A′ of [[thm:loc-t5]] and the numbers fixed below in terms of these, and not on ε.')
add('RR49-r2-4',
    'u = a_R − η or v = b_R − η lying in D_max, and it carries a class solution in double-null form that induces the data, so\n'
    'it lies in D_max; and it contains (a_R, b_R). D_max is relatively open, so it contains a relative neighbourhood of the',
    'u = a_R − η or v = b_R − η lying in D_max, and it carries a class solution in double-null form that induces the data,\n'
    'the densities of the corner solution being nonnegative on 𝒬, whose edges lie in D_max, as in Step 5 of the proof of\n'
    '[[prop:civp-axes-faces]]; so it lies in D_max; and it contains (a_R, b_R). D_max is relatively open, so it contains a\n'
    'relative neighbourhood of the')

others = ['RR45/patches.final.json', 'RR47/patches.final.json', 'RR48/patches.final.json', 'R2-V/xunit.json',
          'RR50/patches.json']
if os.environ.get('WITH_W'):
    others.append('W-RR49/patches.json')  # the writer's M1 draft, to show the sets compose

out = sys.argv[1]
src = open(os.path.join(out, F), encoding='utf-8').read()
assert src == open(os.path.join(P, F), encoding='utf-8').read(), 'scratch copy differs from P'

# overlaps within this unit, on the original text
spans = []
for e in final:
    assert src.count(e['old']) == 1, ('not exactly once', e['id'], src.count(e['old']))
    i = src.index(e['old'])
    spans.append((i, i + len(e['old']), e['id']))
spans.sort()
for (a0, a1, ia), (b0, b1, ib) in zip(spans, spans[1:]):
    assert a1 <= b0, ('overlap', ia, ib)
print('this unit: %d patches, each old text once, no overlaps' % len(final))

# overlaps with neighbouring units' patches on this file
oth = []
for f in others:
    for e in json.load(open(os.path.join(FR, f), encoding='utf-8')):
        if e['file'].endswith('83-localised-data.md'):
            oth.append((f, e))
for f, e in oth:
    i = src.index(e['old'])
    for (a0, a1, ia) in spans:
        assert i + len(e['old']) <= a0 or a1 <= i, ('overlap with', f, e['id'], ia)
print('no overlap with %d patches of the neighbouring units on this file' % len(oth))

# labels and line lengths
defs = set()
for fn in os.listdir(os.path.join(P, 'chapters')):
    if fn.endswith('.md'):
        defs |= set(re.findall(r'\{#([a-z]+:[a-z0-9\-]+)\}', open(os.path.join(P, 'chapters', fn), encoding='utf-8').read()))
for e in final:
    for lab in re.findall(r'\[\[([a-zA-Z]+:[a-z0-9_\-]+)\]\]', e['new']):
        assert lab in defs, ('undefined label', e['id'], lab)
    for ln in e['new'].split('\n'):
        assert len(ln) <= 120, ('long line', e['id'], len(ln), ln)
        assert not ln.startswith('|')
print('labels resolve; new lines at most 120 characters')
for e in final:
    i = src.index(e['old']); j = i + len(e['old'])
    a = src.rfind('\n', 0, i) + 1; b = src.find('\n', j)
    for ln in (src[a:i] + e['new'] + src[j:b]).split('\n'):
        assert len(ln) <= 120, ('long resulting line', e['id'], len(ln), ln)
print('resulting lines at most 120 characters')

# apply: neighbours first, then this unit, each old text once at the time it is applied
t = src
for f, e in oth:
    assert t.count(e['old']) == 1, (f, e['id'])
    t = t.replace(e['old'], e['new'])
for e in final:
    assert t.count(e['old']) == 1, ('after neighbours', e['id'])
    t = t.replace(e['old'], e['new'])
open(os.path.join(out, F), 'w', encoding='utf-8').write(t)
# also this unit alone (a second copy) for a clean diff
t2 = src
for e in final:
    t2 = t2.replace(e['old'], e['new'])
open(os.path.join(out, 'unit-only.md.txt'), 'w', encoding='utf-8').write(t2)
if not os.environ.get('WITH_W'):
    json.dump(final, open(os.path.join(FR, 'RR49/patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1)
print('applied; wrote RR49/patches.final.json with %d entries' % len(final))
