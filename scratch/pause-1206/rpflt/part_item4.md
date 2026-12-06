## 4. The production's margin (item 4)

**What is running (read; agrees).** s1A.cfg (md5 19fcb095): seed 1, layout B, p = 52, M = 184, p_ξ/p_v = 26/39, N_Ray 40,
(N_o, N_i) = (9, 25) in segment 0 and (9, 50) in segments 1–5, elements (2,1) with ξ ∈ [−8.13, −6.842] and
v ∈ [½, 2.1231]. ACCEPTED.md (b1a02907): segment 0's criterion 10⁻⁵⁷ failed at 3 of 480 cells, hand-off against the qd
reference 7.2·10⁻⁴². "By less than one decade" (PREFLIGHT 437) is not right for (15,1): 1.22·10⁻⁵⁶ is 1.09 decades over
(n4). The acceptance time is not in either file.

**The parts of B^ϱ (read from B-SOLV; every figure agrees).** §12.L's table: Λ₃ 9.86·10⁻²⁶ / 2.41·10⁻²⁶ (ξ-strips of
(2,2) / (2,1)), corners 7.87·10⁻²⁸ / 9.16·10⁻²⁸, v-strip 2.02·10⁻²² / 1.76·10⁻²² with max dF 3.13·10⁻⁴¹ (eleven decades
above q); §12: (2,2)'s own B₃ 1.12·10⁻²³, 98 % the reference's x-truncation; the tail₃ ≤ 10⁻²⁴ sizing at
N ≈ (126, 256, 326); §12.L: (2,1)'s majorant 6.1·10¹⁶ against (2,2)'s 2.7·10¹² (×2.3·10⁴); §12.M: ρ_x ≈ 2.1, 2.1⁻¹²⁴ ≈
10⁻⁴⁰, about 2·10⁻⁶⁰ at M = 184. The expected B₃ ≈ 1.2·10⁻²⁴ (own 10⁻²⁴ + ξ-strip 10⁻²⁵ + strip at the quantum level) and
the p-floor ≈ 10⁻²⁵ are estimates built from these, as labelled.

**The (1, D_A) table (PREFLIGHT 458–465).** The factors 10^0.527, 0.324, 2.187, 1.830 are P-RES2's (1, D_A) layout-A
2𝒢^ϱ_ij (meas_tables.md 32; `ana_s1r.txt`: A (0,0), (0,1), (1,0), (1,1)), for (1,1), (1,2), (2,1), (2,2). Every entry of
the table re-computes from ϱ_ij = ϱ_t − log₁₀ 2𝒢^ϱ_ij against log₁₀ 1.2·10⁻²⁴ = −23.92 and −25 (computed), e.g. C7's rule
row: −21.09 − 2.187 = −23.28, margin 0.64, p-floor 1.72; same-floor −22.56, 1.36; chart g −22.71, 1.21; f = −21.23:
−21.40, 2.52. "(1,1) and (1,2) have 2.3 and 2.5 decades" also re-computes. "f does not bind": μ²Λ₄ = 10⁻¹⁰ × 1.66·10⁻¹⁹
= 1.7·10⁻²⁹, μ^(3/2)Λ₃ = 6.4·10⁻³⁰, 7.6 and 7.5 decades below 10^(−21.13) and 10^(−21.23) (computed).

**The chart factor ×3.8 does not apply: it is already inside 2𝒢^ϱ_ij (M3).**
- Where ×3.8 comes from (read): B-SOLV §12 item 1–2 allowed "a factor 10 for the passage from the (t, σ, x)-derivatives
  of the certificate to the Lie derivatives of ϱ (the chart factors alone are ≤ 1.56 per order at u = −2:
  ∂_u = ∂_t/(|u + 1| h_i), h_i = 0.64; ≤ 3.8 at order 3)", when B^ϱ was held against ϱ_t itself (§12.L does the same
  against 2.14·10⁻²²). 1.56³ = 3.80.
- The present text holds B^ϱ_ij against ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), with 𝒢^ϱ_ij formed "with the element's chart t, σ"
  (P-APPC2 1214–1221, eq:appc-target). In lem:tl5-hfphi-residual the passage from the chart's derivatives is n_α =
  Σ_b μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂) (87:10513), inside 𝒢^Φ_J; (a) gives μ^(k/2)|ℒ^J R̂ic| ≤ 𝒢^Φ_J(V) B^Ξ with B^Ξ
  bounding the (t, σ, x)-derivatives, and (c) needs B^Ξ_ℓ ≤ ϱ̄/(2 max 𝒢^Φ_J). So the chart factor is counted once, in
  the 10^2.187; subtracting log₁₀ 3.8 again counts it twice. P-RES2 adds that the maximising words of ϱ_t's factor are
  K13³, which carry no u- or v-derivative, so at the maximum the chart factor is 1 (meas_tables 29–30).
- So "0.06 if B-SOLV's chart factor ×3.8 applies in full" (PREFLIGHT 64–65), the "(× 3.8)" columns (458–465) and §9 item 9
  (551–552) should go. What can still lower ϱ_21 is the factor itself: node against supremum, the production's ĝ and,
  once enclosed, up to 0.27 decades (R-PHI-C; M2), and M1's shift of the rule row (§3 below).

**Can layout A's factors stand in for layout B's? Nearly, but not for the reason §9 item 7 gives (m1).**
- 𝒢^ϱ_ij is taken over the interior of U_ij, the element's use set (P-APPC2 1219–1221), and P-RES2 took it as the
  maximum over the lattice nodes of the use set (`pres2/ana.py` 2–3, 17–20). Layout B moves only box ends; "the
  partition, the use intervals and all other box ends [are] unchanged" (B-SOLV §12 item 3). So U_21 is the same set in
  both layouts, and PREFLIGHT's "Layout B's boxes are inside A's ... so A's factors bound B's if the factor is a supremum
  over the box" (546–548) argues from the wrong set.
- What does differ: the element chart (the box sets t, σ), which does not move the maximum since the maximising words
  carry no u- or v-derivative; the nodes (B's chart puts them elsewhere in U_21, so A's node maximum is not a bound on
  B's either way); and the background: P-RES2 used the provisional ĝ (appC_R528), and 𝒢^ϱ_ij needs the production's
  (R-PHI-C F1). (2,1)'s maximum lies on the row u = −2 (`ana_s1r.txt`: 1.810 on the row −2.4995, 2.187 on −2.0), inside
  U_21 in both layouts.
- So A's 10^2.187 stands in for B's to within node-against-supremum (not measured in D_A; +0.042 at (1, D*)'s maximum
  node) and the change of background (not measured). PHI-G's layout-B numbers on the production's ĝ settle both.
- The same holds in D\*, where §8's "whichever element holds the maximising node attains it in any layout" (520–522)
  is right for the use sets but again only to within those two.

**The D\* table and p (PREFLIGHT 486–522).** Every ϱ_ij and p re-computes (computed): p ≥ log₁₀(Λ₃/q) + 1 − log₁₀ ϱ_ij
with Λ₃/q ∈ [10²⁷, 2·10²⁸] gives 57–58 for every (2, D\*) row but the two front rows (56–57, 55–56), and 60–61, 61–62,
61–62, 60–61, 60–61, 58–59 in (1, D\*). The ratio's source is B-SOLV §12 item 5 ("5. Parameters (interim)"), not §12.L
(n5). The 2.1 and 2.4 decades are against G0v's −26.01 and −29.10, which B-SOLV's "state at 02:00" lists; §12 item 5
sized against G0t's −26.10 and −29.17 (2.05 and 2.33; n5). The floor's 1.0 decade is a direct comparison with ≈ 10⁻³³,
while the quantum rule asks Λ₃ ≤ ϱ_ij/10; under that convention the floor leaves nothing (deduced; say so). With
R-PHI-C's +0.042 the (1, D\*) worst ϱ_ij is ≥ 0.042 lower: p unchanged, the floor's 1.0 → 0.96 (deduced).

**What is measured, deduced and estimated, and whether the conclusion follows.**
- Measured: B-SOLV's Λ's at M = 124 on layout B; (2,2)'s own part at M = 124; the targets (float).
- Deduced: Λ₃'s quantum part fixed by p; the strips' fall by ≈ 19 decades with M (from ρ_x); the arithmetic of the
  margins.
- Estimated: the own parts at M = 184 (≈ 10⁻²⁴, (2,1)'s with a larger N), the v-strip at ≈ 10⁻²⁵, hence B₃ ≈ 1.2·10⁻²⁴.
- **"p = 52 suffices" follows.**
  - The quantum part is ≈ 10⁻²⁵.
  - The strictest ϱ_ij of any row is −23.28, at C7's rule row.
  - With the text's faces it is −23.14 (RC7cr's rule row, ϱ_t −20.95), and −23.41 after R-PHI-C's worst allowance on
    the factor.
  - So the p-floor is 1.45 decades or more below every row here, C7's rule row after the −0.27 included (estimated).
- **"The own part of (2,1) is what is at stake" follows as an estimate**: (2,1)'s majorant is ×2.3·10⁴ (2,2)'s, and no
  (2,1) own part is certified in any layout. It is at stake at the rule row (0.64 decades at C7's rule row; 0.78 with the text's faces,
  since the rule re-chooses x; 0.51 after R-PHI-C's worst allowance; all against the estimated B₃) and not at the same-floor row or below.
