# R-WPE-K notes
- start 2026-12-11. HEAD bdbe175b. WPE-K.md md5 6c584e14 ok; ch87 134adfed ok.
- MD5SUMS -c 197 OK; MD5SUMS a3ac2ff2 ok. ratetest diff vs rwpe fix: only dont_write_bytecode, sys.path, set_kappa. lib/* identical to wpe/lib.
- Item 5 DONE from records (rd.py copy): all §7 deltas reproduce (1A V0 +0.05706 vs B0, +0.25183/+0.37676 vs R1c2p, V0x cost 0.0365; 2A/1S/2S V0, V0x, V0c, K2 all match). vt1/vt2 = B0's in every run; x = B0's. Renamed B0/B0x runs used wpek/r/phi_1A_B0*.npz (now V0) — ok. R1c2p json identical (849faf0c).
- cpu_failed_noceq.log says rc 0 but runs.done rc 1 (chainR records run1.sh rc). 79.2 CPU-s ok.
- κ: KAP grep in levelM_wpe: list in §6 complete apart from diagnostics (350,371,1392) and dump (1611,1759). Helpers no kap. B4/Eo4/Ei4 from LF.assemble no κ. One KAP for κ and κ′ in evaluator.
FINDINGS so far:
 m1 §7 601-609: "ϑ 0.6875/0.75/0.75/0.875" are run's θ (field th), not ϑ1; ϑ1 = 0.005613/0.001871/0.004297/0.001289.
 m2 D_A deltas vs B0 include strip [u_N,u*] that B0's φ omits (R-WPE m3) — not said.
 m3 line 32 "proved ... (b) the floors" — floor values are float LP optima.
 m4 Lemma 3 proved on stub (nested corner ranges); §8 717/728 apply to WP-D enclosures needing nesting/intersection.
 n Φ in D_A stops at u_N (phi_ends), "Φ_o(u_N)" undefined.
 n 2.7% "to move from one to the other": chord->tangent is 5.4%; 2.7% is chord->K.
 n §2 split: R1 pays polygon loss too; like-for-like cover ~12.6%/6.5%.
 n Lemma 4 ray points for t>100 map to A<0.
 n stub enclosure exact up to corner-interp rounding.
NEXT: cand.py rest, chk_inputs, r2check reruns 1A + 1S, an7 2A, wpd 1A, t_wpek, jobs.log, kap.log.
- code copy at rwpek/code (paths sed'ed; diffs only path), ev copy at rwpek/code/ev. jobs.log there.
- chk_inputs rerun: identical output, PASS. (n: report's minima list gives P0-P3 1.15e-9 = 1A's; min over 4 grids is 2.67e-11.)
- costs.py rerun: 7,283.7 reproduces; by-case evaluator sums ok. cand_1A_a rc -15 (224.2 s) included, not mentioned (n).
- rate files consistent: cand == cov rates == phi V0 file (tao_0 non-hat); Phi ends 9.0791+9.5258 etc; depth hists ok.
- V0 strip [u_N,u*] Phi: 1A 0.0228*7.5105 = 0.171 (~0.037 dec), 2A 0.122 (~0.026 dec) -> m2.
- **2S V0c: scale exactly 1.0272 but cubv sup 1.0272047 -> V0c cubv sup 1.0000046 > 1 (false "passes all four")** -> run an7 to confirm.
- 1S: 1.01209385/1.0121 = 0.999994 ok; 2A 1.0224598/1.0225 ok.
- kap.log matches §6 table. Stub inputs κ-free confirmed (q from cdb file, ex from PX.extra, GQ/GX from growth file).
- Text: def "Fix κ,κ′" — no value pinned; κ_m in 𝔰₁ (4628), tilt (H4); evaluator comment "fixed by def" overstated (n). Evaluator one KAP for κ,κ′ -> mixed κ≠κ′ needs code change (§11.5 n).
- Lemma 4: slopes t>100 or t<0.01 map ray points outside orthant (10 of 21) (n). 2.7% model < measured 3.0% (n).
- Lemma 3 for WP-D enclosures needs nesting/intersection (m). V0c 'by Lemma 3' is the scaling remark (n).
- t_wpd tests are Weyl/arith tautologies; not covered: Lemma 2/3 directly, sliver split, strip, vertices τ1/knot-knot completeness, mkphi.
- R2 rerun 1A own chol: JSON identical to WPE-K's (max 0.9999996214934226, q, chol 26713/0, depth hist). 84.6 CPU-s, 130 MB. Report's "184.5 CPU-s with Cholesky" is the whole job (own+d1+d2+pt8); own alone 89.6 (n).
- 1A cover reaches u=-2.0 (u*), 166 strip cells to depth 4 (max lam .99995); D* covers reach up(-1.1).
- 1S depth-9 cells at u in [-1.1553,-1.1546], v [2.294,2.303] — interior rectangle [-1.1623,-1.1484]x[2.2605,2.3882], 9 u-nodes before u*; τ1 there crosses a_o knot -1.13691; same spot as cubic excursion. Report "near u*=-1.1 where last u-column ends" imprecise (m).
- §2 split: R1 and R1c both inner -> R1c's excess over R1 (12.6/6.5%) is all cover; 9.3/3.4% is cover net of R1's own polygon loss (m).
- K1c/K2 records match; Kelley final R2 rerun on scaled rates (not inferred).
- line 32 floors 'proved' -> m (next sentence qualifies). V0c 2S -> M if an7 confirms.
- [20:02] r2own1S (bvq5cx70u) still running (~2:15 CPU, load ~6 from W-L2). Wrote code/chk_refine.py (Lemma 3 refinement check: children of sampled leaves vs parent λ; and λ at scale s vs λ/s). Queue after r2own1S: an7 2S V0c, chk_refine 1A, t_wpek quick/wpd/kelley, evaluator V0 1A.
- [20:06] r2own1S done: JSON 'own' identical to WPE-K's (max 0.9999998798632583, 50,239 chol pass, 0 disagree, depth hist [31..452]); 153.8 CPU-s, 171 MB.
- [20:06] an7 V0c 2S (×1.0272), all four models: lin 0.97070, geo 0.97068, **cubv 1.0000045893 (1 point, (-1.5442,1.4265))**, cub 0.99720. 38.0 CPU-s, 442 MB. M1 CONFIRMED. Made r/v0c_2S_fix.npz (×1.02721) to test the fix.
- NEW candidate finding: Mbar diagonal (4j,4j+1; j>=1) = B diag (can be <0) + 2*O (>=0): |Mbar| < |B|+couplings there, so "uniform 0.199 % input widening is enough" (§8 item 1, line 97-98, 711-712) does not follow from Lemma 8 as stated. Wrote code/wabs.py to measure (W = blockdiag|B| + O; direct test at d_in 0.199 %).
- wpd JSON records match §8 table (1S min delta 0.0099959, prints 1.000 %).
- text: prop:tl5-xt-seed (87:3218-3224): seed fails (T) for κ_m <= 0.01967 / 0.01100; rem 3245. cor:tl5-xt-data holds for every κ,κ′ (ĝ_♮).
- [20:07] an7 V0c 2S at ×1.02721 (r/v0c_2S_fix.npz): cubv sup 0.99999 (0 above 1), cub 0.99719. 21.0 CPU-s, 432 MB. Fix works.
- [20:13] wabs 1S (V0x, d_in 0.199 %): rhoW = rho on all 753,585 pieces (max diff 2e-15); min delta 0.009996 either way; direct uniform 0.199 % widening -> max lambda 0.99624 (passes). 115.6 CPU-s, 196 MB. Reason: B diag negative only at k = 2, 3 (1A min -0.0015 at k=2; 1S -1.41 (k=2), -5.40 (k=3)); B00, B11 >= 6.2e-4 on all grids; couplings O enter only rows 4j, 4j+1 -> no cancellation on any diagonal entry. So 0.199 % holds; the report's argument omits this fact -> m (not M).
- [20:16] chk_refine 1A: 3,895 parents (2,000 tightest + spread; 6 sliver skipped), 15,563 children: 0 children above parent, child max 0.99833; x1.01 on parents: max 0.9900986351, lambda(s)-lambda/s in [-9.5e-14, 8.5e-14]. 36.7 CPU-s, 144 MB. Lemma 3 holds in float on the sample; 'exactly' is to 1e-13.
- [20:16] t_wpek quick: 26 of 26 PASS, 2.5 CPU-s, 238 MB (log code/out/t_quick.log).
- [20:17] t_wpek wpd: 4 of 4 PASS (max 0.999990066 over 3,750 pieces; 3,750 of 3,750 pieces Mbar>=0; min 1.000010033). 5.7 CPU-s.
- [20:21] t_wpek kelley: 5 of 5 PASS (rounds 20.28397 20.40929 20.41630 20.42019, final max 0.9999999, gap 0.0048 %, control 1.0010/95 cells). 86.5 CPU-s, 262 MB. Next: evaluator V0 1A (SUF B0).
- [20:27] evaluator V0 1A (SUF B0, my phi copy identical to wpek's): levelV json BYTE-IDENTICAL to wpek/ev/..._V0.json (md5 6efe0228). f -19.55312, rho -19.40319, th 0.6875, vt1 0.005613, vt2 0.03, x 0.2. 110.0 CPU-s, 1,055 MB. Next: cand.py 1A VL4~kc rebuild.
- [20:38] cand1A (cand.py 1A VL4~kc, rays computed afresh): rc 0, 198.8 CPU-s (rays 175.7), VmHWM 1,056 MB. cand_1A_VL4~kc.npz BYTE-IDENTICAL to wpek's (md5 d237b82a), phi_1A_VL4~kc.npz too (md5 21164782). Log line: 19,636 pts, 431,992 rows, knots 47+70, node lam 0.995724, Phi 9.0791+9.5258=18.6049, a_i loc.min 4. Total my jobs 853.8 CPU-s. Next: fill placeholders, assemble review.
- [20:45] Review written: S/reader/reviews/R-WPE-K.md md5 eaa889816fb2e5172e275db438f8ad43 (copy in rwpek/R-WPE-K.md). Fixed copy rwpek/WPE-K.fixed.md md5 4c26b41f1f27048da47f970fdc4225d4 (42 replacements). Verdict CONFIRMED WITH THE FIXED COPY. Next: hand back.
- [20:46] disk line corrected to 16 MB; review md5 now d14e655397912294c3544638a8f63166
