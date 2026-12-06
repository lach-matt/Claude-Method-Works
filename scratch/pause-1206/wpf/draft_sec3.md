## 3. Selftests (`selftest.py`; `python3 selftest.py --dump SEED DOM --bnb SEED DOM`)

Each test has a reason and a negative control: a planted error that the test must reject, and does.

| test | what it checks | reason | negative control |
|---|---|---|---|
| T1 enclosure | at 3,000 random points inside random argument boxes, each formula's float value lies in its interval (ϖ₁, ϖ′, the four k₁, 𝔨_rec^r, the entry, 𝔞_o, 𝔞_i) | the upper ends are used as bounds; a missing outward step or a sign slip shows as a value outside | the upper end shrunk by 10⁻⁹ relative must be exceeded |
| T2 monotonicity | each formula is nondecreasing in each argument, one argument raised at a time | upper bounds compose only through nondecreasing formulas (§2.1) | k₁^p with −α must fail |
| T3 K_rec^r | the closed form (8486–8487) against an independent bisection of inf_υ K_♯^υ (8479) at 400 random (𝔥, \|T\|, λ_M); K_rec^r ≤ 𝔨_♯K_rec (8484) | the one non-monotone transcription | 3𝔨_tr⁴ → 2𝔨_tr⁴ must move it by more than 10⁻⁶ |
| T4 ℵ | α^ℵ ≤ α when a_C^ℵ ≤ Σ_(\|J\|=\|C\|)‖𝔄_CJ‖ (11897–11898); α^ℵ with a_C^ℵ = \|C\|ℳ^ℵ equals `alpha_aleph_M` (11901) | the ℵ form must never exceed the plain one it replaces | the exponent (\|C\|+1−\|J\|)/2 planted as (\|C\|−\|J\|)/2 must break α^ℵ ≤ α |
| T5 special values | 𝔨_♯(0) = √5; 𝔨_tr(0) = 1; 𝔩_D^Π = 0 at 𝔵^ψ = 𝔰₁ = 0; 𝔩_D^Θ = K at 𝔵^ψ = 0; 𝔨_rec with C_S^h = 0 is C₁^u + 𝔷₁^uμ^(1/2)C₁^r; ϖ′ at one point; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ (6399) | closed values catch coefficient slips that ratios near 1 hide | ϖ′ with 35 for 36; 𝔣₂^o with 2 for √2 |
| T6 transcription against the evaluator | each mutant of a transcribed formula must move the node ratio against the evaluator's own array off 1 by more than ten times the tolerance the true transcription meets | the planted-transcription-error control the brief asks for | ten mutants, below |
| T7 stopping rules | `bnbw.py`'s U at a stop by levels (0 and 2), by a cell cap, by a CPU budget of 0 s and by a loose tolerance is at least L*, the best lower bound of a run to 10⁻⁴, and at least that run's U | the brief asks for an upper bound under every stopping rule | φ at the cell's lowest corner in place of its supremum must give U < L* |

T6's ten mutants:
1. ϖ′ with 35 for 36;
2. K_rec^r with 2𝔨_tr⁴ for 3𝔨_tr⁴;
3. k₁^p without (1 − 𝔰₁)⁻¹;
4. 𝔩_J^Θ with (42n)^(1/2) for (43n)^(1/2);
5. 𝔨_rec with μ for μ^(1/2) on 𝔷₁;
6. the entry with 𝔵_q² for 𝔵_q;
7. a_C^ℵ with al/√6 for al/√7;
8. the family with r^(1/2) for (r/2)^(1/2);
9. the C₁ bracket with max(𝔟_o, 𝔟_Π) for min;
10. 𝔞_o with 𝔣₁ for 𝔣₀.
