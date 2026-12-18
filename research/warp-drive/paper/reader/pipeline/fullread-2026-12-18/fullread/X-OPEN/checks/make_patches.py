"""Build X-OPEN/patches.json from the base tree and check it.

Each patch's old must occur exactly once in its file at its turn (patches applied in list order to a copy of base).
New or changed lines must be at most 120 characters and must not begin with |, =, -, +, *, > or "N." after a
non-empty line. Writes nothing outside X-OPEN.
"""
import json, os, re, sys

X = '/tmp/claude-0/s/973586964190/scratchpad/fullread/X-OPEN'
BASE = os.path.join(X, 'base')
NEW_SYM = '\U0001D5B2'  # MATHEMATICAL SANS-SERIF CAPITAL S
assert NEW_SYM == '𝖲'

cur = {}
def text(f):
    if f not in cur:
        cur[f] = open(os.path.join(BASE, f), encoding='utf-8').read()
    return cur[f]

patches = []
def add(f, old, new, note):
    t = text(f)
    n = t.count(old)
    if n != 1:
        sys.exit('NOT UNIQUE (%d): %s %r' % (n, f, old[:80]))
    cur[f] = t.replace(old, new)
    patches.append({'file': f, 'old': old, 'new': new, '_note': note})

# ---------------------------------------------------------------- Item 1 (F-R2O-46), Chapter 38 = 46-s27-nonlinear.md
F46 = '46-s27-nonlinear.md'
add(F46,
    'ρ′_I > 0 there. Fix c ∈ (0, ½] as in [[lem:iv2-2-1]], and R_9 ≥ max(R_5, 4R₁, 4C″); decreasing c, which nothing chosen\n'
    'before it depends on, we take c ≤ min(½, 1/R_9).',
    'ρ′_I > 0 there. Let c_ext ∈ (0, ½] be the constant c of [[lem:iv2-2-1]] with which R_0 was fixed after\n'
    '[[lem:iii-c1-1-1]]: R_0, and so r_ext, depends on it, and the steps of the proof of [[thm:iv2-2-4]] taken below on\n'
    'Ω_(ext,r_1) are taken with it. Fix R_9 ≥ max(R_5, 4R₁, 4C″) and c ∈ (0, min(c_ext, 1/R_9)]. Nothing chosen before\n'
    'depends on this c: it enters through the cover below and in [[sec:iv3-1]], and [[lem:iv2-1-1]], which both use, is\n'
    'stated for every c ∈ (0, ½] and r₀ ≥ R_0.',
    'Item 1: name the c with which R_0 was fixed (c_ext) and lower only a second c, which no earlier choice uses')
add(F46,
    'the forward part of Step 1 and\n'
    'Steps 2–6, are taken with h extended across Σ^IVP_(r_1) to the past slab by the extension in the normal variable of the\n'
    'proof of [[lem:iv1-2-3]], which keeps h small in H^10 of the class; by [[lem:ii-f-1-3]] the forward solution does not\n'
    'depend on the extension.',
    'the forward part of Step 1 and\n'
    'Steps 2–6, are taken with c_ext as their c (r_1 ≥ R_0) and with h extended across Σ^IVP_(r_1) to the past slab by the\n'
    'extension in the normal variable of the proof of [[lem:iv1-2-3]], which keeps h small in H^10 of the class; by\n'
    '[[lem:ii-f-1-3]] the forward solution does not depend on the extension.',
    'Item 1: the exterior steps of the proof of thm:iv3-2-1 keep c_ext')
add(F46,
    '**Lemma {#lem:iv3-1-1}** Let c_♮ ∈ (0, c/4] and r_ext large.',
    '**Lemma {#lem:iv3-1-1}** Let c_♮ ∈ (0, c/4] (r_ext as above).',
    'Item 1: r_ext is fixed before c and c_♮; the proof asks nothing more of it')
add(F46,
    '(ii) Away from ℐ⁺: on Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} ∩ {ρ′_I > c_♮/4} (τ′ = t_IVP/|x| as in [[sec:iv2-0]]), the first step\n'
    'of [[lem:iv2-2-3]] ([[prop:iv-4-1]] for the system near the interior of I₀), unchanged; and on the compact set Q, (L)\n'
    'of [[sec:s27-local]] for the forward problem, as follows.',
    '(ii) Away from ℐ⁺: on Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} ∩ {ρ′_I > c_♮/4} (τ′ = t_IVP/|x| as in [[sec:iv2-0]]), Step 3 of the\n'
    'proof of [[thm:iv2-2-4]], taken there with c_ext. On Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} it bounds u in H^(k+4,a₀)_b where\n'
    'ρ_I > c_ext/4 (by the proof of [[lem:iv2-2-3]]), and u − χ̂_(c_ext)(ρ_I)u in H^((1;k+3),(a₀,2γ₀))_(e,b;b) on\n'
    'Ω_(c_ext), each by C(N_(k+4) + |h|_(k+6)N_5). As ρ′_I − ρ_I = (T″ − 2)/|x| = (T″ − 2)ρ₀ρ_I and ρ₀ is bounded on\n'
    'Ω_(ext,r_1), ρ_I > c_♮/C where ρ′_I > c_♮/4. Where x_I is bounded below, 𝒱_(e,b) = 𝒱_b and every weight at ℐ⁺ is\n'
    'equivalent; so these bounds give u ∈ H^(k+4,a₀)_b on the set above, with the same right side and C depending also on\n'
    'c_♮. The first step of [[lem:iv2-2-3]] is not taken with c_♮ in place of c: [[prop:iv-4-1]], with δ of the order of\n'
    'c_♮, would ask r_1 above a bound depending on c_♮, which is fixed after r_1. On the compact set Q, (L) of\n'
    '[[sec:s27-local]] for the forward problem, as follows.',
    'Item 1: the exterior part of (ii) from Step 3 of thm:iv2-2-4 at c_ext, not from prop:iv-4-1 at c_♮')

# ---------------------------------------------------------------- Item 2 (RR44-r2-n1): the sets S_A become 𝖲_A
SA = re.compile(r'(?<![A-Za-z])S_A(?![A-Za-z0-9^♮])')
SET_LINES = {
    '81-class-system.md': [269, 1156, 1160, 1179, 1268, 1269, 1270, 1288, 2347, 2352, 2355, 2365, 2502, 2503, 2535,
                           2555, 2557, 2562],
    '82-vlasov.md': [991, 992, 1004, 1006, 1007, 1013, 1047, 1048, 1049, 1063, 1066, 1070, 1075, 1076, 1148, 1181, 1195,
                     1196, 1247, 1263, 1264, 1295, 1366, 1504, 2040, 2203, 2204, 2241, 2243, 2314, 2380],
    '83-localised-data.md': [332],
}
FN_LINES = {
    '81-class-system.md': [278, 281, 283, 292, 319, 1198, 1201, 1203, 1204, 2371, 2374, 2375, 2388, 2389, 2405, 2499],
    '82-vlasov.md': [1024, 1027, 1029, 1055],
    '83-localised-data.md': [1322, 2919, 2920, 2922, 2963, 3031, 3090, 3572, 3574, 4492, 4493, 4512, 4581],
}
base_lines = {f: open(os.path.join(BASE, f), encoding='utf-8').read().split('\n') for f in SET_LINES}

def segment(line, spans, t):
    """A piece of the line covering every span, cut at spaces, widened until unique in the current text t."""
    a, b = spans[0][0], spans[-1][1]
    pad = 24
    while True:
        s = max(0, a - pad); e = min(len(line), b + pad)
        while s > 0 and line[s - 1] != ' ': s -= 1
        while e < len(line) and line[e] != ' ': e += 1
        old = line[s:e].strip(' ')
        if t.count(old) == 1 or (s == 0 and e == len(line)):
            return old
        pad += 12

# Three renamed lines are 121 characters in base; they are rewrapped so that every changed line is at most 120.
# (first line, last line of the old block) -> new text; the block's S_A are all sets.
SPECIAL = {
    ('81-class-system.md', 2365): (2365, 2367,
        'T_(τ0,U)(𝖲_A). The points of T_(τ0,U)(𝖲_A) lie within C ε of 𝖲_A, by the bound of [[def:class-adapted]] at τ0 and\n'
        'Step 2, so the integral curves of P_A from them stay within C ε of 𝒯̊_A, by comparison of ordinary differential\n'
        'equations as there, and 𝒯_A ⊂ {ζ_A = 1} for ε small, ζ_A being the cut-off of Step 6 below, equal to 1 on a\n'
        'neighbourhood of 𝒯̊_A.'),
    ('82-vlasov.md', 2203): (2203, 2205,
        'a fixed n, the domain of dependence and the restarts; and, for every family, Step 3 with the tube of T_(τ0,U)(𝖲_A),\n'
        'which is that of 𝖲_A here, T_(τ0,U) being the identity by (2), and Step 6 with the cut-off of each family other than\n'
        'the one to which a boundary B is adapted vanishing on the sets 𝒰_(r_B), r_B ≤ δ_B ≤ δ/4, about the points where B\n'
        'meets an axis,'),
}
SKIP = {('82-vlasov.md', 2204)}

renamed = []
for f, nums in SET_LINES.items():
    for n in nums:
        line = base_lines[f][n - 1]
        if (f, n) in SKIP:
            renamed.append((f, n, len(SA.findall(line)), line))
            continue
        if (f, n) in SPECIAL:
            a, b, newtext = SPECIAL[(f, n)]
            old = '\n'.join(base_lines[f][a - 1:b])
            k = len(SA.findall(old))
            # the new text must be the old text with S_A -> 𝖲_A, rewrapped
            assert ' '.join(SA.sub('𝖲_A', old).split()) == ' '.join(newtext.split()), (f, n)
            add(f, old, newtext, 'Item 2: sets S_A -> 𝖲_A, %s lines %d-%d (%d occurrence(s)), rewrapped to 120' % (f, a, b, k))
            renamed.append((f, n, len(SA.findall(line)), line))
            continue
        spans = [m.span() for m in SA.finditer(line)]
        assert spans, (f, n)
        old = segment(line, spans, text(f))
        new = SA.sub('𝖲_A', old)
        assert new != old
        add(f, old, new, 'Item 2: sets S_A -> 𝖲_A, %s line %d (%d occurrence(s))' % (f, n, len(spans)))
        renamed.append((f, n, len(spans), line))

# Variant names of the same sets (separate patches, so that each group can be dropped on its own)
VAR = [
    ('82-vlasov.md', 'Let S′_A be compact', 'Let 𝖲′_A be compact', 'Item 2 (variant): S′_A -> 𝖲′_A, 82 line 1075'),
    ('82-vlasov.md', 'int S′_A and S′_A ⊂ int', 'int 𝖲′_A and 𝖲′_A ⊂ int', 'Item 2 (variant): S′_A -> 𝖲′_A, 82 line 1076'),
    ('81-class-system.md', 'Let S_in := {v_start', 'Let 𝖲_in := {v_start', 'Item 2 (variant): S_in -> 𝖲_in, 81 line 2552'),
    ('81-class-system.md', 'and S_out := {u1 − η', 'and 𝖲_out := {u1 − η', 'Item 2 (variant): S_out -> 𝖲_out, 81 line 2553'),
    ('82-vlasov.md', 'let η, S_in, S_out, the tubes', 'let η, 𝖲_in, 𝖲_out, the tubes',
     'Item 2 (variant): S_in, S_out -> 𝖲_in, 𝖲_out, 82 line 2126 (those of cor:class-two-dust)'),
    ('82-vlasov.md', 'supported in S_in and S_out,', 'supported in 𝖲_in and 𝖲_out,',
     'Item 2 (variant): S_in, S_out -> 𝖲_in, 𝖲_out, 82 line 2242 (those of cor:class-two-dust)'),
    ('82-vlasov.md', 'S_𝔨 := Σ_τ0 ∩ Ω, so that', '𝖲_𝔨 := Σ_τ0 ∩ Ω, so that', 'Item 2 (variant): S_𝔨 -> 𝖲_𝔨, 82 line 2044'),
    ('82-vlasov.md', 'For the pair, S_𝔨 :=', 'For the pair, 𝖲_𝔨 :=', 'Item 2 (variant): S_𝔨 -> 𝖲_𝔨, 82 line 2382'),
]
for f, o, nw, note in VAR:
    add(f, o, nw, note)

# ---------------------------------------------------------------- checks of the new text
bad = []
for f, t in cur.items():
    b0 = set(open(os.path.join(BASE, f), encoding='utf-8').read().split('\n'))
    ls = t.split('\n')
    for i, l in enumerate(ls):
        if l in b0:
            continue
        if len(l) > 120:
            bad.append((f, i + 1, 'length %d' % len(l)))
        if i > 0 and ls[i - 1].strip() and re.match(r'(\||=|-|\+|\*|>|\d+\.)', l):
            bad.append((f, i + 1, 'wrapped line begins with a structural character'))
if bad:
    sys.exit('LINE RULES: %r' % bad)

out = []
for i, p in enumerate(patches, 1):
    out.append({'id': 'XOPEN-%d' % i, 'file': p['file'], 'old': p['old'], 'new': p['new']})
json.dump(out, open(os.path.join(X, 'patches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(X, 'checks', 'patch-notes.tsv'), 'w', encoding='utf-8') as g:
    g.write('id\tfile\tnote\n')
    for i, p in enumerate(patches, 1):
        g.write('XOPEN-%d\t%s\t%s\n' % (i, p['file'], p['_note']))
print("patches: %d (Item 1: 4, Item 2 main: %d patches over %d lines, Item 2 variants: %d)" % (len(out), len(out) - 4 - len(VAR), len(renamed), len(VAR)))
print('occurrences renamed (main): %d' % sum(r[2] for r in renamed))
