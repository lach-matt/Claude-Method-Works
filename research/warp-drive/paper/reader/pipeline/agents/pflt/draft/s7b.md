
**The provisional targets (computed).** Each figure is unrounded, then [rounded down to two decimals: f / ϱ_t].

| case | present pins f / ϱ_t | C7, rule row | C7, same-floor row | C7, next-floor row |
|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | −21.12201 / −21.08148 **[−21.13 / −21.09]** (θ 0.75, x 0.25) | −21.12633 / −20.36570 **[−21.13 / −20.37]** (θ 0.625, x 0.45) | as same-floor |
| (2, D_A) | −19.53 / −19.41 | −19.97478 / −19.40240 **[−19.98 / −19.41]** (θ 0.75, x 0.24) | = rule row | −19.98048 / −18.98911 [−19.99 / −18.99] (θ 0.6875) |
| (1, D*) | −27.70 / −27.53 | −28.30874 / −28.04449 **[−28.31 / −28.05]** (θ 0.8125, s_b 10⁻³, x 0.5) | −28.30874 / −28.03585 **[−28.31 / −28.04]** (s_b 3·10⁻⁴) | −28.31909 / −27.67421 [−28.32 / −27.68] (θ 0.75, x 0.75) |
| (2, D*) | −24.70 / −24.66 | −25.12709 / −25.00637 **[−25.13 / −25.01]** (θ 0.875, x 0.467444) | = rule row | −25.13370 / −24.99998 [−25.14 / −25.00]; at −25.15: −24.78351 [−24.79] (θ 0.8125, the pins' θ) |

**Seed 1 in the global chart g (computed: C7g runs; the same rows from C7p's front shifted by Δ log₁₀ 𝒞_f).**
In every row f = log split + log ε − log 𝒞_f with one 𝒞_f per μ. Changing the chart therefore shifts every row's f by
the same 0.25400 (1, D_A) or 0.35881 (1, D*), and the C7p front shifted so reproduces both C7g rule rows exactly.

| case | C7g rule row | same-floor | next-floor |
|---|---|---|---|
| (1, D_A) | −20.86867 / −20.51581 **[−20.87 / −20.52]** (θ 0.6875, x 0.28) | = rule row | −20.87233 / −20.36570 [−20.88 / −20.37] |
| (1, D*) | −27.95840 / −27.68036 **[−27.96 / −27.69]** (θ 0.75, x 0.753451 = xcap) | = rule row | −27.96578 / −27.65684 [−27.97 / −27.66] |

**(2, ·) with K₃ replaced by L (computed: C7r).** In (2, ·) a proof would use the cover's bound, not the growth
model's float. With K₃ = L in place of the evaluator's ×1.45 / ×1.88 larger value:

| case | C7r rule row | same-floor | against C7 |
|---|---|---|---|
| (2, D_A) | −19.97038 / −19.97078 [−19.98 / −19.98] (θ 0.8125, x 0.12; ϱ binds) | −19.97514 / −18.87902 **[−19.98 / −18.88]** (θ 0.6875) | f unchanged at two decimals (the closing sets it); same-floor ϱ_t +0.53 |
| (2, D*) | −24.97935 / −24.99153 **[−24.98 / −25.00]** (θ 0.875, s_b 3·10⁻⁴, split 0.8, x 0.75) | = rule row | f +0.15, ϱ_t +0.01 |

**The slack (computed: K₃ = 1.08 L, per-cell factor 1.02 and 1.08).** In (2, ·) the baseline is C7r.

| case | C7 or C7r [rule; same-floor] | slack 1.02 [rule; same-floor] | slack 1.08 [rule; same-floor] |
|---|---|---|---|
| (1, D_A) | [−21.13 / −21.09; −21.13 / −20.37] | −21.13061 / −21.05666 [−21.14 / −21.06; −21.14 / −20.35] | −21.15544 / −21.08148 [−21.16 / −21.09; −21.16 / −20.56] |
| (1, D_A), chart g | [−20.87 / −20.52; −20.87 / −20.52] | [−20.88 / −20.56; −20.88 / −20.54] | [−20.91 / −20.58; −20.91 / −20.37] |
| (2, D_A) | [−19.98 / −19.98; −19.98 / −18.88] | −19.97898 / −19.94596 [−19.98 / −19.95; same] | −20.00381 / −19.97078 [−20.01 / −19.98; −20.01 / −18.93] |
| (1, D*) | [−28.31 / −28.05; −28.31 / −28.04] | −28.31902 / −28.10053 [−28.32 / −28.11; −28.32 / −28.10] | −28.34384 / −28.12535 [−28.35 / −28.13; −28.35 / −28.12] |
| (1, D*), chart g | [−27.96 / −27.69; same] | [−27.97 / −27.82; same] | [−28.00 / −27.84; −28.00 / −27.83] |
| (2, D*) | [−24.98 / −25.00; same] | −25.02137 / −25.00013 [−25.03 / −25.01; same] | −25.04619 / −25.02496 [−25.05 / −25.03; same] |
