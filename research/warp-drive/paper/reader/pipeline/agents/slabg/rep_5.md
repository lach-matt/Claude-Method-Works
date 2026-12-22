## 5. Costs and slack

All times are wall-clock on one thread at nice 19. The four cores carried a production run, a reference solve and other
builders throughout (load average about 7), so a job got roughly half a core. On an idle core the times would be about
half these.

### 5.1 Cost per case (equal-mass slabs, mix 0.2)

<<COST>>

"Cells made in the step" counts the base cells and every child the step's branch and bound created. Each step starts from
fresh base cells, so the K = 800 S_F step, which runs no S_M, makes fewer than the K = 200 step. The case total runs to the
last step that finished; the S_M step at K = 800 is not run (`SMKMAX = 200`).

- **S_F is cheap.** K = 200 takes 9 to 30 s a case and K = 800 takes 40 to 91 s, with 24,000 to 58,000 cells.
- **S_M is the cost.** It takes 206 to 297 s at K = 50 and 838 to 1,218 s at K = 200, with 140,000 to 178,000 cells and
  366,000 to 512,000 refinements. Three things drive it, and each was a choice for a smaller bound:
  - 26 brackets are refined in every slab: the 17 plain brackets and the 9 decomposed ones that give every option a
    refined bound (§2.5).
  - The chosen options' own brackets are refined after them.
  - Since the leaf fix every cell bound is formed on 15 x nodes, not once.

  §5.3 measures what the decomposition buys.
- **The grid's own cells are never the limit.** D_A has 846 base cells and D* 1,485; the refinement makes 30 to 200 times
  as many.
- **The quadratures T** take 25 to 40 s a case, and the refined ones of §4.6, at two resolutions, about a minute.
  They are not part of the machinery.

### 5.2 Slack against K

The slab slack B(K) − Ttau, in decades (column (iv) of §4.3), over all four cases:

| leaf | K = 50 | K = 200 | K = 800 |
|---|---|---|---|
| S_F, Σ₁ part | +0.011 to +0.030 | +0.004 to +0.008 | +0.0023 to +0.0051 |
| S_F, Σ₂ part | +0.014 to +0.050 | +0.004 to +0.015 | +0.0017 to +0.0049 |
| S_M, 𝔠^Mq₁ part | +0.016 to +0.036 | +0.008 to +0.015 | not run |
| S_M, 𝔠^Mq₂ part | +0.017 to +0.035 | +0.009 to +0.015 | not run |

The slack is nonnegative on every leaf at every K in every case, and falls with K. From K = 50 to 200 it falls by a
factor of 1.9 to 3.7, and from 200 to 800 (S_F) by 1.4 to 3.1. It flattens near 0.002 to 0.005 decades. At K = 800 a slab
of τ₁ in D_A is about 0.01 wide, and a cell at depth 6 is 0.005 wide in u: the cells that straddle a slab end can no longer
be cut finer than the slab, and rtol = 10⁻³ (0.0004 decades) also sets a floor. Going lower would need dmax raised with K.

In D_A the first runs with **uniform** slabs and the first version of the code are kept for comparison:

<<SLACK>>

### 5.3 What moved the slack

The four changes made during validation, measured at (1, D_A), K = 50, against the same Ttau:

| code | slabs | S_F Σ₁ | S_F Σ₂ | S_M 𝔠^Mq₁ | S_M 𝔠^Mq₂ | S_M time | source |
|---|---|---|---|---|---|---|---|
| first version: whole-leaf reading, selection on base-cell bounds | uniform | +0.053 | +0.020 | +0.161 | +0.201 | 80 s | `*_val.json` |
| first version | equal-mass | +0.011 | — | +0.042 | +0.088 | — | `diag_w.py`, NOTES 11:06 |
| + decomposed selection | equal-mass | — | — | +0.043 | +0.067 | 171 s | `diag_fac3_s1A.log`, against its own sampled T |
| + leaf per x node (current) | uniform | +0.053 | +0.020 | +0.154 | +0.151 | 334 s | `diag_smu.py` |
| current without the decomposed selection | equal-mass | (unchanged) | (unchanged) | +0.035 | +0.058 | 136 s | `diag_smu.py` |
| **current** | **equal-mass** | **+0.011** | **+0.014** | **+0.036** | **+0.035** | **297 s** | the validation |

Four things moved the slack.

- **The slab placement is the largest lever.** Uniform to equal-mass slabs takes S_M from 0.154 and 0.151 to 0.036 and
  0.035, and S_F's Σ₁ from 0.053 to 0.011, at the same K. The weight e^(Φ_o/2) rises by about two decades over the last
  unit of τ₁ in D_A, and by far more in D*, so equal widths spend most slabs where the integral is negligible. In D* the
  uniform Σ₁ slack is 0.24 at K = 50 and still 0.19 at K = 200 (below).
- **The leaf reading** matters for brackets of several point functions only, so it leaves S_F unchanged. On S_M it took
  the 𝔠^Mq₂ part from 0.067 to 0.035 with equal-mass slabs, and from 0.201 to 0.151 with uniform ones. The 𝔠^Mq₁ part
  moved by 0.007 in both.
- **The decomposed selection** (§2.5) is worth 0.023 on the 𝔠^Mq₂ part (0.058 against 0.035) and nothing on the 𝔠^Mq₁
  part (0.035 against 0.036). It costs 2.2 times the S_M time. Only the part with 𝔜₂ gains, so decomposing only 𝔜₂'s
  four brackets is the cheaper variant to try; it was not measured.
- **The weight factoring** (§2.3) came before all of these: with the whole weight in the bracket, S_F at K = 50 stood 0.19
  decades above the record.

**Where to put the slabs: S_F's slack against the mix**, K = 50 and 200 (`diag_mix.py`, current code; mix 0 is pure
e^(Φ/2) mass, mix 1 is uniform):

| case | face | K | mix 0 | mix 0.2 | mix 0.5 | uniform |
|---|---|---|---|---|---|---|
| (1, D_A) | Σ₁ | 50 / 200 | +0.011 / +0.004 | +0.011 / +0.004 | +0.015 / +0.005 | +0.053 / +0.013 |
| | Σ₂ | 50 / 200 | +0.017 / +0.006 | +0.014 / +0.004 | +0.014 / +0.004 | +0.020 / +0.006 |
| (2, D_A) | Σ₁ | 50 / 200 | +0.018 / +0.007 | +0.019 / +0.007 | +0.024 / +0.009 | +0.072 / +0.019 |
| | Σ₂ | 50 / 200 | +0.062 / +0.022 | +0.045 / +0.014 | +0.039 / +0.012 | +0.038 / +0.011 |
| (1, D*) | Σ₁ | 50 / 200 | +0.016 / +0.005 | +0.021 / +0.006 | +0.029 / +0.008 | +0.241 / +0.189 |
| | Σ₂ | 50 / 200 | +0.024 / +0.007 | +0.021 / +0.006 | +0.022 / +0.006 | +0.033 / +0.009 |
| (2, D*) | Σ₁ | 50 / 200 | +0.026 / +0.007 | +0.030 / +0.008 | +0.045 / +0.012 | +0.249 / +0.143 |
| | Σ₂ | 50 / 200 | +0.074 / +0.026 | +0.050 / +0.015 | +0.040 / +0.012 | +0.041 / +0.012 |

On Σ₁ the weight is the right density: mix 0 or 0.2 is best everywhere, and uniform slabs are unusable in D*. On Σ₂ it
is not, because Σ₂'s bracket still carries e^(Φ_o(τ₁)/2) along the face (§2.3), which e^(Φ_i/2)-mass does not see. There
mix 0.5 is the best or within 0.001 of it in every case. **Mix 0.2 on Σ₁ and 0.5 on Σ₂ would have been the better choice** for
the validation, which used 0.2 on both. At K = 200 it would lower the worst Σ₂ slack from 0.015 to 0.012. A density
built from the bracket's own slab maxima, from a first pass at small K, is the natural next step and was not tried.

### 5.4 The slab and cell counts that keep the slack small

The slack has to be read against the differences the validation is about: (iii), +0.07 to +0.09 in D_A and up to +0.73
in D*, and the margins of the closing inequality, which are not known here.
- **S_F:** K = 200 equal-mass slabs keep the slack at or below 0.015 decades (Σ₂) and 0.008 (Σ₁) in every case, in at
  most 30 s. K = 800 keeps it at or below 0.005, in at most 91 s and 60,000 cells. Σ₂ is where the slab
  placement can still gain (§5.3).
- **S_M:** K = 200 keeps it at or below 0.015 decades in every case, in 14 to 20 minutes and 140,000 to 180,000 cells.
  K = 50 gives at most 0.036 in 3.5 to 5 minutes.
- **The parameters:** dmax = 6, rtol = 10⁻³, 400 refinements per slab and bracket, patience 12. A slack below about 0.002
  needs dmax raised with K.
