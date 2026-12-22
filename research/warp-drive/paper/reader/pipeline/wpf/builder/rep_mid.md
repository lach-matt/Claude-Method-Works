
### 3.1 Results at (1, D_A) (`out/selftest_s1_A.json`)

**T1–T5.** Every check is true, and every control is caught:
- T1 enclosure, the shrink control caught for each formula;
- T2 monotonicity, the −α control failing as it must;
- T3 K_rec^r: the closed form contains the bisection, and the 2𝔨_tr⁴ control is caught;
- T4 α^ℵ ≤ α and α^ℵ = `alpha_aleph_M`, with the exponent control caught;
- T5 the closed values, 𝔣₂^o and 𝔣₂^i ≤ 𝔣₂, and the 35-for-36 and 2-for-√2 controls caught.

**T6** (log10 deviation of the node ratio; the true transcription meets about 10⁻¹⁵):

| mutant | quantity | deviation | tolerance | caught |
|---|---|---|---|---|
| ϖ′ 36 → 35 | F3_varpip | 0.0121 | 1.5e-15 | yes |
| K_rec^r 3𝔨_tr⁴ → 2𝔨_tr⁴ | F5_Krec_r | 0.0084 | 2.1e-15 | yes |
| k₁^p without (1 − 𝔰₁)⁻¹ | F5_k1p | 3.4e-6 | 1.1e-15 | yes |
| 𝔩_J^Θ (43n) → (42n) | F6_lJ_Theta_n7 | 0.0017 | 7.7e-16 | yes |
| 𝔨_rec μ^(1/2) → μ on 𝔷₁ | F8_krec | 0.0199 | 3.9e-16 | yes |
| entry 𝔵_q → 𝔵_q² | F9_entry | 0.0050 | 4.8e-16 | yes |
| a_C^ℵ al/√7 → al/√6 | F5_k1p (text α) | 3.8e-5 | 1.2e-15 | yes |
| family (r/2)^(1/2) → r^(1/2) | F4_aA_B1 | 0.1505 | 8.7e-16 | yes |
| C₁ bracket min → max | F7_bracket_n1 | 1.181 | 1.7e-15 | yes |
| 𝔞_o with 𝔣₁ for 𝔣₀ | G6_ao | 6.8e-4 | 6.8e-16 | yes |

**T7** is in §4.1.

CPU: 27.0 s (wall 149 s, 199 MB) for T1–T7 together.

## 4. Validation, case by case

The comparison is against the evaluator's own arrays at its nodes, with the record's optimum
(μ, θ, s_b, options) of COMB27 and every letter read by the FLOAT stub. Nothing in this section is a bound on the text's
W: it shows that the transcription computes what the evaluator computes where the two forms agree, and it names every
place where they differ and why. The ratios are text over evaluator.

### 4.1 (1, D_A): μ = 10⁻⁵, θ = 0.6875, s_b = 3·10⁻⁴, x = 0.2, t₂ = 0.03, 𝔰₁ (leaf) = 1.16365·10⁻⁴

The record: the dump run (`ev/levelV_s1_4_-2.0_vq_dDK_WPF.json`, md5 b077fec6) equals COMB27's record (957e33e6) in all 18
lsupW leaves, with a difference of exactly 0.

**Leaf by leaf** (`out/val_s1_A.json`):

