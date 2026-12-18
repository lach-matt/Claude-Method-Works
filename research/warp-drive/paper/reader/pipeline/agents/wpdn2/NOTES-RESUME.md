# WP-DN2: resume notes

Written 2026-12-13, 07:38 to 07:41 UTC (date -u). The work stopped on the coordinator's order: the author concluded
the paper at its merged text on 2026-12-13 at 07:34 UTC. The N1 cover is closed as open work, to be kept for a later
resumption. No job of mine is running; the one full node run was killed at step 55 of 62.

Directory: /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn2
(written S/wpdn2 below; S = the scratchpad above). The brief is S/brief_wpdn2.txt and the running log is
S/wpdn2/NOTES.md. Every md5 is in S/wpdn2/code.md5.

## Task, as narrowed

The task is the PROVED route over N1 = [1/2, 7/2] x [-1, 1] for (1, D_A) alone. The author decided on 2026-12-13
(notes/DECISIONS.md) that the theorem is certified for that case only. (1, D_A) means seed 1 on region D_A
(P-APPC2:17: "The cases are named by the seed and the region"), so only seed 1's cone is needed. Nothing for D* was
built or costed. Seed 2 appears only as zero-cost hooks: the --seed flag and KFRAK[2].

The route: PROVED enclosures of eps0, eps1, Y1 (by the (c) route from eps1), K1bar and xi1, and from them (9.1) in
full and simplified, (X), (T) and eta_H.

## What is done

1. **The rigorous development** (code/devr.py). It is a Lohner-type validated Taylor step in python-flint arb/acb,
   at prec 256 with ctx.cap 400.
   - (a) Point series at v_k by Picard in truncated series, giving exact coefficient enclosures.
   - (b) An a priori box B, iterated until S_k + [0, h] F(step ball, B) is inside B. The Picard–Lindelöf argument
     holds on a convex box, so it also covers complex x.
   - (c) The remainder is h^N times the N-th coefficient, enclosed at the step ball with state B. The integral form
     keeps the mean in the convex hull, which also covers complex x.
   - The grid has 62 exact rational steps: 30 of 39/800 from 1/2 to 157/80, two of 3/80, then 30 of 39/800 to 7/2.
   - build() asserts that every stage after r(v) is linear in its unknown: E5 in g_u; W_uv free of W_u; E3u linear
     in Z and free of b_u. The assertions held in every run, checked against eq:tl5-cip-ricci at 87:1350–1359.
   - Branch-safe log for complex x: only g1 enters undifferentiated, through exp(g1).
   - Real nodes: the hat Taylor polynomials are subtracted coefficientwise before the range is evaluated. The hat
     side is exact (w^4 G is a polynomial in tau). On the blend steps [157/80, 2] and [2, 163/80] the extra term
     psi_2 (G2 - G1) is bounded separately, with Psi' <= 26.7320780704 (rigorous).
   - Modes: --mode node (real Chebyshev node i of n) and --mode box (complex box ib of nb on the boundary of E_rho).
2. **The hat prep** (code/ghatr.py --prep).
   - Output: out/hat/prep_1A.pkl, md5 a22e722f49eb262812875417780dca6b, 18 MB, 5.7 CPU-s, maxrss 286 MB.
   - It refuses unless case.txt has md5 a9c98c1523842281c351d7647805a5c0 and every one of the 10 blocks agrees in
     sha256 and sums with digests.txt (digests.txt md5 a23a75979a2967bf53f3b9f591c62e86). All agreed.
   - Hat x-degree M = 184, plus 1 for P_u and Q_u, so n >= 186 is needed. Chosen n = 190.
3. **Interpolation enclosure** (code/cheb.py, **written, never run**).
   - Bound: ||f|| <= Lam_n max|f(x_i)| + (1 + Lam_n) 2 M rho^(1-n)/(rho - 1), with Lam_n <= 2n.
   - Proof of the Lebesgue bound: |l_i(cos t)| <= sin t_i/|sin((t+t_i)/2)| <= 2 max(sin, cos)(t_i/2) <= 2.
   - M is the sup over the boundary of E_rho of (dev - seed). The hat is in P_{n-1}, so it adds nothing to M.
   - It refuses a missing node and a polynomial degree above n - 1. cover_check checks that the boxes cover the
     boundary of E_rho.
   - Selftest and controls: f = 1/(x-3) + x^5; a perturbed node value; degree refusal; missing-node refusal; T_n with
     the true M against M/1e6.
4. **Regular-form norms** (code/norms.py, **written, never run**).
   - eps_sq gives eps0^2 and eps1^2 from the warped-product form, with the singular frame products cancelled by hand
     (SX_i, SY_i). dK gives Delta K. build_PQ builds P and Q.
   - check_vs_b6 compares against b6.point at random interior points.
   - Controls that must fail: drop='sigma', drop='y', drop='cancel'.
5. **Assembly** (code/assemble.py, **written, never run, not reviewed**). It loads and checks the cover, builds the
   delta table through sup_enclose, evaluates the norms on 62 x 8 cells, and computes eps0, eps1, K1bar, Y1, xi1,
   (9.1) full and simplified, (X), (T) and eta_H, with md5 bindings. It labels its output PROVED only for a complete
   checked cover, and SLICE otherwise. Known blemishes: a dead line in deltas(), and an unused `if a.slice` block.
   A static check found that every function it calls exists. The constants e_-^2 and e_+^2 come from the r_s and r_e
   brackets, and each bracket is checked against the chapter's.

## What was verified, and how

- devr against base/dev_n1.py at x = 0.3, 3 steps, h = 39/800, N = 20: identical digits for R, R_u, W_u and b_u
  (out/test/t_cmp.log).
- Remainder at node 0 (n = 190, N = 40): the a priori box was found in 3 iterations, max |c_N| was about 2e6, and
  h^N |c_N| was about 1e-46 (out/test/t_rem.log).
- Box 0 full run (rho = 2, nb = 32, N = 24, K = 4): 25.3 CPU-s, 175 s wall, maxrss 77 MB (out/test/box0.{json,log}).
  - r_e = 11.73508635912921... lies in the chapter's bracket (11.73508635, 11.73508636).
  - r_s = 10.24756039016491688... lies in (10.24756039, 10.24756040).
  - Box sups at the last step: R 0.067, R_u 1.4e2, s_u 1.5e3, W_u 19; the largest x-jet is 1.3e5 (R_u, 2nd).
  - The tail term (1 + 2n) 2 M 2^(1-n) is about 1e-49, so it is negligible.
- Node i = 95 short run (3 steps, N = 40, K = 4, with hat): 5.5 CPU-s, maxrss 110 MB (out/test/node95_short.json).
  - e-bounds at step 0: R 7.7e-44 and W_u 4.4e-43 (value), with x-jets up to 4e-39.
  - At steps 1 and 2: about 1e-50 to 1e-49, with jets up to 1e-45.
  - This is a measurement on one node and three steps, not a bound over N1.
- Node i = 95 full run (out/slice/node_190_095.log, killed at step 55 of 62 by the stop order): 57.8 CPU-s for 56
  steps, maxrss 110 MB, 359 s wall. The a priori box was found in 2 iterations on every step after the first,
  including the blend steps 30 and 31. **No JSON was written**, because the output is written at the end, so its
  e-bounds over the later steps are not recorded.
- Hat prep: the case md5 and all 10 block sha256s and sums agree with digests.txt.

## What is not done

- Nothing is PROVED over N1. No complete cover was run, so eps0, eps1, K1bar, xi1, (9.1), (X), (T) and eta_H have no
  enclosure, even a SLICE one.
- cheb.py --selftest, norms.py (check_vs_b6 with its three controls) and assemble.py have never been run.
- No selftest driver for the five controls:
  - a perturbed node value (cheb);
  - a lowered tail majorant (cheb, T_n);
  - a dropped frame factor (norms drop=);
  - the truncation bound set to zero (devr --zero-trunc; assemble refuses such outputs);
  - a wrong case digest (ghatr --prep --expect-md5 <wrong>, which must REFUSE).
  The hooks exist; the driver does not.
- The K1bar multiple the brief asks for is not fixed. What is built is a multiple of the enclosed field errors:
  K1bar <= Kfrak (0.1038 for seed 1) + max Delta K. Here Delta K <= sqrt2 (|dW_v| + e^W sigma y |dW_x|
  + (y/4) e^-W tau |s_v - e^-dW (1 + dR/R) e^-(dP+dQ) (s_v + ds_v)|), evaluated on cells. It is not a multiple of
  eps0 + eps1. The trchi term cancels because it uses the data's R (lem:tl5-xt-gauge (a)).
- The run scripts in S/wpdn2/run/ (prep, node loop, box loop, resume, coverage check, assemble) were not written;
  the directory is empty.
- No report was written at S/reader/reports/WP-DN2.md. The hand-back carries the report, marked PARTIAL.
- No cost was measured at K = 7, which WP-DN3 needs.

## Exact next step, and the commands

Every job goes through code/job.sh, which applies the prefix, the free-memory check and nice 19:

    cd S/wpdn2/code
    ./job.sh <timeout-min> <log> <cmd ...>

Exit status 3 means the job did not start.

1. Selftests (cheap, under a minute each):

       ./job.sh 10 ../out/test/cheb_selftest.log python3 cheb.py
       ./job.sh 20 ../out/test/norms_check.log python3 norms.py

   Expect a near-zero relative difference from b6 and large ones for the controls sigma, y and cancel. Fix whatever
   fails, then write a selftest driver for the five controls listed above.
2. Wrong-digest control (must print REFUSED):

       ./job.sh 5 ../out/test/refuse.log python3 ghatr.py --prep --layout 1A \
           --expect-md5 00000000000000000000000000000000 --out /dev/null

3. A slice: nodes i = 0, 95, 189 and boxes ib = 0, 16, 31, each as its own job, one at a time:

       ./job.sh 40 ../out/slice/node_190_<iii>.log python3 devr.py --mode node --seed 1 --n 190 --i <i> --N 40 --K 4 \
           --hat ../out/hat/prep_1A.pkl --out ../out/slice/node_190_<iii>.json
       ./job.sh 20 ../out/slice/box_32_<ib>.log python3 devr.py --mode box --seed 1 --rho 2 --nb 32 --ib <ib> \
           --N 24 --K 4 --out ../out/slice/box_32_<ib>.json

   Then:

       python3 assemble.py --run ../out/slice --prep ../out/hat/prep_1A.pkl --n 190 --nb 32 --rho 2 --slice \
           --out ../out/slice/assemble_slice.json

   Its output is labelled SLICE, not a proof. Before trusting it, check assemble.py against the theorem (c) text
   in the next section. assemble.py expects files named node_*.json and box_*.json.
4. The full run, for (1, D_A) and seed 1 only:
   - all i in 0..189 and all ib in 0..31 into one run directory;
   - resume by skipping any i whose JSON exists (devr writes the JSON at the end, so a partial run leaves none);
   - check coverage, then assemble without --slice. The output is PROVED only if the cover is complete,
     cover_check passes, and every output has the same code md5, equations md5, seed, K and prec.

## Assembly formulas, as read in thm:tl5-xt (c) at 87

- (9.1): 2 eps0 + 4.996 (v* - 1/2) e^(K1bar (v* - 1/2)) eps1 < kappa_m. With v* = 7/2 and K1bar <= 0.11 this
  becomes 2 eps0 + 20.9 eps1 < kappa_m = 1/100. Under (9.1), eps0 <= 1/8.
- (T) left side on N1 <= 2 eps0 + sqrt2 (1 - eps0)^(-1/2) xi1/e_-.
- xi1 <= (3/2)(1 + 2 eps0)(sqrt5 + 2 eps0) e_+^2 eps1 (v* - 1/2) e^(K1bar (v* - 1/2)).
- Constants: e_-^2 >= 0.500241, e_+^2 <= 0.501384, e_- >= 0.707277.
- (X): xi1 < sqrt2 min Omega_hat, using Omega_hat^2 >= e^(2W)/(1 + eps0).
- eta_H (S-DATA-LEMMAS D6, fixed) = 2 eps0/c(-10) + sqrt2 e^(-2W) Omega_hat xi1, with c(-10) = 0.495. Planned bound:
  2 eps0/0.495 + sqrt2 xi1/(e_- sqrt(1 - eps0)).

## Inputs (paths and md5s)

- case.txt: S/prodprep/run_s1A/out/case.txt, md5 a9c98c1523842281c351d7647805a5c0 (read only).
- digests.txt: same directory, md5 a23a75979a2967bf53f3b9f591c62e86.
- Seed module: S/wpdn2/code/ext/seed.py, md5 fbed6588134a5691522c3492a55a7b9b. This is the fixed module; the
  original is S/wpdn0/code/seed.py. Do not use v1 (f1b599f2), which truncated its series to 10 terms.
- Equations: S/wpdn2/code/ricci_sym.pkl, md5 69a5702330dba6d11cff3914cfff72a8 (from S/wpdn1/out).
- Base code: S/wpdn2/code/base/, a copy of S/rwpdn1/code_fix, checked against code/base.code_fix.md5.
- Hat prep: S/wpdn2/out/hat/prep_1A.pkl, md5 a22e722f49eb262812875417780dca6b. It can be regenerated with
  `./job.sh 10 ../out/hat/prep_1A.log python3 ghatr.py --prep --layout 1A --out ../out/hat/prep_1A.pkl`.
- Code md5 stamped into the outputs (devr.py at run time): 9ac60ef34380606ee4e3d5c7c494bf3b. devr.py has not
  changed since; check it against code.md5.

## Series precision

ctx.prec = 256 and ctx.cap = 400 are set at import (devr.setup). Every arb_series and acb_series constructor passes
an explicit prec= (the series length), which flint then tracks. All of them are in devr.py and xj.py (grep-checked
at 07:45). ghatr.py, norms.py and cheb.py build no flint series: they use arb_poly, arb_mat and a first-order dual
class.

The development does not import seed.py and never calls seed_xi_series. Only assemble.py (never run) imports the
fixed seed module, and only for Rs(-10, v), which gives r over a step.

Pitfall found: arbs created before ctx.prec = 256 carry 53-bit radii, which is why devr sets the precision at import.

## Cost estimate, (1, D_A), seed 1, K = 4

- Node (n = 190, N = 40):
  - about 1.0 CPU-s per step x 62 steps, about 64 CPU-s per node (measured: 57.8 CPU-s for 56 steps);
  - maxrss 110 MB; JSON about 0.53 MB;
  - 190 nodes: about 12,200 CPU-s, about 100 MB of disk.
- Box (rho = 2, nb = 32, N = 24): 25 CPU-s each and 77 MB, so 32 boxes take about 800 CPU-s and 8 MB.
- Prep 6 CPU-s; assembly unmeasured (62 x 8 cells), estimated under 300 CPU-s.
- Total about 13,300 CPU-s, about 3.7 CPU-hours, about 110 MB of disk.
- Wall time at today's load: about 6.2 s per CPU-s (359 s for 57.8 CPU-s), so about 23 h serial. On a free core,
  about 3.7 h; nodes are independent and can run in parallel where the rules allow.
- K = 7 (for WP-DN3): unmeasured. Expect the x-jet work to grow with the jet order; measure one node first.

## Interface for the hierarchy (WP-DN3)

A PROVED sup over N1 of a field F with x-jets is:

    cheb.sup_enclose(node_values, n, M, rho, deg)

- node_values[i]: the enclosed sup over the v-step of |F^(f)(x_i)| from devr node runs. These are e[q][f] per step
  in the node JSON.
- M: the max over boxes of qsup[q][f] from devr box runs.
- deg: the degree of the hat part in x.

devr already carries x-jets to order K (flag --K). WP-DN3 needs K >= 7. That is untested at 7, and the box run must
also use --K 7.
