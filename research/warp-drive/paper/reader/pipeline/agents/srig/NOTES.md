# S-RIG notes (scoping agent, 2026-12-04)
Brief: scratchpad/srig/BRIEF.md. Report -> scratchpad/reader/reports/S-RIG.md
## Progress log
- [start] read brief; notes created.
- Read G0w.md (headline L4 f/rho: 1A -20.75/-20.67, 2A -19.57/-19.46, 1D* -27.81/-27.39, 2D* -24.63/-24.34; binds: s_* via C_P0 (D_A) / k_rec (D*); closing at 2A; thresholds s1v = min(s0/2,c*k/2,s_theta)).
- HANDOFF-G0w: program levelG.py imports ../g0,g0c..g0k modules: sources, lemmaF, evalapp, drive0, final, pointx, growthmodel, gconst, cg, cg2.
  Inputs: ../g0/appC(2)_R528_264_40_48.npz (Chebyshev approximant, provisional G0), ../g0/cdb_s*.npz (per-letter data),
  ../g0c/exactm_s*.npz, ../g0c/growth_s*.npz (GROWTH MODEL = estimates!), ../g0/final3_s*.json, ../g0c/levelN_s*.json (rates cache).
  Grid NT,NS,NX = 48,37,15 (tg,sg = EA.nodes; xg = gauss).
- Ch87: def:tl5-hf-constants 87:4430ff; sec:tl5-hfpsi 87:9166-9468; def:tl5-hfpsi-constants 9339; thm:tl5-hfpsi4 9372; closing eq 9378.
- KEY: background ghat = Appendix C certified approximant (defined by rule; coefficients not yet produced; production runs pending).
  G0w evaluates on G0's PROVISIONAL approximant. A rigorous evaluation must be on the certified ghat or uniform over a nbhd.
- P-APPC2 1219-1235 sec:appc-outcomes; pending:computational-appc-targets at 1312-1322.
- Background fields: g0/sources.py approx_from_cheb: R,m,n,W,s as Chebyshev tensors deg (40,48,15) in (t,sigma,x), chart
  t = (arsinh((u+1)/a)-xi_a)/h - 1, a=1/500, Chart(-10,-1.1,0.5,3.5); jets by exact chebder + jet composition. CLOSED FORM
  (polynomial o arsinh) -> interval-enclosable. Grid: tg,sg Chebyshev-type nodes 48x37, xg 15 Gauss nodes.
- levelG rule (lines ~1930-2050): s1=min(s0/2,c*k/2,capv); xa=min(s1 k3 (5/8)/(1-s1),1/4) -> xl grid level >= xa;
  lSF=-1.5 log mu + log(trap_u sup_face(ao e^lef) + trap_v sup(ai e^lef)); eta=1-max(th)-r; Kc=4eta^-1.5(1+eta^-.5);
  lclose=log(0.1/Kc)-log(SF+SM) [delta_w<=eps and x10 margin]; leps_s=log(s1/(4Ka))-LSUP(+log(1+sqrt.9));
  leps=min; f=sp*eps/conv_s (conv_s=Snorm(sigN*ric), trapezoid); rho=min(rt1 (1-sp)eps/(cr cvr+eMc eta0), rt2 (r/2)/(Rrho+rMr),
  rt3 s1/exp(lrs)); eta0=min(s1/2,(r/2)/(R0+rM0), s1/e^les). Target=max over params of min(f,rho).
- Hardcoded sampled constants: DZ1={1:2.19,2:1.78} (max|DZ|, G0b gradZ.py), ZT={1:1.41,2:0.93} (sup|nabla T|), CE{2,3,4} series,
  ceq.C2(...,80000) truncated series; np.gradient (finite differences) in x,u,v for some quantities (LGAM_, _dx); trapezoid integrals.
- Rates: LF.ray_rates on RTS (21 rays) + LF.lp_rates LP -> a_o(u), a_i(v) per pair; bulk matrix bulkN from geo (2-jet) + couplings C (growth model!).
- 07:39 launched queue1.sh (E0 check s1 L4 -2.0 mu1e-5; E1 s1 L4 u*=-2.0228; E2 s2 L4 u*=-2.0228 mu3e-5), PID 2537
- 07:40 queued queue2.sh (E3: growth-model scale x2, x10 at s1 L4 D_A mu1e-5; x10 at s2 L4 D* mu3e-6), waits for queue1
- FINDINGS so far: (i) t,sigma grids are Chebyshev-Lobatto (endpoints in), x grid 15 GAUSS nodes: axes x=+-1 never sampled.
  (ii) D_A: last u node <= -2 is u=-2.188 (next -2.0228): program's D_A = [-10,-2.188]; strip missed (E1/E2 measure it).
  (iii) c(u)=(1-u^-2)/2 closed form (def:tl5-hf-frame 87:3626): s_theta, c_* exact & trivial.
  (iv) pointx.extra: exact 2-jets -> frame norms, op norms via eigvalsh/SVD (need certified eigen bounds).
  (v) Lambda_k and coupling norms C[j][j'] (bulk matrix off-diag, k3, q1, k2, alpha_A) use GROWTH MODEL (g0c/growthmodel.py):
      exact |L_T^a pi^Z| to a=3, rotations proxy to 5, factorial continuation beyond -> ESTIMATES, plus 'DP over levels' deduced
      by the evaluator (not a lemma of the paper). cdb (lvl3b.commutator_data_b) per-letter data pointwise on grid; exactm same-level exact.
  (vi) level-4 run ~3-5 min per mu at nice 19 (g0w logs).
- CORRECTION 07:50: D_A's last u node is -2.0228 (< -2), so the missed strip is [-2.0228,-2] (0.023 in u), not 0.19.
  E0 (u*=-2.0) reproduces G0w L4 1A: -20.7489 (f) / -20.6662 (rho). E1 (u*=-2.0228) is the same column set -> identical (redundant).
  s_theta Sigma_2 cap: grid c(-2.0228)=0.37780 vs c(-2)=0.375 -> overestimate 0.75% (0.003 dec), only where s_theta binds (D*: exact node -1.1).
- 07:5x queued: queue3 (E4 u*=-1.88 strip bracket), queue4 (E5 rates x1.02/x1.05 via levelR.py = levelG + SRIG_RATE), queue5 (P2 proto_lamM.py B&B).
  E2 (s2 D_A) reproduces G0w -19.5655. E3 running.
- Structure of target (levelG 1950-2045): f = sp*eps/conv_s; eps=min(eps_close=0.1/(Kc (SF+SM)), eps_* = s1(1+sqrt.9)/(4 Ka W)), W = sup_p CsW mu^-2 e^phi/2.
- Rigour gaps: (A) sampling; (B) modelled inputs (growth model, coupling DP 'deduced', DZ2 Killing estimate, DZ1/ZT hardcoded, series tails);
  (C) provisional background; (D) program phi uses (u,v) not (tau1,tau2) and rectangle not D^kappa; (E) per-point argmin choices
  (upsilon, n, u1) not continuous -> theorem needs continuous functions; (F) delta_w <= eps assumed in closing.
- E3 (computed): growth-model continued orders x2 and x10 at s1 L4 D_A mu 1e-5: target -20.7489 unchanged (rho -0.0001 at x10).
  -> at level 4 the continued orders don't matter; the trusted orders (exact L_T^a pi, a<=3; ROTATION PROXY b<=5) do.
- Repo tools to reuse: solver/cert3.py (prop:appc-element-bound, exact integer re-expansion fmpz_mat, slab-wise ball arithmetic),
  solver/overlapK.py (derivative-majorant arithmetic, ball), solver/regform.py + napp1/regform.py (regular components at axes), approx.read_coef.
- delta_w <= eps: modelling assumption, record G0.md:583 ("Take delta ~ eps_r").
- 07:58 writing report draft S-RIG.md in srig.
- E3 s2 D* x10: -24.6323 = G0w H exactly. queue2 done 07:51:43; queue3 (u*=-1.88) running.
- 07:55 machine shared: other agents' nice-19 jobs (p23n/levelH.py, prodprep rule) + solver 2 cores; load ~7.
- E4 (07:55): s1 L4 u*=-1.88 (adds node column -1.880; pars fall back to '-1.20' weights): target -21.1419 (f) / -21.0221 (rho),
  closing gap 0.121, SF+ 15.998 vs -20.7489 / 0.098 / 15.673 at -2.0228 end. Slope ~2.75 dec per unit u* (W ~ e^{Phi_o/2}: a_o ~ 12.7/unit u).
  -> missed D_A strip [-2.0228,-2] (0.0228) costs ~0.06 dec (linear interp; upper if convex; confounded by weights).
- E5a,b (computed): (1,D_A) rates x1.02: -20.8390 (-0.090), x1.05: -20.9742 (-0.225); gap 0.107/0.119. => 0.045 dec per 1% of rate;
  phi_max/2 ~ 10.4 (deduced). Rate margin is the dominant controllable loss -> LP on cell enclosures, not global inflation.
- E5c,d: (2,D*) x1.05 mu3e-6: -24.9263 (-0.294); (2,D_A) x1.05 mu3e-5: -19.7200 (-0.155; closing binds). per 1%: 0.045/0.059/0.031.
- 08:07 queue4 done; queue5 (P2) started.
- 08:17 P2 done (loose: coarse start, box-upper incumbent). Dense float grid: inf R 2.19295 vs grid 2.21701 (0.0047 dec), inf lamM 4.80904 vs 4.91514 (0.0095). ~20 ms/box (3 fields val+grad, python-flint). Running P2b (proto_lamM2.py: centre incumbents, 24x12x8 start).
- 08:27 P2b (computed): inf R in [2.192655,2.194850] (15168 boxes, 276 s, 18.2 ms/box, converged), grid 2.217012 (+0.0048 dec); inf lamM in [4.806118,4.825715] (cap hit, 2110 open), grid 4.915143 (+0.0097). Filling report.
- 08:26 report written: srig/S-RIG.md = reader/reports/S-RIG.md (514 lines). No job of mine running.
