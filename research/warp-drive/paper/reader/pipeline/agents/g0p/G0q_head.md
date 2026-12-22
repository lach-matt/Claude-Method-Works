# G0q: the fourteenth sharpening (P-GRD14, the threshold Y_c and the factor 𝔤₁) on top of P-GRD13, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0p/` and ran
under `nice -n 19`, at most two at a time. I read nothing under method/, drive/, extracted/ or recovered/. G0p
(`G0p.md`) is the baseline throughout.

**What I evaluated.** P-GRD14 (sec:tl5-hfc, lem:tl5-hfc-cont, lem:tl5-hfc-h, def:tl5-hfc-constants, thm:tl5-hfc), from
the chapter at 203efd5e (`ch87_203efd5e.md`), applied on top of the P-GRD13 code of G0p.

**Implemented:**
- **Lever 1, the threshold Y_c** (lem:tl5-hfc-cont, eq:tl5-hfc-constants).
  - 𝔰_\*'s term with A carries Y_c = 2A_c/(1 + (1 − 4A_cB_c)^½) in place of 2A_c.
  - The code closes with 4AB ≤ 0.1 (margin 10), so at every admissible point Y_c ≤ 2A_c/(1 + 0.9^½). I use that bound,
    which raises 𝔰_\*'s ε-threshold by log₁₀(1 + 0.9^½) = 0.290 everywhere. The exact factor gives at most 0.011 more
    (log₁₀ 2 = 0.301 as 4AB → 0), so this is conservative.
- **Lever 2, the factor 𝔤₁** (lem:tl5-hfc-h, def:tl5-hfc-constants).
  - 𝔤₁ C_S and 𝔤₁ C_(0,0) replace 2C_S and 2C_(0,0) at every site where the factor is that of |H| ≤ 2|h|: the entries
    of C_P^v and C_(P,0)^v, of C_∞^(m), C_(∞,0)^(m) and their forms with μ and ν, and of 𝔎 and 𝔎₀. From these it passes
    into 𝔎^D, S_F, 𝔯 and 𝔰_\*. That is 16 sites with C_S and 7 with C_(0,0), the diagnostics among them.
  - 𝔤₁ = 1 + 2𝔰_♭ is taken at the largest 𝔰_♭ of the grid (1.02 at level 4, 1.0002 at level 6), conservative. At the
    level-4 optima 𝔰_♭ = 10⁻⁴, where the exact 𝔤₁ would be lower by 0.009 decades.
  - Unchanged, as rem:tl5-hfc-what states: the recovery constants (C_S inside 𝔨_rec^p keeps its own constant), the
    factor 2 of 2𝒥_g, the counts and the weights 𝔲.

**Check** (computed): with both levers off (`G0Q_Y=0 G0Q_G1=0`) the code reproduces G0p, 10^−22.01 at seed 1 D_A,
μ = 10⁻⁵.

**Labels:**
- **computed**: floating point, mine;
- **deduced**: an argument or bookkeeping given here;
- **record**: G0p or P-GRD14, cited.

---
