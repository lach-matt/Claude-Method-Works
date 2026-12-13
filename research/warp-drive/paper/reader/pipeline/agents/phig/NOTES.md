# PHI-G running notes

Brief: S/brief_phig.txt + S/brief_rules_common.txt. Dir S/phig. Report S/reader/reports/PHI-G.md.
Started 2026-12-06.

## Log
- start: read briefs.
- read P-APPC2 (md5 443c510e601394b97e349f5f1655723a), rule.cpp (assemble 508-580, setup_elements 214, sample_cell,
  element file 470-480, chebmat matrices.h:148, chat exactfn.h:80), README, rule_ref.py header, phic.py (md5 22124672),
  eng/cells.py, cells3.py, bjet.py, tmk.py; ch. 87 def:tl5-wg-domains (2110), lem:tl5-seed (512), prop:tl5-hf-linear (3917).

## Task 1: what ĝ is on U_ij (P-APPC2 governs; rule.cpp checked against it)

Charts. a = 1/500 exactly. ξ = arsinh((u+1)/a), i.e. u = −1 + a sinh ξ (u < −1, ξ < 0). ξ₀ = −arsinh 4500 (u = −10),
ξ_A = −arsinh 500 (u = −2), ξ* = −arsinh 50 (u = −11/10). Element (i, j): box B_ij = [m_i ± h_i] × [m′_j ± h′_j]
in (ξ, v), m_i, h_i, m′_j, h′_j exact rationals (half-sum, half-difference of the box ends in def:appc-layouts);
element chart t = (ξ − m_i)/h_i, σ = (v − m′_j)/h′_j, x itself. Composite: t(u) = (arsinh((u+1)/a) − m_i)/h_i,
u(t) = −1 + a sinh(m_i + h_i t); σ(v) affine, v(σ) = m′_j + h′_j σ.
Use box U_ij = [c_(i−1) − d, c_i + d] × [c′_(j−1) − d′, c′_j + d′] with c₀ − d := ξ₀, c_(nξ) + d := top of region
(ξ_A or ξ*), c′₀ − d′ := 1/2, c′_(nv) + d′ := 7/2. Layouts: n_v = 2, c′₁ = 2, d′ = 3/80, v-boxes [1/2, 21231/10000],
[18769/10000, 7171/2000] (so m′₁ = 26231/20000, h′₁ = 16231/20000; m′₂ = 54629/20000? -> computed exactly in code).

Fields (eq:appc-fields, eq:appc-seedform), κ = 4:
  G^F_ij(t, σ, x) = Σ_(a,b,k) z^(ij,F)_abk 10^(−p) T_a(t) T_b(σ) T_k(x)   (a: t-degree, b: σ-degree, k: x-degree)
  R = R_s + (v−1/2)^4 Σ_(i′j′) χ_i′ ψ_j′ G^R_i′j′,  W = W_s + (v−1/2)^4 Σ χψ G^W,  F = (v−1/2)^4 Σ χψ G^F (F = m, n, s)
  each G_i′j′ evaluated in ITS OWN chart (t_i′, σ_j′) at the point.
  P = (2(1+x)m − (1−x)n)/3, Q = (2(1−x)n − (1+x)m)/3, b = (1−x²)s.
Seed (lem:tl5-seed, same for both seeds; λ enters only N₁ data): R_s > 1 solves
  2R + log((R−1)/(R+1)) = v − 2u + log((u+1)/(u−1))   (u < −1),
  ∂_v R_s = f(R)/2, ∂_u R_s = −f(R)/g(u), f(R) = 1 − R⁻², g(u) = 1 − u⁻²;
  e^(2W_s) = f(R_s)/(2 g(u)), W_s = ½ log(f(R_s)/(2g(u))).
Partition (def:appc-pou): Φ(s) = e^(−1/s)/(e^(−1/s)+e^(−1/(1−s))) on (0,1), 0 / 1 outside; Φ_i(ξ) = Φ((ξ − c_i + d)/(2d)),
Φ₀ = 1, Φ_nξ = 0, χ_i = Φ_(i−1) − Φ_i; ψ_j likewise in v with c′, d′.
On U_ij, Σχψ = 1, so (prop:appc-overlap) F = F_ij + δF with F_ij = seed + (v−1/2)^4 G_ij (own chart) and
  δF = (v−1/2)^4 Σ_((i′,j′)≠(i,j)) χ_i′ ψ_j′ (G_i′j′ − G_ij),
nonzero only on the strips |ξ − c_i| < d, |v − c′_j| < d′ (transitions of the neighbours). On U_ij the neighbours that
can be nonzero: (i±1, j), (i, j±1), (i±1, j±1).
Integers -> case.txt (rule.cpp assemble): per element e (config order = (i, j) ascending), per F in R, m, n, W, s:
  header "block i j F p N_t N_s M_e", then for a = 0..N_t, b = 0..N_s with some z ≠ 0: "a b z_ab0 ... z_abK", K the
  last nonzero k (zeros inside written "0"). z = ⌊10^p C + 1/2⌋ where C = Ĉ^(Nt) ⋆_a (Ĉ^(Ns) ⋆_b (Ĉ^(x,Me) ⋆_k Γ)),
  each transform floored in 𝔽 = 2^(−320)ℤ. M_e = max over the element's ξ-nodes of their segment's M.
  Nodes: t_a = −ĉ(a, N_t) (increasing), σ_b = −ĉ(b, N_s), x_k = ĉ(k, M_e) = cos(πk/M_e) (DEcreasing).
  Ĉ^N_na = ⌊2ω_nω_a ĉ(n(N−a), N)/N⌋ (= Chebyshev–Lobatto interpolation, ω = 1/2 at the ends), Ĉ^(x,M)_nk =
  ⌊2ω_nω_k ĉ(nk, M)/M⌋. So G_ij interpolates Γ at the nodes to the rounding of z (≤ ½10^(−p) per coefficient) and 𝔽.
  NOTE rule.cpp computes the node positions ξ_a = m̃_i − h̃_i ĉ(a, N_t) with m̃, h̃ = fl_rat(m_i), fl_rat(h_i) in 𝔽:
  the nodes are 2^(−320)-close to the exact chart's, which only affects what Γ is, not what ĝ is (ĝ is the integers
  in the EXACT rational chart).
  digests.txt per block: sha256 of the block text, nonzero count, S1 = Σz = 10^p G(1,1,1), S2 = Σ(−1)^(a+b+k) z =
  10^p G(−1,−1,−1), S0 = Σ_(a,b,k even) (−1)^((a+b+k)/2) z = 10^p G(0,0,0), z000, z100, z010, z001; case sha256 =
  sha256 of the whole case.txt.
Element file RULEEL2 (rule.cpp 470-480): "RULEEL2\n" "case <param digest> seg <s> records <n>\n", records sorted by
  (e, a, b): int32 e (0-based config index), a, b, NXe; then NF·NXe values in order f (R m n W s) major, k minor; each
  value: 1 byte (bit 7 sign, low 7 bits = byte length L) + L little-endian magnitude bytes of X, value = X 2^(−320).
  Γ^F_abk = G of the rule (G = (F − F_seed)/(v−1/2)^4 for R and W, F/(v−1/2)^4 for m, n, s) at (ξ_a, v_b, x_k).

## Log (after context reset)
- prodbg.py written (Case parser with digest checks, qball, remat_q, enclose_list_B, Phi table/bounds/jets, seed_tmk +
  ODE jets, ProdBackground.cell_jets, dispatcher on cells3.cell_jets_tmk_shared, elem_grid/elem_cells,
  gphi_element_prod with checkpoint, CLI). prodfl.py (float/mp evaluators), elemfile.py (RULEEL2 mmap reader).
- Fixes found by testing: (1) TMK closed form of Phi blows up on cells wide against the strip -> used only when the
  spread of g is <= 1/2 (_closed_ok), else constant-Ball coefficients from phi_table (9800 arb-series pieces on
  [1/100, 99/100]) + Cauchy bound near 0, 1 (s-dependent constant 1/(1 - 3s/2), coefficient = bound/k!);
  arb_series of 1/(1+e^g) loses everything for large g -> e^-g/(1+e^-g) below 1/2. (2) BUG: blend accumulated
  (G' - P) instead of (G' - G_ij) when two neighbours overlap (corners): fixed (G0 kept apart). Caught by t_a (a2 'full').
- t_a.py (tB2): a1 exact arb check of case integers vs Gamma at the Chebyshev nodes: worst 0.093 of the bound
  n_coef/2 10^-30 (PASS, conventions confirmed: a<->t increasing, b<->sigma increasing, k<->x decreasing, R m n W s);
  a2 enclosures on thin cells around 192 nodes contain rule's Gamma-values (off strips) and the mp full g-hat: 0 fails;
  a3 spots Rs(xi0,1/2), Rs(first node) = mp to 0e0 at 20 digits (diff < 1e-40), seed enclosure contains them; S1/S2/S0
  inside the own-polynomial enclosure for all 20 blocks. TEST (a) PASS, 10.4 CPU-s.
- t_b.py (tB2): 20 points (5 per element: 2 interior, xi-strip, v-strip, corner), all 20 jet coefficients x 5 fields:
  b1 mp central FD (h=1e-10, 50 digits) within TM remainder + 2|D_h - D_2h|: 2000/2000, worst ratio 0.186;
  b2 prodfl float jets (definition form, g0 jets): 2000/2000, worst 0.005. Remainders 1e-14 (interior) .. 6e-10
  (corners). PASS, 24 CPU-s.
- t_c.py (tB2): gres_prod.py = gres5 unchanged with sources.approx_from_cheb -> prodfl.jets_float. P1 element (1,1)
  interior, P2 element (2,1) on the xi-strip, x in {-.25,-.1875,-.125}, mu=1, k<=3: phic encloses gres floats at
  ratios Gmax 1.000/1.032/1.063/1.084, Gw 1.000/1.067/1.105/1.185 (P1), same to 3 digits at P2. PASS. phic ~60 CPU-s
  for the 3 thin cells (p_tables_x + gphi_cells); gres 16-25 CPU-s.
- t_elem.py (segment 0 of the real s1A run, S/prodprep/run_s1A/out/elem_00.bin, mmap, read-only, 1,124,559,907 B):
  sha256 34cf8d16... = .sha256 file; parameter digest e725aa99... computed here from the canonical string = `rule params`
  (canonical strings identical) = the file header's; seg 0, 30414 records = expected: elements (1,1),(1,2) own xi-nodes
  0..86 (87 x 137 = 11919 each), (2,1),(2,2) own 0..23 (24 x 137 = 3288 each), the same (a,b) sets; the least
  |XB - xi_a| met in the ownership decisions 2.9e-89 (arb at 300 bits: decided). NXe = 185 everywhere; (e,a,b) strictly
  increasing; no trailing bytes; longest value 40 bytes. PASS. 5.3 CPU-s, maxrss 1.15 GB (mmap pages, file-backed).
  4a (float) Chebyshev-Lobatto coefficients of Gamma decay along x (|c_0| ~1e-2..1e-5 -> 1e-11 at n 20-39 -> 1e-17..1e-19
  floor at n >= 60) and along sigma (-> 1e-14 at 20-39, floor 1e-16..1e-19): smooth in the assumed node order.
  4b (float) Gamma vs (F_prov - F_seed)/(v-1/2)^4 of PHI-C's provisional table g0/appC_R528_264_40_48.npz at 6 nodes in
  all 4 elements: max |diff| / max |Gamma| between 2e-6 and 4e-4 (worst m at (3,20,100): 3.1e-8/8.7e-5); i.e. the real
  file's values are the provisional background's to 4-6 digits in the assumed field order (R m n W s), x order
  (k <-> x_k = cos(pi k/M), decreasing) and normalisation. A swapped field or reversed x would differ at O(1).
  S/prodprep/run_s1A/check_00/ not used for values (see below whether it holds comparable ones).
- check_00 holds no element-node values (hand-off at column 16 vs the quad-double line, segment certificates): nothing
  there to spot-check element values against; 4b (provisional table) stands in, as a float check.
- Only near-coincidence of an element node with a column boundary: last node (a = 104) of (2,1), (2,2) at XB[32] = xi_e
  (diff < 2e-119 at 400 bits), owned by column 31 whatever the decision; every segment-0 decision is clear.
- elements.py (task 4), exact rationals (sinh by Taylor partial sums / exp bound): U_ij meets D^kappa iff its lower-left
  corner does (D^kappa a down-set of Dbar, U_ij in Dbar). Depends on the tilt: kappa = kappa' = 1/100 (the program's):
  EVERY element of every case needs targets. kappa = kappa' = 1/4: (2,2) of (2,D*) and (2,2), (3,2) of (1,D*) need none
  (tau_2 > v*). Thresholds kappa_ij (upper row): 2S(2,2) 0.1938, 1S(2,2) 0.2253, 1S(3,2) 0.1806, 1A(2,2) 0.2642; kappa'
  thresholds all > 1/4. phi_ij = Phi_o(tau1(corner)) + Phi_i(tau2(corner)); phi_11 = 0; rates not fixed in the text.
  Cells at PHI-C widths (global chart, = phic.element_grid exactly; PHI-C's 15,552 / 14,976 reproduced): 1A 4x1296 =
  5184; 2S 4x2448 = 9792; 1S 6x1728 = 10368 (kappa 1/100). At 9-10 CPU-s/cell: 13.0-14.4, 24.5-27.2, 25.9-28.8 CPU-h;
  the three cases 25,344 cells, 63-70 CPU-h ((2,D_A) +5184, 13-14 CPU-h). Element-chart widths: ~7000-7900 per element.
- prodbg memory-lean (prodbg_v1.py kept): Case.C no longer caches Ball tensors; derivatives by deriv_iter (depth first,
  the same chebder chain, <= N+1 tensors alive). t_a2/t_b2 rerun: PASS, t_b output identical to before.
- CLI: --chart {global (default, PHI-C's widths), element}, --batches K (pilot, partial, marked), header digests of
  elem_*.bin / handoff_*.bin in --dir checked against the cfg digest (case.txt / digests.txt carry no parameter digest).
- t_real.py (SYNTHETIC coefficients of the production shape 105 x 137 x 185, decay 10^-(.3a+.4b+.3k), on tB2's 1A
  layout; 406 MB of quotients): cell_jets 12 interior cells of (1,1) at global widths 32.8 CPU-s (2.7/cell, all
  t_poly); 12 strip/corner cells of (2,1): 85.6 CPU-s (7.1/cell; blend 58.7 for 28 strip evaluations); phic.gphi_cells
  on the 12 interior cells (mu 1, k <= 3): 262 CPU-s = 21.8 CPU-s/cell (PHI-C: 9-10 with the provisional table);
  peak RSS 1,519 MB (watchdog at 2,400). Remainders on random data not indicative of the real case's.
- t_prof.py (synthetic, production shape): one rectangle of (1,1), side A / side B, 8 cells each: gphi_cells 160.9 /
  141.0 CPU-s (20.1 / 17.6 per cell); background 41.0 / 37.2 (cell_jets on the 8 cells 19.2 / 18.5, on the 32 p-table
  pieces 21.8 / 18.7: the cost of a call is nearly independent of its cell count); phic's own 120 / 104 (15 / 13 per
  cell, PHI-C 7-9 + 25 per batch-side). Peak RSS 1.79 GB.
- realcheck.py (float node check of a case.txt against its element files): tB2 40 nodes, worst 4.9e-12 (W, where Gamma
  cancels), typical 1e-16..1e-15. CLI check on tB2: headers of 3 element files + 3 hand-offs = cfg digest, digests agree.
  CLI grho pilot on tB2 (element (2,1), --batch 4 --batches 1, global widths, grid 9 x 9 x 16): 81 CPU-s, G^rho >= 8.27
  over 4 of 1296 cells (partial, marked); rerun resumed from the checkpoint without recomputing.
- Lazy block store (Case(store=DIR), CLI uses OUT/blocks): parse keeps one block resident; C() loads from .npy.
  t_lazy.py: identical enclosures (bitwise) to the in-memory case on 6 strip/corner cells of 3 elements: PASS.
- t_a3/t_b3: t_a and t_b rerun on the final module (lazy store, deriv_iter, CLI): output identical to t_a/t_b apart from
  timing lines. PASS.
- Report written: S/reader/reports/PHI-G.md. Verification pass against the logs fixed: tB2 is on layout 1A (its boxes,
  seed, xi_e, v_e are s1A's), not "layout B"; rule.cpp assemble starts at 508; 4a floor 1e-16..1e-19 and 20-39 max
  4.25e-11; 4b range 1.6e-6..3.6e-4; element-chart widths 3.0-5.7x per case.
- t_stripfrac.py (float): at PHI-C's widths 17 of 81 (t, sigma) rectangles of each 1A element lie on a strip (272 of
  1296 cells, 21.0 %), one of them the corner. Neighbour polynomial cost is per CALL (~20 CPU-s, t_real B: 58.7 s for
  3 neighbour calls), not per evaluation: ~+40 CPU-s per strip side batch, ~+1.2 CPU-s per cell averaged.
- Soundness fix in gphi_element_prod: the checkpoint recorded only n; a resume with another --batch would map batch
  numbers to other cells and could still report 'complete'. Now it records case sha, element, md5 of the cover, batch,
  mu, kmax, K, nb, method and refuses a mismatch; 'complete' = the finished batches cover every cell. ck_test.sh tests it.
- ck_test.sh (final prodbg, new out grho_tB2_ck): run 1 (--batch 4 --batches 1, element (2,1)) gave the same line as
  cli_grho_tB2.log apart from CPU-s (74 s): G^rho >= 8.26732 over 4 of 1296; run 2 resumed in 0.3 CPU-s; run 3 with
  --batch 8 refused (ValueError: written with batch = 4). PASS.
- fl(1/500) relative error is exactly 0.1875 U (the docstring said "below 0.01 U"; corrected in prodbg and the report).
- Report final: S/reader/reports/PHI-G.md, md5 06200aa761802dd67825daf8eb8d5779.
