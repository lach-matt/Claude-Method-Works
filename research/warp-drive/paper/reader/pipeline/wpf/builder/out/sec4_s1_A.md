Dump: `wpfdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz`, 13320 nodes, μ = 1e-05, x = 0.2.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 13320 | to 4e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 13320 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 13320 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 13320 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 13320 | -7.600e-10 … +8.426e-10 | 13263 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 13320 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 13320 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865) | 13320 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544) | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 13320 | -3.512e-04 … -3.512e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 13320 | -3.512e-04 … -3.512e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 13320 | -2.019e-04 … -8.088e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 13320 | -3.248e-04 … -1.673e-04 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 13320 | to 9e-16 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 13320 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 13320 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 13320 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 13320 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.0332, range 0.02041 … 0.1033.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.000660442, 𝔵^ψ_q = 0.0115641, 𝔰₁ in the comparison = HMAX = 0.000749989.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 29.2114193910694, evaluator 29.2114193910694, difference 0; log10 W at the nodes 12.6863582501031.
- lead fractions at the nodes: C_P⁰ 0.695, C₁ 0.000, 𝔨_rec 0.305; at the node of W the lead is krec (C_P⁰ 0.0268, C₁ 0.02049, 𝔨_rec 0.03412).
- G6_f2o_text_over_ev: 2.223 … 15.86 (median 8.725); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 4.405 … 7.113 (median 5.591); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.45 s.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s1_A_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [12.736248, 12.736291] | 9.85e-05 | 1097 (846) | tol | vertex (-2.02799, 3.29916) | 1.10 / 2.61 | 192 |
| bnbw_s1_A_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [12.736146, 12.736538] | 0.000903 | 1030 (846) | tol | vertex (-2.02798, 3.29772) | 1.22 / 2.73 | 192 |
| bnbw_s1_A_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [12.673278, 12.673704] | 0.000981 | 1269 (846) | tol | vertex (-2.02800, 3.29998) | 1.44 / 2.90 | 192 |

- evaluator nodes: log10 max over all nodes 12.686358, over the nodes inside D^κ 12.577182; cells in the clamped band: 25; υ in use: 21.

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1097 | 1.000099 | — | — |
| levels0 (levels) | 846 | 1.042046 | True | True |
| levels2 (levels) | 907 | 1.010843 | True | True |
| cells900 (cells) | 871 | 1.017769 | True | True |
| cpu0 (cpu) | 846 | 1.042046 | True | True |
| tol1e2 (tol) | 919 | 1.007355 | True | True |
| control: φ at the lowest corner | — | 0.853860 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.0084, k1^p 3.4e-06, l_J^Theta 0.0017, k_rec 0.02, entry 0.005, a_C^aleph 3.8e-05, a_A 0.15, C_1 1.2, a_o 0.00068).

wpfrun (proved letter-free parts, FLOAT letters): cover 24921 cells, 𝔰₁ 0.000116365, query levels 4, final cells 848, CPU 228 s, wall 1255 s.

| entry | log10 W |
|---|---|
| entry_txtPi1L2 | 11.928498 |
| entry_txtPi1L | 11.926932 |
| entry_Pi1L2 | 11.928549 |
| entry_Pi1L | 11.926983 |
| entry_txtold | 11.927996 |
| entry_old | 11.928046 |

- at W: CSf3 0.003045, CSh3_g1 0.003831, C1L2 0.003268, C1G_Pi1L2 0.005283, krec_Pi1L2 0.0055, entry_txtPi1L2 0.005565; box [[-0.05391, -0.02339], [0.875, 0.9375], [0.8125, 0.875]]
- lead fractions over the query cells: g1CSh 0.355, CSf 0.000, C1 0.000, krec 0.645
- cell / evaluator node max, krec_Pi1L2/x_krec: 645 cells, 0.09023 … 0.2075 (median 0.142), below 1: 645
- cell / evaluator node max, C1L2/x_C1: 645 cells, 0.09076 … 0.2041 (median 0.1401), below 1: 645
- cell / evaluator node max, CP0_txt/x_CP0v: 645 cells, 0.1085 … 0.2369 (median 0.162), below 1: 645
- cell / evaluator node max, entry_txtPi1L2/x_CP: 645 cells, 0.09023 … 0.2369 (median 0.1551), below 1: 645

Node stage (`wpfnodes`): 1000 evaluator nodes sampled of 12150 provably inside D^κ; CPU 1 s.

| proved-parts quantity / evaluator array | nodes | log10 ratio min | median | max | share above 1 |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | -1.1849 | -1.0710 | -0.8037 | 0.000 |
| CSh3/x_CShm | 1000 | -1.1098 | -0.9387 | -0.8274 | 0.000 |
| CP0_txt/x_CP0v | 1000 | -1.1181 | -0.9471 | -0.8357 | 0.000 |
| C1L2/x_C1 | 1000 | -1.3060 | -1.1774 | -0.8234 | 0.000 |
| krec_Pi1L2/x_krec | 1000 | -1.2956 | -1.1732 | -0.8201 | 0.000 |
| entry_txtPi1L2/x_CP | 1000 | -1.2663 | -0.9542 | -0.8201 | 0.000 |
| entry_Pi1L2/x_CP | 1000 | -1.2663 | -0.9542 | -0.8200 | 0.000 |

- evaluator_CP0_vs_T_CP0S*max(G1X*CShm,CSfm): log10 0.00e+00 … 0.00e+00.

| step | CPU s | wall s | peak RSS MB |
|---|---|---|---|
| selftest.py (selftest_s1_A.out) | 27.0 | 149.2 | 199 |
| validate.py (val_s1_A.out) | 1.6 | 8.9 | 171 |
| wpfnodes.py (wpfnodes_s1_A.out) | 145.9 | 805.5 | 427 |
| wpfrun.py (wpfrun_s1_A.out) | 228.6 | 1257.1 | 429 |
| — (wpfrun_s1_A_fail1.out) | 221.6 | 1228.5 | 412 |
