# P-GRD24 notes
- 2026-12-04T15:22:33Z start; read BRIEF, SCOPE-D.
- Chapter 87 at HEAD 2a368a83 = 56924576's (md5 0061f4d3, 9,641 lines): SCOPE-D's line numbers hold as they are.
- Merge order: rem:tl5-hfpsi-what -> P-GRD23 (sec:tl5-hftheta) -> P-RIG0 (sec:tl5-hfxi) -> mine. Pointer line goes into
  rem:tl5-hfxi-what (the last remark before my section).
- Index: Π (labels tl5-hfpi-). After sec:tl5-hf's heading Π occurs only as the product sign (87:4327, 87:9134); Υ is
  out (υ heavy), Δ is out (Δ₁, Δ₂ of the residual, P-RES2's subject), ϕ out (φ).
- 𝔨₁: 49 lines in 87, every one the constant of |D̂_(∂_γ)Ψ|² (grep).
- 𝔨_dir closed form: min_(θ>1) max(A + θB, C + θ/(θ−1) D) = ((A+B+C+D) + ((A+B−C−D)² + 4BD)^(1/2))/2, with
  A = |T|⁻²𝔨_γ, B = |T|⁻²(1 + κ′/c), C = λ_M⁻¹𝔨_γ, D = λ_M⁻¹|∂_γ^∥|²𝔨_(E₁) + (1 + κ′/c) tr M⁻¹.
- ϱ part of the column, exact: residual (1 − 𝔥)(1 − 𝔵^z)P_C + nonlinear (1 − 𝔥)𝔵^z P_C + H 𝔥 P_C = P_C, so C_(1,ϱ) takes
  |∂_γ^1| exactly (with 𝔥 = 𝔰₁ and the factor (1 − 𝔥) kept on the residual and the nonlinear terms).
- p24n/: levelD.py copied (md5 22ef6e30); mkI.py = mkH reps (asserted to give levelH md5 20ad723f) + mkD reps + the new
  bracket with X^Θ (1 − 𝔵^ψ, 2𝔵^ψ) under P23REC -> levelI.py md5 f285cc9d. runI.sh: variants q_d, q_dDK, q_dD, q_dK.
- 15:31:38 chain A (PID 2793, autogroup nice 10, jobs nice 19): base q_d 1 6 D_A (must equal p23n's q_d_w5s), then
  q_dDK at 1 6 D_A, 2 6 D_A, 1 4 D_A, 2 4 D_A. Expected ~60 min.
- 15:46:42 base check done: levelI q_d at 1 6 D_A against p23n/levelV_s1_6_-2.0_vq_d_w5s.json: 10,935 common leaves, 164
  differ by at most 3.6e-15, no top-level key added or missing, target −26.7902 in both. The run took 15 min (p23n's: 7.3),
  the machine being loaded by the solver and rule processes (nice 5).
- Section drafted (src.md one paragraph per line; wrapsrc.py -> sec.md). Scratch tree tree/: P-GRD23, P-RIG0 merged by
  merge.py as their Placements say, then mine with the pointer line in rem:tl5-hfxi-what: lint 0 hits (5,457 labels),
  assemble --check 0 problems, in-memory [] 0. Numbers: Section 57.39, Lemmas 57.306–57.310, Definition 57.311,
  Theorems 57.312, 57.313, Remark 57.314, displays (57.219)–(57.226); chapter 10,689 lines, section 87:10295–10689.
- Chain A will be cut after its third job (watcher bjru18qkx kills only PID 2793, the chain shell) so that no chain
  passes 100 min; later chains via chainX.sh (setsid -w, background, each < 100 min).

## Re-base to HEAD 50f7165b (coordinator, about 16:05)
- bd323cdc merged the fixed P-GRD23 (md5 f1ecd35c) as Section 57.37 at 87:9644-9895; 50f7165b merged P-RIG0 as Section
  57.38 at 87:9896-10292 (chapter 10,292 lines, md5 bd58f9c6). proofs/P-GRD23.md and P-RIG0.md are gone from proofs/.
- The fixed copy differs from the draft I merged in 22 lines of sec:tl5-hftheta (lem:tl5-hftheta-small excepts the
  comparisons; k_1^D on the nonlinear part of l_D^psi; X^Theta in the equality claim; 1/(1-x); recovery constants formed
  with s_1). None touches what my section uses: checked lem:tl5-hftheta-rec (form with k_1^(D,r), k_1^r at 87:9759) and
  def:tl5-hftheta-constants (87:9786-9788, matches my l_D^Theta with k_1^(D,r) overall). P-RIG0's text and both pointer
  lines are identical to my old merge; lines 1-9641 identical to 2a368a83.
- Greps redone on HEAD: k_1 on the same 49 lines; capital Pi after 87:3650 only at 4327, 9134; no new symbol or prefix.
- Placement: kept at the end, after sec:tl5-hfxi (no printed number moves; chapter is in merge order); item 4 gives the
  other place's numbers (mine 57.38, 57.298-57.306, (57.216)-(57.223); hfxi 57.39, 57.307-57.314, (57.224)-(57.226),
  lines +397); item 5 P-RES2 (merged first) and re-basing.
- Fresh scratch tree tree2 (copy of HEAD working tree) + merge2.py: lint 0 hits / 5,457 labels; assemble --check 0;
  in-memory [] 0; numbers 57.39, 57.306-57.314, (57.219)-(57.226); 10,689 lines, section at 87:10295-10689.
- chainA cut after "started 2 6 -2.0 q_dDK" (16:02:25); chainB (bswlh9y7n) runs 1/2 6 -1.1 q_dDK after it.

## Re-base to HEAD dc40126f (coordinator, about 17:20)
- lem:tl5-hfxi-theta merged as Lemma 57.305 in sec:tl5-hfxi (87:9897-10466); rem:tl5-hfxi-what is Remark 57.306; chapter
  10,466 lines md5 bc1425dd; the rem's last two lines (my quote) unchanged, now 87:10465-10466; prefix to 9893 unchanged.
- Coordinator asked for one sentence on how lem:tl5-hfxi-theta carries over: added to rem:tl5-hfpi-what (src.md, sec.md
  403 lines): holds with index Pi; x^Pi with x^(psi,Xi); words proof closes like (iii),(iv); in (c) s_Pi not monotone
  (Sigma^Pi moves), use an s allowed by lem:tl5-hfpi-c1 (a) for each s_1 (|dg| or dg^1 on a set where b_Pi <= b_o).
- tree3 (HEAD dc40126f copy) + merge2.py: lint 0 hits / 5,458 labels; assemble 0; in-memory [] 0; Section 57.39, Lemmas
  57.307-57.311, Def 57.312, Thms 57.313, 57.314, Rem 57.315, displays (57.219)-(57.226); 10,871 lines, 87:10469-10871.
- Placement re-based (items 1-5); other place: mine 57.38 (57.298-57.306, (57.216)-(57.223)), hfxi 57.39 (57.307-57.315,
  (57.224)-(57.226)), its heading 9897 -> 10302.

## Runs (q_dDK on round 23's headline q_d_w5s)
- Level 6 done (all four): gains +0.084/+0.078/+0.148/+0.146 on −26.790/−24.598/−35.891/−31.132; optimum round 23's;
  s_* binds (closing 2.89/2.25/4.88/4.53 dec away); C_P0 leads by 0.207/0.132/0.060/0.028; glob max 0.43/0.47/0.42/0.45
  (4,677 calls); kg/k1 0.340-0.342 D_A, 0.340-0.373 D*.
- Level 4 seed 1 D_A: −20.544 (+0.044 on −20.588); optimum moves (theta .75, x .08, s1 5.86e-5); closing binds (0.01);
  glob max 0.237 (4,305 calls). The closing takes S_F + S_M (levelI lStot = logadd(lSF, lSM)); log S_F 14.572 -> 14.467,
  S_M 14.671 unchanged; log(S_F+S_M) 14.925 -> 14.882 (−0.043), so the gain is the sum's fall; S_F -> 0 gives at most
  0.211 more of the sum.
- chainD (PIDs 19377/19378) runs 2 4 D_A (started 18:22:08); chainE1 (22376/22378) then 1 4 D*; chainE2 to launch after.
- comp2b.src drafted with @@ placeholders for level 4.
- Level 4 seed 2 D_A: −19.475 (+0.069 on −19.544), optimum round 23's; closing binds (s_* 0.015 away); S_F 13.550 ->
  13.377, S_M 13.640; sum 13.898 -> 13.829 (−0.069 = the gain). Correction: S_M > S_F already at round 23's base in
  BOTH D_A seeds (seed 1: 14.671 vs 14.572), not "now larger". glob max 0.329.
- 19:37 chainE1 reached its background time limit and was killed WITH its job (1 4 D* at its last mu, 48 min in): my
  error, I should have cut the chain shell by PID before the limit. chainE2 (waiting on it) killed by PID 27856. Rerun
  1 4 D* as chainF1 at 19:39 (own background command); 2 4 D* to be launched on its own after it.
- HEAD moved to bcf1825e (STATUS.md only; chapter 87 md5 bc1425dd unchanged). tree4 = fresh git archive of HEAD +
  merge2.py: lint 0 hits / 5,458 labels; assemble --check 0; in-memory [] 0; merged chapter md5 67669204 = tree3's.
- Level 4 seed 1 D* (rerun, 19:39-20:28): −27.150 (+0.101 on −27.251); optimum moves (x .65 -> .60, s1 1.74e-4 ->
  1.71e-4; mu 1e-6, pair .0043/.1, sb 3e-4, th .75, split .95 kept); round 23: s_* bound, closing 0.012 away; now the
  closing binds, s_* 0.017 away; S_F 20.670 -> 20.479, S_M 20.638 -> 20.637; sum 20.955 -> 20.866 (−0.089); gain =
  0.012 + 0.089. C_P0 leads k_rec by 0.094 (base: k_rec by 0.024), C_1 0.297 below; glob max 0.239; root −0.800 /
  −0.716 / −0.376, lead 0.84, lD 0.014, lJ 0.15. chainF2 (2 4 D*) launched 20:28:48 on its own.
- Level 4 seed 2 D* (20:29-21:23): −23.952 (+0.144 on −24.096); s_* binds, closing 0.079 away (round 23: 0.161); S_F
  17.520 -> 17.364, S_M 17.355; optimum moves (x .80 -> .85, s1 4.92e-5 -> 5.21e-5, sb 1e-4 -> 3e-4, split .95 -> .9;
  mu 3e-6, pair, theta .8125 kept); C_P0 leads k_rec by 0.035 (base k_rec by 0.047); glob max 0.434 over 5,740 calls.
- comp2b/comp2c finished (S_M bullet: S_M already larger at round 23 in both D_A seeds; larger after this section in
  the three closing-bound cases). build.py: 693 lines, md5 ca2a1591; no LONG, no bad start; chapter text 1-403 = sec.md.
- 21:3x copied once to proofs/P-GRD24.md (md5 ca2a15915036fce4b6747578420710d0, 693 lines). No job of mine running.
