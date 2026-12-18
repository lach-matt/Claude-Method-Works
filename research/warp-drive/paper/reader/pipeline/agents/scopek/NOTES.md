Sat Dec  5 07:15:13 UTC 2026
# SCOPE-K notes (scope of round 26)
Start 2026-12-05 07:15. HEAD 59f4c703. Chapter 87 11,019 lines.
07:20 scopek/ set up: levelJ.py = pgrd25/levelJ.py (md5 f8fc0999; kept as levelJ_f8fc0999.py), ceq.py, targets.py, cmpH.py, prD.py,
  capcheck.py, runJ.sh, chainT.sh (G -> scopek); base/ = round 24 records (_w5s); p25/ = writer's round-25 records and logs (copies).
07:22 base-check chain launched (bg b8mwk32is): L4 s1 D_A _ZSY and L6 s1 D_A _ZC with the unpatched copy.
07:22 my PIDs: 22839 bash, 22840 timeout, 22841 chainT, 22862/22863 runJ, 22864 levelJ (job 1)
07:45 Joint k_dir derived (k-Gram of the five columns of X_gamma; k := dual of P_1's quadratic form, diag(1, 1/(c k'), k_par) on (e4, e3, leaf)):
  k(dg, v_ab) = alpha_ab/(sqrt(c) O) - k_par dg^1 alpha_ab = 0 (dg^1 k_par = 1/(sqrt(c) O)); k(dg~, E1) = 0; k(dg, dg~) = 1 - k'/c.
  So G = blocks {E0, E1} (2x2) and {f_j} (k_gamma M^-1):  k_dir^J = max(lam_max[[|T|^-2 k_g, |T|^-2 (1-k'/c)], [., |T|^-2 k~_g + k_l']], k_g/lam_M),
  k_l' = k_E1 |dg^par|^2 R^-2 e^(2(P+Q)) + k~_g tr M^-1 (dx is M's eigendirection with eigenvalue R^2 e^(-2(P+Q)), lem:tl5-hf-fields (a) proof).
  chkjoint.py: closed form = brute-force lam_max(L L^T) to 2e-15 over 20000 random frames; joint <= text always (min 0.059, median 0.665 there).
07:46 levelK.py (md5 5697c404) = levelJ_f8fc0999.py + SK_JNT (1: k_l', 2: k_l), SK_ULO (upsilon lower end at N>=6), SK_X1 (1: k_0^j in the
  remainders of X_1; 2: pointwise (k_2' + w1 k_0^j)^1/2), SK_YP (admissible rule on the products X Y'). mkK.py writes it. runK.sh/chainK.sh.
  Not yet run. levelJ.py untouched (chain running).
(correction: the two entries above stamped 07:45/07:46 were written about 07:35.)
07:34 base check L4 s1 D_A _ZSY: scopek record = p25 record, 4963 leaves, 0 differ (leafcmp.py, rel 1e-9).
07:40 levelK.py now md5 f429af9a (copy levelK_f429af9a.py): + SK_YT (admissibility test and chosen Y' in the text's form
  c_1 (d_gamma^1)^2 against 2|d_gamma|^2/u_M), SK_STAT recorded under SH_STAT['sk']. All SK_* off reproduces levelJ.
  chainK.sh: "[JT=] chainK.sh WAITPID 'SUF|ENV|S N U MU|PRE'"; PRE exported (G0V_SB, G0V_SPL), ENV -> G0V_ENV.
07:42 L6 s1 D_A _ZC base job running (PIDs 25087 timeout, 25088 runJ, 25089 levelJ). Writer's took 12.7 min.
Analyses so far (see report): K^upsilon at its floor (diag Hessian attains the recovery bound); only slack is the upsilon range
  at N>=6 ([1/7,7] from 3u+6/u<=45); C_1 ~ (XY)^(1/4) so k_dir enters at about 1/4 x lead share.
07:47 chain 1 launched (bg bahsueeu4; PIDs 26762 bash, 26836 timeout, 26837 chainK; waits on 22841): restricted runs at the round-25 optima
  (cases.sh: one theta, one t2, sb*, split*, XL = 0.05 and x*; runK.sh now takes G0V_TH/G0V_TH2): _KR0 L4 s1 D_A, _KR0 L6 s1 D_A
  (validation against -20.2966 / -26.5006), then SK_JNT=1 (_KJ1) at L4 s1 D_A, L6 s1 D_A, L4 s1 D*, L6 s1 D*.
07:46 base check L6 s1 D_A _ZC (levelJ f8fc0999) against p25 (made with levelJ 54f24f8c): 4077 leaves, 0 numbers differ; the one difference
  is the env key SH_YCON absent from the writer's record (54f24f8c did not record it). Both base checks pass. Base chain done (PIDs gone).
07:52 levelK.py -> 25e8c952 (copy levelK_25e8c952.py): + P6, the joint ratio at the suprema of k_rec (L4, x=XD) and of M^(N-4) (L6), per mu|t1|t2(|x), in SH_STAT['sk']. Swapped during chain 1's first job (which runs f429af9a); jobs 2+ use 25e8c952. Inactive without SK_JNT.
07:56 levelK.py -> 52c57d10 (copy levelK_52c57d10.py): + P7 SK_THC, the third way's theta chosen apart for the two transfers (C_S^(f,Om): into W by lem (a), into B' by lem (b); C_S^(h,Om): into |J|=1 words and into h): max(min E1, min EB). Inactive by default.
07:56 restricted validation FAILED to reproduce: L4 s1 D_A _KR0 (XL = {0.05, 0.08}, one theta/t2/sb/split) gives -20.2920 against -20.2966,
  entries C_P0 13.000 / k_rec 13.062 against 13.008 / 13.071. Cause (deduced): the face weights are optimised jointly over the integrands of
  every x in XL (faceopt over PIDX for all x, levelK ~1054), so the x grid changes the constants. And the restriction saved only 20 %
  (9.8 min against 12.3). So: full grids, as the writer ran, and gains taken against the writer's records. Chain 1 stopped by exact PIDs
  (26837, 26836, 28321, 28320, 28319) during the _KR0 L6 job; the _KR0 records are kept and used nowhere.
07:57 chain 2 (bg bihngt4cz; PIDs 28446 bash, 28447 timeout, 28448 chainK): full-grid SK_JNT=1 at L6 s1 D_A, L4 s1 D_A, L4 s1 D*, L6 s1 D*.
08:01 FIRST MEASUREMENT: joint k_dir / text over the whole lattice at s1 u*=-2.0 is 0.968 (min) / 0.980 (median) / 0.980 (max);
  the R block (k_gamma/lam_M) leads nowhere. So the joint form is worth ~1 % in k_dir, ~0.002 decade in the entries (1/4 x lead share).
  Chain 2 shell 28448 stopped (exact PID) after its first job; that job (28472/28473/28474, L6 s1 D_A _KJ1) runs on as an orphan.
  levelK.py -> 6da656ac (copy): + P8, a fuller [SK] print (k_l'/k_l, kappa/c, the Gram entries). k_dir ratio is set before the N loop, so
  it is the same at both levels for one (seed, u*): three P21DIAG=1 runs (exit after the faces) give the other three lattices.
08:01 chain 3 (bg bbmgy201m; PIDs 29032 bash, 29033 timeout, 29034 chainK; waits on 28472): _KD diag (P21DIAG) at s2 -2.0, s1 -1.1, s2 -1.1; _KJ1 L4 s1 D_A; _KYB (SK_YT+SK_YP), _KX2 (SK_X1=2), _KTH (SK_THC) at L4 s1 D_A.
08:07 COORDINATOR: round 25 confirmed and merged (fixed copy 3e674db5, merge b5a3b43b). Chapter 87 now 11,410 lines, md5 b6e4459e;
  checked: the diff 59f4c703 -> b5a3b43b is a pure append after 87:11019 (391 lines), so every earlier line cited stands. sec:tl5-hfomega is
  Section 57.41 at 87:11022-11410 (lem rot 11049, kgp 11055, zero 11086, cs 11101, transport 11143, fam 11166, mixed 11221, factors 11233,
  def constants 11297, thm hfomega4 11314, closing4 11321, thm hfomega 11355, rem what 11373). Quote chapter lines from b5a3b43b; cite
  Omega by these lines, not proofs/P-GRD25.md. Review notes/reviews/R-P-GRD25.md (557 lines):
  - thm:tl5-hfomega4 holds for every choice; admissibility enters only containment; (d) of lem:tl5-hfxi-theta carries at N = 4 only for an
    admissible choice (m1) -> a wider admissible rule must keep S_M^Om <= S_M^Pi and r_M^Om <= r_M^Pi with the constants formed as in (a).
    Review 87-side: S_M^Pi, r_M^Pi integrands carry X^u[k2]^1/2 and Y^l[k2]^1/2 where Omega's carry X^Om, Y^Om; comparison is term by
    term with nonnegative w_t, c^Mq1, c^Mq2. So a per-face PRODUCT rule (SK_YP) keeps it term by term.
  - n2: S_F 14.272; Z1's share 0.065; at L6 the entry M^(2) falls 0.0013-0.0018 where the optimum does not move.
  - review says SD_KDIR is found by bisection on the joint constant (the text's k_dir of lem:tl5-hfpi-dir); global d^2 = 6 max|DZ|^2 bounds d_K^2.
  - A-APPC3 is re-pinning Appendix C: not mine, do not work on it.
08:11 L6 s1 D_A _KJ1 (SK_JNT=1, full grids, levelK 52c57d10): -26.4992, +0.0014 on -26.5006; M2 20.324 (was 20.325), leads C_P0 by 0.139;
  optimum unmoved. Joint ratio at M^(2)'s supremum 0.9716 (every t1|t2|x); kappa/c 0.0202-0.0265 over the lattice; k_l'/k_l >= 0.99999.
  Deduced figure was ~0.002: confirmed. Orphan job ended; chain 3 now on its _KD diag runs (started 08:11:31).
08:13 levelK.py -> bd73ecb2 (copy levelK_bd73ecb2.py): + P9, diagnostic only (inside try), at x = XD in the S_M block: the share of Y_1^2's
  first part p1 (u-weighted |D Psi_B|^2 against k_2') against the column p2, at the chosen option; X_1's remainder share (sqrt(w1) r_mu);
  the lead share sqrt(k_dir)/sqrt(LP2) of the column; all at the face of max X_1 Y_1 and as quantiles. SK_STAT['p9'][mu]. py_compile ok.
  Chain 3's jobs after the running _KD diag pick it up.
  Also: the exact upsilon range. k_sharp^2 - 5 k_tr^2 = h(3h + 3/sqrt2 - 2)/(1-h)^2 >= 0 for every h in [0,1) (k_tr^2 = (1 + h/sqrt2)/(1-h)^2).
  So (3u + 6/u - 9) k_tr^2 <= 9 k_sharp^2 holds where 3u + 6/u <= 54, i.e. u in [9 - sqrt79, 9 + sqrt79] = [0.11181, 17.89]; the other
  condition k_R^2 <= 8 k_sharp^2 needs u >= 1/36 and k_T^2 <= 8 k_sharp^2 needs u <= 38/3. So lem:tl5-hfr-low holds on [9 - sqrt79, 7]
  (and on [9 - sqrt79, 38/3]) for every h. [1/8, 7] is a round subset. Price: SK_ULO = 0.11181 at L6 D_A (and UWIDE as the upper figure).
08:15 _KD s2 -2.0 (diag): joint/text 0.968 / 0.980 (median) / 0.980 (max), R block leads nowhere; kappa/c 0.0202-0.0265; same as s1 -2.0 to 1e-4.
  |T|^-2 k_g 1.028-1.289, k_g/lam_M 0.007-0.21, k_l 0.022-0.63, a12 0.99-1.22: the T block dominates; ratio ~ 1/(1 + kappa/c).
08:26 _KD at u* = -1.1 (D* lattice), s1 / s2: joint/text min 0.847 / 0.893, 1 % 0.887 / 0.899, 10 % 0.903 / 0.906, median 0.971 / 0.971,
  max 0.980; R block leads nowhere; kappa/c 0.0202 to 0.115 (0.027 median) -> the ratio falls where kappa/c is large. |T|^-2 k_g up to 4.5,
  a12 up to 3.6. So at D* the gain depends on where the face sup of C_1's transport sits: 1/4 x 0.84 x log10(r) = -0.003 (r 0.97) to -0.015
  (r 0.85). Needs a full D* run: _KJ1 at L4 s1 D* goes first in chain 4.
08:38 L4 s1 D_A _KJ1 (bd73ecb2): -20.2960, +0.0006 on -20.2966; closing binds, s_* 0.050; k_rec 13.069 (was 13.071); X1Y1 part of S_M
  14.35002 (was 14.35005): the joint barely touches S_M. rJ at k_rec's sup 0.9716.
  P9 (diagnostic, at x = XD, mu 1e-5): Y_1^2 is 98.4-99.1 % its first part mu c_0 k_2' (median 0.988; 0.988 at the face of max X_1 Y_1,
  u there 1075, form 2): the weight is pinned at u_M by admissibility, and the column (with sqrt k_dir, 0.39-0.52 of its sqrt) is ~1 %.
  X_1's remainder sqrt(w1) r_mu is 0.07 / 0.11 / 0.36 (min/med/max) of X_1, 0.33 at the face of max X_1 Y_1.
  => what is left in X_1 Y_1 is the pinned weight (Y_1 ~ (mu u_M c k_2')^1/2) and a third of X_1 in the remainder. Relaxing the pin is the lever.
08:48 L4 s1 D_A _KYB (SK_YT=1 SK_YP=1: the rho half in the text's forms, products per face): -20.1743, +0.1224 on -20.2966 (free upper
  figure 0.136: 90 % recovered). Optimum moved: x 0.08 -> 0.12, theta 0.75 -> 0.6875. Closing and s_* now tied (s_* 0.000 away); k_rec leads
  C_P0 by 0.065; entries C_P0 13.028, k_rec 13.093 (thresholds larger). X1Y1 part 14.350 -> 14.068; S_F 14.276. u on faces 87/95/237 against
  u_M 750/750/1000 (form 2 everywhere). Y_1 now -0.67 decade on old (median; was -0.34). P9: p1 share 0.50/0.55/0.82 (0.80 at XYmax): balanced.
  text old / eval old rho part: -0.009 decade (so the gain is in the new part: (dg^1)^2 ~ |dg|^2/2 and c_1 = 1/u). Yp_text new/old +0.168
  (allowed by X_1's fall, -0.177 median).
08:49 levelK.py -> 84e4181f (copy levelK_84e4181f.py): + P10 (diagnostic, in P9's try): a certified test of the Y half. The text's old
  Y_(o,t) is [v0^6 R^-3 (mu(u_M + 18|D dg|^2/u_M) + 2 |dg|^2 l^2/u_M)]_t^1/2 (one supremum); its u-part alone gives the lower bound
  Ylo = (mu u_M max v6R3)^1/2. The evaluator's new Y bounds the text's new from above. So min over taken faces of log10(Ylo / Y1new) >= 0
  certifies Y_(o,t) <= Y_(o-old,t) in the text's forms. u_M per face recovered from the old part with rho, as SK_YT does.
  Deduced beforehand: _KYB's Y1 ratio max -0.467 against the crude slack 0.301 (separate sups x2, dgam^2 <= 2|dg|^2) -> certified with ~0.17.
  Chain 3's _KTH picks it up; to test the writer's own admissible runs I add a rerun of their setting (_KZY) to chain 4.

## 08:52 t_(3,0), t_(3,1) definition (lem:tl5-hfe-face (c), 87:7476-7478)
- t_(r,0)(t;u) := [v0^(2r) R^-3 (u + 2r^2 u^-1 |D dg|^2)]_t, t_(r,1)(t;u) := [2 u^-1 v0^(2r) R^-3 |dg|^2]_t: separate face suprema.
- So the text's old Y^l (87:7581) = (mu t30 + t31 l^2)^(1/2) with separate sups, as the evaluator forms it (levelK 1749-1755),
  except the evaluator uses dgam = dv + KAP sqrt(du2) >= |dg| and Ddg (upper bound) => evaluator old >= text old.
- P10's lower bound: text old >= sqrt(mu u_M max vr) (drop 18 u^-1 |D dg|^2 and the t31 term), vr = v6R3 at nodes (exact
  function; grid max <= sup, the same grid standard as everywhere). u_M recovered from Y'^l: u_M = [2 vr dgam^2] (7 sig/Y')^2
  -- the evaluator's own u_M, consistent. So P10 is a valid certificate of the Y half in the text's forms where c10 >= 0.

## 09:00 _KX2 (SK_X1=2, pointwise (k2' + w1 k0^j)^1/2 in X_1's remainder) at L4 s1 D_A
- -20.2200, +0.0767 on -20.2966. Closing binds, s_* slack 0.046; k_rec leads C_P0 by 0.065 (entries C_P0 13.028, C_1 12.858,
  k_rec 13.093; all three rose 0.02 because x moved 0.08 -> 0.12, th 0.75 -> 0.6875).
- x1 log10(new/old) at x=XD: min -0.194, median -0.049, max -0.032. P9 unchanged (pinned weight 98.8 %).
- Admissibility (no SK_YP) still on Y' alone, so the gain is S_M's product directly.

## 09:03 SK_X1=2 justified from the text
- lem:tl5-hfj-face (a) (87:9146-9155) proof: |Psi|^2 = k0^j P0 and |D Psi|^2 <= k2' P1, P0 + P1 <= e_o + k' e_i (complementary parts),
  the statement giving only max(alpha k0^j, beta k2'). In X_1 (lem:tl5-hfomega-mixed proof 87:11258-11261; same as hfu-mixed
  87:7169-7175) each monomial of R'_(J,B) is <= Lambda_a |Psi_(sigma B)| -- zeroth order -- so the remainders give
  varpi1^(1/2) Z_g, Z_g := (sum_C mu^|C| |Psi_C|^2)^(1/2), not varpi1^(1/2) J_g. Then D_g + varpi1^(1/2) Z_g <=
  (k2' + varpi1 k0^j)^(1/2) ((1-kk') eps_g)^(1/2) pointwise by Cauchy-Schwarz on the split. So
  X^Om_1 := C_E3 x3^(1/2) [(k2' + varpi1 k0^j)^(1/2)]_t, <= the present one at every point (k0^j <= k2^j, sqrt(a+b) <= sqrt a + sqrt b).
  Containment (b) unaffected (new X^Om_1 <= old X^Om_1 <= X^u_1 [k2]^1/2).
- Drafting: the split as a clause of lem:tl5-hfj-face (a) (from its proof), Z_g and its bound in lem:tl5-hfomega-fam (c), the
  proof's sentence at 87:11258-11261, the definition at 87:11229.
09:03 chain 4 launched (bg b1e5exxjp; waits on 29034): _KPK (SK_YT SK_YP SK_X1=2 SK_THC SK_JNT) L4 s1, s2 D_A; _KUL (SK_ULO=0.11181) L6 s1 D_A; _KYB s2 D_A; _KX2 s2 D_A; _KJ1 L4 s1 D*.

## 09:17 _KTH (SK_THC, theta per transfer) at L4 s1 D_A: +0.0000
- leafcmp against p25 _ZSY: 4963 leaves, 0 differ (only the sk stat added). max(min E1, min EB) = min max(E1, EB): one transfer
  dominates at every theta where the third way is chosen. Worth nothing; C_S^f -1.11, C_S^h -0.98 unchanged.
- P10 at this run = the writer's own admissible optimum (the record is theirs to 1e-9), so _KZY is not needed:
  yhalf_cert log10(Ylo/Y1n) min 0.048, median 0.171, max 0.297 over the faces; u_M recovered 750-1000.
  => round 25's admissible choice passes the Y half in the text's forms too, with 0.048 decade to spare (closes R-P-GRD25 n3's
  caveat for this case). Lower bound: text's old Y^l >= (mu u_M [v0^6 R^-3]_t)^(1/2).

## 09:30 _KPK (SK_YT SK_YP SK_X1=2 SK_THC SK_JNT) at L4 s1 D_A: -20.1442, +0.1524 on -20.2966
- now s_* binds, closing 0.012 away; k_rec leads C_P0 by 0.064 (entries C_P0 13.038, C_1 12.867, k_rec 13.102); x 0.08 -> 0.14.
- beyond the free choice's 0.1358 (p25 _ZSC). u 87-121 against u_M 750-1000. P9: first part of Y_1^2 now 0.47-0.59.
- P10: Y half certified in the text's forms, log10(Ylo/Y1n) min 0.371, median 0.501.
- SK_YT record: text old / eval old -0.011 to -0.009 (dgam vs |dg|).
09:34 chain 4 (b1e5exxjp) was killed at 09:34 by the tool's 30-min default background limit (I gave no timeout parameter); _KPK s1 done, _KPK s2 lost mid-run. Chain 4b (bg bfrzg1dai, timeout param 100 min, shell timeout 5900): _KPK s2, _KUL L6 s1 D_A, _KJ1 L4 s1 D*, _KYB s2. Chain 5 later: _KDD s1, _KYT s1, _KX2 s2.

## 09:48 _KPK at L4 s2 D_A: -19.0710, +0.2340 on -19.3050 (free choice +0.1337)
- closing still binds, s_* 0.022 away; k_rec leads C_P0 by 0.166 (entries C_P0 11.198 C_1 11.124 k_rec 11.364). th 0.6875 -> 0.75.
- x1 log10(new/old): min -0.458, median -0.152, max -0.125 (X_1's remainder share 0.31-0.74 at s2, larger than s1's 0.07-0.36).
- u 52-87 against u_M 422-562 (grid points 10^(21/8), 10^(22/8)). P9 first part 0.46-0.54. P10 min 0.299, median 0.518.
- joint ratio at k_rec's sup 0.9717.
09:49 chain 5 (bg boedcbfyh, waits on chain 4b's chainK 10720; timeout param 100 min, shell 5900): _KZY L4 s2 D_A (writer's setting, for P10 at s2), _KYT L4 s1 D_A (SK_YT alone), _KDD L4 s1 D_A (SH_DDF=0). _KX2 s2 dropped (X's share at s2 read as K - P).

## 10:02 _KUL (SK_ULO = 0.11181) at L6 s1 D_A: -26.4997, +0.0008 on -26.5006
- M2 20.32539 -> 20.32457 (-0.0008); s_* binds, closing 2.853; M2 leads C_P0 by 0.139.
- at the new sup: ups 0.1215 (interior; was 1/7 at the bound), K_over_KS 0.6969 -> 0.6877 (-0.0058 decade at the point),
  ups_lo_frac 0.878 at the new end. The entry fell only 0.0008: the supremum moved (the one-point figure, -0.0058 to
  -0.0085, is an upper figure, as it should be).
  Correction of the reading above: the sup point need not move. C_1^r is formed with 43^(1/2) k_Gamma^ups / K_sharp^ups
  (lem:tl5-hfr-fam), and k_R(ups)^2 = k_sharp^2 + (1/ups - 1) k_tr^2 rises as ups falls, so C_1^r rises (about +0.005 decade
  if the point is the same) while K falls 0.0058; the rule's interior optimum ups = 0.1215 nets -0.0008. My deduced -0.0085
  counted K alone. (deduced)

## 10:25 _KJ1 (J) at L4 s1 D*: -27.0235, +0.0095 on -27.0330
- k_rec 20.41061 -> 20.40114 (-0.0095), C_1 20.11361 -> 20.10369 (-0.0099); s_* binds, closing 0.117; k_rec leads C_1 by 0.297.
- joint ratio at k_rec's sup 0.898 (rJ_krec_sup). Deduced 1/4 x 0.84 x log10 0.898 = -0.0098 on the entry; measured -0.0095.
- L6 D* has the same upsilon at the sup as L4 D* (0.182 / 0.214), so likely the same points: deduced about +0.0095 at L6 s1 D*.
10:25 stopped my own waiting chain 5 (12255, 12254, 12253; it had started no run) to add L6 D* J runs: the task asks the joint at the suprema in all four L6 cases. Chain 5' (bg bbz65z4lj, waits on 10720): _KZY L4 s2 D_A, _KYT L4 s1 D_A, _KDD L4 s1 D_A, _KJ1 L6 s1 D*, _KJ1 L6 s2 D*. L6 s2 D_A J not run: identical lattice, L4 s2 D_A ratio at the sup 0.9717.

## 10:38 _KYB (P) at L4 s2 D_A: -19.1808, +0.1242 on -19.3050 (93 % of the free 0.1337)
- closing binds, s_* 0.037; k_rec leads C_P0 by 0.162; x 0.12 -> 0.06, th 0.6875 -> 0.8125. u 62-143 against u_M 422-562.
- P10 min 0.276, median 0.512. K - P at s2 = 0.1098 (X's share in K), against 0.0300 at s1.

## 10:51 _KZY (all SK off, writer's setting) at L4 s2 D_A: -19.3050, +0.0000
- leafcmp against p25 _ZSY s2: 4,963 leaves, none differ (only the sk record added). A fourth base check.
- P10 at the writer's s2 admissible optimum: yhalf_cert min 0.0165, median 0.144, max 0.280 (log10). Passes, thinly.
  uM9 recovered 421.7-562.3 (points of the evaluator's grid of weights 10^(21/8), 10^(22/8)).
- So R-P-GRD25 n3's caveat is removed at s2 too for the writer's own choice (0.016), P's (0.276), K's (0.299).

## 11:04 _KYT (P0 = SK_YT alone) at L4 s1 D_A: -20.1839, +0.1128 on -20.2966 (92 % of P's +0.1224)
- closing binds, s_* 0.010 away; k_rec leads C_P0 by 0.065. u at 200-280 on the faces (uM 750-1000). P10 margin min 0.305.
- textold_over_evalold -0.011..-0.009: the text's old Y' is below the evaluator's, so SK_YT is the conservative side.
- So most of P needs NO text: the condition is already stated in the text's forms (87:11237-11238 against 87:7582);
  only the program's test was coarser. SK_YP (products) adds +0.0096 at s1.
11:05 queue chain 6 (waits on chain 5' chainK 16512): _KYT at L4 s2 D_A (mu 3e-05), to price P0 at s2.
11:05 chain 6 (bg bas6g7t1w; PIDs 21858 bash, 21859 timeout, 21860 chainK; waits on 16512): _KYT L4 s2 D_A.
11:06 mkK.py -> ed96fa7d (copy of the old: mkK_6dfc849d.py): + P11 SK_NOCL, diagnostic only: leps = leps_s (the closing dropped),
  the ceiling on the rule's grid of any lever on S_F and S_M. levelK.py -> bc0651f4 (copy levelK_bc0651f4.py); off = identical.
  Why: "after K the closing is 0.012 away" is read at K's point; the rule re-optimises, so it is not a bound on a further
  S_M lever (P' had s_* 0.010 away, yet K gained 0.040 more). The ceiling needs the run.
11:07 chain 7 (bg bhjehvgn5; PIDs 22402 bash, 22403 timeout, 22404 chainK; waits on 21860): _KNC (K's switches + SK_NOCL) at L4 s1, s2 D_A.

## 11:17 _KDD (D: SH_DDF=0, d^2 = 0) at L4 s1 D_A: -20.2960, +0.0007 (the upper figure of any pointwise d_K^2)
- closing binds, s_* 0.049 away. C_P0 falls 0.455 decade (13.008 -> 12.553); C_1, k_rec unchanged; k_rec now leads C_1 by 0.233.
- So D is worth nothing to the figure, but it would move the second entry at L4 D_A: once k_rec is lowered by a new
  construction, the next entry would be C_1 (0.233 below k_rec at the writer's point) instead of C_P0 (0.064 after K).
11:17 chain 5' on _KJ1 L6 s1 D* (levelK bc0651f4).
11:40 stopped my own waiting chain 7 (22404, 22403, 22402; it had started no run): its 5900 s limit from 11:07 would have cut its second run, since the L6 D* runs take ~25 min each. Re-queued as chain 7' with a fresh limit.
11:41 chain 7' (bg b9yz6ls0y; PIDs 26939 bash, 26940 timeout, 26941 chainK; waits on 21860): _KNC at L4 s1, s2 D_A.

## 11:43 _KJ1 (J) at L6 s1 D*: -35.6698, +0.0089 on -35.6787 (run 25:19)
- M2 27.510 -> 27.501 (-0.0090); C_1 27.203 -> 27.193 (-0.010); s_* binds, closing 5.259 away; M2 leads C_1 by 0.308.
- rJ_M2_sup 0.898 at all 31 (mu, t1, t2, x) keys. Deduced 1/4 x 0.82 x log10 0.898 = -0.0096; measured -0.0090.

12:04 chain 5' (bbz65z4lj) hit its own 5900 s limit (counted from 10:25, when it began waiting, not from its first run):
  its chainK shell died, but the L6 s2 D* _KJ1 job (runK 27358, python 27359, started 11:43:11) runs on as an orphan,
  and chain 6 then started _KYT s2 (runK 29317, python 29318) at 12:04:06 -- two jobs at once. 12:05: SIGSTOP to my own
  29318 so that only one runs; SIGCONT when 27359 ends. Its runK timeout (1800 s) counts the pause; the job needs ~13 min.
12:08:43 27359 ended; SIGCONT 29318 (_KYT s2).

## 12:08 _KJ1 (J) at L6 s2 D*: -30.9507, +0.0060 on -30.9567 (the orphan run, complete; record written 12:08)
- M2 23.577 -> 23.571 (-0.006); C_1 23.219 -> 23.212; s_* binds, closing 4.518 away; M2 leads C_1 by 0.359.
- rJ_M2_sup 0.8968 at all 31 keys; deduced 1/4 x 0.81 x log10 0.8968 = -0.0096, measured -0.006 (an upper figure, as it should be).
- klp_over_kl at s2 D* >= 0.999995; at s1 D* >= 0.99895.
12:09 removed my hand-written end line from runs.done: runK.sh itself wrote 'end 2 6 -1.1 q_dDK_KJ1 rc 0' at 12:08:42.

## 12:2x coordinator: S-RIG (notes/reports/RIG-S3-A2.md, 8f29e4d3): DZ1, DZ2, zfr are not all valid bounds; ZT holds
- DZ1 = {1: 2.19, 2: 1.78}: proved sup 2.1399 (1,D_A) 1.9582 (2,D_A) 2.5162 (1,D*) 2.1795 (2,D*) -> holds only at (1, D_A).
- DZ2 below the proved lower bound at three seed-1 points; zfr exceeded at 2 of 180 points (ratio up to 1.022).
- Not patched (coordinator: only if needed; DZ-FIX measures the targets). Where they enter levelK.py:
  DZ1 :19; DZ2 :91, :768; Lie terms of the couplings P2 = 3 sqrt7 DZ1, P3 = 2 sqrt7 DZ2 (:100-103) -> a[], al[] (:124-126) -> alpha (coupling);
  C_S: DD2 = 6 DZ1^2 SH_DDF, mz = mu zfr^2 (:315-316), zfr (:369); k_rec: z1' = 3 sqrt(ZT^2 + 6 DZ1^2), z2' = 2 sqrt7 DZ2 (:789-790),
  k1 = KSK (1 + z') + RS + FA alpha (:792); :1653-1675, :1889 (z1k, z2k, krec_z). None in :1700-1800 (X_1, X_2, Y_1, the Y' test).
- z1' ratio with valid DZ1: s1 D* 6.323/5.547 = 1.140; s2 D* 5.419/4.458 = 1.216. k_rec's z1-term share 1.6 % / 2.3 % -> ~0.001 / 0.002 decade.

## 12:20 _KYT (P') at L4 s2 D_A: -19.1914, +0.1136 on -19.3050 (91 % of P's +0.1242; products add +0.0106)
- closing binds, s_* 0.047 away; k_rec leads C_P0 by 0.162; u at 121-169; P10 margin min 0.258. x moved 0.12 -> 0.06.

## 12:33 _KNC (K + SK_NOCL, the closing dropped) at L4 s1 D_A: -19.7490, +0.5477 on the writer's, +0.395 above K
- The optimum moves far: x 0.8, t1 0.0187, t2 0.1, sb 0.001, sp 0.9 (K: x 0.14, t1 0.00187, t2 0.01). The closing would
  be 0.849 decade short there. Route rt1 binds (by 0). Entries C_P0 13.925, C_1 13.781, k_rec 14.028 (higher, at x 0.8).
- So "closing 0.012 away at K's point" bounded nothing: the ceiling of levers on S_F AND S_M is +0.395 above K.
- After K, S_M's parts (SMab) are 13.858 / 13.281 against S_F 14.272: S_F leads S_M by 0.41 decade, so removing S_M
  lowers S_tot by at most ~0.17 decade at K's point. The ceiling of an S_M-only lever needs S_F kept: P12.
12:36 mkK.py -> 4bb8ce9f (P12 SK_NOSM: lStot = lSF, rMr = rM0 = eMc = 0, before the RBUD loop); copy of the old mkK_ed96fa7d.py.
  levelK.py -> c0793d46 (copy levelK_c0793d46.py); off = identical. The _KNC s2 run (started 12:33:26) uses bc0651f4.
12:34 chain 8 (bg buujeubsv; chainK 1030; waits on 26941): _KNS (K's switches + SK_NOSM) at L4 s1, s2 D_A.

## 12:46 _KNC at L4 s2 D_A: -18.3462, +0.9588 on -19.3050, +0.725 above K (-19.0710)
- Optimum moves to x 0.75, t1 0.00561, t2 0.03, sb 0.0003, sp 0.7; the closing would be 1.025 decade short there.
  Entries C_P0 11.804, C_1 11.752, k_rec 12.009; k_rec leads C_P0 by 0.204. P10: Y' test new_share 1.
- prK's label "closing binds, s_* 0.849 / 1.025" under SK_NOCL means the dropped closing is that far below s_*.
- Chain 7' done (12:46:18). Chain 8 (_KNS) started its s1 run at 12:46:18.

## 12:59 _KNS (K + SK_NOSM, the S_M family dropped, S_F kept) at L4 s1 D_A: -20.0410, +0.2556 on the writer's, +0.103 above K
- Optimum moves to x 0.2, t1 0.00561, t2 0.03, sb 0.0003 (K: x 0.14, t1 0.00187, t2 0.01, sb 0.0001); the closing (now S_F
  alone) binds again, s_* 0.022 away; k_rec leads C_P0 by 0.068.
- So S_M is NOT spent after K at s1: any lever on S_M can give at most +0.103 more (the integral rule among them); S_F and S_M
  together at most +0.395. The "0.161 decade lift at K's point" understated it: the rule moves t1, t2 up once S_M is gone.

## 13:12 _KNS at L4 s2 D_A: -18.9849, +0.3201 on the writer's, +0.086 above K (-19.0710)
- Optimum x 0.14, t1 0.00187, t2 0.01 (K: x 0.12, t1 0.000561, t2 0.003); closing (S_F) and s_* tie (0.001); k_rec leads C_P0 0.166.
- Ceilings after K at L4 D_A: S_M alone +0.103 / +0.086; S_F and S_M together +0.395 / +0.725 (computed).
- Fixed-point estimate of K's exposure to a rise of k_rec (S-RIG): gain falls at most 0.049 / 0.036, to 0.103 / 0.198
  (s_* figure difference between the writer's and K's optima; deduced from v[0], v[12]).
- Chain 8 done 13:12:39. All my jobs have ended; 28 runs started, 26 ran to their end (rc 0).
13:13 drafts rewritten into two ceilings (edit_ceil.py; backups bak_1300_*).
13:25 report assembled (SCOPE-K.md md5 e4a1bdea before this note's copy): two ceilings at L4 D_A in summary, §1.4, §2.1, §4, §6;
  NRUNS 28 started / 26 to their end; the "each under 2 GB" claim dropped (no memory was logged). Copied to reader/reports/.
