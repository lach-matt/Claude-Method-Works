# G0x: P-GRD23 (the free step 𝔰₁, the recursion with 𝔵^ψ, the least factors) on top of P-GRD22, at both levels

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0x/` and ran
under `nice -n 19`, each job in its own session with `echo 10 > /proc/self/autogroup` (in `runX.sh`, `runX2.sh`), at
most two at a time.
- Each queue ran under its own scheduler (`schedX2.sh`), which starts no job after 60 or 70 minutes and leaves the rest
  of its queue to the next one, under `timeout 6000`, so that no background command of mine ran past about 100 minutes;
  my waits were loops on a file or the clock, none longer than about 35 minutes. Every job wrote its record at its end
  (`levelV_*.json`, one line in `runs.done`).
- I touched no process except my own. I stopped my own first scheduler and its two jobs by their exact PIDs (§G0x.6).
  The processes named in the brief (PID 360 `solver_qd_fix`, PID 375 the prodprep `rule run`, `p24n/levelI.py`,
  `gres3.py`) ran beside mine throughout and were not touched. I edited no script while a job that reads it was running
  (new programs and runners went into new files).

I read nothing under method/, drive/, extracted/ or recovered/. G0w (`g0w/G0w.md`, also notes/reports/G0w.md) is the
baseline throughout; `g0w/`, `p23n/`, `p22n/` and `p21n/` are left as they were (I read their records and rebuilt the
writer's program in `g0x/`).

**What I evaluated.** P-GRD23: sec:tl5-hftheta, Section 57.37 of chapter 87, merged at 50f7165b (branch
ccr-af9edcf6-9a60sz, 87:9644–9895), from the reader's fixed copy `g0x/P-GRD23_81eb5f91.md` (md5 f1ecd35c) and
`g0x/ch87_50f7165b.md` (md5 bd58f9c6); with them the writer's report notes/reports/P-GRD23.md and the reader's review
notes/reviews/R-P-GRD23.md (CONFIRMED WITH THE FIXED COPY; its n6–n9 are taken up in §G0x.5). Section 57.38
(sec:tl5-hfxi) changes no constant and is not measured. The baseline is P-GRD22 as G0w measured it (thm:tl5-hfpsi4,
thm:tl5-hfpsi; G0w's headline `_vH_w5`). P-GRD21 (sec:tl5-hfchi) is held unmerged and is off in every run.

**HEAD moved during the runs.** It is now f8a585ae. P-GRD23's text is unchanged there, and two sections follow it: 57.39
(sec:tl5-hfphi, P-RES2) and 57.40 (sec:tl5-hfpi, round 24), with Appendix C's per-element targets (proofs/P-APPC2.md). I
measured neither; §G0x.8 says which of my figures and prices each changes.

**The program.** The writer's `p23n/levelH.py` is G0w's `levelG.py` (md5 ee03a96b) with the writer's `mkH.py` applied. I
rebuilt it here from a copy of `levelG.py` with a copy of `mkH.py` (`mkHr.py`): `levelH_rebuilt.py` equals
`p23n/levelH.py` byte for byte (md5 20ad723f; computed). On it:
- `mkX.py` writes `levelX.py` (md5 44a5c1e8), adding only switches that are inert when unset:
  - `G0X_CZ=1`, the containment: the old quasilinear factors (min over the curves of min(c, κ′)/(c + κ′) and of κc/(1 +
    κc), each divided by √2 + ½, as before `P23TH`) in place of the least factors, 𝔰₁ = 𝔰₁^v = min(𝔰₀/2, c_\*κ_m/2, the
    run's cap) taken through the free path (𝔵^z computed exactly, with no clamp at 1/4), and 𝔵^z in place of 𝔵^ψ at
    every site of lem:tl5-hftheta-rec (R(μ) := 1 there). The least factors are still formed and recorded (`caps.c1new`,
    `c2new`, and per row `capvn` = 𝔰_(θ,Θ), `sbv` = 𝔰_♭), so that the record says whether the old choice is admissible
    in the new definition;
  - `G0N_CAPF`, G0w's price 𝔰_θ × 2, now scales HMAX (the bound on 𝔰₁ used in 𝔨_♯, (1 − h)⁻¹ and 𝔨_tr) with the cap, as
    the cap is what 𝔰₁ is bounded by; at CAPF = 1 the product is exact and nothing changes.
- `mkX2.py` writes `levelX2.py` (md5 8d4748aa), adding `G0X_MULTI=v,sf,cv`: the rule is evaluated again on the same
  constants in further modes, each kept apart in the record (`rule_v`, `rule_sf`, `rule_cv`): **v** is 𝔰₁ = 𝔰₁^v (the
  thresholds of P-GRD22, 𝔰₀/2 with the cap 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃))), **sf** is S_F ÷ 2 in the closing, **cv** is ε's
  coefficient of ϱ ÷ 2. Every constant is formed once, before the rule's loop, and the switches these modes stand for
  (`P23FREE`, `P23SB`, `G0U_SFS`, `G0V_CVRS`) are read only in that loop (read in the code; and the checks below), so a
  mode gives what a run with that one switch changed gives. With `G0X_MULTI` unset `levelX2.py` runs `levelX.py`'s path.
- The writer's switches: `P23TH` (the least factors, change 3), `P23FREE` with `P23SB` (𝔰₁ free with the cap 𝔰_♭,
  changes 1 and 4: the candidates for 𝔰₁ are min(cap, x/((5/8) sup k₃ + x)) for every x level of the grid, cap =
  min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ)), so that 𝔵^z = x where the cap does not bind), `P23REC` (𝔵^ψ in X^Θ, change 2; the parts
  with ϱ keep 𝔵^z). I read the writer's patch against the four changes of the brief and found each where it belongs (the
  factor formulas are the brief's 2cκ′/(c² + κ′²) and 2κc/(1 + κ²c²), minimised over the curves).

**Settings.** G0w's headline settings (`G0V_ONE=1`, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, `G0V_LS=3`, `P20K0=1`,
𝔫 by the rule w = ½, `P22NL=1 P22T3=1`, the zeroth-order forms with L₀ from {0, 0.1, 0.3, 1} at `G0V_L0` 0.3), each case
at **one μ: G0w's optimum**, which is also the writer's in all eight cases (level 6 and level 4: 10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶
/ 3 × 10⁻⁶). The machine was shared with three long jobs not mine and a job ran at about a fifth of a core, so the
three- and four-value μ grids were not affordable; §G0x.6 says what the single μ costs. With the round-23 switches on,
as the writer: the 𝔰_♭ grid {10⁻², 10⁻³, 3 × 10⁻⁴, 10⁻⁴, 10⁻⁶} at level 4 and {10⁻³, 3 × 10⁻⁴, 10⁻⁴, 10⁻⁶} at level 6
(G0w's: {10⁻², 10⁻⁴, 10⁻⁶}, {10⁻⁴, 10⁻⁶, 10⁻⁸}), and the x grid extended by `G0L_XL` to 0.95 (the writer's), and further
by 0.96, 0.97, 0.98, 0.99, 0.995, 0.999 (mine). Runners `runX.sh`, `runX2.sh`; queues `q*.txt` run by `schedX2.sh`.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0x/` (§G0x.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0w, P-GRD23, the writer's report or records (`p23n/`), or R-P-GRD23, cited.

**Checks** (computed).
- **With every round-23 switch off and P-GRD21 off** (`chk`: G0w's headline settings, at G0w's optimum μ) the program
  reproduces G0w's headline **exactly in all eight cases**:
  - level 6: −27.544 / −25.312 / −36.473 / −31.904 (−27.5441 / −25.3125 / −36.4731 / −31.9036);
  - level 4: −20.749 / −19.566 / −27.812 / −24.632 (−20.7489 / −19.5655 / −27.8124 / −24.6323);
  and not only the targets. Against G0w's `_vH_w5` (`cmpall.py`, `cmpdiff.py`): at level 6 seed 1 D_A and level 4 seed 1
  and seed 2 D_A every numeric leaf the two records share is equal (2,536 / 3,107 / 3,107, largest difference 0); in the
  other five the only leaves that differ are the bests of the rule's route-(𝔰) and θ-indexed sub-keys, which in G0w's
  records come from the other μ of its grids (my runs hold one μ), and at level 4 seed 2 D\* also the face weights'
  candidate `TSW[1]`, which the program optimises at the middle μ of the run's grid (§G0x.6); no constant at any optimum
  moves. The record adds only my recorded quantities (`caps.c1new`, …) and nothing else.
- **The containment** (`cz`: all four changes switched on, `P23TH P23FREE P23SB P23REC`, with `G0X_CZ=1`: 𝔰₁ = 𝔰₁^v, 𝔵^z
  in X^Θ, the old quasilinear factors) gives `chk`'s record again **in every numeric leaf, all eight cases, difference
  0** (2,556 / 2,556 / 2,574 / 2,574 at level 6, 3,147 / 3,147 / 3,165 / 3,165 at level 4; so G0w's headline again,
  exactly): with those three choices the constants of P-GRD23 are P-GRD22's, as def:tl5-hftheta-constants and the last
  claims of thm:tl5-hftheta4 and thm:tl5-hftheta say.
- **The old choice is admissible in the new definition** in all eight cases (the `cz` records, which carry the least
  factors): 𝔰₁^v ≤ min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ)) with 𝔰_(θ,Θ) from the least factors, and 𝔵^z < 1 (0.07–0.16). The least
  factors are 3.90 (c₁) and 3.83–3.84 (c₂) times the old ones in every case, so 𝔰_(θ,Θ) is 3.83 times G0w's 𝔰_θ at a
  fixed ϑ₂ (+0.583 decade).
- **The containment as inequalities** (P-GRD23 87:165, 87:220: with 𝔰₁ = 𝔰₁^v each constant with index Θ is at most the
  one with index ψ it replaces). `cmpineq.py`, the constants of the runs with the round-23 switches on against `chk`'s
  at the points (μ, pair, x) the records share (for `B` and `D` 96: the six pairs with ϑ₁ = ϑ₂, whose keys do not move
  when the program rebalances ϑ₁ = ϑ₂c₂/c₁, times 16 x levels; for `A` 192): the three entries of 𝔰_\*'s θ-weighted
  supremum fall or stay, except for two rises, both the program's uniform bounds and not the theorem's constants:
  - **C_P⁰ by 0.0008 decade at level 6 in every run on the widened 𝔰_♭ grid**, the thresholds alone (`A`) included: the
    program's 𝔤₁ = 1 + 2 max 𝔰_♭ over the run's grid (`levelX.py` line 1118), and the widened level-6 grid reaches 10⁻³
    against G0w's 10⁻⁴ (log₁₀(1.002/1.0002) = 0.0008, deduced); at level 4 both grids reach 10⁻² and C_P⁰ does not rise;
  - **C₁ by 0.0002 and the entry by 0.0005, only with the least factors** (`D`, `B`; not `A`): the program puts one
    bound h on 𝔰₁ into 𝔨_♯(h), (1 − h)⁻¹ and 𝔨_tr for every row, HMAX = min(c_\*κ_m/2, the largest cap over the pairs)
    (`levelX.py` line 652), and the least factors raise it 3.8-fold (7.6 × 10⁻⁴ against 2.0 × 10⁻⁴ at level 6 seed 1
    D_A, records `krr.HMAX`) whichever 𝔰₁ a row takes; with h the row's own 𝔰₁ the rise is nil at 𝔰₁ = 𝔰₁^v (deduced).
  Both are conservative; together they cost the new optimum at most about 0.001 decade (deduced), and they are why
  P-GRD22 on the widened grids (`A`'s mode v) is G0w's headline less 0.001 at level 6 (§G0x.4). Every target rises.

---

## G0x.0 The headline (computed)

All four changes on (`P23TH`, `P23FREE`, `P23SB`, `P23REC`; record `_vB_w5m`, the run's own rule), G0w's headline
settings, the 𝔰₁ grid below; gains on G0w's headline (`g0w/_vH_w5`), and the writer's figure (`p23n/_vq_d_w5s`, record)
beside it:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, thm:tl5-hftheta** | **−26.790 (+0.754)** | **−24.580 (+0.732)** | **−35.870 (+0.603)** | **−31.111 (+0.793)** |
| the writer's (record) | −26.790 (+0.754) | −24.598 (+0.714) | −35.891 (+0.582) | −31.132 (+0.772) |
| mine less the writer's | 0.000 | +0.018 | +0.021 | +0.021 |
| **level 4, thm:tl5-hftheta4** | **−20.588 (+0.160)** | **−19.544 (+0.021)** | **−27.251 (+0.562)** | **−24.096 (+0.537)** |
| the writer's (record) | −20.588 (+0.161) | −19.544 (+0.022) | −27.251 (+0.561) | −24.096 (+0.536) |
| mine less the writer's | 0.000 | 0.000 | 0.000 | 0.000 |

- **On the same grids P-GRD22 gives** (computed, `A`'s mode v: P-GRD22's thresholds with the widened 𝔰_♭ grid and my x
  grid) −27.545 / −25.313 / −36.473 / −31.904 at level 6 and **−20.678 / −19.566 / −27.812 / −24.632** at level 4. At
  level 4 seed 1 D_A the widened 𝔰_♭ grid is worth **+0.071 under P-GRD22 itself**: 𝔰_♭ = 3 × 10⁻⁴ lets 𝔰₁^v = 𝔰₀/2 rise
  past G0w's 5.0 × 10⁻⁵ (𝔰_♭/2 at 10⁻⁴) to the cap 𝔰_θ = 5.90 × 10⁻⁵ (G0w's price "𝔰_♭ freed", +0.071, record). So
  **what P-GRD23 itself adds, on the same grids, is +0.755 / +0.733 / +0.603 / +0.793 at level 6 and +0.089 / +0.021 /
  +0.562 / +0.537 at level 4**; at level 6 the widened grid costs 0.001 in D_A instead (§G0x.0's checks: 𝔤₁).
- **The 𝔰₁ grid.** 𝔰₁ is free in (0, min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ))] with 𝔵^z = 𝔰₁ (5/8)(1 − 𝔰₁)⁻¹ sup k₃ < 1; the program
  takes, at every (μ, pair, 𝔰_♭, θ), the candidates min(cap, x/((5/8) sup k₃ + x)) for the 37 x levels 0, 0.005, 0.01,
  0.02, …, 0.1 (step 0.01), 0.12, 0.14, 0.17, 0.2, 0.25, …, 0.95 (step 0.05), 0.96, 0.97, 0.98, 0.99, 0.995, 0.999, so
  that where the cap does not bind 𝔵^z equals the level. The optimum:

  | | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
  |---|---|---|---|---|
  | level 6: 𝔰₁ (𝔵^z) | 2.267 × 10⁻⁴ (0.924) | 1.068 × 10⁻⁴ (0.990) | 1.383 × 10⁻⁴ (0.999) | 3.392 × 10⁻⁵ (0.999) |
  | what stops it | the cap 𝔰_(θ,Θ) | interior: ϱ | the grid's top | the grid's top |
  | level 4: 𝔰₁ (𝔵^z) | 7.003 × 10⁻⁵ (0.120) | 1.418 × 10⁻⁵ (0.120) | 1.736 × 10⁻⁴ (0.610) | 4.920 × 10⁻⁵ (0.800) |
  | what stops it | interior: the closing | interior: the closing | the cap 𝔰_(θ,Θ) | interior: ϱ (its ε part) |

  - At level 6 seed 1 D\* and seed 2 D\* the optimum is at the top of the grid: the target follows log₁₀ 𝔰₁ and 𝔰₁ ≈
    x/((5/8) sup k₃) (sup k₃ ≈ 10⁴), so the supremum is approached as 𝔵^z → 1 and what is left above 0.999 is at most
    log₁₀(1/0.999) = 0.0004 (deduced). The cap is 1.736 × 10⁻⁴ / 5.207 × 10⁻⁵, above 𝔰₁ by 0.10 / 0.19 decade, so it is
    not reached.
  - At level 6 seed 2 D_A the optimum is interior, at 𝔵^z = 0.99: the parts with ϱ keep 𝔵^z (lem:tl5-hftheta-rec), so
    ϱ's 𝔰_\* part carries (1 − 𝔵^z)⁻¹, and ϱ (−24.303) is 0.28 above f there; at 0.995 it falls by log₁₀ 2 = 0.30, below
    f (deduced). The balance between 0.99 and 0.995 is worth less than log₁₀(0.995/0.99) = 0.002 (deduced).
  - At level 4 D_A the closing binds and falls as 𝔰₁ rises: the cap (7.556 × 10⁻⁵ / 2.267 × 10⁻⁵) is allowed and gives
    less (§G0x.4: the old choice 𝔰₁^v reaches the cap at seed 1 and gives −20.605); the optimum is the x level 0.12 at
    both seeds. With S_F halved in the closing (§G0x.3) the optimum moves up to the cap at seed 1 (x 0.14) and to x 0.17
    at seed 2, which shows that the closing is what holds 𝔰₁ down.
  - At level 4 seed 1 D\* 𝔰₁ stops at the cap 𝔰_(θ,Θ) = 1.736 × 10⁻⁴ (𝔵^z 0.61); at seed 2 D\* the optimum is x = 0.80,
    the cap 5.207 × 10⁻⁵ is 0.025 decade above it, and ϱ (−24.057, by ε) is 0.04 above f; with ε's coefficient of ϱ
    halved (§G0x.3) the optimum moves to x 0.85 and the cap, so it is ϱ's ε part that holds 𝔰₁ there.
  - **The optimum is interior in 𝔰₁ at level 4 D_A, at level 4 seed 2 D\* and at level 6 seed 2 D_A**; it is at the cap
    at level 6 seed 1 D_A and level 4 seed 1 D\*, and at the grid's top (the supremum, 𝔵^z → 1) at level 6 D\*. Every
    optimum is admissible in def:tl5-hftheta-constants as the program records it: 𝔰₁ ≤ min(𝔰_♭, c_\*κ_m/2, 𝔰_(θ,Θ)) with
    𝔰_(θ,Θ) recomputed from the least factors (`capvn`), and 𝔵^z < 1 (`sumX.py`, computed).
- **The writer's figures.** At level 4 and at level 6 seed 1 D_A mine are the writer's to the last digit (and at level 6
  seed 1 D_A in every one of the 3,965 numeric leaves the two records share, `cmpall.py`, computed). The writer's
  level-4 gains are 0.001 higher at three cases from rounding: the writer subtracted rounded targets (−20.588 + 20.749 =
  0.161), and the targets themselves give +0.1604 / +0.0212 / +0.5618 / +0.5366. **The three differences at level 6
  (+0.018 / +0.021 / +0.021) are the x grid**: the writer's ended at 0.95 and its optimum was there in those three
  cases, mine goes on to 0.999; the gain is log₁₀ of the ratio of the x levels, log₁₀(0.99/0.95) = 0.018 and
  log₁₀(0.999/0.95) = 0.022 (deduced, against +0.0178 / +0.0215 / +0.0212 computed), as the writer deduced ("at most
  +0.022 more as 𝔵^z → 1", record). They are not a fault in the writer's program or figures.

## G0x.1 What binds afterwards (computed)

At the headline's optimum: which of 𝔰_\* and the closing sets f and how far the other is (decades), the lead of 𝔰_\*'s
θ-weighted supremum (its three entries: C_P⁰, C₁ and the entry, 𝔐^(2) at level 6, 𝔨_rec at level 4), the term that binds
𝔰₁, 𝔵^z, and the parameters.

| level 6 | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| f set by | 𝔰_\*; closing 2.86 away | 𝔰_\*; closing 2.15 | 𝔰_\*; closing 4.84 | 𝔰_\*; closing 4.50 |
| lead of 𝔰_\* | C_P⁰ by 0.012 over 𝔐^(2) | C_P⁰ by 0.001 | 𝔐^(2) by 0.048 over C_P⁰ | 𝔐^(2) by 0.050 |
| C₁ below the second | 0.243 | 0.259 | 0.249 | 0.288 |
| 𝔰₁ bound by; 𝔵^z | 𝔰_(θ,Θ); 0.924 | interior (ϱ); 0.990 | the grid's top; 0.999 | the grid's top; 0.999 |
| ϱ (by) above f | 1.83 (𝔰_\*) | 0.28 (𝔰_\*) | 3.96 (𝔰_\*) | 1.68 (𝔰_\*) |
| pair; 𝔰_♭; split; route | 0.0056 / 0.03; 3 × 10⁻⁴; 0.999; r | 0.0056 / 0.03; 3 × 10⁻⁴; 0.999; r | 0.0043 / 0.1; 3 × 10⁻⁴; 0.999; r | 0.0013 / 0.03; 10⁻⁴; 0.999; r |

| level 4 | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| f set by | the closing; 𝔰_\* 0.04 away | the closing; 𝔰_\* 0.01 | 𝔰_\*; closing 0.01 | 𝔰_\*; closing 0.16 |
| lead of 𝔰_\* | C_P⁰ by 0.061 over 𝔨_rec | C_P⁰ by 0.056 | 𝔨_rec by 0.025 over C_P⁰ | 𝔨_rec by 0.047 |
| C₁ below the second | 0.216 | 0.229 | 0.262 | 0.291 |
| 𝔰₁ bound by; 𝔵^z | interior (the closing); 0.120 | interior (the closing); 0.120 | 𝔰_(θ,Θ); 0.610 | interior (ϱ's ε); 0.800 |
| ϱ (by) above f | 0.41 (ε) | 0.25 (ε) | 0.17 (ε) | 0.04 (ε) |
| pair; 𝔰_♭; θ; split; route | 0.0019 / 0.01; 10⁻⁴; 0.6875; 0.99; s | 0.00056 / 0.003; 10⁻⁴; 0.6875; 0.999; s | 0.0043 / 0.1; 3 × 10⁻⁴; 0.75; 0.95; s | 0.0013 / 0.03; 10⁻⁴; 0.8125; 0.95; s |
| log₁₀ S_F | 14.57 | 13.55 | 20.67 | 17.52 |

- **Level 6: 𝔰_\* binds in all four**, the closing 2.2–4.8 decades away, as on G0w's headline (3.1–6.0 there; the
  closing comes 0.9–1.1 decade nearer because 𝔰₁ is larger). The lead is G0w's: C_P⁰ in D_A, now by only 0.012 / 0.001
  over 𝔐^(2) (G0w: 0.025 / 0.021), and 𝔐^(2) in D\*, by 0.048 / 0.050 (G0w: 0.043 / 0.046); C₁ stays 0.24–0.29 below the
  second. **So at level 6 the two entries pay only together** (§G0x.3).
- **Level 4: the closing binds in D_A and 𝔰_\* in D\***, as on G0w's headline and as the writer says; but 𝔰_\* is now
  only 0.04 / 0.01 decade away in D_A, and the closing 0.01 / 0.16 in D\*: **at level 4 both sides are within 0.16
  decade of binding in every case.** C_P⁰ leads in D_A (by 0.061 / 0.056 over 𝔨_rec), 𝔨_rec in D\* (by 0.025 / 0.047).
- **What binds 𝔰₁ is not one term**: the new cap 𝔰_(θ,Θ) at level 6 seed 1 D_A and level 4 seed 1 D\*; nothing at level
  6 D\* (the supremum 𝔵^z → 1, 0.0004 left); and elsewhere something outside the definition: the closing (level 4 D_A)
  or ϱ (level 6 seed 2 D_A through (1 − 𝔵^z)⁻¹ in ϱ's 𝔰_\* part; level 4 seed 2 D\* through ϱ's ε part). Neither 𝔰_♭ nor
  c_\*κ_m/2 binds anywhere: 𝔰_♭ is above 𝔰₁ by 0.12–0.85 decade and c_\*κ_m/2 by 0.40–2.12.
- **ϱ is not the stricter side anywhere**: f is below ϱ by 0.04–0.41 at level 4 and 0.28–3.96 at level 6 (§G0x.2).

## G0x.2 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4); **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3
  at level 4), as in S-RULE §1 and §G0w.2. Figures are log₁₀ at the max-min optimum of each case (the headline run, all
  four changes), **in the program's convention**: one tenth is the same figure minus 1. RIG-S1's honest residual
  conversion is not attempted.

**Level 4, P-GRD23's constants (thm:tl5-hftheta4: route (𝔰); P-GRD22's settings as in G0w's headline; 𝔰₁ free):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | 𝔵^z | 𝔰₁ | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds: 𝔯; 𝔰_\*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.59** | **−20.18** | f, by 0.41 | **−21.59; −21.18** | 10⁻⁵ | 0.12 | 7.00 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 11/16 | 0.99; 10^−17.7 | the closing (𝔰_\* 0.04 away) | ε (−18.73; −14.58) |
| **(2, D\*)** | **−24.10** | **−24.06** | f, by 0.04 | **−25.10; −25.06** | 3 × 10⁻⁶ | 0.80 | 4.92 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.4 | 𝔰_\* (closing 0.16 away) | ε (−21.33; −17.13) |
| **(1, D\*)** | **−27.25** | **−27.08** | f, by 0.17 | **−28.25; −28.08** | 10⁻⁶ | 0.61 | 1.74 × 10⁻⁴ | 0.0043; 0.1 | 3 × 10⁻⁴; ¾ | 0.95; 10^−19.3 | 𝔰_\* (closing 0.01 away) | ε (−24.71; −17.98) |
| (2, D_A) | −19.54 | −19.30 | f, by 0.25 | −20.54; −20.30 | 3 × 10⁻⁵ | 0.12 | 1.42 × 10⁻⁵ | 0.00056; 0.003 | 10⁻⁴; 11/16 | 0.999; 10^−17.4 | the closing (𝔰_\* 0.01 away) | ε (−17.91; −14.16) |
| (G0w, P-GRD22: f/10; ϱ/10) | (−21.75; −21.67 / −25.63; −25.34 / −28.81; −28.39 / −20.57; −20.46, in this order) | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1 and the 𝔯 budget 10⁻³. These four rows replace Appendix C's
targets, which are G0w's (proofs/P-APPC2.md:1236–1243; §G0x.8).

**Level 6, P-GRD23 (thm:tl5-hftheta), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | 𝔵^z | 𝔰₁ | split; η₀ | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−26.79** | **−24.96** | f, by 1.83 | **−27.79; −25.96** | 10⁻⁵ | 0.924 | 2.27 × 10⁻⁴ | 0.999; 10^−20.8 | 𝔰_\* (closing 2.86 away) | 𝔰_\*'s ϱ term (−22.16; −23.60) |
| **(2, D\*)** | **−31.11** | **−29.43** | f, by 1.68 | **−32.11; −30.43** | 3 × 10⁻⁶ | 0.999 | 3.39 × 10⁻⁵ | 0.999; 10^−23.3 | 𝔰_\* (4.50) | 𝔰_\* (−25.39; −26.64) |
| **(1, D\*)** | **−35.87** | **−31.91** | f, by 3.96 | **−36.87; −32.91** | 10⁻⁶ | 0.999 | 1.38 × 10⁻⁴ | 0.999; 10^−24.0 | 𝔰_\* (4.84) | 𝔰_\* (−30.72; −28.42) |
| (2, D_A) | −24.58 | −24.30 | f, by 0.28 | −25.58; −25.30 | 3 × 10⁻⁵ | 0.990 | 1.07 × 10⁻⁴ | 0.999; 10^−19.8 | 𝔰_\* (2.15) | 𝔰_\* (−20.49; −23.51) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **The new targets** (f/10; ϱ/10, program's convention, computed), against G0w's (record):

  | case | G0w | **G0x** | f moves; ϱ moves |
  |---|---|---|---|
  | (1, D_A) | −21.75; −21.67 | **−21.59; −21.18** | +0.16; +0.49 |
  | (2, D\*) | −25.63; −25.34 | **−25.10; −25.06** | +0.54; +0.28 |
  | (1, D\*) | −28.81; −28.39 | **−28.25; −28.08** | +0.56; +0.31 |
  | (2, D_A) | −20.57; −20.46 | **−20.54; −20.30** | +0.02; +0.16 |

- **At level 4 f is the stricter in all four cases**, by 0.41 / 0.04 / 0.17 / 0.25 (the order of the table), and **ϱ
  binds nowhere**. ϱ is ε's in every case; 𝔯's bound is 1.4–2.7 decades away and 𝔰_\*'s 5.1–9.1. **f is bounded by the
  closing in D_A** (𝔰_\* 0.04 / 0.01 away) **and by 𝔰_\* in D\*** (the closing 0.16 / 0.01 away).
- **ϱ against G0w** rises by +0.49 / +0.28 / +0.31 / +0.16 and f by +0.16 / +0.54 / +0.56 / +0.02: ϱ is ε's, which rises
  with the margin as f does; at (1, D\*) the optimum also moved the split down (0.95, from G0w's 0.99), which raises ϱ
  by log₁₀(0.05/0.01) = 0.70 and lowers f by log₁₀(0.95/0.99) = 0.018 (deduced); the other three keep G0w's split.
- **The split is near its balance everywhere**: refining its grid at the optimum's other parameters (f moves by
  log₁₀(sp′/sp) and ϱ by log₁₀((1 − sp′)/(1 − sp)), deduced) balances f and ϱ at sp = 0.9961 / 0.9541 / 0.9659 / 0.9994
  and adds +0.003 / +0.002 / **+0.007** / +0.000; so "the split refined where ϱ binds" has no case to act on at level 4,
  and gives at most +0.007 (seed 1 D\*, deduced; not run).
- **At level 6 ϱ falls** (−24.96 / −29.43 / −31.91 / −24.30 against G0w's −24.50 / −27.37 / −29.96 / −23.18): it is
  𝔰_\*'s ϱ term, and the parts with ϱ keep 𝔵^z (lem:tl5-hftheta-rec), so the large 𝔵^z of the new optimum (0.92–0.999)
  enters it through (1 − 𝔵^z)⁻¹. f stays below it, by 0.28–3.96 (G0w: 2.1–6.5); at seed 2 D_A this is what holds 𝔰₁
  interior (§G0x.0). The split does not move it.
- **The split trade at level 4** (deduced, from the rule's formulas at the optimum's other parameters, as in §G0w.2):

| split sp (f; ϱ) | 0.999 | 0.99 | 0.95 | 0.9 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −20.58; −21.18 | **−20.59; −20.18** | −20.61; −19.48 | −20.63; −19.18 | −20.68; −18.87 | −20.74; −18.73 | −20.89; −18.73 |
| (2, D\*) | −24.07; −25.76 | −24.08; −24.76 | **−24.10; −24.06** | −24.12; −23.76 | −24.17; −23.45 | −24.23; −23.28 | −24.37; −23.06 |
| (1, D\*) | −27.23; −28.78 | −27.23; −27.78 | **−27.25; −27.08** | −27.27; −26.78 | −27.33; −26.48 | −27.38; −26.30 | −27.53; −26.08 |
| (2, D_A) | **−19.54; −19.30** | −19.55; −18.30 | −19.57; −17.91 | −19.59; −17.91 | −19.64; −17.91 | −19.70; −17.91 | −19.84; −17.91 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy about 1.45 decades of ϱ for 0.15
  of f at seed 1 D_A (0.99 → 0.7; ϱ then stops at 𝔯's bound, −18.73), 1.0 decade for 0.27 at seed 2 D\* (0.95 → 0.5) and
  1.0 decade for 0.28 at seed 1 D\* (the same); at seed 2 D_A ϱ stops at 𝔯's bound, −17.91, from sp 0.95 on, so there
  the split buys ϱ only up to 1.4 decades (0.999 → 0.95, for 0.03 of f).
- At level 6 ϱ is 𝔰_\*'s ϱ term and does not depend on the split; f falls by log₁₀(sp/0.999).

## G0x.3 Prices for round 24, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with all four changes in force as in the headline (`_vB_w5m`), at the
headline's μ (§G0x.6: a lower bound where the price would move μ). G0w's switches: `G0S_C1K=0.5` (C₁^(υ,j)(ΓB), wherever
it enters: in 𝔐^(2) at level 6, in 𝔨_rec^j at level 4), `G0S_C1E=0.5` (the one-word C₁), `G0T_CP0S=0.5` (C_P⁰ wherever
it enters), `G0S_KS=0.5` (𝔨_rec, every factor at p), `G0N_CAPF=2` (the cap of every pair doubled: 𝔰_(θ,Θ) × 2, and with
it HMAX); S_F ÷ 2 in the closing and ε's coefficient of ϱ ÷ 2 are the modes `sf` and `cv` of the headline run (§G0x.0),
which act only in the rule. "After it" is what binds and the lead of 𝔰_\*'s θ-weighted supremum at the new optimum.

**Level 6** (against the headline, §G0x.0):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **C₁^(υ,j)(ΓB) ÷ 2** (in 𝔐^(2)) | 0.000 (deduced: C_P⁰ leads) | 0.000 (deduced) | ≈ +0.048 (deduced: the lead's margin) | ≈ +0.050 (deduced) |
| **C_P⁰ ÷ 2** | ≈ +0.012 (deduced: the margin) | ≈ +0.001 (deduced) | 0.000 (deduced: 𝔐^(2) leads) | 0.000 (deduced) |
| **C₁^(υ,j)(ΓB) and C_P⁰ ÷ 2 together** | **+0.255** | **+0.260** | **+0.289** | **+0.287** |
| after it | 𝔰_\*; C₁ leads by 0.041 over 𝔐^(2), C_P⁰ 0.005 below; 𝔰₁ still at the cap | 𝔰_\*; C₁ by 0.018 over 𝔐^(2), C_P⁰ 0.023 below; ϱ 0.017 above f | 𝔰_\*; 𝔐^(2) leads by 0.009 over C₁, C_P⁰ 0.052 below | 𝔰_\*; 𝔐^(2) by 0.051 over C₁, C_P⁰ 0.013 below |
| **C₁ (one word) ÷ 2** | 0.000 (deduced: C_P⁰ leads) | 0.000 (deduced) | not run (about +0.005 expected, as at seed 2) | **+0.005** (𝔐^(2) still leads, by 0.045 over C_P⁰) |
| **𝔰_(θ,Θ) × 2** | **+0.034** (𝔰₁ to the grid's top, 𝔵^z 0.999; ϱ then 0.13 above f; C_P⁰ leads by 0.011) | — (𝔰₁ interior) | — (the grid's top) | — (the grid's top) |
| **S_F ÷ 2** (mode sf) | **0.000** (closing 3.16 away) | **0.000** | **0.000** | **0.000** |
| **ε's coefficient of ϱ ÷ 2** (mode cv) | **0.000** | **0.000** | **0.000** | **0.000** |

**Level 4** (against the headline; thm:tl5-hftheta4):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **C₁^(υ,j)(ΓB) ÷ 2** (in 𝔨_rec^j) | **+0.006** (through S_F: log₁₀ S_F 14.57 → 14.56) | **+0.055** (through S_F: 13.55 → 13.42) | **+0.025** | **+0.047** |
| after it | the closing (𝔰_\* 0.04); C_P⁰ leads by 0.277 over C₁ | the closing (𝔰_\* 0.02); C_P⁰ by 0.285; x 0.14 | 𝔰_\* (closing 0.05); C_P⁰ leads by 0.262 over C₁ | 𝔰_\* (closing 0.20); C_P⁰ by 0.244 over 𝔨_rec |
| **𝔨_rec ÷ 2** (every factor at p) | **+0.006** (as C₁^(υ,j) ÷ 2) | **+0.055** (the same) | **+0.025** (the same) | **+0.047** (the same) |
| **C_P⁰ ÷ 2** | **+0.013** | **+0.004** | 0.000 (deduced: 𝔨_rec leads) | 0.000 (deduced) |
| after it | the closing (𝔰_\* 0.02); 𝔨_rec leads by 0.215 over C₁; ϱ 0.009 above f | the closing (𝔰_\* 0.06); 𝔨_rec by 0.229 | | |
| **C₁^(υ,j) and C_P⁰ ÷ 2 together** | not run | not run | **+0.142** | **+0.292** |
| after it | | | the closing (𝔰_\* 0.02); C₁ leads by 0.009 over 𝔨_rec, C_P⁰ 0.030 below; 𝔰₁ interior (x 0.45) | 𝔰_\* (closing 0.02); 𝔨_rec by 0.046 over C₁, C_P⁰ 0.010 below; ϱ 0.04 above f |
| **S_F ÷ 2** (mode sf) | **+0.077** | **+0.109** | **0.000** | **0.000** |
| after it | 𝔰_\* (closing 0.02); 𝔰₁ to the cap | the closing (𝔰_\* 0.05); x 0.17 | closing 0.13 away | closing 0.31 away |
| **ε's coefficient of ϱ ÷ 2** (mode cv) | **+0.001** | **+0.002** | **+0.003** | **+0.023** (𝔰₁ to the cap) |
| **S_M ÷ 2** (not run) | ≥ +0.077 (deduced from mode sf: S_M the larger part) | ≥ +0.109 (deduced, the same) | — (𝔰_\* binds) | — (𝔰_\* binds) |
| **𝔰_(θ,Θ) × 2** | — (𝔰₁ interior) | — | **+0.141** (the pair moves to 0.0013 / 0.03, 𝔰₁ 1.04 × 10⁻⁴ interior at x 0.60, split 0.99; 𝔰_\*, closing 0.24; 𝔨_rec leads by 0.024) | — (𝔰₁ interior, 0.025 below the cap) |

- **At level 6 the entries pay only together**, as in G0w: C_P⁰ leads 𝔰_\*'s supremum in D_A by 0.012 / 0.001 and 𝔐^(2)
  in D\* by 0.048 / 0.050, so either lever alone pays at most that margin (deduced; G0w's computed singles equalled the
  margins to 0.005), and **both halved together pay +0.255 / +0.260 / +0.289 / +0.287** (computed; G0w: +0.263 / +0.270
  / +0.289 / +0.287), after which C₁ (D_A) or 𝔐^(2)'s other parts (D\*) lead within 0.009–0.051 and C_P⁰ is 0.005–0.052
  below. The next ceiling after both is therefore the one-word C₁ in D_A and 𝔐^(2) in D\*.
- **The one-word C₁ is a small part of 𝔐^(2)**: halving it at level 6 seed 2 D\* pays +0.005 (computed), and 𝔐^(2) still
  leads C_P⁰ by 0.045 after it, so the one word is not what holds 𝔐^(2) up. In D_A it cannot pay while C_P⁰ leads
  (deduced).
- **𝔰_(θ,Θ) × 2 pays +0.034 at level 6 seed 1 D_A**, the only level-6 case where the cap binds: 𝔰₁ then goes to the
  grid's top (𝔵^z 0.999), log₁₀(2.45 / 2.267) = 0.034 (deduced, = computed); ϱ, which keeps 𝔵^z, comes to 0.13 above f.
  Elsewhere at level 6 the cap does not bind and doubling it pays nothing (deduced).
- **At level 4 the levers are different in D_A and D\***:
  - in D_A the closing binds: **S_F ÷ 2 pays +0.077 / +0.109** (computed, mode sf), C_P⁰ ÷ 2 +0.013 / +0.004 (it reaches
    the closing within 0.02–0.06), and C₁^(υ,j) ÷ 2 or 𝔨_rec ÷ 2 +0.006 / +0.055, through S_F (𝔨_rec enters 𝔎); so the
    next ceiling in D_A is S_F;
  - in D\* 𝔰_\* binds with 𝔨_rec leading: **C₁^(υ,j)(ΓB) ÷ 2 = 𝔨_rec ÷ 2 pays +0.025 / +0.047** (to C_P⁰), and **with
    C_P⁰ ÷ 2 as well +0.142 / +0.292**, after which the closing binds at seed 1 (0.02) and 𝔨_rec leads again at seed 2
    (0.046 over C₁); **𝔰_(θ,Θ) × 2 pays +0.141 at seed 1 D\*** (the cap binds there; the optimum moves to the pair
    (0.0013, 0.03), where the doubled cap buys 𝔰₁ more cheaply in η), and nothing at seed 2 (𝔰₁ interior).
  - the parts with ϱ: ε's coefficient of ϱ ÷ 2 pays +0.001 / +0.002 / +0.003 / **+0.023** (seed 2 D\*, where ϱ's ε part
    holds 𝔰₁ below the cap; 𝔰₁ then reaches it); at level 6 nothing (ϱ is 𝔰_\*'s ϱ term, 0.28–3.96 above f).
- **SCOPE-D's direction-resolved step with 𝔨_γ** (+0.08 to +0.14, record; 𝔨_γ 0.34–0.37 of 𝔨₁): on the new optimum a
  lever on C₁^(υ,·)(ΓB) alone is capped by the next entry, not by its factor: it pays 0.000 at level 6 D_A, the margin ≈
  0.05 at level 6 D\*, +0.006 / +0.055 at level 4 D_A (through S_F) and +0.025 / +0.047 at level 4 D\*, and a factor
  0.34–0.37 in place of ½ pays the same wherever C_P⁰ caps it (deduced). So SCOPE-D's +0.08 to +0.14 is reached on the
  new optimum only with C_P⁰ lowered as well (both ÷ 2: +0.26–0.29 at level 6, +0.14 / +0.29 at level 4 D\*).
- **What leads now, case by case** (the largest single lever priced): level 6 D_A, C_P⁰ with C₁^(υ)(ΓB) (only together:
  +0.26), and the cap at seed 1 (+0.034); level 6 D\*, 𝔐^(2) with C_P⁰ (only together: +0.29); level 4 D_A, the
  closing's sum, S_M (at least +0.08 / +0.11, deduced) and S_F (+0.08 / +0.11); level 4 seed 1 D\*, the cap 𝔰_(θ,Θ)
  (+0.14) and C₁^(υ)(ΓB) with C_P⁰ (+0.14); level 4 seed 2 D\*, C₁^(υ)(ΓB) with C_P⁰ (+0.29).
- **S_M, which G0w's levers do not reach, is the larger part of the closing's sum at level 4 D_A**: at the headline
  log₁₀ S_F = 14.572 / 13.550 and log₁₀ S_M = 14.671 / 13.640 (computed, the records' entries; their sums 14.925 /
  13.898 are the writer's, P-GRD24 §3, record), so S_M leads by 0.099 / 0.090. Halving S_M lowers the sum by 0.142 /
  0.140 at the headline's parameters, against 0.109 / 0.110 for S_F ÷ 2. The two enter only through their sum, in B_Θ =
  η_Θ⁻¹ (S_F^Θ + S_M^Θ) and so in Y_Θ, and at fixed parameters the target does not fall as B_Θ falls. At the parameters
  where S_F ÷ 2 found its optimum, S_M still exceeds the whole S_F, by 0.065 / 0.087 (computed, mode sf's record), so
  halving S_M there gives a smaller B_Θ than halving S_F, and **S_M ÷ 2 pays at least +0.077 / +0.109** (deduced; not
  run). S_M = μ⁻² ∫ m_t [𝔨₂]_t dt (def:tl5-hf4-constants, 87:4990) carries 𝔨₂ and not 𝔨₁. In D\* S_F is the larger part,
  by 0.032 / 0.165, and 𝔰_\* binds.
- **The distance to 𝔰_\* is not a cap on a closing lever.** In D_A 𝔰_\* is only 0.045 / 0.006 away at the headline, yet
  S_F ÷ 2 paid +0.077 / +0.109 (computed), because the optimum moves: 𝔰₁ rises to the cap at seed 1 and x to 0.17 at
  seed 2, which relaxes 𝔰_\* as the closing relaxes.

## G0x.4 Each change alone, and in pairs (computed, except where marked deduced)

On the headline's settings and grids (the widened 𝔰_♭ grid and my x grid in every row). **t**: the thresholds
(lem:tl5-hftheta-small, eq:tl5-hftheta-s1: 𝔰₁ free with the cap 𝔰_♭, changes 1 and 4; `P23FREE P23SB`); **r**: the
recursion with 𝔵^ψ in X^Θ (lem:tl5-hftheta-rec, change 2; `P23REC`); **f**: the least factors (lem:tl5-hftheta-quasi,
change 3; `P23TH`). Without t, 𝔰₁ = 𝔰₁^v (P-GRD22's thresholds, with 𝔰_θ formed from whichever factors are in force).
Runs `A` (t; its mode v: P-GRD22 on the widened grids), `D` (t f; mode v: f), `B` (t r f; mode v: r f).

| target (gain on G0w) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, all three (t r f; the headline)** | **−26.790 (+0.754)** | **−24.580 (+0.732)** | **−35.870 (+0.603)** | **−31.111 (+0.793)** |
| t r f less the sum of t, r and f alone (deduced) | +0.289 | +0.243 | +0.266 | +0.294 |
| the thresholds alone (t) | −27.147 (+0.397) | −24.843 (+0.470) | −36.351 (+0.122) | −31.490 (+0.414) |
| the least factors alone (f) | −27.476 (+0.068) | −25.294 (+0.019) | −36.258 (+0.215) | −31.819 (+0.085) |
| the recursion alone (r) | not run (deduced 0.000) | not run (0.000) | not run (0.000) | not run (0.000) |
| t and f | −26.884 (+0.661) | −24.711 (+0.602) | −35.894 (+0.579) | −31.231 (+0.673) |
| r and f | −27.476 (+0.068) | −25.294 (+0.019) | −36.257 (+0.216) | −31.818 (+0.085) |
| P-GRD22 on the widened grids (none) | −27.545 (−0.001) | −25.313 (−0.001) | −36.473 (0.000) | −31.904 (0.000) |
| r on top of t f (deduced) | +0.093 | +0.130 | +0.024 | +0.120 |
| r on top of f (deduced) | 0.000 | 0.000 | +0.001 | 0.000 |
| f on top of t (deduced) | +0.264 | +0.132 | +0.457 | +0.259 |
| t on top of f; on top of r f (deduced) | +0.592; +0.686 | +0.583; +0.714 | +0.364; +0.388 | +0.588; +0.707 |
| 𝔰₁ (𝔵^z; what stops it): t | 1.96 × 10⁻⁴ (0.80; interior) | 5.90 × 10⁻⁵ (0.55; 𝔰_θ) | 4.53 × 10⁻⁵ (0.35; 𝔰_θ) | 2.89 × 10⁻⁵ (0.85; interior) |
| t f | 2.08 × 10⁻⁴ (0.85; interior) | 7.56 × 10⁻⁵ (0.70; 𝔰_(θ,Θ)) | 5.21 × 10⁻⁵ (0.40; 𝔰_(θ,Θ)) | 2.89 × 10⁻⁵ (0.85; interior) |
| t r f | 2.27 × 10⁻⁴ (0.92; 𝔰_(θ,Θ)) | 1.07 × 10⁻⁴ (0.99; ϱ) | 1.38 × 10⁻⁴ (0.999; top) | 3.39 × 10⁻⁵ (0.999; top) |
| f (𝔰₁ = 𝔰₁^v) | 3.98 × 10⁻⁵ (1/(4 sup k₃)) | 1.73 × 10⁻⁵ (the same) | 2.24 × 10⁻⁵ (the same) | 5.21 × 10⁻⁶ (𝔰_(θ,Θ)) |

- **At level 6 the three changes work only together.** The thresholds alone are worth +0.12 to +0.47: 𝔰₁ is freed from
  𝔰₀/2 and 1/(4 sup k₃), but stops at G0w's cap 𝔰_θ (seed 2 D_A, seed 1 D\*; +0.122 at seed 1 D\* is G0w's price "the
  thresholds × 2 and 𝔰_♭ freed", record) or, where the optimum moves to the largest pair (0.019, 0.1) or (0.0044, 0.1)
  whose cap no longer binds, at an interior 𝔵^z of 0.80–0.85: without r, X^Θ carries (1 − 𝔵^z)⁻¹, so a larger 𝔰₁ costs
  more there than it gains. **The least factors alone** are worth +0.02 to +0.22: with 𝔰₁ = 𝔰₁^v the new cap binds only
  where G0w's 𝔰_θ bound (seed 1 D\*: 𝔰₁^v up to 1/(4 sup k₃), +0.215, the writer's deduced +0.215, record), and
  elsewhere the factors let a smaller pair carry the same 𝔰₁^v at less cost in η (seed 1 D_A: the pair (0.0019, 0.01),
  +0.068). **The recursion alone is worth nothing**: on top of f it gives 0.000 in all four cases, since with 𝔰₁ = 𝔰₁^v
  𝔵^z ≤ 0.16, and nothing else in it depends on the factors (so r alone is 0.000 too, deduced; not run).
- **The pairs.** t with f is worth +0.58 to +0.67, more than t and f alone together by +0.11 to +0.24 (seed 1 D_A +0.661
  against +0.397 + 0.068): the factors raise the cap that stops t (f on top of t +0.13 to +0.46). r pays only on top of
  t (+0.02 to +0.13 on top of t f), where it lets 𝔵^z go from 0.40–0.85 to 0.92–0.999: it removes the (1 − 𝔵^z)⁻¹ that
  stops t f at an interior 𝔵^z (seed 1 D_A, seed 2 D\*) and lets the optimum move to a larger pair whose cap is larger
  (seed 2 D_A, seed 1 D\*). All three together exceed the sum of the three alone by +0.24 to +0.29.
- **P-GRD22 on the widened grids** is G0w's headline less 0.001 in D_A (the program's 𝔤₁ = 1 + 2 max 𝔰_♭ of the grid,
  §G0x.0's checks; C_P⁰ leads there) and G0w's exactly in D\*.

**Level 4** (the same rows; at seed 1 D_A P-GRD22 on the widened grids is already +0.071 over G0w, §G0x.0, so there the
interaction row is taken against that row rather than against G0w; elsewhere the two are equal):

| target (gain on G0w) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 4, all three (t r f; the headline)** | **−20.588 (+0.160)** | **−19.544 (+0.021)** | **−27.251 (+0.562)** | **−24.096 (+0.537)** |
| t r f less the sum of t, r and f alone, all against P-GRD22 on the widened grids (deduced) | +0.016 | +0.000 | +0.160 | +0.133 |
| the thresholds alone (t) | −20.678 (+0.071) | −19.563 (+0.002) | −27.806 (+0.007) | −24.400 (+0.232) |
| the least factors alone (f) | −20.605 (+0.144) | −19.547 (+0.018) | −27.417 (+0.395) | −24.461 (+0.171) |
| the recursion alone (r) | not run (deduced 0.000) | not run (0.000) | not run (0.000) | not run (0.000) |
| t and f | −20.589 (+0.160) | −19.545 (+0.021) | −27.277 (+0.536) | −24.104 (+0.528) |
| r and f | −20.605 (+0.144) | −19.546 (+0.019) | −27.417 (+0.395) | −24.461 (+0.172) |
| P-GRD22 on the widened grids (none) | −20.678 (+0.071) | −19.566 (0.000) | −27.812 (0.000) | −24.632 (0.000) |
| t alone; f alone, against that row (deduced) | +0.001; +0.073 | +0.002; +0.018 | +0.007; +0.395 | +0.232; +0.171 |
| r on top of t f (deduced) | 0.000 | 0.000 | +0.026 | +0.009 |
| r on top of f (deduced) | 0.000 | +0.001 | 0.000 | +0.001 |
| f on top of t (deduced) | +0.089 | +0.018 | +0.529 | +0.296 |
| t on top of f; on top of r f (deduced) | +0.016; +0.016 | +0.003; +0.002 | +0.141; +0.166 | +0.357; +0.365 |
| what binds at the optimum of t r f | the closing (𝔰_\* 0.045 away) | the closing (𝔰_\* 0.006) | 𝔰_\* (closing 0.012) | 𝔰_\* (closing 0.161) |
| 𝔰₁ (𝔵^z; what stops it): none | 5.90 × 10⁻⁵ (𝔰_θ) | 1.85 × 10⁻⁵ (1/(4 sup k₃)) | 4.46 × 10⁻⁵ (1/(4 sup k₃)) | 1.36 × 10⁻⁵ (𝔰_θ) |
| t | 5.90 × 10⁻⁵ (0.08; 𝔰_θ) | 1.42 × 10⁻⁵ (0.12; interior) | 4.53 × 10⁻⁵ (0.16; 𝔰_θ) | 4.53 × 10⁻⁵ (0.41; 𝔰_θ) |
| t f | 7.00 × 10⁻⁵ (0.12; interior) | 1.42 × 10⁻⁵ (0.12; interior) | 1.74 × 10⁻⁴ (0.42; 𝔰_(θ,Θ)) | 5.01 × 10⁻⁵ (0.45; interior) |
| t r f | 7.00 × 10⁻⁵ (0.12; the closing) | 1.42 × 10⁻⁵ (0.12; the closing) | 1.74 × 10⁻⁴ (0.61; 𝔰_(θ,Θ)) | 4.92 × 10⁻⁵ (0.80; ϱ's ε) |
| f (𝔰₁ = 𝔰₁^v) | 7.56 × 10⁻⁵ (𝔰_(θ,Θ)) | 1.85 × 10⁻⁵ (1/(4 sup k₃)) | 5.21 × 10⁻⁵ (𝔰_(θ,Θ)) | 1.74 × 10⁻⁵ (𝔰_(θ,Θ)) |

- **At level 4 the least factors carry most of the gain**, and the thresholds alone almost none except at seed 2 D\*: t
  alone pays +0.001 / +0.002 / +0.007 / +0.232 on the widened grids, f alone +0.073 / +0.018 / +0.395 / +0.171. In D_A
  the closing binds at every row with t (𝔰_\* 0.006–0.045 away), and 𝔰₁ stops inside the cap at 𝔵^z 0.12, the x level at
  which the closing and 𝔰_\* come closest: a larger 𝔰₁ costs the closing more through 𝔵^z than it gains on 𝔰_\*. So
  neither t nor r has room there, and f pays through the smaller pairs its factors allow ((0.00187, 0.01) at seed 1,
  (0.00056, 0.003) at seed 2, against G0w's (0.0057, 0.03) and (0.0019, 0.01)), at which the closing's sum S_F + S_M is
  lower by 0.046 / 0.013 decades (computed) and η = 1 − max(ϑ₁, ϑ₂) − 𝔯 is larger.
- **In D\* the three work together**, as at level 6: t with f pays +0.536 / +0.528 against +0.402 / +0.403 for the two
  alone, since the factors raise the cap that stops t (f on top of t +0.529 / +0.296; at seed 1 D\* 𝔰₁ goes from 4.53 ×
  10⁻⁵ to 1.74 × 10⁻⁴ at the same ϑ₂ = 0.1, ϑ₁ 0.0044 → 0.0043). r pays +0.026 / +0.009 on top of t f, by letting 𝔵^z
  rise from 0.42 / 0.45 to 0.61 / 0.80; at seed 1 the cap then stops 𝔰₁ and at seed 2 ϱ's part of ε does. All three
  exceed the sum of the three alone by +0.160 / +0.133 in D\* and by +0.016 / +0.000 in D_A.
- **The recursion alone is worth nothing at level 4 either**: 0.000 / +0.001 / 0.000 / +0.001 on top of f, where 𝔵^z ≤
  0.16 (deduced as at level 6; r alone not run).
- **P-GRD22 on the widened grids** is G0w's headline exactly at level 4 except at seed 1 D_A (+0.071, the widened 𝔰_♭,
  §G0x.0).

## G0x.5 The writer's figures against mine (computed, except where marked)

- **The writer's program is reproduced**: `levelH_rebuilt.py` = `p23n/levelH.py` byte for byte, and my headline run at
  level 6 seed 1 D_A with the writer's x grid (`hd`, `levelX.py`) gives the writer's `_vq_d_w5s` in all 3,965 numeric
  leaves the records share (difference 0, `cmpall.py`).
- **The headline** (§G0x.0): at level 4 and at level 6 seed 1 D_A the writer's targets are mine; at level 6 seed 2 D_A,
  seed 1 D\* and seed 2 D\* mine are higher by +0.018 / +0.021 / +0.021, which is my x grid going on from 0.95 to 0.999,
  as the writer deduced (at most +0.022). The writer's level-4 gains +0.161 / +0.022 / +0.561 / +0.536 are differences
  of rounded targets; unrounded they are +0.160 / +0.021 / +0.562 / +0.537.
- **The writer's levers at level 6 seed 1 D_A** (G0w's 𝔰_♭ grid, records `p23n/_vq_a_w5`, `_vq_b_w5`, `_vq_c_w5`): the
  term dropped alone +0.099 (𝔰₁ = 𝔰_♭/2 = 5.0 × 10⁻⁵, 𝔵^z 0.196), with the cap 𝔰_♭ +0.171 (𝔰₁ = 𝔰_θ = 5.90 × 10⁻⁵, 𝔵^z
  0.232), with the new cap +0.400 (𝔰₁ = 𝔰_♭ = 10⁻⁴, 𝔵^z 0.393). Each is log₁₀(𝔰₁/𝔰₁^v) with 𝔰₁^v = 3.98 × 10⁻⁵ (G0w's,
  1/(4 sup k₃)): log₁₀ 1.256 = 0.099, log₁₀ 1.482 = 0.171, log₁₀ 2.513 = 0.400 (deduced), as the writer says. On the
  widened grids the thresholds alone give +0.397 (computed, `A`): the optimum moves to the pair (0.019, 0.1) and 𝔰_♭ = 3
  × 10⁻⁴, whose old cap no longer binds, and 𝔰₁ stops at an interior 𝔵^z = 0.80 (§G0x.4).
- **The writer's "L6 without lem:tl5-hftheta-rec"** (`_vq_c_w5s`, record): −26.884 / −24.711 / −35.894, so the lemma
  gives +0.094 / +0.113 / +0.003. My `D` (t f) gives −26.884 / −24.711 / −35.894, the writer's to the last digit (its
  optimum is at 𝔵^z 0.85 / 0.70 / 0.40, inside the writer's x grid), and at seed 2 D\*, which the writer did not run,
  −31.231; so on my grid the lemma gives +0.093 / +0.130 / +0.024 / +0.120, the differences from the writer's being my x
  grid on the headline's side (+0.018 / +0.021 at seed 2 D_A and seed 1 D\*).
- **The writer's deduced upper figures** ("𝔰₁ alone at G0w's optimum", record): they are log₁₀ of the new 𝔰₁ over G0w's
  𝔰₁^v at G0w's pair (at G0w's ϑ₂; the program sets ϑ₁ from ϑ₂ by balancing the two caps, ϑ₁c₁ = ϑ₂c₂, so ϑ₁ moves by
  1–2 % with the factors), with the widened 𝔰_♭ grid, and I reproduce each from the records (deduced):
  - level 6 +0.756 / +0.640 / +0.583 / +0.583: log₁₀(2.267 × 10⁻⁴ / 3.98 × 10⁻⁵) = 0.756 (the new cap at ϑ₂ = 0.03 with
    𝔰_♭ = 3 × 10⁻⁴), log₁₀(7.556 × 10⁻⁵ / 1.729 × 10⁻⁵) = 0.640, log₁₀(5.207 × 10⁻⁵ / 1.359 × 10⁻⁵) = 0.583 and
    log₁₀(1.736 × 10⁻⁵ / 4.529 × 10⁻⁶) = 0.583, the new cap at G0w's pair each time: the least factors are 3.83–3.90
    times the old ones (c₁ 0.0404 against 0.0103, c₂ 0.00174 against 0.00045 at level 6 seed 1 D\*, `caps`, computed),
    so the cap ϑ₂c₂ rises by log₁₀ 3.83 = 0.583 at a fixed ϑ₂. Computed: +0.754 / +0.732 / +0.603 / +0.793. The first is
    the deduced figure less 0.002 (the larger 𝔰₁ costs a little in 𝔨_♯ and (1 − h)⁻¹); the other three exceed it because
    the optimum leaves G0w's pair: to (0.0056, 0.03) with 𝔰_♭ 3 × 10⁻⁴ at seed 2 D_A, (0.0043, 0.1) with 𝔰_♭ 3 × 10⁻⁴ at
    seed 1 D\*, (0.0013, 0.03) at seed 2 D\*, whose caps are larger.
  - "new cap alone with threshold kept 0 / 0 / +0.215 / +0.069": where G0w's cap 𝔰_θ bound (level 6 D\*) the new cap
    frees 𝔰₁^v up to 1/(4 sup k₃): log₁₀(2.235 × 10⁻⁵ / 1.359 × 10⁻⁵) = 0.216 and log₁₀(5.305 × 10⁻⁶ / 4.529 × 10⁻⁶) =
    0.069 (deduced; G0w's price 𝔰_θ × 2 gave +0.215 / +0.068, record). Computed (`D`'s mode v, f alone): +0.068 / +0.019
    / +0.215 / +0.085: equal at seed 1 D\*, and larger elsewhere because the optimum moves to a smaller pair, which the
    least factors let carry the same 𝔰₁^v at less cost in η ((0.0019, 0.01) at seed 1 D_A, (0.00056, 0.003) at seed 2
    D_A, (0.00013, 0.003) at seed 2 D\*); the writer's figures are for G0w's pair and say so.
  - level 4 "at most +0.10 / 0 / +0.59 / +0.49": the closing's distance on G0w's headline (0.10 at seed 1 D_A, 0.60 /
    0.49 in D\*; at seed 2 D_A the closing binds), or log₁₀(1.736 × 10⁻⁴ / 4.46 × 10⁻⁵) = 0.590 at seed 1 D\* where the
    cap is nearer. Computed: +0.160 / +0.021 / +0.562 / +0.537, exceeding the deduced figure at seed 1 D_A, seed 2 D_A
    and seed 2 D\* (the reader's three, n8). At seed 1 D_A most of the excess is the widened 𝔰_♭ grid, which is worth
    +0.071 under P-GRD22 itself (§G0x.0; computed, `A`'s mode v); on the same grid P-GRD23 adds +0.089, inside the
    deduced +0.10. At seed 2 D_A and seed 2 D\* the closing moves, since S_F moves with the optimum (log₁₀ S_F 13.55 /
    17.52 against G0w's 13.57 / 17.83).
- **The reader's nits on the writer's figures (R-P-GRD23 n6–n9)**: each is right as the records show it.
  - n6: G0w §G0w.3 gives the seed 1 D_A threshold figures with x ≤ 1/4 (0.196, 0.232) and flags only the others, where x
    reached 5/16 (record, read).
  - n7: the writer's level-6 widened runs set `G0V_SB=1e-3,3e-4,1e-4,1e-6` (`p23n/chain*.sh`, read), so 10⁻⁸ was
    dropped; harmless, as G0w's level-6 optima are at 10⁻⁴ (and with 𝔰₁ ≤ 𝔰_♭ = 10⁻⁸ no optimum can sit there). My runs
    use the same grid. Computed: P-GRD22 on this grid (`A`'s mode v) is G0w's headline exactly in D\* and less 0.001 in
    D_A, so dropping 10⁻⁸ costs nothing; but adding 10⁻³ does cost 0.0008 in D_A, where C_P⁰ leads, through the
    program's 𝔤₁ = 1 + 2 max 𝔰_♭ of the grid (§G0x.0's checks), in the writer's widened runs and in mine alike. A nit on
    the program, not on the writer's text.
  - n8: the exceedances are as the reader says, with the pairs it names; at level 4 there are three (above), and log₁₀
    S_F at seed 2 D_A is 13.55 against G0w's 13.57 (computed).
  - n9: the split 0.999 at level 4 seed 2 D_A is the first value of the grid (`SPL` starts at 0.999), as in G0w; my
    headline has it there too.

## G0x.6 Caveats

- **One μ per case.** Every run of mine is at G0w's optimum μ (also the writer's, on G0w's grids, in all eight cases).
  The writer's full-grid runs (record; their logs print a running best) put the larger μ of each grid 0.12–0.56 below
  the optimum; the smaller μ's own best is not printed. My headline differs from the writer's only by the x grid, whose
  extension adds log₁₀ of the ratio of x levels (≤ 0.022) wherever 𝔰_\* binds, so the optimum μ could move on the
  extended grid only if another μ of the grid were within 0.022 of the writer's optimum, which the records do not say
  (not computed). For the prices, a single μ gives a lower bound wherever the price would move the optimum μ (G0w saw
  this once, at level 4 seed 2 D\*).
- **Route (𝔰) bests at other μ.** My single-μ check records differ from G0w's in the bests of the rule's route-(𝔰) and
  θ-indexed sub-keys (`rule['1|-s']`, `rule['0.1|-s']`, `rule_th`), which in G0w's records come from other μ of the
  grid, and at level 4 seed 2 D\* in the face weights' candidate `TSW[1]`, which the program optimises at the middle μ
  of the run's grid (`mref`, `levelX.py` near line 898: 10⁻⁵ on G0w's four-value grid, 3 × 10⁻⁶ on mine): `c_frac` moves
  at 1.8 % of faces and the median CP ratio in the fifth decimal. No constant at any optimum moves, and every target is
  G0w's to the last digit.
- **The supremum in 𝔰₁ at level 6 D\*** is approached, not reached: the optimum is at the grid's top 𝔵^z = 0.999, and
  what is left is ≤ 0.0004 (deduced).
- **Two uniform bounds of the program** cost the new optimum up to about 0.001 decade (§G0x.0's checks): 𝔤₁ = 1 + 2 max
  𝔰_♭ of the grid (the widened level-6 grid reaches 10⁻³; 0.0008 on C_P⁰, which leads at level 6 D_A), and HMAX, the
  largest cap over the pairs, in 𝔨_♯, (1 − h)⁻¹ and 𝔨_tr (≤ 0.0005 on the entry). Both are on the safe side; I did not
  change them.
- **Every supremum at one point**, as the writer assumes (P-GRD23 §3, record), and as G0w did.
- **𝔰_(θ,Θ)** is the program's: the least factors are the minima over the program's curves (`c1coef`, `c2coef`), and the
  cap is min(ϑ₁c₁, ϑ₂c₂) per pair, as for G0w's 𝔰_θ.
- **Prices are hypothetical scalings**, not proved, each at the headline's μ and on the headline's other grids; a price
  that would move the optimum to another μ is a lower bound there.
- **The machine.** Two long jobs not mine (PIDs 360 and 375, at nice 5) held about three cores throughout, and the
  kernel killed a third (PID 13396, 5.3 GB) for memory at about 17:51; my jobs held about 0.75 GB each and none of mine
  was killed. A level-6 D\* run took 18–24 minutes, a level-4 D_A run 12–14.
- **My own stopped runs.** My first scheduler ran the checks on G0w's full μ grids; under the load a run would have
  taken well over an hour, so I stopped that scheduler and its two jobs by their exact PIDs (9232, 9229, 9240, 9275; no
  record was written) and went to single-μ runs.

## G0x.7 Files

All under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0x/`.

- Programs: `mkHr.py` (rebuilds the writer's program from `levelG_copy.py` with `mkH_writer_copy.py`) →
  `levelH_rebuilt.py` (md5 20ad723f, = `p23n/levelH.py`); `mkX.py` → `levelX.py` (md5 44a5c1e8); `mkX2.py` →
  `levelX2.py` (md5 8d4748aa).
- Runners and queues: `runX.sh` (levelX.py: `chk`, `hd`), `runX2.sh` (levelX2.py: `chk`, `cz`, `A`, `B`, `D`, the prices
  `p_*`), `schedX2.sh` (at most two jobs, no start after its window), `mkqnext.py`; queues `qc*.txt`, `qwant*.txt`;
  `runs.done` (every start and end).
- Records: `levelV_s{seed}_{N}_{u*}_v{tag}_w5m.json` with tag `chk` (the check), `cz` (the containment), `B` (the
  headline, with `rule_v` = the recursion and the least factors under P-GRD22's thresholds, `rule_sf` = S_F ÷ 2,
  `rule_cv` = ε's coefficient of ϱ ÷ 2), `A` (the thresholds alone; `rule_v` = P-GRD22 on the widened grids), `D` (the
  thresholds and the least factors; `rule_v` = the least factors alone), and the prices `p_c1k`, `p_cp0`, `p_ks`,
  `p_c1kcp0`, `p_capf`, `p_c1e` (the last at level 6 seed 2 D\* only); `levelV_s1_6_-2.0_vhd_w5m.json` (the headline on
  the writer's x grid, levelX.py); logs `g_s*.log`.
- Printers: `dumpX.py` (one line per case and tag: target, gains, what binds, the lead, 𝔰₁ and the term binding it),
  `sumX.py` (the same at length, with the admissibility of 𝔰₁ in def:tl5-hftheta-constants), `item6X.py` (§G0x.2),
  `cmpall.py`, `cmpdiff.py` (leaf by leaf against a reference record), `cmpineq.py` (the containment as inequalities),
  `tabX.py`, `prX.py`.
- Report parts `G0x_head.md`, `G0x_prog.md`, `G0x_chk.md`, `G0x_sep.md`, `G0x_0.md` … `G0x_8.md`, joined by
  `assemble.py`; the handoff `HANDOFF-G0x.md`; the copies of the section and the chapter, `P-GRD23_81eb5f91.md` (md5
  f1ecd35c) and `ch87_50f7165b.md` (md5 bd58f9c6).

## G0x.8 What Sections 57.39 and 57.40 change in these figures (read at f8a585ae; not measured)

While my runs were going HEAD moved to f8a585ae (record: git log). P-GRD23's text, 87:9644–9893, is unchanged; its last
line now also points to lem:tl5-hfxi-theta (87:9894–9895). Section 57.38 gains lem:tl5-hfxi-theta (P-XITH), which states
𝔰₁'s conditions for an evaluation by bounds and changes no constant. Two sections follow: 57.39 (sec:tl5-hfphi, P-RES2,
87:10469–10615) and 57.40 (sec:tl5-hfpi, round 24, 87:10617–11019). I read them and the writer's report
notes/reports/P-GRD24.md, and ran nothing with them. Every round-24 figure below is the writer's (record) or deduced
from it. This section is for the evaluation that follows.

**Section 57.39 changes none of my figures as the closings state them.** It bounds the residual component by component
in a frame of its own, with a constant 𝒢^Φ_J(V) ≤ 𝒢_J(V) (lem:tl5-hfphi-residual). Its remark says: "None of these
statements changes a constant or a closing condition" (rem:tl5-hfphi-what). So these all stand: the check, the
containment, the headline, what binds, every price, and the targets of §G0x.2 as the bounds the closings need, divided
by ten.

What it changes is the step after them, the conversion into numbers per element of a covering, which the brief keeps out
of this evaluation:
- **ϱ.** Appendix C now gives each element its own target, ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (eq:appc-target,
  proofs/P-APPC2.md:1213). Its ϱ_t is my ϱ/10 itself: its rows 10^(−21.67) / 10^(−25.34) / 10^(−28.39), and 10^(−20.46)
  for (2, D_A), are G0w's ϱ/10 (P-APPC2.md:1236–1243, record). So my ϱ/10 replace them unchanged.
- **f.** Appendix C's f is G0w's f/10 to the last digit (10^(−21.75) / −25.63 / −28.81, and −20.57 for (2, D_A)). These
  "were formed with 7^(j′/2) √15 ρ⁻¹ in place of the numbers 𝒢^Φ_(j′) … and are re-formed with these"
  (P-APPC2.md:1243–1244). My f/10 are formed in the same way: the same program, G0w's convention.
  - Re-forming with 𝒢^Φ raises each f by log₁₀ of 𝒮₀[𝒢] over 𝒮₀[𝒢^Φ]. That ratio is formed on the covering with the
    case's μ, and does not depend on the round's constants.
  - My μ is G0w's in all four cases, so my moves of f, +0.16 / +0.54 / +0.56 / +0.02 (§G0x.2), carry over unchanged to
    the re-formed f (deduced). The re-formed values themselves are not computed.

**Section 57.40 (round 24) changes the headline and most of the prices, and none of the thresholds.** It changes two
things (def:tl5-hfpi-constants):
- every first-order constant, through the column of ∂_γ (lem:tl5-hfpi-c1). These include C₁^(υ,·)(ΓB), the one-word C₁,
  C₁^Γ and C_(1,ϱ), the last carrying s_Π;
- every zeroth-order constant, through 𝔨_γ ∈ [𝔨₁/3, 𝔨₁] in place of 𝔨₁ (lem:tl5-hfpi-dir). At level 4 these include
  𝔨_rec, C_P⁰, C_P^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_\*; at the levels N ≥ 6, 𝔨_rec(B), 𝔐^(m), C_P⁰, S_F, 𝔯 and 𝔰_\*.

It leaves alone 𝔰₁'s conditions (eq:tl5-hftheta-s1), the cap 𝔰_(θ,Θ), 𝔰_♭ and the pairs. By the writer's report, S_M is
left as well (P-GRD24 §3); S_M carries 𝔨₂, not 𝔨₁ (87:4990).

Its writer ran it on round 23's settings, with the writer's x grid (record, P-GRD24 §3):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| level 6, round 24 (record) | −26.706 (+0.084) | −24.520 (+0.078) | −35.744 (+0.148) | −30.986 (+0.146) |
| level 4, round 24 (record) | −20.544 (+0.044) | −19.475 (+0.069) | −27.150 (+0.101) | −23.952 (+0.144) |
| its round-23 base against my headline | level 6: 0.000; level 4: 0.000 | level 6: −0.018; level 4: 0.000 | level 6: −0.021; level 4: 0.000 | level 6: −0.021; level 4: 0.000 |

At level 4 its base is my headline exactly. At level 6 it is lower by my x grid's extension (§G0x.0). There its optimum
is round 23's, so on my x grid round 24 should gain about the same; that is not computed.

What it changes, figure by figure:

- **Headline (§G0x.0).** Round 24 starts from it and supersedes it, by the gains in the table.
- **What binds (§G0x.1).**
  - At level 6, 𝔰_\* still binds, with the closing 2.89–4.88 decades away. The lead changes: C_P⁰ now leads 𝔐^(2) by
    0.207 / 0.132 / 0.060 / 0.028 (record). I had found C_P⁰ ahead by 0.012 / 0.001 in D_A and 𝔐^(2) ahead by 0.048 /
    0.050 in D\*.
  - At level 4 the closing binds in D_A, with 𝔰_\* 0.010 / 0.015 away, and now also at seed 1 D\*, with 𝔰_\* 0.017 away.
    𝔰_\* binds at seed 2 D\*, with the closing 0.079 away. C_P⁰ leads 𝔨_rec by 0.287 / 0.213 / 0.094 / 0.035 (record).
  - The optimum moves x and 𝔰₁ at level 4 seed 1 D_A, seed 1 D\* and seed 2 D\*, so my 𝔰₁ and 𝔵^z there are superseded.
    At level 6 and at level 4 seed 2 D_A they stand (record: "the optimum is round 23's").
- **Prices at level 6 (§G0x.3).**
  - Round 24 is, in part, the lever "C₁^(υ,j)(ΓB) and C_P⁰ ÷ 2 together", which I priced at +0.255 / +0.260 / +0.289 /
    +0.287 for a factor 0.301 decade on each. Its D lowers 𝔐^(2)'s entry by 0.17–0.28 and C₁ by 0.20–0.30. Its K lowers
    C_P⁰ by only 0.083–0.099, with 𝔨_γ/𝔨₁ at 0.340–0.373 (record).
  - Its gains are what my margins predict. In D_A the gain is C_P⁰'s fall: +0.084 / +0.078 against 0.083–0.099. In D\*
    it is 𝔐^(2)'s old lead plus C_P⁰'s fall: 0.048 / 0.050 plus about 0.10 gives +0.148 / +0.146 (deduced).
  - It also confirms the SCOPE-D bullet of §G0x.3. The +0.08 to +0.14 predicted for D+K is reached (+0.08 to +0.15) only
    because 𝔨_γ lowers C_P⁰ as well. D alone would pay at most 0 / 0 / +0.048 / +0.049, and K alone at most +0.012 /
    +0.002 / 0 / 0 (the writer's deduction, record; my margins give the same to 0.001).
  - After round 24, C_P⁰ ÷ 2 alone pays about its lead, +0.207 / +0.132 / +0.060 / +0.028 (record; G0w's computed
    singles matched their margins to 0.005). C₁^(υ,j)(ΓB) ÷ 2 alone pays 0 at level 6 (deduced). The one-word C₁ and
    𝔐^(2)'s other parts are to be re-priced.
  - 𝔰_(θ,Θ) × 2 (+0.034 at seed 1 D_A) acts on a constant round 24 leaves alone, at an optimum it leaves alone. It
    should stand while 𝔰_\* binds after it; not computed, since the part with ϱ that came within 0.13 of f also moves.
  - S_F ÷ 2 stays 0 at level 6 while the closing is 2.89 decades or more away. The part with ϱ stays 0 while ϱ stays
    above f (deduced).
- **Prices at level 4 (§G0x.3).**
  - C₁^(υ,j)(ΓB) ÷ 2 = 𝔨_rec ÷ 2 (+0.006 / +0.055 / +0.025 / +0.047), C_P⁰ ÷ 2 (+0.013 / +0.004 in D_A) and the two
    together in D\* (+0.142 / +0.292) are superseded, since 𝔨_γ enters 𝔨_rec, C_P⁰ and S_F.
  - In D_A round 24 pays exactly the fall of S_F + S_M: log₁₀ 14.925 → 14.881 and 13.898 → 13.829 (record), against
    +0.077 / +0.109 for S_F ÷ 2 (computed). So the price of S_F ÷ 2 falls.
  - **S_M becomes the lever on the closing.** After round 24 it is the larger part by 0.205 / 0.263, and by 0.158 at
    seed 1 D\* (record), against 0.099 / 0.090 / −0.032 at my headline (computed). At round 24's parameters, S_M ÷ 2
    would lower the sum by about 0.160 / 0.170 / 0.152 decades (deduced from those leads).
  - The writer bounds a closing lever by the distance to 𝔰_\*, at most 0.010–0.017 (P-GRD24 §4). The S_F ÷ 2 run here
    shows that this is not a cap: S_F ÷ 2 paid +0.077 / +0.109 with 𝔰_\* 0.045 / 0.006 away, because the optimum moved
    (§G0x.3).
  - 𝔰_(θ,Θ) × 2 (+0.141 at seed 1 D\*, where 𝔰_\* bound) is to be re-priced: the closing binds there now.
  - The part with ϱ (mode cv: +0.001 / +0.002 / +0.003 / +0.023) is to be re-priced. C_(1,ϱ)^Π follows whichever bound
    the step takes at each point, and ε^Π moves with it.
- **Targets f/10 and ϱ/10 (§G0x.2).**
  - In my runs f/10 is the target less one decade, in all eight cases (computed). So round 24 moves f/10 by its gains.
    At level 4 that gives −21.544 for (1, D_A), −24.952 for (2, D\*), −28.150 for (1, D\*) and −20.475 for (2, D_A). At
    level 6 it gives −27.71 / −31.99 / −36.74 / −25.52 on the writer's x grid. (Deduced from the record.)
  - The record does not give how far ϱ moves: ε^Π changes with C_(1,ϱ)^Π. ϱ/10 for round 24 is therefore not computed.
  - **At (2, D\*) the stricter target may change.** f was stricter there by only 0.04 (§G0x.2), and round 24 moves f by
    +0.144. Unless ϱ moves by at least +0.104, ϱ becomes the stricter target at (2, D\*) (deduced). Elsewhere f's
    margin, 0.41 / 0.17 / 0.25 at level 4 and 0.28–3.96 at level 6, exceeds round 24's gain.
