# Handoff 2 for G0r (written by the G0r evaluator mid-run; supersedes nothing in HANDOFF-G0r.md, adds to it)

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Everything is in SP/g0r.

## Built and checked
- `patchR.py` builds `levelR_tail.py` from `SP/g0p/levelQ_tail.py`; `levelR.py` = `SP/g0l/levelZ_head.py` +
  `SP/g0p/levelL_mid.py` + `levelR_tail.py` (the same recipe reproduces `SP/g0p/levelQ.py` byte for byte). `ceq.py` copied.
- Switches: `G0R_ZERO` (C_S^f), `G0R_H` (y0^h own weight), `G0R_ROUTE` (route (r), L6); hypothetical `G0R_MPC1`, `G0R_MPCS`
  (M_p's C_1 / C_S parts scaled); G0q's `G0Q_KRC1` still works. All runs use `G0M_YS=1` (y at s = 1; G0q's optima all s = 1).
- Check (computed): all off (`v0`) reproduces G0q: L4 s1 D_A -21.731 (mu 1e-5), L6 s1 D_A -31.72.
- Smoke `s1` (all on, mu 1e-5 only): L4 s1 D_A -21.728 (+0.003); L6 s1 D_A -29.27 (+2.45, route (r)); route (s) alone -31.40.
- Interpretation choices (state them in the report): one u_0 for C_S^f and C_S^h (minimax per point of the two brackets,
  (g1 rho_h)^2 weighting); y0^h = t mu^-2 from a 14-value grid, per mu the t minimising sup C_P^0; cost rho_h =
  C_(E,0)(y^h)/C_(E,0)(y) at s = 1 (mu-independent: 1.056 at t = 0.5 ... 1.257 at 0.01; y0 enters every term, not only j = 0);
  C_(0,0)^h = rho_h C_(0,0) (drops T(y^h)/T(y) <= 1, conservative); route (r) evaluated at every grid point beside route (s),
  the better kept; records '1|-' best, '1|-s', '1|-r'; eta_0 at its largest admissible value (the code's convention).

## Runs (runR.sh SEED N U* VARIANT; schedR.sh QUEUE, two at a time, nice 19)
- jobsA.txt: L6 main, L4 main, L6 zo (both C_S levers off), L6 noh. Started 11:28 (scheduler output schedA.out).
- jobsB.txt: L6 nof, L4 nof, L4 noh, L4 krc (k_rec C_1 term / 2). jobsC.txt: L6 mpc1, mpcs. Run B after A, C after B.
- Records levelV_s<seed>_<N>_<u*>_r<variant>.json (main: _r), logs r_*.log.

## Printers
- `ruleR.py TAG [REFTAG [REFDIR]]` (default ref G0q's _q in ../g0p): targets, routes, what binds, C_P lead, C_S falls, rho_h,
  M_p splits, route-(r) quantities (r_rho^f, mu^-1 C_(P,0)^0 eta0 / 0.1 s1, eta0/s1).
- `r16.py TAG` (default _r): item 4 at L4 (k_rec sup point, |T|^-1, lam_M^-1/2, K_rec, the deduced bracket).

## Report
To SP/reader/reports/G0r.md with a copy in SP/g0r/, in G0q.md's form.

## Progress at 12:11 (computed)
- Queue A done. Main: L4 -21.728/-20.674/-28.521/-25.731 (+0.003/+0.001/+0.161/0.000 on G0q); L6 -29.272/-27.260/-37.874/-33.692
  (+2.450/+1.269/+2.376/+0.834), all route (r). Route (s) with lever 3a: L6 -31.396/-28.447/-39.971/-34.506.
  zo (route alone): L6 -29.316/-27.271/-38.025/-33.712; zo's route-(s) record = G0q exactly (second check).
  noh L6: -29.289/-27.264/-37.952/-33.702. L6 binds: f alone via s_*'s A term (closing 2.9-5.2 away); rho 3.9-7.9 dec above f
  (by s_*'s rho term); s1 = s_0/2 (D_A) or the theta cap (D*); k1 M_p leads C_P everywhere, M_p^(2)'s C_1 share 93-98 % at sup.
- Coordinator additions (round 16 confirmed at 810ef3a6 md5 03dc1572 = draft 8776cb9a up to wording; implemented from the draft):
  (1) L4 kinds at sup k_rec^p: s1 D_A share1 68.8 %, share2 29.7 %, share3 1.5 % (rd4 records, krec_sup.kinds);
      round 16 (G0R_K16=1): k16d s1 D_A -21.655 (+0.073), sup k_rec -0.077. (2) L6: rd6 records, patt[6][mu]['a2'].
- Queue B running (schedB.out): d4, k16d, d6, k16, nof (L6, L4), noh L4, krc L4. Then queue C (mpc1, mpcs L6).
- PITFALL met: never rewrite runR.sh/schedR.sh in place while a job runs (dash reads on from its offset); use mv.
- Printers: ruleR.py TAG, r16.py TAG (use _rd4 for item 4), sumR.py (all variants).
