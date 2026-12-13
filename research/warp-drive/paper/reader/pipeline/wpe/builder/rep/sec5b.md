### 5.3 Which couplings the rates feel (`m/cdecomp.py`)

With the rates held fixed, every coupling is scaled by γ (𝔒 → γ𝔒) and γ* is the factor at which the node λ_max reaches 1;
the same for the same-level couplings ℭ_(jj) alone, the cross-level ℭ_(jj′) (j′ < j) alone, and the m ≥ 1 inputs alone
(ℳ_(m,ϰ), ℱ_(m,ϰ), ℋ_m for m ≥ 1 scaled inside the recursion). γ* − 1 is the headroom a coupling enclosure can take before
the rates must move. (1, D_A) with 18 bisection steps, the others with 12 (relative resolution about 2 × 10⁻⁴).

| γ* (rates of M3, the R1 τ-rates) | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| all couplings | 1.054 | 1.093 | **1.008** | 1.077 |
| same-level only (ℭ_(jj) = jℳ_(0,ϰ)) | 1.213 | 1.808 | **1.010** | 1.167 |
| cross-level only (ℭ_(jj′), j′ < j) | 1.055 | 1.098 | 1.043 | 1.140 |
| m ≥ 1 inputs only | > 3 | > 3 | 2.16 | > 3 |
| the same with the evaluator's rates (M0), all | 1.066 | 1.071 | 1.009 | 1.074 |
| worst node at γ = 1.25 (u, v), Perron vector's leading components | (−2.02, 2.51): (3,+), (4,+), (3,0) | (−2.38, 2.00): (3,+), (4,+), (2,+) | (−1.16, 2.26): (4,+), (4,−), (3,+) | (−1.14, 2.39): (4,+), (3,+), (4,−) |

So: (i) the m ≥ 1 inputs, the ones the evaluator takes from its growth model and RIG-S1's mexact replaces, do not matter for
the rates (a factor 2–3 on all of them is needed to move the test); (ii) what decides it is the m = 0 couplings, cross-level
(ℱ_(0,ϰ), and ℋ₀ times ℳ_(0,ϰ)) in D_A and at (2, D*), and **the same-level couplings jℳ_(0,±) at level 4 at (1, D*),
where 1 % more of them breaks the node test** even with the re-solved rates; (iii) the headroom is 0.8 % to 9 %, so an
enclosure of the m = 0 couplings that is wider than the float by more than that moves the rates, and the rates then move
by a fraction of the excess: from γ = 1.25 to 1.5, λ_max rises by 0.30, 0.25, 0.52 and 0.19 per unit of γ in the four cases
(computed, M3), so each 1 % of coupling enclosure beyond the headroom asks 0.2–0.5 % more rate.
