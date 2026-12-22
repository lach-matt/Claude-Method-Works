# SCOPE-D notes (direction-resolved first-order step)

Start 2026-12-04. Base: HEAD 28489450, branch ccr-af9edcf6-9a60sz, chapter 87 = 9468 lines.
Read so far: BRIEF, G0w.md (baseline H), P-GRD21.md §1(d), P-GRD19.md §1(d).
Rules: nice 19, one job at a time; do not touch bsolv/ nor g0w/.

## Mathematics (deduced; first pass)
- (i) holds trivially: rank-r version of lem:tl5-hfa-face (b) / lem:tl5-hfj-forms (b): |L_dg B| <= |D_dg B| + r|D dg||B|.
  Face integrand (u + 2r|D dg| + 2r l_g)|L^J A|^2 + u^-1 |D_dg L^J A|^2; contains the old as |D_dg B| <= |dg||D B|.
- (ii) KEY: column 1 need NOT keep k2'. D2Psi(dg,1) = sum_A dg^A D2Psi(A,1); A != 1 via commutator = row 1 entries;
  A = 1 via the trace: D2Psi(1,1) = D2Psi(0,0) - sum_j D2Psi(j,j) + f - 2R Psi - H.D2Psi (H.D2Psi incl. (1,1)).
  dg^0 D2Psi(1,0) + dg^1 D2Psi(0,0) = |T|^-1 (D_{dg~} L_T Psi - z_{T,dg~}),  dg~ := dg^1 E0 + dg^0 E1 = e4 + k' e3.
  dg = e4 - k'e3 + k' b dx: dg^0 = O(c-k')/sqrt c, dg^1 = O(c+k')/sqrt c, leaf part k' b dx (|.| = k'|b|e^z).
  So col 1 = |T|^-1 y_T(dg~) + sum_j dg^j x_j(E1) - dg^1 sum_j x_j(f_j) + C_{dg_perp,1}Psi + dg^1 (f - 2RPsi - H.D2Psi).
  Rotations: sum_j x_j(f_j) = sum_ab u_ab(k_ab), k_ab = sum_j c^ab_j f_j, sum|k_ab|^2 = tr M^-1 (<= 3/lamM).
  Only (a) shift part dg^j x_j(E1) [E1-derivs of rotation words, coefficient k'|b|e^z] and (b) the terms of f
  (couplings A, nonlinear N', residual) and H.D2Psi keep full gradients (k2^j); they carry |dg^1| (not |dg|).
- Sharp directional constants by C-S with P1's own weights (P1 = cO2|w+|^2 + k'O2|w-|^2 + (c+k')O2|nabla|^2):
  |D_dg Psi|^2 <= kg P1, kg := 1 + k'/c + k'^2 b^2 e^2z/((c+k')O2)  [<= frak k1 = 3 max(...)!  factor ~2.7-3 slack in k1]
  |D_dg~ Psi|^2 <= (1 + k'/c) P1;  |D_E1 Psi|^2 <= (1/c + 1/k')/(4 O2) P1;  |nabla Psi|^2 <= P1/((c+k')O2).
- FOUND ON THE WAY: frak k1 (87:4176) itself has a factor 3/(1+k'/c) ~ 2.7-3 of slack (the 3 of (x+y+z)^2<=3(..)).
  It enters C_S^(.,j) (zeroth order) and the step. Price separately.
## New constant (as implemented in levelD.py, switch SD_DIR)
Per face point, per word C: D2Psi_C(dg,.) = L_g(u - w) + [col 1 extras], u_Z = D Psi_{ZC}, w_Z(F_A) = z_{Z,A}.
  cols 0,j: |T|^-1 u_T(dg), sum_ab c^ab_j u_ab(dg);  col 1: |T|^-1 u_T(dg~) + sum_ab u_ab(v_ab),
  v_ab := sum_j c^ab_j (dg^j E1 - dg^1 f_j);  sum|v_ab|^2 = dg_par^T M^-1 dg_par + (dg^1)^2 tr M^-1.
  extras in col 1: C_{dg_perp,1}Psi + dg^1 (f - 2R Psi - H.D2Psi);  |.| <= |dg| r_sharp |Psi| + |dg^1| (|f| + h M_C).
Leading over the family (o_J^2 <= mu^|ZJB|, words ZJB distinct): per T-word kappa_T = |T|^-2 (k_g + th_T k_g~),
  per R-word kappa_R = lamM^-1 k_g + th_R b_, b_ = lamM^-1 |dg_par|^2 k_E1 + tr M^-1 (1 + k'/c);  1/th_T + 1/th_R = 1;
  k_dir = min_th max(kappa_T, kappa_R).  [k_g~ = 1 + k'/c, k_E1 = (1/c + 1/k')/(4 O2), k_par = 1/((c+k')O2)]
New Y inner = (k_dir^1/2 + l_D^g k2'^1/2 + l_J^g (k2^j)^1/2)^2 with
  l_D^g = |dg^1| K (43n)^1/2 s2 (x^psi + h)/(1 - x^z)      [nonlinear and H parts through D_g]
  l_J^g = mu^1/2 (L_z z' + |dg| r_sharp/(1-h)) + |dg^1| s3 (1-h)^-1 a_A + |dg^1|(43n)^1/2 s2 (x^psi(k1 - K + 2) + h(k1 - K + 2x))/(1-x)
          + |dg| (2 w')^1/2;   L_z = operator norm of L_g on families (2x2 eigen).
Old Y inner = |dg|^2 (l_D k2'^1/2 + (l_J + (2w')^1/2) (k2^j)^1/2)^2.  Integrand uses min(old, new) pointwise.
rho part: new bound has |dg^1| for |dg|; with the pointwise selection the rho coefficient is the selected bound's (y~).
  SD_RR = sup |dg^1|/|dg| uniform scale is rigorous only where new is selected at C_(1,rho)'s sup; headline: SD_RHO=0.
Run 1 (07:55): D at L4 s1 D_A (SD_RHO defaulted to 1 in this run; check frac_new).
- 08:02 run 1 done (5 min). L4 s1 D_A, D: target -20.749 (+0.000; C_P0 binds, now leads k_rec by 0.378). Entries at the
  optimum: C_1 13.214 -> 12.883 (-0.331), k_rec 13.429 -> 13.114 (-0.315), C_P0 13.492 unchanged. Y root new/old
  log10 q(0,.1,.5,.9,1) = -0.72 -0.71 -0.69 -0.61 -0.46 at mu 1e-5 (n=7, x=XD); frac_new = 1.0 (new better everywhere).
  Parts of the new root: lead 0.34-0.73, lD ~0.02, lJ 0.25-0.65 (the couplings/z terms now matter).
  => D alone is capped by C_P0 wherever C_P0 is next: D ~ the "entry C_1 / 2" price (slightly more). Need C_P0 down too:
  lever K (k_1 -> k_gamma) lowers C_S. Queue DK x8 first, then D, K.
- mkD.py: added global max of new/old over all calls (SDG) to check that the pointwise selection is always the new one
  (then SD_RHO=1, the rho part with |dg^1|, is rigorous).
- 08:06 spot.py (computed, random cases): the column-1 identity holds to 1.6e-13; sum|v_ab|^2 identity to 4e-14;
  colj ratio <= 0.977 <= 1; |D_dg Psi|^2/(k_g P1) <= 1 (attained: k_g sharp); |D_dg~|^2/((1+k'/c)P1) <= 1;
  |D_(al E1 + l)Psi|^2 / ((al^2 k_E1 + |l|^2 k_par) P1) <= 0.999; tr M^-1 in [1/lamM, 3/lamM].
- 08:03 launched q2 (DK x8); then q3a (D x7), q3b (K x8), one at a time.
- 08:29 L6 DK (computed): -27.460/-25.235/-36.331/-31.760, gains +0.084/+0.078/+0.142/+0.143. s_* binds, closing far (3.9/3.2/6.0/5.4).
  C_P0 leads everywhere afterwards, by 0.246/0.173/0.071/0.037 over the entry; C_1 0.25-0.35 below. At H's optimum: C_P0
  -0.084/-0.078/-0.100/-0.097 (K), entry -0.305/-0.230/-0.213/-0.181, C_1 -0.319/-0.241/-0.227/-0.194. frac_new = 1 everywhere.
  Optimum (mu, pair, x) unchanged at L6 (prD prints no 'opt' line).
- 08:40 COORDINATOR CPU policy: every compute job starts with `echo 10 > /proc/self/autogroup;`, one at a time. q2's
  scheduler (PID 8271) and its jobs are in autogroup-1353, set to nice 10 by the coordinator (checked). I stopped my
  pending launcher of q3a/q3b (my own background task, before it started anything) and relaunch through chain.sh, which
  runs in its own session (setsid) and sets its autogroup to nice 10 first; jobs keep nice 19 inside.
- 08:47 chain2 (q4 after q3b) started and then stopped by me (exact PID 16306) before it ran anything: it would have lived past ~100 min; relaunch q4 when q3b ends.
- 08:46 q3b trimmed to K at L6 D_A x2 and L4 D_A x2 (in D* the entry/k_rec leads C_P0 in H, so K alone is deduced 0.000 there).
- 09:00 COORDINATOR: chapter 87 merged at 56924576 (9,641 lines, md5 0061f4d3). Measured: old lines in (1266, 3971] move by
  +54, old lines after 3971 by +173 (the message said +53 / +171; every cited line checked by md5 of the line). Cite by
  label, with lines at 56924576. The evaluator and records are unaffected (no text or label changed).
- 09:12 q4 (to run after q3b, via schedD2.sh/runD2.sh): p_k3DK at L6 x4 (DK on top of G0w's threshold price, compared with g0w's _vp_k3_w5), the H check at L4 s1 D_A, p_cp0 (DK + C_P0/2) at L6 D_A x2.
- 09:16 L4 DK (computed): -20.663/-19.496/-27.692/-24.498, gains +0.085/+0.069/+0.121/+0.135. Binds: s_* (closing 0.06),
  the closing (s_* 0.13), s_* (0.57), s_* (0.47). C_P0 leads afterwards by 0.292/0.211/0.101/0.052 over k_rec; C_1
  0.23-0.34 below k_rec. At H's optimum: C_P0 -0.085/-0.078/-0.100/-0.097; k_rec -0.315/-0.234/-0.222/-0.186;
  C_1 -0.331/-0.245/-0.230/-0.193. Optima (mu, pair, x, sb, theta, split) = H's in all eight DK cases.
- 09:31 Jobs under autogroup nice 10 take 10-13 min each. Plan trimmed: I stopped my chain (exact PIDs 16133 chain.sh,
  24762 its schedD.sh); the running job (runD.sh 24764, levelD.py 24765: D at L6 s1 D*) runs on to its end. New queue
  q5 (schedD2.sh, after that job's end line): D at L4 s2 D_A, p_k3DK at L6 s2 D_A and s1 D*, D at L4 s2 D*, K at L6 s1 D_A
  (a check of the deduction of K alone from G0w's C_P0/2 price), the H check at L4 s1 D_A.
  Deduced instead of run: D at L6 D_A (C_P0 leads; 0.000), D at L6 s2 D* (as s1 D*), D at L4 s1 D* (k_rec's lead, as
  G0w's c1k price), K alone everywhere else (K's C_P0 fall 0.078-0.100 exceeds each lead of C_P0: G0w's cp0 figures),
  the C_P0/2 price after DK (the entry next: <= the lead of C_P0 over the entry).
- 09:33 chain.sh's wait appends ' done': my q5 chain (PID 27287) would never have fired; stopped it (exact PID) and relaunched through chainw.sh (raw pattern).
- 09:37 D alone at L6 s1 D* (computed): -36.430 (+0.043), C_P0 then leads by 0.169 over the entry; entry -0.212, C_1 -0.227,
  C_P0 0.000 at H's point. Exactly the entry's lead in H (0.043). q5 started 09:37:18 (autogroup-3364, nice 10).
- 09:45 D alone at L4 s2 D_A (computed): -19.513 (+0.052); the closing binds (s_* 0.07 away), through S_F (k_rec enters K); C_P0 then leads k_rec by 0.289.
- 09:53 p_k3DK at L6 s2 D_A (computed): -24.990, +0.323 on H, +0.078 on G0w's 1/(2 sup k3) x 2 price alone (+0.245; same optimum: mu 3e-5, x 0.35, pair 0.0057/0.03). Additive: DK's +0.078 at H. C_P0 leads by 0.156 over the entry afterwards; closing 2.88.
- 10:15 p_k3DK at L6 s1 D* (computed): -36.212, +0.262 on H, +0.145 on G0w's threshold lever alone (+0.116; same optimum mu 1e-6, x 0.35, pair 0.00438/0.1). DK at H gave +0.142: additive to 0.003. C_P0 leads by 0.065 after; closing 5.47.
- 10:26 D alone at L4 s2 D* (computed): -24.523 (+0.109); optimum moves to mu 1e-5 (interior), x 0.10, theta 1, split 0.7; rho sets the target (f -24.46); k_rec leads C_P0 by 0.005. As G0w's c1k price (+0.114, record).
- 10:34 K alone at L6 s1 D_A (computed): -27.519 (+0.025), as deduced; the entry then leads by 0.059 over C_P0; C_P0 -0.084, entry and C_1 unchanged at H's point.
- 10:42 H check (computed): levelD.py with every SD switch off, L4 s1 D_A, against g0w/_vH_w5: 7,645 common leaves, 30 differ by at most 1.8e-15 (floating rounding), the rest 0; target -20.7489 both; no top-level key added or missing. q5 done; no job of mine runs.
- 10:55 report assembled (assemble.py) and copied to scratchpad/reader/reports/SCOPE-D.md. No job of mine runs; no scheduler of mine is left.
