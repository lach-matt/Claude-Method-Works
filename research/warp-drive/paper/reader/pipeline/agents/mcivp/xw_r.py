import os, re, sys, subprocess
os.chdir(os.environ['ROOT'])
WRITE = '--write' in sys.argv
PIN = '26195481'
def show(name):
    return subprocess.run(['git', '-C', '/home/user/Claude-Method-Works/research/warp-drive/paper/reader', 'show', '%s:research/warp-drive/paper/reader/proofs/%s' % (PIN, name)],
                          capture_output=True, text=True, check=True).stdout.split('\n')
P1, P2 = show('P-CIVP.md'), show('P-CIVP2.md')
assert '\n'.join(P1) == open('proofs/P-CIVP.md', encoding='utf-8').read()
assert '\n'.join(P2) == open('proofs/P-CIVP2.md', encoding='utf-8').read()
LRX = re.compile(r"\{#((?:sec|thm|lem|prop|cor|def|rem|eq):[a-z0-9\-]+)\}")
def labline(P, lo, hi):
    d = {}
    for i in range(lo - 1, hi):
        for l in LRX.findall(P[i]):
            assert l not in d; d[l] = i + 1
    return d
L1 = labline(P1, 1, 1038)
L2 = labline(P2, 1, 740)
LA = labline(P2, 795, 824)
assert len(L1) == 36 and len(L2) == 32 and len(LA) == 2, (len(L1), len(L2), len(LA))

# ---- Tier 1 rows, parsed from P-CIVP.md's Crosswalk rows section ----
start = P1.index('### Crosswalk rows')
entries, cur = [], None
for i in range(start + 1, len(P1)):
    s = P1[i]
    m = re.match(r'^(Row|Existing) (\d+)\. (.*)$', s)
    if m:
        cur = [m.group(1), int(m.group(2)), m.group(3), i + 1]; entries.append(cur)
    elif s == '' or s.startswith('New cells for existing rows'):
        cur = None
    elif cur is not None:
        cur[2] += ' ' + s
rows1 = []
for kind, k, text, ln in entries:
    if kind != 'Row': continue
    assert text.endswith('.'), (k, text[-20:])
    f = text[:-1].split('; ', 3)
    while len(f) < 4: f.append('')
    lab, src = f[0], f[1]
    m = re.fullmatch(r'paper/reader/proofs/P-CIVP\.md@PENDING:(\d+)', src)
    assert m, src
    n = int(m.group(1))
    assert L1[lab] == n, (lab, L1[lab], n)
    f[1] = 'paper/reader/proofs/P-CIVP.md@%s:%d' % (PIN, n)
    rows1.append('\t'.join(f))
assert [r.split('\t')[0] for r in rows1] == list(L1), 'Tier 1 rows not in label order'
ex = {k: (text, ln) for kind, k, text, ln in entries if kind == 'Existing'}
assert sorted(ex) == [1, 2, 3, 4, 5, 6]

# ---- Tier 2 rows (P-CIVP2 gives none; item 9 asks for one per label of item 1) ----
S2 = 'paper/reader/proofs/P-CIVP2.md@%s:' % PIN
T2 = [
 ('sec:civp-large', 'proof P-CIVP2, section heading',
  'new: Tier 2 of the scoping report, developments of the cone data without smallness by the route of [CCTW16] '
  '(the reduced class system off the axes in doubly-null form); follows sec:loc-cone-proof'),
 ('eq:civp-large-band', 'proof P-CIVP2, display', 'η0 and the arc J0'),
 ('def:civp-large-data', 'proof P-CIVP2, Definition (Cone data on Q1)',
  'b = 0 on 𝒞_in; agreement on S, the constraints on each cone, equality with the background outside compact sets in '
  'the band'),
 ('lem:civp-large-free', 'proof P-CIVP2, Lemma (Cone data on Q1 from free data)',
  'prop:loc-cones and lem:loc-cone-in without smallness while e^ϕ > 0; y ≥ (1 − I)ẙ by a comparison and a Wronskian'),
 ('lem:civp-large-rectangle', 'proof P-CIVP2, Lemma (The background on a rectangle of the two cones)',
  '(a) [0, 7.2] × [0, v_1] ⊂ G, R ≥ 1.519357, so u_1 = 7.2 and every v_1 are admissible; (b) the bounds on I: '
  'shell density times 1 + c, −1 ≤ c ≤ 76 (v_1 = 4.5), packet density times 1 + c, −1 ≤ c ≤ 4.5 (u_1 = 7.2), added '
  'densities on short intervals, data of every amplitude'),
 ('sec:civp-large-frame', 'proof P-CIVP2, subsection', 'the reduced system in a double-null frame of h'),
 ('eq:civp-large-h', 'proof P-CIVP2, display', 'the orbit metric h; α, β'),
 ('lem:civp-large-frame', 'proof P-CIVP2, Lemma (The double-null frame of h)',
  'connection coefficients, (F1)–(F5) and their images under the exchange, □_h and the dust divergences in the frame'),
 ('eq:civp-large-coefficients', 'proof P-CIVP2, display', 'χ, χ̲, ϖ, ϖ̲, ζ, η, η̲ in α, β, b'),
 ('eq:civp-large-null', 'proof P-CIVP2, display', 'the transport equations (F1)–(F5)'),
 ('eq:civp-large-box', 'proof P-CIVP2, display', '□_h F in the frame'),
 ('eq:civp-large-dust', 'proof P-CIVP2, display', 'div_h of the two dust currents'),
 ('eq:civp-large-table', 'proof P-CIVP2, display', 'the connection table, invariant under the exchange'),
 ('lem:civp-large-reduction', 'proof P-CIVP2, Lemma (The class system off the axes)',
  'the class system as Ric[h], two waves and two transport equations, by prop:reduction'),
 ('eq:civp-large-reduced', 'proof P-CIVP2, display', 'the reduced equations'),
 ('eq:civp-large-m', 'proof P-CIVP2, display', 'the frame components M_ij of the source'),
 ('eq:civp-large-system', 'proof P-CIVP2, display', 'the evolution system for f = (f₃, f₄), twenty-three unknowns'),
 ('prop:civp-large-system', 'proof P-CIVP2, Proposition (The doubly-null form)',
  'the form (2.7)–(2.8) of [CCTW16] (thm:std-cctw-existence); Q with four entries −e^(α−β)'),
 ('eq:civp-large-form', 'proof P-CIVP2, display', 'A^u, A^v, A^ϑ in the splitting f = (f₃, f₄)'),
 ('sec:civp-large-data', 'proof P-CIVP2, subsection', 'data on the two cones'),
 ('lem:civp-large-data', 'proof P-CIVP2, Lemma (The data of the evolution system)',
  'the f₃-components on N_o and the f₄-components on N_i determined by the functions on the edges'),
 ('sec:civp-large-energy', 'proof P-CIVP2, subsection', 'an energy identity'),
 ('lem:civp-large-energy', 'proof P-CIVP2, Lemma (Energy for systems in doubly-null form)',
  'zero data on the two edges: (a) z = 0 on the arc shrunk at each end by w = c1(u − u_c) + c2(v − v_c); (b) z = 0 '
  'on 𝒬 × J when it vanishes near both ends of the arc'),
 ('eq:civp-large-linear', 'proof P-CIVP2, display', 'the linear system in doubly-null form'),
 ('sec:civp-large-local', 'proof P-CIVP2, subsection', 'local developments'),
 ('prop:civp-large-corner', 'proof P-CIVP2, Proposition (Developments near a corner sphere, without smallness)',
  'prop:loc-cone-local with Q := Q1, k = 6, m = 114 = 12·6 + 42, η := κ'),
 ('sec:civp-large-theorem', 'proof P-CIVP2, subsection', 'the theorem'),
 ('thm:civp-large', 'proof P-CIVP2, Theorem (Developments of cone data without smallness)',
  'existence on 𝒮_δ, localisation outside [ϑ_a − η0, ϑ_b + η0], uniqueness in the gauge among solutions equal to the '
  'background near the axes, δ from the constants of thm:std-cctw-strips and three suprema'),
 ('eq:civp-large-localised', 'proof P-CIVP2, display', 'the localised system with the cut-off ϱ'),
 ('eq:civp-large-delta', 'proof P-CIVP2, display', 'p1, β1, q1, s1, s2 and δ'),
 ('rem:civp-large-domain', 'proof P-CIVP2, Remark (How the neighbourhood depends on the data)',
  'a*, b*, p1, q1 and β1 not bounded in terms of the data; no lower bound for δ'),
 ('rem:civp-large-beyond', 'proof P-CIVP2, Remark (What the theorem adds)',
  'every perturbation of the shell or the packet and every added density of any amplitude with e^ϕ > 0; comparison '
  'with [CTG23] (thm:std-ctg-neighbourhood) and thm:loc-cone-development'),
]
assert [t[0] for t in T2] == list(L2)
rows2 = ['\t'.join((lab, S2 + str(L2[lab]), sn, note)) for lab, sn, note in T2]
TA = [
 ('thm:std-cctw-existence',
  'proof P-CIVP2, Appendix A entry: [CCTW16] (2.1)–(2.2), (2.7)–(2.9), (3.2), Theorem 3.9, pp. 6–7, 11, 32–33',
  'new, before thm:std-ctg-neighbourhood (P-CIVP2 text 7); quoted with the page numbers of arXiv:1406.3009v2; used by '
  'prop:civp-large-system, thm:civp-large and rem:civp-large-domain'),
 ('thm:std-cctw-strips', 'proof P-CIVP2, Appendix A entry: [CCTW16] Corollary 3.11, p. 35',
  'new, before thm:std-ctg-neighbourhood (P-CIVP2 text 7); the two strips, with Theorem 3.9 for u and v exchanged; '
  'used by thm:civp-large and rem:civp-large-domain'),
]
assert [t[0] for t in TA] == list(LA)
rowsA = ['\t'.join((lab, S2 + str(LA[lab]), sn, note)) for lab, sn, note in TA]

def load(p):
    t = open(p, encoding='utf-8').read(); assert t.endswith('\n'); return t[:-1].split('\n')
def save(p, rows):
    if WRITE: open(p, 'w', encoding='utf-8').write('\n'.join(rows) + '\n')
def idx(rows, lab):
    h = [i for i, r in enumerate(rows) if r.split('\t')[0] == lab]; assert len(h) == 1, lab; return h[0]
def setf(rows, lab, src_add=None, note_add=None, note_new=None):
    i = idx(rows, lab); f = rows[i].split('\t'); assert len(f) == 4
    old = rows[i]
    if src_add: f[1] = f[1] + '; ' + src_add
    if note_add: f[3] = (f[3] + '; ' + note_add) if f[3] else note_add
    if note_new is not None: f[3] = note_new
    rows[i] = '\t'.join(f)
    return i + 1, old, rows[i]
changes = []
X83 = 'crosswalk/83-localised-data.tsv'
r = load(X83)
ip = idx(r, 'prop:loc-cones'); assert r[ip + 1].split('\t')[0] == 'sec:loc-kid'
r[ip + 1:ip + 1] = rows1 + rows2
changes.append(('add', X83, ip + 2, ip + 1 + len(rows1) + len(rows2)))
src = lambda n: 'paper/reader/proofs/P-CIVP.md@%s:%d' % (PIN, n)
M = 'merged text of proofs P-CIVP and P-CIVP2'
changes.append(('chg', X83) + setf(r, 'ch:localised-data', src(1069),
    'the sentence on the developments from the two null cones (thm:loc-cone-development, thm:civp-large), %s '
    '(P-CIVP text 3)' % M))
changes.append(('chg', X83) + setf(r, 'sec:loc-cones', src(1),
    'Block A of proof P-CIVP added after prop:loc-cones: lem:loc-cone-in, thm:loc-cone-development, rem:loc-cone-scope '
    '(P-CIVP text 1)'))
changes.append(('chg', X83) + setf(r, 'prop:loc-cones', src(1084), note_new=
    'proof by the two ODEs; the closing paragraph, the %s, states the developments (thm:loc-cone-development near the '
    "background's, thm:civp-large without smallness) and what is not covered (data that differ from the background's "
    'near an axis, finite regularity) (P-CIVP text 4)' % M))
save(X83, r)
X01 = 'crosswalk/01-introduction.tsv'; r = load(X01)
changes.append(('chg', X01) + setf(r, 'sec:organisation', note_add=
    'the entry for ch:localised-data names the development from two null cones (proof P-CIVP) (P-CIVP text 5)'))
save(X01, r)
X03 = 'crosswalk/03-theorems.tsv'; r = load(X03)
changes.append(('chg', X03) + setf(r, 'sec:further-results', note_add=
    'the More families bullet names the developments from the two null cones (thm:civp-large, '
    'thm:loc-cone-development), %s (P-CIVP text 6)' % M))
save(X03, r)
X90 = 'crosswalk/90-scope.tsv'; r = load(X90)
changes.append(('chg', X90) + setf(r, 'sec:scope-families', note_add=
    'the paragraph on localised data ends with the developments from the two null cones (thm:civp-large, '
    'thm:loc-cone-development, rem:loc-cone-scope), %s (P-CIVP text 7); its opening sentence names data of any size '
    'on the two null cones through the corner sphere (P-CIVP2 text 4)' % M))
save(X90, r)
X95 = 'crosswalk/95-standard-results.tsv'; r = load(X95)
ic = idx(r, 'thm:std-ctg-neighbourhood'); assert r[ic - 1].split('\t')[0] == 'sec:std-characteristic'
r[ic:ic] = rowsA
changes.append(('add', X95, ic + 1, ic + 2))
save(X95, r)
for c in changes:
    print(c[:4])
for c in changes:
    if c[0] == 'chg':
        print('---', c[1], c[2], c[3].split('\t')[0]); print('OLD:', c[3][-160:]); print('NEW:', c[4][-400:])
print('written' if WRITE else 'dry run')
