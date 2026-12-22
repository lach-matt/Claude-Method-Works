"""R-W-RW49M2: build patches.final.json (route 1', thm:loc-t5's statement kept) against the text the merge feeds
this list, i.e. the chapter after every list that run_trial16.sh applies before W-RW49M2's (built in ../base0).
W-RW49M2-2 (F3) and W-RW49M2-5 (the n) are kept verbatim; W-RW49M2-6 is folded into RWM2-sets; W-RW49M2-1, -3, -4,
-7, -8, -9 and -10 (route 2: delta_K) are dropped and replaced by the patches below.
Run: python3 make_patches.py   (writes ../patches.final.json; exit 1 if any old is not unique at its turn)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = '/tmp/claude-0/s/973586964190/scratchpad'
BASE0 = os.path.join(ROOT, 'base0', '83-localised-data.md')
W = {p['id']: p for p in json.load(open(S + '/fullread/W-RW49M2/patches.json'))}
F = '83-localised-data.md'
P = []

P.append(W['W-RW49M2-2'])

P.append({'id': 'RWM2-jets-a', 'file': F,
 'old': """to 1 near 0 and to 0 beyond a length ℓ_A ≤ δ_1 so small that (F-a) and (F-b) hold for the extended data with the
extended supports, which lie in the interior of 𝒦_A′ and are again denoted 𝒦_A; their sizes are then at most Cε
in C^(m_0).""",
 'new': """to 1 near 0 and to 0 beyond the length ℓ_A := min(δ_1, η_2/2), η_2 being the number fixed with 𝒦_A^♯ above. Every
point of the extended supports lies within ℓ_A of a point of the given ones on its generator, hence in the interior of
𝒦_A^♯, which contains the points of N within η_2 of 𝒦_A′; so they satisfy (F-a) and (F-b), as 𝒦_A^♯ does, and are
again denoted 𝒦_A. They need not lie in 𝒦_A′. The extended data are of size at most Cε in C^(m_0)."""})

P.append({'id': 'RWM2-jets-proof', 'file': F,
 'old': """vanish; the crossing sets are open and contain the compact set 𝒦_A ∩ {v = v_1}, so for ℓ_A small the extended support
lies in them, away from S_c and, lying within ℓ_A of 𝒦_A, in the interior of 𝒦_A′. (b) In the double-null form""",
 'new': """vanish; so, β_A vanishing beyond ℓ_A, the extended support lies on the generators of the points of 𝒦_A ∩ {v = v_1},
within ℓ_A ≤ η_2/2 of these points of 𝒦_A′, hence in the interior of 𝒦_A^♯ and away from S_c, and (F-a) and (F-b) hold for it as for
𝒦_A^♯. So β_A, and with it C, is fixed in terms of δ_1, the 𝒦_A′, the ů_A and the background. (b) In the
double-null form"""})

P.append(W['W-RW49M2-5'])

P.append({'id': 'RWM2-sets', 'file': F,
 'old': """*Proof.* *The sets.* Near each axis i at which A crosses an edge, let 𝒦_A″ consist of 𝒦_A′ and of the caps {ρ_i ≤ 2δ_2}
of the A-sections {U_A = c} of that edge that meet 𝒦_A′ ∩ {ρ_i ≤ 2δ_2}. A point of the A-section through a point x of
𝒦_A′ lies within Cε of the background's section through it, which passes within Cε of x; so for ε small 𝒦_A″ lies, with
a neighbourhood, in 𝒦_A^♯. 𝒦_A″ is cap-closed: with a point y with ρ_i(y) ≤ 2δ_2 it contains the cap {ρ_i ≤ 2δ_2} of the
A-section through y, which is the cap of a section meeting 𝒦_A′ when y lies in such a cap.""",
 'new': """*Proof.* *The sets.* Near each axis i at which A crosses an edge, let 𝒦_A″ consist of 𝒦_A′ ∪ 𝒦_A and of the caps
{ρ_i ≤ 2δ_2} of the A-sections {U_A = c} of that edge that meet (𝒦_A′ ∪ 𝒦_A) ∩ {ρ_i ≤ 2δ_2}; 𝒦_A, the extended support
of [[lem:loc-t5-jets]] (a), lies within η_2/2 of 𝒦_A′ along the generators. A point of the A-section through a point x
of 𝒦_A′ ∪ 𝒦_A lies within Cε of the background's section through it, which passes within Cε of x; so for ε small 𝒦_A″
lies, with a neighbourhood, in 𝒦_A^♯, which contains the points of N within η_2 of 𝒦_A′. 𝒦_A″ is cap-closed: with a
point y with ρ_i(y) ≤ 2δ_2 it contains the cap {ρ_i ≤ 2δ_2} of the A-section through y, which is the cap of a section
meeting 𝒦_A′ ∪ 𝒦_A when y lies in such a cap."""})

P.append({'id': 'RWM2-lem-hyp', 'file': F,
 'old': """defined on a neighbourhood of the union of the integral curves of P_1^A in R′ from 𝒦_A^+, and let the densities of A of
both vanish on R′ ∖ 𝒯_A. If U_2 and U_1 agree, with all their derivatives, on the past faces, the components of each
further family A only on 𝒦_A^+, then U_2 = U_1 on R′, the components of each further family A on 𝒯_A. No smallness of
U_1, of U_2 or of U_2 − U_1 is assumed.""",
 'new': """defined on a neighbourhood of the union of the integral curves of P_1^A in R′ from 𝒦_A^+, let the density of A of U_1
vanish on R′ ∖ 𝒯_A, and let that of U_2 vanish on the past faces off a compact set 𝒦_A^0 in the interior of 𝒦_A″
relative to the faces, the phase of A of U_2 being defined on a neighbourhood of the support of its density in R′. If
U_2 and U_1 agree, with all their derivatives, on the past faces, the components of each further family A only on
𝒦_A^+, then U_2 = U_1 on R′, the components of each further family A on 𝒯_A, and the density of A of U_2 vanishes on
R′ ∖ 𝒯_A. No smallness of U_1, of U_2 or of U_2 − U_1 is assumed."""})

P.append({'id': 'RWM2-lem-boot', 'file': F,
 'old': """transports along P_1^A at U_1, the divergence identity gains no term in dκ_A and no lateral boundary enters; the
densities of A of both vanish off 𝒯_A, where κ_A = 1, so family A enters the other rows only through terms bounded by
κ_A^(1/2) |z|.""",
 'new': """transports along P_1^A at U_1, the divergence identity gains no term in dκ_A and no lateral boundary enters. The
densities of A of both vanish on 𝒦_(s_*) ∪ 𝒟 off 𝒯_A, where κ_A = 1: that of U_1 by hypothesis. Let q be that of U_2 and
w a point of 𝒦_(s_*) ∪ 𝒟 with q(w) ≠ 0. As P_2^A(q) + Θ_2^A q = 0, q does not vanish on the integral curve of P_2^A
through w in R′, on which the phase of A of U_2 is defined and P_2^A is future null for g_2. Followed backwards from a point
of 𝒦_(s_*), where g_2 = g_1, the curve stays in 𝒦_(s_*), τ^N, a time function for g_1, decreasing along it at a rate
bounded below, until it reaches the past faces, at a point y of 𝒦_A^0. The curve of P_1^A from y lies in the union 𝒯_A^0
of the integral curves of P_1^A in R′ from 𝒦_A^0, which lies with a neighbourhood in R′ in 𝒯_A, where κ_A = 1, as 𝒦_A^0
lies in the interior of 𝒦_A″ relative to the faces; as P_2^A = P_1^A on supp κ_A ∩ 𝒦_(s_*), the two curves agree from y
to w, by uniqueness of integral curves, and w ∈ 𝒯_A^0. From a point w of 𝒟, as g_2 is within Cθ^(k+1) of g_1 there, the
curve reaches 𝒦_(s_*) or 𝒦_A^0 after a parameter of at most Cθ′, at a point of 𝒯_A^0; so w lies within Cθ′ of the
compact set 𝒯_A^0 and, for θ small, in 𝒯_A. So family A enters the other rows only through terms bounded by
κ_A^(1/2) |z|."""})

P.append({'id': 'RWM2-lem-end', 'file': F,
 'old': """U_2 = U_1 on T_N for every N, hence on R′ ∩ {ũ < a, ṽ < b}, and on R′ by continuity. ∎""",
 'new': """U_2 = U_1 on T_N for every N, hence on R′ ∩ {ũ < a, ṽ < b}, and on R′ by continuity. By the above with s_* = 1,
the density of A of U_2 vanishes on T_N ∖ 𝒯_A for every N, hence on R′ ∖ 𝒯_A, 𝒯_A being closed. ∎"""})

P.append({'id': 'RWM2-a', 'file': F,
 'old': """Cε of the background's in C^(k−4); the further phases and densities are carried by Ψ, the curves of −g⁻¹du_A from 𝒦_A′
being those of P_A, and Ψ is the identity with its differential on N, so they induce the data. This gives (a) and (b),""",
 'new': """Cε of the background's in C^(k−4); the further phases and densities are carried by Ψ, the curves of −g⁻¹du_A from 𝒦_A′
being those of P_A, and q_A vanishes off these curves in Q1 × S³: it is carried by the curves from 𝒦_A (the proof of
[[lem:loc-t5-constraints]]), and one from a point of 𝒦_A outside 𝒦_A′, where v > v_1 or u > u_1, keeps u_in > v_1 or
u_out > u_1, du_in(P_A) = −g(P_in, P_A) and du_out(P_A) being nonnegative. Ψ is the identity with its differential on
N, so they induce the data. This gives (a) and (b),"""})

P.append({'id': 'RWM2-c', 'file': F,
 'old': """:= Φ(Q1′) = [0, u_1′] × [0, v_1′] × S³ in the coordinates (ũ, ṽ, ω̃), U_2 := U, and, for each further family, 𝒦_A″ :=
the union of the η-neighbourhood of 𝒦_A in N and of the caps within δ_2 of the axes of the A-sections through its points
within δ_2 of the axes, with η and δ_2 so small that this set lies in the interior of 𝒦_A′ and satisfies the conditions
there for U_1, for ε and ε_2 small, as these hold with a margin for the background, and 𝒦_A^+ a compact neighbourhood of
𝒦_A″ in the interior of 𝒦_A′, on which U and the state of g̃ agree with all derivatives. The phases of A of U_1 and of U
are defined on a neighbourhood of the union of the curves of P_1^A in R′ from 𝒦_A^+, that of U_1 by the hypothesis on
𝒯_A^g and that of U by [[lem:loc-t5-constraints]], for ε and ε_2 small by continuous dependence on the field; and both
densities vanish off 𝒯_A, being carried by curves from 𝒦_A, which lie in 𝒯_A for ε and ε_2 small. So U = U_1 on R′, and
step (4) of the proof of [[lem:loc-axis-unique]] concludes, the further phases and densities being carried along.""",
 'new': """:= Φ(Q1′) = [0, u_1′] × [0, v_1′] × S³ in the coordinates (ũ, ṽ, ω̃), U_2 := U, and, for each further family, 𝒦_A^0
:= 𝒦_A ∩ R′, the part of 𝒦_A in the past faces, 𝒦_A″ := the union of the η-neighbourhood of 𝒦_A^0 in the past faces
and of the caps within δ_3 of the axes of the A-sections of U_1 through its points within δ_3 of the axes (δ_3 in place
of the δ_2 there), and 𝒦_A^+ a compact neighbourhood of 𝒦_A″ in the past faces lying in the interior of 𝒦_A′, on which
U and the state of g̃ agree with all derivatives. For ε and ε_2 small, depending only on 𝒦_A′, the ů_A and the background,
family A of U_1 crosses the faces on 𝒦_A′, as the background's does with a margin by (F-b), and the caps within δ_3 of
the axes of its sections through points within δ_3 of the axes lie within Cδ_3 of these points; so for η and δ_3 small
𝒦_A″ lies in the interior of 𝒦_A′ and satisfies the conditions there for U_1, (F-a) holding for 𝒦_A′. η and δ_3 may
depend on how deep 𝒦_A lies in 𝒦_A′, but they enter only [[lem:loc-t5-uniqueness]], which assumes no smallness. The
phases of A of U_1 and of U are defined on a neighbourhood of the union of the curves of P_1^A in R′ from 𝒦_A^+, that of
U_1 by the hypothesis on 𝒯_A^g and that of U by [[lem:loc-t5-constraints]], on the curves of P_A from 𝒦_A^♯, which
contains the points of N within η_2 of 𝒦_A′, for ε and ε_2 small depending on η_2, by continuous dependence on the
field. The density of U_1 vanishes off 𝒯_A, being carried by the curves of P_1^A from 𝒦_A′ and vanishing on 𝒦_A′ ∖
𝒦_A; that of U vanishes on the past faces off 𝒦_A^0, and the phase of U is defined near its support, which lies in the
𝒯_A of [[lem:loc-t5-constraints]]. So U = U_1 on R′, with the densities, and step (4) of the proof of
[[lem:loc-axis-unique]] concludes, the further phases and densities being carried along."""})

import re as _re
_BAD = ('|', '=', '-', '+', '*', '>', '−')
def _wrap(text, suffix_len, keep_tail=None):
    w = _re.sub(r'\{[^{}]*\}', lambda m: m.group(0).replace(' ', '\x00'), text.replace('\n', ' ')).split(' ')
    tail = None
    if keep_tail:
        j = ' '.join(w); assert j.endswith(keep_tail); w = j[:-len(keep_tail)].rstrip().split(' '); tail = keep_tail
    L, cur = [], ''
    for x in w:
        c = (cur + ' ' + x) if cur else x
        if len(c) <= 120: cur = c
        else: L.append(cur); cur = x
    L.append(cur)
    if tail: L.append(tail)
    while len(L[-1]) + suffix_len > 120:
        a, b = L[-1].rsplit(' ', 1); L[-1] = a; L.append(b)
    for i in range(1, len(L)):
        while L[i].startswith(_BAD) or _re.match(r'\d+\.', L[i]):
            a, b = L[i-1].rsplit(' ', 1); L[i-1] = a; L[i] = b + ' ' + L[i]
    assert all(len(l) <= 120 for l in L[:-1])
    return '\n'.join(L).replace('\x00', ' ')
_t0 = open(BASE0, encoding='utf-8').read()
for p in P:
    if not p['id'].startswith('RWM2'): continue
    i = _t0.index(p['old']) + len(p['old'])
    suffix = _t0[i:_t0.index('\n', i)]
    p['new'] = _wrap(p['new'], len(suffix), 'κ_A^(1/2) |z|.' if p['id'] == 'RWM2-lem-boot' else None)
# apply in order to base0, requiring each old once at its turn
t = open(BASE0, encoding='utf-8').read()
bad = 0
for p in P:
    n = t.count(p['old'])
    print(f"{p['id']:18} occ={n}")
    if n != 1:
        bad += 1; continue
    t = t.replace(p['old'], p['new'])
json.dump(P, open(os.path.join(ROOT, 'patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(HERE, 'route1-83.md'), 'w', encoding='utf-8').write(t)
print('patches:', len(P), 'not unique:', bad)
sys.exit(1 if bad else 0)
