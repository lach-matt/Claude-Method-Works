# WP-DN2: the PROVED route over N1 for (1, D_A). PARTIAL

Status: **PARTIAL.** Work stopped on 2026-12-13 at 07:36 UTC, on the coordinator's order after the author concluded
the paper at its merged text (07:34 UTC). The N1 cover is closed as open work and kept for resumption. **Nothing over
N1 is PROVED.** The resume point is
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn2/NOTES-RESUME.md.
Every md5 is in the code.md5 beside it. S below is the scratchpad directory.

## 1. Scope

The theorem is certified for (1, D_A) alone (notes/DECISIONS.md, 2026-12-13). Cases are named by seed and region
(P-APPC2:17: "The cases are named by the seed and the region"), so (1, D_A) needs only seed 1's cone. Nothing for D*
was built, tested or costed. Seed 2 survives only as a free flag and a constant (Kfrak = 0.09194).

## 2. The route as built

**Development (code/devr.py).** This is a validated Taylor step per v-step, in python-flint arb/acb (prec 256, cap
400), over 62 exact rational steps of N1. Each step does three things:

- **Point series.** At v_k with state S_k, Picard iteration in truncated series fixes one coefficient per pass, so
  every coefficient below N is an exact enclosure.
- **A priori box.** B is iterated until S_k + [0, h] F(step ball, B) lies inside B. The Picard–Lindelöf argument
  needs only a convex box, so it covers complex x as well.
- **Remainder.** The remainder is h^N times the N-th coefficient, enclosed with base point the step ball and state B.

**Deviation from the brief.** The brief asks for a majorant on a complex disc. The build uses this Lagrange (integral)
remainder with an a priori Picard enclosure instead. The integral form keeps the mean value in the convex hull, so it
is valid for real and complex x alike. It needs no radius of analyticity in v.

**Linearity.** r(v) is the only nonlinear stage. The code asserts that every later equation is linear in its unknown
(E5 in g_u; W_uv free of W_u; E3u linear in Z and free of b_u), checked against eq:tl5-cip-ricci. The assertions held
in every run.

**Field errors at real nodes.** The hat is w^4 G(t0, sigma(v), x), a polynomial in tau, so its Taylor polynomial is
exact. It is subtracted coefficientwise before the range is evaluated:

    |e| <= sum_{j<N} |dev_j - hat_j| h^j + sum_{j>=N} |hat_j| h^j + h^N |rem|

On the blend steps [157/80, 2] and [2, 163/80], the term psi_2 (G2 - G1) is bounded through sup |w^4 D|, and for
v-derivatives through sup |(w^4 D)'| + Psi' sup |w^4 D|, with Psi' <= 26.7320780704 (rigorous, since Phi'(1/2) = 2).

**Hat prep (code/ghatr.py).** The prep refuses unless case.txt has md5 a9c98c1523842281c351d7647805a5c0 and all 10
blocks agree in sha256 and sums with digests.txt. Hat x-degree M = 184, plus 1 for P_u and Q_u, so n >= 186 is
needed. Chosen n = 190.

**Interpolation (code/cheb.py; written, not run).**

    ||f||_[-1,1] <= Lam_n max_i |f(x_i)| + (1 + Lam_n) 2 M rho^(1-n)/(rho - 1),   Lam_n <= 2n.

- M is the sup of (dev - seed) on the boundary of E_rho, from complex boxes covering it. The hat side lies in
  P_{n-1}, so it contributes nothing.
- Lebesgue bound: |l_i(cos t)| <= sin t_i/|sin((t + t_i)/2)| <= 2 max(sin, cos)(t_i/2) <= 2. Summing over the n
  nodes gives Lam_n <= 2n. This is a bound, not an estimate; Rivlin's exact value enters only as a remark.
- rho = 2 < 1 + sqrt2, because h(x) = (2/(1 + x^2))^(1/2) has branch points at +-i.

**Analyticity on E_rho (argument; not machine-checked).**

- Stage 1 (r, R) is analytic on E_rho with R != 0 inside, by the maximum principle and the box bounds.
- The later stages are linear, with coefficients analytic on E_rho minus {+-1}.
- At +-1 the singularity is removable: the metric is real-analytic and axis-regular, invariant functions are
  analytic in (1 + x)/2, and the identity theorem applies.
- On the boundary of E_2, |1 +- x| >= 0.25 and |1 - x^2| >= 0.5625.

**Norms (code/norms.py; written, not run).**

- Regular form on the warped product, in the frame n3 = e3/(sqrt2 Omega), n4, f_x, f_1, f_2:

      |D A|^2 = |D^h A_B|^2 + sum_i |d alpha_i|^2 + 2 sum_i |(A_B - alpha_i h)(., grad psi_i)|^2

- The singular products f_x(psi_i)(alpha_x - alpha_i) and f_x(psi_i) A_3x are cancelled by hand.
- The base connection was checked against Koszul.

**K1bar.** K1bar <= Kfrak + max Delta K, with Kfrak = 0.1038 for seed 1, where

    Delta K <= sqrt2 (|dW_v| + e^W sigma y |dW_x| + (y/4) e^-W tau |s_v - e^-dW (1 + dR/R) e^-(dP + dQ) (s_v + ds_v)|)

The trchi term cancels because it uses the data's R (lem:tl5-xt-gauge (a)).

**Deviation from the brief.** This is a multiple of the enclosed field errors, not of eps0 + eps1. The effective
multiple was not computed.

**Assembly (code/assemble.py; written, not run).** It implements thm:tl5-xt (c) as read at 87:

- (9.1): 2 eps0 + 4.996 (v* - 1/2) e^(K1bar (v* - 1/2)) eps1 < 1/100, and its simplified form 2 eps0 + 20.9 eps1
  < 1/100 when K1bar <= 0.11.
- (T) left side <= 2 eps0 + sqrt2 (1 - eps0)^(-1/2) xi1/e_-.
- xi1 <= (3/2)(1 + 2 eps0)(sqrt5 + 2 eps0) e_+^2 eps1 (v* - 1/2) e^(K1bar (v* - 1/2)).
- (X): xi1 < sqrt2 min Omega_hat.
- eta_H <= 2 eps0/0.495 + sqrt2 xi1/(e_- sqrt(1 - eps0)).

It labels its output PROVED only for a complete, checked cover with consistent md5s, and SLICE otherwise.

## 3. Selftests and controls. PARTIAL

**Run and passed:**

- devr agrees digit for digit with the independent dev_n1 (x = 0.3, 3 steps, N = 20).
- The hat prep's digest checks.
- The linearity assertions.
- r_s = 10.24756039016491688... and r_e = 11.73508635912921... lie in the chapter's brackets.

**Built, not run:**

- cheb (perturbed node value, lowered tail majorant M/1e6, degree refusal, missing-node refusal);
- norms against b6.point, with the controls drop = sigma, y, cancel;
- --zero-trunc (assemble refuses such outputs);
- ghatr --expect-md5 (wrong digest must REFUSE).

No driver runs all five together.

## 4. Slice measurements (seed 1)

| run | settings | CPU-s | maxrss | wall | result |
|---|---|---|---|---|---|
| hat prep | 10 blocks | 5.7 | 286 MB | 44 s | digests agree |
| box ib = 0 | rho 2, nb 32, N 24, K 4 | 25.3 | 77 MB | 175 s | M: R 0.067, R_u 1.4e2, s_u 1.5e3, max jet 1.3e5; tail about 1e-49 |
| node i = 95 | n 190, N 40, K 4, 3 steps | 5.5 | 110 MB | 41 s | e: 7.7e-44 at step 0, about 1e-50 after; jets up to 4e-39 |
| node i = 95 | full, killed at step 55/62 | 57.8 | 110 MB | 359 s | a priori box in 2 iterations on every step after the first, blend steps included; no JSON |

These are measurements on one node and one box. They are not enclosures over N1.

## 5. Full cost, (1, D_A), seed 1, K = 4

- Nodes: about 64 CPU-s each, so 190 nodes take about 12,200 CPU-s.
- Boxes: 32 at 25 CPU-s, about 800 CPU-s.
- Prep and assembly: under 300 CPU-s.
- **Total: about 13,300 CPU-s (3.7 CPU-h) and about 110 MB of disk.**
- Wall time: about 23 h serial at today's load (6.2 s per CPU-s), or about 3.7 h on a free core.
- K = 7: not measured.

## 6. Run procedure. PARTIAL (S/wpdn2/run/ was not written)

The commands are in NOTES-RESUME.md, "Exact next step". In order:

1. Selftests.
2. The wrong-digest control.
3. A slice of nodes 0, 95, 189 and boxes 0, 16, 31, assembled with --slice.
4. All 190 nodes and 32 boxes, one job at a time through code/job.sh, resuming by skipping existing JSON.
5. Coverage check, then assemble without --slice.

## 7. Interface for the hierarchy

    cheb.sup_enclose(node_values, n, M, rho, deg)

- node_values: per-step e[q][f] from devr node JSON.
- M: the max of qsup[q][f] over devr box JSON.
- deg: the hat's x-degree.

devr carries x-jets to any order through --K. WP-DN3 needs K >= 7; untested at 7.

## 8. Series precision

ctx.prec = 256 and ctx.cap = 400 are set at import. Every arb_series and acb_series constructor (all in devr.py and
xj.py) passes an explicit prec=, which flint then tracks. The development does not use seed_xi_series. assemble.py
imports only the fixed seed module (S/wpdn0/code/seed.py, md5 fbed6588134a5691522c3492a55a7b9b, copied to
code/ext/seed.py), for Rs.

## 9. What is open

- Every PROVED enclosure: eps0, eps1, Y1, K1bar, xi1, (9.1), (X), (T), eta_H.
- The cheb, norms and assemble runs, and the five-control driver.
- The explicit K1bar multiple in terms of eps0 + eps1.
- The run scripts.
- The cost at K = 7.

## 10. Bindings

- case.txt: a9c98c1523842281c351d7647805a5c0
- digests.txt: a23a75979a2967bf53f3b9f591c62e86
- seed module: fbed6588134a5691522c3492a55a7b9b
- equations (ricci_sym.pkl): 69a5702330dba6d11cff3914cfff72a8
- hat prep: a22e722f49eb262812875417780dca6b
- devr.py: 9ac60ef34380606ee4e3d5c7c494bf3b (the md5 stamped into the outputs)

The full list is in S/wpdn2/code.md5.
