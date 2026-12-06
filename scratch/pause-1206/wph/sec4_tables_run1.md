
#### Rows, pins and margins, c_r = 1 (the text's form)

| case | rule row, H / record | pins ϱ_t / f, H | record | printed | same-floor row, H / record | pins, H | record | margins (rule f, ϱ; same-floor f, ϱ) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | th0.6875 / θ 0.6875 | -20.47 / -20.62 | -20.47 / -20.62 | -20.47 / -20.62 | th0.625 / θ 0.625 | -20.27 / -20.62 | -20.27 / -20.62 | 0.0025, 0.0022, 0.0005, 0.0069 |
| (2, D*) | th0.875 / θ 0.875 | -24.70 / -24.70 | -24.70 / -24.70 | -24.66 / -24.70 | th0.8125 / θ 0.8125 | -24.66 / -24.70 | -24.66 / -24.70 | 0.0067, 0.0095, 0.0050, 0.0038 |
| (1, D*) | th0.75 / θ 0.75 | -27.53 / -27.70 | -27.53 / -27.70 | -27.53 / -27.70 | th0.75 / θ 0.75 | -27.53 / -27.70 | -27.53 / -27.70 | 0.0029, 0.0015, 0.0029, 0.0015 |
| (2, D_A) | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | -19.41 / -19.53 | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | 0.0012, 0.0019, 0.0012, 0.0019 |

| case | A1 at the rule row: bounds | targets | 4AB ≤ (bounds; targets) | 𝔰_*/𝔰₁ ≤ (bounds; targets) | ε̄ set by | ϱ term |
|---|---|---|---|---|---|---|
| (1, D_A) | all hold | all hold | – | – | – | – |
| (2, D*) | fails s1_x | fails s1_x | – | – | – | – |
| (1, D*) | all hold | all hold | – | – | – | – |
| (2, D_A) | all hold | all hold | – | – | – | – |

| case | evaluator's rule | admissible rule, pins | rows failing the 𝔵 condition (excess of (5/8)𝔰₁K₃/(1 − 𝔰₁) over 𝔵^z) | after lowering 𝔰₁: rule, pins, same-floor; all admissible; largest Δlog₁₀ of f, ϱ |
|---|---|---|---|---|
| (1, D_A) | th0.6875 | th0.6875, -20.47 / -20.62 | th0.875 (+5.5e-18), th1.0 (+4.7e-18) | th0.6875, -20.47 / -20.62, th0.625; no; 1.4e-14 (𝔵 condition still fails) |
| (2, D*) | th0.875 | th0.8125, -24.66 / -24.70 | th0.5 (+6.6e-17), th0.6875 (+6.3e-17), th0.75 (+1.3e-16), th0.875 (+9.5e-18), th1.0 (+2.1e-18) | th0.875, -24.70 / -24.70, th0.8125; no; 0.0e+00 (𝔵 condition still fails) |
| (1, D*) | th0.75 | th0.75, -27.53 / -27.70 | th0.6875 (+1.6e-17) | th0.75, -27.53 / -27.70, th0.75; no; 0.0e+00 (𝔵 condition still fails) |
| (2, D_A) | th0.75 | th0.75, -19.41 / -19.53 | th0.625 (+6.1e-17), th0.875 (+3.0e-18), th1.0 (+1.1e-17) | th0.75, -19.41 / -19.53, th0.75; no; 0.0e+00 (𝔵 condition still fails) |

#### Signed differences H − record, c_r = 1 (decades for logarithms; over the seven rows of each case)

| field | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| f1 log₁₀ f | [0, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-1.1e-14, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f2 log₁₀ ϱ | [-7.1e-15, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f0 min | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] | [-1.1e-14, +7.1e-15] | [+3.6e-15, +7.1e-15] |
| f15 rt1 | [-7.1e-15, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f12 log₁₀(ε_cl/ε_*) | [-1.4e-14, +8.4e-15] | [-5.3e-15, +9.1e-15] | [-7.2e-15, +1.1e-14] | [-8.5e-15, +1.2e-14] |
| f14 η | [0, 0] | [0, 0] | [0, 0] | [0, 0] |
| f21 xa | [-1.4e-17, 0] | [-1.1e-16, 0] | [-1.1e-16, +1.1e-16] | [-1.4e-17, +5.6e-17] |
| f16 rt2 (round trip) | [0, +1.1e-14] | [-3.6e-15, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f17 rt3 (round trip) | [-1.2e-14, +1.2e-14] | [-3.6e-15, +7.1e-15] | [0, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f20 (round trip) | [-1.1e-14, 0] | [-1.1e-14, +7.1e-15] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f4 η₀ (round trip) | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] |
| f3 binding term of ϱ | 0 mismatches | 0 mismatches | 0 mismatches | 0 mismatches |

#### Rows, pins and margins, c_r = 0.1 (the evaluator's hypothetical)

| case | rule row, H / record | pins ϱ_t / f, H | record | printed | same-floor row, H / record | pins, H | record | margins (rule f, ϱ; same-floor f, ϱ) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | th0.6875 / θ 0.6875 | -20.47 / -20.62 | -20.47 / -20.62 | – | th0.75 / θ 0.75 | -19.99 / -20.62 | -19.99 / -20.62 | 0.0064, 0.0022, 0.0031, 0.0090 |
| (2, D*) | th0.8125 / θ 0.8125 | -24.49 / -24.66 | -24.49 / -24.66 | – | th0.875 / θ 0.875 | -24.06 / -24.66 | -24.06 / -24.66 | 0.0051, 0.0048, 0.0042, 0.0099 |
| (1, D*) | th0.75 / θ 0.75 | -27.23 / -27.68 | -27.23 / -27.68 | – | th0.75 / θ 0.75 | -27.23 / -27.68 | -27.23 / -27.68 | 0.0008, 0.0026, 0.0008, 0.0026 |
| (2, D_A) | th0.75 / θ 0.75 | -19.41 / -19.53 | -19.41 / -19.53 | – | th0.8125 / θ 0.8125 | -19.00 / -19.53 | -19.00 / -19.53 | 0.0051, 0.0019, 0.0040, 0.0010 |

| case | A1 at the rule row: bounds | targets | 4AB ≤ (bounds; targets) | 𝔰_*/𝔰₁ ≤ (bounds; targets) | ε̄ set by | ϱ term |
|---|---|---|---|---|---|---|
| (1, D_A) | fails closing_margin | all hold | – | – | – | – |
| (2, D*) | all hold | all hold | – | – | – | – |
| (1, D*) | all hold | all hold | – | – | – | – |
| (2, D_A) | fails closing_margin | all hold | – | – | – | – |

| case | evaluator's rule | admissible rule, pins | rows failing the 𝔵 condition (excess of (5/8)𝔰₁K₃/(1 − 𝔰₁) over 𝔵^z) | after lowering 𝔰₁: rule, pins, same-floor; all admissible; largest Δlog₁₀ of f, ϱ |
|---|---|---|---|---|
| (1, D_A) | th0.6875 | th0.6875, -20.47 / -20.62 | none | th0.6875, -20.47 / -20.62, th0.75; yes; 0.0e+00 |
| (2, D*) | th0.8125 | th0.8125, -24.49 / -24.66 | th0.5 (+6.6e-17), th0.6875 (+6.3e-17), th0.75 (+1.3e-16) | th0.8125, -24.49 / -24.66, th0.875; no; 0.0e+00 (𝔵 condition still fails) |
| (1, D*) | th0.75 | th0.75, -27.23 / -27.68 | th0.6875 (+9.7e-17) | th0.75, -27.23 / -27.68, th0.75; no; 0.0e+00 (𝔵 condition still fails) |
| (2, D_A) | th0.75 | th0.75, -19.41 / -19.53 | th0.625 (+6.1e-17), th0.875 (+1.6e-17), th1.0 (+1.1e-17) | th0.75, -19.41 / -19.53, th0.8125; no; 0.0e+00 (𝔵 condition still fails) |

#### Signed differences H − record, c_r = 0.1 (decades for logarithms; over the seven rows of each case)

| field | (1, D_A) | (2, D*) | (1, D*) | (2, D_A) |
|---|---|---|---|---|
| f1 log₁₀ f | [0, +1.1e-14] | [-3.6e-15, +7.1e-15] | [0, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f2 log₁₀ ϱ | [-3.6e-15, +1.4e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f0 min | [0, +1.1e-14] | [-3.6e-15, +7.1e-15] | [0, +7.1e-15] | [+3.6e-15, +1.1e-14] |
| f15 rt1 | [-3.6e-15, +1.4e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f12 log₁₀(ε_cl/ε_*) | [-1.4e-14, +8.4e-15] | [-5.3e-15, +1.1e-14] | [-8.0e-15, +8.0e-15] | [-8.5e-15, +1.2e-14] |
| f14 η | [0, 0] | [0, 0] | [0, 0] | [0, 0] |
| f21 xa | [0, +1.4e-17] | [-1.1e-16, 0] | [-1.1e-16, +1.1e-16] | [-1.4e-17, +5.6e-17] |
| f16 rt2 (round trip) | [0, +1.1e-14] | [0, +3.6e-15] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +7.1e-15] |
| f17 rt3 (round trip) | [-1.2e-14, +1.2e-14] | [-3.6e-15, +7.1e-15] | [-3.6e-15, +1.1e-14] | [-7.1e-15, +1.1e-14] |
| f20 (round trip) | [-1.1e-14, 0] | [-1.1e-14, +7.1e-15] | [-7.1e-15, +1.1e-14] | [-3.6e-15, +1.1e-14] |
| f4 η₀ (round trip) | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] | [-3.6e-15, 0] |
| f3 binding term of ϱ | 0 mismatches | 0 mismatches | 0 mismatches | 0 mismatches |

#### T5 formed (instrumented records)

| case | rows identical to the _XSC record | c_r | rule row, H / record | pins, H / record | same-floor, H / record | pins, H / record | η₀ term binding at the rule row | A1 at the rule row (bounds; targets) |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | yes | 1 | th0.6875 / θ 0.6875 | -20.47 / -20.62 / -20.47 / -20.62 | th0.625 / θ 0.625 | -20.27 / -20.62 / -20.27 / -20.62 | (r/2)/(R₀ + r_M0) | all hold; all hold |
| (1, D_A) | yes | 0.1 | th0.6875 / θ 0.6875 | -20.47 / -20.62 / -20.47 / -20.62 | th0.75 / θ 0.75 | -19.99 / -20.62 / -19.99 / -20.62 | (r/2)/(R₀ + r_M0) | fails closing_margin; all hold |

| field | (1, D_A) c_r 1 | (1, D_A) c_r 0.1 |
|---|---|---|
| f4 η₀ (formed) | 1.4e-14 (abs.) | 1.1e-14 (abs.) |
| f19 log₁₀ c_εMη₀ | 4.4e-15 (abs.) | 3.6e-15 (abs.) |
| f16 rt2 | 1.1e-14 (abs.) | 1.1e-14 (abs.) |
| f17 rt3 | 1.2e-14 (abs.) | 1.2e-14 (abs.) |
| f15 rt1 | 1.1e-14 (abs.) | 1.4e-14 (abs.) |
| f20 | 1.4e-14 (abs.) | 1.4e-14 (abs.) |
| f12 | 1.4e-14 (abs.) | 1.4e-14 (abs.) |
| f1 log₁₀ f | 1.4e-14 (abs.) | 1.1e-14 (abs.) |
| f2 log₁₀ ϱ | 1.1e-14 (abs.) | 1.4e-14 (abs.) |
| f0 | 1.4e-14 (abs.) | 1.1e-14 (abs.) |
| f14 η | 0.0e+00 (abs.) | 0.0e+00 (abs.) |
| f21 xa | 1.4e-17 (abs.) | 1.4e-17 (abs.) |
| mismatches of the binding term of ϱ, of η₀ | 0, 0 | 0, 0 |
