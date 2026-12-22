Dump: `wpfdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz`, 26640 nodes, μ = 1e-06, x = 0.65.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 26640 | to 4e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 26640 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 26640 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 26640 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 26640 | -1.376e-08 … +1.470e-08 | 26476 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 26640 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 26640 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865) | 26640 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 26640 | -1.401e-04 … -1.401e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 26640 | -1.401e-04 … -1.401e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 26640 | -7.557e-05 … -3.584e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 26640 | -1.037e-04 … -4.984e-05 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 26640 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 26640 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 26640 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 26640 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 26640 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 26640 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.07468, range 0.016 … 0.6667.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.000727572, 𝔵^ψ_q = 0.0221195, 𝔰₁ in the comparison = HMAX = 0.000173554.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 45.1963171821596, evaluator 45.1963171821596, difference 0; log10 W at the nodes 19.6285111545611.
- lead fractions at the nodes: C_P⁰ 0.397, C₁ 0.000, 𝔨_rec 0.603; at the node of W the lead is krec (C_P⁰ 0.03266, C₁ 0.04093, 𝔨_rec 0.07847).
- G6_f2o_text_over_ev: 1.121 … 17.99 (median 2.918); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 5.144 … 14.91 (median 8.609); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.78 s.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s1_S_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [19.568241, 19.568276] | 8.17e-05 | 1561 (1485) | tol | vertex (-1.12911, 3.41127) | 1.63 / 3.44 | 413 |
| bnbw_s1_S_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [19.568112, 19.568400] | 0.000663 | 1539 (1485) | tol | vertex (-1.12911, 3.41077) | 1.55 / 3.35 | 413 |
| bnbw_s1_S_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [18.788531, 18.788962] | 0.000994 | 1798 (1485) | tol | vertex (-1.12911, 3.41123) | 1.85 / 3.63 | 413 |

- evaluator nodes: log10 max over all nodes 19.628511, over the nodes inside D^κ 18.762336; cells in the clamped band: 1; υ in use: 47.

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1561 | 1.000082 | — | — |
| levels0 (levels) | 1485 | 1.067873 | True | True |
| levels2 (levels) | 1515 | 1.016532 | True | True |
| cells900 (cells) | 1485 | 1.067873 | True | True |
| cpu0 (cpu) | 1485 | 1.067873 | True | True |
| tol1e2 (tol) | 1514 | 1.004477 | True | True |
| control: φ at the lowest corner | — | 0.924286 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.016, k1^p 9.3e-07, l_J^Theta 0.0032, k_rec 0.0079, entry 0.0095, a_C^aleph 0.00012, a_A 0.15, C_1 1.3, a_o 0.00094).

wpfrun (proved letter-free parts, FLOAT letters): cover 16206 cells, 𝔰₁ 0.000173554, query levels 4, final cells 4201, CPU 124 s, wall 747 s.

| entry | log10 W |
|---|---|
| entry_txtPi1L2 | 18.701343 |
| entry_txtPi1L | 18.702853 |
| entry_Pi1L2 | 18.701418 |
| entry_Pi1L | 18.702928 |
| entry_txtold | 18.711665 |
| entry_old | 18.711740 |

- at W: CSf3 0.003539, CSh3_g1 0.00459, C1L2 0.004747, C1G_Pi1L2 0.009241, krec_Pi1L2 0.009337, entry_txtPi1L2 0.009548; box [[0.875, 0.9375], [0.875, 0.9375], [0.9375, 1.0]]
- lead fractions over the query cells: g1CSh 0.431, CSf 0.000, C1 0.000, krec 0.569
- cell / evaluator node max, krec_Pi1L2/x_krec: 3357 cells, 0.04864 … 0.3525 (median 0.07998), below 1: 3357
- cell / evaluator node max, C1L2/x_C1: 3357 cells, 0.04724 … 0.3322 (median 0.07799), below 1: 3357
- cell / evaluator node max, CP0_txt/x_CP0v: 3357 cells, 0.07005 … 0.3328 (median 0.1051), below 1: 3357
- cell / evaluator node max, entry_txtPi1L2/x_CP: 3357 cells, 0.04969 … 0.3525 (median 0.09192), below 1: 3357
- peak RSS (VmHWM) 592 MB.

Node stage (`wpfrun`): 1000 evaluator nodes sampled of 21720 provably inside D^κ; CPU 1 s.

| proved-parts quantity / evaluator array | nodes | log10 ratio min | median | max | share above 1 |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | -1.4236 | -1.1760 | -0.8445 | 0.000 |
| CSh3/x_CShm | 1000 | -1.3298 | -1.1410 | -0.8434 | 0.000 |
| CP0_txt/x_CP0v | 1000 | -1.3381 | -1.1493 | -0.8517 | 0.000 |
| C1L2/x_C1 | 1000 | -1.5568 | -1.3985 | -0.9356 | 0.000 |
| krec_Pi1L2/x_krec | 1000 | -1.5468 | -1.3929 | -0.9330 | 0.000 |
| entry_txtPi1L2/x_CP | 1000 | -1.5228 | -1.2192 | -0.9330 | 0.000 |
| entry_Pi1L2/x_CP | 1000 | -1.5228 | -1.2191 | -0.9329 | 0.000 |

- evaluator_CP0_vs_T_CP0S*max(G1X*CShm,CSfm): log10 0.00e+00 … 0.00e+00.

| step | CPU s | wall s | peak RSS MB |
|---|---|---|---|
| levelM_wpf.py (jw_s1_-1.1.log) | 228.9 | 1364.4 | 1934 |
| selftest.py (selftest_s1_S.out) | 36.7 | 217.3 | 423 |
| validate.py (val_s1_S.out) | 1.9 | 11.9 | 309 |
| wpfrun.py (wpfrun_s1_S.out) | 124.2 | 748.4 | 592 |
| bnbw.py (bnbw_s1_S_tau_0.0001.log) | 3.4 | 19.9 | 413 |
| bnbw.py (bnbw_s1_S_tau_0.001.log) | 3.3 | 21.0 | 413 |
| bnbw.py (bnbw_s1_S_uv_0.001.log) | 3.6 | 20.3 | 413 |
