import os, sys, glob, hashlib, json
os.chdir('/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
DRY = '--write' not in sys.argv

def rd(p):
    return open(p, encoding='utf-8').read()
s1, s2 = rd('proofs/P-CIVP.md'), rd('proofs/P-CIVP2.md')
assert hashlib.md5(s1.encode()).hexdigest() == 'f8a1e948a7f9c53831719f5d526cc3a8'
assert hashlib.md5(s2.encode()).hexdigest() == '92d89d4073f20c8ac2c8cce587918dd9'
P1, P2 = s1.split('\n'), s2.split('\n')
def L(P, a, b=None):
    b = a if b is None else b
    return P[a - 1:b]

CH = {os.path.basename(p)[:-3]: rd(p).split('\n') for p in sorted(glob.glob('chapters/*.md'))}
def find(lines, seq):
    n = len(seq)
    return [i for i in range(len(lines) - n + 1) if lines[i:i + n] == seq]
def count_all(seq):
    return {k: len(find(v, seq)) for k, v in CH.items() if find(v, seq)}

log = []
def check_once(ch, seq, what):
    pos = find(CH[ch], seq)
    tot = count_all(seq)
    ok = len(pos) == 1 and sum(tot.values()) == 1
    if not ok:
        print('FAIL', what, ch, pos, tot); sys.exit(1)
    return pos[0]

def replace(item, ch, old, new):
    i = check_once(ch, old, item + ' old')
    CH[ch][i:i + len(old)] = new
    log.append((item, ch, i + 1, i + len(old), i + 1, i + len(new), 'replace'))

def insert_before(item, ch, anchor, new):
    i = check_once(ch, anchor, item + ' anchor')
    CH[ch][i:i] = new
    log.append((item, ch, i + 1, None, i + 1, i + len(new), 'insert before anchor'))

def insert_after(item, ch, anchor, new):
    i = check_once(ch, anchor, item + ' anchor') + len(anchor)
    CH[ch][i:i] = new
    log.append((item, ch, i, None, i + 1, i + len(new), 'insert after anchor'))

C83, C01, C03, C90, C95, C98 = ('83-localised-data', '01-introduction', '03-theorems', '90-scope',
                                '95-standard-results', '98-references')
# sanity on the proof-file ranges
assert P1[0].startswith('### Block A.') and P1[4] == '' and P1[5].startswith('**Lemma {#lem:loc-cone-in}**')
assert P1[94] == 'cones.' and P1[95] == '' and P1[96] == '### Block B. The development of the cone data {#sec:loc-cone-proof}'
assert P1[1037] == 'of (a). ∎' and P1[1038] == '' and P1[1039] == '### Placement'
assert P2[0] == '### Developments of cone data without smallness {#sec:civp-large}'
assert P2[739].endswith('not explicit and no estimate of the solution is given.') and P2[740] == '' and P2[741] == '### Placement'
for a, b, tag in [(1071, 1072, 'Old'), (1076, 1082, 'New'), (1086, 1093, 'Old'), (1097, 1113, 'New (after Block A)'),
                  (1118, 1120, 'Old'), (1124, 1127, 'New'), (1133, 1133, 'Old'), (1137, 1142, 'New'),
                  (1147, 1147, 'Old'), (1151, 1158, 'New')]:
    assert P1[a - 3].endswith(tag + ':') and P1[a - 2] == '' and P1[b] == '' and '' not in L(P1, a, b), (a, b)
assert P1[1169].startswith('*10. References.*') and P1[1170] == '' and P1[1174] == ''
for a, b, tag in [(776, 777, 'Old'), (781, 783, 'New'), (829, 831, 'Old'), (835, 837, 'New')]:
    assert P2[a - 3].endswith(tag + ':') and P2[a - 2] == '' and P2[b] == '' and '' not in L(P2, a, b), (a, b)
assert P2[791].startswith('*7. [[app:standard-results]]') and P2[793] == '' and P2[824] == '' and P2[816] == ''

blockA = L(P1, 6, 95)
blockB = [L(P1, 97)[0].replace('### Block B. ', '### ', 1)] + L(P1, 98, 1038)
assert blockB[0] == '### The development of the cone data {#sec:loc-cone-proof}'
tier2 = L(P2, 1, 740)

# ---- Tier 1 ----
replace('T1-3', C83, L(P1, 1071, 1072), L(P1, 1076, 1082))
# T1-1 (Block A) with T1-4: Block A after the proof of prop:loc-cones, one blank line, then the new paragraph
anchor = ["equations are the background's there, and with the same initial values at the corner sphere both solutions are the",
          "background's by uniqueness. ∎", '']
ia = check_once(C83, anchor, 'T1-1 anchor')
io = check_once(C83, L(P1, 1086, 1093), 'T1-4 old')
assert io == ia + 3, (ia, io)
i = io
CH[C83][i:i + 8] = blockA + [''] + L(P1, 1097, 1113)
log.append(('T1-1', C83, i + 1, None, i + 1, i + len(blockA), 'Block A inserted after the proof of prop:loc-cones'))
log.append(('T1-4', C83, i + 1, i + 8, i + len(blockA) + 2, i + len(blockA) + 1 + 17, 'replace (after Block A)'))
# T1-2 (Block B) and T2-1 (the Tier 2 section) before the heading of sec:loc-kid
kid = ['### The static Killing field and the charge {#sec:loc-kid}']
ik = check_once(C83, kid, 'T1-2 anchor')
assert CH[C83][ik - 1] == '' and CH[C83][ik - 2] == L(P1, 1113)[0]
CH[C83][ik:ik] = blockB + [''] + tier2 + ['']
log.append(('T1-2', C83, ik + 1, None, ik + 1, ik + len(blockB), 'Block B inserted before sec:loc-kid'))
log.append(('T2-1', C83, ik + 1, None, ik + len(blockB) + 2, ik + len(blockB) + 1 + len(tier2), 'Tier 2 section after Block B'))
replace('T1-5', C01, L(P1, 1118, 1120), L(P1, 1124, 1127))
replace('T1-6', C03, L(P1, 1133), L(P1, 1137, 1142))
replace('T1-7', C90, L(P1, 1147), L(P1, 1151, 1158))
rac = ['- [Rac16] I. Rácz, *Constraints as evolutionary systems*, Class. Quantum Grav. 33 (2016), 015014.',
       '  doi:10.1088/0264-9381/33/1/015014 arXiv:1508.01810v3']
ir = check_once(C98, rac, 'T1-10 anchor')
assert CH[C98][ir + 2].startswith('- [RS1] ')
insert_after('T1-10', C98, rac, L(P1, 1172, 1174))
# ---- Tier 2 ----
replace('T2-4', C90, L(P2, 776, 777), L(P2, 781, 783))
ctg = [l for l in CH[C95] if l.startswith('**Theorem {#thm:std-ctg-neighbourhood}**')]
assert len(ctg) == 1
ic = CH[C95].index(ctg[0])
assert CH[C95][ic - 1] == '' and CH[C95][ic - 2] == '### The characteristic initial value problem {#sec:std-characteristic}'
insert_before('T2-7', C95, ctg, L(P2, 795, 824) + [''])
replace('T2-8', C98, L(P2, 829, 831), L(P2, 835, 837))

# ---- post checks ----
news = [('T1-3', L(P1, 1076, 1082)), ('T1-A', blockA), ('T1-4', L(P1, 1097, 1113)), ('T1-B', blockB),
        ('T2-S', tier2), ('T1-5', L(P1, 1124, 1127)), ('T1-6', L(P1, 1137, 1142)), ('T1-7', L(P1, 1151, 1158)),
        ('T1-10', L(P1, 1172, 1174)), ('T2-4', L(P2, 781, 783)), ('T2-7', L(P2, 795, 824)), ('T2-8', L(P2, 835, 837))]
for k, seq in news:
    t = count_all(seq)
    assert sum(t.values()) == 1, (k, t)
for k, seq in [('T1-3', L(P1, 1071, 1072)), ('T1-4', L(P1, 1086, 1093)), ('T1-5', L(P1, 1118, 1120)),
               ('T1-6', L(P1, 1133)), ('T1-7', L(P1, 1147)), ('T2-4', L(P2, 776, 777)), ('T2-8', L(P2, 829, 831))]:
    t = count_all(seq)
    print('old left', k, t)
for e in log:
    print(e)
if not DRY:
    for k in (C83, C01, C03, C90, C95, C98):
        open('chapters/%s.md' % k, 'w', encoding='utf-8').write('\n'.join(CH[k]))
    print('written')
json.dump(log, open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/mcivp/log.json', 'w'))
