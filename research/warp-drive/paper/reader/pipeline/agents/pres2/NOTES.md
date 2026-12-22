# P-RES2 notes (writer P-RES2, 2026-12-04)

Scope: BRIEF.md. Engine copied from scratchpad/rig/ (gres.py, lie5.py, lie5c.py, levelS.py, coupling_rec.py, rigio.py,
ceq.py, sub2x.npz, g2row.npz) at 15:40; rig/ is only read. Python runs with -B (no bytecode written into g0*/ or rig/).

## Reading notes
- Frame of the engine (g0/geom.frame): E0 = T/|T|, E1 = (e4 - c e3)/|T|, e_x = d_x/sqrt(g_xx), e_1 = d_phi1/e^A, e_2 = d_phi2/e^B.
  With E+- := (E0 +- E1)/sqrt2: l = e4 = lam E+, n^ = e3/(2 Om^2) = E-/lam, lam^2 = 2 c Om^2 = |T|^2/2 (checked by hand).
  So in (E+, E-, e_x, e_1, e_2) each W_q is one component (W_xx: three diagonal ones), and
  |Ric|^2 = rho^-2 (lam^-4 f_ll^2 + 2 f_ln^2 + lam^4 f_nn^2 + 2 w (lam^-2 ft_lx^2 + lam^2 ft_nx^2) + f_xx^2 + f_11^2 + f_22^2).
- RIG-S1's gres.py uses ONE global chart (h = 2.2499 over [-10, -1.1], h' = 3/2), not Appendix C's element charts
  (h_i 0.61-1.32, h'_j 0.81, 0.85). The certificates are in the element charts, so the conversion must use them.
- The maximising words of G_J (all nodes, both seeds, RIG-S1's data) are (K13)^k, not T-words: rho_t's factor carries no
  u-derivative of the chart. Its growth to u* is rho^-1 = sqrt72/R^4 (2.31 decades from u = -10 to -2.5 = the ratio of ric).
- Test chunk 25 (u = -2.4995, v = 0.5), gres2.py: v0 = RIG-S1 bit for bit (rel 2e-16). log10 max_(|J|<=3) G_J(1):
  v0 2.123, v1 2.028, v2 1.861, v3 1.509, v4 1.509. Gq (mu = 1e-5) v0 -> v4: j=0 -0.63, j=1 -0.33, j>=2 -0.42..-0.44.
  Element charts: Gq up by 0.1-0.25 at j >= 2 (mu small); Gmax unchanged (K-words carry no chart factor).
  Timing 289 s wall for 72 s user (load 5 on 4 cores): needs ~5x faster.
- gres3.py = gres2.py with mode precontraction, pattern sums and an explicit frame rotation (v1 only if GRES_V1=1);
  output equal to gres2 to 4e-16. Chunk of 2 nodes: 77 s wall / 17 s user; GRES_BS=5: 171 s wall / 37 s user, identical
  values on the common nodes. Full lattice: GRES_BS=5, 26 chunks per seed on sub2x.

## 16:00-16:25 (head moved to 50f7165b: P-RIG0 merged as Section 57.38 at 87:9896-10292, md5 bd58f9c6)
- Coordinator: P-XITH drafts extensions of lem:tl5-hfxi-thresholds, -rates (c), -data, -choices; keep off those four.
- Section letter: Φ (labels tl5-hfphi-*); new symbols kept local: F^Φ, E_±, n_α, p^(i)_γ, c^(q,α)_MN, z_(q,α), 𝒴^Φ_MN, 𝒢^Φ_J.
  (λ is the wavelength, ϑ, 𝒵, 𝒦, Ω in use; |T| of def:tl5-hf-frame used instead of a new λ: l = (|T|/√2)E_+, n̂ = (√2/|T|)E_−.)
- Draft sec.md: lem:tl5-hfphi-frame (identity eq:tl5-hfphi-identity), lem:tl5-hfphi-residual ((a) bound and ≤ 𝒢_J,
  the J = ∅ value; (b) (b)-(d) of lem:tl5-hfxi-residual with 𝒢^Φ; (c) per-cell ϱ targets), rem:tl5-hfphi-what.
  Grouping over U for one (q, α) is in the statement (v5 measures it; v4 is an upper bound of the lemma's constant).
- Scratch tree tree/ (chapters, lint.py, assemble.py copied at 50f7165b); merge.sh appends pointer.txt + sec.md after
  rem:tl5-hfxi-what. Checks: lint --chapters 0 hits, assemble --check 0 problems, in-memory [] 0. Section 57.39, Lemmas
  57.306, 57.307, Remark 57.308, displays (57.219), (57.220); chapter 10,423 lines.
- c|t'| < 1/h_i for Appendix C's charts (c = (u+1)(u-1)/(2u^2), t' = 1/(h sqrt((u+1)^2 + a^2))): with the chart factor at the
  point a T-letter's u-derivative costs at most 1/h_i; the growth of t' near u* is cancelled by c in T.
- Run: g3s1 (seed 1, sub2x, GRES_BS=5, TMAX=5) started 16:03, ~3.7 min per chunk, 26 chunks.
- levelS.py (copy) patched: RES2_STOP=<json> stops after the conversion line and writes it; runC.sh = runL.sh's H settings.
  conv.py writes levelS chunk files per (variant, chart); sub2xA.npz = D_A lattice (sub2x rows 0-5 + the row u = -2).
- gres5.py = gres3 + v5 (terms of one (q, α) summed before |.|, k <= 3): diagnostic on three chunks after the main runs.

## 16:35-17:05
- Stopped g3s1 (PID 6238) at 7 chunks to add v4_Gw/v5_Gw: the root over ALL words of one length at one point, then the
  sup (pointwise word sum). Test chunk 16 (u = -1.2592): Gw vs word-by-word Gq at mu small: -0.26, -0.34, -0.39, -0.43
  decades at j = 1..4 (chart g), -0.23..-0.36 (S1). Gmax (rho_t factor) unaffected (a max over words commutes with sup).
- Section: lem:tl5-hfphi-residual (b) now states G^Phi_(j') := sup (sum_(|J|=j') sum_MN (Y^Phi_MN)^2)^(1/2) in place of
  G_(j'), with G^Phi_(j') <= (sum G^Phi_J^2)^(1/2) <= G_(j'); proof via the pointwise bound of (a) and continuity on the
  closure; remark: five steps. Checks pass (lint 0, assemble 0, in-memory [] 0).
- g3s1 restarted 16:47 on chunks 7-25 (old chunks 0-6 kept: no Gw there; conv.py falls back to v4_Gq on them = upper
  bound; rows u <= -5.41 only). Chunk 16 from the test copied in.
- levelS.py: _res2_load(spec) + RES2_MULTI (";"-separated "glob|grid" specs converted in the same run, [res2] lines,
  row['rig_gres'][mu]['multi']); runC.sh takes MULTI as 6th argument. conv.py takes MU as 6th argument; v4w/v5w variants.
- Appendix C new texts: new_target.txt, new_outcomes.txt (old_target.txt, old_outcomes.txt). Applied to appc_new.md and
  linted with the tree's chapters (my section merged): one new hit only, a further [[pending:computational-appc-targets]].
- c|t'| on Appendix C's elements (max over the use interval): D_A 0.27, 0.58 (1/h 1.65, 1.55); (2,D*) 0.33, 0.66
  (0.80, 0.76); (1,D*) 0.28, 0.66, 0.99 (1.21, 1.09, 1.14).
- Lever 3 note: an affine change t -> t/lambda multiplies B_(ab,beta) by lambda^(beta_1) exactly; free per element after
  the certificates are known; gains only where mu^(|beta|/2) B_beta are unbalanced across orders (B^Xi is a max over
  orders). Not measurable without certificates (not entered).

## 17:20 head moved to dc40126f (lem:tl5-hfxi-theta merged as Lemma 57.305; chapter 10,466 lines, md5 bc1425dd)
- lem:tl5-hfxi-residual byte-identical (73 lines through lem:tl5-hfxi-rates); none of my cited labels changed; last line
  of rem:tl5-hfxi-what unchanged (merge.sh assertion holds). rem:tl5-hfxi-what is Remark 57.306.
- Section intro: one sentence added: like lem:tl5-hfxi-residual it concerns 𝒮[s_N[2R̂ic]] and ϱ, common to all the
  theorems of sec:tl5-hfxi, so it serves thm:tl5-hfpsi4, thm:tl5-hfpsi, thm:tl5-hftheta4, thm:tl5-hftheta alike.
- Merged at dc40126f: Section 57.39, Lemmas 57.307, 57.308, Remark 57.309, (57.219), (57.220); chapter 10,615 lines,
  section 87:10469-10615; pointer line 10467 (121 raw, 103 resolved). Checks: lint 0, assemble 0, in-memory [] 0.
- Remark: chart-scale sentence (t divided / h' multiplied by constants; B_(ab,beta) scaled; chosen after certificates).

## 19:00-19:50 seed 1 complete (g3s1 26 chunks; the OOM kill at ~17:50 stopped the first run at chunk 17, rerun 18-25;
## g3row1). Conversions (levelS copy, current ratio interpolation, RES2_MULTI), log10 C_f / rho_t factor:
- (1, D_A), mu 1e-5, sub2xA: RIG-S1 chunks 4.772 / 2.424 (lattice) -- reproduced; v0g 4.772 / 2.799 (row u = -2);
  v0e 4.992; v2e 4.860 / 2.537; v3e 4.563 / 2.187; v4e 4.563 / 2.187; v4we 4.256; v4g 4.333; v4wg 4.002.
  fill test (rows 0-3 from RIG-S1's v0g): v0e 4.968, v4we 4.379 (+0.12): far rows matter for D_A -> no shortcut.
- (1, D*), mu 1e-6, sub2x: RIG-S1 chunks 5.387 / 4.470 (RIG-S1's report 5.417 predates the ratio interpolation, its own
  NOTES 14:10/14:42); v0e 5.681; v2e 5.536 / 4.156; v3e 5.239 / 3.966; v4e 5.238; v4we 4.893; v4g 4.931; v4wg 4.535.
  fill: f03 v4we 4.920 (+0.03), f05 5.024 (+0.13).
- v0 at every node = RIG-S1's chunks to 4.4e-16 (Gq at 1e-6, Gmax at 1).
- per element rho_t factor (v0 -> v4): A (0,0) 1.143->0.527, (0,1) 0.935->0.324, (1,0) 2.799->2.187, (1,1) 2.430->1.830;
  S1 (0,0) 1.787->1.172, (0,1) 1.514->0.907, (1,0) 3.381->2.777, (1,1) 3.028->2.452, (2,0) 4.046->3.492, (2,1) 4.470->3.966.
- maximising words of G_J(1): K13.K13.K13 at every row (v0 and v4), near u* at v = 2.26.
- chart: "g" = element chart rescaled (t/lambda with lambda = h_g/h_i, h' * 1.5/h'_j): v4wg is the conversion of the remark's
  rescaling; it gains 0.254 (D_A), 0.358 (D*) on C_f if B^Xi after scaling is still attained at beta_1 = 0 (certificates).
- seed 2: GRES_NOG=1 (no global chart; RIG-S1's chunks give v0g), runs2.sh 0 14 started 19:47, then 14 26, then g3row2.

## 19:48 head at bcf1825e (STATUS.md only; chapter 87 md5 bc1425dd unchanged; P-APPC2 0f22e34f unchanged)
- STATUS: P-GRD24 merges after P-RES2 (so my section directly follows sec:tl5-hfxi); next item there is "Appendix C's
  statement of rho_t with the factor 2 max G_J" -- my new_target/new_outcomes do that.
- place.md quotes bcf1825e (backup place.md.v2). Crosswalk rows may exceed 121 (repository form, as P-APPC2/P-GRD21).
- seed-2 runs2.sh 0 14 running (PID 841, ~7 min per chunk, RSS 4.7 GB).
- 19:50 sec.md: proof (a) paragraph reflowed (short line 'Likewise for Δ₂/(1 −' removed; '= z_(q,α)' -> ', which is z_(q,α)'); sec.md 146 lines, merged chapter 10,614 lines (section 87:10469-10614); checks: lint 0 (5446 labels), assemble 0, in-memory [] 0.
- 19:51 Write of a report draft refused by the harness (subagent report files): the report goes into the hand-back, as the brief allows.
- 19:53 seed 2 chunk 0 took ~8.5 min (contention): runs2.sh 0 14 will hit the 5900 s timeout near chunk 11; rerun the rest in pieces of <= 10 chunks.
- 21:08 seed 2 chunks 0-13 done (84 min, rc 0). 21:09 runs2.sh 14 22 started; then 22 26; then g3row2.
- 21:15 runs2.sh 14 22 killed (rc 137, OOM: levelI 2.7 GB, solver 2.3, rule 1.5, two G0x levelX2 1.5+0.8) after chunk 14. Rest at GRES_BS=2 into g3s2b/ (runs2b.sh): ci 37-64 (t-row 7 nodes 4-9, rows 8-12); node 4 of row 7 computed twice (deterministic, max harmless).
- 21:40 coordinator: HEAD 453f8e61 (P-GRD24 draft committed; chapter 87 unchanged); keep each job < ~4 GB. My gres3 at BS=2: ~185 MB. place.md quotes 453f8e61, item 5 (round 24): both merged in tree2 -> lint 0 (5464 labels), assemble 0, in-memory 0; P-GRD24 Section 57.40, Lemmas 57.310-314, Def 57.315, Thms 57.316/317, Rem 57.318; chapter 11,019 lines. P-GRD24 uses Phi_Z (local family), prefix tl5-hfpi (distinct from tl5-hfphi).
- 21:58 seed 2 lattice complete: 130 nodes (g3s2 chunks 0-14 at BS=5, g3s2b ci 37-64 at BS=2). 21:59 g3row2 (runrow2.sh, BS=2, under guard.sh: kills my tree above 3900 MB).
- 22:44 seed 2 done (guard peaks 976 / 1823 MB). log10 C_f: (2,D_A) RIG-S1 4.761 (reproduced exactly), v0e 4.979,
  v2e 4.849, v3e 4.551, v4e 4.551, v4we 4.168 (no g chart); (2,D*) RIG-S1 5.313 (reproduced exactly -- so only (1,D*)'s
  5.417 predates the ratio interpolation, rig NOTES line 138), v0e 5.523, v2e 5.395, v3e 5.091, v4e 5.091, v4we 4.712.
  rho factor: (2,D_A) 2.799/2.537/2.187/2.187 (= seed 1); (2,D*) 4.046/3.804/3.492/3.492. Per element: A (0,0)
  1.143->0.527, (0,1) 0.911->0.296, (1,0) 2.799->2.187, (1,1) 2.350->1.745; S2 (0,0) 2.799->2.187, (0,1) 2.350->1.745,
  (1,0) 4.046->3.492, (1,1) 3.618->3.017 (v3 3.138: v3->v4 acts here).
- The "G_over_prog_max" of levelS is NOT the lattice ratio (a different normalisation on its grid); the table's ratios
  are the lattice's: max over nodes of log10(G_j/(7^(j/2) sqrt15 sup_x rho^-1)), recomputed from cv/: (2,D_A) v0e
  0.65 0.98 1.15 1.26 1.33 -> v4we 0.03 0.39 0.46 0.50 0.53; (2,D*) 0.79 1.09 1.26 1.36 1.44 -> 0.38 0.52 0.58 0.62 0.64.
- 22:55 gres5 patched (GRES_NOG; final print without the g chart); rundiag.sh (v1, v5 at seed-1 BS=2 chunks 2, 27, 52)
  under guard2.sh (guard.sh's peak measurement was broken: trailing comma in ps -p; guard2 fixed and tested).
- 23:08 diag chunk 2 (u=-10): v1 between v0 and v2 (k=2,3,4: -0.04,-0.06,-0.07 vs v0); v5 vs v4 at small mu k=2,3: -0.008,-0.012; v5w vs v4w -0.02,-0.03; mu=1 max_(k<=3): -0.048. Chunk ~19.5 min (v1 costly), RSS ~2.3 GB. Seed-2 numbers entered in meas_tables.md (backup .v1).
- 23:27 diag chunk 27 (u=-2.50): v1-v0 k=1..4 -0.008,-0.044,-0.059,-0.069; v5-v4 k=2,3 -0.007,-0.011; v5w-v4w -0.015,-0.027; mu=1 -0.054/-0.058.
- 23:39 diag chunk 52 (u=-1.12, S1 (2,1)): v1-v0 k=1..4 -0.020,-0.045,-0.059,-0.070; v5-v4 k=2,3 -0.004,-0.010; v5w-v4w -0.009,-0.019; mu=1 -0.022 (v3->v4 -0.128 at mu=1 here). guard peak 2386 MB.
- 23:50 new_target.txt: last sentence ties B^ϱ_ij to B^Ξ_ℓ with μ = 1, k₀ = 3 (backup .v1); appc_new.md regenerated; lint with the merged chapters: one new hit only (the pending marker). meas_diag.md written; P-RES2.md built (360 lines).
- 23:55 proofs/P-RES2.md copied once: 360 lines, md5 d6583dc32b649196e1637d7ec242a819. Final checks (section merged at 453f8e61): lint 0 (5446 labels), assemble 0, in-memory [] 0; with P-GRD24 also merged: 5464 labels, 0/0/0. Report goes into the hand-back (Write of report files refused).
