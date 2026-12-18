# G0w: the twenty-second sharpening (P-GRD22, the nonlinear terms of the recovery at the orders of their factors) on top of P-GRD20, at both levels

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0w/` and ran
under `nice -n 19`, at most two at a time.
- Each queue ran under its own scheduler, which I started myself when the previous queue had started its last job; every
  scheduler ran under about 70 minutes, and every wait of mine was a short foreground or background loop on a file (none
  past 30 minutes). Every job wrote its record at its end (`levelV_*.json`, one line in `runs.done`).
- I touched no process except my own, and killed only one of my own schedulers, by its exact PID (§G0w.6). The
  reference solver under `bsolv/` (PID 15912, nice 5) and its test runs ran beside mine throughout and were not touched.
  I edited no script while a job that reads it was running (new settings went through the queue lines' environment,
  never through an edit of the runner).

I read nothing under method/, drive/, extracted/ or recovered/. G0v (`g0v/G0v.md`, also notes/reports/G0v.md) is the
baseline throughout; `g0v/`, `p21n/` and `p22n/` are left as they were (I read their records and rebuilt their programs
in `g0w/`).

**What I evaluated.** P-GRD22: sec:tl5-hfpsi, Section 57.36 of chapter 87, merged at 7400a468 (branch
ccr-af9edcf6-9a60sz, 87:9166–9468), from the reader's fixed copy `g0w/P-GRD22_38d2b36d.md` (md5 d2a98741) with its
Placement and Comparison, and `g0w/ch87_7400a468.md` (md5 77b847b8); with them the writer's report
notes/reports/P-GRD22.md and the reader's review notes/reviews/R-P-GRD22.md (CONFIRMED WITH THE FIXED COPY; its n6–n8
are taken up in §G0w.5). The baseline is P-GRD20 as G0v measured it (thm:tl5-hfj4, thm:tl5-hfj: one family of forms per
face for each order of step, L per face, the face density, 𝔫 per point by the rule w = ½, G0u's weights). P-GRD21
(sec:tl5-hfchi) is held unmerged and is off in every run.

**The program.** `levelG.py`, built by `mkG.py` from `levelZ_rebuilt.py`, which is the writer's program rebuilt in
`g0w/`:
- `levelY.py` is a copy of `p21n/levelY.py`, and `mkYr.py` (the writer of P-GRD21's `p21n/mkY.py`, pointed at
  `g0v/levelX.py`) rebuilds it byte for byte from G0v's program (md5 65aceca8; checked by cmp, computed);
- `mkZr.py` is `p22n/mkZ.py` reading `g0w/levelY.py`; it writes `levelZ_rebuilt.py`, equal to `p22n/levelZ.py` byte for
  byte (md5 88ef4c34; cmp, computed);
- `mkG.py` then applies my patches (written atomically, ast-checked). The reader read the writer's patch (R-P-GRD22 §6)
  and I found it sound: its two switches are kept as they are.

**P-GRD21 is off in every run.** Its switches default to off (`P21S`, `P21X`, `P21PT`, `P21DIAG` unset, `P21NL` = 1, and
`P21LGPT` acts only with `P21S` or `P21X`), and no run sets any of them: the runner `runG.sh` names none, and no record
holds P-GRD21's leaf factor (`p21f`) or point values (`p21pt`). Its diagnostics (`p21`) are written in every record, as
in the writer's runs, and change no constant (the checks below).

**The two changes, as the writer's switches** (off by default; with both off the program is G0v's):
- **The numerators (lem:tl5-hfpsi-count, lem:tl5-hfpsi-nl; `P22NL=1`).** The numerators x of the nonlinear parts of 𝔩_D,
  𝔩_J (every form the program makes of them, the one word, the families 𝔚_b, C₁^(υ,j)(ΓB), the forms with index r) and of
  [𝔩(𝔙₂)]_t at level four are multiplied by R(μ) := max over the 𝔰_♭ and θ of the grid of sup k₃^ψ / sup k₃, k₃ the
  constant of the run's absorption (k₃^♮(μ) at level six, option (b); k₃^♮(ν), ν = μ^θ, at level four), with 𝔠^ψ_n =
  μ^½𝔠^♮_n(μ) + (1 − μ^½)𝔠^(H)_n(μ) formed from the program's Λ_k as its 𝔠^♮ is. As x ≥ 𝔵^z, x R(μ) ≥ 𝔵^ψ; the
  denominators keep x, the counts (43n)^½ are kept, and the part with ϱ is untouched.
- **The factor at a point (lem:tl5-hfpsi-point; `P22T3=1`).** x in the factor 1/(1 − x) in front of the entries of C_P,
  of 𝔰_\* and of their parts with ϱ and η₀ is multiplied by R(μ) at level six (option (b), θ = 1, the only option of the
  level-six runs) and by R_q(μ) := max over 𝔰_♭ and θ of k₃^ψ(ν)/k₃^♮(ν) at level four.
- `P22T2` (𝔵^ψ in the recovery's own absorption, 𝔨_A, λ_t) is a price, not a theorem, and is off in every run of the
  headline.

**𝔲₁ rebalanced.** G0u's rule 𝔲₁ := (Y′/X′)^½ is formed from 𝔩_D and 𝔩_J (`u1n`, through `lDJ`), and `lDJ` carries the
first change; so with `P22NL=1` 𝔲₁ is re-formed on the new 𝔩 in every run (deduced from the code; the records `u1n` move
with it). 𝔲₀ is G0u's rule on the zeroth-order brackets, with the cost L₀ (below).

**My switches** (all off by default; with all of them off `levelG.py` is `levelZ_rebuilt.py`):
- `G0W_XZ=1`: the containment check. With `P22NL=1 P22T3=1` on, R(μ) and R_q(μ) are set to 1 after they are formed and
  recorded: 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q.
- `G0W_L0G=L₀,…`: **the zeroth-order forms with L₀ per face** (lem:tl5-hfj-face (b): one family of forms per face for the
  zeroth-order steps, here λ = e^(L₀(v_p − v)/4) on the form of the face, with the weight e^(−L₀(v_p − v)) on 𝔳₀⁴ and the
  cost 4ℓ_γ = L₀ in 𝔲₀^a). For each L₀ of the grid the program forms the zeroth-order brackets with index a with the
  cost L₀ and searches G0u's three candidate forms with the weight of that L₀; per face and per (μ, t) one (form, L₀) of
  the 3 × 4 candidates is taken by the face maximum of max(𝔤₁ρC_S^(h,j), C_S^(f,j)), that is C_P^(0,j)'s, as G0v's one
  family takes its form, and C_S^(f,j), C_S^(h,j) and the terms on S_a (C_(0,0), formed with the family's form and L₀ on
  S_a) are then those of the chosen candidate. 𝔲₀ is **one** function on D̄ for all the faces, as lem:tl5-hfa-zero
  requires: G0u's rule at one L₀ (`G0V_L0`, 0.3 in the headline, which must belong to the grid), and the integrands at
  every other L₀ carry their own cost at that same 𝔲₀. The headline's grid is {0, 0.1, 0.3, 1}.
- Prices, not theorems: `G0W_SBF=1` (the threshold 𝔰₀ = 1/(2 sup k₃) without its cap 𝔰_♭) and `G0W_XCAP` (x = 𝔰₁^v
  (5/8)(1 − 𝔰₁^v)⁻¹ sup k₃ capped at a given value instead of 1/4, a configuration above the largest x of the grid being
  skipped; with the x grid extended by `G0L_XL`), the companions of `G0S_K3S` (the threshold 1/(2 sup k₃) with k₃
  scaled).

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0w/` (§G0w.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0v, P-GRD22, the writer's report or records (p22n/), or R-P-GRD22, cited.

**Checks** (computed).
- **With both P-GRD22 changes off and P-GRD21 off** (`chk`: G0v's headline settings, one family per face for each order
  of step, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, the face density, 𝔫 by the rule w = ½, on G0v's three-value μ
  grids) the program reproduces G0v's headline **exactly in all eight cases**:
  - level 6: −28.006 / −25.762 / −36.850 / −32.345;
  - level 4: −20.963 / −19.744 / −28.164 / −25.009;
  and not only the targets: every numeric leaf of the record that G0v's record also holds (6,185 at level 6, 5,991 at
  level 4: the rule keys, the leads of 𝔰_\*, the one family's records, C_S^f, C_S^h, the caps, 𝔫, 𝔲₀, 𝔲₁, …) equals
  G0v's `_vFKC_w5`, largest difference 0 (`cmpall.py`). The record adds only P-GRD21's diagnostics `p21` and P-GRD22's
  `p22`.
- **The containment** (`cz`: both changes switched on, `P22NL=1 P22T3=1`, with 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q, `G0W_XZ=1`)
  gives G0v's record again in every numeric leaf, all eight cases, difference 0: with 𝔵^z the new constants are exactly
  those with index j (the last claims of thm:tl5-hfpsi4 and thm:tl5-hfpsi).
- **The containment as inequalities** (`cmpineq.py`, the headline against `chk`): at every (μ, pair, x) of the records
  the three entries of 𝔰_\*'s θ-weighted supremum (C_P⁰, C₁, the entry) do not rise in any of the eight cases (576
  points each), with one exception, at level 6 seed 1 D\*: C₁ by +0.0008 decade at one point (and, with the zeroth-order
  forms constant, the entry by +0.00002), which is 𝔲₁ re-formed on the new 𝔩 (G0u's rule, which minimises the family's
  bracket, not the one word's): at the same 𝔲₁ the constants are nondecreasing in the numerators; the targets rise in
  every case.
- **The writer's program is reproduced**: `levelZ_rebuilt.py` = `p22n/levelZ.py` byte for byte, and my `Z3` (both
  changes, the zeroth-order forms constant) gives the writer's `_vZ3_w5` records (§G0w.5).

---
## G0w.0 The headline (computed)

Both changes, as the theorems allow (`H`): one family of forms per face for each order of step (first order: one (form,
L) per face and μ for every first-order constant, C_(1,ϱ)^j and the terms on S_a included, L per face from G0v's grid
{0, 0.3, 1, 2, 3, 5, 10, 30}; zeroth order: one (form, L₀) per face and (μ, t), **L₀ per face from {0, 0.1, 0.3, 1}**),
the face density, 𝔫 per point by G0v's rule w = ½, 𝔲₁ by G0u's rule re-formed on the new 𝔩, 𝔲₀ by G0u's rule at L₀ =
0.3; on G0v's three-value μ grids, the one at level 4 seed 2 D\* widened to 10⁻⁶ (every optimum is interior).

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD22 (thm:tl5-hfpsi), the zeroth-order forms on** | **10^−27.544** | **10^−25.312** | **10^−36.473** | **10^−31.904** |
| G0v (P-GRD20) | −28.006 | −25.762 | −36.850 | −32.345 |
| **gain** | **+0.462** | **+0.450** | **+0.376** | **+0.441** |
| the writer's figure, both changes, zeroth-order forms constant (record, `_vZ3_w5`; my `Z3` gives it in every leaf) | −27.694 (+0.312) | −25.491 (+0.271) | −36.473 (+0.376) | −31.904 (+0.441) |
| the writer's figure with L₀ = 0.3 on every face (record, `_vZz3_w5`) | −27.544 (+0.462) | −25.312 (+0.450) | – | – |
| of the gain, in the order Z, Z3, H: the numerators; the factors; the zeroth-order forms (§G0w.4) | +0.231; +0.081; +0.150 | +0.191; +0.080; +0.179 | +0.331; +0.045; 0.000 | +0.376; +0.065; 0.000 |
| what binds afterwards | 𝔰_\* (C_P⁰ leads the entry 𝔐^(2) by 0.025), closing 3.90 away | 𝔰_\* (C_P⁰ by 0.021), 3.11 | 𝔰_\* (the entry leads C_P⁰ by 0.043), 5.98 | 𝔰_\* (the entry by 0.046), 5.38 |
| 𝔰₁^v = min(𝔰₀/2, c_\*κ/2, 𝔰_θ): 𝔰_♭/2; 1/(4 sup k₃); 𝔰_θ | **1/(4 sup k₃)**: 5.0 × 10⁻⁵; **3.98 × 10⁻⁵**; 5.9 × 10⁻⁵ | **1/(4 sup k₃)**: 5.0 × 10⁻⁵; **1.73 × 10⁻⁵**; 1.97 × 10⁻⁵ | **𝔰_θ**: 5.0 × 10⁻⁵; 2.23 × 10⁻⁵; **1.36 × 10⁻⁵** | **𝔰_θ**: 5.0 × 10⁻⁵; 5.31 × 10⁻⁶; **4.53 × 10⁻⁶** |
| f / ϱ | −27.54 / −24.50 | −25.31 / −23.18 | −36.47 / −29.96 | −31.90 / −27.37 |
| optimum: μ; x (𝔵^z); ϑ₁; ϑ₂; 𝔰_♭ (G0v's in all four) | 10⁻⁵; 0.17 (0.156); 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17 (0.156); 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10 (0.095); 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14 (0.133); 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| R(μ) = 𝔵^ψ/𝔵^z at the optimum (μ^½) | 0.0032 (0.0032) | 0.0058 (0.0055) | 0.0011 (0.0010) | 0.0020 (0.0017) |
| log₁₀ S_F (G0v) | 17.13 (17.59) | 15.70 (16.16) | 23.44 (23.80) | 19.53 (19.97) |
| **level 4, P-GRD22 (thm:tl5-hfpsi4), the zeroth-order forms on** | **10^−20.749** | **10^−19.566** | **10^−27.812** | **10^−24.632** |
| G0v (P-GRD20) | −20.963 | −19.744 | −28.164 | −25.009 |
| **gain** | **+0.214** | **+0.179** | **+0.351** | **+0.377** |
| the writer's figure, both changes, zeroth-order forms constant (record, `_vZ3_w5`; my `Z3` gives it in every leaf) | −20.897 (+0.066) | −19.597 (+0.148) | −27.812 (+0.351) | −24.632 (+0.376) |
| of the gain, in the order Z, Z3, H: the numerators; the factors; the zeroth-order forms (§G0w.4) | +0.037; +0.029; +0.148 | +0.112; +0.036; +0.031 | +0.288; +0.063; 0.000 | +0.314; +0.062; +0.001 |
| what binds afterwards | 𝔰_\* (C_P⁰ leads 𝔨_rec by 0.062), closing 0.10 away | **the closing** (𝔰_\* 0.12 away; C_P⁰ leads 𝔨_rec by 0.055) | 𝔰_\* (𝔨_rec leads C_P⁰ by 0.021), closing 0.60 | 𝔰_\* (𝔨_rec by 0.037), closing 0.49 |
| 𝔰₁^v: 𝔰_♭/2; 1/(4 sup k₃); 𝔰_θ | **𝔰_♭/2**: **5.0 × 10⁻⁵**; 1.15 × 10⁻⁴; 5.9 × 10⁻⁵ | **1/(4 sup k₃)**: 5.0 × 10⁻⁵; **1.85 × 10⁻⁵**; 1.97 × 10⁻⁵ | **1/(4 sup k₃)**: 5.0 × 10⁻⁵; **4.46 × 10⁻⁵**; 4.53 × 10⁻⁵ | **𝔰_θ**: 5.0 × 10⁻³; 1.57 × 10⁻⁵; **1.36 × 10⁻⁵** |
| f / ϱ | −20.75 / −20.67 | −19.57 / −19.46 | −27.81 / −27.39 | −24.63 / −24.34 |
| optimum: μ; x (𝔵^z); ϑ₁; ϑ₂; 𝔰_♭; θ; split | 10⁻⁵; 0.07 (0.068); 0.0057; 0.03; 10⁻⁴; ¾; 0.99 | 3 × 10⁻⁵; 0.17 (0.156); 0.0019; 0.01; 10⁻⁴; 11/16; 0.999 | 10⁻⁶; 0.17 (0.156); 0.0044; 0.1; 10⁻⁴; ¾; 0.99 | 3 × 10⁻⁶; 0.14 (0.135); 0.0013; 0.03; 0.01; ⅞; 0.95 |
| (G0v: μ; x; 𝔰_♭; θ; split) | (10⁻⁵; 0.06; 10⁻⁴; 13/16; 0.95) | (3 × 10⁻⁵; 0.05; 10⁻⁴; ⅞; 0.95) | (10⁻⁶; 0.03; 0.01; ⅞; 0.95) | (10⁻⁵; 0.10; 10⁻⁴; 1; 0.7) |
| R(μ) (R_q(μ)); the ratio at the optimum's 𝔰_♭, θ | 0.0033 (0.058); 0.0021 | 0.0062 (0.077); 0.0010 | 0.0011 (0.034); 0.0005 | 0.0023 (0.044); 0.0010 |
| log₁₀ S_F (G0v) | 14.62 (14.85) | 13.57 (13.76) | 20.65 (20.90) | 17.83 (18.07) |

- **The gain is +0.376 to +0.462 at level 6 and +0.179 to +0.377 at level 4.** The writer's figures with the zeroth-order
  forms constant are reproduced to the last digit (my `Z3` equals the writer's records in every leaf); with the
  zeroth-order forms on, **D_A gains +0.150 / +0.179 more at level 6 (the writer's L₀ = 0.3 figure, +0.462 / +0.450) and
  +0.148 / +0.031 more at level 4**, and D\* gains 0.000 / 0.000 and 0.000 / +0.001, the entry leading C_P⁰ there.
- **L₀ per face gives what L₀ = 0.3 on every face gives**, to the digit, at both levels in D_A (`Z3z` at level 4, the
  writer's `_vZz3_w5` at level 6), and so does a finer grid {0, 0.05, 0.1, 0.2, 0.3, 0.5, 1} (`H_w5f`); 𝔲₀ by the rule at
  L₀ = 0.1 instead of 0.3 costs 0.003–0.005 (`H_w5u1`). The faces take L₀ = 0, 0.1 and 0.3 in about equal shares and L₀ =
  1 at no more than 3 %; that one L₀ = 0.3 does as well means that the faces which hold C_P⁰'s weighted supremum gain
  nothing from another L₀. **The zeroth-order forms are exhausted there:** with every zeroth-order face replaced by the
  leaf of p (`P20TIP`, an upper figure for any zeroth-order family, to the resolution of the form search) the target is
  only +0.007 (level 6) and +0.009 (level 4) higher at seed 1 D_A, and C_P⁰ still leads 𝔰_\*'s supremum by 0.018 /
  0.054.
- **At level 6 the optimum (μ, the pair, x, 𝔰₁^v, 𝔰_♭) is G0v's in all four cases**; the target moves with the entries
  one for one, 𝔰_\* < 𝔰₁^v binding with the closing 3–6 decades away. **At level 4 it moves in all four cases** (the
  table: in D_A θ and the split, and x with 𝔰₁^v at seed 2; in D\* the pair and 𝔰_♭ at seed 1, μ, 𝔰_♭, θ and the split
  at seed 2, where the μ grid widened to 10⁻⁶ finds μ = 3 × 10⁻⁶ interior), as the writer's runs found (R-P-GRD22 n6,
  §G0w.5).
- **The two changes add up** (§G0w.4): at level 6 the numerators give +0.191 to +0.376 and the factors +0.045 to +0.081
  on top (−log₁₀(1 − x), x the grid's level), and the zeroth-order forms then lower C_P⁰, which the numerators have made
  the ceiling in D_A. **𝔵^ψ/𝔵^z is 1.0–1.2 μ^½ at level 6**, so the nonlinear parts of the 𝔩 are 10⁻³ of what they were
  and the factors (1 − 𝔵^ψ)⁻¹ are 1 to within 10⁻³ (level 6) and 0.013 (level 4): what the changes can give, they give
  (§G0w.5).

## G0w.1 What binds afterwards (computed)

**Level 6.** 𝔰_\* binds in all four cases, through its term with A; the closing is 3.90 / 3.11 / 5.98 / 5.38 decades away
(G0v 3.89 / 3.10 / 6.00 / 5.38: S_F falls by 0.46 / 0.46 / 0.36 / 0.44, through the 𝔩 in 𝔎, 𝔎^D, but the closing is far).
ϱ is set by 𝔰_\*'s ϱ term, 2.1–6.5 decades above f (§G0w.2).

| 𝔰_\*'s θ-weighted supremum at the optimum (log₁₀ of the entries of C_(∞,μ)^(2)) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leader, by how much, over what** | **C_P⁰ by 0.025 over the entry 𝔐^(2)** | **C_P⁰ by 0.021 over 𝔐^(2)** | **𝔐^(2) by 0.043 over C_P⁰** | **𝔐^(2) by 0.046 over C_P⁰** |
| the third, C₁, below the second | 0.238 | 0.249 | 0.251 | 0.293 |
| (both changes, forms constant: the leader) | (C_P⁰ by 0.173 over 𝔐^(2)) | (C_P⁰ by 0.199) | (𝔐^(2) by 0.027) | (𝔐^(2) by 0.010) |
| (G0v: the leader) | (𝔐^(2) by 0.231 over C_P⁰) | (𝔐^(2) by 0.191) | (𝔐^(2) by 0.358) | (𝔐^(2) by 0.385) |
| the entries' own falls at G0v's point (μ, pair, x), before the factor: 𝔐^(2); C₁; C_P⁰ | −0.406; −0.362; −0.150 | −0.391; −0.348; −0.179 | −0.331; −0.241; −0.016 | −0.376; −0.306; −0.036 |

**Level 4.**

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **what binds** | **𝔰_\***, closing 0.10 away | **the closing**, 𝔰_\* 0.12 away | **𝔰_\***, closing 0.60 | **𝔰_\***, closing 0.49 |
| **the leader of 𝔰_\*'s supremum** | **C_P⁰ by 0.062 over 𝔨_rec** | **C_P⁰ by 0.055 over 𝔨_rec** | **𝔨_rec by 0.021 over C_P⁰** | **𝔨_rec by 0.037 over C_P⁰** |
| the third, C₁, below the second | 0.215 | 0.231 | 0.263 | 0.295 |
| (both changes, forms constant) | (C_P⁰ by 0.210; closing 0.21) | (C_P⁰ by 0.236; 𝔰_\* binds, closing 0.02) | (𝔨_rec by 0.005; 0.60) | (𝔨_rec by 0.001; 0.48) |
| (G0v) | (𝔨_rec by 0.023 over C_P⁰; closing 0.09) | (C_P⁰ by 0.044; the closing binds, 𝔰_\* 0.11) | (𝔨_rec by 0.157; 0.90) | (𝔨_rec by 0.399; 0.40) |
| the entries' falls at G0v's point: 𝔨_rec; C₁; C_P⁰ | −0.234; −0.179; −0.148 | −0.196; −0.148; −0.179 | −0.153; −0.091; −0.016 | −0.290; −0.212; −0.049 |
| ϱ against f (§G0w.2) | 0.08 above f, by ε | 0.11 above, by ε | 0.42 above, by ε | 0.29 above, by ε |

**The thresholds** (at each optimum, 𝔰₁^v = min(𝔰₀/2, c_\*κ/2, 𝔰_θ) with 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)); 𝔰₀'s two terms
halved, and the ϑ-cap 𝔰_θ of the optimum's pair):

| 𝔰₁^v; 𝔰_♭/2; 1/(4 sup k₃) (sup k₃); 𝔰_θ (ϑ₁, ϑ₂) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| level 6 | 3.98 × 10⁻⁵; 5.0 × 10⁻⁵; **3.98 × 10⁻⁵** (6,282); 5.9 × 10⁻⁵ (0.0057, 0.03) | 1.73 × 10⁻⁵; 5.0 × 10⁻⁵; **1.73 × 10⁻⁵** (14,460); 1.97 × 10⁻⁵ (0.0019, 0.01) | 1.36 × 10⁻⁵; 5.0 × 10⁻⁵; 2.23 × 10⁻⁵ (11,190); **1.36 × 10⁻⁵** (0.0013, 0.03) | 4.53 × 10⁻⁶; 5.0 × 10⁻⁵; 5.31 × 10⁻⁶ (47,120); **4.53 × 10⁻⁶** (0.00044, 0.01) |
| level 4 | 5.0 × 10⁻⁵; **5.0 × 10⁻⁵**; 1.15 × 10⁻⁴ (2,183); 5.9 × 10⁻⁵ (0.0057, 0.03) | 1.85 × 10⁻⁵; 5.0 × 10⁻⁵; **1.85 × 10⁻⁵** (13,540); 1.97 × 10⁻⁵ (0.0019, 0.01) | 4.46 × 10⁻⁵; 5.0 × 10⁻⁵; **4.46 × 10⁻⁵** (5,606); 4.53 × 10⁻⁵ (0.0044, 0.1) | 1.36 × 10⁻⁵; 5.0 × 10⁻³; 1.57 × 10⁻⁵ (15,930); **1.36 × 10⁻⁵** (0.0013, 0.03) |

c_\*κ/2 is 1.9 × 10⁻³ (D_A) and 4.3 × 10⁻⁴ (D\*) everywhere, far above. So **𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)) binds 𝔰₁^v in
D_A**, through 1/(2 sup k₃) at level 6 (both seeds) and level 4 seed 2, and through 𝔰_♭ at level 4 seed 1 (the writer's
finding, record, confirmed and refined); **in D\* the ϑ-cap 𝔰_θ binds**, except at level 4 seed 1, where 1/(4 sup k₃) is
1.5 % below it. The thresholds are unchanged by this section (sup k₃ is the absorption's k₃^♮, which P-GRD22 leaves,
R-P-GRD22 §3).

- **At level 6 the ceiling in D_A is now C_P⁰, 0.021–0.025 above the entry, and in D\* the entry, 0.043–0.046 above
  C_P⁰**: the two lead within 0.05 of each other in all four cases, and C₁ is 0.24–0.29 below both. The numerators
  lowered the entry by 0.33–0.41 decade at G0v's point and the zeroth-order forms C_P⁰ by 0.15–0.18 in D_A (0.02–0.04 in
  D\*).
- **At level 4 C_P⁰ leads in D_A (by 0.06) and 𝔨_rec in D\* (by 0.02–0.04)**, the closing 0.10 away at seed 1 D_A and
  binding at seed 2 D_A, so **S_F is the ceiling at level 4 seed 2 D_A** and next to it at seed 1 D_A. C₁ is 0.22–0.30
  below.
- **𝔲₁** is re-formed on the new 𝔩: its median falls by a factor of about 3 (1057 → 345 at level 6 seed 1 D_A, μ = 10⁻⁵),
  as Y′ falls with 𝔩_D and 𝔩_J; the cost L and 𝔲₁ ≥ ½ are as in G0v.

## G0w.2 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4); **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3
  at level 4), as in S-RULE §1 and §G0v.5. Figures are log₁₀ at the max-min optimum of each case (the headline run `H`:
  both changes, the zeroth-order forms with L₀ per face). One tenth is the same figure minus 1.

**Level 4, P-GRD22's constants (thm:tl5-hfpsi4: route (𝔰); one family per face for each order of step, L and L₀ per face,
the face density, 𝔫 by the rule w = ½, 𝔲₁ by G0u's rule on the new 𝔩, υ per point by G0t's rule `min`):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds: 𝔯; 𝔰_\*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.75** | **−20.67** | f, by 0.08 | **−21.75; −21.67** | 10⁻⁵ | 0.07 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; ¾ | 0.99; 10^−17.4 | 𝔰_\* (closing 0.10 away) | ε (−18.49; −14.88) |
| **(2, D\*)** | **−24.63** | **−24.34** | f, by 0.29 | **−25.63; −25.34** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 0.01; ⅞ | 0.95; 10^−18.7 | 𝔰_\* (closing 0.49 away) | ε (−21.20; −17.54) |
| **(1, D\*)** | **−27.81** | **−27.39** | f, by 0.42 | **−28.81; −28.39** | 10⁻⁶ | 0.17 | 4.46 × 10⁻⁵ | 0.0044; 0.1 | 10⁻⁴; ¾ | 0.99; 10^−19.2 | 𝔰_\* (closing 0.60 away) | ε (−24.33; −18.18) |
| (2, D_A) | −19.57 | −19.46 | f, by 0.11 | −20.57; −20.46 | 3 × 10⁻⁵ | 0.17 | 1.85 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 11/16 | 0.999; 10^−17.3 | the closing (𝔰_\* 0.12 away) | ε (−17.93; −14.07) |
| (G0v, P-GRD20: f; ϱ) | (−20.96; −20.82 / −24.95; −25.01 / −28.16; −28.10 / −19.74; −19.70, in this order) | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1 and the 𝔯 budget 10⁻³.

**Level 6, P-GRD22 (thm:tl5-hfpsi), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | split; η₀ | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−27.54** | **−24.50** | f, by 3.05 | **−28.54; −25.50** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.999; 10^−21.6 | 𝔰_\* (closing 3.90 away) | 𝔰_\*'s ϱ term (−20.89; −22.14) |
| **(2, D\*)** | **−31.90** | **−27.37** | f, by 4.53 | **−32.90; −28.37** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 0.999; 10^−24.2 | 𝔰_\* (5.38) | 𝔰_\* (−22.38; −23.73) |
| **(1, D\*)** | **−36.47** | **−29.96** | f, by 6.51 | **−37.47; −30.96** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.999; 10^−25.0 | 𝔰_\* (5.98) | 𝔰_\* (−27.32; −25.36) |
| (2, D_A) | −25.31 | −23.18 | f, by 2.14 | −26.31; −24.18 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.999; 10^−20.6 | 𝔰_\* (3.11) | 𝔰_\* (−18.47; −21.49) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1; μ, x, 𝔰₁^v, ϑ₁, ϑ₂ and 𝔰_♭ are
G0v's.

- **At level 4 f is the stricter in all four cases**, by 0.08 / 0.29 / 0.42 / 0.11 (the order of the table), and **ϱ
  binds nowhere** (in G0v it set the target at seed 2 D\*, at the split 0.7). ϱ is ε's in every case; 𝔯's bound is
  1.5–3.1 decades away and 𝔰_\*'s 5.4–9.2.
- **The split is near its balance everywhere**: refining its grid, at the optimum's other parameters (f moves by
  log₁₀(sp′/sp) and ϱ by log₁₀((1 − sp′)/(1 − sp)), deduced), balances f and ϱ at sp = 0.9917 / 0.974 / 0.9962 / 0.9992
  and adds +0.001 / **+0.011** / +0.003 / +0.000; so "the split refined where ϱ binds" has no case to act on at level 4,
  and gives at most +0.011 (seed 2 D\*, deduced; not run).
- **ϱ against G0v** moves by +0.15 / +0.67 / +0.71 / +0.24 (the table's order), f by +0.21 / +0.32 / +0.35 / +0.18: ϱ is
  ε's, which rose with the margin as f did, and the optimum moved the split up (to 0.99 / 0.95 / 0.99 / 0.999 from 0.95
  / 0.7 / 0.95 / 0.95), which lowers ϱ against f by log₁₀((1 − sp)/(1 − sp_G0v)) and raises f by log₁₀(sp/sp_G0v)
  (deduced).
- **At level 6 ϱ hardly moves** (−24.50 / −27.37 / −29.96 / −23.18 against G0v's −24.58 / −27.44 / −30.01 / −23.26): it
  is 𝔰_\*'s ϱ term, which the changes enter only through C_(1,ϱ)^j's family (the part with ϱ keeps 𝔵^z,
  lem:tl5-hfpsi-nl); f is 2.1–6.5 decades below it, and the split does not move it.
- **The split trade at level 4** (deduced, from the rule's formulas at the optimum's other parameters, as in §G0v.5):

| split sp (f; ϱ) | 0.999 | 0.99 | 0.95 | 0.9 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −20.74; −21.67 | **−20.75; −20.67** | −20.77; −19.97 | −20.79; −19.67 | −20.84; −19.37 | −20.90; −19.19 | −21.05; −18.97 |
| (2, D\*) | −24.61; −26.04 | −24.61; −25.04 | **−24.63; −24.34** | −24.66; −24.04 | −24.71; −23.74 | −24.76; −23.56 | −24.91; −23.34 |
| (1, D\*) | −27.81; −28.39 | **−27.81; −27.39** | −27.83; −26.69 | −27.85; −26.39 | −27.90; −26.09 | −27.96; −25.91 | −28.11; −25.69 |
| (2, D_A) | **−19.57; −19.46** | −19.57; −18.46 | −19.59; −17.93 | −19.61; −17.93 | −19.66; −17.93 | −19.72; −17.93 | −19.87; −17.93 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy about 1.7 decades of ϱ for 0.30
  of f (sp 0.99 → 0.5) at seed 1 D_A and seed 1 D\*, and 1.0 decade for 0.28 at seed 2 D\* (0.95 → 0.5); at seed 2 D_A ϱ
  stops at 𝔯's bound, −17.93, from sp 0.95 on, so there the split buys ϱ only up to 1.5 decades (0.999 → 0.95, for 0.02
  of f).
- At level 6 ϱ is 𝔰_\*'s ϱ term and does not depend on the split; f falls by log₁₀(sp/0.999).

## G0w.3 Prices for round 23, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with P-GRD22 in force as in the headline (both changes, one family per
face for each order of step, L and L₀ per face, the face density, 𝔫 by the rule w = ½), on three-value μ grids around
each optimum (`mkqG.py`, `runP.sh`). "After it" is what binds and the lead of 𝔰_\*'s θ-weighted supremum at the new
optimum; a parameter list is given where the optimum moved.
- **The thresholds.** "1/(2 sup k₃) × 2" is `G0S_K3S=0.5` (the threshold 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)) with sup k₃ halved,
  k₃ everywhere else unchanged); "𝔰_♭ freed" is `G0W_SBF=1` (𝔰₀ = 1/(2 sup k₃), 𝔰_♭ kept in the counts). Both let x =
  𝔰₁^v (5/8) (1 − 𝔰₁^v)⁻¹ sup k₃ exceed 1/4, which the program capped (and which, at the doubled threshold, reaches
  5/16): in these runs x is not capped below 0.45 and the x grid is extended by 0.2, 0.3, 0.35, 0.45 (`G0W_XCAP`,
  `G0L_XL`), so each x is honest. **The text's 𝔵 ≤ 1/4 (87:6357) is then not kept**; kept, it allows 𝔰₁^v ≤ (2/5)/sup k₃ =
  1.6/(4 sup k₃) (deduced), so where 1/(4 sup k₃) binds a threshold freed but 𝔵 ≤ 1/4 kept is worth at most log₁₀ 1.6 =
  +0.204 at the pair.
- "𝔰_θ × 2" is `G0N_CAPF=2` (the ϑ-cap of every pair doubled).

**Level 6** (against the headline, §G0w.0):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the thresholds: 1/(2 sup k₃) × 2** | **+0.099** (x 0.20; 𝔰₁^v = 𝔰_♭/2 = 5.0 × 10⁻⁵) | **+0.245** (pair 0.0057 / 0.03, x 0.35) | **+0.116** (pair 0.0044 / 0.1, x 0.35) | **+0.294** (x 0.35) |
| after it | 𝔰_\*; C_P⁰ leads by 0.024 | 𝔰_\*; C_P⁰ by 0.014 | 𝔰_\*; the entry by 0.046 | 𝔰_\*; the entry by 0.045 |
| **the thresholds × 2 and 𝔰_♭ freed** | **+0.171** (x 0.25; 𝔰₁^v = 𝔰_θ = 5.9 × 10⁻⁵) | **+0.250** (𝔰_♭ 10⁻⁸, x 0.35) | **+0.122** (𝔰_♭ 10⁻⁶) | **+0.298** (𝔰_♭ 10⁻⁸) |
| **𝔰_♭ freed alone** | **+0.008** (𝔰_♭ 10⁻⁸) | **+0.006** | not run (deduced ≈ 0: 𝔰_θ binds) | not run (the same) |
| **the ϑ-cap 𝔰_θ × 2** | **+0.064** (pair 0.0019 / 0.01: η, not 𝔰₁^v) | **0.000** | **+0.215** (𝔰₁^v → 1/(4 sup k₃) = 2.23 × 10⁻⁵) | **+0.068** (→ 5.31 × 10⁻⁶) |
| **C_P⁰ ÷ 2** (wherever it enters) | **+0.025** | **+0.021** | **0.000** | **0.000** |
| after it | the entry leads, C₁ 0.238 below | the entry leads, C₁ 0.249 below | the entry leads | the entry leads |
| **C_S^(h,j) ÷ 2** (within C_P⁰ and wherever else) | **+0.025** | not run | not run | not run |
| **the entry's C₁^(υ,j)(ΓB) ÷ 2** (in 𝔨_rec^j(B)) | **0.000** | **0.000** | **+0.043** | **+0.046** |
| after it | C_P⁰ leads by 0.263 over C₁ | C_P⁰ by 0.270 | C_P⁰ leads by 0.246 over the entry | C_P⁰ by 0.241 |
| **C₁^(υ,j)(ΓB) and C_P⁰ ÷ 2** | **+0.263** | **+0.270** | **+0.289** | **+0.287** |
| after it | C₁ leads by 0.038 | C₁ leads by 0.028 | the entry by 0.005 over C₁ | the entry by 0.052 |
| **C₁ (one word) ÷ 2** | **0.000** | **0.000** | **+0.003** | **+0.005** |
| the thresholds × 2 with the entries ÷ 2; the thresholds with 𝔰_θ × 2 | not run (dropped, qP6c) | not run | not run | not run |

- **The thresholds are now the largest single lever at level 6**: doubling 1/(2 sup k₃) is worth +0.10 / +0.25 / +0.12 /
  +0.29, and with 𝔰_♭ freed as well +0.17 / +0.25 / +0.12 / +0.30. At seed 1 D_A the doubled threshold stops at 𝔰_♭/2 =
  5.0 × 10⁻⁵ (+0.099, the reader's +0.10, R-P-GRD22 n8) and with 𝔰_♭ freed at 𝔰_θ = 5.9 × 10⁻⁵ (+0.171, the writer's
  +0.17), both with x ≤ 1/4 (0.196, 0.232). Elsewhere the optimum moves to a larger pair (ϑ₁, ϑ₂), whose 𝔰_θ no longer
  caps, and x reaches 5/16: so those figures need the 𝔵 ≤ 1/4 of 87:6357 dropped as well; with it kept they are at most
  +0.204 at the pair (deduced). The target follows log₁₀ 𝔰₁^v (one for one at seed 1 D_A, less the larger pair's cost in
  η elsewhere: 0.06 at seed 2 D_A, 0.08 at seed 2 D\*, 0.40 at seed 1 D\*, where ϑ₂ = 0.1; 𝔰_\* still binds, the closing
  2.8–5.5 decades away), and the larger x costs little, the factors being 1 to 10⁻³ and the numerators carrying 𝔵^ψ.
- **In D\* the ϑ-cap is the next one**: 𝔰_θ × 2 is worth +0.215 at seed 1 D\* (then 1/(4 sup k₃) binds) and +0.068 at
  seed 2.
- **The entries pay only together**: C_P⁰ ÷ 2 pays up to the entry in D_A (+0.025 / +0.021), the entry's C₁ part ÷ 2 up
  to C_P⁰ in D\* (+0.043 / +0.046), both together +0.26–0.29, up to C₁; the one-word C₁ pays +0.000–0.005. C_S^(h,j) ÷ 2
  gives what C_P⁰ ÷ 2 gives (h leads C_P⁰ at every point, as in G0v).
- S_F, 𝔨_B and the parts with ϱ are not priced at level 6 (the closing is 3–6 decades away and ϱ 2–6.5 decades above f;
  deduced 0.000).

**Level 4** (against the headline; thm:tl5-hfpsi4):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the thresholds: 1/(2 sup k₃) × 2** | **0.000** (𝔰_♭/2 binds) | **0.000** (the closing binds) | **+0.007** (𝔰_θ binds) | **+0.135** (μ 10⁻⁵ at its grid's end, 𝔰_♭ 10⁻⁴, x 0.30; 𝔰_θ binds) |
| **the thresholds × 2 and 𝔰_♭ freed** | **+0.071** (𝔰₁^v = 𝔰_θ = 5.9 × 10⁻⁵, x 0.09) | **+0.004** (𝔰_♭ 10⁻⁶) | **+0.007** | **+0.135** (the same) |
| after it | 𝔰_\*, closing 0.03; C_P⁰ leads by 0.062 | the closing binds | 𝔰_\*, closing 0.60 | 𝔰_\*, closing 0.35; 𝔨_rec leads by 0.165 |
| **the ϑ-cap 𝔰_θ × 2** | **0.000** | **0.000** | **+0.133** (pair 0.0013 / 0.03; → 1/(4 sup k₃)) | **+0.106** (→ 1/(4 sup k₃)) |
| **C_P⁰ ÷ 2** (wherever it enters) | **+0.062** | **+0.004** | not run (deduced 0.000: 𝔨_rec leads) | not run (the same) |
| after it | 𝔰_\*, closing 0.05; 𝔨_rec leads by 0.215 over C₁ | the closing binds (𝔰_\* 0.17) | | |
| **the entry's C₁^(υ,j) ÷ 2** (in 𝔨_rec^j) | **0.000** | **+0.056** (through S_F: 𝔨_rec enters 𝔎) | **+0.021** | **+0.114** (μ 10⁻⁵ at its grid's end, θ 1, split 0.7: ϱ sets the target) |
| after it | C_P⁰ leads by 0.278 | the closing binds (𝔰_\* 0.07) | C_P⁰ leads by 0.010 over 𝔨_rec | ϱ, 𝔰_\*; C_P⁰ leads by 0.126 |
| **𝔨_rec ÷ 2** (every factor at p, `G0S_KS`) | not run | not run | **+0.021** (as C₁^(υ,j) ÷ 2) | **+0.114** (as C₁^(υ,j) ÷ 2: μ 10⁻⁵, split 0.7, ϱ sets the target) |
| **S_F ÷ 2** (in the closing condition) | **0.000** (𝔰_\* binds; closing then 0.21 away) | **+0.110** (then 𝔰_\* binds, 0.01 away) | not run (deduced 0.000: closing 0.60 away) | not run (deduced 0.000: 0.49) |
| C₁^(υ,j) and C_P⁰ ÷ 2 together; 𝔰_♭ freed alone; the one-word C₁ ÷ 2; the parts with ϱ (ε's coefficient, C_(1,ϱ)); C_S^(h,j) ÷ 2 | not run (dropped) | not run | not run | not run |

- **At level 4 the thresholds pay where they bind and nowhere else**: at seed 1 D_A 𝔰_♭/2 binds, so doubling 1/(2 sup k₃)
  gives nothing and freeing 𝔰_♭ as well +0.071 (to 𝔰_θ; the closing is then 0.03 away); at seed 2 D_A the closing binds;
  at seed 1 D\* 𝔰_θ is 1.5 % above 1/(4 sup k₃) (+0.007); at seed 2 D\* the doubled threshold lets the optimum move to
  𝔰_♭ = 10⁻⁴ and μ = 10⁻⁵, the end of the price's μ grid, so +0.135 may be larger on a wider grid (not run), at x = 0.30 >
  1/4.
- **In D\* the ϑ-cap is the lever**: 𝔰_θ × 2 gives +0.133 / +0.106, after which 1/(4 sup k₃) binds.
- **The entries**: in D_A C_P⁰ ÷ 2 pays +0.062 at seed 1 (up to 𝔨_rec and the closing) and +0.004 at seed 2 (the closing
  binds); the entry's C₁ part ÷ 2 pays in D\* (+0.021, up to C_P⁰; +0.114 at seed 2, where the optimum moves and ϱ comes
  to set the target) and +0.056 at seed 2 D_A through S_F.
- **S_F ÷ 2 pays +0.110 at seed 2 D_A**, where the closing binds, and nothing at seed 1 D_A; 𝔨_rec ÷ 2 (every factor at
  p) gives what the entry's C₁ part ÷ 2 gives in D\* (+0.021 / +0.114).
- **So at level 4 the next ceilings are**: in D_A C_P⁰ (seed 1: +0.062 for a halving) and S_F (seed 2: +0.110), with
  𝔰_♭'s cap at seed 1 (+0.071 freed); in D\* the ϑ-cap (+0.13 / +0.11) and 𝔨_rec (+0.02 / +0.11), the threshold paying
  at seed 2 (+0.135).

## G0w.4 Each change alone, and with and without the zeroth-order forms (computed)

On the headline's settings and μ grids; "the forms" are the zeroth-order forms with L₀ per face from {0, 0.1, 0.3, 1}
(without them the zeroth-order family is constant along the curves, as in G0v's headline). Z: the numerators
(lem:tl5-hfpsi-nl); T: the factors (lem:tl5-hfpsi-point); L: the zeroth-order forms.

| target (gain on G0v) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, both changes with the forms (H)** | **−27.544 (+0.462)** | **−25.312 (+0.450)** | **−36.473 (+0.376)** | **−31.904 (+0.441)** |
| both changes, forms constant (Z3; = the writer's `_vZ3_w5`) | −27.694 (+0.312) | −25.491 (+0.271) | −36.473 (+0.376) | −31.904 (+0.441) |
| the numerators alone, forms constant (Z: the writer's `_vZ_w5`, record of this program) | −27.775 (+0.231) | −25.572 (+0.191) | −36.519 (+0.331) | −31.969 (+0.376) |
| the factors alone, forms constant (T) | −27.925 (+0.081) | −25.682 (+0.080) | −36.804 (+0.046) | −32.279 (+0.065) |
| the forms alone (FL) | −28.006 (0.000) | −25.762 (0.000) | −36.850 (0.000) | −32.345 (0.000) |
| the numerators with the forms (ZL) | −27.625 (+0.381) | −25.393 (+0.369) | −36.519 (+0.331) | −31.969 (+0.376) |
| the factors with the forms (TL) | −27.925 (+0.081) | −25.682 (+0.081) | −36.804 (+0.046) | −32.279 (+0.065) |
| the forms on top of Z3; of Z (deduced) | +0.150; +0.150 | +0.179; +0.178 | 0.000; 0.000 | 0.000; 0.000 |
| Z3 less the sum of Z and T (deduced) | 0.000 | 0.000 | −0.001 | 0.000 |
| **level 4, both changes with the forms (H)** | **−20.749 (+0.214)** | **−19.566 (+0.179)** | **−27.812 (+0.351)** | **−24.632 (+0.377)** |
| both changes, forms constant (Z3; = the writer's) | −20.897 (+0.066) | −19.597 (+0.148) | −27.812 (+0.351) | −24.632 (+0.376) |
| both changes, L₀ = 0.3 on every face (Z3z) | −20.749 (+0.214) | −19.566 (+0.179) | not run | not run |
| the numerators alone, forms constant (Z, record) | −20.927 (+0.037) | −19.633 (+0.112) | −27.876 (+0.288) | −24.695 (+0.314) |
| the factors alone, forms constant (T) | −20.938 (+0.025) | −19.734 (+0.010) | −28.151 (+0.013) | −24.966 (+0.043) |
| the forms alone (FL) | −20.963 (0.000) | −19.744 (+0.001) | −28.164 (0.000) | −25.009 (0.000) |
| the numerators with the forms (ZL) | −20.779 (+0.185) | −19.591 (+0.154) | −27.876 (+0.288) | −24.695 (+0.314) |
| the factors with the forms (TL) | −20.938 (+0.025) | −19.734 (+0.011) | −28.151 (+0.013) | −24.966 (+0.043) |
| the forms on top of Z3; of Z (deduced) | +0.148; +0.148 | +0.031; +0.042 | 0.000; 0.000 | +0.001; 0.000 |
| Z3 less the sum of Z and T (deduced) | +0.004 | +0.026 | +0.050 | +0.019 |

- **At level 6 the three are additive** (to 0.001): the numerators +0.191 to +0.376, the factors +0.045 to +0.081 on top
  of either, and the forms +0.150 / +0.179 in D_A on top of the numerators, nothing in D\*.
- **The forms pay nothing alone** (0.000 at both levels, +0.001 at level 4 seed 2 D_A, as G0v found for L₀ = 0.1 / 0.3)
  and **only after the numerators**: on G0v's headline the entry (𝔐^(2), 𝔨_rec) leads 𝔰_\*'s supremum, and C_P⁰ is its
  next ceiling in D_A (G0v §G0v.2); the numerators lower the entry by 0.39–0.41 decade at level 6 D_A and 0.20–0.23 at
  level 4 D_A (at G0v's operative point, §G0w.1), so C_P⁰ comes to lead and the target stops at C_P⁰ (+0.231 / +0.191,
  +0.037 / +0.112); the forms then lower C_P⁰ by 0.15–0.18 (at G0v's point: −0.150 / −0.179 at level 6, −0.148 / −0.179
  at level 4), and the target follows until the entry (level 6) or the closing (level 4 seed 2) binds again. In D\* the
  entry still leads after the numerators (by 0.027 / 0.010 at level 6; 𝔨_rec by 0.005 / 0.001 at level 4), so the forms
  add nothing there.
- **The factors pay −log₁₀(1 − x) where 𝔰_\* sets the target** (x the grid's level: 0.081 at x = 0.17, 0.046 at 0.10,
  0.065 at 0.14, computed, against −log₁₀(1 − 0.17) = 0.081, −log₁₀ 0.90 = 0.046, −log₁₀ 0.86 = 0.066, deduced): the new
  factors are 1 to within 0.001 at level 6 (𝔵^ψ = R(μ) x ≤ 0.001) and 0.013 at level 4 (𝔵^ψ_q = R_q(μ) x ≤ 0.013). At
  level 4 alone they pay less (+0.010 to +0.043), as G0v's optima have smaller x (0.03–0.10) and at seed 2 D_A the
  closing binds; after the numerators they pay +0.029 / +0.036 / +0.063 / +0.062, more than alone, since the optimum
  then moves to a larger x, which the smaller factor makes cheaper (the writer's remark, record).
- **At level 4 the forms pay +0.148 at seed 1 D_A, where 𝔰_\* binds, and +0.031 at seed 2 D_A, where the closing then
  binds** (𝔰_\* 0.12 away): there S_F is the ceiling, which the forms do not move.

## G0w.5 The writer's figures against the full run (computed)

The writer's figures are those of the fixed copy's Comparison (record), the writer's records in p22n/ read by my
printers; the reader's corrections are R-P-GRD22's n6–n8. The full run is the headline (`H`). Seed 1 D_A / seed 2 D_A /
seed 1 D\* / seed 2 D\*.

| figure | writer (record) | full run (computed) |
|---|---|---|
| switched off | G0v's rule records, difference 0, at level 6 and 4, seed 1 D_A | G0v's records in every numeric leaf, all eight cases (§Checks) |
| **both changes, level 6** | −27.694 / −25.491 / −36.473 / −31.904 (+0.312 / +0.271 / +0.376 / +0.441), zeroth-order forms constant | the same in every leaf (`Z3`); **with the zeroth-order forms −27.544 / −25.312 / −36.473 / −31.904 (+0.462 / +0.450 / +0.376 / +0.441)** |
| **both changes, level 4** | −20.897 / −19.597 / −27.812 / −24.632 (+0.066 / +0.148 / +0.351 / +0.376) | the same in every leaf; **with the zeroth-order forms −20.749 / −19.566 / −27.812 / −24.632 (+0.214 / +0.179 / +0.351 / +0.377)** |
| with L₀ = 0.3 on every face, level 6 D_A | +0.462 / +0.450 (the first change with them +0.381 / +0.369); "worth +0.15–0.18 more" | the same, with L₀ per face from {0, 0.1, 0.3, 1} or a finer grid; at level 4 D_A, not run by the writer, +0.148 / +0.031 more (L₀ = 0.3 on every face gives the same, `Z3z`); in D\* 0.000 / 0.000 / 0.000 / +0.001 |
| the first change alone | +0.231 / +0.191 / +0.331 / +0.376; +0.037 / +0.112 / +0.288 / +0.314 | the same program (record of it); with the zeroth-order forms +0.381 / +0.369 / +0.331 / +0.376 and +0.185 / +0.154 / +0.288 / +0.314 |
| its upper figure (numerators × 0) | +0.231 / +0.191 / +0.331 / +0.378; +0.037 / +0.112 / +0.289 / +0.315 | not rerun; the first change reaches it to 0.002: R(μ) is the largest over 𝔰_♭ and θ, and the ratio at the optimum's own (𝔰_♭, θ) (0.0021 / 0.0010 / 0.0005 / 0.0010 at level 4) would give at most that 0.002 (deduced) |
| **the factor change** | the rest +0.081 / +0.080 / +0.045 / +0.065 (level 6) and +0.029 / +0.036 / +0.063 / +0.062 (level 4); deduced upper figure at a fixed optimum −log₁₀(1 − 𝔵^z) = 0.074 / 0.074 / 0.043 / 0.062 and 0.031 / 0.021 / 0.050 / 0.063, "exceeded by up to 0.007 as x is rounded up to its grid" | **alone** +0.081 / +0.080 / +0.046 / +0.065 at level 6, which is −log₁₀(1 − x) at the grid's x (0.17 / 0.17 / 0.10 / 0.14), so the upper figure is reached (the factor is 1 to 10⁻³); at level 4 alone +0.025 / +0.010 / +0.013 / +0.043 (G0v's optima have x 0.06 / 0.05 / 0.03 / 0.10; at seed 2 D_A the closing binds), after the first change +0.029 / +0.036 / +0.063 / +0.062 (the writer's), and with the forms +0.029 / +0.025 / +0.063 / +0.063 (H − ZL) |
| R(μ) = 𝔵^ψ/𝔵^z at the optima | level 6 0.0032 / 0.0058 / 0.0011 / 0.0020 (1.02–1.18 μ^½); level 4 0.0033 / 0.0062 / 0.0011 / 0.0023, R_q 0.058 / 0.077 / 0.034 / 0.044 | the same (my records at H's optima, which are the writer's μ) |
| level 6 afterwards | 𝔰_\* binds, closing 3.98 / 3.26 / 5.97 / 5.37; C_P⁰ leads in D_A by 0.173 / 0.199; the entry in D\* by 0.027 / 0.010; with L₀ = 0.3 C_P⁰ by 0.025 / 0.021 | with the forms: closing 3.90 / 3.11 / 5.98 / 5.38; C_P⁰ leads by 0.025 / 0.021 in D_A (the writer's L₀ = 0.3 figure), the entry by 0.043 / 0.046 in D\* (C_P⁰ lowered 0.016 / 0.036 by the forms there) |
| level 4 afterwards | C_P⁰ leads in D_A by 0.210 / 0.240, closing 0.21 / 0.02; 𝔨_rec in D\* by 0.005 / 0.001, closing 0.60 / 0.48 | with the forms: C_P⁰ leads by 0.062 / 0.055, closing 0.10 away / **binding** (𝔰_\* 0.12 away); 𝔨_rec by 0.021 / 0.037, closing 0.60 / 0.49 |
| **n6, the level-four optima** (the reader's correction) | at seed 1 D_A θ ¾, x 0.07, split 0.99 (with the first change alone too); seed 2 D_A x 0.12, θ ¾, split 0.99, G0v's pair; seed 1 D\* x 0.17, θ ¾, pair 0.0044 / 0.1, 𝔰_♭ 10⁻⁴, split 0.99; seed 2 D\* μ 3 × 10⁻⁶ (G0u's), 𝔰_♭ 0.01, θ ⅞, split 0.95 | confirmed from the records (my `Z3` equals them); with the forms the optimum is the same at seed 1 D_A and in D\*, and at seed 2 D_A moves to x 0.17, θ 11/16, split 0.999 (𝔰₁^v 1.85 × 10⁻⁵); on the grid widened to 10⁻⁶, μ = 3 × 10⁻⁶ is interior at seed 2 D\* |
| **n7**, where the recovery's own absorption was priced | 𝔰_\* binds, closing 3.98 and 0.02 away (level 6 seed 1 D_A, level 4 seed 2 D_A) | confirmed from the records (`_vZ23_w5`); the price is +0.000 there, not rerun |
| **n8**, the next cap of the threshold | +0.10 at the optimum's 𝔰_♭ = 10⁻⁴ (𝔰_♭/2 = 5.0 × 10⁻⁵ next); +0.17 needs 𝔰_♭ ≥ 1.18 × 10⁻⁴ (𝔰_θ = 5.9 × 10⁻⁵ next); "not priced (the program ties x to 𝔰₁^v k₃ and caps it at 1/4)" | **priced** (x honest on an extended grid): 1/(2 sup k₃) × 2 gives **+0.099** at seed 1 D_A (𝔰_♭/2 binds, x 0.196), and with 𝔰_♭ freed **+0.171** (𝔰_θ binds, x 0.232): the reader's +0.10 and the writer's +0.17, both within 𝔵 ≤ 1/4. In the other three cases +0.245 / +0.116 / +0.294 (+0.250 / +0.122 / +0.298 with 𝔰_♭ freed), at x = 5/16 (§G0w.3) |
| the count of the pairs | at most +0.002 / +0.001 (numerators × 0 against the first change) | consistent (not rerun) |

- **The writer's figures are reproduced exactly**; what the full run adds is the zeroth-order forms, which thm:tl5-hfj
  already allows: +0.150 / +0.179 at level 6 D_A (the writer's own L₀ = 0.3 figure) and **+0.148 / +0.031 at level 4
  D_A**, which the writer did not run. L₀ per face, or a finer grid of it, adds nothing over L₀ = 0.3 on every face, and
  the zeroth-order forms are within 0.007 / 0.009 of their upper figure (§G0w.0).
- **The writer's deduced upper figures for the factor change are reached** at level 6 (at the grid's x, which is the
  program's x; the 0.007 above −log₁₀(1 − 𝔵^z) is the grid's rounding), and at level 4 they are not bounds for a
  re-optimised run, as the writer says: the optimum moves to a larger x.
- **n8 is borne out**: the threshold price is +0.10 at 𝔰_♭ = 10⁻⁴ and +0.17 with 𝔰_♭ freed, at seed 1 D_A; elsewhere it
  is larger but needs 𝔵 ≤ 1/4 dropped.

## G0w.6 Caveats

- **Every supremum at one point.** Each constant is the program's supremum over its grid points, and each gain is that
  of a run at the parameters named. The theorems hold for every choice of the forms, L, L₀, 𝔫, 𝔲₀, 𝔲₁ and υ; the runs
  take one rule for each, so other choices may add to the gains (upper figures exist for the first change, numerators ×
  0, the factors, −log₁₀(1 − x), and the zeroth-order forms, the faces replaced by the leaf of p).
- **R(μ) is the largest ratio over the grids of 𝔰_♭ and θ** (the writer's construction): x R(μ) ≥ 𝔵^ψ at every (𝔰_♭, θ),
  so the runs are conservative there, by at most the gap to the numerators × 0 (0.002, deduced).
- **x is the grid's level** above 𝔵^z, as in every round (0.17 for 𝔵^z = 0.156 at level 6 D_A); a finer x grid would add
  at most the denominators' and the ϱ parts' rounding, now that the factors are 1 (not run).
- **The zeroth-order forms**: per face and (μ, t) one (form, L₀) of three forms × four L₀, by C_P^(0,j)'s face maximum,
  as G0v's one family; 𝔲₀ is one function for all faces (G0u's rule at L₀ = 0.3), as lem:tl5-hfa-zero requires; the
  integrands at the other L₀ carry their own cost at that 𝔲₀. The terms on S_a are formed with the chosen family there.
  The upper figure (`P20TIP`, run at seed 1 D_A at both levels only) also re-searches the first-order candidate forms on
  the last leaf, while the first-order family is still formed over the whole face, so it is an upper figure for the
  zeroth-order forms only.
- **𝔲₁** is G0u's rule on the new 𝔩 (re-formed automatically, through `lDJ`); at one point of level 6 seed 1 D\* this
  lets the one-word C₁ rise by 0.0008 decade against G0v (the rule balances the family's bracket, not the one word's);
  the supremum and the target do not suffer.
- **The prices** are scalings of one term each, not proved bounds, on three-value μ grids around the headline's optimum.
  The threshold prices let x exceed 1/4 (to 5/16 at the doubled threshold), which the text's 87:6357 rules out; they are
  flagged where it happens, and the bound with 𝔵 ≤ 1/4 kept is deduced.
- **Not run, by the coordinator's time limit** (01:51): at level 4 C_P⁰ ÷ 2 in D\*, 𝔨_rec ÷ 2 in D_A, C₁^(υ)(ΓB) and
  C_P⁰ ÷ 2 together, 𝔰_♭ freed alone, the one-word C₁, the parts with ϱ (ε's coefficient, C_(1,ϱ)), C_S^(h) ÷ 2, S_F ÷ 2
  in D\*; at level 6 the thresholds with the entries ÷ 2 and the thresholds with 𝔰_θ × 2 (queue qP6c). Where a figure
  for these is given it is marked deduced.
- **The level-4 products** keep lem:tl5-hfe-face (c) with their own forms, as the text keeps them; S_M leads nowhere.
- η₀ is at its largest admissible value (the code's convention since G0m), as in G0v.
- **Process.** I stopped one of my own schedulers by its exact PID (qP4a, after its first job had started, to put the
  coordinator's priorities first; that job ran to its end and wrote its record); two of my bounded launcher loops were
  stopped by the harness's 30-minute limit before they fired, and I started those schedulers by hand. No job was cut and
  no record lost; no script was edited while a job that reads it ran.

## G0w.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0w/`)

- **The texts.** `P-GRD22_38d2b36d.md` (md5 d2a98741, the reader's fixed copy with its Placement and Comparison) and
  `ch87_7400a468.md` (md5 77b847b8, chapter 87 as merged; sec:tl5-hfpsi at 87:9166–9468), saved beside the brief. The
  writer's report and the review are read in place (notes/reports/P-GRD22.md, notes/reviews/R-P-GRD22.md).
- **The program.** `levelY.py` (= `p21n/levelY.py`; `mkYr.py` rebuilds it from `g0v/levelX.py`), `mkZr.py` →
  `levelZ_rebuilt.py` (= `p22n/levelZ.py`), `mkG.py` → `levelG.py` (my switches `G0W_XZ`, `G0W_L0G`, `G0W_SBF`,
  `G0W_XCAP`). `mkZ_writer_copy.py` is a copy of `p22n/mkZ.py`; `ceq.py` is G0m's.
- **The runners.** `runG.sh SEED N U* VARIANT MU` (variants `chk`, `cz`, `Z`, `T`, `Z3`, `Z3z`, `FL`, `ZL`, `TL`, `H`,
  `Hu`, `p_*`; `G0W_L0GD`, `G0W_L0WD` set the L₀ grid and the L₀ of 𝔲₀'s rule) and `runP.sh` (the same with the combined
  prices), under `schedG.sh` / `schedP.sh QUEUE` (two at a time). Queues: `q0`, `qA` (checks), `qB` (headline, Z3, the
  L₀ variants), `qC1`, `qC2` (each change, the tip runs), `qP6a`, `qP6b` (level-6 prices), `qP4a` (stopped after one
  job), `qP4r` (level-4 prices, the coordinator's priorities); `qP4b`, `qP6c` written, not run. `mkqG.py` makes the
  price grids; `GX.json` the μ grids.
- **The printers.** `cmpall.py TAG REF DIR` (every numeric leaf against a reference record), `cmpineq.py TAG REF` (the
  containment as inequalities), `tabG.py N BASE TAG…`, `sumG.py TAG… [-N n]` (what binds, the leads, the caps, the
  families), `prG.py N TAG…` (prices against `$PRBASE`, default `_vH_w5`), `item6G.py TAG`, `entG.py N TAG` (the entries
  at G0v's point), `chkG.py`.
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>_<suffix>.json` (u* −2.0 = D_A, −1.1 = D\*; suffix `_w5` the rule
  w = ½, `_w5f` the fine L₀ grid, `_w5u1` 𝔲₀'s rule at L₀ = 0.1, `_w5tip` the tip runs), logs `g_*.log` / `p_*.log`,
  `runs.done`, the schedulers' `sched_*.out`, `HANDOFF-G0w.md`. The report's parts are `G0w_head.md`, `G0w_impl.md`,
  `G0w_checks.md`, `G0w_s0.md`, `G0w_s2.md`, `G0w_s6.md`, `G0w_s4.md`, `G0w_s1.md`, `G0w_s3.md`, `G0w_tail.md`,
  `G0w_files.md`, assembled by `assembleG.py`.
