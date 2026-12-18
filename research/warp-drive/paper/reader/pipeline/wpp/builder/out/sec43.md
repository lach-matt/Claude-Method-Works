### 4.3 The results, case by case

**The case inputs** (read from each dump; 𝔵^ψ at the choice is x times the ratio of COMB27's record at the chosen (𝔰_♭, θ)):

| case | nodes | R22 | R22Q | G1X (evaluator) | 𝔤₁ (text) | 𝔵^ψ = x·R22 | 𝔵^ψ at the choice | 𝔵^ψ_q = x·R22Q |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 13,320 | 0.003302 | 0.05782 | 1.02 | 1.0006 | 6.604e-04 | 3.383e-04 | 0.0116 |
| (2, D_A) | 13,320 | 0.006161 | 0.07678 | 1.02 | 1.0002 | 1.540e-03 | 4.290e-04 | 0.0192 |
| (1, D*) | 26,640 | 0.001119 | 0.03403 | 1.02 | 1.002 | 7.276e-04 | 3.252e-04 | 0.0221 |
| (2, D*) | 26,640 | 0.002344 | 0.04418 | 1.02 | 1.0002 | 1.055e-03 | 4.549e-04 | 0.0199 |

**The dump copy changes nothing.** In all four cases the record the dump copy wrote is byte-identical to COMB27's (md5 957e33e6, 78a135c4, cd280b4c and 69c73bb4 for (1, D_A), (2, D_A), (1, D*) and (2, D*)): 5,655 numeric leaves each, 0 differing (`out/records.json`).

**Mode E: every quantity reproduces the evaluator in every case.**

| case | quantities | contained at every node | worst signed rel. difference (quantity: min, max) | largest rel. width | evaluator's suprema inside | `KD` = `KDn_` | 𝔞_o recheck |
|---|---|---|---|---|---|---|---|
| (1, D_A) | 119 | 119 of 119 | b^D_3: -2.49e-14, +2.64e-14 | 1.35e-12 | all | yes | 0 |
| (2, D_A) | 119 | 119 of 119 | b^D_2: -3.75e-14, +2.63e-14 | 2.07e-12 | all | yes | 0 |
| (1, D*) | 119 | 119 of 119 | b^D_3: -1.68e-14, +1.54e-14 | 7.85e-13 | all | yes | 0 |
| (2, D*) | 119 | 119 of 119 | b^D_3: -3.61e-14, +2.79e-14 | 2.07e-12 | all | yes | 0 |

"Contained" means the evaluator's float lies inside WPP's Ball at every node; all 119 quantities are contained, not merely within 10⁻¹² (the worst differences are those of b^D_j, which sums the most terms). The relative widths are the Balls' own rounding.

**Mode T: the text's 𝔤₁ in C_P⁰ and C_(P,0)⁰.** Largest signed relative difference over the nodes (positive: the evaluator is above) / difference of the suprema in decades; "0" is below 10⁻¹²:

| quantity | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| 𝔨_A | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔨_B | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| (1 − 𝔵^ψ_q)⁻¹ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| C_P^v | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_(P,ϱ)^v | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| C_(P,0)^v | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_P′ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎 | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎_ϱ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔎₀ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎′ | +1.939 % / +0.00834 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^D | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^D_ϱ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔎^D₀ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^ℵ | +1.939 % / +0.00664 | +1.980 % / +0.00475 | +1.796 % / +0.00571 | +1.980 % / +0.00558 |
| 𝔞_o | +1.939 % / +0.00663 | +1.980 % / +0.00474 | +1.796 % / +0.00570 | +1.980 % / +0.00558 |
| 𝔞_i | +1.939 % / +0.00663 | +1.980 % / +0.00475 | +1.796 % / +0.00570 | +1.980 % / +0.00558 |
| 𝔟_o (ϱ) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔟_i (ϱ) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔟_o (η₀) | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔟_i (η₀) | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_P⁰ | +1.939 % / +0.00834 | +1.980 % / +0.00851 | +1.796 % / +0.00773 | +1.980 % / +0.00851 |
| C_(P,0)⁰ | +1.939 % / +0.00834 | +1.980 % / +0.00851 | +1.796 % / +0.00773 | +1.980 % / +0.00851 |

**Mode R: 𝔵^ψ at the chosen (𝔰_♭, θ).** Range of the signed relative difference over the nodes / difference of the suprema in decades (the quantities not listed do not contain 𝔵^ψ):

| quantity | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| 𝔨_A | [+5.6e-04, +6.0e-04] / +0.00024 | [+1.9e-03, +2.0e-03] / +0.00082 | [+5.8e-04, +7.6e-04] / +0.00025 | [+8.6e-04, +1.1e-03] / +0.00037 |
| 𝔎 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎′ | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎₀ | [0, 0] / 0 | [0, 0] / 0 | [0, +6.4e-04] / 0 | [0, +1.0e-03] / 0 |
| 𝔎^D | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎^D₀ | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |
| 𝔎^ℵ | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔞_o | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔞_i | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔟_o (η₀) | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |
| 𝔟_i (η₀) | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |

**P3: the coefficient triples at their suprema (mode E)**, as (coefficient of e^(φ/2)Y_s, of ϱ, of η₀), with the bound of (c):

| case | 𝔰_P⁰ | 𝔰_P′ | 𝔓′ | 𝔓 | bound of (c), decades |
|---|---|---|---|---|---|
| (1, D_A) | (0.04426, 0, 13.24) | (0.05032, 502.83, 41.07) | (0.2248, 2317.5, 221.6) | (0.3928, 2317.5, 221.6) | 0.00505 |
| (2, D_A) | (0.04851, 0, 11.79) | (0.08617, 139.45, 39.94) | (0.3754, 584.5, 203.1) | (0.6987, 584.5, 203.1) | 0.00842 |
| (1, D*) | (0.05986, 0, 13.12) | (0.1193, 58247, 72.63) | (0.5921, 278695, 238.9) | (1.488, 278695, 238.9) | 0.00971 |
| (2, D*) | (0.05121, 0, 11.85) | (0.2111, 1359.4, 73.08) | (0.7834, 5244.7, 211.9) | (1.963, 5244.7, 211.9) | 0.00872 |

In mode T only 𝔰_P⁰ moves at its supremum, by the factor 𝔤₁/G1X (0.9810, 0.9806, 0.9824 and 0.9806), and 𝔓′'s first coefficient at (1, D_A) by the same factor; every other entry is unchanged.

**One line per case:**

- **(1, D_A):** E: 119 of 119 contained, worst -2.5e-14 / +2.6e-14 (b^D_3), widths ≤ 1.3e-12; records identical. T: +1.939 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00664, 𝔞_o +0.00663, 𝔞_i +0.00663, C_P⁰ +0.00834 decades, 𝔎′ +0.00834. R: 𝔨_A [+0.056 %, +0.060 %], supremum +0.00024 decades, no product supremum moves. (c): at most 0.00505 decades.
- **(2, D_A):** E: 119 of 119 contained, worst -3.7e-14 / +2.6e-14 (b^D_2), widths ≤ 2.1e-12; records identical. T: +1.980 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00475, 𝔞_o +0.00474, 𝔞_i +0.00475, C_P⁰ +0.00851 decades. R: 𝔨_A [+0.188 %, +0.205 %], supremum +0.00082 decades, no product supremum moves. (c): at most 0.00842 decades.
- **(1, D*):** E: 119 of 119 contained, worst -1.7e-14 / +1.5e-14 (b^D_3), widths ≤ 7.9e-13; records identical. T: +1.796 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00571, 𝔞_o +0.00570, 𝔞_i +0.00570, C_P⁰ +0.00773 decades. R: 𝔨_A [+0.058 %, +0.076 %], supremum +0.00025 decades, no product supremum moves. (c): at most 0.00971 decades.
- **(2, D*):** E: 119 of 119 contained, worst -3.6e-14 / +2.8e-14 (b^D_3), widths ≤ 2.1e-12; records identical. T: +1.980 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00558, 𝔞_o +0.00558, 𝔞_i +0.00558, C_P⁰ +0.00851 decades. R: 𝔨_A [+0.086 %, +0.113 %], supremum +0.00037 decades, no product supremum moves. (c): at most 0.00872 decades.
