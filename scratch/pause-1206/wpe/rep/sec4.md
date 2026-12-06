## 4. Selftests with negative controls (computed)

`python3 r2/selftest.py` (log `r2/selftest.log`): **18 checks, 0 failures**, about 6 CPU-seconds.

| check | what it defends | result |
|---|---|---|
| certificate ≥ λ_max on 400 random 20 × 20 Metzler matrices | the Collatz–Wielandt direction (an underestimate would pass a failing cell) | PASS, min rel 0 |
| certificate = λ_max at the Perron vector | that the certificate loses nothing but rounding | PASS, max rel 1.7 × 10⁻⁹ |
| λ = 1.001 and 1.00001 (U not PSD, least eigenvalue −2 × 10⁻⁴, −2 × 10⁻⁶) | **negative control**: a matrix known not PSD must fail | PASS: both the certificate and the interval Cholesky refuse |
| λ = 0.999 and 0.99999 (U PSD) | the test is not vacuous | PASS: both accept |
| U = [[1, −2], [−2, 1]] | **negative control**, by hand | PASS: refused by both |
| U = [[2, −2], [−2, 2]] (PSD, singular) | outward rounding cannot certify a margin of 0 | λ = 1 + 7 × 10⁻¹⁶: not certified, as it should not be; Cholesky refuses too |
| ℭ^Ξ at N = 2 = the hand-expanded recursion | the recursion transcribed in code | PASS, rel 2.2 × 10⁻¹⁵, every entry rounded up (min difference ≥ 0) |
| ℭ^Ξ_(00ϰ) = 0, ℭ^Ξ_(jjϰ) = jℳ_(0,ϰ) | the two closed forms the text states | PASS |
| synthetic N = 0 and N = 1 problems, admissible | the cover passes what is admissible | PASS (max λ 0.74, 0.77) |
| the same with a planted rate drop at u = −6 | **planted rate violation must be caught**, and only there | PASS: 12 cells fail, all with u₀ ∈ [−7, −6] |
| the same with a planted bulk entry at (−4, 1.5) | a planted 𝔐 violation is caught locally | PASS: 4 cells fail, the four around the point |
| N = 1 with ℳ_(0,+) × 3000 at one node | a planted coupling is caught locally | PASS: 4 cells fail |
| a negative off-diagonal upper bound of 𝔅 | the hypothesis of def:tl5-hf-rates is enforced | refused (assertion) |

On the evaluator's data the planted-violation control is §5's V2 itself: at the 35 (u, v) nodes where the evaluator's rates
read at τ fall short (M1), the certificate fails at exactly those nodes and the interval Cholesky agrees at all 810.
