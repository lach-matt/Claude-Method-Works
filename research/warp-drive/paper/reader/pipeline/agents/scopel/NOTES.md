# SCOPE-L notes (round 27 scope: S_F at L4 D_A after K; the coupling part of C_1; the recovery entry; ranking)

13:05 setup. scopel/ made; copied from scopek: levelK.py (c0793d46), levelK_c0793d46.py, levelJ_f8fc0999.py, mkK.py (4bb8ce9f),
      runK.sh, chainK.sh (G path -> scopel), prK.py leafcmp.py ceq.py targets.py prD.py capcheck.py cases.sh chkjoint.py dumpn18.py,
      p25/ (writer's round-25 records), base/, k/ (SCOPE-K _KPK _KNC _KNS _KJ1 records/logs; _ZSY _ZC copies).
      Chapter 87 at HEAD 928c49a5: 11,410 lines, md5 b6e4459e.
      Base env (K and J, as _KPK): SH_ROT=1 SH_SM=1 SH_SMR=1 SH_YCOL=1 SH_YCON=1 SH_CSTAR=0.375 SK_YT=1 SK_YP=1 SK_X1=2 SK_THC=1 SK_JNT=1
      (SK_THC gains 0 at L4 s1 D_A (_KTH +0.0000) but was in _KPK; kept for comparability).
13:29 resumed after context compaction; free 8222 MB.
13:50 mkL.py -> levelL.py 29b16ea2 (copies mkL_29b16ea2.py, levelL_29b16ea2.py) over levelK_c0793d46: P13 SL_DG (S_F term by term + al rows at
      five points), P14 SL_AAS, P15 SL_AAC/SL_SCH/SL_K1L2 (family norms by column count; k_1 same-level part l^2 over Z), P16 SL_KRS,
      P17 SL_NWF. Switches off: every value multiplied by 1.0 or unchanged, so levelK's numbers (checked by the first run against _KPK).
      runL.sh / chainL.sh = runK / chainK with levelL.
13:47 chain1 (PID 9450; jobs under timeout 1800): _LDG s1/s2 D_A (P13 at K optimum), _LF5 s1/s2 (G0U_SFS=0.5), _LF0 s1 (SFS=1e-6). chain2 (PID 9913) waits on 9450 then free>4000 then timeout 5700 chainL: _LKJ L4 s1/s2 D* (K+J base), _LA0 (SL_AAS=1e-9) s1/s2 D*, _LK0 (SL_KRS=1e-30) s1/s2 D*.
13:48 chain1's first job failed (rc 1): my dict ALT collided with levelK's own ALT (reassigned to None at levelK line ~1087).
      Killed my chains by exact PID (9913 chain2, 9450 chain1, 10150-10152 its second job). Renamed ALT/ALL/ALT2/ALL2 -> SLT/SLL/SLT2/SLL2.
      Lemma A corrected while there: (i) the factor (1 + 2 mu^(1/2)) on the same-level part dropped -- the same-level part is a
      direct sum over the lengths |J| (rows of one length map to columns of that length), so its norm is the max over |J|,
      and every same-level weight is <= mu^(1/2) (hfz: mu^((3-|J|)/2); hfp: (y_|J| mu^(3-|J|))^(1/2) <= mu^(1/2) as y_k <= mu^(k-2));
      (ii) one word: m' = 12 + |B| <= 12 + (N - 3) (repeated letters), was 13 at every level (wrong at L6, |B| <= 3).
      levelL.py now 3934132d (copies levelL_3934132d.py, mkL_3934132d.py).
13:53 chainA (nohup, timeout 5900, jobs JT 1800): L4 D_A _LDG s1/s2 (P13 + base check), _LF5 s1/s2 (S_F halved), _LK0 s1/s2 (k_rec -> 0).
13:56 chainB (waits on 11280, then timeout 5900): L4 D* _LKJ s1/s2 (K+J base), _LLA (lemma A: SL_SCH=2 SL_K1L2=1) s1/s2, _LK0 s1/s2.
14:07 Lemma A (deduced), for the record of the report. Rows (J, B) of a family (hfz: one B; hfp: B in W; hfu: C in V), columns K.
      Split A = A^= + A^<, A^= the same-level part (|K| = |row|), from the s = 0 term at each letter k of the row C: the
      recovery of D^2 Psi_(C\k) through D L_Z Psi_(C\k) = D Psi_(Z(C\k)), seven columns per (C, k), with operator norm cs_x
      on the 7-vector in l^2 over Z (the evaluator's al[j][j] = j sqrt7 cs_x is the l^1-over-Z form of it).
      (1) A^= is a direct sum over the row lengths (rows of length L map to columns of length L); every same-level weight
          is <= mu^(1/2) (hfz: mu^((3-|J|)/2); hfp: (y_|J| mu^(3-|J|))^(1/2), y_k <= mu^(k-2); hfu: o_C mu^(-|C|/2) <= mu^(1/2)).
      (2) For one length: |sum_k T_k (xi_(Z(C\k)))_Z|^2 <= |C| cs^2 sum_k sum_Z |xi_(Z(C\k))|^2 (Cauchy-Schwarz over k);
          summing over rows, each column K = Z K' is hit by m' pairs (C, k) with C\k = K':
          k in J: insert a rotation into J' at |J| positions: <= 2 x 6 = 12; k in B: 7b for W_b (any letter, b positions),
          |B| <= N - 3 for one word (repeated letters); V_2: 2 x 7 = 14.  So ||A^=|| <= mu^(1/2) cs (|C|max m')^(1/2).
      (3) A^< by the chapter's own Schur bound: (rows)^(1/2) x its largest row sum.
      Factor on the same-level part against (43n)^(1/2) x its row sum (computed, the program's j = N - 1 for both):
        L4: {B} 0.120, Gamma 0.0548, V_2 0.143, V_Gamma 0.0548; L6: {B} 0.0998, W_1 0.0425, W_2 0.0188, W_3 0.0080.
      k_1 (one row): the same-level part in l^2 over Z is cs |C|^(1/2) (mult)^(1/2) <= cs |C| = (1/sqrt7) x the row sum,
        mult <= |C| the repetition of a column among the |C| letters (worst case all letters equal).
14:20 levelL.py -> 4adf4f75 (mkL_4adf4f75.py): P13b adds at each P13 point the parts of c^nat_N (A: b2 terms, B: R terms, C: b1b1 terms, D: type D, E: cubic), the lambdas, LR, b1, b2 and the jj terms of bD[N]. Diagnostic only (inside SL_DG); chainA's later jobs run it, numerics unchanged.
14:15 _LDG L4 s1 D_A (levelL 3934132d) = -20.1442, [12] +0.0117, x 0.14, SFoi 15.0756/15.5793: identical to _KPK (base check passes).
      P13 at the K optimum (mu 1e-5, t1 .00187, t2 .01, sb 3e-4, x .14), log10, S_F without q_m (o 15.076, i 15.579, tot 15.698):
        removing (each alone): krec from C_P -0.153 (o -.107 i -.169); only CP0 -0.160; only C1 -0.237; only krec -0.002;
        fx -> 1 -0.0035; aD -> 0 -0.014; bD -> 0 -1.389; kB -> 1+2sb (frak z out) -0.459; f2 -> chapter's +0.690 (n rule gains .69);
        linear part -> 0 -0.0001; nonlinear -> 0 -3.615.  KK lead (CP0 kA) nowhere.
      Peak (o and i the same point): u = u* = -2.02, v 2.75, ix 2; entries log10 [CP0 -1.433, C1 -1.488, krec -1.263] krec leads by .170;
        f2o .370 (chapter .896), f2i .184; gD 4.901 = level j = 4 alone (tj 2.15 2.72 3.43 4.14 4.89); within j = 4: aD 3.40, bD kB 4.889;
        kB = frak z = 10^.737 = 5.46.  i part leads o by .50 decade (i: sup over Sigma_2(u*, t), at the last u everywhere: u_last 1.0;
        o: integrand rises to u*, q10 -3.07 q50 -2.22).  s_* sup and krec sup: u*, v 3.30, ix 12 (krec leads by .086).
      alpha rows (mu-weighted) at s_sup: row 3 [1e-7, 1.8e-5, 1.55e-3, 3.28e-3]: same-level share .68 (o_peak .51, C1_sup .72).
      c^nat_4 medians: csm 1354, cD 1283, cD7 1871 (max csm 1857): the bD part is 49 (c^nat_4 - c^D_4 + 1) kB.
14:24 chainB relaunched as PID 15106 (killed my waiting 11521; now waits also while any scopel/levelL.py runs). chainC (waits on 15106): L4 D_A _LLA s1/s2 (lemma A + P13b), _LNW s1 (n rule weight .76), _LNF s1 (.76 and SL_NWF), _LF0 s1 (S_F -> 0).
14:26 _LDG L4 s2 D_A = -19.0710, [12] -0.0216, x .12, SFoi 14.1507/14.3875 (= _KPK). P13 (mu 3e-5, t1 5.6e-4, t2 .003, sb 1e-4, x .12):
        removing: krec -0.229 (o -.218 i -.235; then C1 leads); only CP0 -0.374; only C1 -0.245; fx -0.004; aD -0.0085; bD -1.632;
        kB -> 1+2sb -0.576 (frak z 10^.670 = 4.68); f2 chapter +0.668; lin -0.0001; nonlin -3.880.
      Peak: u*, v 2.26, ix 2; entries [CP0 -1.373, C1 -1.122, krec -0.870] krec leads by .252 (s_sup: .241, v 2.63, ix 10);
        gD 5.434 = j = 4 (tj ... 4.60 5.43); aD 3.55, bD kB 5.43; i leads o by .24.
      alpha rows at s_sup: row 3 [1.2e-6, 1.0e-4, 3.75e-3, 1.34e-3]: same-level share .26 -- the level below leads the row at s2
        (o_peak .22): lemma A reaches only the quarter of the row at s2, against .51-.72 at s1.
14:45 _LF5 L4 s1 D_A (S_F halved in the closing): -20.0182 (+0.1260), [12] -0.0919, x .25. chainC requeued (killed my waiting 15189) as 18498: L4 D_A _LLA s1/s2 (+P13b), L6 _LLA s1 D_A, s1 D*; chainD 18513 (waits on 15106, 18498): L6 _LLA s2 D*, s2 D_A (no J, against _ZC), _LNW s1, _LNF s1.
14:47 HEAD moved to 92ea9f62 (STATUS commit); chapter 87 unchanged (md5 b6e4459e at both heads), so lines cited at 928c49a5 hold at HEAD.
      Timing from SCOPE-K's log: L4 D* with the S_M flags about 22 min, L6 D_A 13, L6 D* 25 -- chainB's six L4 D* runs (about 132 min) would
      have overrun its timeout 5900. Stopped my waiting shells 15106 (chainB), 18498 (chainC), 18513 (chainD) and their sleeps by exact PID
      before any had started a run; requeued (mkchainE.py) as chainE1..E6, each waiting at most 10 h for the previous chain's PID file and
      for no scopel/levelL.py, then memory > 4000 MB (at most 90 min), then timeout 5900 over at most four runs (each under JT 1800):
        E1 (19707): L4 D_A _LF0 s1/s2 (S_F -> 0, the S_F ceiling), _LNW s1 (n rule w .76), _LNF s1 (w .76, no domination)
        E2 (19712): L4 D_A _LLA s1/s2 (+P13 with P13b), _LNW s2 (w .64 = i share at s2), _LNF s2
        E3 (19719): L4 s1 D* _LKJ, _LLA, _LK0      E4 (19724): the same at s2
        E5 (19729): L6 _LLA s1 D_A, s1 D*, s2 D*    E6 (19734): L6 _LLA s2 D_A (no J; against _ZC's log -24.3864)
      The n rule: lem:tl5-hfj-conv (87:9195-9221) takes any continuous n in [0,1]; the program's per-point weighted choice (G0V_NW) is a
      choice of n, so w is a program lever with no text; dropping the domination (SL_NWF) needs the definition at 87:9200-9202 changed and
      gives up the comparison 87:9202-9203 (used by the remark 87:9102-9105 and thm:tl5-hfj4's last clause).
14:49 E5/E6 (19729, 19734, waiting) stopped by exact PID and relaunched with the L6 recovery-removed runs, which give item 3's upper
      figures as computed ceilings (SL_KRS scales the whole entry ent1, ent2 at L6, coupling term included; at L4 it scales krec in C_P
      but not krecr of route r, whose rt1 moves with leps anyway, so route r is no cap there):
        E5 (20103): L6 _LLA s1 D_A, _LK0 s1 D_A, _LLA s1 D*   E6 (20113): _LK0 L6 s1 D*, _LLA s2 D_A (no J), _LK0 s2 D_A (no J)
        E7 (20123): L6 _LLA s2 D*, _LK0 s2 D*
      The rule (levelL 2466-2479): figure = max over the split of min(lf, lr), lf = log sp + leps - log conv_s, lr = min(rt1, rt2, rt3),
      rt1 = log(1-sp) + leps - ..., rt2 and rt3 free of leps. At the optima lf binds; by = 0 (rt1) at L4, by = 2 (rt3) at L6 with lr
      6.3 / 1.7 / 3.3 decades above lf at L6 s1 D* / s1 D_A / s2 D*: no cap from route r at L6 within any lead here.
15:12 _LF5 L4 s2 D_A (S_F halved): -18.8789 (+0.1921), [12] -0.0431, x .20 (closing response 0.89 per decade of S_F+S_M at s2: -0.217 dec).
      _LK0 L4 s1 D_A (k_rec -> 0 in C_P): -20.0756 (+0.0686), [12] -0.0565 (closing binds), x .17, t1 .0056 t2 .03 sb 1e-4; S_F 15.2231
      (-0.139 dec on 8sqrt2 S_F), S_M 14.0076 (+0.047: the optimum moved). The ceiling of any recovery construction at L4 s1 D_A: +0.069.
      Recovery (deduced, for the report): lem:tl5-hfz-rec (87:6581-6612) bound attained at h = 0 by diag(a, 4a, -a, -a, -a) (|D2Psi|^2 = 5X);
      the Hessian is determined by the data (D L_Z Psi)_Z and the equation, so the norm of that map is the floor; a new construction
      needs new data: (b) a field with an E_1 component (no trace; factor (2+3ups)^(1/2) = 1.56-1.63), (c) the E_0 column without |T|^-1
      (record n18: |T|^-1 / lambda_M^(-1/2) = 1.516/0.777 = 0.290 dec at L4/L6 s1 D*, 1.371/0.757 = 0.258 at L6 s2 D*, 1.089/0.382 =
      0.455 at s1 D_A, 1.064/0.366 = 0.463 at s2 D_A). Both fields non-Killing: pi^X . D2Psi same-level coupling, 8 letters (43 -> 73).
15:28 _LK0 L4 s2 D_A (k_rec -> 0): -18.9023 (+0.1687), [12] -0.0192 (closing binds), x .12, t1/t2/sb as the base; S_F 14.1408 (8sqrt2 form).
      So any recovery construction is worth at most +0.069 / +0.169 at L4 D_A (computed ceilings).
      chainA done 15:26:45; chainE1 started 15:26:49 (_LF0 s1).
      New lever seen in the products lemma (deduced): S4' = s_P by the kind of Phi_1. s_P = s_g^(m_P) (87:5224-5225) is the max of the
      zeroth-, first- and (|B| <= m_P = 0) second-order quantities, bounded by C_P^v = max(C_P0, C_1, k_rec). Phi_1 = D2Psi_B occurs only
      with Phi_2 = Psi_C high and q = 2 (proof of lem:tl5-hfg-products, 87:5394-5397); the type-D Phi_1 is D Psi_(I_P), first order
      (87:7349-7351). So k_rec is needed in S_F only for that one kind: ceiling = P13 'no_krec' -0.153 / -0.229 on S_F (S_F only, not s_*),
      'only C1' -0.237 / -0.245 if every Phi_1 were first order. S2 and S4' need the same count (P by the kinds of Phi_1 and Phi_2).
15:43 _LF0 L4 s1 D_A (S_F -> 0 in the closing, G0U_SFS=1e-6): -19.7676 (+0.3766), [12] +0.0562 (s_* binds), x .40, t1 .0056 t2 .03 sb 1e-3,
      split .95; S_M 14.0150. So S_F is 0.377 of the 0.395 the closing holds at s1 (S_M alone then costs 0.018). Closing response at s1:
      Delta log10(S_F+S_M) -0.184 -> +0.126 (0.685/dec), -0.509 -> +0.377 (0.740/dec); slope between them 0.772.
15:58 _LF0 L4 s2 D_A (S_F -> 0): -18.5185 (+0.5525), [12] -0.0196 (closing binds, S_M alone), x .55, t1 .0056 t2 .03 sb 3e-4.
      S_F's ceiling is +0.377 / +0.553 of the closing's +0.395 / +0.725. prS.py (deduced, piecewise-linear in Delta log10(S_F+S_M)
      between K, _LF5 and _LF0): S4' (k_rec out of S_F) +0.068 / +0.150; S2 (kB -> 1+2sb) +0.184 / +0.317; S2+S4' +0.231 / +0.395;
      S1 (S_F -1.0 dec) +0.309 / +0.444, (as type D: -1.22 / -1.40 dec) +0.334 / +0.505.
16:14 _LNW L4 s1 D_A (n rule w = 0.76): -20.1778 (-0.0336): worse. S_F (8sqrt2) 15.3621 -> 15.4266; o 15.076 -> 15.578, i 15.579 -> 15.302.
      The weighted per-point rule is not S_F; at w = 0.76 the o part overtakes. My guess (w = the i share) was wrong.
      So the confounded _LNF (w .76, no domination, started 16:13:42) was stopped by me by exact PID 2788 (its python; runL.sh 2787 and
      timeout 2786 then ended), and E2 (waiting shell 19712, sleep 2915) stopped and relaunched as 2997 with: _LNF5 s1 (w .5, SL_NWF),
      _LLA s1/s2 D_A (+P13b), _LNF5 s2, _LNW6 s1 (w .6). E3..E7 unchanged (E3 waits on chainE2.pid, now 2997).
16:30 _LNF5 L4 s1 D_A (n rule w 0.5 without domination, SL_NWF): -20.1442 (+0.0000), every rule row identical to _KPK to all digits.
      The log's [G0v] line: the unconstrained per-point choice is dominated at every point (the same n quantiles and falls as K).
      So S3' is worth 0 at w 0.5. The n rule's inputs (c, O, zl, zlb, Aco, the candidates) carry no mu: the [G0v] line of K at s2
      (k/j_s2_..._KPK.log) prints the same quantiles to every digit, so _LNF5 s2 = K s2 (deduced); I stop _LNF5 s2 when it starts.
16:46 _LLA L4 s1 D_A (Lemma A: SL_SCH=2 SL_K1L2=1): -20.1241 (+0.0201), [12] +0.0024 (s_* still binds, the closing 0.002 away: capped).
      S_F (8sqrt2) 15.3621 -> 15.3479; S_M 13.9605 -> 13.9575. SLA alpha new/old median 0.63 (N4). At s_*'s sup (v 3.5): k_rec over C_P0
      by 0.0455 (K: 0.086 at v 3.30). Deduced C1 fall at D_A 0.025: the figure took 0.020 before the closing capped it.
      P13b cparts at the S_F peak (s1, v 2.75): A_b2 16.95, B_R 171.06, C_b1b1 1364.30 (of it type D 1295.32), E_cubic 27.45:
      c^nat_4 = 1579.8, c^D_4 = 1295.3 (82 %), the rest 284.5 (18 %): B 171.1 (60 % of the rest), C-D 69.0, E 27.4, A 17.0.
      bDt[4] = 13986.5 = 49 (1579.8 - 1295.3 + 1): checks. LRk[0] (Lambda^R_0) = 2.04 at the peak, 0.26 at s_*'s sup (B there 22.0 of 88.9).
      (The 1354 / 1283 / 71 of 14:xx were lattice medians; the peak is where it matters.)
      Consequence (deduced): S2 cannot touch B (curvature monomials: all solution factors of order 0, Phi_2 = Psi_C with |C| >= 2, so z
      stays). At the peak: (171.1 z + 114.4 kappa)/(285.5 z), z = 5.46: kappa 2 -> -0.127 dec, kappa 1 -> -0.172, against the full -0.737.
      S4': Phi_1 = D2 h occurs only in A (17.0 of 285.5); keeping k_rec on all of A: (17.0 + 268.5 x 10^-0.156)/285.5 = 0.716 -> -0.145 of
      the -0.156 ceiling at the peak (93 %); the type-D part loses k_rec fully.
16:59 _LLA L4 s2 D_A (Lemma A): -19.0671 (+0.0039), [12] -0.0221 (closing binds). S_F (8sqrt2) 14.3652 (K 14.3790?), S_M 12.7500.
      P13b at the s2 peak (v 2.26): A 37.97, B 330.37, C 2219.34 (type D 1443.77), E 12.13: c^nat_4 2599.8, the rest 1157.0 (45 %):
      C-D 775.6 (67 % of the rest), B 330.4, A 38.0, E 12.1. bDt[4] 56694.8 = 49 x 1157.0: checks. Lambda_1 0.062 (s1 0.007).
      C-D structure (deduced from eq:tl5-hfs-cn, j = 1 terms dominate: 16 x 5 x 2 x 64 Lambda_1 = 71.7 at s1 against 69.0 measured):
      one D-hat h slot gives Psi_C (order k3 - 1), the other D-hat Psi_J (order 5 - k3); Psi_C has the larger order only at (k3, k4) =
      (4, 0): weight C(4,4) 4 / sum_k C(4,k) k = 4/32 = 1/8. So 7/8 of C-D has Phi_2 = D-hat Psi (k_B 1), 1/8 keeps z; B keeps z.
      Realised at the peak (deduced, A, E and the +1 kept at z and k_rec, conservative): S2 -0.082 / -0.269 (full -0.737 / -0.670);
      S4' -0.145 / -0.242 (ceiling -0.156 / -0.253: 93 % / 95 %); both -0.224 / -0.501.
      Scaled to the integrated ceilings: S2 -0.051 / -0.230, S4' -0.142 / -0.218, S2+S4' -0.193 / -0.448 on S_F.
      prS.py: S4' realised +0.064 / +0.143; S2 realised +0.024 / +0.150; S2+S4' realised +0.085 / +0.263 (deduced).
16:59:47 _LNF5 s2 (python 9817) stopped by me by exact PID (redundant, deduced = K). _LNW6 s1 (w 0.6) running.
17:02 stopped my waiting chainE3 (19719), chainE6 (20113), chainE7 (20123) by exact PID before any started a run. mkchainE.py: E2b (new,
      after E2): _LLAc = Lemma A + G0U_SFS (uniform S_F cut at the deduced realised fall of S2+S4': 10^-0.193 = 0.6412 at s1, 10^-0.448 =
      0.3565 at s2); E3 waits on E2b; E6 = _LLA L6 s2 D_A (no J) and _LLA L6 s2 D*; E7 dropped. Dropped runs: _LK0 L6 s1 D*, s2 D_A, s2 D*
      (their leads are record; _LK0 L6 s1 D_A stays in E5 as the check of the one-for-one rule). New PIDs E2b 10434, E3 10435, E6 10436.
17:11 _LNW6 L4 s1 D_A (n rule w 0.6): -20.1442 (+0.0000), [12] +0.0121; S_F (8sqrt2) 15.36165 against K 15.36207 (-0.0004 dec),
      o 15.0757 i 15.5787. So S3 (the weight) is flat at 0.5-0.6 and loses at 0.76; S3' is 0 at 0.5. The n rule has nothing left.
17:22 _LLAc L4 s1 D_A (Lemma A + S_F x 0.6412): -20.0653 (+0.0789), [12] +0.0176 (s_* binds, closing 0.018 away), x 0.20, t1 .0056
      t2 .03 sb 1e-4; S_F (8sqrt2) 15.1765 (the cut -0.193 on 15.3621 = 15.169 plus the move), S_M 14.0055. Less than Lemma A (+0.020)
      plus the interpolated cut (+0.085): the interpolation through _LF5 / _LF0 overstates where s_* binds. So the cut alone is run:
17:24 stopped my waiting chainE3 (10435) by exact PID; chainE2c (_LCT: G0U_SFS 0.6412 / 0.3565 alone, s1/s2) after E2b; E3 after E2c.
17:34 _LLAc L4 s2 D_A (Lemma A + S_F x 0.3565): -18.7906 (+0.2804), [12] -0.0503 (closing binds, s_* 0.050 away), x 0.25, th .75,
      t1 .00187 t2 .01 sb 1e-4; S_F 13.9426, S_M 12.7709. Against Lemma A +0.0039 and the interpolated cut +0.263: a little more than the sum.
17:47 _LCT L4 s1 D_A (S_F x 0.6412 alone, the deduced reach of S2+S4'): -20.0760 (+0.0682), [12] -0.0573 (closing binds, s_* 0.057
      away), x 0.20, t1 .0056 t2 .03 sb 3e-4; S_F 15.2231 (= _LK0's 15.2231: the two runs land on the same figure, -20.0756 / -20.0760).
      The interpolation said +0.085: it overstates by 0.017 at s1 (the response is convex there: 0.55 per decade of S_F + S_M up to
      the cut, 0.96 from it to _LF5). Lemma A adds +0.011 on top of the cut (_LLAc +0.0789), against +0.020 alone.
17:58 _LCT L4 s2 D_A (S_F x 0.3565 alone): -18.7936 (+0.2774), [12] -0.0491 (closing binds, s_* 0.049 away), x 0.25, th .75 t1 .00187
      t2 .01 sb 1e-4. Interpolation said +0.263 (under by 0.014 here). Lemma A adds +0.003 on top (_LLAc +0.2804).
      prS.py with the _LCT points (deduced): S4' +0.051 / +0.143; S2 +0.019 / +0.150; S2+S4' +0.068 / +0.277 (computed as the cut);
      S1 +0.31 to +0.33 / +0.45 to +0.51.
18:17 _LKJ L4 s1 D* (K and J): -27.0235, = _KJ1 (J alone, SCOPE-K) to every printed digit; [12] +0.2068 (s_* binds; the closing
      0.207 away, against 0.117 with J alone: K's S_M levers move only the closing). x 0.65. Run time 18.5 min.
18:37 _LLA L4 s1 D* (Lemma A): -27.0011 (+0.0224), [12] +0.2054 (s_* binds; closing 0.205 away), x 0.65, th .75 t1 .0043 t2 .1 sb 1e-3.
      SLA medians at D* (N4): {B} 0.344, Gamma 0.295, V2 0.359 (top share 0.75; at D_A 0.63/0.60/0.64, top 0.42). The deduced C1 fall
      (0.036, with D_A's shares) overstated; the record's halving of the whole coupling part bought +0.027: Lemma A cuts only the
      same-level part, so where the level below leads at the supremum it does less than a halving of everything.
18:56 _LK0 L4 s1 D* (k_rec -> 0): -26.7261 (+0.2975), [12] +0.1931 (s_* binds, now through C1; the closing 0.193 away). The ceiling of
      any recovery construction at L4 s1 D* equals the record lead 0.297 (k_rec over C1): one for one, as J showed.
19:15 _LKJ L4 s2 D* (K and J): -23.9093, [12] +0.3618 (s_* binds; closing 0.362 away), x 0.8, th .8125 t1 .00129 t2 .03 sb 1e-4.
      n18: ups_at_sup 0.214 (k_T 1.6254 -> 0.211 dec, checks), Tinv 1.371 / lmh 0.757 (0.258 dec), K_over_KS 0.727 (= k_T/k_sharp
      at h ~ 0: 1.6254/2.236 = 0.727, checks). The lead 0.347 is under the closing's 0.362, so _LK0 s2 D* = +0.347 by the one-for-one
      rule that _LK0 s1 D* met exactly (+0.2975 against 0.297): I stop _LK0 s2 D* when it starts (saves 19 min).
      Also: L4 D_A ups_at_sup 0.0747 / 0.081 (L4 allows ups < 1/7), so (b) alone there is log k_T = 0.174 / 0.175, not 0.193 / 0.194
      (draft corrected); K_over_KS_at_sup 0.667 / 0.670 = k_T/sqrt5 checks.
19:35 _LLA L4 s2 D* (Lemma A): -23.8999 (+0.0094), [12] +0.3528, x 0.80 -> 0.45. SLA medians {B} 0.473, Gamma 0.434, V2 0.484 (top 0.60).
      Record halving of the whole coupling part: +0.011. _LK0 s2 D* (python 26469) stopped by me by exact PID at 0:50 (deduced +0.347).
      chainE5 started 19:35:48 (L6 s1 D_A _LLA).
19:47 _LLA L6 s1 D_A (Lemma A, with J): -26.4755 (+0.0236 over _KJ1), [12] +2.8466; SLA medians N6 {B} 0.628, W1 0.605, W2 0.595,
      W3 0.590 (top share 0.41). Run 11 min.
19:56 _LK0 L6 s1 D_A (M^(1), M^(2) -> 0): -26.3605 (+0.1386), [12] +2.8853. Against the record lead 0.140 (M^(2) over C_P0): one for
      one again (the figure takes 0.139 of 0.140).
20:15 _LLA L6 s1 D* (E5): -35.6306 (+0.0392) against _KJ1 -35.6698; [12] +5.2525 (s_* binds, x 0.4 unchanged). SLA family factors
      medians 0.26-0.33 (max 0.9995). Mp2_split: C1share_at_sup 0.956 -> 0.903 (M^(2) is built on the level-four C_1, so Lemma A
      lowers the binding entry itself; the next entry C_1 falls with it, so the record lead 0.307 is not read as shrinking).
      E6 started 20:15:25 (_LLA L6 s2 D_A, then s2 D*). Runs so far: 31 starts, 25 completed.
20:25 _LLA L6 s2 D_A (E6, no J as _ZC): -24.3807 (+0.0057) against _ZC's log -24.3864; [12] +2.1737, x 0.95. SLA family factors
      medians 0.76-0.78 (the same-level share is small at s2: top_share_med 0.24). Mp2_split C1share_at_sup 0.924.
20:44 _LLA L6 s2 D* (E6): -30.9344 (+0.0162) against _KJ1 -30.9507; [12] +4.5169, x 0.95. SLA family factors medians
      0.41-0.47, same-level share median 0.59. Mp2_split C1share_at_sup 0.983 -> 0.981. All runs done: 32 started, 27
      completed, 1 failed (13:47 name clash), 4 stopped by exact PID (13:48, 16:14, 16:59, 19:35). No job of mine runs now
      (chainQ2.sh is not mine; untouched). Lemma A at L6: +0.0236 / +0.0057 D_A, +0.0392 / +0.0162 D*.
20:50 Report assembled to /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/SCOPE-L.md (570 lines, md5 949027377aca485824cd95499b642f64), no placeholders. Hand-back next.
20:53 HEAD now 14638a77: cdbcfb4b appended 303 lines to ch. 87 after 11,410 (md5 7a84b9cb; first 11,410 lines still b6e4459e); header updated, report reassembled.
