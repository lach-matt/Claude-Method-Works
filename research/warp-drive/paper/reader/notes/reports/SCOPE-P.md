# SCOPE-P: the cheapest route that proves E's, F's and G's inputs at (1, D_A)

SCOPE-P, 2026-12-12 22:45 UTC to 2026-12-13 00:54 UTC. I worked in S/scopep, where S is the session scratchpad. The
repository was read only and nothing was committed. p1A was only listed. Its complete chunks c00000–c00045, each with a
sha256 equal to its `.sha256`, were copied into S/scopep together with its config, levels and the gphi record of element
(1,1). No program of the run was started, and nothing under S/wpdp was written.

[R-SCOPE-P] This is R-SCOPE-P's fixed copy (review: S/reader/reviews/R-SCOPE-P.md). Every change is marked [R-SCOPE-P];
text without the mark is SCOPE-P's. The routes are SCOPE-P's. The changes are to the K₃ figures (element (2,1)), the
single budget, the plan's order and calendar against SCOPE-W's corrected plan (S5, the K₃ decision, E's start), E's
n_x and cost, and a few citations and figures.

**Labels.**
- PROVED means proved, either by the report named or by a lemma whose proof is given here.
- computed means a program produced the figure, either here or in the report named.
- FLOAT means the figure rests on float inputs or on eigenvalues that are not outward-rounded.
- estimated means arithmetic on measured figures under an assumption, which is stated.

Costs are CPU-seconds (CPU-s) or CPU-hours (CPU-h) on this machine. A nice-19 job here gets about 0.25 of a core while
the four cores are busy.

## Summary

1. **What decides E (computed, FLOAT).** I measured the elasticity of λ to every input on all 26,713 cells of V0x's cover
   at (1, D_A) (`ebud.py`, `ebud2.py`).
   - At the tightest tenth of the cells, λ is set by three inputs. The bulk block **B_0_3** carries a median share of
     0.875, and the two lower ends **E_o,0** and **E_i,3** carry 0.458 and 0.514.
   - Next come B_3_3 (0.08), √c Ω̂³ (0.04) and the m = 0 couplings (F0 0.024, M0 0.006).
   - The three loose blocks that WP-CPL found need 2⁻¹¹·⁴ (B_0_2, B_1_2, B_2_3) have median shares of 0.0002, 0.0000
     and 0.0008 there. The m ≥ 1 couplings and ℋ_m can be off by factors of 2 to 2,000.
   - E's demand is therefore far narrower than the uniform 0.199 % on 43 inputs.

2. **At V0x's rates no route is affordable (computed, FLOAT; estimated cost).** Every input at once may move by only
   0.44 % at the worst cell (median 1.06 %). With the decisive inputs at 0.5 %, the couplings would then be held to
   0.05–0.3 % at the tightest cells. That
   means enclosures at 2⁻⁸ to 2⁻⁹ over every cell, on the order of 10⁴ CPU-h.

3. **E's route.** E becomes affordable with three changes, none of them to the text.
   1. **A vertex bound in cpl's bulk and norm bounds.** This is WP-CPF's P-F7b carried over, and it is provable by the
      same argument. Measured here (FLOAT), it cuts B_2_3's excess at (t, σ) half-width 2⁻⁷ from 29.2 % to 0.60 %, and
      B_0_3's from 1.03 % to 0.27 %.
   2. **Enclosures formed on V0x's own cells (route (b)).** In (t, σ) the box is the cell itself. In x the cell is cut
      into 16 to 32 pieces [R-SCOPE-P] (8 to 16 in the original), because x costs about 1 % at half-width 2⁻⁴ under the
      vertex bound with (t, σ) negligible, and about 2 % at a median cell's (t, σ) size. The couplings are formed
      on coarser boxes of half-width 2⁻⁶ in (t, σ).
   3. **A uniform rate margin s ≈ 1.05–1.10 on V0x.** The pass/fail of the rate test becomes a cost in the pins of
      0.040 decades per 1 % (W-L2, FLOAT). With s = 1.05, the decisive inputs may take 1 % and the couplings 8.6 % at the
      worst cell. With s = 1.10 they may take 2 % and 15 %.

   **Cost of E (estimated): [R-SCOPE-P] 390 to 4,100 CPU-h, central about 1,100 (s = 1.10) to 1,400 (s = 1.05)** (250 to
   2,500, central 900, in the original, with n_x 8–16). That is roughly four to forty-five days of the full machine,
   against the reader's 10⁴–10⁶. Isotropic refinement of the store (route (a)) stays at 10⁴ CPU-h or more.
   The richer leaf representation (c) does not rescue the store for E.

4. **F (computed, FLOAT).**
   - W at level 0 on the 46-chunk copy is 12.4716 against the stub's 11.9285, a rise of 0.544 decades.
   - The cells that decide W are not served at all. The 218 query cells within 0.1 decades of W lie on 125 leaves of
     element (2,2), and the cover cells that set their face-table entries lie on 28 leaves of (2,1) and (2,2). None is
     in the copy, so their letters are the stub's. Cells fully on served leaves reach only 10.47.
   - The rise comes through one number. WPF picks s_u, the scale of 𝔲₁, by a global float scan, and the scan's maximum
     at the stub's s_u = 2 is now set by 49 cover cells, every one on K₃-hot seam leaves. That drags s_u to 0.125 for
     the whole domain and raises the brackets at W's own cells about twelvefold, which is W's factor 3.49 squared.
   - Chapter 87 takes 𝔲₁ to be any positive continuous function on D̄ (lem:tl5-hfpi-c1; [R-SCOPE-P]
     lem:tl5-hfxi-choices, 87:10307, allows any such function fixed before the constants are evaluated). So a continuous
     s_u(p), small on the seam rows and 2 elsewhere, is admissible with no text change, and so is a constant.
     [R-SCOPE-P] Measured here: a constant s_u = 2 gives W = 11.928498 on the 46-chunk copy, the stub's value exactly;
     the seam cells' C₁^Π brackets grow instead, which G and H see while the seam rows stay hot.
   - The named-leaf loop stays the fallback: one level under those 125–450 leaves costs 9–34 CPU-h.

5. **G (computed, FLOAT).**
   - At the stub, S_F is spread over many slabs. Ninety per cent of each face comes from 32 (outer) and 38 (inner) of
     the 50 slabs, and the top 10 % of slabs carry 21 % and 17 %.
   - Each slab is decided by one arg-max cell, so S_F rests on about 70–90 cells. That is few enough for named leaves.
   - On the store hybrid (p1A's 46 of 96 chunks, level 0) S_F's outer face rises 1.60 decades and the inner 0.91
     ([R-SCOPE-P] the sum of the faces, which is S_F, 1.237; S_F + S_M about 0.96), and three slabs per face carry 89–94
     % of it. Their arg-max cells sit on the K₃-hot seam leaves (k3 10⁶–1.8·10⁷), the set p1A refines. Every slab whose
     cell meets no hot leaf moves by at most 3.5 %. So G's level-0 rise is the width of the hot leaves: it goes if they
     clear, and while they stay G alone exceeds the margin at the present pin's leaf, by about 0.2 decade at s = 1.05
     before K₃.
   - G's fifteen per-cell inputs and C_P⁰, C_(P,0)⁰ (m1) are WPF's and PORT-B's per-cell forms evaluated on G's
     cells, plus 𝔣₀, 𝔣₁, 𝔣₂^o and 𝔣₂^i, which are letter-free and not built. Building them takes a few builder-days and
     under 1 CPU-h per run.

6. **The three consumers share one budget (estimated, FLOAT). [R-SCOPE-P] (rewritten: M1, M2)** Element (2,1)'s margin
   is a ϱ-margin. With R-PHI-C's allowance it is 0.964 decades at the present pin's leaf on V0x (W-L2), 0.41–0.51 at the
   rule row of the text's faces, 1.20 at the same-floor row and 2.09–2.23 on PREFLIGHT's front (R-PREFLIGHT). SCOPE-W's
   corrected plan picks the row on the front from S5's margin. To first order, at a row where ε_* binds:

   m ≈ m_row − 4.0·(s − 1) − max(ΔW + Δ𝔰_ε, ΔS − g) − Δ_ϱ(K₃)

   - ΔW is F's rise in W.
   - ΔS is the rise of log₁₀(S_F,outer + S_F,inner + S_M): S_F is the sum of the two faces (87:4619), and S_M is 50.6 %
     of S_F + S_M at the present pin's row.
   - g is how far ε_* already binds: 0.094 at the evaluator's XSC row, about 0.06 at V0x's.
   - Δ𝔰_ε and Δ_ϱ(K₃) are K₃'s effects through 𝔰₁ and the re-choice of x. SCOPE-R measured them on ϱ, not f
     (K₃ × 1.382 cost ϱ 0.0945 at (1, D_A)), and the (2,1) margin pays ϱ directly.

   **K₃ is already fixed above the case's value.** Element (2,1)'s non-hot level-0 leaves reach k3 6,788.6 (60-chunk
   copy), and p1A refines only above 21,332, so the finished store's K₃ is at least 2.47 times the case's 2,749.65
   whatever the seam rows do; RIG-LIE2 proves K₃ ≥ 3,791 in any case, so Δ𝔰 = 0 is unreachable. By SCOPE-R's slopes
   K₃ ≥ 6,788.6 costs ϱ about 0.26–0.63 decades, unless wpd.py's `retol 0.08` (every leaf above 1.08 L refined)
   brings it near L, where it costs about 0.06–0.10.
   - The hot set at level 0 is the σ-row of leaves on each side of the (1,1)/(1,2) seam, k3 4.3·10⁴–1.85·10⁷, and the
     top σ-row of (2,1), its seam with (2,2). The interior maximum is 2,472 in (1,1), 2,568 in (1,2) and 6,788.6 in
     (2,1); (2,2) is unread.
   - At the present pin's leaf and s = 1.05: with F at level 0, about −0.2 to +0.2 with K₃ kept; with F's
     s_u decoupled from the seams and the seam rows cleared, about 0.0–0.5; with the seam rows hot (ΔS ≈ 0.96 on the
     46-chunk copy), about −0.2 before K₃ (h.py prices that state at ϱ_t −0.96). On the front rows the base is 1.1–1.3
     decades larger.
   - So the budget cannot set s. H's code sets it, at the row S5's margin picks, with the final K₃, W and S_F.

7. **Recommendation. [R-SCOPE-P] (reordered against SCOPE-W's corrected plan: M1, M3)**
   1. Build now: the vertex bound, then E's per-cell driver, each with a reader; G's m1 adapter; for F, s_u decoupled
      from the seams (a constant chosen by W first, s_u(p) only if needed). None of this uses production CPU.
   2. Read now, free: K₃ from every complete p1A chunk, all four elements; p1A's level 1 for the seam rows and the
      letters' contraction.
   3. At DONE.json (thr), before the post-passes: `wpd.py retol 0.08` or K₃ kept with x re-chosen (WP-D and H).
   4. S5 on s1C_r's two cores from about 14 Dec 19:00–21:00 (SCOPE-W); M3 and M5 on cores S5 does not hold.
   5. E's enclosures as soon as the driver passes and a core is free: they need neither s nor the store (about 1,100–
      1,400 CPU-h central).
   6. After the post-passes (about 16–20 Dec): F and G on the full store, K₃ per row; S5's margin picks the row; H's
      code solves for s there. Then R2 at V0x·s and splits, and H's closing chain with the one consistent set.

   **Total about 400–4,200 CPU-h, central about 1,100–1,450, plus a K₃ pass if chosen (the original: 260–2,600, central
   about 915). Calendar: about 1–5 Jan central, about 24 Dec optimistic, February pessimistic.** If the seam rows stay
   hot at level 5, no route certifies. The smallest change is then in WP-GF's blend or in a K₃ bound for the strip, not
   in E, F or G.

8. **Text.** No change to chapter 87 or to Appendix C is proposed. The rate margin is a choice of admissible rates
   (def:tl5-hf-rates). Its proof is R2 run on the enclosures, which needs no new lemma. The continuous s_u(p) for F is
   within lem:tl5-hfpi-c1 as written (𝔲₁ any positive continuous function on D̄). [R-SCOPE-P] So is a constant s_u, and
   so is any function lem:tl5-hfxi-choices allows (87:10307). The budgeting lemma used for planning (§1.4) is FLOAT and
   nothing in the certificate rests on it.

## 1. E's demand, measured

### 1.1 Setup

E as WPE-K adopted it is V0x's rates (V0 × 1.01) on V0's adaptive cover at (1, D_A): 26,713 cells.
- The stub's cell enclosures give a maximum λ of 0.990099 (WPE-K §8; recomputed here, equal to the last digit).
- By Lemma 8, with per-cell δ = (1 − λ)/ρ, the minimum δ is 1.000 % and the median 2.31 %.
- 2,589 cells lie below 1.25 % and 10,025 below 2 % (computed, FLOAT).

WP-PROV's wiring (R1c depth-1 rates on 3,233 cells) gives a stub maximum λ of 0.99708, with 1,955 cells above 0.9 and
70 above 0.99 (computed, FLOAT). V0x is the production E and is what I measured.

`ebud.py` reads WPE-K's `wpd.py` objects in place. It never writes them. It adds the following:
- per-cell arrays of λ, ρ and δ;
- the elasticity e_g = ∂λ/∂log q of each input group g at the piece that sets λ. A relative widening h = 10⁻⁴ is applied
  to each upper end, or a narrowing to each lower end.
- ρ_g, the largest eigenvalue of |∂G/∂log q_g|.

`ebud2.py` does the same for every input name: the ten bulk entries, √c Ω̂³ and the eight lower ends. Its λ agrees with
`ebud.py`'s to 0 at every cell. [R-SCOPE-P] ebud2's upper-end elasticities over λ (the ten B entries and √c Ω̂³) sum to
1.00000–1.00002 at every cell (degree-one homogeneity); the 1.00 to 1.33 (median 1.21) of the original is ebud.py's
group sum, couplings included, which are bilinear and of degree up to 5.

### 1.2 Which inputs decide λ (computed, FLOAT)

Each share is e/λ: median, then 90th percentile.

| input | all cells | tightest 10 % (2,671) | tightest 100 |
|---|---|---|---|
| **B_0_3** | 0.62 / 0.89 | **0.875 / 0.901** | 0.73 / 0.90 |
| **E_o,0** (lower) | 0.47 / 0.55 | **0.458 / 0.552** | 0.46 / 0.55 |
| **E_i,3** (lower) | 0.40 / 0.52 | **0.514 / 0.539** | 0.47 / 0.54 |
| B_3_3 | 0.046 / 0.097 | 0.082 / 0.096 | 0.069 / 0.095 |
| √c Ω̂³ (group O) | 0.21 / 0.26 | 0.036 / 0.25 | 0.11 / 0.25 |
| B_1_3 | 0.028 / 0.14 | 0.0015 / 0.108 | 0.011 / 0.13 |
| E_i,1 (lower) | 0.027 / 0.14 | 0.0014 / 0.101 | 0.015 / 0.12 |
| B_2_3 | 0.035 / 0.092 | 0.0008 / 0.079 | 0.018 / 0.089 |
| B_0_0 | 0.021 / 0.050 | 0.0096 / 0.029 | 0.014 / 0.038 |
| B_0_2 | 0.016 / 0.037 | 0.0002 / 0.028 | 0.006 / 0.029 |
| B_1_2 | 0.0015 / 0.010 | 0.0000 / 0.005 | 0.0009 / 0.006 |
| ℱ, m = 0 (F0) | 0.14 / 0.23 (max) | 0.024 / 0.22 (max) | 0.085 |
| M_0,k (M0) | 0.021 / 0.067 (max) | 0.006 / 0.056 (max) | 0.012 |
| m ≥ 1: M (M1p), ℱ (F1p) | < 0.003 | < 0.003 | < 0.003 |
| ℋ_0, ℋ_(m≥1) | ~10⁻⁵, ~10⁻⁷ | — | — |

E_o,1 and E_i,0 never decide: their elasticity is 0. In cpl, E_o,2 ≡ E_o,0 and E_i,2 ≡ E_i,1 by construction, so the six
lower ends cpl writes are E's eight.

At the argmin cell (u ∈ [−2.883, −2.848], v ∈ [2.340, 2.356]) the group shares are:

| group | share |
|---|---|
| B | 0.76 |
| O | 0.24 |
| F0 | 0.18 |
| M0 | 0.05 |
| E | 1.00 |

Before this measurement the couplings were believed to decide λ. That came from WP-PROV's level-0 pilot, where they were
inflated about tenfold (λ 4.45–4.95). With tight couplings they do not decide it.

### 1.3 Alone-budgets: the relative error each input may carry when it takes all the slack (computed, FLOAT)

Each figure is (1 − λ)/e, at the 0.1 / 1 / 10 / 50 % quantile over the cells.

| input | q0.1 % | q1 % | q10 % | q50 % |
|---|---|---|---|---|
| B_0_3 | 1.13 % | 1.20 % | 1.60 % | 4.07 % |
| E_o,0 | 1.84 % | 2.09 % | 2.66 % | 4.98 % |
| E_i,3 | 1.88 % | 2.02 % | 2.69 % | 5.77 % |
| √c Ω̂³ | 3.9 % | 4.5 % | 6.8 % | 13.7 % |
| B_1_3 | 6.0 % | 8.7 % | 17 % | 93 % |
| E_i,1 | 6.2 % | 8.9 % | 17 % | 92 % |
| B_3_3 | 9.0 % | 11.5 % | 17 % | 55 % |
| B_2_3 | 10.6 % | 13.2 % | 25 % | 71 % |
| B_0_0 | 16 % | 23 % | 45 % | 113 % |
| B_0_2 | 23 % | 35 % | 58 % | 166 % |
| B_1_2 | 46 % | 76 % | 246 % | 1,500 % |
| groups: F0 / M0 | 3.3 / 5.9 % | 3.9 / 7.8 % | 6.4 / 14.9 % | 13.5 / 38 % |
| groups: F1p / M1p / ℋ_0 | ×2.4 / ×3.2 / ×46 | — | — | — |

If the m ≥ 1 couplings are left at +100 %, 66 cells become infeasible. At +50 %, every cell stays feasible, and the
rest keep a common δ of 0.20 % at q0.1 % and 0.82 % at the median.

### 1.4 The rate margin turns pass/fail into cost (the implication PROVED, the budgets computed and FLOAT)

The diagonal D of the rate test is linear and homogeneous in the rates: d = (α + κβ)E_o + (β + κ′α)E_i (`diag_lo`). So
for rates s·(α, β), λ_P(s) = λ_P(1)/s **exactly**, and a piece passes with the scaled rates whenever λ_P(1) ≤ s(1 − ε).
That is the whole proof. The certificate is R2 (R-WPE's fixed test, unchanged), run on WP-D's enclosures with the rates
V0x·s, which are exact piecewise-linear functions.

For planning I use a per-group form of Lemma 8, λ_P ≲ λ + Σ_g δ_g ρ_g. It is first order and FLOAT, and nothing in the
certificate rests on it. I split the inputs into a **fine tier** (B, √c Ω̂³ and the lower ends: one jet pass, the B
branch of cpl) and a **coarse tier** (M_m, ℱ_m, ℋ_m). The worst cell over all 26,713, in ρ form, then allows:

| s (× V0x) | cost in the pins | fine tier at | coarse tier may take (min / q1 % / median) | infeasible cells |
|---|---|---|---|---|
| 1.00 | 0 | 0.5 % | −0.24 % / 0.05 % / 5.1 % | 209 |
| 1.02 | 0.08 | 1.0 % | 2.1 % / 2.9 % / 9.0 % | 0 |
| 1.05 | 0.20 | 1.0 % | 8.6 % / 11.1 % / 18.4 % | 0 |
| 1.05 | 0.20 | 2.0 % | 4.1 % / 5.5 % / 12.2 % | 0 |
| 1.10 | 0.40 | 1.0 % | 19.5 % / 23.4 % / 33.8 % | 0 |
| 1.10 | 0.40 | 2.0 % | 14.9 % / 18.4 % / 27.5 % | 0 |
| 1.20 | 0.80 | 2.0 % | 36.5 % / 42.4 % / 58.3 % | 0 |

The cost in the pins is decades. It is 0.040 per 1 %: W-L2's joint run moves the margin from 1.0038 (V0) to 0.9638
(V0x), and WPE-K's evaluator gives 0.0365 for f (both FLOAT). It is linear in s because φ is linear in the rates and W
and every target carry e^(φ/2) [R-SCOPE-P] (W-L2's WPE depth-2 leaf, where the closing binds, pays the same 0.04: 1.2038
→ 1.1638).

Within the coarse tier, at s = 1.10 with the fine tier at 1 %, M at 10 % and ℋ at +100 %, ℱ may take 26.5 % at the worst
cell. At s = 1.05 the same split leaves ℱ 7.4 %.

### 1.5 Excess by direction, and what the vertex bound does (computed, FLOAT)

`aniso.py` (cpl a0a5a88b with cplmod 2d86d7dd, copied; the provisional background) enclosed every quantity on boxes
around WP-CPL's 1A tightest point (−0.300516, 0.232, −0.5) in WP-D's global chart. In that chart level 0 is half-width
2⁻⁴ in all three directions (config `ht = hs = hx = 0.0625`). It also evaluated near-points of half-width 2⁻²⁰ at the
corners of each varied direction.

`vert.py` repeated the B branch with a vertex bound (§5, rank 1): λ_max of an affine symmetric family taken at its eight
vertices, plus the Perron root of the nonnegative majorant of the order-≥2 coefficients and the radius.

Each excess is measured over the largest near-point value inside the box, so it is an upper bound on the true excess.
Each cell shows the standard bound / the vertex bound.

| input | (t, σ) 2⁻⁷, x 2⁻¹⁰ | (t, σ) 2⁻¹⁰, x 2⁻⁴ | (t, σ) 2⁻¹⁰, x 2⁻⁷ | level-0 box (2⁻⁴)³ | true variation (t, σ) ±2⁻⁷ / ±2⁻⁴ |
|---|---|---|---|---|---|
| **B_0_3** | 1.03 / **0.27** % | 1.74 / **1.04** % | 0.30 / 0.28 % | 1,943 / 207 % | 1.95 / 26.1 % |
| B_3_3 | 0.04 / 0.04 % | 0.40 / 0.49 % | 0.20 / 0.20 % | 36 / 13 % | 2.4 / 23.9 % |
| B_1_3 | 3.94 / 0.50 % | 4.53 / 1.79 % | 0.58 / 0.50 % | 3,462 / 311 % | 3.6 / 49 % |
| B_2_3 | **29.20 / 0.60 %** | **16.70 / 1.62 %** | 2.81 / 0.64 % | 1,955 / 153 % | 3.5 / 55 % |
| B_0_2 (≈ B_1_2) | 1.59 / 0.18 % | 3.57 / 0.58 % | 0.33 / 0.23 % | 144 / 27 % | 1.5 / 10.7 % |
| B_0_0 | 0.15 / 0.11 % | 1.25 / 1.24 % | 0.06 / 0.05 % | 276 / 75 % | 5.9 / 61 % |
| E_o,0 (lower) | 0.01 % | 0.02 % | 0.00 % | 0.6 % | 0.09 / 0.98 % |
| E_i,3 (lower) | 0.01 % | 0.11 % | 0.04 % | 1.1 % | 0.73 / 6.4 % |
| √c Ω̂³ | 0.01 % | 0.10 % | 0.05 % | 0.9 % | 0.23 / 2.3 % |
| M_0 (Gram) | 0.45 % | 5.1 % | ~0.2 % | ~100 % | 2.3 / 20.7 % |

What the table shows:
- **The loose blocks lose in (t, σ), not in x.** Under the standard bound B_2_3 loses 29 % at (t, σ) 2⁻⁷ and 2.8 % at
  x 2⁻⁷. That is the first-order cluster loss of WP-CPL's P5 (15-fold near-degenerate singular values, kron(S, I₁₅)).
- **The vertex bound removes the cluster loss.** B_2_3 drops to 0.60 % and B_1_3 to 0.50 %.
- **The decisive B_0_3 costs 0.27 % at the cell's own (t, σ) size and about 1 % at x half-width 2⁻⁴.**
- The lower ends and √c Ω̂³ are scalar Taylor models, whose first-order part is already exact. They stay within about 1 %
  even on a level-0 box.

**Even a perfect bound cannot use the store's level-0 leaves for E.** B_0_3 varies by 26 % across ±2⁻⁴ in (t, σ), and
B_0_0 by 61 %. A leaf's enclosure therefore stands 10–60 % above the value on an E cell inside it, before any excess.
E's enclosures must be formed on boxes of about E's own size.

The B branch alone costs 0.34 CPU-s per box on the provisional background (computed). In production each box also pays
for the jets, about 8 CPU-s (WP-CPL §4.4, estimated).

### 1.6 Cell sizes, and how many cells a route must reach (computed)

E's cells were mapped into the global chart through ξ = asinh((u + 1)/A), using each element's affine relation between
(ξ, v) and the leaves' boxes, and the configuration's level-0 half-width 2⁻⁴.

| cells | (t, σ) half-widths (log₂) |
|---|---|
| median | (−8.6, −8.1) |
| tenth percentile | (−9.8, −9.5) |
| median of the tightest tenth | (−9.1, −9.1) |
| argmin cell | (−7.61, −7.42) |

This is consistent with WP-CPL's (2⁻⁷·⁹¹, 2⁻⁷·⁵⁵) for the same cell. 23,069 cells have both half-widths ≤ 2⁻⁷, and 58
are of zero width in one direction (clipped at an edge). E's cells are therefore the size of the store's levels 4 to 6.

Every one of the 26,713 cells needs a fine-tier enclosure on a box of about its own size. Where the slack allows, the
grouping of 2 × 2 cells halves that: B_0_3's true variation over 2⁻⁷·⁶ is about 1.3 %, inside the median cell's 3.4 % at
s = 1.05. So a route must reach **about 13,000–26,700 fine boxes × 16–32 x-pieces** [R-SCOPE-P], and **about 2,900
coarse boxes** ((t, σ) half-width 2⁻⁶) × 8–16 x-pieces (estimated).

E's tight cells do not sit on the element seams. Of the tightest 2,671, 30 meet the v-strip [1.9625, 2.0375], against 669
of all 26,713.

## 2. Question 1: E

**(a) The isotropic named-leaf loop. Not affordable (estimated).** p1A stops at level 5 (2⁻⁹). E's cells need boxes of
their own size everywhere, not only where K₃ is hot, so the loop would have to take the store to level 4–5 under all of
E's domain:

| level | cells | cost with the post-passes |
|---|---|---|
| 4 | 2,880 × 8⁴ ≈ 1.2·10⁷ | ≈ 2.6·10⁵ CPU-h |
| 5 | ≈ 9.4·10⁷ | ≈ 2·10⁶ CPU-h |

The cost per cell is 79 CPU-s: letters 20.5, cpl 12.7 and cpf2 45.5 (WP-AX). Even with the vertex bound the loop would
still need level 3–4, which is at least 3·10⁴ CPU-h. The reader's central 10⁵
stands for this route.

**(b) Anisotropic enclosures on V0x's own cells. The route (estimated).**
- **Fine tier.** On each E cell (or 2 × 2 group), take (t, σ) = the cell and cut x into 16–32 pieces [R-SCOPE-P],
  avoiding x = 0. Run cpl's B branch with the vertex bound; it writes the ten B_k_l, √c Ω̂³ and the six lower ends.
- **Coarse tier.** Run cpl's M branch and cpf on boxes of (t, σ) half-width 2⁻⁶, and 2⁻⁷ where ℱ_(0,0) is tight near
  v = ½ (WP-CPF §4.1), with x in 8–16 pieces.
- Form each E cell's inputs as the maximum (or, for the lower ends, the minimum) over the pieces that meet it. These are
  valid ends by inclusion.
- Run R2 with V0x·s, and split any failing cell (Lemma 3).

| tier | low | central | high |
|---|---|---|---|
| fine: boxes × x-pieces × CPU-s per box | 13,000 × 8 × 5 = 144 CPU-h | 20,000 × 12 × 8 = 533 CPU-h | 26,713 × 16 × 13 = 1,543 CPU-h |
| fine: boxes × x-pieces × CPU-s per box [R-SCOPE-P] | 13,000 × 16 × 5 = 289 CPU-h | 20,000 × 24 × 8 = 1,067 CPU-h (× 16: 711) | 26,713 × 32 × 13 = 3,087 CPU-h |
| coarse: boxes × x-pieces × (cpl M + cpf) | 2,880 × 8 × (12.7 + 3.5) = 104 CPU-h | 2,880 × 12 × ~37 = 357 CPU-h | ~1,000 CPU-h with cpf at MMAX = 3 |
| **E** [R-SCOPE-P] | **~390 CPU-h** | **~1,400 CPU-h (~1,070 at s = 1.10 with n_x 16)** | **~4,100 CPU-h** |
In the coarse tier, 3.5 CPU-s is ℱ at m = 0 in production (WP-CPF). The central figure assumes cpf2 on half the boxes.
ℱ is cheap here because the stub's product forms stand far above the true ℱ: its stub-relative budget is at least 31 %
for κ ≠ 0, and 137 % for ℱ_(0,0) at the 1A tightest cell (WP-CPF §4.1).

Without the vertex bound the fine tier needs x at 2⁻⁷–2⁻⁸ and (t, σ) splits near the loose blocks, which is 4–30 times
the cost. Without the rate margin no allocation is feasible at an affordable resolution (§1.4).

WP-CPL's figure of about 210 CPU-h for the four tightest cells assumed 2⁻¹⁰ and 2⁻¹¹·⁴ sub-boxes with 100 x-cells. With
the vertex bound and s ≥ 1.05, those cells need no (t, σ) split at all.

**(c) A richer leaf representation (first order, or a Taylor model per leaf). Does not help E; may help F (estimated).**
- It is provable: a Taylor model's bound on a sub-box is the model evaluated there.
- Storage is about 5 numbers per scalar quantity for a first-order model, or 21 for TMK order 3.
- For E it fails on two counts:
  - The level-0 width is remainder-dominated (the vertex bound still leaves B_0_3 at 207 % on a level-0 box).
  - The norm quantities B and M are not Taylor models themselves. Carrying them per leaf means storing each matrix model:
    90 × 90 × 20 coefficients for the bulk, about 1.3 MB per leaf.
- WP-AX's ℱ^Y_2 is likewise 233 times its value at level 0 and 7.45 at level 1, which is remainder, not slope.
- For F's scalar letters it may help (§3).

**(d) Lowering E's demand.**
- *Per-cell δ (Lemma 8).* This is already WPE-K's; I extended it per input (§1.2–1.3, FLOAT, planning only).
- *m ≥ 1 couplings left loose.* Confirmed: M1p, F1p and ℋ_(m≥1) may be 2.4 to 2,000 times off (§1.3).
- *The cluster-aware bound (2⁻¹¹·⁴ → 2⁻¹⁰).* Superseded twice:
  - the loose blocks do not decide λ at the tight cells;
  - the vertex bound cuts their excess 8 to 50 times at 2⁻⁷ (B_2_3 29.2 % → 0.60 %), which is more than the
    cluster-aware bound was expected to give.
- *A re-choice of rates with a margin.* The lever. It is PROVED as an implication (§1.4) and costs 0.040 decades per 1 %.
  - A non-uniform re-fit (R1c's program with WP-D's data at the points, WPE-K §8 step 4) might pay less φ than a uniform
    s. Its gain is bounded by how unevenly the tight cells spread, and they are spread (2,589 cells below 1.25 %).
  - Rates refitted to level-0 enclosures would need λ to drop 4.5–5×, about 16 decades: impossible.
  - Level-1 couplings (2–6 times their value) would need 2–8 decades: also impossible.
- *A restatement of the rate test within chapter 87.* None is needed or proposed.

**Answer for E.** Route (b) with the vertex bound and s = 1.05–1.10, [R-SCOPE-P] s chosen by H's code at the row S5's
margin picks.
- Cost [R-SCOPE-P] 390–4,100 CPU-h, central about 1,100 (s = 1.10, n_x 16) to 1,400 (s = 1.05, n_x 24); 250–2,500,
  central 900, in the original, with n_x 8–16.
- Builders' work about four days with readers (§7). The enclosures need neither s nor the store, so they start as soon
  as the driver passes and cores free (about 17 Dec), and end about 29 Dec–1 Jan at the central figure (§7.4).

## 3. Question 2: F

**What W is now (computed, FLOAT).**

| | W |
|---|---|
| entry 𝔨_rec^(Π₁L2), store hybrid, 46 of 96 chunks (all 720 leaves of element (1,1) written) | 12.471568 |
| the stub, same setting (WP-PROV's) | 11.928498 |
| WP-PROV's run on its earlier copy (chunks to c00028) | 12.3219 |

So W rises by +0.544 decades. The run took 200 CPU-s and 437 MB.
- ϖ′ was served at 7,607 of 25,128 chart cells.
- The ax letters fell back to the stub everywhere, and they will add 0.0075–0.106 decades at level 0 (WP-AX).
- There were 42,625 missing-leaf refusals.
- Per query cell W = μ⁻² e^(φ/2) 𝔢 (WPF's `W`), so the deciding cells are those of the largest product, not of the
  largest entry 𝔢. Within 0.01, 0.05, 0.1, 0.3 and 0.5 decades of W lie 11, 108, 218, 341 and 384 of the 848 query cells
  (`fbind_cover.npz`). W's own cell is t ∈ [−0.054, −0.023], σ ∈ [0.875, 0.9375], x ∈ [0.8125, 0.875] in PORT-B's
  chart; it is 307th by entry alone. An earlier draft of this section ranked by entry and placed the top in element
  (1,1); that was wrong and `fleaves.py`'s census, which did the same, is superseded.

**What decides W (computed, FLOAT; a re-run of WPF on the same copy with a read-only hook, `scopep_bind.py`, which
reproduced W = 12.471568 to every digit, then `fbmap.py`, `fbscan2.py`, `fbq.py`, `fbq2.py`).**
- *The query cells.* The 218 cells within 0.1 decades of W lie on 125 level-0 leaves, all of element (2,2) and none in
  the copy. The 341 within 0.3 decades lie on 317 leaves of (2,1) and (2,2), none in the copy. The cells wholly on served
  leaves reach W = 10.47 at most, and those partly served 11.30.
- *The face tables they read.* Each entry is a slab maximum over the 24,928 cover cells (`face.FaceTable`). For the top
  30 query cells, the cover cells attaining the dominant tables (𝔟₇ with k_dir^Λ, `FT7L2`, which carries 96 % of
  𝔨_rec^Π at W's cell, and `FT1L2`, `FTh3`) lie on 28, 32 and 12 leaves of (2,1) and (2,2): L0/1723–1726, 1795–1798,
  2379–2382, 2395–2398, 2451–2454, 2467–2471 and 2824–2826 for `FT7L2`. The cover cells within 0.3 decades of those
  maxima lie on 235 leaves, again none in the copy. My recomputation of each table entry matched WPF's to 10⁻¹⁵.
- *The scale s_u.* WPF sets 𝔲₁ := s_u ((k_dir + μ𝔨₂′)/(μ𝔨₂′))^(1/2) with one number s_u for the whole domain, chosen by
  a float scan of the maximum over cover cells (`portrun._scan`, and the same in `entry_pi2` for k_dir). On the stub the
  scan chose 2. On the copy it chose 0.125 for both families: the maximum of log₁₀ 𝔟 is −0.479 there and +0.456 at
  s_u = 2.
- *What sets that maximum at s_u = 2.* All 49 cover cells within 0.3 decades of it meet K₃-hot leaves: 36 hot leaves of
  the seam rows (L0/283–287, 355–359, 640–642, 712–716, 939–943, 1011–1015, 1296–1298, 1368–1372; k3 up to 1.85·10⁷),
  and all 49 fail Σ^Π. Every cover cell that fails Σ^Π (7,480 of 24,928, 30 %; a sample of 200) lies on served leaves.
- *The consistency check.* At W's own cell 𝔨_rec^Π is 96 % the 𝔟₇ term. Going from s_u = 2 to 0.125 multiplies 𝔟's
  u₁⁻¹ term by 16 and divides its u₁ term by 16; W's factor 3.49 needs 12.2 under the square root, which fits a 𝔟
  mostly in its u₁⁻¹ term. The deciding cells' own letters are still the stub's, so the scan is the only route by which
  the copy reaches them.

**The leaves under the W-deciding cells, by name (computed).** At level 0 on this copy they are the 125 leaves of (2,2)
under the query cells within 0.1 decades (chunks 79–83 and 91–95; for instance L0/2395–2399, 2403–2407, 2411–2415,
2467–2471, 2475–2479, 2483–2487, 2499–2503, 2506–2511, 2514–2517, 2846–2850, 2854–2858, 2862–2863, 2867–2871 and
2875–2879), plus the binders' 28 leaves above. The full lists are in `out/fbmap.json`. None will be refined by p1A,
since none is K₃-hot as far as the copy shows, and none is in the copy yet. The seam leaves that set s_u are a separate
set, listed in `out/fbscan2.json`, and p1A refines them.

**A lever with no text change (estimated; [R-SCOPE-P] measured below).** Lemma lem:tl5-hfpi-c1 of chapter 87 (line
10882) takes 𝔲₁ to be "a positive continuous function on D̄", and WPF's own docstring says any s_u is valid. A
continuous s_u(p) is therefore admissible: 0.125 on the seam rows, 2 away from them, joined continuously, with each
cover cell's enclosure of 𝔲₁ taken over the cell. It decouples W's cells from the seam. I expect W to fall back to about
the stub's value at its present top, about 11.93 plus the ax letters, because at those cells only s_u changed. That is
estimated, not measured: W's maximum may move to the transition cells or to served cells. The same 𝔲₁ must then be used
by every consumer that reads C₁^Π, which includes G's adapter (one consistent set, R-T-87 item 15).

[R-SCOPE-P] The stronger statement is lem:tl5-hfxi-choices (87:10307), carried to Θ by lem:tl5-hfxi-theta (g) (87:10390)
and to Π by the remark at 87:11076: the weights are used only through point values and continuity, and functions fixed
before the constants are evaluated, continuous on D̄ and multilinear on each of finitely many closed cells, are
allowed. A constant s_u is such a function, so the cheapest measurement is one F run with the scan replaced by a
constant: R-SCOPE-P ran it (B46su2, 170 CPU-s). W = 11.928498 at s_u = 2 on the 46-chunk copy, the stub's value to every
printed digit, at the same cell as the scan's 12.471568, where the entry falls 3.49-fold, W's factor. The seam cells pay
instead: C₁^Π's cell-over-node ratio at the 645 evaluator nodes rises from at most 1.99 (40 above 1) to 6.85 (160 above
1).

**Is the named-leaf loop right, and how many levels?**
- Yes: W is a supremum over few cells, and those cells sit in identified leaves.
- Whether F needs any level is a budget question, not a pass/fail one (§7.1). A rise ΔW costs about ΔW in the pins while
  ε_* binds, which it does at W-L2's W by 0.094 decades ([R-SCOPE-P] at the evaluator's XSC row; about 0.06 at V0x's).
- One level of letters plus the cheap cpl scalars (T_lo, λ_M,lo, K_rec,0) plus ax costs about 8 × 34 = 270 CPU-s per
  leaf. F does not read ℱ.
- So one level costs 125 × 270 CPU-s ≈ 9.4 CPU-h under the cells within 0.1 decades and the binders, and up to about
  450 × 270 CPU-s ≈ 34 CPU-h with the 0.3-decade sets. A second level under the children that stay on top is about
  eight times that if every child stays on top, and usually much less.
- These leaves are in chunks 52–95, which p1A has not written yet. Once they are served, W at its present cells will
  move by whatever the store's letters do there against the stub's. That is the measurement that decides whether F
  needs a level at all.
- The figure that sets the count is the letters' per-level contraction, which p1A's level 1 measures (§6).

**Does (c) help F?** Possibly; it is unmeasured.
- F's 25,128 chart cells are far smaller than the leaves, and each chart cell carries the whole leaf's width.
- A first-order letter per leaf removes the slope part of that width.
- Measurement: run the letters engine with the jets kept on five of the (2,2) leaves under W's top cells and split each
  letter's width into first-order and remainder. That costs about 100 CPU-s; it needs the production background, which
  is not copyable here, so it belongs to a builder with access.

**Answer for F.** [R-SCOPE-P] (rewritten: m5)
- Route: decouple s_u from the seam rows. The cheapest form is a constant s_u chosen by W itself rather than by the
  bracket maximum: R-SCOPE-P's run B46su2 gives W = 11.928498 at s_u = 2 on the 46-chunk copy, the stub's value to every
  printed digit, at the same cell, in 170 CPU-s. The price moves to the seam cells, whose C₁^Π brackets grow
  (cell-over-node ratio at the evaluator nodes up to 6.85 against 1.99), and G's adapter and H, reading the same 𝔲₁, see
  that while the seam rows stay hot. On the full store, choose the constant by W itself (a scan of W over s_u = 2^k,
  about eight F runs, under 1 CPU-h). Only if the seam rows stay hot and G, reading the same 𝔲₁, needs the small value
  there, a continuous s_u(p) in WPF's port (a builder-day with a reader, no text change). Then F on the full store after
  DONE.json and the post-passes, with the final 𝔰₁ and x (one consistent set).
- If W still exceeds what H's code needs at S5's row once (2,1) and (2,2) are served, one named level under the 125–450
  leaves: 9–34 CPU-h. Two levels at most about eight times that.
- Cost 0.5–35 CPU-h, central about 1. Calendar: the constant-s_u measurement now; F's run within a day of the
  post-passes, about 17–21 Dec; a named level, if needed, one more day.

## 4. Question 3: G, and m1

**Concentration of S_F (computed, FLOAT; `gconc.py`, K = 50 slabs per face).** S_F = Σ_k M_k w_k, with M_k the maximum
over the cells meeting slab k.

| | face | log₁₀ S_F | slabs for 50 / 90 / 99 % | top 1 % of slabs (1) | top 10 % (5) |
|---|---|---|---|---|---|
| stub | outer | 14.5632 | 14 / 32 / 46 | 4.3 % | 20.7 % |
| stub | inner | 14.9518 | 17 / 38 / 47 | 3.4 % | 16.6 % |
| store hybrid, 46 chunks | outer | 16.1617 | 2 / 3 / 31 | 32.4 % | 94.4 % |
| store hybrid, 46 chunks | inner | 15.8591 | 2 / 7 / 40 | 32.6 % | 89.4 % |

S_F is decided by many slabs but by one cell per slab. So it rests on the arg-max cells of 30–40 slabs per face, about
70–90 cells.

**On the store hybrid (computed, FLOAT; `gconc.py` with WPP in the loop over the 46-chunk copy, `glead.py` for the
leaves).** The copy holds chunks c00000–c00045: all 720 leaves of element (1,1) and 660 of (1,2). For the letter names,
37,942 of 174,768 cell-pieces were served (21.7 %) and the rest fell back to the stub (2,006,390 missing-leaf
refusals); the per-cell inputs of m1 fell back everywhere, as they are not built.
- The lead slabs are outer 15, 14, 13 (u ∈ [−4.43, −4.18], v ∈ [2.133, 2.135], depth 6) and inner 8, 7, 6
  (u ∈ [−4.19, −4.18], v ∈ [1.98, 2.09]). Their log₁₀ M_k is 8.07–8.09 (outer) and 7.62–7.63 (inner), against 5.49 and
  5.71 for the stub's leads.
- Each lead cell meets 16 to 32 level-0 leaves. All that set the maximum are K₃-hot: L0/352–359 and L0/712–719 (element
  (1,1), chunks 11 and 23) and L0/1008–1015 and L0/1368–1375 (element (1,2), chunks 33 and 45), k3 1.04·10⁶–1.85·10⁷.
  These are the σ-rows on each side of the (1,1)/(1,2) seam (§6). The outer lead cells also meet the cool leaves
  L0/1016–1023 and L0/1376–1383 (k3 1,790–2,570).
- The outer slabs 0–12 rise 18 to 58 times, and the three checked (10–12) sit on hot leaves too (L0/936–943 and
  L0/1296–1303, k3 1.1·10⁵–8.8·10⁵). The inner slabs other than 6–8 are unchanged.
- Every slab whose cell meets no hot leaf moves by at most +1.9 % (outer) and +3.5 % (inner).

So at level 0, S_F on the served elements is set by the hot leaves' level-0 width, not by their interior. If p1A's
refinement brings the seam rows near the interior, S_F on these two elements returns to within a few per cent of the
stub. Elements (2,1) and (2,2) are unwritten here and unmeasured. WP-PROV's +0.75 decades with element (1,1) served is
probably the same cause, since the (1,1) seam row was in its copy; that is not checked.

**Route and cost (estimated).**
- G costs margin only when ΔS exceeds ΔW + Δ𝔰 + g (§7.1). [R-SCOPE-P] ΔS is the rise of log₁₀(S_F,outer + S_F,inner +
  S_M).
- At level 0, R-WP-PROV and WP-PROV measured S_F +0.75 decades with one element of four served (outer +1.131, inner
  +0.384). [R-SCOPE-P] S_M is 50.6 % of S_F + S_M at the present pin's row (1DA_form_cr1.json); the original's 62 % and
  0.419 were h_selftest's planted row (WPH l.401).
- On the 46-chunk copy S_F's outer face rises 1.60 decades, all of it from slabs on hot leaves. [R-SCOPE-P] The sum of
  the faces rises 1.237 decades and S_F + S_M about 0.96, which h.py prices at ϱ_t −0.96. While the seam rows stay hot,
  G alone exceeds the margin at the present pin's leaf by about 0.2 decade at s = 1.05 (§7.1), before K₃.
- Once they clear, the measured slabs return to within 3.5 % of the stub, so ΔS on elements (1,1) and (1,2) falls to
  about 0.02 at most. Elements (2,1) and (2,2) are unknown. WP-PROV's 0.44–0.75 is an upper guide if its rise has the
  same cause. G then binds only if ΔS exceeds ΔW + Δ𝔰 + g, which on these figures it does not.
- If G must come down, the named leaves under its 70–90 deciding cells cost 270–630 CPU-s per leaf per level. The 270
  covers letters and cpl, since ℋ_m comes from cpl and G reads no ℱ. The 630 covers every addq the planner's R5 runs.
  That is 5–60 CPU-h for 70–350 leaves.
- A whole level of the store (330–1,200 CPU-h) is never needed for S_F.

**m1: G's fifteen inputs and C_P⁰, C_(P,0)⁰ (`wpp.py` line 194, md5 616559af; WPP §2.4).** All seventeen enter
nondecreasingly (WPP §1.3), so upper ends suffice.

| names | what they are | what encloses them | cost |
|---|---|---|---|
| `k1mu` | k₁^μ with α_𝔄^(3,μ,ℵ) | WPF F5, per query cell | a G-side adapter: WPF's per-cell form on G's cells, store letters. About 200 CPU-s per 850 cells, so about 0.7 CPU-h on G's ~10,650 cells |
| `C1`, `krec`, `C1r`, `krecr`, `k2`, `C10`, `krec0` | C₁, 𝔨_rec, C_(1,ϱ), 𝔨_rec^ϱ, k₂, C_(1,0), 𝔨_rec^0 with index ℵ | WPF F7, F8 | same adapter, same run |
| `zfr` | 𝔷 | PORT-B G1, letter-free, PROVED | negligible |
| `CP0`, `CP00` | C_P⁰, C_(P,0)⁰ | PORT-B item 4, C_P⁰ per cell, letter-free | negligible |
| `f0`, `f1` | 𝔣₀, 𝔣₁ (87: 5825–5826) | not built; letter-free in ϰ₀ (PORT-B item 4), \|T\|, ‖𝒞_(·0)‖, z̲, c | a port, about 1–2 builder-days; negligible CPU |
| `f2o`, `f2i` | 𝔣₂^o, 𝔣₂^i (87: 6394–6399), branch on c/z̲² + 1/z̲ ≤ 2 | not built | the same port; the branch test must be decided per cell by outward bounds, taking 𝔣₂ (≥ both, 87:6398) where undecided; [R-SCOPE-P] all three carry Ω̂, enclosed per cell |
| `xpsi`, `xpsiq` | 𝔵^ψ = x·R22 and 𝔵^ψ_q = 1 − 1/fx, per case | WP-H's choice with WP-D's k₃ | scalars; they move with K₃, so with 𝔰₁ (§6) |

Builder effort is 3–4 days in all, with a reader. CPU is at most 1 CPU-h per run.

**Answer for G.**
- G's route is p1A's own refinement of the seam rows, which costs nothing extra. Then build m1 (3–4 builder-days,
  ≤ 1 CPU-h a run) and run G on the full store.
- If G still binds after F, use named leaves under the 70–90 deciding cells (5–60 CPU-h, one or two levels).
- If the seam rows stay hot at level 5, G cannot certify by any route of its own. The fix is then K₃ on the strip
  (§6, §9), the same condition as 𝔰₁.
- Calendar: m1 is ready by about 17 Dec; G's run follows the post-passes (about 16 Dec).

## 5. The coordinator's candidates, ranked

Each candidate states its gain for E's demand, its status, its cost to build and what was measured. They are in order of
value.

1. **Vertex bound in cpl (cluster-aware, P-F7b carried over).**
   - *Status:* provable by P-F7b's own argument. λ_max of an affine symmetric family is convex, so its maximum over the
     box is at a vertex. Weyl's inequality bounds the rest by the spectral norm of the order-≥2 part plus the radius,
     which the Perron root of the entrywise majorant bounds. Operator norms follow through cpl's dilation, and the
     Gram bound (M) through ‖M(δ)‖.
   - *Gain (computed, FLOAT, §1.5):* B_2_3 29.2 % → 0.60 % at (t, σ) 2⁻⁷ and 16.7 % → 1.6 % at x 2⁻⁴; B_1_3 3.9 % →
     0.5 %; B_0_3 1.03 % → 0.27 %. Without it the fine tier costs 4–30 times more.
   - *Build:* `sym_top`, `opnorm_top` and `gram_top` variants with rigorous vertex eigenvalues (a float eigen-
     decomposition plus a residual bound, as WP-CPF does). Two builder-days and one reader-day. Its CPU is negligible
     against the jets.
   - *Measured:* yes, the prototype `vert.py`, FLOAT, B branch only. M's Gram bound was not prototyped.

2. **The rate trade (uniform s on V0x).**
   - *Status:* PROVED implication (§1.4); costs in the pins 0.040 decades per 1 % (FLOAT).
   - *Gain:* E stops being pass/fail. At s = 1.05 the fine tier takes 1 % and the couplings 8.6 %; at s = 1.10, 2 % and
     15–20 %. This is what makes route (b) affordable.
   - *Through H:* E's cost adds to F's and G's (§7.1). R-T-87 item 15 requires one consistent set, so s is fixed before
     E's run and used unchanged by F's W, G and H.
   - *Rates on level-0 or level-k enclosures:* impossible at levels 0–1 (§2 (d)).
   - *A mixed setting:* a re-fit (R1c's program on WP-D's data) instead of a uniform s. The possible gain is modest; it
     is worth trying only after the enclosures exist, since R1c's re-fit is always feasible.
   - *Build:* nothing; the rates are exact PL times s.

3. **Anisotropic enclosures on E's own cells (route (b); "node values plus a remainder" is its weak form).**
   - *Gain (computed, FLOAT):* x costs about 1 % at 2⁻⁴ for B_0_3 under the vertex bound, against 26 % for using a
     level-0 leaf. n_x is 16–32 [R-SCOPE-P] (8–16 in the original; at 16 pieces B_0_3 costs 1.04 % with (t, σ)
     negligible and 2.06 % at a median cell's (t, σ) size, against a 1 % fine tier at s = 1.05), against WP-CPL's
     assumed 100.
   - A node value plus a Lipschitz-type remainder, λ_max(A(c)) + Σ‖A_i‖ + ‖R‖, is never below the vertex bound and
     costs the same jets. Run as the vertex bound instead, the per-cell cost for WP-PROV's 3,233 cells or V0x's 26,713
     is in §2 (b).
   - *Build:* a driver that maps each (u, v) cell to WP-D chart boxes (storeprov's `from_uv` is the model), batches
     cells and x-pieces through `cell_quantities`, writes a provider file R2 reads, and splits failing cells. Two to
     three builder-days and a reader.

4. **Sharing across consumers and with WP-B.**
   - *E's lower ends and √c Ω̂³ are letter-free.* E_o,0 = cΩ² = |T|²/4, E_i,1 = Ω², E_i,3 = 2Ω²z, E_o,3 = 2Ω²z̄ and
     √c Ω̂³ = |T|Ω²/2 are all built from PORT-B's letter-free quantities (|T|, c, the weights z, z̄). A port-style bound
     encloses them cheaply.
   - The gain is small: the fine tier's jets are paid for the B rows anyway, and these ends already stay within about
     1 % on a level-0 box. ("Letter-free" here means built from background quantities with no letters: c, Ω and the
     weights z, z̄.)
   - *ℋ_m* is shared by E and G. E's ℋ budget is a factor of at least 46, so G's demand alone sets ℋ's resolution.
   - *F's and G's leaves.* F's deciding leaves are in elements (2,1) and (2,2); G's lead cells at level 0 are on the seam
     leaves of (1,1) and (1,2). E's tight cells are spread over all four elements, so overlap is incidental.
   - *The seam rows are shared by everything.* At level 0 they set 𝔰₁, carry G's whole rise and, through the global
     s_u, F's whole rise. Clearing them (p1A) or isolating them (a continuous s_u(p) for F) is the one piece of work
     that helps all three. It does nothing for E's supply, whose tight cells are not on the strip (30 of 2,671).
   - *WP-A's preflight* can only order E's work. The per-cell budgets of §1.3 already do that.

5. **Identities in the couplings.**
   - *Already exploited:* E_o,2 ≡ E_o,0 and E_i,2 ≡ E_i,1 (cpl writes them so), so E's eight lower ends are six.
   - *Found:* B_0_2 and B_1_2 agree to 10⁻¹² relative at all twelve near-points (computed), so it is an identity to
     rounding, presumably the w± symmetry of `Bp0` and `Bm0`. Their enclosures differ by up to 0.7 %, so once the
     identity is proved one enclosure (the smaller) serves both. Their shares are at most 0.03, so the gain is nil.
   - *kron(S, I₁₅):* the vertex bound already handles the 15-fold clusters. An explicit block reduction would give the
     same.
   - *Gram/PSD, |G_ij| ≤ (G_ii G_jj)^(1/2):* **does not apply.** At the 1A tightest point B_0_3 = 0.373 exceeds
     (B_0_0·B_3_3)^(1/2) = 0.056, so the 90 × 90 bulk form is not positive semidefinite. Its diagonal blocks have large
     negative eigenvalues.
   - *Identically zero or exactly known combinations:* the couplings vanish at the seed (item 9).
   - *Which of the 43 upper ends and 6 lower ends could be formed from fewer or tighter quantities:* the decisive set is
     B_0_3, E_o,0 and E_i,3. The secondary set is B_3_3, √c Ω̂³, B_1_3, E_i,1 and B_2_3. The other 41 may be loose by
     the factors of §1.3.

6. **The blend-strip pattern.**
   - *E:* no gain. E's tight cells are not on seams (§1.6), and the level-0 excess that matters to E is size, not
     seams.
   - *K₃ and 𝔰₁:* decisive (§6). The hot set at level 0 in the copy is 160 of 1,400 cells, exactly the σ-row on each side
     of the (1,1)/(1,2) seam: 5 t-columns × 16 x × 2 rows, k3 4.3·10⁴–1.85·10⁷, against an interior median of 1,383 and
     maximum of 2,568. [R-SCOPE-P] In element (2,1), not in the copy, the interior maximum is 6,788.6 (§6 M0), and that,
     not the strip, sets K₃ once the strip clears.
   - These are R-WP-GF's 152 blend-strip cells, now 160 with eight more cells written.
   - The strip v ∈ [1.9625, 2.0375] has finite width (0.075 in v), so two cases follow:
     - If k3 is large inside it, refinement cannot clear it, and the hot count grows about eightfold per level.
     - If k3 is large only on cells straddling its edges, splitting at v = 1.9625 and 2.0375 clears it.
   - p1A's level 1 decides which, for free.

7. **Chebyshev/Bernstein range bounds and Chebyshev models (Brisebarre–Joldes).**
   - *Status:* standard and provable.
   - *Gain:* at E's own cell size the excess is already second order (≤ 0.6 %), so there is little to gain.
   - At level 0 the remainder dominates (207 % for B_0_3 under the vertex bound). A higher-degree Chebyshev model would
     cut it only if the whole jet pipeline ran in Chebyshev arithmetic.
   - Bernstein bounds on the existing order-3 polynomial part tighten the polynomial's range, not the radius.
   - *Build:* weeks. **Will not help within the calendar.**

8. **Hansen's monotonicity test.**
   - *Status:* standard.
   - *Gain:* nil for the decisive inputs. B and M are norms, λ_max of matrix models, which are not differentiable at the
     15-fold clusters, and entrywise monotonicity does not pass to the norm.
   - The scalar lower ends are already within 0.1 % at E's cell size.
   - The Taylor model's radius gives no derivative bound, so applying the test needs another pass.
   - **Will not help.**

9. **Seed cancellation.**
   - *Status:* plausible.
   - *Gain:* the couplings vanish for the seed, so forming them from F − seed would cut the dependency width at coarse
     levels. The couplings are in the coarse tier with an 8–20 % budget, so the value is low.
   - *Build:* high. Unmeasured.

## 6. Question 4: the measurement plan for p1A's level 1

p1A had 51 of 96 level-0 chunks at 23:50 UTC on 12 Dec, about one chunk every 11.5 minutes, so level 0 ends about 08:30
UTC on 13 Dec (estimated). [R-SCOPE-P] (9.3 minutes a chunk from c00050, 23:44:55 UTC, to c00060, 01:17:56 UTC on 13
Dec, so level 0 ends about 06:30–07:00 UTC.) Level 1 is then the children of the hot leaves:
- about 320 hot leaves: the 160 measured here plus the matching rows of elements (2,1) and (2,2) ([R-SCOPE-P] (2,1)'s
  top σ-row confirmed hot on the 60-chunk copy);
- so about 2,560 children in about 80 chunks;
- about 17 CPU-h, and about 18:00 UTC on 13 Dec with two workers (estimated).

All reads below are on complete chunks copied out of p1A by their sha256, never on the run.

**M1. K₃ in the seam rows (read only, under 1 CPU-s).**
1. For every level-1 child, take k3_1A (raw and stored) and the parent's.
**M0. K₃ on every complete chunk, now (read only, seconds). [R-SCOPE-P] (new: M1)** For every complete chunk, all four
elements, form k3 from the stored letters with k3b at each candidate row's (μ, θ, s_flat), and report per element the
hot count and the largest non-hot k3. On chunks c00000–c00059 (copied 13 Dec 01:13 UTC) the largest non-hot k3 is
2,472.5 in (1,1), 2,568.3 in (1,2) and **6,788.6 in (2,1)** (L0/1791, t ∈ [0.539, 0.898], σ ∈ [0.474, 0.684],
x ∈ [−0.125, 0]; 6,803.9 at the case row's s_flat 3·10⁻⁴), median 2,309.9 there. 99 non-hot (2,1) leaves exceed the
case's 2,749.65, 42 exceed RIG-LIE2's L = 3,791.25 and 34 exceed 1.08 L. p1A's `thr` rule never refines them, so the
finished store's K₃ at θ = 11/16 is at least 6,788.6 whatever the seam rows do. (2,1)'s top σ-row (its seam with
(2,2)) is hot: 40 of its first 360 leaves, k3 3.3·10⁵–1.85·10⁷.

**M1. K₃ in the seam rows (read only, under 1 CPU-s).**
1. For every level-1 child, take k3_1A (raw and stored) and the parent's.
2. Classify the child as inside the strip (its v-range within [1.9625, 2.0375]), straddling an edge, or outside.
3. Report, per class, the child/parent ratio of k3 and the count still ≥ 21,332.

The reader checks the classification against the boxes and that the ratios use `_raw`, not min(own, parent).
- **If inside-strip children fall less than about fourfold,** they will not clear by maxlev. [R-SCOPE-P] Fourfold per
  level is the slowest rate that clears the worst leaf (1.85·10⁷ to 21,332, a factor 867 ≈ 4^4.9) by level 5, so slower
  contraction does not by itself mean the strip is hot inside. A point evaluation of k3 inside the strip, as RIG-LIE2
  evaluates its points, decides that. If it is hot inside, the K₃ pass grows about eightfold per level and 𝔰₁ falls
  about 5,040-fold. Stop and take it to WP-GF and H before any spend on E.
- **If only straddling children stay hot,** splitting at the strip's edges clears it.
- **If all clear,** K₃ is still at least the largest non-hot leaf of the cover, 6,788.6 in (2,1) so far (M0).
  [R-SCOPE-P] The original read "a cleared leaf may sit anywhere below 21,332, that is up to 8.3 times the interior
  maximum … One or two more K₃ levels in the strip (retol to about 2,600 there) would protect 𝔰₁". 2,600 is below
  RIG-LIE2's proved L = 3,791.25, and the leaves that set K₃ are (2,1)'s interior, not the strip. The lever is wpd.py's
  own `retol 0.08` (lines 736–750, LREF['1A'] = 3,791.25), which refines every leaf of the cover above 1.08 L = 4,094.6;
  or K₃ is kept and x re-chosen, which an evaluator run as SCOPE-R's measures in minutes. That is a decision for WP-D
  and H at DONE.json, before the post-passes.
`_raw` by letter, as quantiles. These are seam leaves, so they bias toward the hardest leaves and give a floor on the
contraction. The reader checks the pairing of child and parent ids and the sha256 of each copied chunk.

**M3. Couplings and ℱ on level-1 chunks (about 30 CPU-min per chunk of 32 cells).** Copy two level-1 chunks and run
cplmod's addq and cpf2 on the copies (WP-PROV §7.5, R5's accepted modules), never in the run. Report child over parent
for M_m, B_k_l, ℋ_m and ℱ_m. The reader checks the module md5s (cpl 2d86d7dd, cpf2 c097ac5a) and that the copies, not the
run, were written.

**M4. The smallest extra measurement: one named level on about 20 interior leaves (20 × 630 CPU-s ≈ 3.5 CPU-h).**
1. Choose the leaves:
   - five of the (2,2) leaves under F's top cells (§3), for instance L0/2395, 2397, 2467, 2469 and 2485;
   - five under G's lead arg-max cells once the seam rows are refined. Before that G's leads are the seam leaves
     themselves, which p1A refines anyway; at the stub they lie in element (2,2) (around L0/2456–2463, 2480–2487,
     2816–2823 and 2840–2847);
   - ten under E's tightest cells. These come from `ebud_1A_V0x.npz`'s argmin boxes through storeprov's `from_uv` with
     x ∈ [−1, 1], restricted to x-pieces near the cells' x maxima.
2. Use R-WP-PROV's fixed planner (`code_fix/prov/planner.py`): `--leaf LEV,IDX` for each, into a new OUTDIR outside the
   run, on a copy of the store taken after DONE.json.
3. Run the workers and every addq (R5) on the copy.
4. Read child over parent for every letter and quantity, and re-run F, G and E's budget on the copy.

The reader checks:
- that the plan passes the provider's tiling check;
- that OUTDIR is new and outside S/wpdp;
- that R5's module md5s were used;
- that children store min(own, parent);
- that the before/after figures come from the same provider code (md5).
- [R-SCOPE-P] A named level also needs the owner's refine-named step, which R-WP-PROV records as not written (§3 step 4;
  m7, m8). Inside wpd.py it would move the md5 the provider pins for L4, so it must be a separate program importing
  wpd's `write_level`, `bisect` and `flags`, with DONE.json renamed aside as `retol` does. It is a builder task (§7.3
  task 10).

This is the only measurement that tells how many levels F and G need on the leaves that decide them, and whether
level-2-equivalent couplings meet the coarse tier's 8–20 %.

**M5. The vertex bound's x-cost on production data (builder, about 1 CPU-h, after task 1).** On the ten E cells of M4,
compute the fine tier with x in 4, 8, 16 and 32 pieces. Report each decisive input's excess over the 32-piece value and
the resulting λ under V0x·s. This fixes n_x, the largest unknown in E's cost.

## 7. Question 5: recommendation

### 7.1 The single budget (estimated, FLOAT) [R-SCOPE-P] (rewritten: M2; the original's table is withdrawn)

H's ε̄ = min(ε_cl, ε_*), with ε_cl = 0.1/(K_c(S_F + S_M)) and ε_* ∝ 𝔰₁/W. To first order, at a row where ε_* binds:

m ≈ m_row − 4.0·(s − 1) − max(ΔW + Δ𝔰_ε, ΔS − g) − Δ_ϱ(K₃) − a

- m_row is element (2,1)'s margin at the row, a ϱ-margin (ϱ_21 = ϱ_t/10^2.187 against B₃; R-PREFLIGHT). With R-PHI-C's
  allowance it is 0.964 at the present pin's leaf on V0x (W-L2); 0.41 at RC7cr's rule row on the evaluator's rates
  (W-L2; V0x not run) and 0.51 in R-PREFLIGHT; 1.20 at the same-floor row; 2.09–2.23 on PREFLIGHT's front. SCOPE-W's
  corrected plan picks the row on the front from S5's margin.
- 4.0·(s − 1) is the rate margin (§1.4).
- ΔW is F's rise in W over W-L2's proved W, the ax letters (0.0075–0.106 at level 0, WP-AX) included.
- ΔS is the rise of log₁₀(S_F,outer + S_F,inner + S_M). S_F is the sum of the two faces (87:4619). S_M is 50.6 % of
  S_F + S_M at the present pin's row (1DA_form_cr1.json: 4.393·10¹³ against 4.296·10¹³); the 62 % of the original was
  h_selftest's planted row.
- g is how far ε_* binds below ε_cl: 0.094 at the evaluator's XSC row (W +0.1051 against 𝔰_*'s 0.011), about 0.06 at
  V0x's present-pin row (W +0.0736).
- Δ𝔰_ε and Δ_ϱ(K₃) are K₃'s effects through 𝔰₁ in ε^♯, η₀^♯ and ϱ^♯ (eq:appc-budgets) and through the re-choice of x.
  SCOPE-R's k3run measured the net: ϱ −0.0945 and f −0.0010 for K₃ × 1.382 at (1, D_A), and ϱ −0.147 for × 1.235 at
  (1, D*). The cost is on ϱ, about 0.7–1.6 decades per decade of K₃, so Δ𝔰_ε is small and Δ_ϱ is not.
- a is everything else (ϖ′ fully served; the couplings into F, small at level 0).
- h.py on the case file (FLOAT; R-SCOPE-P's h/hruns.sh) measures two responses directly. S_F's face-sum rise of 1.237
  costs ϱ_t 0.96 whether or not W rises (the closing branch binds; 1.31 on the outer face alone). W +0.543 alone costs
  ϱ_t 0.29 and f 0.50, and moves the pick to θ = 0.625. WP-PROV's state costs 0.52 on the face sum, not 0.86.

K₃ is at least 6,788.6 on the finished store whatever the seam rows do (§6 M0), 2.47 times the case's 2,749.65, unless
`wpd.py retol 0.08` is run; RIG-LIE2 proves K₃ ≥ 3,791.25 in any case. So Δ_ϱ(K₃) is about 0.26–0.63 with K₃ kept and
about 0.06–0.10 near 1.08 L (SCOPE-R's KL and K8 rows), both estimated.

| setting (present pin's leaf, m_row 0.964, s = 1.05) | m (decades, estimated) |
|---|---|
| F at level 0 (ΔW 0.55–0.65), seam rows cleared, K₃ ≥ 6,788.6 kept | about −0.2 to +0.2 |
| F with s_u decoupled from the seams (ΔW 0.01–0.11, the ax letters; a constant s_u = 2 left W at the stub's value exactly on the 46-chunk copy), seam rows cleared, K₃ kept | about 0.0–0.5 |
| the same, K₃ brought near 1.08 L by `retol 0.08` | about 0.55–0.7 |
| seam rows still hot (ΔS ≈ 0.96 on the 46-chunk copy), before K₃ | about −0.2 (h.py) |
| any of these on PREFLIGHT's front rows (m_row 2.09–2.23) | 1.1–1.3 more |
| s = 1.10 instead of 1.05 | 0.2 less |

The levers trade as follows:
- E's s costs 0.04 decades per 1 %.
- Decoupling F's s_u from the seam rows removes the level-0 ΔW of 0.544 (measured: a constant s_u = 2 returns W to the
  stub's 11.928498 on the 46-chunk copy; h.py prices that ΔW at ϱ_t 0.29 and f 0.50 at the case row, the pick moving to
  θ = 0.625).
- `retol 0.08` is worth about 0.2–0.5 decades of ϱ against keeping K₃ ≥ 6,788.6, at a cost not yet measured.
- One F level is worth roughly 0.1–0.3 decades of ΔW at a cost of hours.
- The row is worth 1.1–1.3 decades (the front against the present pin's leaf), at the cost SCOPE-W's C2 states.

So the order of decisions is K₃ and the seam rows first, then S5's row, then s, which sets E's resolution. s is chosen
by H's code at that row with the final K₃, W and S_F; this table is a guide and sets nothing.

### 7.2 Route per consumer [R-SCOPE-P] (rewritten: M1, M3, m1)

| consumer | route | CPU-h (estimated) | when |
|---|---|---|---|
| E | (b) with the vertex bound, fine tier on V0x's cells with x in 16–32 pieces, coarse tier at 2⁻⁶, s chosen by H's code at the row S5's margin picks, R2, split failures | 390–4,100, central 1,100 (s = 1.10, n_x 16) to 1,400 (s = 1.05, n_x 24) | enclosures from about 17 Dec as cores free (they need neither s nor the store); done about 29 Dec–1 Jan central |
| F | a constant s_u chosen by W (s_u(p) only if the seam rows stay hot and G needs the small value there); F on the full store with the final 𝔰₁ and x; one named level under the 125–450 (2,1)/(2,2) leaves only if H's code needs it | 0.5–35, central 1 | the constant-s_u measurement now; F's run about 17–21 Dec |
| G | build m1 (Ω̂ among 𝔣₂'s inputs); level 0; named leaves under the 70–90 arg-max cells if it binds | 1–60, central 3 | m1 by about 17 Dec; G's run about 17–21 Dec |
| K₃ | read now from every complete chunk at each candidate row's θ; at DONE.json (thr), before the post-passes, `wpd.py retol 0.08` or K₃ kept with x re-chosen (WP-D and H) | the read is free; the retol pass is unmeasured (tens of CPU-h by the level-0 counts; WP-D's model, which overstates it, 257–394 core-h of letters) plus the post-passes on its new leaves | decision about 14 Dec |
| S5 | SCOPE-W's row 5 on s1C_r's two cores, with the data checks; its margin picks the row | 30–125 (SCOPE-W's; not in the total), 4–12 GB | from about 14 Dec 19:00–21:00 |
| H | closing chain and re-pin on the one consistent set at S5's row (R-T-87 item 15) | about 5 | after R2 |
| measurements M3–M5 | §6, on cores S5 does not hold; M4 needs the owner's level writer (§6 M4) | about 5 | 15–18 Dec |
| **total** | | **about 400–4,200, central about 1,100–1,450** (about 4,500 with two full F levels; excluding S5, p1A's post-passes and a K₃ pass) | |

### 7.3 Builders' tasks, in order, each with what its reader must check [R-SCOPE-P] (reordered: M1, M3; the readers' checks of SCOPE-P's tasks kept)

1. **Now, read only: K₃ from every complete p1A chunk** (§6 M0), all four elements, at each candidate row's (μ, θ,
   s_flat), with k3b from the stored letters; and the constant-s_u F measurement (§3).
   - *Reader:* chunk sha256s; that k3b reproduces the stored k3_1A at the run's constants; may_1A used.
2. **Vertex bound in cpl (B blocks, operator norms, Gram/M).**
   - *Reader:* that the lemma (convexity at the eight vertices plus Weyl with the order-≥2 majorant and the radius) is
     stated and proved; that every vertex eigenvalue is outward-rounded; that the selftest's negative control fails; and
     that on the 27-point sets of WP-CPL §4.1 the new bound never falls below a point value and reproduces `vert.py`'s
     B_2_3 0.60 % at 2⁻⁷ to within float noise.
3. **E's per-cell driver (route (b)).**
   - *Reader:* that each (u, v) cell maps outward into chart boxes covering it (strip to u* included, WPE §6 condition
     1); that no box straddles x = 0; that each cell's end is the maximum (or minimum) over every piece meeting it; that
     R2's input names, shapes and units match WPE-K's provider; that a failing cell is split by Lemma 3 and its earlier
     passes kept; the CPU per box against §2 (b); and n_x = 16 as the default, with failures left to the split pass.
4. **M1 and M2 at p1A's level 1 (read only).**
   - *Reader:* chunk sha256s, `_raw` use, the classification by the strip's edges, the K₃ decision rule of §6 as
     corrected, and the point-value check of k3 inside the strip.
5. **G's m1 adapter and the 𝔣 port.**
   - *Reader:* that WPF's per-cell forms are evaluated on G's cells with the store's letters; that 𝔣₀ and 𝔣₁ match the
     text at 87:5825–5826; that 𝔣₂'s branch is decided by outward bounds or 𝔣₂ itself taken (87:6398), with Ω̂
     enclosed per cell; monotonicity (WPP §1.3); and a selftest against WPP's evaluator values at the validation nodes.
6. **s_u for F, used by every consumer that reads C₁^Π.**
   - *What:* first a constant s_u chosen by W itself (a scan of W, not of the bracket maximum, over s_u = 2^k); only if
     the seam rows stay hot and G needs the small value there, a positive continuous function: the scan's value on
     the seam rows, 2 elsewhere, joined linearly across a band of cover cells; each cover cell's 𝔲₁ and 𝔲₁⁻¹ enclosed
     over the cell. A constant s_u = 2 already returns W to the stub's value on the 46-chunk copy (§3).
   - *Reader:* that 𝔲₁ is positive and continuous on D̄ and fixed before the constants are evaluated
     (lem:tl5-hfxi-choices, 87:10307; lem:tl5-hfpi-c1); that each cell's upper end of 𝔲₁ and of 𝔲₁⁻¹ uses the
     function's maximum and minimum over the closed cell, outward-rounded; that the same 𝔲₁ reaches G's adapter and H;
     and W on the 46-chunk copy beside 12.471568 with the same provider md5.
7. **At DONE.json (thr), before the post-passes: the K₃ decision** (WP-D and H): `wpd.py retol 0.08` over the whole
   cover, or K₃ kept and x re-chosen by an evaluator run as SCOPE-R's.
   - *Reader:* K₃ read only with DONE.json complete and no hot leaf (R-WP-PROV step 1a); for retol, wpd's own command
     (DONE.json renamed aside), and the post-passes extended to the new leaves.
8. **S5 on s1C_r's two cores from about 14 Dec 19:00–21:00** (SCOPE-W's corrected plan, row 5), with the data checks.
9. **E's enclosures, as soon as tasks 2–3 pass and a core is free.** They read neither the store nor K₃, and
   λ_P(s) = λ_P(1)/s exactly, so they do not wait for s.
   - *Reader:* the rates' md5 (V0x), the provider's md5, every cell's enclosure from task 3's driver.
10. **M3 and M5** on cores S5 does not hold; **M4** once the owner's level writer exists (§6 M4). *Reader:* as in §6.
11. **After the post-passes: F and G on the full store, K₃ per row; S5's margin picks the row; H's code solves for s
    there.**
    - *Reader:* that one store digest, one rate set and one leaf are used throughout (R-T-87 item 15), and that m is
      computed by H's code at that row, not by §7.1's arithmetic.
12. **R2 at V0x·s on all 26,713 cells, then splits.**
    - *Reader:* zero failing pieces, the rates' md5, the provider's md5.
13. **F's or G's named level, if task 11 calls for it** (F: the 125–450 leaves of (2,1) and (2,2) in §3).
    - *Reader:* the planner's tiling check and the before/after W on the same code.
14. **H's closing chain and re-pin on the one consistent set.**
    - *Reader:* R-T-87 item 15; every certificate re-held after any refinement.

### 7.4 Calendar [R-SCOPE-P] (rewritten: M3; estimated; this machine, at most 96 CPU-h a day, less while other agents run)

| when | what |
|---|---|
| now to about 06:30–07:00 UTC 13 Dec | p1A's level 0 (two workers; 9.3 minutes a chunk lately). s1C_r holds two threads until about 19:00–21:00 UTC 14 Dec |
| 13 Dec | the K₃ read on every chunk (free); p1A's level 1 (about 18:00–20:00 UTC); M1 and M2 that evening; builders on tasks 2, 3, 5 and 6 (no production CPU) |
| about 14 Dec | DONE.json (thr) or further K₃ levels; the K₃ decision (task 7) before the post-passes |
| from about 14 Dec 19:00–21:00 | S5 on s1C_r's two cores, 30–125 CPU-h, about 1–2 days (to about 15–17 Dec) |
| about 14–20 Dec | p1A's post-passes, 125–240 CPU-h, cpl and cpf2 serial (SCOPE-W, R-SCOPE-W m8), plus a retol pass if chosen |
| from about 17 Dec | E's enclosures on the cores S5 frees, about two cores until the post-passes end, then four |
| about 17–21 Dec | F and G on the full store; the row from S5; s from H's code (task 11); M3 and M5 beside |
| to about 29 Dec–1 Jan | E's enclosures, central 1,100–1,400 CPU-h |
| about 1–5 Jan | R2, splits, H's closing chain and re-pin, readers |

**Central completion about 1–5 Jan. Optimistic about 24 Dec. Pessimistic February.**

If M1 shows the strip stays hot, nothing here certifies (1, D_A). The smallest change is outside E, F and G:
- a blend whose third derivative is bounded in the strip, or a strip-specific K₃ bound (WP-GF);
- or, if the hotness is from straddling, cells split at the strip's edges.

If the whole calendar must shrink, the next smallest changes are these:
- a larger s (each 1 % buys margin for E at 0.04 decades), which S5's front row makes more affordable;
- sharing the jets across a cell's x-pieces in the driver. The (t, σ) part of the background's Chebyshev evaluation is
  common to them, and that could halve the fine tier.

## 8. Proposed text changes

None. Specifically:
- The rate margin is a choice of admissible rates under def:tl5-hf-rates. R2 on the enclosures proves it.
- The per-group budget (§1.4) is planning, FLOAT, and appears in no certificate.
- The vertex bound is a lemma of the enclosure code (WP-CPL's, as P-F7b is WP-CPF's), not of chapter 87.

The chapter at reader/chapters/87-ten-l5.md now has md5 102eaeba. The reports cited read 134adfed. I checked no line
numbers against the new file beyond def:tl5-hf-rates (about line 3878) and eq:tl5-hf-bn (about line 4268).

## 9. What is left open

1. **𝔰₁ and K₃:** whether the seam rows clear under refinement, and where the cleared leaves stop (§6 M1). [R-SCOPE-P]
   Whatever they do, K₃ is at least the largest non-hot leaf of the cover, 6,788.6 in (2,1) so far (§6 M0), unless
   `wpd.py retol 0.08` is run; what that pass costs is unmeasured. This is the largest term in §7.1.
2. **n_x for the fine tier on production data** (§6 M5). [R-SCOPE-P] The 16–32 here comes from one point of the
   provisional background (8–16 in the original; m1 of R-SCOPE-P).
3. **The vertex bound for M's Gram norms** was not prototyped. The coarse tier's 8–20 % assumes the standard bound at
   2⁻⁶ (M_0 about 7 % with true variation, FLOAT).
4. **The letters' and couplings' per-level contraction on interior leaves** (§6 M3, M4). This sets F's and G's level
   counts and checks the coarse tier.
5. **G on the full store:** S_F with all four elements served, and S_M's response. Also whether S_F returns to the
   stub's spread once the seam rows are refined: measured here only at level 0, where three hot-leaf slabs per face
   carry 89–94 %.
6. **W with all 96 chunks:** W's deciding cells and their binders are all in chunks 52–95, unwritten in the copy, so
   W on the full store is unmeasured. [R-SCOPE-P] Under a constant s_u = 2 W falls to the stub's value exactly on the
   46-chunk copy (R-SCOPE-P run B46su2, 11.928498); under a continuous s_u(p) it is unmeasured.
7. **The per-group budget is first order.** At s = 1.10, with inputs at 20–30 %, the degree-5 terms of 𝔒 make it
   optimistic. Only R2 on the actual enclosures settles a cell.
8. **The production jets' cost per box** (8 CPU-s is WP-CPL's estimate) and the gain from sharing them across x-pieces.
9. **Whether B_0_2 ≡ B_1_2 is an identity.** It is of no consequence for E.
10. **The FLOAT margins of W-L2 and WPE-K** used in §7.1. Every pin there is FLOAT, and the certification is H's run on
    the one consistent set.

## 10. Runs and files

Every job ran alone under `run.sh`: autogroup 10, oom_score_adj 800, nice 19, one thread, a free-memory check above
4,000 MB, and a timeout of 5,900 s. CPU was measured by `cpurun.py`.

| job | CPU-s | VmHWM MB | output |
|---|---|---|---|
| F hybrid on the 46-chunk copy (WPF, WP-PROV's setting) | 200 | 437 | `w/cons/wpf/out/wpfrun_s1_A*.{json,npz,log}` |
| `ebud.py 1A cov_1A_cand_1A_VL4~kc_x1.npz 1.01` | 155 | 172 | `out/ebud_1A_V0x.npz`, `out/ebud_an.json` |
| `aniso.py` | 123 | 631 | `out/aniso_1A.json` |
| `ebud2.py` | 144 | 177 | `out/ebud2_1A_V0x.npz` |
| `vert.py` | 3 | 207 | `out/vert_1A.json` |
| `fleaves.py … 0.3` (ranks F's cells by entry, not W: superseded) | 1 | 52 | `out/fleaves_0.3.json` |
| `gconc.py` (stub and store hybrid) | 443 | 366 | `out/gconc_1A.json` |
| `glead.py` (leaves under G's lead cells) | 0.3 | 49 | `out/glead_1A.json` |
| F hybrid again with the read-only hook (`w/cons/wpf/wpfrun_w.py` calling `scopep_bind.py`); W = 12.471568 reproduced | 182 | 450 | `out/fbind/`, `w/cons/wpf/out/wpfrun_s1_A_W.json` |
| `fbmap.py`, `fbscan2.py`, `fbq.py`, `fbq2.py` (F's binders, the s_u scan, W by served status, leaves by depth) | 3 | 72 | `out/fbmap.json`, `out/fbscan2.json` |
| small analyses (cell sizes, K₃ census, budgets) | < 20 | < 300 | `out/ecell_ts*.npz` |

The total is about 1,270 CPU-s, about 0.35 CPU-h. My files take 23 MB.

| file (S/scopep/) | md5 |
|---|---|
| ebud.py | cbdff5fe |
| ebud_an.py | 9ae83aca |
| ebud2.py | 7eb61f05 |
| aniso.py | 3c2ffa6e |
| vert.py | 5104950d |
| fleaves.py | bce952b1 (73ae0e0b at its first run, which failed on the threshold's format) |
| gconc.py | 66314d44 |
| out/ebud_1A_V0x.npz | 652639dd |
| out/ebud2_1A_V0x.npz | 47113115 |
| out/aniso_1A.json | c0c4ce0b |
| out/vert_1A.json | 798968af |
| glead.py | 6516a23a |
| scopep_bind.py | 13b50ae2 |
| w/cons/wpf/wpfrun_w.py (wpfrun.py with the hook and new output names; nothing else changed) | a8124043 |
| fbmap.py | f90b9dad |
| fbscan2.py | d5e34239 |
| fbq.py | ec71336e |
| fbq2.py | e0673c43 |
| out/ebud_an.json | c3a94ce6 |
| out/gconc_1A.json | a7029d9e |
| out/glead_1A.json | b688d472 |
| out/fleaves_0.3.json | 51fb6e85 |
| out/fbind/fbind.json | 53a1a2d4 |
| out/fbind/fbind_cover.npz | c32896f6 |
| out/fbmap.json | 8d9dbfa8 |
| out/fbscan2.json | f31e0eb5 |
| NOTES.md | 96e05347 |

**Read, not written.**
- S/wpek: `wk`, `ratetest` and `r2check`, and the cover `r/cov_1A_cand_1A_VL4~kc_x1.npz`.
- S/cplmod_p1A/code: copied to S/scopep/cpl.
- S/wpprov: copied to S/scopep/w, with R-WP-PROV's `code_fix` provider.
- Reports: R-WP-PROV and WP-PROV.fixed, WPE, WPE-K, WP-CPL, WP-CPF, WP-AX, WP-D, WP-GF, R-WP-GF, WPP, WPH, W-L2 and
  R-T-87.
- Chapter 87, md5 102eaeba.

Notes are in S/scopep/NOTES.md.
