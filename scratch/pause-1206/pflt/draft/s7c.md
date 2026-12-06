
**What the slack costs (computed, rule rows against C7, or C7r in (2, ·)).**

| case | Δf at 1.02 | Δf at 1.08 | where it comes from |
|---|---|---|---|
| (1, D_A) | −0.00860 | −0.03342 | exactly log₁₀ of the per-cell factor: the closing sets f, and its ε scales inversely with the face integrals; K₃ at 1.08 L costs f nothing at fixed row |
| (2, D_A) | −0.00860 | −0.03342 | the same |
| (1, D*) | −0.01028 | −0.03510 | log₁₀ of the factor, plus 0.0017 from K₃ (𝔰₁ sits at its cap, so K₃ barely enters) |
| (2, D*) | −0.04202 | −0.06684 | log₁₀ of the factor, plus log₁₀ 1.08 = 0.0334 from K₃ (𝔰₁ set by x, f following 𝔰₁ ∝ 1/K₃) |

So at the slack's far end the f pins fall by a further 0.03–0.07 decades, and ϱ_t at the rule row moves by at most
0.05 (incidental). Rounded down, the slack moves the f pins by 0.01–0.05: (1, D_A) −21.13 → −21.14 to −21.16;
(2, D_A) −19.98 → −19.98 to −20.01; (1, D*) −28.31 → −28.32 to −28.35; (2, D*) −24.98 → −25.03 to −25.05.

**The front: what a hundredth of f buys in ϱ_t (computed, C7p; largest ϱ/10 among rows with f/10 at least the pin).**

| case | f at the rule row's floor | −0.01 | −0.05 | −0.10 | further |
|---|---|---|---|---|---|
| (1, D_A) | −21.13: −20.37 | −21.14: −20.37 | −21.18: −19.44 | −21.23: −19.21 | −21.63: −19.00; ϱ saturates near −18.8 |
| (2, D_A) | −19.98: −19.41 | −19.99: −18.99 | −20.03: −18.37 | −20.08: −18.09 | −20.48: −18.03; saturates near −17.9 |
| (1, D*) | −28.31: −28.04 | −28.32: −27.68 | −28.36: −27.33 | −28.41: −27.04 | −28.81: −25.55; −29.31: −25.03 |
| (2, D*) | −25.13: −25.01 | −25.14: −25.00 | −25.18: −24.49 | −25.23: −24.19 | −25.63: −23.01; −26.13: −22.21 |

The lever is mostly the split of the closing's budget between f and ϱ, from 0.99 down to 0.8–0.9, and then θ and x.
The rule's max-min row stops where f and ϱ meet. Past the point where f binds, a few hundredths of f buy tenths or whole
decades of ϱ_t. §8 shows that in (1, D_A) the production has about seven decades of room on f, and on ϱ 0.6 to 2.5, depending on the row pinned.

**Provisional targets against the present pins (rule row, rounded down; same-floor row in brackets where it differs;
computed).**

| case | present pins f / ϱ_t | all four changes (C7; C7r in (2, ·)) | Δ f / Δ ϱ_t | slack range, f / ϱ_t | seed 1, chart g |
|---|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | −21.13 / −21.09 (−21.13 / −20.37) | −0.51 / −0.62 (+0.10) | −21.14 to −21.16 / −21.06 to −21.09 (−20.35 to −20.56) | −20.87 / −20.52; slack −20.88 to −20.91 / −20.56 to −20.58 (−20.37 at 1.08) |
| (2, D_A) | −19.53 / −19.41 | C7 −19.98 / −19.41; C7r −19.98 / −19.98 (−19.98 / −18.88) | −0.45 / 0.00 (C7r +0.53) | −19.98 to −20.01 / −19.95 to −19.98 (−18.93 at 1.08) | — |
| (1, D*) | −27.70 / −27.53 | −28.31 / −28.05 (−28.31 / −28.04) | −0.61 / −0.52 | −28.32 to −28.35 / −28.11 to −28.13 | −27.96 / −27.69; slack −27.97 to −28.00 / −27.82 to −27.84 |
| (2, D*) | −24.70 / −24.66 | C7 −25.13 / −25.01; C7r −24.98 / −25.00 | C7r −0.28 / −0.34 | −25.03 to −25.05 / −25.01 to −25.03 | — |

**Every present f pin falls, by 0.28–0.61 decades (computed).**
- Against XSC, C7's f falls by 0.505, 0.446, 0.612 and 0.434. Of that, 𝒢^Φ alone is 0.508, 0.428, 0.617 and 0.473 (§4).
- The rest (K₃, the slabs, the finer grid and the rule's re-choice) moves f by −0.018 to +0.039.
  - In D_A that rest is §5's (d) almost exactly: +0.005 and −0.018, plus §2's −0.002 in (1, D_A).
  - In D\* the slabs move nothing (§5). The rest, +0.005 and +0.039, is the rule re-choosing its row under 𝒢^Φ. In
    (1, D\*) it moves to θ 0.8125. In (2, D\*) it takes the cap level x = 0.467444 that §6's grid added, which XF1 did
    not take without 𝒢^Φ.
- The slack takes a further 0.009–0.067.
- In (2, D*), replacing K₃ by L gives back 0.148.

ϱ_t falls by up to 0.62 at the rule row. The same-floor rows recover all of it in (1, D_A) and more in (2, D_A) with
C7r. In every case the front offers far more ϱ_t for a little f.
