# WP-DN3 notes (resume file)

Brief: S/brief_wpdn3.txt. Task: N1 hierarchy Xi_1..Xi_4 (Xi_5 crude) for (1, D_A) by the defect method.
Started 2026-12-13 06:36 UTC. Dirs: S/wpdn3/{code,out,run}. Report -> S/reader/reports/WP-DN3.md.

## Log
- 06:36 started; directory was empty.
- 06:38 copied S/rwpdn1/code_fix/* (md5 list cef82706, all 16 OK) to code/base/, plus b1/seed.py, symcheck.py, ricci_e4.py.
- 06:40-06:54 read inputs (R-WP-DN1 sec.5, WP-DN1 fixed, S-DATA-LEMMAS sec.7, R-S-DATA M3/M4/m5, ch.87 ranges, P-APPC2, WP-I).
  (context was compacted at ~06:50; the summary is in the transcript.)

## Design (decided 07:06)
- E := -2 Ric^W(g), g = ghat + h, h general 8-function G-invariant (uu uv vv ux vx xx 11 22).
- Generic tensor code over an abstract ring (code/ricw.py): Fractions jets for EXACT identity checks
  (eq:tl5-hf-n, principal symbol, L-hat = d/dt E), arb jets for computation.
- Linear hierarchy: h = sum_j eta_j du^j (Taylor coeffs). On N1, ghat^{uu}=ghat^{ux}=ghat^{vv}=0, so the du^{j-1}
  coefficient of -2Rhat + Lhat h gives 2 j ghat^{uv} d_v eta_j + j C^u eta_j + lower = 2 Ric_{j-1}: transport along d_v at
  fixed x for the linear part; beta = H^{ux}/G^{uv} = O(h) only in the nonlinear part.
- Approximant: float RK4 on x-jets per node; defect in arb at grid rows; |error| by Gronwall.
- FINDING (a): Xi_4 by the full x-jet chain needs h|N1 at x-order 8 (Xi_j needs d_x^2 Xi_{j-1}); development K >= 11
  (transverse fields lose 3 orders, xi' needs d_u b'); Xi_5: K >= 13. m5's K >= 7 counts direct dependence only.
- FINDING (b): D7's defect sentence uses true lower Xi_j with tangential derivatives; (7.2) bounds only sup|Xi_j - Xi~_j|;
  the x-differentiated system is needed (lower-triangular in x-order along d_v since beta = O(h)).
- 07:09 proto1 (code/proto1.py): gjets init 4.3 s, Ric(ghat) on XJ (P=8, LU=7) 0.16 CPU-s per (row, node).
- 07:12 COORDINATOR: (1) theorem certified for (1, D_A) alone (notes/DECISIONS.md 2026-12-13): no D* commands, cost
  (1, D_A) only. (2) seed.py v1 (f1b599f2) truncated series to 10 terms (flint ctx.cap); fixed module
  S/wpdn0/code/seed.py fbed6588 installed as code/base/b1/seed.py. b7 uses only seed.Rs (mpmath root, no series), so
  b7's Newton series were unaffected (b7 sets prec=n explicitly and main sets ctx.cap=400). My modules must set
  ctx.cap themselves and assert lengths (to do: gjets/hier set ctx.cap=max(ctx.cap,400) at import + selftest check).
- 07:14 started run/slice_dev_K7.sh (dev_n1 K=7, seed 1, nodes x03 x08 x12 of the 17) -> out/dev_s1_K7/. code/out/
  holds ricci_sym.pkl (copy of wpdn1's, 69a57023) because dev_n1 reads HERE/../out.
- Plan: ricw.py generic tensors (exact Fraction jets for checks); lin.py LinForm/VJ/numpy jets for float C^mu;
  data.py h0 from dev rows + xi' x-jet transport; hier.py RK4 approximant + arb defect E(ghat+h~) via ricw generic.
- 07:22-07:30 K=7 dev x03 done (75.0 CPU-s, 92 MB, 487 s wall, 3.77 MB), x08 done (73.3 CPU-s, 92 MB, 494 s, 3.81 MB).
- 07:24 wrote code/data.py (h|N1 via (F7) + x-jet xi' transport); never imported. Read b6.fields_from_dev: the
  development's W is W(r) (not the row's 'W' key); b6's frame is the k-hat frame (c = 1); trchi = 3 R_v/R.
- 07:30-07:34 design of hier.py worked out (see NOTES-RESUME.md sec.4): linear coefficient 𝔞 = scalar
  ghat^{lm}Gamma^u_{lm}/(2 ghat^{uv}) times identity (derived, unchecked); c(-10) = 99/200 confirmed in def:tl5-hf-frame.
- 07:35 COORDINATOR: stop; paper concluded at its merged text (07:34 UTC); hierarchy closed as open work. Killed my
  slice script (PID 22126) and the x12 job (27956, 27963, 27965, 27966, 27967); x12 had no output (.tmp absent).
  Wrote NOTES-RESUME.md, code.md5 and the PARTIAL report S/reader/reports/WP-DN3.md. Nothing written to the repository.
