| case | S_F with WPP − stub, Σ₁ / Σ₂ (decades) | stub refinements | WPP refinements | stub CPU | WPP CPU | builds / cells built | per build, cells per build | job CPU (user + sys), peak RSS |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | -0.0024 / +0.0004 | 1813 + 617 | 3862 + 1124 | 1.71 s | 399.9 s | 3,682 / 15,279 | 0.109 s, 4.1 | 400.86 + 1.10 s, 295 MB |
| (2, D_A) | -0.0045 / -0.0017 | 890 + 583 | 1694 + 1020 | 1.08 s | 209.7 s | 1,828 / 7,889 | 0.115 s, 4.3 | 472.54 + 1.33 s, 290 MB |
|  | 𝔯_w with WPP (no stub reference): R_ϱ = 9.044e+14, R₀ = 4.475e+14 (FLOAT) | | 1917 + 5666, 2853 + 3325 | | 262.7 s | 2,359 / 9,380 | 0.111 s | |
| (1, D*) | -0.0072 / -0.0008 | 1862 + 632 | 3113 + 822 | 1.63 s | 273.2 s | 2,409 / 10,580 | 0.113 s, 4.4 | 273.36 + 2.00 s, 484 MB |
| (2, D*) | -0.0141 / +0.0004 | 649 + 610 | 3161 + 857 | 1.04 s | 375.8 s | 3,279 / 14,150 | 0.115 s, 4.3 | 375.32 + 2.11 s, 482 MB |

**Projection (estimated) of the S_F step at K = 200 and K = 800**: SLAB-G's stub refinement counts there (SLAB-G §5.1) × the case's WPP builds per stub refinement at K = 50 × its CPU per build at K = 50; that is, WPP's S_F CPU at K = 50 scaled by the growth of the stub's refinements.

| case | K | stub refinements | WPP builds per stub refinement at K = 50 | CPU per build | S_F CPU (estimated) |
|---|---|---|---|---|---|
| (1, D_A) | 200 | 12,026 | 1.52 | 0.109 s | 1,980 s (0.5 h) |
| (1, D_A) | 800 | 50,639 | 1.52 | 0.109 s | 8,330 s (2.3 h) |
| (2, D_A) | 200 | 6,561 | 1.24 | 0.115 s | 930 s (0.3 h) |
| (2, D_A) | 800 | 26,603 | 1.24 | 0.115 s | 3,790 s (1.1 h) |
| (1, D*) | 200 | 14,929 | 0.97 | 0.113 s | 1,640 s (0.5 h) |
| (1, D*) | 800 | 63,094 | 0.97 | 0.113 s | 6,910 s (1.9 h) |
| (2, D*) | 200 | 8,862 | 2.60 | 0.115 s | 2,650 s (0.7 h) |
| (2, D*) | 800 | 43,703 | 2.60 | 0.115 s | 13,050 s (3.6 h) |
