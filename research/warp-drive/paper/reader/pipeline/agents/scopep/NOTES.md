# SCOPE-P notes (running log)

22:45 UTC 2026-12-12 start. Brief read. Free 11.5 GB avail, disk 4.6 GB free, load ~4.
Read R-WP-PROV in full; WP-PROV fixed copy §1, §4, §5.4, §7.
22:5x Read WPE (§1,3.4,3.5,5.3,6), WPE-K (summary, §3 lemmas, §8, §10-11), WP-CPL (§0,1,4), R-WP-CPL (verdict, M1-M4,
  correction), WPH margins (§4.2, §4.7), WP-AX §3.3/§4.3 per-level widths, WP-CPF §4 (vertex bound P-F7b, per level).
  Key facts:
  - E as wired by WP-PROV = R1c depth-1 rates on R1c depth-1 cells (3,233), stub max lam 0.99708 (R1c LP makes many
    cells tight). Production E per WPE-K = V0x on V0's own cover (26,713 cells at 1A), min delta 1.000%, median 2.31%.
  - WPE §6: with R1c refit on proved cells "the cell test cannot fail; what remains is how much phi it costs".
    1% rate margin = 0.0365 dec of f at 1A (WPE-K). So E's real demand is phi, shared with H's budget.
  - H budget: element (2,1) margin over B3 ~1.2e-24 is 1.26 dec at the present pin (R-WPH), pins move 1:1 with W when
    closing binds (0.6314 dec of W -> 0.618 of pins). PORT-B proved letter-free parts already cost 0.618.
  - cpf uses a VERTEX bound (P-F7b): affine part at 8 vertices + hi; excess quadratic in h. cpl uses Gram bound only:
    excess first order (M_1 0.435/0.093/0.022 % at 2^-8/-10/-12). ℱ vs stub: <= level 2 (2^-6) already meets budget at
    the four tightest cells (stub product form far above truth).
  - Per-level widths (WP-AX, provisional): F^Y_2 at 1A W cell 233, 7.45, 1.27, 1.02, 1.01, 1.01 (levels 0-5).
  - CPU share at nice 19/autogroup 10 measured: 0.31 of a core.
22:55 copied p1A c00000-c00045 (46 chunks, sha ok), config, L00, gphi el_1_1 to S/scopep/p1Acopy.
  Working tree S/scopep/w = S/wpprov minus test/out/logs/p1Acopy/pilot, prov = R-WP-PROV code_fix, paths repointed.
22:57 launched F hybrid on new copy (job f_store_new.log).

## 23:08 UTC 12 Dec (after context summary)
- Coordinator's addition (seven candidates for E's supply or demand): to be a ranked section of the report.
- Stub lambda (R1c depth-1 rates, 3,233 cells, e_stub_1A1_lam.npz): max 0.99708, q50 0.9247, q90 0.9746, q99 0.9923;
  above 0.9: 1,955; 0.95: 1,090; 0.98: 231; 0.99: 70; 0.995: 9 (computed, FLOAT).
- WPE-K's V0x budget (S/wpek/out/wpd_1A_..._x1.01.json): 26,713 cells, delta min 1.0000 %, q0.1/1/10/50 % 1.003/1.037/1.257/2.310 %,
  10,025 cells below 2 % (FLOAT).
- WPH: in D_A eps_bar = min(eps_cl, eps_*), closing binds by 0.011 dec (rule row); W enters eps_* (1/W), S_F + S_M enters eps_cl.
  So F's and G's rises do not add: f falls by about the larger of the two (beyond the 0.011 offset). Rates enter through e^(phi/2).
- G's 15 inputs (WPP.md s.2.4): k1mu (WPF F5), C1, krec, C1r, krecr, k2, C10, krec0 (WPF F7, F8), zfr (PORT-B G1), f0, f1, f2o, f2i
  (not built; letter-free given kappa0 (PORT-B item 4), |T|, ||C_(.0)||, z_, c), xpsi, xpsiq (per case scalars, WP-H's choice);
  CP0, CP00 (PORT-B item 4, C_P^0 per cell).  All nondecreasing; WP-PROV's G run took all 17 from the stub at every cell.
- S_F = sum_k M_k w_k (max over cells meeting slab k): decided by at most K arg-max cells per face.
- Blend strips (WP-GF 3.3): of 1,336 L00 cells then written, 312 hot = 160 residue (fixed by gf) + 152 blend-strip (genuine
  neighbour), 0 of 512 interior (1,1) cells hot (median k3 1,358).  So K3's hot set at level 0 is the blend strips.
- p1A holds letters only until DONE.json; couplings (cplmod addq), cpf, ax come after.  E's couplings on p1A exist only on
  WP-PROV's pilot chunk c00100.
- Jobs written: ebud.py (E budget with per-group e_g and rho_g), gconc.py (S_F concentration), aniso.py (coupling excess by
  direction at the 1A tightest cell, cpl copy in S/scopep/cpl = cplmod_p1A/code, md5s a0a5a88b / 2d86d7dd).

## 23:50 UTC 12 Dec
- aniso.py (rc 0, 122.8 CPU-s, 631 MB): excess by direction at the 1A tightest point, provisional background.  The loose
  blocks lose in (t, sigma): B_2_3 +29 % over the corner values at (t, sigma) half-width 2^-7, +1.8 % (bound) at x 2^-7,
  +17 % at x 2^-4.  B_0_3 +1.0 % at (t, sigma) 2^-7, +1.7 % at x 2^-4.  Lower ends: <= 0.1 % at 2^-7, 0.6-1.1 % at level 0.
  Level-0 boxes (2^-4 all, global chart; config ht = hs = hx = 0.0625): B_0_3 +1,943 %, M_3 +12,845 %.
- ebud2.py (rc 0, 144 CPU-s): per-name elasticities on all 26,713 V0x cells.  At the tightest 10 %: B_0_3 share 0.875
  (median), Eo_0 0.458, Ei_3 0.514, B_3_3 0.082, sqcO3 0.036; loose blocks B_0_2 0.0002, B_1_2 0.0000, B_2_3 0.0008
  (q90 0.028, 0.005, 0.079).  Alone budgets q0.1 %: B_0_3 1.13 %, Eo_0 1.84 %, Ei_3 1.88 %, B_2_3 10.6 %, B_0_2 23 %.
- vert.py (rc 0, 3.4 CPU-s, B only): a vertex bound (P-F7b form) on cpl's bulk blocks, FLOAT: B_2_3 at (t, sigma) 2^-7
  29.2 % -> 0.60 %; at x 2^-4 16.7 % -> 1.6 %; B_0_3 1.03 % -> 0.27 % and 1.74 % -> 1.04 %; level-0 box B_0_3 1,943 % -> 207 %.
  B-only provisional cost 0.34 CPU-s per box.
- E cells in the global chart: median half-widths (2^-8.6, 2^-8.1), tight 10 % median (2^-9.1, 2^-9.1), argmin
  (2^-7.61, 2^-7.42); 58 cells of zero width in one direction (clipped).
- Two-tier budget (rho form, worst cell): s = 1.05 x V0x, fine (B, O, E) 1 % -> coarse (M, F, H) 8.6 %; s = 1.10: 2 % / 14.9 %.
- K3 hot set at level 0 in the copy (1,400 cells): 160 hot, exactly the sigma-row on each side of the (1,1)/(1,2) seam
  (5 t-columns x 16 x x 2 rows), k3 4.3e4-1.85e7 against interior median about 1,500.  E's tightest 10 % are not on
  seams (30 of 2,671 meet the v strip, against 669 of 26,713 overall).

00:54 UTC 13 Dec (date -u checked)
- gconc (stub + store hybrid, 443 CPU-s, 366 MB): hybrid S_F outer 16.1617 (+1.598 dec over stub 14.5632), inner
  15.8591 (+0.907 over 14.9518); n50/n90/n99 2/3/31 and 2/7/40; top slab 32.4 % / 32.6 %, top 5 slabs 94.4 % / 89.4 %.
  Store account: 37,942 of 174,768 letter cell-pieces served, 2,006,390 missing-leaf refusals; m1 inputs all fell back.
- glead: the lead slabs' arg-max cells (outer 13-15, inner 6-8) sit on the K3-hot seam leaves L0/352-359, 712-719
  ((1,1), chunks 11, 23) and L0/1008-1015, 1368-1375 ((1,2), chunks 33, 45), k3 1.04e6-1.85e7; outer slabs 10-12 on
  L0/936-943, 1296-1303 (hot, 1.1e5-8.8e5). Slabs on no hot leaf move <= +1.9 % (o), +3.5 % (i). So G's level-0 rise
  is the hot leaves' width.
- F: my earlier ranking of F's cells by entry was wrong. W per cell = mu^-2 e^(phi/2) entry (wpfrun.W). W's cell ranks
  307th by entry. Re-ran WPF on the copy with a read-only hook (scopep_bind.py; 182 CPU-s, 450 MB; W 12.471568
  reproduced). Within 0.01/0.05/0.1/0.3/0.5 dec of W: 11/108/218/341/384 of 848 cells. The 218 within 0.1 lie on 125
  leaves of (2,2), none written; cells fully on served leaves reach W 10.47, partly served 11.30.
- Face-table binders (FT7L2, 96 % of krec at W's cell) for the top 30 cells: 28 leaves of (2,1)/(2,2), none written;
  within 0.3 dec: 235 leaves. Table values recomputed to 1e-15.
- s_u scans (k_dir, k_dir^Lambda): global, chosen 0.125 on the copy (max log10 br -0.479) against 2 on the stub; at
  s_u = 2 the max is +0.456 and all 49 cover cells within 0.3 dec meet K3-hot seam leaves (36 hot leaves), all fail
  Sigma^Pi. All 7,480 Sigma^Pi failures (sample 200) on served leaves. So the whole level-0 dW = 0.544 comes through
  the global s_u, dragged by the seam rows; W's own cells still carry stub letters. Factor check: W x3.49 needs br
  x12.2 at the binders, of at most x16 from s_u 2 -> 0.125.
- Chapter 87 lem:tl5-hfpi-c1 (line 10882): u1 "a positive continuous function on D-bar"; entry_pi2 docstring: "any
  s_u is valid". So a continuous s_u(p) (small on the seam rows, 2 elsewhere) needs no text change. Estimated effect:
  W back to about the stub's value at its present top; unmeasured.
- F named-leaf cost: 125-450 leaves x 270 CPU-s = 9-34 CPU-h per level.
- Totals revised: 260-2,600 CPU-h (2,850 with two full F levels), central about 915. My CPU in all about 1,270 CPU-s.
- Margin rows added: s_u(p) for F + seam cleared, s = 1.05: about 0.60-0.75 dec; seam still hot: about -0.7.
