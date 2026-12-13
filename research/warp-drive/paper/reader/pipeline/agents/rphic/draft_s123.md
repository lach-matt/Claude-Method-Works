## 1. Transcription

**§1 of the report against the text.** I read ch87 lem:tl5-hfphi-residual (10509–10596), lem:tl5-hfxi-residual
(10121–10175), the a^U_α rules (4040–4057) and P-APPC2 1205–1253 beside §1, symbol by symbol. Every definition §1 states
is the text's: n_α pointwise in (u, v) (10513); p^(i)_γ with the supremum over all of −1 < x < 1 (10514); c^(q,α)_MN
with the sum over U inside the absolute value, |U| ≥ |α| (10519); the three forms of z, with min(α₃+1, 2) p_α/(1 ± x) at
|α| = k (10521–10523); 𝒴 and 𝒢^Φ_J as a supremum over V × S³ (10525); the ρ⁻¹ slots at J = ∅ (10527–10528, closed form
10532); 𝒢^Φ_(j′) with the words added at a point before the supremum (10539); part (c) at μ = 1 (10545). P-APPC2's three
points are cited at the right lines (1216–1222, 1219, 1251).

**phic.py against the text.** No departure that could lower a number:

- `n_sup` bounds n_α over the cell's whole u-ball (`xi_derivs_ball`), so it is at least the text's pointwise n_α at every
  point of the cell. The ξ-derivatives and the t_(ab) table agree with 10513.
- `p_tables` encloses ∂^δ e^(2P), ∂^δ e^(2Q) and ∂^δ e^(−2S) over the cell's (t, σ) box times 32 x-pieces covering the
  closed [−1, 1], the poles included; `p_sup` forms 10514 from them with the binomials, the μ powers and `n_sup`. A
  supremum over the closed interval is at least the text's over the open one.
- `stage2t` adds the terms of one (q, α) over U before the absolute value (10519), applies the z of 10521–10523, puts
  ρ⁻¹ in the J = ∅ slots, and forms 𝒢^Φ_(k) by adding the words' squares at a point before bounding (10539).
- The top Δ terms cancel (1 ± x) against ρ⁻¹e^(−2P_i), as the report's D4 says, and the slot swap on chart B (P ↔ Q)
  is applied consistently in `Side`, `stage2t` and `rhoP`.

**D1–D9 against gres5.py** (`fl/gres5.py`, md5 1b280829, the same file as `S/pres2/gres5.py`):

| | gres5.py lines | the report's citation | which side gres errs on, against the text |
|---|---|---|---|
| D1 | lattice nodes from the grid file, line 28 (P-RES2's `sub2x.npz`: 13 t × 10 v × 9 x); phase samples, line 35 (NPH line 23, 16 phases); Klein images, `_PERM` 36–37 and `ORB` 41, applied at 359–367 | 35–41 | low: a maximum over samples is at most the supremum |
| D2 | `Pal`, 218–228: `sx` takes the maximum over the run's own x-nodes | 218–227 | low |
| D3 | v4/v4w, 300–330 (|a|-weighted, triangle inequality over U); v5/v5w, 331–356 (the terms of one (q, α) added before the absolute value; the comment at 331 says so) | none | v4 high; v5 as the text |
| D4 | `GC4` with min(α₃+1, 2) = `np.where(A3 >= 1, 2, 1)`, 273, 308, 323, 351 | none | as the text |
| D5 | the 'A' and 'B' weights, 266–271 and 313 | none | as the text |
| D6 | the J = ∅ slots, 324–325 (v4) and 352–353 (v5); `CMUL`, 74–75 | none | as the text |
| D7 | P-RES2's `levelS.py`, not gres5 | — | either side |
| D8 | `APP`, line 27 | none | either side (a different function) |
| D9 | the real-word walk `VA`, 184–186; `Ars`, 287 | none | as the text at points |

So D1's citation names the phases and the orbit images but not where the lattice comes from (line 28), and D3–D9 carry no
line numbers. Both are wording (n3).

## 2. Soundness

I read every step the enclosure passes through. **I found no enclosure that is not a bound.**

- **Stage 1.** The words ℒ^(J∖U)𝒲_q are formed in order-3 TMK arithmetic from TMK jets, outward rounded. `tlin`
  (phic.py 216–228) reduces each to a first-order model in the cell variables: mid = c[0], linear part c[1:4], radius
  Σ|c[4:]| + rad. That is valid because `tmk._tables` orders the monomials by degree, so indices 1–3 are exactly δt, δσ,
  δx, and every monomial of degree ≥ 2 is at most 1 in modulus on [−1, 1]³.
- **The operators** A(Lv) = Y_L A(v) + Σ_r ζ_r A(v)[α − e_r] reproduce 4040–4057 for T and the four Z_±±, with K12 and K34
  taken as i·m at the mode reached; checked term by term in `expand` and `expansion_matrix`.
- **n_α**: a bound over the cell's u-range, as above.
- **p^(i)**: 32 x-pieces of half-width 2⁻⁵ over [−1, 1], the poles included (`p_tables`).
- **Stage 2** (`stage2t`, 816–1006):
  - `_tmmul`, `_powtm` and `_mulx` are valid first-order products; `_powtm`'s remainder ½|p(p−1)|M₂X_h² + p M₁X_e is a
    valid Lagrange bound.
  - The phase factor's Taylor remainder (E1 = 1j·d·m1·ph) bounds e^(i m·θ) on each box.
  - `_lin_abs` (792) linearises |c| only where c keeps one sign on the box, and bounds it by its supremum otherwise.
  - G_J² ≤ q0 + 2Σ_j|q_j| + q2 + junk (991–993) and 𝒢^Φ_(k)² ≤ W0 + 2Σ_j|Σ_J q_j| + W2 (1001–1002) are valid bounds
    of a sum of squares of linear forms plus radii on w ∈ [−1, 1]⁵.
  - The low columns (μ-power ≤ 10⁻², only when μ < 1) are bounded without phases by the absolute sums of their
    coefficients, which is at least their value at every phase.
- **The D4 × D4 reduction is tested, not proved, in the report** (the selftest compares the fundamental domain plus the
  Klein images with the whole torus at k ≤ 2, nb = 1). It is valid, by this argument, which the report should carry (m4):
  1. The phase maps θ_i ↦ −θ_i and θ_i ↦ θ_i + π/2 are isometries of the S³ factor that fix u, v and x, and the
     background does not depend on the phases.
  2. Each maps every letter to ± a letter: a reflection only changes signs (K23, K24, K12 for θ₁), and a quarter turn in
     θ₁ (θ₂) exchanges K13 ↔ K23 and K14 ↔ K24 (K13 ↔ K14 and K23 ↔ K24), up to sign. These are `_PERM`'s permutations.
  3. The sign of a word's image is the product of its letters' signs, the same for every split J = U ∪ (J∖U), so it comes
     out of the sum over U and the absolute value removes it.
  4. a^U_α is a coefficient of ∂^α in (u, v, x), which the maps fix; n and p depend on (u, v, x) only.
  5. The real frame maps to ± itself, and c is an absolute value, so every 𝒴_MN is unchanged.
  Hence G_J at the image point equals G_(π(J)) at the original point, and the maximum over the words over the torus is
  the maximum over the fundamental domain of the orbit maxima, which is what `word_orbits` takes. 𝒢^Φ_(k) needs no
  images, since the sum over all words of one length is invariant under the permutation.
- **Outward rounding.** Every float bound carries UR/ETA inflation (`rup`, `_up`, the (1 + nU) factors at 993 and 1002). The
  float phase boxes leave gaps of an ulp between neighbours; those points are covered by the remainder slack. Nothing to
  repair.
- **element_grid and element_cells** (1127–1148). I checked all 14 elements (`S/rphic/chk_grid.py`): every cover is
  contiguous and reaches U_ij in t and σ and all of [−1, 1] in x; the widest half-widths are t 0.0309, σ 0.0569,
  x 0.0625; the counts are 1,296 / 1,728 / 2,448 per element, 15,552 and 14,976 per seed, as reported. The endpoints are
  floored and ceiled to the 2⁻²⁴ grid with no margin before rounding (n4). The measured outward margins are 5 × 10⁻⁹ to
  6 × 10⁻⁸, and 0 only at the chart's own edges t = ±1 and σ = ±1, where the computed endpoint is exact.
- **The jets path** (1039–1045). Truncating a jet to order kmax by `BJet(v.c[:nidx], N)` is valid, because `bjet.basis`
  is ordered by total degree (I checked that the order-3 basis is a prefix of the order-4 and order-5 bases). The path
  checks the jets' order N but **not their Taylor-model order K** (m3): `gphi_cells` sets `TK.set_order(K)` and then
  multiplies the passed TMKs with order-K tables, so jets built at another K (RIG-LIE2's K4 route) would meet tables of
  the wrong size. Most such mismatches raise a shape error, but `_cmul`'s large-shape branch fills only the first
  kc(K) rows of an `np.empty` array. The fix is one assertion: every passed TMK has `c.shape[0] == TK.kc()`.

## 3. Selftest

**Re-run** at nice 19 on my copy (`S/rphic/out/selftest_r.log`): PASS in 206 s wall, 112 CPU-s, 900 MB. Every figure is
the builder's: the Gram deviation 0; Gmax ratios 1.0316 / 1.0628 / 1.0854 and Gw 1.0632 / 1.0950 / 1.1639 at k1–3; the
phase domain against the torus 4.1 × 10⁻¹⁶ and 5.7 × 10⁻¹⁶.

**The negative controls fail for the right reasons.**
- `drop_epszb` (ε's z̄-component zeroed) is caught by the Gram check, at 0.768: the frame stops being k-unitary.
- `drop_q5` (the q = 5 terms dropped) is caught by containment: Gmax falls below the float at every k, 0.896 / 0.932 /
  0.949, and Gw at k1 and k2 (0.933, 0.980). At k3 its Gw is still 1.05 above the float, so the Gmax check is the one
  that catches it at every k.
- `diag.py` reproduces gres5's v5 at FIX_NODE to seven digits (k1 1.3557487, k3 12.376036; builder's
  `out/diag_n16.log`), which pins the float side of the containment.

**What the selftest does not cover** (m5; each is covered elsewhere or by argument, but not by the selftest):
- stage 2 on chart B (only the Gram check runs there); validated at A(0,0), S1(1,1) and S2(0,1), x ∈ [0.5, 0.625];
- μ < 1, k = 4 and the low-column path; validated in the table at the case μ and in t9;
- `p_tables` over the full x-range: the selftest passes gres's p through `ptab=`, so the 32-piece supremum is never run
  in it;
- wide cells, `n_sup` over a wide u-range, and `element_grid`/`element_cells`;
- the jets path (t11 covers it);
- the Klein reduction at k = 3 and 4 (§2 gives the proof);
- containment is checked against float samples, so the selftest shows that the bound is not below the floats, not that it
  is a bound; that rests on §2.
