# S-DN notes (scoping the parked double-null form)

Started 2026-12-13 03:48 UTC (date -u at start: 03:48:44). Branch ccr-af9edcf6-9a60sz.
Sources and md5 at reading: chapters/87-ten-l5.md 102eaeba528380ac7603eeddbef2c08b (12,093 lines);
proofs/P-APPC2.md a0e957744ba5f030344d021d992104e3 (1,605 lines); notes/DECISIONS.md 0a9eb373;
notes/reports/SCOPE-W.md e9aa2a37; notes/reviews/R-SCOPE-W.md 547fcd4c; STATUS.md 5709ce57.
Checkpoint branch head (git ls-remote): cbc0bcb6b148f33be0ba7c3e27b1210612e2aa73 (2026-12-12 00:36).

## Reading
- thm:tl5-dn 87:3427-3532; lem:tl5-dn-family 87:3358; def:tl5-dn-constants 87:3321; eq:tl5-dn-eps 87:3296;
  eq:tl5-dn-eta 87:3338; eq:tl5-dn-region 87:3443; rem:tl5-dn-use 87:3534.
- Uses: 87:2010-2011 (section intro), 87:2549 (rem:tl5-wg-continuation), 87:3575 (after lem:tl5-continuation),
  87:4748-4752 + 4761-4762 (thm:tl5-hf and proof), 87:4768-4770 (remark after thm:tl5-hf: hypotheses of thm:tl5-dn
  "conditions on the background of the same kind", not established), 87:4784 (rem:tl5-hf-level: C^2 needed),
  87:5157-5158 + 5164 (thm:tl5-hf4), 87:5549, 5571 (hfg, hf4g: eps bound with s_(*,g)), 87:7837 (hfc), 87:12000-12010
  (thm:tl5-hfaleph4: "other conclusions of thm:tl5-hf4 hold with s_*^aleph"), 87:12089-12091 (no background).
- eps bound: lem:tl5-hf-conversions (b) 87:4578-4586, eq:tl5-hf-eps; eps_s >= nu^4 with |d_theta| = R e^{-(P+Q)}.
- lem:appc-closing (C:1288) gives s_*^aleph <= (31/40) s_1. s_1 ~ 1.16e-4 (1,D_A) (WPH l.741), 5.0e-5 (2,D*).
- App C never mentions tl5-dn (grep: no hit).
- D_A u*=-2, D* u*=-11/10, v*=7/2, kappa=kappa'=1/100 (C:1275-1277).

## First deduction (necessary condition)
Ingoing family: T_in = u_m+10 = 7.97 (D_A), 8.87 (D*). L >= 1 (rows p,q of D_Y F). Lambda_0 >= 1/(4 Omega^2) at S.
eps_s >= R(S)^4 (nu >= |d_theta| = R on N0 where ghat = seed to order 3). eta_0^in >= Lambda_0 eps_bar e^{T} < rho <= 1.
=> s_*^aleph < 4 Omega^2(S) e^{-T_in} / R(S)^4  (to be computed exactly from the seed).

## Measurement (04:05-04:16 UTC; FLOAT, scoping only)
- Script sdn/dnconst.py; copies of G0's jets.py (md5 bd4c1e8a) and sources.py (44b8cb1b) in sdn/lib/. Tables read
  from S/g0 (read only): appC_R528_264_40_48.npz md5 078cdcab (seed 1), appC2_R528_264_40_48.npz md5 793bdecf (seed 2).
- Seed at S = (-10, 1/2): R(S) = 10.2476, Omega^2(S) = 0.50024. On B (D_A): R_max = 11.695 at (-10, v_m).
- Note the k of lem:tl5-hf-conversions is the norm of def:tl5-hf-frame (E_0 = T/|T|, T = e4 + c e3, c = f(-u)/2),
  not k-hat of def:tl5-wg-background; the script uses k.
- eps_s (seed, D_A) = 2.72e4 = nu^4 + 5 nu^2 Gam_s + ...  with nu = nu_theta = R_max = 11.7, Gam_s = 11.65.
- Small grid 12x9x7, seed, (1, D_A), rho = 0.05: text as it stands (lam = 1, constant rate): eps_max = 3.8e-13,
  s_req = 1.4e-17. The binding inequality is eta_1^in (1 + 2(J+1)/b_min) <= 1/2 (eta_1^in = 0.1); eta_1 ~ T J L_2
  (Lambda_0 + Lambda_1 T) eps e^{2LT}; ingoing L = 1.03 at the axis (entry (q,q) = Gamma^u_uu - 2 Gamma^th_uth near
  u_m, i.e. -2R_u/R + d_u ln Omega^2, the coordinate angular velocity growing as R falls: real, not the norm), 1.21
  on the tube rho = 0.05. Outgoing L = 1 (unit rows), rows (p,q) only 0.27.
- Time-dependent rate (int L(t) dt in place of L T) and a weight lam on (p,q): best eps_max = 1.8e-7 at lam = 0.067
  (in: int L = 3.14, e^{int L} = 23; out: int L = 0.78), s_req = 6.6e-12. Still eta_1^in binding:
  T L_2 (Lambda_0 + Lambda_1 T) e^{2 int L} eps <= 0.1/... with Lambda_1 T ~ 74.
- So the obligation cannot be met by computation for the text as it stands: s_*^aleph <= (31/40) s_1 ~ 9e-5 is
  about 12-13 decades above s_req. Even the sharpened Gronwall leaves ~7 decades; a frame form of eps could recover
  at most a factor eps_s ~ 2.7e4 (4.4 decades) -> ~3 decades short. A geometric route (null expansions/shear by
  Raychaudhuri with Weyl control from s) is the candidate; not costed beyond an estimate.

## Measurement, medium grid 24x17x13, rho = 1e-3 (04:16-04:28 UTC)
- dnconst.py patched: exp capped at e^700 (an overflow at small lam in D*), bisection floor e^-80 -> solve.py re-solves
  from the stored constants in log space with no floor (lam = 1 constant rate and time-dependent rate; best lam with the
  time-dependent rate). solve.py reproduces dnconst's own bisection where that was above its floor.
- 1A g0: L_in = 1.17 (axis), b_min 0.90, Jhat 1.11, Jinv 1.13, b_inf 0.057, eps_s 2.72e4. log10 s_req: text -16.75;
  int L alone -15.56; int L + best lam (0.21) -11.47.
- 1A seed: -15.61; -15.37; -11.15.  1D seed: L_in = 8.69 at the corner (u_m, v_m): d_u ln Omega^2 = f'(-u)/f(-u) - ...
  = 5.2 and -2R_u/R = 3.5 (checked by hand); text -76.0; int alone -17.9; int + lam -13.8.
- CPU so far about 0.3 CPU-h (all runs one at a time, nice 19, under 2.5 GB, avail > 8 GB).
- 2D g0 (rerun after the exp cap): L_in 12.9, int L_in 10.6, b_min 0.91, Jhat 1.14, Jinv 1.13, b_inf 0.197.
  log10 s_req: text -108.84; int L alone -18.52; int L + best lam (0.41) -15.75. Budget log10 (31/40) s_1 = -4.41.
- 1D g0 (rerun): L_out 1.53, L_in 19.2, int L_in 11.2, b_min 0.51, Jhat 2.06, Jinv 1.95, b_inf 0.95, L2_in 189.
  log10 s_req: text -158.69; int L alone -20.73; int L + best lam (0.49) -19.23.
- Shift profile (sprof.py, G0 tables): seed 1 max |beta-hat| grows to 0.955 at u = -1.13, v = 2.5; seed 2 to 0.094.
- Reading of the remaining int L at best lam (3.3, 6.7, 8.3): the coordinate angular velocity of a perturbed ingoing
  generator, dq ~ Omega^2/R^2 (conserved angular momentum R^2 dtheta/dlambda, dlambda ~ Omega^2 du). Seed prediction
  int L = 2.6 (D_A) and 4.8 (D*), measured 3.1 and 5.4.
- Unmeasured levers, estimated: frame form (removes eps_s, 4.4 decades, plus some of Lambda_1 T, L_2 T) and a
  time-dependent weight w ~ Omega^2/R^2 on q (removes (ln w)' from the (q,q) entry, but the z row carries w and the
  couplings into q carry 1/w). If the weight removed all of int L_in but ~0.7: gains 2.3, 5.2, 6.6 decades; with the
  frame form, remaining about 0.7, 1.7, 3.8 decades less perhaps 0.5. Undecided; T0 decides.
- CPU in all about 0.35 CPU-h.

## Finishing (04:32-04:39 UTC)
- HEAD moved to eeb34c03 (04:30 UTC): P-CONT's draft is now on the branch as proofs/P-CONT.md (md5 606cabd5).
  The statement is "Existence beyond the strip, on the first stage", label thm:tl5-beyond; its new rem:tl5-beyond
  disclaims four things (solution of def:tl5-problem, agreement with the strip solution, joining the seed, isometry of
  the (1, D_A) and (1, D*) metrics). The corollary would give the first and third, and the other two by the uniqueness
  of cor:tl5-cip-staged (c) (87:1939-1942). Document updated: §1.2, §1.3, §2.3, §3.3 (sites as P-CONT's), A12.
- Line references re-checked by program against the chapter and Appendix C at the same md5s; corrected: conclusions
  (a)-(c) of thm:tl5-dn at 87:3448-3460, cor:tl5-cip-staged (c) at 87:1934-1942, 87:4769-4770, C:110-113, C:115,
  C:117-120.
- Corrected D9: the jets pass's store does not keep jets (--keep-jets off, WP-D §3.4-3.5); addq recomputes them.
- python3 -I ignores PYTHONDONTWRITEBYTECODE, so lib/__pycache__ had been written in my own directory; removed.
- Chapter md5s unchanged (102eaeba, a0e95774). Checkpoint head still cbc0bcb6 (git ls-remote).
