**1. The quantities, the norm, N = 6, Λ_4 = max(Λ_3, L4x).** Confirmed.
- def:tl5-hfg-graded (87:5204): Λ_k bounds ℒ^B π^Z, ℒ^B Γ′[π^Z], ℒ^B D̂Γ′[π^Z] and D̂ℒ^B Γ′[π^Z] for |B| ≤ k − 1 and
  Z ∈ Γ, with Λ₀ = 0 ≤ Λ₁ ≤ … ≤ Λ_N. Λ^R_k bounds ℒ^B R̂ for |B| = k exactly.
- The four families at |B| = 3 are letters6's kinds P, G1, G2 and G3. L4x is their largest |B| = 3 level, so
  max(Λ_3, L4x) bounds every |B| ≤ 3 and keeps Λ_k nondecreasing. LR4 alone is Λ^R_4, with no max, as the text's
  "|B| = k" requires.
- Γ = {T, K12, K34, K13, K14, K23, K24} (87:3983) is che.RL; the Z sums run over che.ZR, which drops K12 and K34 because
  π^K = 0 for those two.
- The norm is k̂ (eq:tl5-wg-khat, 87:2037, k̂⁻¹ = ĝ⁻¹ + 2e₀⊗e₀), che's norm2, through letters.py's nval unchanged.
- The derivative counts are 4, 5, 6 and 6 for P, G1, G2 and G3 at |B| = 3, and 6 for R̂ at |B| = 4, so N = 6.
  N1′ (zeroing order ≥ 6 moves G2, G3 and R̂ and leaves P and G1 exactly) corroborates this.
- K₃ does not use Λ_4: k3b.k3 sets Lk[4] = LR[4] = 0 (read).

**2. Outwardness of letters6.py against letters.py.** Confirmed by reading letters6.py (82e9bb8c) against letters.py
(acf54306) and che.py.
- Walk order: depth first over the suffix closure of the targets, each child C.lie(Zf[w0], parent, dZ[w0]) as in
  letters.py. Selftest check 1 holds the closure.
- nval: identical to letters.py's.
- expand_abs: exact dyadic coefficients 1/4 and |m|.
- The only4 columns: real_matrix's columns ∪ the full-length words. 195 labels per side, 38 of them shorter (K12, K34);
  selftest check 2.
- SAFE4 = 1 + 4·10⁻¹²: a matrix row of n = 195 nonnegative terms rounds by at most γ_(n+1) ≈ 2.2·10⁻¹⁴ (the report's
  1.6·10⁻¹³ for n < 700 is conservative), and BLAS's order or FMA does not matter for nonnegative terms.
- +inf: real_level puts +inf where a value is not finite. A NaN in V fails the V ≥ 0 assertion and is halved down to a
  single +inf cell. cmd_l4 maps anything not finite to +inf again.
- targets_R calls canon without the swap; that adds words and costs nothing in correctness.
- full5 bit for bit:
  - WP-L4's record meas/f5_4.json against the stored N = 5 letters of S/wpd/pilot/s1 L00/c00234: 22 keys × 4 cells,
    0 differ (computed). letters6.py's md5 has been 82e9bb8c since before that run.
  - Rerun here: @FULL5@

**3. Child ∩ parent, level 0 only, the ×10 sensitivity.**
- Child ∩ parent is right: bisect tiles, so a parent's upper end bounds the child, and min(raw, parent) is an upper end.
  An uncomputed level takes raw = +inf. Parents are found through the plan's plev and parent (any earlier level).
  check_l4 holds E ≤ raw and E ≤ parent.
- On a mock run here, level 1 inherited level 0's values exactly, with raw = +inf.
- WPP's sensitivity (meas/wppsens.json) reproduces: ×10 on Lk4 and LR4 at every node moves grq by +0.14 %, +0.55 %,
  +0.022 % and +0.008 % for (1, D_A), (2, D_A), (1, D*) and (2, D*), KD by at most +0.077 %, and K, Kp, Kr, K0 not at
  all. ×100 gives 1.6 % and 6.1 % for the D_A cases, ×1000 20.9 % and 65.3 %. Lk3 and LR3 ×2 give up to 1.0 %.
- The interpolated percentages and the scope: m5.

**4. 𝒞_f.**
- j′ ≤ 4 at level four: kmax = 4, k = 0..4.
- μ: mu_up gives the least binary64 number ≥ the decimal, checked exactly by the selftest. Binary64 1e-5, 3e-5 and 3e-6
  are above their decimals; 1e-6 is below and is moved up. The configuration stores the decimal string ('1e-5').
- Monotonicity: lem:tl5-hfphi-residual's weights z_(q,α) carry nonnegative powers of μ (in phic_fast: μ^((k−|α|)/2) and
  μ^((k−|α|−1)/2) with |α| < k), so 𝒢^Φ is nondecreasing in μ. The computed bound at mu_up bounds 𝒢^Φ at the decimal μ
  whether or not the computation is itself monotone.
- The fast phic: l4/phic_fast.py is 1871c3b7, byte-equal to S/rphif/code_fix/phic.py, R-PHI-F's confirmed fixed copy.
  load_phic_fast holds the md5, refuses a second installation, and cmd_cf checks prodbg took it.
- gphi_element_prod's max_batches is a total batch-index bound, so `ndone + slice` is right. Its checkpoint meta (μ,
  kmax, batch, cells_md5, case) refuses a mismatch.
- The s2batch bitwise claim: m2. The ×100-in-μ blind spot and its cheap check: m3.
- "Fast always larger": m1.

**5. The selftest.**
- Patched copy: 62 of 62 (6.6 CPU-s, 79 MB). Its first 34 lines are byte-identical to v1's own run (34 of 34) and to
  W/logs/st_fixorig.log.
- Thirteen one-line mutants (R/tools/mutants.py, R/logs/mutants.log, 84.5 CPU-s), ten killed: no parent min; a 0.999
  factor on the intersection; mu_up without the rounding (the selftest raises); check_cf without its μ test; check_l4
  without its parent test; check_l4 without its max test; the gate always open; next without the parent wait; a NaN
  kept in Gw; SAFE4 below 1.
- Three survive: SAFE4 = 1.0, L4 = L4x, and real_level without its +inf line (n2).
- Fixed copy: @STFIX@.

**6. The patch.**
- `patch -p0` of both diffs onto fresh copies of P/wpd.py (1477e3e6) and P/run/worker.sh (dfb8bd63) applies cleanly and
  gives 0f8a467e and bf878311, as §8 says, byte-equal to W/wpd5. code/ is identical to P/code and S/wpd/code;
  wpd_run.sh is unchanged.
- v1 equivalence, end to end (R/eq):
  - a mock run of 4×4×4 cells, initialised and driven to DONE by one worker loop under v1 and under the patched code;
  - the same 12 jobs, all 337 arrays of the 11 stores and plans bitwise equal, DONE.json equal;
  - verify and progress print the same lines;
  - on a copy of S/wpd/pilot/tB2 (prod, 720 cells), `next 0` and `next 1` give GPHI 2 1 and WORK 0 0 under both, and
    verify and progress print the same lines;
  - config.json differs only in engine['wpd.py'], as it must.
- Enable after DONE.json on a copy (R/eq/pe): next hands out L4 0 0 … L4 0 7, then L4 1 0 from the parents, then DONE.
  verify passes with 9 complete. With 8 pending it also said "0 problems" (M1).

**7. Interactions with the long run.**
- DONE semantics: M1.
- The coupling addq: it writes config.json once per pass and then only cNNNNN.cpl.npz. addq's glob c?????.npz does not
  match cNNNNN.l4.npz. The patched addq refuses the name l4. cplmod 2367c21d and WP-Z's 2d86d7dd (read, not reviewed)
  check only code/ entries of the engine record, so a patched wpd.py does not trip them.
- The order: install after the addq, never concurrently with it. The command lines: above.
- Installing now against after the letters finish: above. With `when done`, nothing differs before DONE.json, so later
  costs nothing.
- In-flight claims are released by resume's find (depth 2 covers l4_Lnn/cNNNNN and cf/el_I_J). worker.sh removes the CF
  claim after each slice, so next hands the element out again until its record is written.
- Patching a script while bash runs it was not needed: the order above installs with no worker alive.

**8. Validation.**
- W (word by word at 4 points) and C (containment): read from val6_s1.json and the logs.
- D (108 points): val6dense.json reproduces the table of §5.1 (cell 0: 1.95, 3.08, 7.74, 7.44, 6.96; G2 against the
  minimum 15.8; all contained; the order-2 control fails everywhere).
- N3c's numbers follow from val6dense's maxima and the stored Λ_3, Λ^R_3.
- The e2e record runs/tB2 L00/c00100.l4.npz carries L4x 5,413.5 / 5,508.3, LR4 5,445.1 / 5,498.6, L3 695.6 / 698.2 and
  L4 = L4x, computed, letters6 82e9bb8c, 1,452 CPU-s, as §5.1 says.
- 𝒞_f at μ = 1e-5: vcf_P1.json, vcf_P1f.json and the negative controls (drop_q5 rejected at x-node −0.125, the right
  code at μ = 1e-7 not rejected) match §5.2.
- Reruns here: @VALRERUN@

**9. Costs and their labels.**
- The two L4 models reproduce: 1,183 + 70n gives 107 CPU-s per cell at 32 and 87.5 CPU-h for 88 × 32 + 8 × 8 cells;
  1,441 + 5.5n gives 50.5 and 42.8.
- The basis: the 4-cell only4 job (1,463.1 CPU-s, logs/j2b_only4_4.log) fixes the intercept for the central slope 70.
  The optimistic slope mixes a production job (1,452.0 at 2 cells) with a pilot one, so it is not a slope measurement;
  it is labelled optimistic.
- The 12-cell job (timeout, > 2,040 CPU-s, started 04:03, before and after p1A's start at 04:41) gives a slope of at
  least 72 (n1).
- 𝒞_f: 5,184 × 23.6 = 122,000 CPU-s = 34 CPU-h; × 191.9 = 276 CPU-h; ×8.1; ×4.3; (43 + 34)/2 ≈ 39 and (88 + 34)/2 = 61 h.
- Labels: every figure is labelled estimated or computed as it should be.
- p1A's own letters cost 17.6–21.3 CPU-s per cell over its first seventeen 32-cell chunks under today's load (its
  chunks.log), against WP-D's 14.

**10. Weights.** Confirmed. Nothing in letters6.py, the wpd.py diff or phic_fast.py reads the energy identity's weights
z, z̲ (def:tl5-hf-current). The z inside phic_fast are 𝒢^Φ's own z_(q,α), built from μ, n_α and p^(i)_γ.
