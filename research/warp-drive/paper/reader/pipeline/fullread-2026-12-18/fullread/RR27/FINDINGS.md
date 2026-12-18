# RR27 findings

Unit: RR27, Ch 32, chapters/40-s21-parameters.md, lines 1-1717 as listed (the file has 1716 lines; all read, in order).

Files:
- chapters/40-s21-parameters.md, md5 5d16c47e351684da58bfcbf1174e9a54, lines 1-1716 (whole file).
- Read only to check cited statements: 30-s11-myers-perry.md (prop:iii-b-3-6, eq:iii-b-3-5, lem:iii-b-5-1/5-2),
  32-s13-gauge-potential.md (eq:iii-d-4-1/4-2, sec:iii-d2-1, prop:iii-d2-3-1, prop:np-10-30 (iv), prop:iii-d3-3-1),
  34-s15-linearised.md (eq:iii-f1-2-2, prop:iii-f3-2-2), 35-s16-iota-plus.md (sec:iii-g2-1 root table and window,
  thm:iii-g2-4-2, cor:iii-g2-4-3), 36-s17-null-infinity.md (eq:iii-c-1-1, prop:iii-g4-5-1), 38-s19-forward-cone.md
  (sec:iii-i-1, eq:iii-i-1-2..4, prop:iii-i-4-1, eq:iii-i-4-2, lem:iii-i-4-3, lem:iii-i2-4-2), 39-s20-boost.md
  (sec:s20-setting, lem:s20-rows, lem:s20-injective, prop:iii-i4-4-1, eq:iii-i5-1-2, prop:iii-i5-2-1,
  lem:iii-i6-1-2/3/4, prop:iii-i6-2-1), 38a-s25a-base-points.md (sec:iii-i15-1, lem:iii-i15-1-1),
  44-s25-base-points.md (sec:s25-rows: lem:s25-p6, eq:iii-i15-1-1, rem:s25-rows-at-b, lem:iii-i15-1-2);
  PAPER.md by grep only (printed section numbers 30.1 and 36.1).

Start: Fri Dec 18 06:38:18 UTC 2026. End: Fri Dec 18 06:51:57 UTC 2026 (date -u; the session was resumed once
in between, so the interval understates the reading time).

Checked by computation (Python 3.13, sympy 1.14, fractions; scripts in checks/):
- checks/checkrefs.sh: all 200 distinct references of the unit resolve to exactly one label (85 labels defined
  in the unit).
- checks/sectionref.sh: where the results cited at lines 84-86 live, and which of the unit's labels each of
  sec:iii-i15-1 and sec:s25-rows cites (evidence for RR27-m1).
- checks/arith.py: sympy identities 2λ_♯ + 2 = 5 + 2δ_♯, λ_♯ + 3 = 9/2 + δ_♯; exact-rational sampling
  (20000 cases) of every inequality on the parameters: δ_♯ ∈ (0, 1/4), λ_♯ ∈ (3/2, 7/4), ε_g ∈ (0, 1/2),
  a_+ + 2 + Re λ > 2λ_♯ + 2 > w_+, λ_♯ + 4 > w_+, κ_ν > λ_♯ + 3 and κ_ν − ε > 4 + ε_K, (H2) ⇒ a_K > α + 1 − λ_♯,
  Re e_ν + a_K > α, the K⁺- and ι⁺-weights of lem:iii-i7-4-1 (a), (b); the transition-face iteration of
  lem:iii-i8-3-2 Step 3.4′ simulated exactly (α_i ∈ (1, 2), ℓ_zf ∈ (−1, 0), w = α − ε′ − τ_i ∈ [0, 1) inside the
  window of prop:iii-g4-5-1, termination with τ_(i₀) ∈ (α − ε′, α − ε′ + 1), β_tf − β_zf ∈ (0, 1),
  α_i ≥ 1 + ε_g − 2ε > α − 2); and the index-set inclusion ℰ_+ + 4 ⊂ ℰ̃_+ + 2 on model sets. 0 failures.
- By hand: the commutator conventions, the three identities of lem:iii-i7-2-4, the index orders of
  lem:iii-i7-2-2, the boost and reduced maps, the tower coefficients B_j of lem:iii-i8-2-2, the motions at b,
  the base and level steps of prop:iii-i8-4-1, the exponents e_ν, A′_ν and κ_ν of lem:iii-i9-2-2 for all six
  types against the root table and the towers of prop:iii-d3-3-1.

Counts: M 0, m 1, n 0.

## Findings

### RR27-m1 (m) 40-s21-parameters.md:84-86

Quoted: "The results of [[sec:iii-i15-1]] cited here are proved from this chapter's statements at b₀ and from
[[lem:iii-i7-1-3]] (a), [[lem:iii-i9-2-2]] (a)–(e) and [[lem:iii-i9-2-6]] (e) at b, whose proofs use from that
section only (P3), (P5) and the choice of [[lem:s25-p6]]; so these citations are not circular."

What is wrong: the wrong section is named. sec:iii-i15-1 ("The model at b", printed 30.1, in the chapter on the
model at a base point) holds lem:iii-i15-1-1 only, and its proof cites no statement of this chapter. The results
the chapter cites that are proved from its own statements are lem:s25-p6 with eq:iii-i15-1-1, and
lem:iii-i15-1-2, which sit in sec:s25-rows ("Rows at b and the joint injectivity", printed 36.1). lem:s25-p6 is
not in sec:iii-i15-1, so "from that section ... the choice of [[lem:s25-p6]]" cannot be read as written, and
(P3), (P5) belong to lem:iii-i15-1-1, not to sec:s25-rows.

Evidence: checks/sectionref.sh. Labels of this chapter cited inside sec:iii-i15-1 (38a lines 45-164): none.
Inside sec:s25-rows (44 lines 71-137): lem:iii-i9-2-2, lem:iii-i9-2-6, eq:iii-i9-2-5, def:iii-i9-2-1,
lem:iii-i8-2-2, lem:iii-i15-2-11, prop:iii-i15-2-12, among others. The proof of lem:s25-p6 rests on
lem:iii-i9-2-6 (e) and lem:iii-i9-2-2 (a), (d) at b, and lem:iii-i15-1-2 on lem:iii-i9-2-2 (e); those proofs here
use (P3) and (P5) of lem:iii-i15-1-1 and the choice (rows at b, corrections at b₀) made in lem:s25-p6, not its
conclusion. So the non-circularity claim holds once the section is corrected; no result is affected.

Repair (local, in patches.json): "[[sec:iii-i15-1]] cited here" → "[[sec:s25-rows]] cited here", and
"whose proofs use from that section only (P3), (P5) and the choice of [[lem:s25-p6]]" → "whose proofs use only
(P3) and (P5) of [[lem:iii-i15-1-1]], which [[sec:iii-i15-1]] proves without this chapter, and the choice of
[[lem:s25-p6]]".

## Hardest steps checked and found right

- lem:iii-i8-3-2, Step 3.4′: the transition-face iteration. Each application of prop:iii-g4-5-1 meets its
  hypotheses (α_i ∈ (1, 2), ℓ_scf = 3/2 − ε, ℓ_zf ∉ ℕ₀, k₀ = 1 so the zf-expansion is empty, w ∈ [0, 1) in the
  window); the output weights of v_i and of g_i − L̂_b(σ)v_i match eq:iii-g4-5-1; the tf-weight rises by ε_g − ε,
  the loop ends with β_tf − β_zf ∈ (0, 1) as lem:iii-i2-4-2 asks; the telescoping that makes eq:iii-i8-3-3 equal
  L̃_b(σ)⁻¹(f̂_5, 0, 0) is right. τ₀ = 2 + ε_g − 2ε is correctly a lower bound for the gain ε_Υ of prop:iii-g4-5-1
  (the earlier chapter's Step 3.2 states the gain as ε_ind; using ε_g = min(ε_Υ, ε_ind) here is safe either way).
- lem:iii-i9-2-2: e_ν = λ − 1 − ς_τ for all six types, κ_ν = Re λ + 4 or Re λ + d_τ + 3, κ_ν > 9/2 + δ_♯, and the
  tower lengths K_τ against prop:iii-d3-3-1 and the root table of sec:iii-g2-1.
- lem:iii-i9-2-6 (a)-(e): a_+ + 2 + λ_♯ > 5 + 2δ_♯ > w_+, Re e_ν + a_K ≥ λ_♯ + 3 + ε_K > 4 + ε_K ≥ α, the s0 case of
  (e), and the exact-linearisation remark.
- lem:iii-i7-2-4: the three identities in the b and S⁽⁰⁾_1 directions and the counterterm algebra
  ϑ_♯ = ϑ − δG h with the commutators [δ*, χ], [δ, χ].
- lem:iii-i7-4-1 (a), (b): the K⁺- and ι⁺-weights of (L_j − L_0)u_j against the hypotheses of eq:iii-i-4-2 and
  prop:iii-i4-4-1, prop:iii-i6-2-1.
- prop:iii-i8-4-1: the induction on the K⁺-rate, base case ℳ_(α₀) = ∅, the level map T = id + S(R) inverted by a
  Neumann series with norm at most 2, uniqueness.
- lem:s21-motions-at-b and lem:iii-i15-2-11: the identity at b and the O(|b − b₀|) bounds on r^ν, E^ν, E^mot_b.
- The citation of eq:iii-b-3-5 at lines 192 and 251 for g_b − η ∈ |x|⁻²C^∞ on {|x| ≥ 3R₁} is apt (sum of the
  two halves of eq:iii-b-3-5).
