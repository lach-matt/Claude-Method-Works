import sys, re
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = sys.argv[1]
def rd(f): return open(f, encoding='utf-8').read()
def wr(f, t): open(f, 'w', encoding='utf-8').write(t)
def ch(n): return S + '/chapters/' + n + '.md'
# ---- Tier 1: Blocks A and B only (its text items are superseded by Tier 2's)
T1 = rd(R + '/proofs/P-CIVP.md')
a0 = T1.index('**Lemma {#lem:loc-cone-in}**'); a1 = T1.index('### Block B.')
blockA1 = T1[a0:a1].rstrip('\n')
b0 = T1.index('### Block B.'); b1 = T1.index('### Placement')
blockB1 = T1[b0:b1].rstrip('\n').replace('### Block B. The development', '### The development', 1)
t = rd(ch('83-localised-data'))
anchor = "background's by uniqueness. ∎"
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + '\n\n' + blockA1, 1)
h = '### The static Killing field and the charge {#sec:loc-kid}'
assert t.count('\n\n' + h) == 1
t = t.replace('\n\n' + h, '\n\n' + blockB1 + '\n\n' + h)
wr(ch('83-localised-data'), t)
# ---- Tier 2: its own apply script
import subprocess
subprocess.check_call([sys.executable, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/r2civp2/apply.py', R, S])
# ---- Tier 4 (this file)
T4 = rd(R + '/proofs/P-CIVP4.md')
L4 = T4.split('\n')
a0 = T4.index('**Lemma {#lem:class-leaf-reference}**'); a1 = T4.index('### Block B.')
blockA = T4[a0:a1].rstrip('\n')
b0 = T4.index('### Developments of data of any size through the axes {#sec:civp-axes}')
b1 = T4.index('### Placement')
blockB = T4[b0:b1].rstrip('\n')
pl = T4[b1:]
def oldnew(item):
    # item text between '*N.' and next '*N+1.'
    i = pl.index('*%d. ' % item); j = pl.index('*%d. ' % (item + 1))
    seg = pl[i:j]
    o = seg.index('Old:\n\n'); n = seg.index('New:\n\n')
    old = seg[o+6:n].strip('\n')
    new = seg[n+6:].strip('\n').split('\n\n')[0]
    return old, new
t = rd(ch('81-class-system'))
anc = '0.146 and 2.91. No proof uses these observations.'
assert t.count(anc) == 1
t = t.replace(anc, anc + '\n\n' + blockA, 1)
old, new = oldnew(2)
assert t.count(old) == 1, 'item2'
t = t.replace(old, new)
wr(ch('81-class-system'), t)
t = rd(ch('83-localised-data'))
assert t.count('\n\n' + h) == 1
t = t.replace('\n\n' + h, '\n\n' + blockB + '\n\n' + h)
old, new = oldnew(4)
assert t.count(old) == 1, 'item4'
t = t.replace(old, new)
anc5 = 'explicit neighbourhood, [[pending:civp-tier1-theorem]]). On Σ_τ0 the constraints split, after Rácz'
assert t.count(anc5) == 1, 'item5'
i5 = pl.index('*5. '); s5 = pl[i5:pl.index('*6. ')]
sent = s5.split('\n\n')[1].strip()
t = t.replace(anc5, 'explicit neighbourhood, [[pending:civp-tier1-theorem]]). ' + sent + ' On Σ_τ0 the constraints split, after Rácz')
wr(ch('83-localised-data'), t)
t = rd(ch('90-scope')); old, new = oldnew(6)
assert t.count(old) == 1, 'item6'; wr(ch('90-scope'), t.replace(old, new))
t = rd(ch('03-theorems')); old, new = oldnew(7)
assert t.count(old) == 1, 'item7'; wr(ch('03-theorems'), t.replace(old, new))
print('applied')
