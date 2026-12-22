# RR36 — referee findings

Unit RR36 of the full re-read (brief md5 0d7c848d). Paths below are relative to
P = /home/user/Claude-Method-Works/research/warp-drive/paper/reader/.

| Ch | file | md5 | lines read |
|---|---|---|---|
| 45 | chapters/64-rw-gauge.md | b113d33a2184cdc02c12231bb1ed0ec8 | 1–1148 (whole file; the unit row says 1–1149) |
| 46 | chapters/65-harmonic-structure.md | d12c0fb06c1336a1f6df356dac138c75 | 1–1170 (whole file; the unit row says 1–1171) |

Start: Fri Dec 18 06:53:42 UTC 2026. End: Fri Dec 18 08:02:25 UTC 2026.

Every line of both files was read in order. Other chapters were opened only at the labels the unit cites
(grep "{#label}"); nothing under P/notes/, P/proofs/, P/pipeline/, P/STATUS.md or P/OPEN-WORK.md was read or run.

## What was checked by computation, and with which tool

All scripts are in checks/ and run as they stand with `python3 <script>` (sympy 1.14.0; mpmath 1.3.0 through sympy's
N at 25–40 digits for the numerical cross-checks).

- checks/ch45_ki.py (sympy, exact; a few minutes, output in checks/ch45_ki.out, every line True or 0):
  (1) the Kodama–Ishibashi polynomial Q of eq:s15-ki-q rewritten in H = 𝔭 + 6ς, and r²W_S of eq:rw-potentials;
  (2) V_T of eq:rw-potentials from the tensor master equation;
  (3) the scalar reconstruction eq:np-10-1 (prop:np-10-1 (iii)) inserted in the linearised Ricci operator of the
  5-dimensional ingoing chart (v, r, ϑ, φ1, φ2) with a generic class harmonic S(ϑ), S″ = −2cot 2ϑ S′ − k²S: every
  component of DRic(h) reduces to 0 modulo the master equation and its derivatives (the angular factors left after
  factoring are trigonometric identities, decided in exponential form; the components (v,v), (v,r), (r,r), (v,ϑ),
  (r,ϑ), (ϑ,ϑ), (φ1,φ1), (φ2,φ2), (ϑ,φ1), (v,φ1) are computed, the other mixed φ_i components being odd under
  φ_i ↦ −φ_i);
  (4) rF of lem:rw-coefficients and the coefficient r^(−1/2)(𝔭/6 + ς/2 − 6fς/H + 3f/4) of Φ in F̃ (prop:np-10-1 (iii)).
- checks/ch46_ss.py (sympy, covariant formulas on the full 5-dimensional metric; exact, except one component of
  ∂_vS, which the script decides at 40 digits at three sample points and says so; output in checks/ch46_ss.out):
  lem:gd-r2-9 (the two forms of W*, □W* = 0, δW* = 0, (∂_v)^♭ = −f dt_s, dψ = dv − P dr, F′ = −P, □_0ψ = 0);
  prop:np-10-2 (iv) (a)–(c) (𝔑(r_h) = 0, rA → ½, rB → −¼, δW** = 0, r³(dW**)_(vr) = v + r_h/2, □W** = r⁻³dv,
  Υ̇⁰(K̄) = r⁻³dv, eq:np-10-2-k, its stationarity and finiteness at r_h, Υ̇⁰(K*) = 0, ℒ_(W*)g ≠ 0);
  prop:gd-r2-13 (c) (g⁻¹(dψ, dψ), r³fK_Ξ′, □_0Ξ = 0, S stationary, S_vv → −1/m₀, ℒ_(v(∂_v)^♭)g = 2dv ⊗_s (∂_v)^♭,
  the growing part of −(ṁ/(4m₀))dΞ).
- checks/ch46_AB.py (sympy, exact and at 30 digits): δW** = 0 reduced to the ODE identity
  (r³(A + fB))′ = r²/(2(r + r_h)) for A, B of eq:np-10-2.
- checks/make_patches.py: writes patches.json and checks that each old string occurs exactly once and that every
  resulting line is at most 120 characters.

Checked by hand (exact algebra on paper, every step re-derived): all of Ch 45 (setting, eq:gd-0-2, lem:rwg-a,
lem:gd-1-2 (a)–(d), lem:gd-1-3, lem:rw-warped, eq:rw-ms, lem:gd-1-4, thm:rw-settling, lem:rw-potentials,
lem:rw-coefficients, prop:np-10-1, lem:rw-hkw-field, lem:rwg-cone, lem:np-10-1a, lem:np-10-1b, lem:rwg-1 incl. a_00,
a_11 and the β table, thm:rwg-1 Steps 1–5 incl. F(r), F′, 𝔠, the T² operator, the jets and B, lem:rwg-s, thm:rwg-2,
thm:rwg-2-prime); all of Ch 46 (lem:gd-r2-9, prop:np-10-2 (i)–(iv), lem:gd-2-2, lem:gd-r3-1, prop:gd-2-1, thm:gd-2-3,
lem:gd-r2-6, thm:gd-r2-7, lem:gd-r2-10, lem:gd-r2-11, prop:gd-r3-2, lem:gd-r3-5, thm:gd-r3-4, prop:gd-r3-6,
lem:gd-r4-1 (a)–(e) incl. the Kerr–Schild inverse, the degrees of C_k, D_k, C_1 ≠ 0 and the I₀ computation of (d),
prop:gd-r4-2, thm:gd-r4-3 and its weight bookkeeping, rem:gd-r4-bounds, cor:gd-r4-6, cor:gd-r4-4, prop:gd-r2-13,
the dictionary and window of sec:hg-positive, thm:gd-r5-1 steps 1–11, thm:gd-r5-2).

Cited statements opened and their hypotheses checked: thm:viii-2-2 and eq:viii-2-3, cor:viii-2-3, sec:ix-0 and
lem:s29-g-on-n, lem:ix-1-2, lem:ix-2-1, cor:ix-2-3, rem:ix-2-4, eq:iii-b-3-3, eq:iii-b-3-6, lem:iii-b-3-5 (b),
lem:iii-b-3-7, thm:s15-ki and eq:s15-ki-q, sec:iii-k-0 (T̂, T_ι, T_K, eq:s27-f, the hypotheses on ℰ_0, ℓ_0),
lem:iii-k-1-1, δ_♯ = (1 − e_Υ)γ_Υ and ℓ^♭_I = 3/2 + ¼δ_♯, lem:iii-d1-2-1, lem:iii-d1-3-1, prop:np-10-15 (ii)–(vi),
eq:iii-d1-2-1, eq:iii-h-1-2. The cited literature [HKW18] (arXiv 1809.05144v1, read by identifier) was checked at
(159)–(172): with n = 3, ȟ_AB = rF_AB, Ȟ = rF, X + Y = −6rF, Z = −∂_tZ̃ from (167)–(168), the master field (169)
with ℓ(ℓ + 2) − 3 + 6μ = H, and Q_ℓ of (172) equal to eq:s15-ki-q with q = 𝔭 — so lem:rw-hkw-field's normalisations
agree with the source. The exponent of (173) was not shown in the retrieved pages, so Ψ = r^(1/2)Φ𝒴 rests on the
chapter's own statement.

## Counts by grade

M: 0. m: 1. n: 1.

## Findings

### RR36-m1 (m) — chapters/64-rw-gauge.md:1020–1021 (thm:rwg-1, proof, Step 5)

Quoted: "∫∫|𝔠| d𝒰 d𝒱 = (1/4)∫∫V du dv = (1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞, so the Picard bound of Step 2
gives sup|T^aΦ| < ∞ on the strip."

What is wrong: the Picard bound of Step 2 is sup_Q|g| (M|𝒰 − 𝒰_1|𝒱)^n/(n!)² with M := sup_Q|𝔠|, proved on bounded
rectangles Q with 𝒰_+𝒱_+ < 1. On the strip u_0 ≤ u ≤ u_(τ_1) the coordinate 𝒱 = e^(v/r_h) runs to ∞, so that bound is
infinite and gives nothing; the finiteness of ∫∫|𝔠| just established is not what Step 2 uses. Moreover T^aΦ has data
on both null lines ({𝒱 = 0} and {𝒰 = 𝒰_1}), while Step 2 is written for Φ(𝒰_1, 𝒱) = 0. The conclusion is true and
follows from the integrated form of the same iteration, so no result changes.

Evidence: on the strip, 𝒰 ∈ [−e^(−u_0/r_h), 𝒰_1] and 𝒱 ∈ (0, ∞), and |𝒰 − 𝒰_1|𝒱 is unbounded. With data function
Φ_d(𝒰, 𝒱) := Φ(𝒰, 0) + Φ(𝒰_1, 𝒱) − Φ(𝒰_1, 0), bounded by C, the n-th iterate of
Φ = Φ_d + ∫∫𝔠Φ is an integral of |𝔠| over chains p_n ≤ … ≤ p_1 ≤ p in the product order of (𝒰, 𝒱); for an
absolutely continuous measure μ the set of (n)-tuples that form such a chain below p has μ^n-measure at most μ(R(p))^n/n!
(at most one ordering of an n-tuple is a chain), so the n-th increment is at most C(∫∫|𝔠|)^n/n!, summable.

Repair (local; in patches.json):
old: "(1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞, so the Picard bound of Step 2 gives⏎sup|T^aΦ| < ∞ on the strip."
new: "(1/2)(u_(τ_1) − u_0)∫_(r_h)^∞ (V/f)dr < ∞. The bound of Step 2 grows with 𝒱 and⏎does not apply on the strip;
there the Picard iteration, with the data of T^aΦ on both null lines, has n-th⏎increment at most
C(∫∫|𝔠| d𝒰 d𝒱)^n/n!, C fixed by the supremum of the data (the iterated integrals run⏎over chains ordered in both 𝒰
and 𝒱), so sup|T^aΦ| < ∞ on the strip."

### RR36-n1 (n) — chapters/65-harmonic-structure.md:60, 102–106 (the definition of W*, lem:gd-r2-9, proof)

Quoted: "W* := r⁻²dv − dr/(r(r + r_h)) = r⁻²dt + r_hr⁻³f⁻¹dr" (line 60); "are A dt + B dr with … In the ingoing chart,
dt = dv − f⁻¹dr" (102–103); "gives dt + r_h³r⁻³f⁻¹dr, which equals m₀W* − (∂_v)^♭ as (∂_v)^♭ = (∂_t)^♭ = −f dt =
−dt + m₀r⁻²dt." (106).

What is wrong: here t is the static time. Ch 45 introduces t_s for it and states "The letter t without index is kept
for the coordinate of [[sec:iii-b-3]]" (64-rw-gauge.md:47–48), and Ch 46 keeps "Everything of [[sec:rw-setting]]"
(line 31); Ch 46 itself uses t in that sense at lines 558, 671 (c_Υ = |x|⁻¹dt), 660 and 771–775. The coordinate t of
sec:iii-b-3 (g = η + m₀|x|⁻²(dt − d|x|)², lem:iii-b-3-5 (b)) differs from t_s by a non-constant function of r, so with
the chapter's convention the second form of W* and the identities of line 106 are false as written; the parenthetical
"dt = dv − f⁻¹dr" lets a reader recover the intended meaning, and no conclusion changes. (The cited eq:iii-d1-2-1 and
prop:np-10-15 use t for the static time in their own chapter, which is where the letter came from.)

Repair (local; in patches.json, three entries): dt → dt_s at line 60; "A dt + B dr" → "A dt_s + B dr" and
"dt = dv − f⁻¹dr" → "dt_s = dv − f⁻¹dr" at 102–103; at 106 "gives dt + r_h³r⁻³f⁻¹dr, … as (∂_v)^♭ = (∂_t)^♭ = −f dt =
−dt + m₀r⁻²dt." → "gives dt_s + r_h³r⁻³f⁻¹dr, … as (∂_v)^♭ = −f dt_s = −dt_s + m₀r⁻²dt_s."

## Hardest steps checked and found right

- The scalar reconstruction eq:np-10-1: with the master equation imposed, DRic(h_S) = 0 in every component, for a
  generic harmonic of the class (sympy, exact); and the Q/H rewriting of the Kodama–Ishibashi potential.
- prop:np-10-2 (iv): A, B and 𝔑 (analytic, 𝔑(r_h) = 0), δW** = 0, r³(dW**)_(vr) = v + r_h/2, □W** = r⁻³dv = Υ̇⁰(K̄),
  eq:np-10-2-k stationary and regular at r_h; and (d), c = ½ from ℓ([□, v]W*) = 4π².
- prop:gd-r2-13 (c): Ξ = ψ² + K_Ξ solves □_0Ξ = 0 with K_Ξ′ analytic, S = K* − (4m₀)⁻¹ℒ_(dΞ)g stationary with
  S_vv → −1/m₀, and the charge 2π²ṁv of (ṁ/(2m₀))v(∂_v)^♭.
- thm:rwg-1: Kruskal form F(r), F′ > 0, 𝔠, the identity r_h²T² = …, the jets on C_(τ_1) and the affine formula for B.
- lem:np-10-1a/b: the red-shift commutation, the Gronwall comparison and C_c = max(1, 16e^(c/2−2)/c²) + 4/c, and the
  indicial roots 0, σr_h with the square-integrability thresholds.
- lem:gd-r4-1: the exact Kerr–Schild inverse, Γ = m₀Γ_1 + m₀²Γ_2, the degrees −1 − 2k and −2 − 2k, C_1 ≠ 0 from
  ∂_1|x|⁻² = −2x^1|x|⁻⁴, the b-orders of E, the indicial family −2ι(a − ι), and (d)'s exact flat computation
  (1 − τ²)v″ + (1 − 2α)τv′ + α(2 − α)v; (e)'s positivity iff α_I < min(α₀, 0).
- thm:gd-r4-3: q_ḣ > 3/2 + 2γ_Υ, nonemptiness via δ_♯ = (1 − e_Υ)γ_Υ ≤ γ_Υ, t_* ≤ r/8 − r/4 < 0 on {τ′ < ⅛} from
  eq:s27-f, f_♭ = ρ₀^(−7/2)ρ_I^(−5/2)F_3 with a₀ < q_ḣ − 5/2, and the three conditions on p.
- thm:gd-r5-1: the 3b-to-b dictionary (density ρ_+^(−5)ρ_K^(−1)), the indicial roots −l, l + 2 of −Δ on ℝ⁴, the
  window α + 2 ∈ (0, 1), b_+ and b_I of step 3, the case split of step 5 (13/10 + (4/5)γ_+ < 5/2), the weights of
  steps 6–9.

## Lines not reached

None.
