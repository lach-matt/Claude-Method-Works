## G0t.6 Caveats

- **υ is chosen point by point on a grid** (49 values on [1/7, 7] at level 6, 145 on [7⁻³, 7³] at level 4, steps of
  7^(1/24) = 1.084). A continuous υ takes those values at the grid points, and the code's constants are suprema over the
  grid points, as with G0r's u₀(p) and G0s's ω(p).
  - The grid step costs at most a few thousandths: the profiles are flat near their minima, and the D\* minimiser 0.296
    against υ₀ = 0.284 costs 0.003 in kind 1.
  - In D_A at level 6 the minimum is at the bound 1/7, so there the grid costs nothing.
- **ω^υ is rounded up to the ω grid** (G0s's 18 values plus 0.85, 0.9, 0.95; above 0.95 the count-7 constant itself),
  which is conservative, as C₁ is nondecreasing in ω. At the operative points it costs 0.002–0.006 (0.666 → 0.68 in D_A,
  0.987 → 1 in D\*; §G0t.3 item 1). The checks and switch 1 alone use G0s's grid, so that they compare like with like.
- **The weights are kept** (the Remark: 𝔲₀, 𝔲₁, … unchanged). 𝔲₁ and the code's three face-weight searches use the brackets
  with 𝔨_♯K_rec. Re-forming 𝔲₁ from the brackets with index r is admissible (𝔲₁ is a free positive function, and the code
  keeps 𝔲₁ ≥ 1, which C_(1,ϱ)^l needs) and adds 0.001–0.024 (§G0t.1). Re-optimising the face weights was not tried.
- **𝔥 = HMAX** (2.0 × 10⁻⁴ in D_A, 4.5 × 10⁻⁵ in D\*, ≥ 𝔰₁^v in every row) in K_rec^r, 𝔨_T, 𝔨_R and 𝔨_tr, as for 𝔨_♯.
  These are nondecreasing in 𝔥, so this is conservative, by O(𝔥) ≈ 10⁻⁴ relative.
- **Kinds 2 and 3 take one factor ω^υ**, kind 3 through the code's stacked-rows bound with weighted rows (G0s's convention),
  not the operator norm 𝔞_𝔄^υ. Kind 3's share is 0.000–0.028 (§G0t.3), so this is worth ≤ 0.003 decades.
- **The kinds' shares** are elasticities: e₂ = log(C₁(0.99s₂)/C₁)/log 0.99 at the point, as in G0r, and kind 1 is the
  rest (it carries the fixed parts of the integrand too, which K_♯^υ also multiplies).
- **The face diagnostic** finds the face point by the code's own chosen weights per face (`FACE_LAST`) and reproduces
  each face supremum exactly. The shares there are of the integrand at that point; C₁ is the root of the supremum of
  the weighted integrand, so its fall lies between the falls of the roots over the face.
- **Switch-off runs, prices and the 𝔲₁ variant use three-value μ grids** around each main optimum (D_A: 3 × 10⁻⁵ … 3 ×
  10⁻⁶ for seed 1, 10⁻⁴ … 10⁻⁵ for seed 2; D\*: 3 × 10⁻⁶ … 3 × 10⁻⁷ and 10⁻⁵ … 10⁻⁶; level 4, seed 1 D_A: 10⁻⁵ … 10⁻⁶).
  - Every optimum lies inside its grid, except three at level 4, seed 1 D_A, at μ = 10⁻⁵, the grid's end: switch 1 alone,
    and the prices C₁^υ ÷ 2 with C₁ ÷ 2, and with C_P⁰ ÷ 2 as well.
    - For the first, G0s's full grid puts μ = 3 × 10⁻⁵ 0.35 lower.
    - The two prices were rerun on 10⁻⁴ … 3 × 10⁻⁶ and gave the same optimum and figures (`jobsH.txt`; the
      three-value records are in `grid3/`).
  - The main runs, the checks' reference (G0s) and `cap` use the full grid.
- **The prices** are scalings of one term each, not proved bounds. "C_P⁰ ÷ 2" scales max(𝔤₁C_S^h, C_S^f) wherever
  it enters (the entries, 𝔎 and route (𝔯)'s 𝔯_ϱ^f), not C_S inside 𝔐_p or the 𝔷₂ and 𝔯_♯ terms.
- **The container restart** (about 19:48) cut off one job, switch 1 alone at seed 1 D_A level 6, before it wrote its record.
  - Its partial log is kept as `r_s1_N6_-2.0_face.log.cut`. The whole switch-off queue was rerun from the start.
  - Every record used here was written at its job's end (the program writes its json once, last), and parsed.
- **G0s's `G0S_C1E` acted at level 6 only.** The first level-4 runs of the one-word-C₁ prices therefore scaled nothing,
  and are kept as `*.noC1E.json`. `patchT.py` now scales C₁ at level 4 too; the level-4 C₁ prices of §G0t.4 are the reruns.
- η₀ is at its largest admissible value (the code's convention since G0m), as in G0s.

## G0t.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0t/`)

- **The texts.**
  - `P-GRD18_5b706dc5.md` (md5 3954982c): the reader's fixed copy, identical to the merged section.
  - `P-GRD18_report.md`: the writer's report.
  - `R-P-GRD18.md`: the review.
- **The program.** `patchT.py` builds `levelT_mid.py` (from `g0p/levelL_mid.py`) and `levelT_tail.py` (from
  `g0s/levelS_tail.py`). `levelT.py` = `g0l/levelZ_head.py` + `levelT_mid.py` + `levelT_tail.py`. `ceq.py` is G0m's.
- **Switches.**
  - `G0T_FACE` (switch 1) and `G0T_SPLIT` (switch 2), both on by default.
  - `G0T_UFIX` (υ fixed; 1 with `G0T_FACE=0` is the check), `G0T_UMODE` (`min` or `cap`, level 4), `G0T_UDV` (grid step).
  - Hypothetical: `G0T_U1R` (𝔲₁ re-formed), `G0T_CP0S` (C_P⁰ scaled), `G0T_UWIDE` (υ on [7⁻³, 7³] at level 6). G0s's
    `G0S_C1K` (the C₁^υ term), `G0S_KS` (every factor at p: K_♯^υ, 𝔷₁^υ, 𝔷₂^υ), `G0S_C1E` (the one-word C₁) and
    `G0S_DG=t1,t2,x` (now also the P-GRD18 diagnostic) still work, as do all of G0s's and G0r's switches.
- **The runner.** `runT.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19; an optional MU list replaces the μ grid.
  Its variants are `main`, `chk`, `chkf`, `smoke`, `face`, `split`, `cap`, `u1r`, `u1rs`, `c1k`, `ks`, `c1e`, `css`,
  `cp0`, `wide`, `c1kc1e`, `c1kcp0`, `allh` and `dg`.
- **The queues.** `schedT.sh QUEUE` runs a queue two at a time:
  - `jobs0.txt`, `jobs1.txt` and `jobs2.txt`: the smoke runs;
  - `jobsA.txt`: main and the checks;
  - `jobsD.txt` (made by `mkD.py`) and `jobsB.txt`, as `jobsDB.txt`: cut off by the restart after D;
  - `jobsBC.txt`: the switch-off runs and `cap`;
  - `jobsE1.txt`, `jobsE2.txt`, `jobsF.txt` and `jobsG.txt`: 𝔲₁ and the prices.
- **The printers.**
  - `ruleT.py TAG [N] [REFTAG [REFDIR]]`: targets against G0s, what binds, the caps, the lead of 𝔰_\*'s supremum, the
    P-GRD18 records.
  - `sumT.py`: every variant against G0s and the main run.
  - `dgT.py [N]`: §G0t.3 item 1.
  - `famT.py`: §G0t.3 item 2.
  - `c1T.py`: §G0t.3 item 3.
  - `prT.py TAG N`: §G0t.4.
  - `item5T.py _t`: §G0t.5.
- **The records.** `levelV_s<seed>_<N>_<u*>_t<variant>.json` (main: `_t`) and logs `r_*.log`; `HANDOFF-G0t.md`.
- The report's parts are `G0t_head.md`, `G0t_impl.md`, `G0t_body.md`, `G0t_prices.md`, `G0t_item6.md` and `G0t_tail.md`.
