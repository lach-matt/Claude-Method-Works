# WP-DN2 notes (resume log)

Brief: S/brief_wpdn2.txt. Report target: S/reader/reports/WP-DN2.md.
Started 2026-12-13 06:36 UTC (date -u).

## Log
- 06:36 started; S/wpdn2/{code,out,run} created. Reading inputs.
- 06:58 (context compacted once; design fixed, recorded here).

## Design (fixed 06:58)
Route: rigorous Taylor-model development per v-step (Lohner-style), all in python-flint arb/acb (prec 256, cap 400).
- Per step [v_k, v_k+h]: (a) point series about v_k, state S_k (balls), length N: exact coefficient enclosures
  (Picard in truncated series fixes one coefficient per iteration). (b) a priori box B: iterate
  B <- S_k + [0,h]*F([v_k,v_k+h], B) until contained (Picard-Lindelof on a convex box; works for complex x
  too since the integral mean lies in the convex hull). F from the same step code run with V = step ball,
  state B, short series (NN=4). (c) Lagrange/integral remainder: N-th coefficient of every output quantity
  enclosed by the step code at base point = step ball, state = B; remainder = h^N * that ball
  (complex case: integral form, mean in convex hull). State at v_k+h = poly(h) + remainder -> S_{k+1}.
- Field errors at real nodes: subtract hat Taylor polys coefficientwise BEFORE range evaluation
  (hat G-part is an exact polynomial in v; seed part from the same r-series), remainder = difference of
  N-th coefficients at the step ball.
- Blend steps: grid has boundaries at 157/80, 2, 163/80; blend term psi2*(G2-G1) bounded separately
  (|psi|<=1, rigorous sup psi'), G2-G1 exact polynomial difference.
- x: n first-kind Chebyshev nodes, n >= M+2 (hat u-jets degree M+1). Bound:
  ||f|| <= Lam_n max|f(x_i)| + (1+Lam_n) 2 M_rho rho^{1-n}/(rho-1), Lam_n <= 2n (proved in report),
  M_rho = sup over closed E_rho boundary of |F'| (development side only; hat side is in P_{n-1}).
- Complex boxes on dE_rho (rho=2 default): same devr with acb x; branch-safe log for log(4(1-x^2)) (only
  g1 appears undifferentiated, via exp). Coarse settings (N~20) since only a crude M is needed.
- Norms: regular forms (frame factors cancelled), evaluated in balls from |e_F| <= delta and crude hat
  enclosures (seed part by intervals + (v-1/2)^4 sum|z| b^{2c} k^{2a}). Checked against b6.point at interior
  points with artificial perturbations; dropped-factor control must fail.
- K1bar <= Kfrak + L_K * eta (eta = max enclosed field error), Y1, xi1 by lem:tl5-xt-gauge (c) from eps0, eps1.
- 07:25 COORDINATOR SCOPE CHANGE: theorem certified for (1, D_A) alone (notes/DECISIONS.md 2026-12-13). Drop D*
  preparation; prepare and cost (1, D_A) only (both seeds' cones as (1, D_A) needs). Keep D* hooks only where free.
  Seed module: use the FIXED S/wpdn0/code/seed.py md5 fbed6588 (v1 f1b599f2 truncated series to 10 terms). Copied to
  code/ext/seed.py. Report must say how my own flint series set precision (ctx.cap=400 + prec= on every constructor).
- 07:31 code so far: code/xj.py (generic jets), code/devr.py (rigorous dev; tested vs dev_n1: identical digits; box 0
  full run 25 CPU-s N=24 K=4, r_e in bracket), code/ghatr.py (prep: out/hat/prep_1A.pkl, 18 MB, case md5 checked;
  HatNode e-ranges). Node i=95 short test: e ~1e-43 (step 0) .. 1e-50, 0.9 CPU-s/step. PITFALL: arbs made before
  ctx.prec=256 have 53-bit radii -> devr sets prec at import. Full node 95 running (out/slice/node_190_095.*).
- 07:36 STOP ORDER from the coordinator (author concluded the paper at its merged text, 07:34 UTC). Killed my node job
  (PIDs 28000 and its job.sh/rusage/timeout parents) at step 55/62: 57.8 CPU-s, maxrss 110 MB, 359 s wall, no JSON.
  assemble.py written (never run). Wrote NOTES-RESUME.md (the resume point) and code.md5. Nothing running.
