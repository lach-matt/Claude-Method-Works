# Build C-X/patches.final.json: the RR45 final set with RR45-M1 replaced and one Step 6 entry added.
import json, os, re
B = '/tmp/claude-0/s/973586964190/scratchpad/fullread/'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
src = open(os.path.join(P, '81-class-system.md'), encoding='utf-8').read()
BAD_START = ('|', '=', '-', '+', '*', '>', '−')

def wrap(paras, width=120, first_prefix=0, last_suffix=0):
    """Greedy wrap of a list of paragraphs (joined by one space each, as in the chapter's running text).
    first_prefix: characters already on the first line before the text; last_suffix: characters after it."""
    words = ' '.join(paras).split(' ')
    lines, cur = [], ''
    room = width - first_prefix
    for w in words:
        cand = w if not cur else cur + ' ' + w
        if len(cand) <= room:
            cur = cand
        else:
            lines.append(cur); cur = w; room = width
    lines.append(cur)
    # make room for the suffix on the last line
    if len(lines[-1]) + last_suffix > (width if len(lines) > 1 else width - first_prefix):
        last = lines.pop().split(' ')
        tail = []
        while last and len(' '.join(last)) + last_suffix > width:
            tail.insert(0, last.pop())
        if last:
            prev = lines.pop() if lines else ''
            lines.append(prev); lines.append(' '.join(last) + ' ' + ' '.join(tail) if False else ' '.join(last))
        lines.append(' '.join(tail))
        lines = [l for l in lines if l != '']
    # avoid bad line starts by moving one word back
    for i in range(1, len(lines)):
        k = 0
        while lines[i].startswith(BAD_START) or re.match(r'^\d+\.', lines[i]):
            ws = lines[i - 1].split(' ')
            lines[i] = ws.pop() + ' ' + lines[i]
            lines[i - 1] = ' '.join(ws)
            k += 1
            assert k < 5
    return '\n'.join(lines)

# ---------------- Step 10 (replaces RR45-M1's new text) ----------------
old_m1_start = 'Here σ_A[□_g u_A] is computed from U′ := U with Θ_A replaced by □_g u_A = div_g P_A.'
old_m1_end = 'data the energy of (D, Δ_A) obeys a linear Gronwall inequality, as before, so Δ_A = 0. ∎'
i = src.index(old_m1_start); j = src.index(old_m1_end) + len(old_m1_end)
old_m1 = src[i:j]
assert src.count(old_m1) == 1 and src[i - 1] == '\n' and src[j] == '\n'

S10 = [
"By the first paragraph of Step 10 of the proof of [[thm:class-stability-off-axes]], which holds on Ω_U unchanged,",
"p_A = du_A on Ω_U with u_A an eikonal, so P_A(u_A) = 0. In the equation above σ_A[□_g u_A] is the planar shear σ_u",
"of the level sets of u_A in the slice, at each point that of the level set through it ([[eq:class-shear-leaf]]). Let",
"U′ := U with Θ_A replaced by □_g u_A = div_g P_A; 𝒩_k(U) controls div_g P_A at the order k − 1 only, so U′ lies in the",
"ball 𝔅′ of [[lem:class-leaf-differences]], whose states have bounds (M, c). Where the arc of U′ through a point lies",
"in Ω_U away from its lateral boundary, it lies on the level set of u_A through the point, which solves",
"[[eq:class-leaf-volterra]] for U′ there, by the uniqueness in [[lem:class-volterra]], and σ_u = σ_A[U′] at the point.",
"The factor σ_A[Θ_A] + σ_u of the middle term is bounded, by [[lem:class-leaf-states]] (a) and the C¹ bounds of p_A.",
"The equation above holds where ζ_A = 1 and Step 6 uses S_A^ax alone; where its partition of unity also uses the",
"off-axes right side, P_A(Δ_A) is the combination, with the weights of that partition, of the right side above and",
"that of [[eq:class-defect]], whose coefficient of Δ_A is bounded there.",
"As ζ_A vanishes near some points of the axes (Step 6), the energy of Δ_A is taken on 𝒯′_A, the tube for P_A in Ω_U",
"of T_(τ0,U)(S_A) ∪ L_A. Here L_A is the set of the points of Σ_τ0 ∩ Ω_U on the leaves of u_A over the disc",
"{|y| ≤ δ1}, the graphs of its level sets there, that come within δ1 of T_(τ0,U)(S_A) or of 𝒦̊_B ∩ Σ_τ0 for an",
"adapted component B with A(B) = A (Step 6); δ1 > 0 depends only on ů and the cut-offs, and δ1 and ε are so small",
"that 𝒯′_A, which lies within C (δ1 + ε) of 𝒯̊_A and of these sets 𝒦̊_B, lies in {ζ_A = 1}. Its lateral boundary is",
"ruled by integral curves of P_A or lies in that of Ω_U, through which they leave, so the transport has no flux into",
"𝒯′_A, and Δ_A = 0 on 𝒯′_A ∩ Σ_τ0. The axis {ρ2 = 0}, the zero set of K2, is invariant under the flow of P_A, since",
"[P_A, K2] = 0; that flow being Lipschitz on the compact domain, with a constant L that depends only on ů for ε",
"small, ρ2 changes along it at most by a factor e^(L |τ − τ0|), and it carries level sets of u_A into level sets of",
"u_A; likewise near axis 1. Take δ_* of Step 6, as that step allows, with 4δ_* e^(L (τ1 − τ0)) ≤ δ1, 8δ_* ≤ δ_B and",
"4δ_* ≤ r_1, r_1 of [[lem:class-leaf-states]] for the bounds (M, c), and small for what follows; the middle term",
"vanishes at distance δ_* or more from the axes. Let E_τ := 𝒯′_A ∩ Σ_τ.",
"Near a point z_B(τ) of [[def:class-adapted]] at which an adapted component B with A(B) = A meets the axis, let O_B",
":= Σ_τ ∩ Ω_U ∩ 𝒰_(4δ_*), the set 𝒰_(4δ_*) about z_B(τ). The integral curve of P_A through a point x of O_B, followed",
"to the past, stays in Ω_U and meets Σ_τ0 at a point with |y| ≤ δ1 on the leaf of u_A of the value u_A(x), which",
"differs from c_B(τ) by at most C δ_*; the axis point of that leaf lies within C (δ_* + ε) of 𝒦̊_B ∩ Σ_τ0, since the",
"integral curve through z_B(τ), at which u_A = c_B(τ), lies within C ε of that of P̊_A through the point of B ∩ Σ_τ",
"on the axis. So O_B ⊂ E_τ. The arc of U through a point of O_B in 𝒰_(2δ_*) lies in 𝒰_(4δ_*)",
"([[lem:class-leaf-states]] (a)) and in Ω_U, by the argument of Step 6 for the leaves of U near B_U, so in O_B. The",
"arc of U′ need not lie in Ω_U there, as B_U is a leaf of U and not a level set of u_A until Δ_A = 0, so we compare",
"σ_A[U] with σ_u along the arcs of U. Let ĥ be the arc of U through x ∈ O_B ∩ 𝒰_(2δ_*), ς := −p_A(∂_r)/p_A(∂_z) at",
"the point (z, (r, 0)), the slope of the level set of u_A through it in Ω_U, w(r) := ς(r, ĥ(r)) and q := ĥ′ − w. The",
"level sets solve (r h′)′ = G_(U′)(r, h, h′), the differential form of [[eq:class-leaf-volterra]] for U′, so",
"(r q)′ = G_U(r, ĥ, ĥ′) − G_(U′)(r, ĥ, w) − r ∂_z ς q along ĥ, with q(0) = 0, |ς| ≤ C r and |∂_z ς| ≤ C. The proof",
"of [[lem:class-leaf-states]] (b), with w in place of the slope of the leaf of U′ from the same axis point and with",
"only its first two terms, then gives [[eq:class-leaf-pointwise]] for σ_A[U](x) − σ_u(x), with f := |Δ_A| on the arc",
"of U, and the proof of (c) gives ‖σ_A[U] − σ_u‖_(L²(O_B∩𝒰_(2δ_*))) ≤ C ‖Δ_A‖_(L²(O_B)).",
"A point of E_τ within δ_* of the axis and outside the sets 𝒰_(2δ_*) about the points z_B(τ) lies in the set",
"𝒰_(δ_*) about an axis point p at distance at least 2δ_* from them. The arc of U′ through a point of E_τ ∩ 𝒰_(δ_*)",
"stays within C δ_*² of it in z ([[lem:class-leaf-states]] (a)), so at distance more than δ_*/2 from the points",
"z_B(τ), while B_U meets {|y| < δ_*} within C_L δ_*² + C ε of them; so it meets no adapted boundary of family A, nor,",
"as in Step 6, any other lateral boundary, and σ_A[U′] = σ_u at its points. The integral curve of P_A through a point",
"of that arc, followed to the past, stays in Ω_U and meets Σ_τ0 with |y| ≤ δ1 on the leaf of u_A through a point of",
"T_(τ0,U)(S_A) ∪ L_A, so in L_A; so the arc lies in E_τ, and [[lem:class-leaf-states]] (c), with U′ in place of U and",
"E_τ in place of D, gives ‖σ_A[U] − σ_u‖_(L²(E_τ∩𝒰_(δ_*))) ≤ C ‖Δ_A‖_(L²(E_τ∩𝒰_(2δ_*))). Finitely many of these sets",
"and of the sets O_B cover the points of E_τ within δ_* of the axes, so the middle term is bounded in L²(E_τ) by",
"C ‖Δ_A‖_(L²(E_τ)). With zero data the energy of (D, Δ_A), that of Δ_A taken on the slices E_τ, obeys a linear",
"Gronwall inequality, as before, so Δ_A = 0 on 𝒯′_A, which contains supp q_A (Step 3). ∎",
]
new_m1 = wrap(S10)

# ---------------- Step 6 (new entry) ----------------
old_s6 = ("of A′ near those points, which form a compact set. Every ζ_(A′) vanishes likewise near the points where a "
          "component that\nis not adapted meets an axis, and in Step 10 the energy of Δ_(A′) is taken on a set inside "
          "{ζ_(A′) = 1} that is a union\nof leaves of u_(A′). By (H2′) the leaves used at points of the domain lie in "
          "its closure.")
assert src.count(old_s6) == 1
k = src.index(old_s6) + len(old_s6); suffix = src[k:src.index('\n', k)]
S6 = [
"of A′ near those points, which form a compact set. Every ζ_(A′) vanishes likewise near the points where a component",
"that is not adapted meets an axis, and in Step 10 the energy of Δ_(A′) is taken on a set inside {ζ_(A′) = 1} that",
"contains, with each of its points near the axes, the arc used there. For an adapted component B and A = A(B) let",
"𝒦̊_B be the set swept by the integral curves of P̊_A through the points at which B meets the axes, followed to the",
"past until Σ_τ0. They run in the axes, which the flow of P̊_A keeps, and in Ω ([[def:class-admissible]] (c)), so",
"they meet no other lateral boundary component, a future causal vector at one pointing out of Ω",
"([[def:class-admissible]] (b)). So the compact set 𝒦̊_B lies at a positive distance from the other components, and",
"ζ_A = 1 also on a neighbourhood of 𝒦̊_B, each r_(B′) being taken so small that no set 𝒰_(r_(B′)) about a point of",
"another component B′ meets it. By (H2′) the leaves used at points of the domain lie in its closure.",
]
new_s6 = wrap(S6, last_suffix=len(suffix))

rr45 = json.load(open(B + 'RR45/patches.final.json'))
out = []
for p in rr45:
    if p['id'] == 'RR45-M1':
        out.append({'id': 'RR45-M1', 'file': '81-class-system.md', 'old': old_m1, 'new': new_m1})
        out.append({'id': 'RR45-M1-s6', 'file': '81-class-system.md', 'old': old_s6, 'new': new_s6})
    else:
        out.append(p)
json.dump(out, open(B + 'C-X/patches.final.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for p in out:
    if p['id'].startswith('RR45-M1'):
        for l in p['new'].split('\n'):
            assert len(l) <= 120, (len(l), l)
            assert not l.startswith(BAD_START) and not re.match(r'^\d+\.', l), l
print('written', len(out), 'entries; suffix after Step 6 text:', repr(suffix))
