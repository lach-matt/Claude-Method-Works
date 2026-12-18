# RR07 — Chapter 14 (compactified Minkowski space, the calculi, transforms, duality, tame calculus)

- Unit: RR07, Ch 14, chapters/23-s04-compactified.md lines 1–1414 (all read, in order).
- File: chapters/23-s04-compactified.md, md5 498bf0726d3a50379d0ffb38d01b3489 (2772 lines; unit = lines 1–1414).
- Read only to check cited statements: chapters/95-standard-results.md (md5 8060f7c5ec3f4d858cfd4281fd01d3e2;
  (S4) at 938, (S13)–(S16) at 1050–1160), chapters/22-s03-spectral-low.md (md5 2314990bf513d377f8209b171aa14935;
  sec:i-c-2 96–225, lem:i-c-2-9 345, sec:i-c-6-1 and def:i-c-6-1 883–905, thm:i-c-6-4 1061–1095), chapters/
  71-explicit-constants.md (md5 d20a4a1cdd862000326dafc2955ba20c; prop:fwd-calculus 954–1000), chapters/
  33-s14-constraint-damping.md 1626–1730 (its own property-(D) lemma), 25-s06-regularity.md (uses of lem:ii-a-2-2),
  the statements of lem:ii-a1-1-1/2, def:ii-a1-1-3, lem:ii-a1-2-3, prop:ii-a1-2-4 in this file (1498–1700, outside the
  unit, read for their statements only). STYLE.md md5 991a0b238a9ae05b937fe81a2a2d67a4.
- Cited literature looked up by identifier: [Hin26d] = arXiv:2408.06651v1, pp. 44–55 (Definition 3.31, Definition 3.34
  and the sentence after it, Remark 3.35, Lemma 3.36, Remarks 3.47–3.48).
- Start: Fri Dec 18 06:03:27 UTC 2026 (a referee began this unit on 2026-12-13 and was stopped; its three scripts were
  read, rerun and kept). End: Fri Dec 18 06:23:47 UTC 2026 (writing of this file; the reading itself ran across a
  context break, so the wall time understates it).
- Computation (all in checks/, each ends "ALL OK"; sympy 1.14.0, mpmath 1.3.0, Python 3):
  - geom_identities.py: defining-function identities (ρ_+ρ_K = 1/t_*, x_I⁸ρ_+⁵ρ_K = 1/(t_*r⁴), 3+1 analogue), the
    t_*∂_(t_*) identity near K⁺ and K⁻, spanning sets and commutators of 𝒱_b/𝒱_3b, the edge-b Jacobian and metric,
    the coefficients of lem:ii-a-2-5 (determinant 4), the slicing identities of lem:ii-a-2-10/11.
  - hamilton.py: eq:ii-a-2-1 and eq:ii-a-2-2 against the canonical Hamilton field, symbolic in the gradient.
  - transforms.py: Fourier/Mellin sign conventions, dilation norms, the room constants c/(64Λ) etc., the Sobolev
    exponent integrals of lem:ii-a-8-8, |dx| = r⁴μ_b.
  - rr07_more.py: eq:ii-a-comm-split and its J-fold telescoped form (J ≤ 4) with noncommuting symbols; the parametrix
    series (I − R)Σ_(j<J)R^j = I − R^J; the identities of lem:ii-a-7-1 (B_L − B_R, the pairing identity, the j-identity);
    the (R3) Leibniz expansion with general vector fields; the z_k chain relations; the sc-b weight identities of
    lem:ii-a-5-3 (RR07-n2); the slit-domain counterexample to lem:ii-a-7-d as stated (RR07-M1), exactly and with mpmath.
  - make_patches.py: writes patches.json and checks that each old occurs once and every new line is ≤ 120 characters.

Counts: M 1, m 1, n 2.

## Findings

### RR07-M1 (M) — lem:ii-a-7-d is false as stated (Ω may lie on both sides of ∂Ω)

23-s04-compactified.md:999–1000:
"Let Ω ⊂ M be open, and suppose that ∂Ω is a compact
smooth hypersurface in M. Then Ω has property (D) for every variable order 𝗌."

What is wrong. The hypothesis does not say that Ω lies on one side of ∂Ω, and without it the conclusion fails. Let S
be a compact smooth hypersurface in the interior of M (a small sphere in a chart) and Ω := M ∖ S. Then ∂Ω = S,
Ω̄ = M, and Ḣ^(−𝗌)(Ω̄) = H^(−𝗌)(M). Take 𝗌 ≡ −1. Near S the spaces at fixed σ are the ordinary H¹, and the trace on S
is continuous on H¹ and vanishes on C_c^∞(Ω); so a u ∈ C_c^∞(M) equal to 1 near S is not a limit of elements of
C_c^∞(Ω), and property (D) (line 974) fails at every σ. The text itself says so at 975–976 ("Property (D) fails for
some open sets (a domain slit along a hypersurface …)"), and the proof uses one-sidedness at 1009 ("coordinate
patches in which Ω = {x_1 > 0}"); the slit domain has no such patches. So the statement is stronger than what is proved.

Evidence (checks/rr07_more.py, section "slit domain"). In one variable, |u(0)|² ≤ (2π)⁻²(∫⟨ξ⟩⁻²dξ)(2π)‖u‖²_(H¹) =
½‖u‖²_(H¹) (∫⟨ξ⟩⁻² = π, computed exactly); so for φ ∈ C_c^∞(ℝ ∖ {0}), ‖e^(−x²) − φ‖²_(H¹) ≥ 2|1 − φ(0)|² = 2, while
‖e^(−x²)‖²_(H¹) = √(2π) (exact). With u = χ(x′)e^(−x_1²) near S = {x_1 = 0} the same bound holds fibrewise. The
mpmath illustration: cutting e^(−x²) off near 0 at scale ε gives H¹-errors 23.7, 240, 2400 for ε = 0.1, 0.01, 0.001.

Impact. Every use is one-sided: line 1018 ({r > r_0} ⊂ X̃) and prop:ii-a-7-4 (1023–1024, "for instance Ω with a
compact smooth boundary", the domains of the forward problems). Chapter 24 (33-s14-constraint-damping.md 1626–1730)
proves property (D) by its own lemma and does not use this one. So no later result is affected; the defect is in the
statement of the lemma and of the parenthesis of prop:ii-a-7-4. Under the one-sided hypothesis the proof is right
(checked: θ smooth because ψ′ = 1 near ∂Ω; supp(ϱ_ε ∗ w) ⊂ {x_1 ≥ ε}; ε⟨εξ⟩⁻¹ ≤ ⟨ξ⟩⁻¹ for ε ≤ 1, so the multipliers
ϱ̂(εξ) are bounded in S⁰; strong convergence by density).

Repair (local; patches RR07-M1a, RR07-M1b):
- 1000: "smooth hypersurface in M. Then Ω has property (D) for every variable order 𝗌." ->
  "smooth hypersurface in M, Ω lying locally on one side of it. Then Ω has property (D) for every variable
  order 𝗌."
- 1024: "with a compact smooth boundary, [[lem:ii-a-7-d]])" ->
  "on one side of a compact smooth boundary, [[lem:ii-a-7-d]])"

### RR07-m1 (m) — prop:ii-a-7-4: "isomorphism" in the extendible case, onto not shown

23-s04-compactified.md:1022–1035, statement "the Fourier
transform in t is an isomorphism (in the extendible case, …)", proof ending "the converse inequality follows by
applying (S9) to the minimal extension. ∎"

What is wrong. For H̄^𝗌_𝒱(ℝ × Ω) the proof gives the two-sided bound ‖u‖ ∼ ‖û‖ (via lem:ii-a-7-3 (2), the supported
case, lem:ii-a-7-3 (1) under property (D), and (S9) for the minimal extension; all checked), i.e. an isomorphism onto
its image. That every f ∈ L²(ℝ_σ; ⟨τσ⟩^(−𝗌)H̄^𝗌_(𝒱̂_σ)(Ω)) is a transform is not addressed. (The supported case is
fine: ℱ⁻¹f is supported in ℝ × Ω̄ when every f(σ) is supported in Ω̄.) Only the norm equivalence is used afterwards
(1037, "Hence [[lem:ii-a-5-1]], [[lem:ii-a-5-2]] and [[lem:ii-a-6-2]] hold …", which are norm statements), so no
result is affected. The statement is quoted from [Hin26c, Proposition 3.18], which I could not consult (arXiv
2606.28008 postdates my reference material).

Repair. REPAIR NEEDED (short): add the onto step, e.g. take for each σ the minimal extension f̃(σ) of f(σ) — linear,
of the same norm — check that σ ↦ f̃(σ) is measurable (the minimal extension is the orthogonal projection onto the
orthogonal complement of the fixed subspace {w : w|_Ω = 0}; measurability follows if the inner products of
H^𝗌_(𝒱̂_σ)(X) depend measurably on σ, which is the one point to verify in the cell definition (S3)), and restrict
ℱ⁻¹f̃ ∈ H^𝗌_𝒱(ℝ × X) ((S9)) to ℝ × Ω. Alternatively state the proposition as a two-sided norm bound, which is all
that is used. Confident (90 %) that one of the two closes it; the measurability point I did not settle.

### RR07-n1 (n) — t_*∂_(t_*) = (1 − ρ_K)t∂_t holds near K⁺ only

23-s04-compactified.md:179: "The field V in [[lem:ii-a-2-2]] can be taken to be t_*∂_(t_*) in the coordinates
(t_*, r), which equals (1 − ρ_K)t∂_t."

What is wrong. lem:ii-a-2-2 asks V − t∂_t ∈ ρ_K𝒱_b near K⁺ ∪ K⁻ (139–140), and near K⁻ the chapter's ρ_K is r/|t|
(132–133). With t_* = t − r at fixed r, t_*∂_(t_*) = (t − r)∂_t, which is (1 − r/t)t∂_t = (1 − ρ_K)t∂_t for t > 0 but
(1 + ρ_K)t∂_t for t < 0 (checks/geom_identities.py, lines 79–84). The conclusion (V may be t_*∂_(t_*)) holds at both
cones, since ±ρ_K t∂_t ∈ ρ_K𝒱_b; the later use (Ch 16, 25-s06-regularity.md) is near K⁺.

Repair (local; patch RR07-n1): "in the coordinates (t_*, r), which equals (1 − ρ_K)t∂_t." ->
"in the coordinates (t_*, r), which equals
(1 − ρ_K)t∂_t near K⁺ and (1 + ρ_K)t∂_t near K⁻."

### RR07-n2 (n) — lem:ii-a-5-3 proof: wrong reason for the tf weights

23-s04-compactified.md:834: "ρ_sctf^𝗋 ρ_ztf^(q−l) ς^l (ρ_tf ∼ ς there, and ρ_zf/ρ_tf is the ztf weight)"

What is wrong. The weights ρ_sctf^𝗋 ρ_ztf^(q−l) ς^l are right, but the parenthesis does not give them. The second
equivalence concerns χ_tf u, whose support contains both the cells with r̂ ≳ 1 and those with r̂ ≲ 1 (near ztf). On
the latter ρ_tf ∼ ρ + ς ∼ ρ, not ς (ρ_tf/ς = (1 + r̂)/r̂ → ∞ as r̂ → 0), and ρ_zf/ρ_tf ∼ ς/(ρ + ς)² is not the ztf
weight: divided by r̂/(1 + r̂) it is r̂/(ς(1 + r̂)), unbounded as ς → 0 (checks/rr07_more.py, "sc-b weights"). The
correct reason is ρ_tf ρ_zf ∼ ς everywhere, so ρ_tf^l ρ_zf^q ∼ ς^l ρ_zf^(q−l), with ρ_zf ∼ r̂/(1 + r̂) the ztf weight
(and ρ_scf the sctf weight).

Repair (local; patch RR07-n2): "(ρ_tf ∼ ς there, and ρ_zf/ρ_tf is the ztf weight)" ->
"(ρ_tf ρ_zf ∼ ς, and ρ_zf is the ztf weight)"

## Hardest steps checked and found right

- lem:ii-a-2-2 and its proof: the operator and bundle cases, the commutator identities for general V, and the
  correction of the inclusion attributed to Hin26c ([r∂_t, r∂_r] = −r∂_t); the edge-b metric, including the stated
  misprint of Hin26c (g̸/x_I² for g̸/(2x_I²)); the spanning set of lem:ii-a-2-5 (determinant 4).
- The Hamilton fields eq:ii-a-2-1 and eq:ii-a-2-2 in rescaled fibre coordinates (by hand and symbolically).
- The slicing lemmas ii-a-2-10/11, including {t = 0} = {ρ_I(1 − 2ρ_0) = 1}.
- lem:ii-a-3-1: (b) R_(P′) preserving C_c^∞ (Def. 3.34 of [Hin26d] has R : C_c^∞(M) → C_c^∞(M), checked in the
  source), (d) the parametrix series and its order count, (e) the z_k chain and the use of (g), (f) the scaling
  constants |det D|^(1/2)⟨D⁻¹η⟩^s ≤ C^(n/2+|s|)⟨η⟩^s, (g) compactness and locality.
- "[Hin26d, Definition 3.34] calls an operator localized near the diagonal" (1110): verified in arXiv:2408.06651v1
  p. 46, where the sentence defining it follows Definition 3.34 inside the definition.
- The weights of eq:ii-a-5-1 (ρ_scf^(−l−m)ρ_tf^(−l); semiclassically ρ^(−l−m)h^(−m)); Plancherel lemmas 5-1/5-2 with
  ℱ(t∂_tu) = −(1 + σ∂_σ)û; lem:ii-a-5-3's powers ς^(−q), ς^(−2−l) (3+1: ς^(−3/2−l)) against def:i-c-6-1.
- The Mellin side: the line Im σ = β_+ = α_+ + 5/2, the weights (2(α_I + 2), α_K − α_+ − 2), ⟨τσ⟩^(−𝗌) = ρ_sf^𝗌,
  the density x_I⁸ρ_+⁵ρ_K = 1/(t_*r⁴), the tf-normal weight h^(−l).
- lem:ii-a-7-1 (parametrix to finite order, B_L − B_R, the pairing identity, the j-identity and the Riesz step),
  lem:ii-a-7-3 (1)–(3), and lem:ii-a-7-d under one-sidedness.
- sec:ii-a-8: the representation norm ‖A‖ + 2ε; carriers and the room rules (31c/64 > c/4, 7c/64 > c/16,
  8ϵ_ϑ = c/(8Λ), kernel ranges up to D + 7ϵ_ϑ); the (R3) expansion; lem:ii-a-8-4 (b)–(d); lem:ii-a-8-5 (closed graph,
  mollification with K = ⌈−inf 𝗌⌉, eq:ii-a-comm-split and its telescoping, J = ⌈sup 𝗌 − inf 𝗌_0⌉, and d_0 = 200Θ + 100
  against prop:fwd-calculus); lem:ii-a-8-6 (k = 0 and the induction); lem:ii-a-8-7; lem:ii-a-8-8 (embedding exponent
  2|β| − 2d − 6 ≤ −6 < −5, the converse, |dx| = r⁴μ_b).

Not reported (checked, harmless): line 306 "R = r/t_* = ρ_K" (a choice of defining function); the chart condition
written "v < 2" at line 299 (proof of lem:ii-a-2-11), where √v < 2 is meant; either works there.
