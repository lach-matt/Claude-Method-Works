# WP-CPL: per-cell enclosures of the couplings and the bulk matrix

WP-CPL report. The Write tool refused the report file ("subagents should return findings as text"), so, as the brief
allows, the whole report is this hand-back. No file exists at S/reader/reports/WP-CPL.md, so there is no report md5.
Nothing in the repository was edited. I signalled only processes I started (two chains of my own, stopped to change the
module).

Paths: S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, W = S/wpcpl.
Written 2026-12-12, about 01:47 UTC (date -u). Chapter 87 md5 134adfed; repository at 817ed4e0, read only.

**Fixed copy by R-WP-CPL, 2026-12-12 (S/reader/reviews/R-WP-CPL.md).** Every change is marked [R-WP-CPL]. The code
changes are in S/rwpcpl/code_fix/ (cpl.py 39db23ad, cplmod.py 2367c21d, cplcheck.py 30b26e93, selftest.py 41218e7a); the
tests they affect were rerun there (S/rwpcpl/fixrun/, S/rwpcpl/logs/).

Figure labels: PROVED (with its inputs); computed (an outward-rounded enclosure, or a count or size measured on files);
FLOAT (binary64 without error control); estimated (an extrapolation, with its basis given).

## 0. Summary

**What is enclosed.** Outward ends on every store cell, each intersected with its parent's:
- ℳ_(m,ϰ) for ϰ ∈ {+, −, ∥}, the full map ℳ_m, and ℋ_m, for m ≤ 3;
- the 10 entries of WPE's 4×4 bulk matrix 𝔅 per case, using the text's exact blocks;
- the 6 nonzero entries of Ē_o and Ē_i (lower ends);
- √cΩ̂³ (upper), |T| and λ_M (lower), and K_rec^r at 𝔥 = 0 (upper).

They are built in Ball and Taylor-model (TMK) arithmetic from jets on the cell; the proofs are P1–P8 in §2. They are
packaged as three WP-D `addq` functions in cplmod.py: `couplings`, `bulk` and `both` (one pass, one set of jets).
[R-WP-CPL] The module as written (cplmod.py 9b03fb52 over cpl.py 6ed29f61) is not to be used: its gram_top bounds the
off-diagonal Gram entries with a radius that does not hold (§2 P5, finding 10), so its ℳ values are not proved. The
fixed module is code_fix/cplmod.py (2367c21d) over code_fix/cpl.py (39db23ad).

**Where they were tested.** All runs had rc 0, no failed cell, and cplcheck reported 0 problems:
- copies of the s1 pilot (with a fabricated level 1), s2, and tB2 (production ĝ through prodbg), under R-WP-D's fixed
  wpd.py (1477e3e6);
- the real production case (1, D_A), read in place (§3.6).

**Not built:** ℱ_(m,ϰ), with neither an enclosure nor an independent float. Also not built: ℳ′, ℋ′, ℱ′, 𝒜^Ξ, ℳ^ℵ, a_C^ℵ,
max|D̂Z|, max|D̂²Z| and 𝔯₀. So the ℵ1 row is not packaged (§9).

**Validation.** Computed enclosures were held against FLOAT values: mexact for ℳ/ℋ and an independent float of 𝔅
(bfloat.py). Every enclosure contains every point value it was tested against:
- 408 (quantity, level, cell) rows at V0x's four tightest cells, smallest margin +2.7e-7 relative;
- 20 couplings at a test point;
- the pilot cell and its 8 children.

**Budgets.** [R-WP-CPL] What was measured is each enclosure's excess over the largest of 27 sampled true values (mexact,
bfloat): FLOAT, on cube boxes at V0x's four tightest cells, at x = −0.5 only. WPE-K Lemma 8's budget is a widening
relative to the stub's upper end (the evaluator's inputs on the cell), not relative to the true maximum. So these
figures do not show that WPE's budget is met; they show how far each enclosure sits above the truth there.
- At x = −0.5: below 0.199 % at half-width 2^-10 for 30 of the 34 quantities, and for all 34 at 2^-11.4 (log-linear in
  k between the measured 2^-8, 2^-10, 2^-12). At 2^-12 the largest excess is 0.089 %. At 2^-9 (WP-D's maxlev 5), 23 of
  34 exceed 0.199 % by the same interpolation (estimated; 2^-9 was not measured).
- At other x it is larger. At the 2S cell and 2^-10: M_0 is 0.691 % over at x = −0.75 (0.064 % at x = −0.5), M_3 0.324 %
  there, and M_2 0.306 % at x = −0.25; seven quantities exceed 0.199 % at some x (R-WP-CPL's x-scan, FLOAT). With the
  corrected gram_top, M_0 is 0.361 %, M_3 0.303 % and M_3_par 0.300 % over at x = −0.75, and H_1, which no eigenvalue
  bound enters, 0.280 % at x = −0.95. So 2^-10 does not meet 0.199 % everywhere, with or without the correction.
- For the m ≥ 1 couplings the stub's inputs are the evaluator's growth model, which differs from the true norms by −0.7
  to +0.35 decades (WPE §2). Where the truth is more than 0.199 % above the model, no enclosure is within 0.199 % of the
  stub. The uniform budget is not their criterion: WPE §5.3 gives them γ* > 2.
- Whether WPE's test passes is answered only by R2 run with these enclosures (WPE-K §8). The uniform 0.199 % is a
  sufficient condition, not a requirement: Lemma 8 gives each cell its own δ, and Lemma 3 keeps a pass under refinement
  with nested (child ∩ parent) enclosures.
- Ē lower ends (0.99 %): within 0.17 % at 2^-8 at x = −0.5 (FLOAT).
- WPF and WPP state no per-cell budget.

**Affordability (estimated).**
- About 19 CPU-h on the provisional background for V0x's four tightest cells; about 210 CPU-h with production ĝ, where
  jets cost about 8 CPU-s per cell.
- The full covers have 146,713 cells over the four cases (computed). [R-WP-CPL] Most cover cells are coarser than
  2^-10: mapped to WP-D's (t, σ) chart, covering them takes 374,478, 1,066,604 and 3,578,975 sub-boxes at half-width
  2^-8, 2^-9 and 2^-10 (computed from the cover boxes). At the report's basis (100 x-cells per sub-box, not measured; 4
  CPU-s each) uniform 2^-10 is about 4 × 10^5 CPU-h provisional, so the 10^4–10^5 CPU-h given before is low, not high.
  No uniform budget is affordable here. The route that could be is R2-driven refinement, cell by cell (§4.4).

**Cost (computed).**

| | provisional (per cell, at fine and coarse levels) | production |
|---|---|---|
| `couplings` | 3.7–6.6 CPU-s | 12.6 CPU-s (tB2); 11.9 at the long run's own cells |
| `bulk` | 0.2–0.5 CPU-s | 0.8 (tB2); 8.0 at the long run's own cells |
| `both` | 3.9–7.0 CPU-s | about 12.7 at the long run's cells (estimated) |

- VmHWM ≤ 648 MB for addq. The real-case test, with the whole case in memory, peaked at 870 MB.
- The long run's level 0 (2,880 cells) costs about 10.2 CPU-h with `both` (estimated), and about 4 MB of sidecars.

## 1. Inventory

Every quantity is a function of the point p. A cell is a (t, σ, x) box of WP-D's grid times the whole torus T² of phases.

| quantity | text (87) | consumer | end | precision the consumer needs | jets and order used | norm |
|---|---|---|---|---|---|---|
| 𝔅 entries B_k_l (10 per case) | def:tl5-hf-blocks 3837, rem:tl5-hf-blocks | WPE (rates; WPE-K Lemma 8) | upper | 0.199 % uniform at V0x's tightest cell. Cell by cell: 1.000 % in 𝔐̄, over 2 % at half the cells | 2-jet of ĝ (Riemann), 1-jet of z and z̲; jets of order N = 4, TMK order 3 | diagonal blocks: largest eigenvalue of the symmetric block ℬ_ϰϰ on 𝒮_p (15 dimensions, 45 for ∥). Off-diagonal: operator norm of ℬ_ϰλ in the Euclidean frame norm |
| √cΩ̂³ | 4268 | WPE | upper | 0.199 % | 0-jet | — |
| ℳ_(m,ϰ), ϰ ∈ {+, −, ∥}, m ≤ 3; ℳ_m (full) | def:tl5-hfxi-terms 10052; lem:tl5-hfxi-couplings (c) | WPE (C^Ξ through eq:tl5-hfxi-recursion) | upper | 0.199 % uniform (WPE §5.3: rates feel m = 0 most) | π^Z and its Lie derivatives along words of length m+1; N = 4 covers m ≤ 3 | operator norm of v ↦ (𝔭²_K·ℛ^V v)_K into the family over the 5·7^m real words K of length m+1, Euclidean family norm, on families v with only a ϰ-component |
| ℋ_m, m ≤ 3 | same | WPE; WPP (H0–H3) | upper | 0.199 % (WPE); WPP states none | as for ℳ | (Σ_K (π_K^11)²)^(1/2) |
| Ē_o diag (cΩ̂², 0, cΩ̂², 2Ω̂²z̲), Ē_i diag (0, Ω̂², Ω̂², 2Ω̂²z): 6 nonzero | def:tl5-hf-blocks | WPE | lower | 0.99 % at the tightest cell | 0-jet; z, z̲ from final3_s<seed>.json | — |
| \|T\| (T_lo), λ_M (lamM_lo) | 4219, eq:tl5-hf-lambda | WPF (k₁^D, K_rec^r), ℵ rows | lower | none stated; every formula is monotone in them | 0-jet | — |
| K_rec^r at 𝔥 = 0 (Krec0) | 8443–8444 | WPF, W-L2 | upper | none stated | from T_lo, lamM_lo | K² = a + 2b + (a² − ab + 4b²)^(1/2), a = \|T\|⁻², b = λ_M⁻¹ |
| ℱ_(m,ϰ) (16), or ℱ^D_m and ℱ^Y_m | def:tl5-hfxi-terms | WPE (tightest input: ℱ_(0,ϰ)) | upper | 0.199 % | 𝔭¹_K, 𝔭⁰_K (Γ′[π], D̂Γ′, D𝓡̂[π]), ℛ^D, ℛ^Y (D̂Z, D̂²Z, 𝒞_(A1), 𝓡̂); order 6 for m = 3 | not built |
| ℳ′_m, ℋ′_m, ℱ′_m, 𝒜^Ξ_(ij′) (6), ℳ^ℵ, a_C^ℵ, max\|D̂Z\|, max\|D̂²Z\|, 𝔯₀ | 10052, 11884–11901, 5645, 6661 | WPF, PORT-B, SCOPE-R ℵ1/ℵ3 | upper | none stated | — | not built |

R-WPE confirms that ℳ′, ℱ′, ℋ′ and 𝒜^Ξ are WPF's inputs, not WPE's (ℳ^ℵ ≤ ℳ′₀).

## 2. Why the enclosures hold at every point of the cell

The code: cpl.py computes the enclosures; cplmod.py is the addq layer; WP-D's engine is used byte for byte (che,
letters, tmk, ball, bjet, cells3). The arithmetic is TMK of order K = 3 in the cell's normalised variables, with outward
Ball remainders and outward rounding. Every float that enters a bound, such as an eigenvector matrix Q, enters as an
exact constant, and its error is bounded separately.

**P1. Phase reduction.** PROVED. Inputs: def:tl5-hfxi-terms, lem:tl5-hf-fields (a), lem:tl5-hf-recovery,
def:tl5-hf-blocks.

The rotation σ: (φ1, φ2) ↦ (φ1 + α, φ2 + β) acts as follows:
- it is an isometry of ĝ and fixes T, E₀ and E₁;
- it fixes K₁₂ and K₃₄, and acts on span(K₁₃, K₁₄, K₂₃, K₂₄) by an orthogonal O(α, β);
- hence π^(σ_*Z) = σ_*π^Z and 𝔭_(σ_*K) = σ_*𝔭_K. The word family is carried by O^(⊗(m+1)), and the Euclidean family norm
  is invariant under it;
- ℛ_p is built naturally from ĝ, Γ and the frame. Its ξ-decomposition is preserved, and the ∥ norm does not depend on
  the basis of span(f_j).

So ℳ, ℋ and the 𝔅 blocks take the same value at p and σ(p). The weights z and z̲ are T²-invariant. Hence the supremum
over a cell equals the supremum over its phase-(0, 0) slice. Chart B is the image of chart A under x ↦ −x.

FLOAT check: mexact agrees with the phase-0 value to 1e-15 at phases (0, 0) and (0.3, 0.1).

**P2. The axis.** PROVED. Inputs: che.py's chart, cpl.rho_plan.

A chart component z^q F at phase 0 equals ρ^|q| F, with ρ² = (1 + x)/2. This is not analytic in x at x = −1. cpl.py
handles it as follows:
1. It takes jets on the box padded by 2^-30 in x (no pad at x = ±1).
2. It composes every TMK with δx = (x(ρ) − x_c)/h, where x(ρ) = 2ρ² − 1 (chart B: 1 − 2ρ²) and ρ = ρ_c + kδρ.
3. rho_plan checks two things in exact rationals: [ρ_c − k, ρ_c + k] ⊂ [0, ∞) covers ρ over the cell, and x(ρ) stays
   inside the padded jet box.

The jets' remainder holds for all δx ∈ [−1, 1], so axis cells are enclosed too.

**P3. Reality and parity.** PROVED. Input: che.py's frame tags.
- E₀, E₁ and f₁ are real; f₂ and f₃ are i times real.
- K₁₄, K₂₃ (and K₁₂, K₃₄ on a mode) each carry one factor i.
- A real component with an odd power of i is exactly 0; a power ≡ 2 (mod 4) gives a sign.

The rule is applied exactly, with no rounding.

**P4. The families reduce to at most 20 columns.** PROVED. Inputs: lem:tl5-hf-fields (a), proof of lem:tl5-hf-recovery.

ℛ^V enters only through D̂²Ψ(A, 0) = |T|⁻¹(·) and D̂²Ψ(A, j) = Σ c^ab_j(·). So the Gram matrix involves Σ_ab c^ab_j
c^ab_k = (M⁻¹)_jk.

At phase 0, K₂₄ = 0, K₁₃ = −r₂X₁, K₂₃ = −r₂X₂, K₁₂ = ρX₂, K₃₄ = X₃ and K₁₄ = (ρ/r₂)X₃, with X₁, X₂, X₃ ĝ-orthogonal. So
M = diag(r₂²|X₁|², |X₂|², |X₃|²/r₂²).

The family columns are:
- full family: the five |T|⁻¹ columns and the fifteen W[a, j]/√M_jj;
- ± family: four columns;
- ∥ family: twelve columns;

where W[0, j] = π^0j, W[1, j] = 2π^1j, and W[a ≥ 2, j] = π^aj − δ_aj π^11.

FLOAT check: M = diag(6.50489, 6.48811, 8.39504) equals mexact's own value, and the four family norms equal mexact's to
1e-12.

**P5. Eigenvalue bounds.** PROVED for sym_top and opnorm_top. For gram_top PROVED only with the corrected radius of
step 3 (cpl.py 39db23ad) [R-WP-CPL]. Input: the TMK entries enclose each entry at every point of the cell.

Let G = AᵀA, or let A be symmetric.
1. Take Q (eigenvectors of the float centre value) as an exact constant, and bound ε ≥ ‖QᵀQ − I‖₂ outward.
2. Then λ_max(G) ≤ λ′/(1 − ε) if λ′ ≥ 0, and ≤ λ′/(1 + ε) if λ′ < 0, for any λ′ ≥ λ_max(QᵀGQ). If ε ≥ ½ the bound is +∞.
3. Write QᵀGQ = [[a, cᵀ], [c, D]], with a = |Aq₁|² formed as a TMK. Bound |c| ≤ β, and λ_max(D) ≤ γ by Gershgorin with
   Ball entries. For G = YᵀY (Y = AQ, centre m, deviation r) the entry (i, j) deviates from Σ_k m_ki m_kj by at most
   Σ_k (|m_ki| r_kj + r_ki |m_kj| + r_ki r_kj). [R-WP-CPL] cpl.py 6ed29f61 used 2Σ_k |m_ki| r_kj + r_ki r_kj, which is
   that bound on the diagonal only. On the 2×2 Taylor model [[1, 0], [aδ, 1/2]] it returns 1 + a² below the maximum over
   the cell (1.25 against 1.309 at a = 0.5); at eight of p1A's level-0 cells its ℳ values lie up to 0.38 % below the
   corrected bound (R-WP-CPL's gramtest.log, gramprod.log). Corrected in cpl.py 39db23ad.
4. Then λ′ ≤ the larger eigenvalue of [[a, β], [β, γ]].

Off-diagonal blocks use the dilation [[0, B], [Bᵀ, 0]].

**P6. The bulk matrix.** PROVED as an identity of forms from rem:tl5-hf-blocks; checked FLOAT.

ℬ_p is assembled in (D̂₀Ψ, …, D̂₄Ψ, Ψ) from the remark's four lines: the S^MN term, the |T|(2⟨D̂₀Ψ, 𝓡̂Ψ⟩ − …) term, the
𝔇 terms, and the 𝒵 terms, including 𝔇_𝒵(Ψ, Ψ) + |Ψ|² div 𝒵. It is then moved to (w₊, w₋, ξ_∥, Ψ) by D̂₀ = (w₊ + w₋)/2
and D̂₁ = (w₊ − w₋)/2. The blocks of the 90×90 matrix give 𝔟, each bounded through P5.

div 𝒵 is the true divergence of 𝒵 = z ê₄ + z̲ ê₃, computed with the chart's covariant derivative. It therefore carries
b̂∂_x z̲. [R-WP-CPL] The remark's formula (87:3868) has no such term because def:tl5-hf-current (87:3752–3753) takes z
and z̲ to be functions of (u, v). The evaluator's weights depend on x through R, so they lie outside that definition
(finding 2 in §8).

**P7. Child ∩ parent.** PROVED.

q = min(q_raw, q_parent) for upper ends, and max for lower ends. Since q_parent is an end on a cell that contains the
child, q is an end on the child; by induction it is the intersection over the whole ancestry, and isotone. A failed cell
gets +∞ or 0, which the intersection then replaces by the parent's value.

cplmod uses a parent value only if:
- the parent sidecar's sha256 matches;
- its meta names the same NAME, cplmod's own md5, the run's background, and the current sha256 of the parent chunk.

Otherwise it stops with SystemExit and writes nothing.

**P8. K_rec^r at 𝔥 = 0.** PROVED. K² is nondecreasing in a and in b:
- ∂_a = 1 + (2a − b)/(2s) ≥ 0, since 4s² − (2a − b)² = 15b² ≥ 0;
- ∂_b = 2 + (8b − a)/(2s) ≥ 0, since 16s² − (8b − a)² = 15a² ≥ 0. [R-WP-CPL: the condition stated before, 3a² − 4ab +
  16b² ≥ 0, is true but is not the one this step needs.]

So the upper end comes from a = 1/T_lo² and b = 1/lamM_lo, rounded up.

## 3. Validation

**3.1 Test point.** Seed 1, centre (t, σ, x) = (−0.03, −0.27, −0.9), case 1A. Enclosures (computed) on boxes of
half-width 2^-k, against mexact (FLOAT) at the 27 points centre ± 0.9·2^-12 (prec2.json, grid_c1). The 2^-8 and 2^-12
enclosures contain every point; the 2^-16 box does not hold those points, and the selftest checks it against the centre
value only, with controls lowered by 0.2 % and 0.05 % that miss. [R-WP-CPL] The values are cpl.py 6ed29f61's; R-WP-CPL
reproduced the coupling rows exactly. With the corrected gram_top they fall a little (M_0 at 2^-12: 0.1399998) and still
contain.

| quantity | enc 2^-8 | enc 2^-12 | enc 2^-16 | mexact max over the 27 points | excess at 2^-12 |
|---|---|---|---|---|---|
| M_0 | 0.1444129 | 0.1400089 | 0.1398411 | 0.1399797 | 0.021 % |
| M_1 | 0.5526467 | 0.5389698 | 0.5381528 | 0.5388804 | 0.017 % |
| M_2 | 2.263963 | 2.222268 | 2.219788 | 2.221996 | 0.012 % |
| M_3 | 8.340447 | 8.142677 | 8.131467 | 8.137692 | 0.061 % |
| M_0_p | 0.01701 | 0.01620649 | 0.01615709 | 0.01620122 | 0.033 % |
| M_3_p | 1.287169 | 1.257748 | 1.255922 | 1.257553 | 0.016 % |
| M_0_m | 0.01413328 | 0.0134468 | 0.01340457 | 0.01344229 | 0.034 % |
| M_3_m | 0.9534767 | 0.9171596 | 0.9159692 | 0.9170315 | 0.014 % |
| M_0_par | 0.1427252 | 0.1379342 | 0.1377326 | 0.1378783 | 0.041 % |
| M_3_par | 8.326885 | 8.135873 | 8.129909 | 8.13522 | 0.008 % |
| H_0 | 0.06894349 | 0.06699209 | 0.06687168 | 0.06697919 | 0.019 % |
| H_2 | 0.7901585 | 0.7482057 | 0.7457247 | 0.7479403 | 0.036 % |
| H_3 | 9.33051 | 8.932668 | 8.90772 | 8.930005 | 0.030 % |

The remaining seven rows (M_1/M_2 of p, m and par, and H_1) lie between 0.010 % and 0.023 %.

Excess of M_0 over its centre value 0.1398307, by half-width:

| half-width | 2^-4 | 2^-8 | 2^-12 | 2^-16 |
|---|---|---|---|---|
| excess | 124.5 % | 3.28 % | 0.128 % | 0.0074 % |

**3.2 Bulk against an independent float.** bfloat.py is an independent float of the exact 4×4 𝔅. It uses lemmaF's
geometry and assembles K_Y term by term from rem:tl5-hf-blocks.
- At 2^-16 (cases 1A and 1S), every B entry, Eo/Ei lower end, sqcO3 and T_lo contains the float. Widths are about 1e-4,
  e.g. B_0_3_1A is 0.8131946 against 0.8130995.
- Selftest: 26 enclosures hold the float at 9 points; moved 0.05 % inward, they miss.
- lfcmp: the exact form is ≤ lemmaF(full) entry by entry. B_3_3 agrees up to the x-term (no-xterm value 0.4751406 ≤
  0.475141). This is a consistency check, not containment.

**3.3 Pilot cell 936 and its 8 children.** s1, level 0, box [−0.125, 0] × [−0.375, −0.25] × [−1, −0.875], an axis cell;
the children are in the s1x fixture. The `couplings` sidecar (computed) is compared with mexact (FLOAT) at the 8 points
of grid_t1 inside each cell (val936.py). 0 values below a point.

| level | cell | points | M_0 enc | M_0 max | M_3 enc | M_3 max | smallest enc/max |
|---|---|---|---|---|---|---|---|
| 0 | 936 | 8 | 0.31956 | 0.16556 | 738.3 | 8.4289 | 1.320 (H_0) |
| 1 | 0 | 1 | 0.17115 | 0.1418 | 35.125 | 6.8482 | 1.178 |
| 1 | 1 | 1 | 0.19752 | 0.16556 | 41.784 | 8.1462 | 1.159 |
| 1 | 2 | 1 | 0.17476 | 0.12014 | 46.164 | 6.811 | 1.234 |
| 1 | 3 | 1 | 0.19816 | 0.14025 | 53.096 | 8.0887 | 1.210 |
| 1 | 4 | 1 | 0.16504 | 0.13949 | 13.686 | 7.1197 | 1.168 |
| 1 | 5 | 1 | 0.18882 | 0.16278 | 16.289 | 8.4289 | 1.148 |
| 1 | 6 | 1 | 0.16351 | 0.11959 | 17.172 | 6.9248 | 1.214 |
| 1 | 7 | 1 | 0.19041 | 0.13983 | 20.298 | 8.131 | 1.188 |

**3.4 V0x's four tightest cells.** Cube boxes at half-width 2^-8, 2^-10 and 2^-12, centred on each cell's centre at x =
−0.5. Every enclosure is compared with mexact (ℳ, ℋ) or bfloat (𝔅, weights, scalars) at the 27 points centre ± 0.9·2^-k.
All 408 rows contain; the smallest margin is +2.7e-7 relative (2A, 2^-12, sqcO3). The overestimates are in §4.

**3.5 Independent float for ℱ_(m,ϰ).** Not done; ℱ is not built (§9).

**3.6 The real production case (1, D_A).** Case S/prodprep/run_s1A/out/case.txt (sha256 51bac7e8…), read in place
through prodbg; this is the background of the long run p1A. Element (2, 2) is used, with boxes at half-width 2^-k in the
element chart around the centre of V0x's tightest 1DA cell: ξ = −7.5312, v = 2.348, element (t, σ, x) = (−0.0703,
−0.4486, −0.5). An element-chart 2^-k box is 0.286× (in t) and 0.570× (in σ) the global box of the same k.

The table gives the excess of each enclosure over the 2^-16 enclosure (computed), and how the production 2^-16 value
differs from the provisional background's 2^-16 value at the same (u, v, x).

| quantity | excess at 2^-10 | excess at 2^-12 | production vs provisional (2^-16) |
|---|---|---|---|
| M_0 | 0.141 % | 0.033 % | −0.004 % |
| M_3 | 0.249 % | 0.058 % | −0.18 % |
| M_3_p | 0.124 % | 0.029 % | −0.34 % |
| M_3_m | 0.216 % | 0.051 % | −0.18 % |
| M_3_par | 0.238 % | 0.056 % | −0.14 % |
| M_2 | 0.173 % | 0.039 % | +0.03 % |
| H_2 | 0.389 % | 0.093 % | +0.005 % |
| H_3 | 0.264 % | 0.063 % | −0.02 % |
| B_0_0_1A | 0.430 % | 0.102 % | −0.006 % |
| B_2_3_1A | 0.602 % | 0.097 % | −0.006 % |
| B_1_3_1A | 0.294 % | 0.067 % | −0.005 % |
| Eo_3_1A (lower) | 0.102 % | 0.024 % | +0.003 % |
| T_lo (lower) | 0.005 % | 0.001 % | +0.0001 % |
| lamM_lo (lower) | 0.100 % | 0.024 % | +0.003 % |

No other row exceeds 0.37 % at 2^-10 or 0.09 % at 2^-12, and none differs from provisional by more than 0.04 %. All 44
quantities are finite. Cost: case parse 6.4 CPU-s; one box of all quantities about 80 CPU-s; whole run 432.8 CPU-s;
VmHWM 870 MB.

## 4. Precision against each budget

**4.1 Widths against point values per level.** On the provisional background (FLOAT upper bound on the overestimate,
against the 27-point maximum), worst over the four tightest cells. "k(b)" is the k at which 2^-k meets per-input budget
b, by log-linear interpolation (FLOAT); 0.398 % per input corresponds to a 2 % cell budget, 1 % to 5 %.

| quantity | k(0.199 %) | k(0.398 %) | k(1 %) | worst cell | excess at 2^-8 / 2^-10 / 2^-12 (%) |
|---|---|---|---|---|---|
| M_0 | 9.45 | 9.11 | 8.67 | 2S | 3.997 / 0.064 / 0.015 |
| M_1 | 9.01 | 8.12 | 8.00 | 2A | 0.435 / 0.093 / 0.022 |
| M_2 | 9.86 | 9.15 | 8.22 | 2A | 1.302 / 0.173 / 0.032 |
| M_3 | 9.99 | 9.21 | 8.16 | 2S | 1.153 / 0.198 / 0.043 |
| M_0_p | 9.31 | 8.31 | 8.00 | 2A | 0.492 / 0.124 / 0.031 |
| M_1_p | 8.74 | 8.00 | 8.00 | 2S | 0.332 / 0.083 / 0.021 |
| M_2_p | 8.95 | 8.04 | 8.00 | 2A | 0.409 / 0.089 / 0.021 |
| M_3_p | 9.40 | 8.40 | 8.00 | 2A | 0.525 / 0.132 / 0.033 |
| M_0_m | 9.27 | 8.27 | 8.00 | 2A | 0.479 / 0.121 / 0.030 |
| M_1_m | 9.06 | 8.06 | 8.00 | 2S | 0.414 / 0.104 / 0.026 |
| M_2_m | 9.05 | 8.15 | 8.00 | 2A | 0.446 / 0.096 / 0.023 |
| M_3_m | 9.18 | 8.22 | 8.00 | 2A | 0.466 / 0.110 / 0.027 |
| M_0_par | 9.44 | 9.07 | 8.59 | 2S | 3.065 / 0.068 / 0.015 |
| M_1_par | 9.01 | 8.11 | 8.00 | 2A | 0.433 / 0.093 / 0.022 |
| M_2_par | 9.85 | 9.14 | 8.21 | 2A | 1.283 / 0.172 / 0.032 |
| M_3_par | 9.99 | 9.21 | 8.16 | 2S | 1.152 / 0.198 / 0.043 |
| H_0 | 9.22 | 8.25 | 8.00 | 2A | 0.473 / 0.115 / 0.029 |
| H_1 | 8.96 | 8.02 | 8.00 | 2A | 0.404 / 0.093 / 0.023 |
| H_2 | 9.92 | 8.91 | 8.00 | 2A | 0.741 / 0.189 / 0.048 |
| H_3 | 9.29 | 8.38 | 8.00 | 2S | 0.532 / 0.116 / 0.028 |
| B_0_0 | 8.89 | 8.00 | 8.00 | 1A | 0.387 / 0.087 / 0.021 |
| B_0_1 | 9.49 | 8.72 | 8.00 | 2A | 0.753 / 0.127 / 0.030 |
| B_0_2 | 11.36 | 10.81 | 10.18 | 1S | 8.649 / 1.303 / 0.089 |
| B_0_3 | 8.57 | 8.00 | 8.00 | 1A | 0.367 / 0.047 / 0.011 |
| B_1_1 | 8.39 | 8.00 | 8.00 | 2A | 0.262 / 0.064 / 0.016 |
| B_1_2 | 11.31 | 10.77 | 10.11 | 1S | 8.554 / 1.176 / 0.083 |
| B_1_3 | 9.41 | 8.84 | 8.08 | 1A | 1.095 / 0.098 / 0.019 |
| B_2_2 | 10.30 | 9.34 | 8.06 | 2A | 1.047 / 0.246 / 0.061 |
| B_2_3 | 11.10 | 10.69 | 10.14 | 1A | 12.403 / 1.272 / 0.043 |
| B_3_3 | 8.17 | 8.00 | 8.00 | 1S | 0.225 / 0.052 / 0.013 |
| sqcO3 | ≤ 8 | ≤ 8 | ≤ 8 | 1A | 0.101 / 0.025 / 0.006 |
| Eo_3 (lower) | ≤ 8 | ≤ 8 | ≤ 8 | 1A | 0.170 / 0.038 / 0.009 |
| Ei_3 (lower) | ≤ 8 | ≤ 8 | ≤ 8 | 1A | 0.110 / 0.025 / 0.006 |
| T_lo (lower) | ≤ 8 | ≤ 8 | ≤ 8 | 1A | 0.023 / 0.006 / 0.001 |

At the coarse levels of the stores (computed):
- pilot level 0 (half-width 1/16): M_3 is 88 times its point maximum;
- level 1: 2 to 6 times;
- the long run's level-0 cells: M_3 enclosures are 3.9e4 to 1.05e5 against values of about 7 to 66.

Caveats on these measurements:
- [R-WP-CPL] The reference is the true sampled maximum, not the stub's upper end that Lemma 8's budget is relative to
  (see §4.2).
- They were taken at x = −0.5 only; the x where each supremum is attained was not located. [R-WP-CPL] At the 2S cell and
  2^-10 the excess moves with x (FLOAT, precv.py at the same (t, σ)):

  | x | M_0 | M_2 | M_3 | M_0_par | H_2 | B_0_2 | B_2_3 |
  |---|---|---|---|---|---|---|---|
  | −0.95 | 0.090 % | 0.104 % | 0.235 % | 0.086 % | 0.162 % | 0.179 % | 0.090 % |
  | −0.75 | 0.691 % | 0.117 % | 0.324 % | 0.388 % | 0.119 % | 0.175 % | 0.086 % |
  | −0.50 | 0.064 % | 0.121 % | 0.198 % | 0.068 % | 0.070 % | 0.165 % | 0.084 % |
  | −0.25 | 0.216 % | 0.306 % | 0.157 % | 0.178 % | 0.095 % | 0.138 % | 0.084 % |
  | −0.05 | 0.123 % | 0.303 % | 0.114 % | 0.119 % | 0.085 % | 0.113 % | 0.088 % |

  All 170 rows contain (smallest margin 3.4e-6). Seven quantities exceed 0.199 % at some x. These are cpl.py 6ed29f61's
  enclosures; with the corrected gram_top (39db23ad) the rows at x = −0.75 and −0.25 give M_0 0.361 % and 0.161 %, M_2
  0.151 % at −0.25, M_3 0.303 % and M_3_par 0.300 % at −0.75, M_0_par 0.178 % at −0.75, and leave ℋ and 𝔅 unchanged;
  all 68 contain (smallest margin 3.5e-6; R-WP-CPL's logs/xscanfix_2S.log).
- Part of each excess is the gap between the 27 sampled points and the box corners, which is first order in h. So the
  figures overstate the true overestimate.

**4.2 Each consumer.**
- [R-WP-CPL] WPE: Lemma 8's δ is relative to the stub's upper end, so none of the figures below says WPE's budget is
  met; R2 run with the enclosures says it. As excess over the sampled truth at x = −0.5 (FLOAT): below 0.199 % at
  2^-10 for 30 of 34 quantities (not B_0_2, B_1_2, B_2_3, B_2_2), for all at 2^-11.4; at 2^-9, 23 of 34 above it
  (interpolated). At other x the need is higher (§4.1). For the m ≥ 1 couplings the stub's inputs are a growth model
  that can lie below the truth (WPE §2), and the rates tolerate a factor above 2 in them (WPE §5.3).
- At 0.398 % per input (cells allowing 2 %; half the cells), at x = −0.5: all quantities at 2^-9.4 except the three
  loose blocks, which need 2^-10.8.
- WPE Ē (0.99 %): met at 2^-8 (0.17 %).
- WPF (T_lo, lamM_lo, Krec0) and WPP (H_0–H_3): no per-cell budget is stated. T_lo is within 0.023 % at 2^-8.
- ℵ1 row: not built.

**4.3 Refinement beyond WP-D's K₃ rule.** K₃'s maxlev 5 stops at half-width 2^-9. At x = −0.5 the uniform 0.199 %
needs 2^-10 for most quantities and 2^-11.4 for the three loose blocks, i.e. levels 6 to 8 [R-WP-CPL: as excess over
the truth; more where x raises it, e.g. M_0 at the 2S cell and x = −0.75]. That refinement must be on V0x's cover cells
or their nested children (WPE-K §8, Lemma 3). An enclosure on a coarser cell is still a valid end, but it is far too
wide.

V0x's tightest cells have (t, σ) half-widths:

| cell | half-widths (t, σ) | sub-boxes at 2^-10 | sub-boxes at 2^-11.4 |
|---|---|---|---|
| 1DA | (2^-7.91, 2^-7.55) | 30 | 180 |
| 2DA | (2^-7.71, 2^-6.55) | 55 | 377 |
| 1D* | (2^-8.64, 2^-7.63) | 18 | 98 |
| 2D* | (2^-8.32, 2^-7.85) | 20 | 108 |

Each sub-box also spans x ∈ [−1, 1].

**4.4 Affordability.** All estimated; the basis is about 100 adaptive x-cells per (t, σ) sub-box, which was not measured.
- The four tightest cells:
  - provisional: couplings at 2^-10 (123 sub-boxes × 100 × 3.9 CPU-s ≈ 48,000 CPU-s) plus bulk at 2^-11.4 (763 × 100 ×
    0.25 ≈ 19,000) gives about 67,000 CPU-s ≈ 19 CPU-h;
  - production, where each bulk sub-cell also pays about 8 CPU-s of jets: about 770,000 CPU-s ≈ 210 CPU-h.
- Full covers: 26,713 (1A) + 50,239 (1S) + 23,324 (2A) + 46,437 (2S) = 146,713 cells (computed; counted in
  S/wpek/r/cov_*_x1.npz). [R-WP-CPL] One sub-box per cover cell is not a floor: most cover cells are coarser than
  2^-10. Mapped to WP-D's (t, σ) chart (u ↦ t by the asinh chart, v ↦ σ = (2v − 4)/3), the four covers take 374,478,
  1,066,604 and 3,578,975 sub-boxes at half-width 2^-8, 2^-9 and 2^-10 (computed). At 100 x-cells and 4 CPU-s per
  sub-cell, uniform 2^-10 is about 4 × 10^5 CPU-h provisional and three times that in production; uniform 2^-8 about
  4 × 10^4. Against a few hundred CPU-h, no uniform budget is affordable, by more than the two to three orders given
  before.
- [R-WP-CPL] WPE and WPE-K do not require a uniform 0.199 %. Lemma 8 holds cell by cell with each cell's own δ (1.0 % at
  the tightest cells, 2.0–2.3 % at half of them, so 0.2 % to 0.46 % per input), and Lemma 3 keeps a pass under
  refinement with nested enclosures (R-WPE-K m4). The cheapest route is WPE-K §8's: enclosures on V0x's cover cells,
  R2 on them, splitting only the cells that fail, with the m ≥ 1 couplings left loose. Its cost is not known: it needs
  the number of x-cells per sub-box and the fraction of cells that fail at each level, neither measured. ℱ_(m,ϰ) is
  not built, so R2 cannot yet run on proved inputs at all.
- What would close the gap:
  - refine each cover cell to its own budget, not the uniform 0.199 %;
  - a cluster-aware operator-norm bound for the (±,∥) and (∥,0) blocks, whose singular values are 15-fold
    near-degenerate (kron(S, I₁₅)); this would bring their need from about 2^-11.4 to about 2^-10;
  - anisotropic refinement, once the dominant direction is measured;
  - one set of jets per cell (`both`, done).

## 5. The modules and how to run them

| function | writes per cell (each as Q_raw and Q = child ∩ parent) |
|---|---|
| couplings | H_m, M_m, M_m_p, M_m_m, M_m_par for m ≤ 3; sqcO3, T_lo, lamM_lo, Krec0 |
| bulk | B_k_l_<case> (10 per case), Eo_0/2/3_<case>, Ei_1/2/3_<case>; the four scalars |
| both | all of the above, from one set of jets per batch. The selftest shows it equal, array for array (372 arrays), to couplings and bulk run apart |

- Every function also writes cpl_cpu, cpl_mmax and cpl_level. Lower ends are T_lo, lamM_lo, Eo_* and Ei_*.
- Required environment: WPCPL_RUN (the store) and WPCPL_NAME (the addq NAME). Optional: WPCPL_MMAX (3) and WPCPL_BATCH
  (8).
- The run's K is used, with jet order N = 4 (what was validated). Kept jets are ignored.
- A batch that raises is halved; a single failing cell gets +∞ (upper) or 0 (lower).
- cplmod refuses:
  - to run without both environment variables;
  - a chunk whose cells lie in two elements (addq passes the first element's background only; WP-D's level plan already
    makes chunks of one element and side, and p1A's L00 was checked: 96 chunks, none mixed);
  - an unbound parent sidecar (P7).
- PIN, checked at import: the md5s of cpl.py, eng/*.py and the weight files. They equal p1A's config.json engine record.
  [R-WP-CPL] The statement that followed here was wrong. addq loads the module before wpd.py imports any engine module,
  and cpl.py puts its own directory first on sys.path, so every engine module, and the prodbg.py that wpd.py's own Prod
  domain imports afterwards, is loaded from the module's directory (traced: addq/trace.py, logs/addq_s1x_fresh.log). The
  copies there are byte-identical to S/wpdp/code and to p1A's engine record today, but PIN did not cover prodbg.py,
  phic.py, elements.py, elemfile.py or g0/. The fixed module pins them and holds every code/ entry of the store's engine
  record against its own directory, at import.
- [R-WP-CPL] addq imports the module, then registers the NAME in config.json, then calls FUNC on each chunk; cplmod
  9b03fb52 makes all its refusals inside FUNC, so a refusal (no environment, or a WPCPL_RUN other than RUN) left the NAME
  registered with no sidecar (S/rwpcpl/logs/refuse.log). The fixed module, when addq loads it, refuses at import, before
  that write, a missing environment, a WPCPL_NAME other than NAME, a WPCPL_RUN other than RUN and an engine-record
  mismatch; config.json was left byte-identical in all four (same log).
- [R-WP-CPL] addq does not write sidecars only: before its first chunk it rewrites config.json to register the extra.
  From then on verify, and so `wpd_run.sh finish`, refuses the store until every complete chunk carries the sidecar; a
  NAME once registered with a module md5 can never take another (addq refuses); and a retol running at the same moment
  can lose its write.

**R-WP-D n6** (verify does not check an extra's module md5). The modules do not depend on that check:
- addq refuses a second md5 under one NAME;
- every sidecar's meta records module_md5, background and chunk_sha256;
- cplmod checks each parent sidecar itself;
- cplcheck.py is the reader-side check that verify lacks: registered md5 equal to the expected one, every sidecar
  complete and bound (meta and ids), Q ≤ Q_raw, and isotony against the parent.

A reader who runs wpd.py verify alone will not see a sidecar written by another module, so run cplcheck after addq.

**Command lines for the long run's store.** [R-WP-CPL: replaced.] Never run cplmod 9b03fb52 on p1A: it would register
its NAME with an md5 whose ℳ values are not proved, and that NAME could then take no other module. Use the fixed module,
and only when all of these hold: DONE.json exists in p1A; `wpd_run.sh status` shows no worker; no retol is pending; the
pack has not been made (finish packs the store directory, sidecars included, so addq goes before finish). Usual job
conventions (autogroup 10, oom_score_adj 800, nice 19, single-thread variables, PYTHONDONTWRITEBYTECODE=1, more than
4,000 MB available):

```
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
R=$S/wpdp/runs/p1A
D=<a directory holding a copy of S/rwpcpl/fixrun/code>   # cplmod.py 2367c21d0bd60956f9c38361cfc93ad9, cpl.py 39db23ad
M=$D/cplmod.py
test -f $R/DONE.json || exit 1
WPCPL_RUN=$R WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $S/wpdp/wpd.py addq $R cpl $M both
#   repeat the same line until it prints "extra cpl: 0 chunks written"
python3 $D/cplcheck.py $R cpl 2367c21d0bd60956f9c38361cfc93ad9      # cplcheck.py 30b26e93: also checks the name set
python3 $S/wpdp/wpd.py verify $R                                      # then wpd_run.sh finish
```

- addq writes each chunk atomically and skips chunks already done. One addq per store at a time.
- If a pass stops after its first chunk (a parent sidecar missing, the timeout, or any exception cplmod does not catch),
  the extra stays registered and finish refuses to pack until addq has completed every chunk; rerun the same line, with
  the same WPCPL_MMAX (the default), since a child pass with a larger one than its parent's stops on the missing key.
- The same lines with R set to a pilot copy were run by R-WP-CPL with the fixed module under a store-like wpd.py whose
  code directory is not the module's (S/rwpcpl/fixchain.sh, logs/fixchain.log).

## 6. Costs (computed, final chain with cplmod 9b03fb52)

[R-WP-CPL] The gram_top correction changes no cost measurably (couplings on the test boxes 28.7 against 30.4 CPU-s, and
28.5 against 28.2; s1x couplings 90.2 against 82.0 CPU-s on a shared machine).

| store | function | CPU-s per cell (by level) | job CPU-s | VmHWM |
|---|---|---|---|---|
| s1x (prov, seed 1, chunk 4) | couplings | 6.56/6.36 (L0), 3.69 (L1) | 82.0 for 16 cells | 640 MB |
| | bulk | 0.28–0.48 (L0), 0.21 (L1) | 5.6 | 201 MB |
| | both | 6.98/6.73 (L0), 3.91 (L1) | 87.0 | 648 MB |
| s2 (prov, seed 2, chunk 16) | couplings / bulk / both | 3.90 / 0.26 / 4.17 | 63.2 / 5.1 / 67.5 | 640 / 207 / 648 MB |
| tB2 (prod test case, chunk 2) | couplings / bulk / both | 12.63 / 0.83 / 13.80 | 25.4 / 1.8 / 27.7 | 203 / 76 / 203 MB |
| p1A's own level-0 cells (real production case, 8 cells, batch 8; prodtest) | couplings / bulk | 11.9 / 8.0 | — | 870 MB with the whole case parsed in memory |
| mock (half-widths 1/4 and 1/8) | bulk | all cells fail in WP-D's engine ("TMK pow/recip: range reaches 0"), written +∞/0 | 0.6 for 72 cells | 129 MB |

Store size, computed from the sidecar files and extrapolated to chunk 32:

| function | provisional | production |
|---|---|---|
| couplings | 0.85 KB per cell | 0.85 KB per cell |
| bulk | 1.24 KB per cell (2 cases) | 0.72 KB per cell |
| both | 1.86 KB per cell | 1.36 KB per cell |

Long run p1A, level 0 (2,880 cells), estimated:
- `both`: about 12.7 CPU-s per cell → 10.2 CPU-h and about 4 MB;
- couplings and bulk apart: about 15.9 CPU-h;
- refined levels add in proportion to their cell count.

Covers: §4.4. The selftest costs 31.5 CPU-s and 306 MB.

## 7. Selftest

selftest.py: 30 checks, 0 failed. Every claim of containment, isotony and binding has a negative control that must fail.

| # | claim (PASS) | negative control (also PASS: the control fails) |
|---|---|---|
| 1 | frame ĝ(F_A, F_B) ∋ η | f₁ scaled by 1 + 1e-6 |
| 2 | 20 couplings hold mexact at 27 points (2^-12) and at the centre (2^-16) | lowered by 0.2 % / 0.05 % |
| 3 | 26 bulk, weight and scalar enclosures hold bfloat at 9 points | moved 0.05 % inward |
| 4 | gram_top, sym_top and opnorm_top lie above the sampled maxima | the centre value alone |
| 4b [R-WP-CPL] | gram_top lies above the maximum of [[1, 0], [aδ, 1/2]] (a = 0.5, 0.05), where the off-diagonal radius decides (cpl.py 6ed29f61 fails it) | 1 + a², the one-sided radius's bound, is below that maximum |
| 5 | the ρ cover is exact over 5 cells | k × 0.999 |
| 6 | isotony at level 1 of the fixture for cplc, cplb and cpl (192, 288 and 448 values) | a raised child |
| 7 | the intersection rule (min/max, +∞ for a failed cell) | a parent sidecar from another module md5; a parent with a bad checksum; refusals without the environment and for a two-element chunk |
| 8 | binding: chunk sha256 and ids, 6 sidecars | a changed chunk |
| 9 | cplcheck passes for cplc, cplb and cpl | a sidecar with a rewritten checksum naming another md5, with its child above its parent; an unexpected registered md5 |
| 10 | both = couplings ∪ bulk, exactly | — (an exact equality of 372 arrays) |
| 11 | K_rec^r is monotone | √(a² − ab + 4b²) − b is caught |

## 8. Findings

1. A family-index error was caught by containment. family_cols used frame index 1+j for f_j; the right index is 2+j. The
   first test-point run gave M_0 = 0.127 where mexact gives 0.140. It was fixed before any store run. All families now
   equal mexact to 1e-12 (FLOAT).
2. [R-WP-CPL: restated.] The evaluator's z̲ depends on x through R (∂_xR = 3.4e-3 at the test point), so its div 𝒵
   carries b̂∂_x z̲. The text does not: def:tl5-hf-current (87:3752–3753) takes z and z̲ to be smooth positive functions
   of (u, v), and for those the formula in rem:tl5-hf-blocks (87:3868) is exact. So the departure is the weights', not
   the remark's. The enclosures use the true divergence of the evaluator's weights, which makes the enclosed 𝔅 that of
   weights outside the definition. The effect is 7e-7 absolute and 1.5e-6 relative in B_3_3 at the test point, but
   R-WP-CPL measured it at the four V0x centres (logs/xterm.log, FLOAT): 1.4e-6 absolute (7.4e-6 relative) at 1A,
   3.2e-2 absolute (6.0e-3 relative) at 1S, below 1e-8 relative at 2A and 2S. At the 1S centre it is 0.6 % of B_3_3,
   three times WPE's 0.199 % per input. Either the weights are made functions of (u, v), or the author widens the
   definition, and then the remark gains b̂∂_x z̲.
3. Production and provisional backgrounds differ in the m = 3 couplings by up to 0.34 % (M_3_p; M_3 by −0.18 %) at the
   1DA tightest centre; elsewhere they agree to 0.04 % (FLOAT, one point). The 2^-16 widths are below 1e-4, so the
   difference is genuine. [R-WP-CPL] Provisional enclosures cannot stand in for production ones at any m: they enclose
   another background's quantities, and a FLOAT agreement at one point is not a bound on the difference. At m = 3 the
   size is beside the point for the rates, which tolerate a factor above 2 in the m ≥ 1 inputs (WPE §5.3).
4. Level-0 enclosures are far from any budget (M_3 is 88× at the pilot cell, about 10^3–10^4× at p1A's level 0). WPE's
   precision lives at levels 6 to 8.
5. WP-D's engine fails at half-width ≥ 1/8 (mock store), as cells.t_of_u_jet and TMK pow/recip raise. cplmod writes +∞/0
   there.
6. addq records only the module md5, and verify does not check it (n6). That is answered by the PIN, the parent binding
   and cplcheck.
7. addq passes only the first element's background. It is safe because WP-D's plan keeps a chunk to one element; cplmod
   refuses otherwise.
8. Production jets cost about 8 CPU-s per cell per pass, hence `both`.
9. The (±,∥) and (∥,0) blocks are loose (8.6–12.4 % at 2^-8) because of 15-fold near-degenerate singular values. A
   Gram-based norm is no tighter, except for B_2_3_1A (0.19795 against 0.20173; optest.log).
10. [R-WP-CPL] gram_top's off-diagonal radius was one-sided (2|m_ki| r_kj): not a bound for i ≠ j. On a 2×2 Taylor
    model it gives 1.25 against a maximum of 1.309; at p1A's level-0 cells the old ℳ values lie up to 0.38 % below the
    corrected bound; at the fine boxes of §3–§4 the corrected bound is lower than the old value (by up to 2.9 % at 2^-8,
    M_0 at the 2S cell) and every containment row still holds (240 rows, smallest margin 7.0e-5). The selftest's random
    matrices could not see it (0 of 600 trials up to spread 0.5). Fixed in cpl.py 39db23ad, with check 4b.
11. [R-WP-CPL] cplcheck 6fa4d77d passed sidecars with quantities deleted (M_2 and M_2_raw; every bulk quantity of a
    `both` sidecar) and crashed on a Q without Q_raw. cplcheck 30b26e93 checks the name set against the registered
    function.

## 9. What is left

- ℱ_(m,ϰ): both the enclosure and the independent float. ℱ_(0,ϰ) is WPE's tightest input. It needs:
  - 𝔭¹_K and 𝔭⁰_K from eq:tl5-hf-k (87:4156: Γ′[δ], D̂Γ′, D𝓡̂[δ]);
  - the 𝔏 recursion (def:tl5-hf-triples, 87:4189);
  - ℛ^D and ℛ^Y (lem:tl5-hf-recovery, 87:4216);
  - order-6 jets for m = 3.
- WPF's and SCOPE-R's quantities: ℳ′, ℋ′, ℱ′, 𝒜^Ξ (6), ℳ^ℵ, a_C^ℵ, max|D̂Z|, max|D̂²Z| and 𝔯₀ (and so the ℵ1 row).
  [R-WP-CPL] Also 𝒜^Ξ_(ii) (3, optional in WPF §2.5) and WP-C's 𝒢^Φ, which SCOPE-R row D puts on the same cells. K_rec^r
  for 𝔥 > 0 is not needed from WP-D: WPF forms it from T_lo and lamM_lo, and PORT-B proves it letter-free.
- A cluster-aware operator norm for the three loose blocks.
- A driver that encloses on V0x's cover cells (sub-boxes × x-cells, by each cell's own budget). Not written.
- The x-dependence of precision: measured at x = −0.5 only.
- Production cases other than (1, D_A) and tB2.
- Two author questions: a per-cell budget for WPP, and the div 𝒵 question (finding 2).

## 10. Files (md5)

Code (W/code/):

| file | md5 |
|---|---|
| cpl.py | 6ed29f6199baa030a7db8b290359edf2 |
| cplmod.py | 9b03fb522b6060ca9cc8af74ecc2e913 |
| cplcheck.py | 6fa4d77d336ca98304ba436815bff1a7 |
| pin.py | 83ac87294115f9483adbaac0db22f5d0 |
| bfloat.py | d59245cf5ac06f9982f3a82dfc99148a |
| lfcmp.py | 0867e43d077f175787fad58a8789f047 |
| mkfix.py | ecf62e1b5a1c7eb37a98d0a83eed6e43 |
| selftest.py | 2c5cac80ac72ac3590227a17446e8f8a |
| prec.py | 91eb7ad5012e333149cae3ffcfd02066 |
| precv.py | 898b72cd3c1e72d88e3e51c8ccfb0fca |
| precsum.py | 043dad48ea212b0409555b331cf7b1f9 |
| precneed.py | b0f8851bdd9a4767c9c345534e87684e |
| optest.py | 735cf10e9e67e6bf303ddf2d8351187f |
| diag2.py | 2158b43b072c22fc1eaaffc5e29f5718 |
| prodtest.py | 69b04f4280c7aa2866b38c79aa96de9f |
| val936.py | c5678e477a768e73d923e15c199cd377 |
| smoke.py | 8cb8a5599ccd2f7114656031ab099739 |

Byte copies of WP-D's engine (W/code/):

| file | md5 |
|---|---|
| prodbg.py | 0cb8e30eaf989b55a3b7b0cb1e7dcd11 |
| phic.py | 22124672fdf976e7f4e34412b41f5f84 |
| elements.py | 3540b16cd52a1c73b45d519331961795 |
| elemfile.py | 6150d0c5643e2d2feeed1332c9ac3c74 |
| eng/ball.py | 379625b6eb9f57ac736cd8fc5f3f0c2c |
| eng/bjet.py | b574e018269deee28f1b87ed257d2ad0 |
| eng/cells.py | 981202bf6971af4c3b59dc7d11bea68e |
| eng/cells3.py | efc7b11c460d82196c18c87707a5fb81 |
| eng/che.py | 1ceccc224f4c57463fbf033201bf41d4 |
| eng/k3b.py | e1793a7905cfffa8127a786621322d67 |
| eng/letters.py | acf54306059c9ff850b4244bed010233 |
| eng/tm.py | fce63af4967b3a82170c8e559fdd6b23 |
| eng/tmk.py | 2e5430af5691b58f4daf3991910caea9 |
| ref/final3_s1.json | 4207c2a640f7a7439870bf61224c3f10 |
| ref/final3_s2.json | 8435ce31357ced38a38403f565de65b7 |

The mexact rig (W/ref/mex/rig/):

| file | md5 |
|---|---|
| mexact.py | bab9e1745b620bac9e4f529d14276c57 |
| diag1.py | 3037a46e4d6ff4d16c599b26adc86fec |

W/:

| file | md5 | note |
|---|---|---|
| wpd.py | 1477e3e67e2d9cec31da0fd2adf4995b | R-WP-D's fixed copy |
| wpd_orig.py | 4549e84f8fab6e04c31b537c61fb194b | |
| job.sh | 1ce9296dbbd9d77f7aa5d2495ed61ac7 | |
| vm.py | b50e320c1df01ad822ea9a7d4fb211c1 | |
| runfinal.sh | 55b93399495ceeac811a0d6176db0aea | |
| runprec.sh | cefb20375f96a9520a6185cbdb62a587 | |
| draft_A.md | a42b2dfc11d6eb6d8a3194ea2116c0db | earlier draft, superseded by this text |
| draft_B.md | 1f36176c0d7f3c6c5fb30f4fad39fadc | earlier draft, superseded by this text |
| NOTES.md | — | running notes |

Evidence logs (W/logs/):

| file | md5 |
|---|---|
| precv_1A.log | f4afe47620a4e1b45f1527396e69ada6 |
| precv_2A.log | 91f6ba6e4f21de742732b0ea0e33da41 |
| precv_1S.log | 162a90b8458f87a569e6677caff0fd17 |
| precv_2S.log | c3f7533bf43c3901bb434067d1d0f39d |
| prec2.json | 03a22c5c63262784a8d6439e307c6e42 |
| precB1.json | dcf5c48e5d6f77c29edd8c79fed07d7d |
| optest.log | 6cf2e51bad3f2a4261cd52cdaba8b493 |

Final-chain logs (W/logs/final/):

| file | md5 |
|---|---|
| prodtest.log | a66ff5ea5ecbe8d9e3f224cb73e7e537 |
| selftest.log | eea3e210b47d5f14d930b1fea2e37ee0 |
| val936.log | 366d427adb36580a18946297535b2e16 |
| s1x_cplc.log | 392ed5c3fd27268fc55bbfa2dbc5b739 |
| s1x_cplb.log | 918b315dd1bf56273ec780e040796db1 |
| s1x_cpl.log | 12052c64ad03ef6ae14dd1172521d81c |
| s2_cplc.log | 1865d76b9a6d0a4d381aeb2e2c48720e |
| s2_cplb.log | f771770b57e6f865f7b9b789223bea2e |
| s2_cpl.log | 86393881af759b760329730208bb2b39 |
| tB2_cplc.log | e30cf4b37e6d95a5471da64728742b88 |
| tB2_cplb.log | bf09a377bb58c567d267e5e897f8c793 |
| tB2_cpl.log | 0c53e1c155ea7b7fe4eb1e5cea8c3ee3 |
| mock_cplb.log | 46b209f09d908151f4f46adb0dbdecf0 |
| chain.log | fd41f98cbb2cc4b4f6d578fd773fe17a |

[R-WP-CPL] Fixed code (S/rwpcpl/code_fix/; a runnable tree in S/rwpcpl/fixrun/code/):

| file | md5 |
|---|---|
| cpl.py | 39db23ad7f7c34be9c487ed82f1c7a49 |
| cplmod.py | 2367c21d0bd60956f9c38361cfc93ad9 |
| cplcheck.py | 30b26e93d62e885fcb62b73ab7ac4238 |
| selftest.py | 41218e7a57daf37e3c811e520fb55e35 |

Older runs are in W/logs/old/. The tested pilot copies, with their sidecars, are in W/pilot/{s1x, s2, tB2, mock}. W/ is
11 MB in all.
