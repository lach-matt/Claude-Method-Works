import sys, re
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P = open(R + 'proofs/P-CIVP5.md', encoding='utf-8').read().split('\n')
def L(n): return P[n - 1]
# blocks (1-based inclusive)
assert L(8).startswith('**Lemma {#lem:class-leaf-tame}**') and L(71).endswith('[[eq:class-leaf-tame]]. ∎') and L(72) == ''
assert L(78).startswith("Kato's iteration also solves") and L(329).endswith('No proof uses this remark.') and L(330) == ''
assert L(336) == '### Further dust families at the axes {#sec:loc-t5}' and L(1109) == '' and L(1110) == '### Placement'
A1 = P[7:71]; A2 = P[77:329]; B = P[335:1108]
assert B[-1] == L(1108) and B[-1].endswith('parts (c) and (d) of [[thm:class-kato-memory]].')

# items 4,5,6: parse Old/New from Placement
pl = P[1109:1196]
def grab(item):
    i = next(k for k, s in enumerate(pl) if s.startswith('*%d. ' % item))
    j = next(k for k in range(i, len(pl)) if pl[k].endswith('Old:'))
    assert pl[j + 1] == ''
    k = j + 2; old = []
    while pl[k] != '': old.append(pl[k]); k += 1
    assert pl[k + 1] == 'New:' and pl[k + 2] == '', (item, pl[k:k+3])
    k += 3; new = []
    while pl[k] != '': new.append(pl[k]); k += 1
    return old, new
items = {n: grab(n) for n in (4, 5, 6)}

def find_once(lines, block, label):
    hits = [i for i in range(len(lines) - len(block) + 1) if lines[i:i + len(block)] == block]
    if len(hits) != 1:
        sys.exit('STOP: %s occurs %d times as whole lines' % (label, len(hits)))
    return hits[0]

def replace_once(lines, old, new, label):
    i = find_once(lines, old, label)
    print('%s: old at line %d-%d' % (label, i + 1, i + len(old)))
    return lines[:i] + new + lines[i + len(old):]

c81 = open(R + 'chapters/81-class-system.md', encoding='utf-8').read().split('\n')
c83 = open(R + 'chapters/83-localised-data.md', encoding='utf-8').read().split('\n')

# anchors (check against the line numbers the Placement names, before any edit)
a2_last = ['proof uses these observations.']
i = find_once(c81, a2_last, 'A2 anchor'); assert i + 1 == 876 and c81[876] == '' and c81[877] == '### Cauchy stability off the axes {#sec:class-off-axes}'
i = find_once(c81, ['### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}'], 'A1 anchor'); assert i + 1 == 1909 and c81[1907] == ''
assert c81[1906].endswith('[[eq:class-leaf-wise]]. ∎')
# confirm the last label before line 1909 is lem:class-leaf-reference
labs = [k for k in range(1909) if re.search(r'\{#(lem|thm|prop|cor|def|rem):', c81[k])]
assert '{#lem:class-leaf-reference}' in c81[labs[-1]], c81[labs[-1]][:80]
labs = [k for k in range(876) if re.search(r'\{#(lem|thm|prop|cor|def|rem):', c81[k])]
assert '{#rem:class-kato-model}' in c81[labs[-1]]
b_last = ['are only bounded, or measures, are not covered ([[rem:loc-cone-scope]] (iii)).']
i = find_once(c83, b_last, 'B anchor'); assert i + 1 == 3256 and c83[3256] == '' and c83[3257] == '### Developments of data of any size through the axes {#sec:civp-axes}'
labs = [k for k in range(3256) if re.search(r'\{#(lem|thm|prop|cor|def|rem):', c83[k])]
assert '{#rem:loc-axis-scope}' in c83[labs[-1]]
# old texts at the named lines (before edits)
o4, n4 = items[4]; o5, n5 = items[5]; o6, n6 = items[6]
assert find_once(c83, o4, 'item 4') + 1 == 738
assert find_once(c83, o5, 'item 5') + 1 == 3254
assert find_once(c81, o6, 'item 6') + 1 == 2215

# chapter 81: apply bottom-up: item 6, A1, A2
c81 = replace_once(c81, o6, n6, 'item 6')
i = find_once(c81, ['### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}'], 'A1 anchor')
c81 = c81[:i] + A1 + [''] + c81[i:]          # c81[i-1] is the blank line after the proof
i = find_once(c81, a2_last, 'A2 anchor')
c81 = c81[:i + 1] + [''] + A2 + c81[i + 1:]  # c81[i+1] blank then heading
# chapter 83: item 5 and B (bottom), then item 4
c83 = replace_once(c83, o5, n5, 'item 5')
i = find_once(c83, b_last, 'B anchor')
c83 = c83[:i + 1] + [''] + B + c83[i + 1:]
c83 = replace_once(c83, o4, n4, 'item 4')
# optional nit, on the merged text
nit_old = ['theorem, the components of family A of U_2 − U_1 are at most Cθ^(k+1) + L_A d_A in C¹ on that d_A-neighbourhood. Let W']
nit_new = ['theorem, the components of family A of U_2 − U_1 are at most Cθ^(k+1) + L_A d_A on that d_A-neighbourhood, and their',
           'first derivatives at most L_A. Let W']
c83 = replace_once(c83, nit_old, nit_new, 'nit')
if '--write' in sys.argv:
    open(R + 'chapters/81-class-system.md', 'w', encoding='utf-8').write('\n'.join(c81))
    open(R + 'chapters/83-localised-data.md', 'w', encoding='utf-8').write('\n'.join(c83))
    print('written')
else:
    out = sys.argv[1]
    open(out + '/81-class-system.md', 'w', encoding='utf-8').write('\n'.join(c81))
    open(out + '/83-localised-data.md', 'w', encoding='utf-8').write('\n'.join(c83))
    print('dry run to', out)
