### 4.7 W's normalisation (F6), and WPF's W at (1, D_A)

The evaluator multiplies W by qm_ = max(q₂, q₃), YQ's factor for the row's 𝔶-scale (levelM_dz.py 808–813, 830–835,
2557), and S_F by the same factor (2542). Its LSUP (2265) is formed before the loop over the 𝔶-scale s_ (2539). On every
rule row the records carry s_ = 1, where log₁₀ qm_ is −1.389 in (1, D_A), −1.520 in (2, D*), −1.639 in (1, D*) and
−1.270 in (2, D_A) (record field 26, read). WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552)
reproduced LSUP's node maximum exactly, read qm_ as "the ν⁻² terms of 6314" and left it out of W. Its revision of
2026-12-11 (958e18bf, lines 29–30, 64–65, 138–140, 557–559 and §4.1a at 599–610) withdraws that reading: qm_ is the leaf
factor C_(E,0)(𝔶)/C_(E,0)(1,1) and part of W, and PORT-B's face constants carry C_(E,0)(𝔶) themselves. That is the
normalisation in which H reproduces the records. The first table measures what the interim reading would have done.

`wnorm.py` reruns H on the records' rows (c_r = 1) with W divided by qm_ and S_F, S_M as recorded. Each variant is run
at the rows' own splits and again with every row swept over the fifteen splits; the two agree in every case. Computed,
every input FLOAT. The evaluator's per-θ optimum over s_b, ϑ₂, r and 𝔵 is not redone, so a pin here is the best of the
records' rows, not a re-optimised pin.

| case | ε̄ set by at the rule row; log₁₀(ε_cl/ε_*) (field 12) | pins ϱ_t / f as recorded (rule row) | with W/qm_ (rule row) | change of f's pin |
|---|---|---|---|---|
| (1, D_A) | closing; −0.011 | −20.47 / −20.62 (θ 0.6875) | −21.61 / −21.96 (θ 0.625) | −1.34 |
| (2, D*) | ε_*; +1.000 | −24.70 / −24.70 (θ 0.875); printed row −24.66 / −24.70 | −26.22 / −26.22 (θ 0.875); admissible rule −26.18 / −26.22 (θ 0.8125) | −1.52 |
| (1, D*) | ε_*; +0.716 | −27.53 / −27.70 (θ 0.75) | −29.17 / −29.34 (θ 0.75) | −1.64 |
| (2, D_A) | closing; −0.009 | −19.41 / −19.53 (θ 0.75) | −20.31 / −20.78 (θ 0.6875) | −1.25 |

So ε_* binds in D*, and in D_A the closing binds by 0.009 to 0.011 decades only. A change of W's normalisation by qm_
moves every f pin by 1.25 to 1.64 decades, many times the gaps ϱ − f the appendix prints (0.039 to 0.169 decades,
P-APPC2 1364–1365). With WPF's revision W carries C_(E,0)(𝔶), as the evaluator's does; H still needs S_F and S_M
formed with the same 𝔶 (the evaluator's carry qm_, 2542), which is for WP-G to state when it delivers them.

**What WPF's W does to the (1, D_A) margins.** WPF measured W at the (1, D_A) rule row's leaf (𝔰₁ = 1.16365·10⁻⁴, the
record's θ = 0.6875 row; WPF.md 582, 646): in the record's normalisation, log₁₀ W is 11.297089 in the record,
[11.346979, 11.347022] for the text's W on stub letters (+0.0499), and 11.928498 with PORT-B's proved letter-free parts
in place of the stub (+0.6314; an upper bound, letters still stub; WPF.md 610–616). `wnorm.py` reruns that row alone
with W raised by each, the evaluator's other inputs kept, and asks H whether the printed pins (−20.47, −20.62) are
still met (`provisional`). Computed, every input FLOAT:

| W at the (1, D_A) rule row | ε̄ set by | pins ϱ_t / f | printed pins met | slack in ϱ_t, f (decades) | A1 at the targets |
|---|---|---|---|---|---|
| the record's | closing | −20.47 / −20.62 | yes | +0.0022, +0.0025 | all seven hold |
| × 10^0.0499 (text W, stub letters) | ε_* | −20.51 / −20.66 | no | −0.0366, −0.0363 | all seven hold |
| × 10^0.6314 (text W, proved letter-free parts) | ε_* | −21.09 / −21.24 | no | −0.6181, −0.6178 | all seven hold |

The best split stays 0.99 in both. Since the closing binds by only 0.011 decades in D_A, almost all of a rise in W
passes into the targets: 0.6314 decades of W cost 0.618 decades of each target. The printed (1, D_A) pins are therefore
not met by the text's W even on stub letters, by 0.036 decades, and with the proved letter-free parts by 0.618 decades
(FLOAT: every other input is the evaluator's, and the letters are the stub's). This is a re-pin, not a failure: the
targets fall and A1 still holds at them, and SCOPE-R D1 leaves the choice between re-pinning and holding provisional
pins to the coordinator. On the rule row alone; other rows need W measured at their own leaves, and the row the rule
picks may change (with the +0.0499 applied to every row as if uniform, the rule moves to θ = 0.625 and the pins become
−20.27 / −20.63).
