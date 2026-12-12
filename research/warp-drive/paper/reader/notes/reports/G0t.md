# G0t: the eighteenth sharpening (P-GRD18, the recovery's factor split between T and the rotations, at p and on the faces) on top of P-GRD17 and round 16, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0t/` and ran
under `nice -n 19`, at most two at a time.
- While the reference solver's post-processing ran (from 19:15, read from `bsolv/s1A_r/post.status`), the scheduler ran
  one job at a time.
- After the container restart at about 19:48, PIDs 11454 and 22140 no longer existed. The coordinator then set the limit
  at two nice-19 jobs while B-SOLV post-processes.
- No background command ran past 100 minutes. I touched no process except my own jobs, and killed none.

I read nothing under method/, drive/, extracted/ or recovered/. G0s (`g0s/G0s.md`) is the baseline throughout; `g0s/` and
`g0r/` are left as they were.

**What I evaluated.** P-GRD18: sec:tl5-hfr, Section 57.33 of chapter 87, merged at 863593e7 (branch
ccr-af9edcf6-9a60sz), from the reader's fixed copy `g0t/P-GRD18_5b706dc5.md` (md5 3954982c), with the writer's report
notes/reports/P-GRD18.md and the reader's review notes/reviews/R-P-GRD18.md (copied to `g0t/`). I applied it on top of
G0s's code: P-GRD17 at level 6, round 16 (thm:tl5-hfk) at level 4, G0r's refined ω grid, P-GRD15 at both levels.

**Implemented, as two switches** (`patchT.py`; both on by default):
- **Switch 1, the face points (lem:tl5-hfr-face), both levels** (`G0T_FACE`). At every point q of the grid, K_rec^r(q) is
  the closed form of lem:tl5-hfr-rec (a), formed with |T(q)|, λ_M(q) and 𝔥 = HMAX (the code's bound of 𝔰₁^v in every row,
  as for 𝔨_♯; K_rec^r is nondecreasing in 𝔥). It takes the place of 𝔨_♯K_rec(q):
  - in k₁^D, so in 𝔩_D = k₁^D(1 + (43n)^½𝔵^z/(1 − 𝔵^z));
  - in the 𝔨_♯K_rec part of k₁^p, so in 𝔩_J's μ^½k₁^D𝔷′ and in its k₁^p − k₁^D (the M_g bounds enter the code only
    there).
  This forms every first-order constant C₁^r(𝔚) of the code: the one-word C₁, C₁(Γ), C₁(ΓB), the 𝔚_b of 𝔐_p, and the
  ω-scaled family constants of rounds 16 and 17. It reaches every site of the C₁ (the entry C₁, 𝔐_p, 𝔎, 𝔎^D, S_F, …).
- **Switch 2, the split at p (lem:tl5-hfr-rec (b), lem:tl5-hfr-fam, lem:tl5-hfr-low, eq:tl5-hfr-krec), both levels**
  (`G0T_SPLIT`). For υ on a grid, at each point p, with 𝔥 = HMAX:
  - 𝔨_T(υ)² = 𝔨_♯² − 3(1 − υ)𝔨_tr², 𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1)𝔨_tr², 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)²;
  - kind 1 takes K_♯^υ = max(𝔨_T|T|⁻¹, 𝔨_Rλ_M^(−½));
  - kinds 2 and 3 take 𝔨_Γ^υ = (𝔨_T²|T|⁻² + 6𝔨_R²λ_M⁻¹)^½: C₁^υ(ΓB) = K_♯^υ · C₁^r(ΓB) with s₂ = s₃ = ω^υ :=
    𝔨_Γ^υ/(√7K_♯^υ) on the nonlinear parts and the 𝔄 terms (G0s's construction with ω^υ for ω), ω^υ rounded up to the ω
    grid;
  - 𝔷₁^υ = 3(𝔨_T²|T|⁻²|D̂T|² + 6𝔨_R²λ_M⁻¹|D̂K|²)^½ and 𝔷₂^υ = 2𝔨_Γ^υ|D̂²Z| (the code's bounds of |D̂Z|, |D̂²Z|).
  - **Level 4:** 𝔨_rec^r = C₁^υ + 𝔷₁^υμ^½C₁^r + 𝔷₂^υμC_S^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^h. 𝔨_rec^(ϱ,r) = (𝔨_Γ^υ +
    𝔷₁^υμ^½)C_(1,ϱ)^l and 𝔨_rec^(0,r) = (𝔨_Γ^υ + 𝔷₁^υμ^½)C_(1,0)^p + 𝔷₂^υμC_(0,0)^h + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_(0,0)^h are
    formed with the same υ(p), and enter C_P^v, C_(P,ϱ)^v, C_(P,0)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_\* as the k ones did.
  - **Level 6:** 𝔨_rec^r(B) = C₁^υ(ΓB) + 𝔷₁^υμ^½C₁^r({B}) + 𝔷₂^υμC_S^f + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^f (C_S^h at B = ∅), and
    𝔐_r^(m) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m), with 𝔐_p^(m) formed with the C₁^r(𝔚_b). 𝔐_r^(1) enters
    C_P^v (so 𝔎, 𝔎^D, S_F and the closing), 𝔐_r^(2) the term of 𝔰_\* with A. The parts with ϱ and η₀ are kept, as the
    theorem keeps them.

**Where υ is chosen** (def:tl5-hfr-constants: υ is any continuous function on D̄, with values in (0, ∞) at N = 4 and in
[1/7, 7] at N ≥ 6). υ may depend on the point, so I chose it **point by point**, on a log grid that holds 1 and both
ends:
- level 6: [1/7, 7] in 49 values, steps of 7^(1/24) (factor 1.084);
- level 4: [7⁻³, 7³] = [0.0029, 343] in 145 values, the same steps.

One υ(p) serves the three kinds, the 𝔷 terms and, at level 6, both m (𝔐_r^(1) and 𝔐_r^(2) depend on υ only through
max_B 𝔨_rec^r(B), so one minimiser serves both). The rule:
- **level 6:** υ(p) minimises max_B 𝔨_rec^r(B) at p. This is optimal, since nothing else at p moves with υ.
- **level 4, `min` (the main run):** υ(p) minimises 𝔨_rec^r at p. 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) then follow from that υ,
  and may rise (the writer's open item), which the rule then pays for.
- **level 4, `cap` (a variant):** the same minimum over only those υ with 𝔨_Γ^υ ≤ 𝔨_♯𝔨_Γ at p, so that 𝔨_rec^(ϱ,r) and
  𝔨_rec^(0,r) cannot rise. The better of the two per case is the level-4 figure.

A pointwise choice on the grid points stands for a continuous υ that takes those values there. All the code's constants
are suprema over the grid points, as with G0r's u₀(p) and G0s's ω(p).

**Interpretation choices** (state them with the figures):
- **The weights are kept.** 𝔲₁ (the code's (Y/X)^½ of the bracket of C₁^(U)(Γ)) and the three face-weight searches keep
  the brackets with 𝔨_♯K_rec, as the Remark says (weights unchanged). So switch 1 lowers every integrand pointwise at
  fixed weights, and every C₁^r(𝔚) ≤ C₁^l(𝔚) holds exactly (checked: §G0t.1). 𝔲₁ is a free positive function of the
  theorems, so re-forming it from the brackets with index r is admissible too. I ran it as a variant (`u1r`, §G0t.1); it
  is not counted in the headline.
- **Kinds 2 and 3 share ω^υ** (G0s's convention: 𝔞_𝔄^υ is the code's stacked-rows bound with the rows weighted by
  𝔨_T|T(p)|⁻¹ and 𝔨_Rλ_M(p)^(−½), so 𝔞_𝔄^υ/K_♯^υ = ω^υ times its count-7 form).
- **The ω grid** is G0s's (0.378 to 0.8, 18 values) with 0.85, 0.9 and 0.95 added, since ω^υ reaches 0.79–0.97 at small
  υ; ω^υ > 0.95 takes the count-7 constant itself (ω = 1). ω^υ ≤ 1 at every point (checked). The checks and switch 1
  alone run on G0s's grid.
- **𝔥 = HMAX** (2.0 × 10⁻⁴ in D_A, 4.5 × 10⁻⁵ in D\*, ≥ 𝔰₁^v in every row) in K_rec^r, 𝔨_T, 𝔨_R and 𝔨_tr, as the code
  does for 𝔨_♯. These are nondecreasing in 𝔥, so this is conservative.
- Not taken, as the text leaves them: the products (𝔨_A, λ_t, M_g through K1M), 𝔩(𝔙_Γ) and 𝔩(𝔙₂) in S_M at level 4,
  and the parts with ϱ and η₀ at level 6.

**Unchanged.** Everything else is G0s's: lever 3a and route (𝔯) of P-GRD15, η₀ at its largest admissible value, 𝔶 at
s = 1, Y_f through the closing margin, 𝔤₁ at the largest 𝔰_♭, the main grid, the ω-scaled kinds of rounds 16 and 17.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0t/` (§G0t.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0s, P-GRD18 or its report or review, cited.

**Checks** (computed).
- **With υ ≡ 1 and 𝔨_♯K_rec at the faces** (`G0T_FACE=0 G0T_UFIX=1`, through the new code path, at each case's optimal μ)
  the code reproduces G0s exactly in all eight cases:
  - level 6: −28.463 / −26.453 / −37.143 / −32.942;
  - level 4: −21.652 / −20.597 / −28.486 / −25.662.
- **Switch 1 alone and switch 2 alone each give no larger a constant than before** (§G0t.1): every target rises (+0.016
  to +0.124), and every C₁(𝔚) falls at the check's μ and at every recorded x (0.008 to 0.091 decades, `c1T.py`).
- K_rec^r ≤ 𝔨_♯K_rec at every point (asserted in every run). Over the grid, K_rec^r/(𝔨_♯K_rec) has median 0.638 / 0.638
  / 0.665 / 0.662 and range 0.634–0.678 (D_A), 0.634–0.900 (seed 1 D\*), 0.634–0.741 (seed 2 D\*). The T part leads at
  every point: |T|⁻¹ ≥ λ_M^(−½) everywhere.
- ω^υ ≤ 1 at every point and υ (asserted). `levelT.py` is built by G0s's recipe (`g0l/levelZ_head.py` +
  `levelT_mid.py` + `levelT_tail.py`).
- The face diagnostic re-finds each face supremum exactly: every recomputed face maximum equals the code's own to
  0.0e+00.

**The run.** The container restarted at about 19:48, during the switch-off queue.
- Every record was checked afterwards. The records are written only when a run ends, and every `levelV_*_t*.json` present
  then parsed and carried its rule.
- The one job cut off (switch 1 alone, seed 1 D_A, level 6) had left only a partial log, kept as `.log.cut`.
- The switch-off runs were then rerun from scratch on a three-value μ grid around each main optimum (§G0t.6).

---
## G0t.0 The headline (computed)

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD18 (thm:tl5-hfr)** | **10^−28.32** | **10^−26.31** | **10^−37.06** | **10^−32.82** |
| G0s (P-GRD17) | −28.46 | −26.45 | −37.14 | −32.94 |
| **gain** | **+0.145** | **+0.144** | **+0.086** | **+0.119** |
| writer's upper figure through the theorems (reader's fixed copy, record) | 0.356 | 0.356 | 0.321 | 0.345 |
| writer's estimate, the site at p alone (record) | 0.132 | 0.133 | 0.081 | 0.098 |
| the fall of 𝔰_\*'s θ-weighted supremum at the optimum | −0.145 | −0.144 | −0.086 | −0.119 |
| what binds afterwards | **f, through 𝔰_\*'s term with A**; closing 3.28 away | 2.65 | 4.91 | 4.43 |
| f / ϱ | −28.32 / −24.58 | −26.31 / −23.30 | −37.06 / −30.01 | −32.82 / −27.50 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ (G0s's, unchanged) | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| **υ: at the operative point; median over the points; share of points at the bound 1/7** | **1/7; 1/7; 74 %** | **1/7; 1/7; 82 %** | **0.296; 0.155; 43 %** | **0.182; 0.155; 42 %** |
| log₁₀ S_F (G0s) | 18.52 (18.66) | 17.16 (17.30) | 25.10 (25.18) | 21.39 (21.51) |
| **level 4, P-GRD18 (thm:tl5-hfr4)** | **10^−21.49** | **10^−20.45** | **10^−28.38** | **10^−25.54** |
| G0s (round 16) | −21.65 | −20.60 | −28.49 | −25.66 |
| **gain** | **+0.166** | **+0.150** | **+0.108** | **+0.120** |
| writer's upper figure (record) | 0.377 | 0.374 | 0.338 | 0.337 |
| writer's estimate, the site at p alone (record) | 0.115 | 0.109 | 0.087 | 0.086 |
| what binds afterwards | 𝔰_\* (closing 0.04 away) | the closing (𝔰_\* 0.30) | 𝔰_\* (closing 0.36) | 𝔰_\* (closing 0.00) |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; θ | **3 × 10⁻⁶** (G0s 10⁻⁵); 0.05 (0.06); 5.0 × 10⁻⁵; 0.0057; 0.03; 13/16 | 3 × 10⁻⁵; 0.05; 1.97 × 10⁻⁵; 0.0019; 0.01; ⅞ | 10⁻⁶; 0.03; 1.36 × 10⁻⁵; 0.0013; 0.03; ⅞ | 3 × 10⁻⁶; 0.14; 1.36 × 10⁻⁵; 0.0013; 0.03; ⅞ |
| **υ: at the operative point; median** | **0.081; 0.069** | **0.121; 0.064** | **0.296; 0.103** | **0.182; 0.132** |
| log₁₀ S_F (G0s) | 15.68 (15.91) | 14.73 (14.89) | 21.77 (21.88) | 19.34 (19.46) |

- **The gain is +0.09 to +0.17, well under the writer's upper figures** (0.32–0.38), and 0.005–0.051 above the writer's
  estimate from the site at p alone. The upper figures added a full fall of 0.199 at the faces. Measured, the face site
  is worth 0.016–0.032 (§G0t.1), because K_rec^r(q) multiplies only part of each integrand (§G0t.3 item 2).
- **At level 6 the gain is the fall of the leading entry one for one**, at G0s's optimum (μ, pair, x, 𝔰₁^v and route all
  unchanged). The closing stays 2.65–4.91 decades away, and S_F falls by 0.08–0.14.
- **At level 4** both 𝔰_\* and S_F move (S_F by 0.11–0.23).
  - At seed 1 D_A the optimum moves to μ = 3 × 10⁻⁶ and x = 0.05. 𝔰_\* then binds there, with the closing 0.04 away; at
    G0s's μ the closing bound it.
  - The other three keep G0s's parameters.
- **υ sits at its lower bound 1/7 at level 6 in D_A**, at the operative point and at 74–82 % of the points: the range
  [1/7, 7] of thm:tl5-hfr binds (the review's m3). At level 4, where υ is free, it goes to 0.06–0.30. In D\* the
  minimiser 0.18–0.30 is admissible at both levels.
- **The writer's open item costs nothing.** The level-4 `cap` variant forbids every υ with 𝔨_Γ^υ > 𝔨_♯𝔨_Γ, so that
  𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) cannot rise. It is worse in every case: −21.492 / −20.454 / −28.445 / −25.594 (+0.161 /
  +0.143 / +0.041 / +0.068).
  - In `min` the parts with ϱ and η₀ do rise, by ×1.16 / 1.05 / 1.10 / 1.17 at the operative point (sup over the points
    +0.05 to +0.07 decades).
  - But ϱ is bound by ε, which does not move, and 𝔯's bound on ϱ is still 1.8–4.0 decades away.
  - So `min` is the level-4 figure.

## G0t.1 Each change's own gain, the other switched off (computed)

Both switch-off runs used a three-value μ grid around each main optimum. Every optimum lies inside it but one, at its end
(switch 1 alone, level 4, seed 1 D_A, at G0s's μ = 10⁻⁵; §G0t.6).

| target (gain on G0s) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, both sites** | **−28.319 (+0.145)** | **−26.309 (+0.144)** | **−37.056 (+0.086)** | **−32.824 (+0.119)** |
| switch 1 alone: the faces (K_rec^r in k₁^D, k₁^p) | −28.443 (+0.020) | −26.432 (+0.020) | −37.126 (+0.016) | −32.915 (+0.027) |
| switch 2 alone: the split at p | −28.349 (+0.115) | −26.338 (+0.115) | −37.077 (+0.066) | −32.864 (+0.078) |
| both less the sum of the two (deduced) | +0.010 | +0.009 | +0.004 | +0.014 |
| **level 4, both sites** | **−21.486 (+0.166)** | **−20.447 (+0.150)** | **−28.378 (+0.108)** | **−25.543 (+0.120)** |
| switch 1 alone | −21.624 (+0.028) | −20.565 (+0.032) | −28.464 (+0.022) | −25.635 (+0.027) |
| switch 2 alone | −21.528 (+0.124) | −20.487 (+0.110) | −28.402 (+0.084) | −25.583 (+0.079) |
| both less the sum (deduced) | +0.014 | +0.008 | +0.002 | +0.014 |
| (variant, not in the headline) level 6, both, with 𝔲₁ re-formed from the brackets with index r | −28.298 (+0.166; +0.021 on main) | −26.285 (+0.168; +0.024) | −37.056 (+0.087; +0.001) | −32.817 (+0.125; +0.007) |
| (variant) level 4, the same | −21.467 (+0.185; +0.020) | −20.429 (+0.168; +0.018) | −28.377 (+0.109; +0.001) | −25.536 (+0.126; +0.006) |

- **The site at p carries 66–80 % of the gain at level 6 and 66–78 % at level 4.** Switched off in turn, the split alone
  gives +0.07 to +0.12 and the faces alone +0.016 to +0.032.
- **Re-forming 𝔲₁** (the code's (Y/X)^½ of C₁^(U)(Γ)'s bracket, now with index r) adds +0.001 to +0.024 more.
  - It lowers the one-word C₁ further (−0.053 against −0.016 at level 6, seed 1 D_A, μ = 10⁻⁵, x = 0.17), C₁(Γ) a little
    further (−0.051 against −0.045), and the 𝔚_b less (−0.046 and −0.043 against −0.079 and −0.091).
  - It is a re-choice of a free weight that the text keeps, so it is not counted in the headline.
  - With it the gains are +0.166 / +0.168 / +0.087 / +0.125 at level 6 and +0.185 / +0.168 / +0.109 / +0.126 at level 4
    (three-value μ grids).
- **The two sites compound slightly**, by +0.002 to +0.014. At the larger ω^υ that the split brings, more of the bracket
  is carried by k₁^D, so the face factor takes more off (§G0t.3 item 2: the root of the integrand of C₁^υ falls by
  0.030 at the operative point, against 0.016 for the one-word C₁).
- **Against the writer's estimate from p alone** (0.132 / 0.133 / 0.081 / 0.098 at level 6, 0.115 / 0.109 / 0.087 /
  0.086 at level 4), the split alone falls short by 0.015–0.020 at level 6 and lies within −0.007 to +0.009 at level 4.
  - At level 6 the shortfall is not the bound: the writer's estimate sits at 1/7 too, and C₁^υ falls as estimated at
    the operative point (0.130 / 0.131 / 0.073 / 0.095, §G0t.3 item 1).
  - But the entry falls 0.001–0.010 less than C₁^υ, as its 𝔷₁ term and couplings fall less.
  - And the weighted supremum then sits where the fall is smaller. With switch 2 alone, the entry's fall over the points
    (at the optimum's x) has median 0.14 / 0.14 / 0.11 / 0.11 and least 0.093 / 0.090 / 0.027 / 0.068.
- **The face site alone is worth 0.016–0.032**, about a tenth to a sixth of the writer's ceiling of 0.199:
  - K_rec^r(q)/(𝔨_♯K_rec(q)) is 0.67–0.88 where the face suprema sit;
  - but k₁ carries only 57–85 % of the bracket;
  - and the bracket is only 18–50 % of the one-word and Γ integrands (§G0t.3 item 2).

## G0t.2 What binds afterwards (computed)

**Level 6.**
- **f binds alone, through 𝔰_\*'s term with A.** The closing is 3.28 / 2.65 / 4.91 / 4.43 decades away.
- ϱ is 3.74 / 3.00 / 7.05 / 5.33 decades above f, bound by 𝔰_\*'s ϱ term, as in G0s (unchanged: −24.58 / −23.30 /
  −30.01 / −27.50).
- 𝔰₁^v and its caps are unchanged from G0s: 𝔰₀/2 = 1/(4k₃) in D_A, ϑ's cap in D\*.
- **𝔰_\*'s supremum** (θ-weighted, at the optimum's pair and x):

| entries of C_(∞,μ)^(2) at 𝔰_\*'s supremum | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_r^(2) over the next entry, C₁** | **+0.271** | **+0.262** | **+0.371** | **+0.342** |
| 𝔐_r^(2) over C_P⁰ | +0.493 | +0.693 | +0.501 | +0.790 |
| (G0s: 𝔐_n^(2) over C₁; over C_P⁰) | (+0.399; +0.637) | (+0.390; +0.837) | (+0.447; +0.587) | (+0.444; +0.908) |
| the entries' own falls: 𝔐^(2); C₁; C_P⁰ | −0.145; −0.016; 0 | −0.144; −0.017; 0 | −0.086; −0.010; 0 | −0.119; −0.017; 0 |
| in 𝔐_r^(2) at the operative point: C₁^υ(ΓB) / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms / couplings | 95.9 / 2.9 / 0.0 / 1.2 % | 95.8 / 4.0 / 0.0 / 0.2 % | 97.1 / 1.3 / 0.0 / 1.6 % | 97.0 / 1.9 / 0.0 / 1.1 % |
| which B leads 𝔨_rec^r | ∅ (C_S^h) | ∅ | ∅ | ∅ |

- **C_P^v** at x_D: 𝔐_r^(1) leads at 64 / 93 / 74 / 72 % of the points and C_P⁰ at the rest. In G0s 𝔐_n^(1) led
  everywhere except at 2 % of seed 2 D\*.
- S_F is its products f₂𝔎^D, 5.9 / 6.1 / 6.5 / 6.5 decades above the linear part. 𝔎 is led by C_P^v𝔨_B.
- **So the level-6 targets are now bound by** C₁^υ(ΓB) at 96–97 % of the entry, and by 𝔰₁^v. The one-word C₁ is 0.26–0.37
  below and C_P⁰ 0.49–0.79 below.

**Level 4.**
- **What binds:**
  - seed 1 D_A: 𝔰_\* (the closing 0.04 spare; at its new μ = 3 × 10⁻⁶);
  - seed 2 D_A: the closing (𝔰_\* 0.30 spare);
  - seed 1 D\*: 𝔰_\* (the closing 0.36 spare);
  - seed 2 D\*: 𝔰_\* (the closing 0.0002 spare: they balance).
- f binds in all four. ϱ is 0.11 / 0.05 / 0.21 / 0.44 above it, bound by ε.
- **𝔰_\*'s θ-weighted supremum** (its entries are C_P^v's) is led by 𝔨_rec^r:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔨_rec^r over the next entry** | **+0.198 (C_P⁰)** | **+0.251 (C₁)** | **+0.308 (C_P⁰)** | **+0.337 (C₁)** |
| 𝔨_rec^r over C₁; over C_P⁰ | +0.248; +0.198 | +0.251; +0.467 | +0.337; +0.308 | +0.337; +0.775 |
| (G0s: 𝔨_rec^k over the next) | (+0.393, C₁) | (+0.387, C₁) | (+0.416, C_P⁰ and C₁) | (+0.439, C₁) |
| in 𝔨_rec^r at the operative point: C₁^υ / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms | 98.0 / 2.0 / 0.0 % | 95.7 / 4.3 / 0.0 % | 98.6 / 1.4 / 0.0 % | 98.1 / 1.9 / 0.0 % |

- C_P^v at x_D: 𝔨_rec^r leads at 58 / 88 / 72 / 70 % of the points, C_P⁰ at the rest (G0s: 100 / 100 / 100 / 96 %).
- S_F's products lead its linear part by 4.1 / 4.4 / 4.9 / 4.9.
- **At seed 1 (D_A and D\*) the next entry is now C_P⁰**, which this round does not touch, 0.20 and 0.31 below the
  leader.

## G0t.3 The writer's §4 list (computed)

The optimum's μ, pair and x are those of §G0t.0. **The operative point** holds 𝔰_\*'s θ-weighted supremum; it is the same
point before and after (and the same p at both levels). Diagnostics: `dgT.py`, `famT.py`, records `_tdg`.

**1. At the operative points** (level 6, then level 4):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **|T|⁻¹; λ_M^(−½); t = λ_M^(−½)|T|; which leads** | **1.059; 0.294; 0.278; T** | **1.039; 0.286; 0.276; T** | **1.091; 0.672; 0.616; T** | **1.115; 0.578; 0.518; T** |
| K_rec^r/(𝔨_♯K_rec) | 0.652 | 0.652 | 0.755 | 0.714 |
| **level 6: best υ (grid [1/7, 7])** | **1/7 (the bound)** | **1/7** | **0.296** | **0.182** |
| K_♯^υ/(𝔨_♯K_rec) (kind 1) | 0.697 | 0.697 | 0.760 | 0.714 |
| 𝔨_Γ^υ/(𝔨_♯𝔨_Γ) (kinds 2 and 3) | 1.014 | 1.011 | 1.096 | 1.169 |
| ω^υ [grid] against ω [grid] | 0.666 [0.68] / 0.457 [0.46] | 0.662 [0.68] / 0.456 [0.46] | 0.987 [1] / 0.684 [0.70] | 1.000 [1] / 0.611 [0.62] |
| C₁^υ(ΓB)/(𝔨_♯C₁^k(ΓB)), both with the face constants r (log₁₀) | 0.741 (−0.130) | 0.740 (−0.131) | 0.846 (−0.073) | 0.803 (−0.095) |
| the entry 𝔐_r^(2) against its υ = 1 form there (log₁₀) | −0.124 | −0.123 | −0.070 | −0.091 |
| **shares of kinds 1 / 2 / 3 in C₁^k(ΓB) (υ = 1, at ω)** | **0.886 / 0.114 / 0.000** | **0.888 / 0.112 / 0.001** | **0.759 / 0.227 / 0.014** | **0.826 / 0.170 / 0.004** |
| the same in C₁^υ(ΓB) (at ω^υ) | 0.796 / 0.204 / 0.000 | 0.799 / 0.200 / 0.001 | 0.636 / 0.343 / 0.021 | 0.676 / 0.316 / 0.008 |
| profile, log₁₀ 𝔐_r(υ)/𝔐_r(1): υ = 1/7; 0.2; 0.3; 0.5; 0.7; 2; 7 | −0.125; −0.120; −0.100; −0.073; −0.037; +0.105; +0.323 | −0.124; −0.119; −0.099; −0.072; −0.036; +0.104; +0.322 | +0.009; −0.033; −0.071; −0.057; −0.024; +0.093; +0.297 | −0.060; −0.089; −0.080; −0.056; −0.031; +0.095; +0.309 (best −0.092 at 0.182) |
| **level 4: best υ (grid [7⁻³, 7³])** | **0.081** | **0.121** | **0.296** | **0.182** |
| K_♯^υ/(𝔨_♯K_rec); 𝔨_Γ^υ/(𝔨_♯𝔨_Γ) | 0.670; 1.159 | 0.688; 1.044 | 0.760; 1.096 | 0.714; 1.169 |
| C₁^υ/(𝔨_♯C₁^k) (log₁₀); 𝔨_rec^r against its υ = 1 form | 0.721 (−0.142); −0.138 | 0.723 (−0.141); −0.133 | 0.817 (−0.088); −0.086 | 0.802 (−0.096); −0.092 |
| 𝔨_rec^(ϱ,r) and 𝔨_rec^(0,r) against υ = 1 | ×1.161 | ×1.050 | ×1.096 | ×1.170 |
| shares of kinds 1 / 2 / 3 in C₁^k (υ = 1); in C₁^υ | 0.909 / 0.091 / 0.000; 0.815 / 0.185 / 0.000 | 0.911 / 0.088 / 0.001; 0.847 / 0.151 / 0.002 | 0.836 / 0.145 / 0.019; 0.759 / 0.213 / 0.028 | 0.827 / 0.171 / 0.003; 0.677 / 0.318 / 0.005 |
| profile at level 4: υ = 0.01; 0.05; 0.1; 1/7; 0.3; 0.7 | +0.160; −0.130; −0.132; −0.134; −0.105; −0.037 | +0.165; −0.122; −0.127; −0.130; −0.103; −0.037 | +0.480; +0.159; +0.041; −0.006; −0.086; −0.029 | +0.424; +0.110; −0.013; −0.060; −0.080; −0.031 |

- **The T part leads at every operative point**, as the writer deduced from ω (t = 0.277 / 0.276 / 0.616 / 0.519 then;
  measured 0.278 / 0.276 / 0.616 / 0.518). The point is the same at both levels; the writer's level-4 figures used G0q's
  point (t = 0.35–0.55).
- **Kind 1 falls exactly as the writer computed:** 0.697 at the bound 1/7 in D_A, 0.760 / 0.714 at υ₀ in D\* (record:
  0.697 / 0.697 / 0.755 / 0.714; the grid υ 0.296 against υ₀ = 0.284 costs 0.003).
- **Kinds 2 and 3 rise by +0.006 / +0.005 / +0.040 / +0.068** (record: 0.006 / 0.005 / 0.043 / 0.067).
- **Kind 1's share is 0.76–0.91** at υ = 1 (0.64–0.85 at ω^υ), and kind 3's 0.000–0.028. So kind 3 is negligible at both
  levels, and the writer's model "kind 1 at 0.70/0.80–0.90" (shares 0.78–0.87) is close.
- **The fall of C₁^υ at p** is 0.130 / 0.131 / 0.073 / 0.095 at level 6, where the writer's one-υ estimate gave
  0.132 / 0.133 / 0.081 / 0.098. The entry falls 0.001–0.010 less, because its 𝔷₁ term and couplings fall less.
  - **Deduced:** −log₁₀(share₁ K_♯^υ/𝔨_♯K_rec + (share₂ + share₃) 𝔨_Γ^υ/𝔨_♯𝔨_Γ) = 0.135 / 0.135 / 0.075 / 0.101
    from the shares at υ = 1.
  - Measured: 0.130 / 0.131 / 0.073 / 0.095.
  - The difference, 0.002–0.006, is ω^υ rounded up to the grid (0.666 → 0.68, 0.987 → 1) and the linearisation.
- **In D_A at level 6 the minimiser lies below the admissible range.** The profile still falls at 1/7, where level 4
  continues to −0.137 at υ = 0.081, and level 4's flat optimum lies at 0.05–0.15. The bound 1/7 is priced in §G0t.4.

**2. At the face points** (K_rec^r(q)/(𝔨_♯K_rec(q)) / the share of the bracket 𝔩_D + 𝔩_J + (2ϖ′)^½ carried by k₁ (k₁^D
and the 𝔨_♯K_rec part of k₁^p) / the bracket term's share of the integrand / the fall of the integrand's root at q,
log₁₀), at the face point q holding the face supremum of each C₁(𝔚) at the point holding sup_p C₁(𝔚). Kind U unless
marked; D and J when the split C₁^(D) + C₁^(J) gives the constant there.

| family | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, one word** | **0.667 / 0.70 / 0.18 / −0.016** | **0.669 / 0.70 / 0.18 / −0.017** | **0.842 / 0.72 / 0.21 / −0.010** | **0.727 / 0.77 / 0.20 / −0.017** |
| Γ (count 7) | 0.667 / 0.63 / 0.50 / −0.045 | 0.669 / 0.64 / 0.50 / −0.045 | 0.842 / 0.63 / 0.50 / −0.021 | 0.727 / 0.71 / 0.50 / −0.042 |
| 𝔚₂ (49) | 0.667 / 0.60 / 0.85 / −0.079 | D 0.669 / 1.00 / 0.96 / −0.164; J 0.16 / 0.71 / −0.016 | 0.879 / 0.57 / 0.84 / −0.026 | 0.727 / 0.67 / 0.84 / −0.072 |
| 𝔚₃ (343) | 0.667 / 0.58 / 0.97 / −0.091 | D 0.669 / 1.00 / 0.99 / −0.173; J 0.15 / 0.94 / −0.021 | D 0.879 / 1.00 / 0.95 / −0.053; J 0.11 / 0.98 / −0.006 | D 0.727 / 1.00 / 1.00 / −0.138; J 0.32 / 0.93 / −0.037 |
| C₁^υ(ΓB) at the operative point (at ω^υ) | 0.674 / 0.65 / 0.34 / −0.030 | 0.669 / 0.66 / 0.34 / −0.031 | 0.879 / 0.62 / 0.50 / −0.016 | 0.727 / 0.71 / 0.50 / −0.042 |
| **level 4, one word** | **0.668 / 0.83 / 0.27 / −0.030** | **0.669 / 0.83 / 0.28 / −0.031** | **0.842 / 0.85 / 0.32 / −0.018** | **0.727 / 0.78 / 0.20 / −0.017** |
| Γ | 0.667 / 0.72 / 0.50 / −0.052 | 0.669 / 0.74 / 0.50 / −0.052 | 0.842 / 0.74 / 0.50 / −0.025 | 0.727 / 0.72 / 0.50 / −0.042 |
| C₁^υ at the operative point | 0.674 / 0.75 / 0.43 / −0.045 | 0.669 / 0.77 / 0.40 / −0.043 | 0.879 / 0.73 / 0.50 / −0.019 | 0.727 / 0.72 / 0.50 / −0.042 |

- **K_rec^r(q)/(𝔨_♯K_rec(q)) is 0.667–0.674 in D_A and 0.73–0.88 in D\*** where the suprema sit, close to the writer's
  medians (0.638 / 0.638 / 0.665 / 0.663, from G0q). In D\* the suprema sit where λ_M^(−½) is near |T|⁻¹
  (log₁₀ ratio +0.08 to +0.26).
- **k₁ carries 57–85 % of the bracket** of the U integrands (100 % of 𝔩_D in D, 11–32 % of 𝔩_J + (2ϖ′)^½ in J). The rest
  is the 𝔯_♯ and 𝔄 parts and (2ϖ′)^½.
- **The bracket term is only part of the integrand.** At fixed 𝔲₁ the integrand is (𝔲₁ + 18𝔲₁⁻¹|D̂∂_γ|²)(μ^½ + ϖ′^½)² +
  2𝔲₁⁻¹|∂_γ|²(bracket)². 𝔲₁ balances the two terms for Γ, so the bracket term is half of Γ's integrand, 18–32 % of the
  one word's, and 84–100 % of 𝔚₂'s and 𝔚₃'s.
- **So the falls follow the bracket's share:** 0.010–0.031 for the one word, 0.021–0.052 for Γ, up to 0.09 (U) or 0.17
  (D) for the 𝔚_b, against the writer's ceiling of 0.199.

**3. The fall of the one-word C₁** (log₁₀ sup C₁ over the points, main against the check, at the check's μ;
`c1T.py`):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, at the optimum's x (0.17 / 0.17 / 0.10 / 0.14)** | **−0.016** | **−0.017** | **−0.010** | **−0.017** |
| level 6, over x = 0.03 … 0.17 | −0.037 … −0.016 | −0.039 … −0.017 | −0.017 … −0.008 | −0.033 … −0.015 |
| level 6, C₁(Γ); 𝔚₂; 𝔚₃ at the optimum's x | −0.045; −0.079; −0.091 | −0.045; −0.080; −0.089 | −0.021; −0.031; −0.037 | −0.042; −0.072; −0.082 |
| **level 4, at the optimum's x (0.05 / 0.05 / 0.03 / 0.14)** | **−0.027** | **−0.031** | **−0.018** | **−0.017** |
| level 4, C₁(Γ) there | −0.046 | −0.052 | −0.025 | −0.042 |
| the entry C₁ at 𝔰_\*'s θ-weighted supremum, level 6; level 4 | −0.016; −0.027 (switch 1 alone, at G0s's μ 10⁻⁵ and x 0.06) | −0.017; −0.031 | −0.010; −0.021 | −0.017; −0.017 |

- The one-word C₁ falls least of all the constants: its bracket term is the smallest share of its integrand. It falls
  more at small x, where the nonlinear parts weigh less against the fixed parts (−0.037 at x = 0.03).

## G0t.4 The prices of the next levers, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with P-GRD18 in force, on three-value μ grids around each optimum
(`prT.py`). "After it" is the lead of 𝔰_\*'s θ-weighted supremum at the new optimum: which entry leads, by how much over
the next, and what the next is.

**Level 6** (against the P-GRD18 targets of §G0t.0):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^υ(ΓB) ÷ 2** (in 𝔨_rec^r) | **+0.271** | **+0.262** | **+0.289** | **+0.288** |
| after it | C₁ leads, the entry 0.013 below | C₁ leads, the entry 0.021 below | the entry leads C₁ by 0.082 | the entry leads C₁ by 0.054 |
| **every factor at p ÷ 2** (K_♯^υ, 𝔷₁^υ, 𝔷₂^υ: the analogue of G0s's 𝔨_♯K_rec ÷ 2) | **+0.271** | **+0.262** | **+0.294** | **+0.296** |
| after it | C₁ leads by 0.025 | C₁ leads by 0.038 | the entry leads by 0.076 | the entry leads by 0.046 |
| **C₁ (one word) ÷ 2** (the entry C₁ and C₁^r({B}) in the 𝔷₁ term) | **+0.006** | **+0.009** | **+0.003** | **+0.004** |
| after it, the entry over the next | +0.487 (C_P⁰) | +0.555 (C₁) | +0.499 (C_P⁰) | +0.639 (C₁) |
| **C₁^υ(ΓB) ÷ 2 and C₁ ÷ 2 together** | **+0.296** | **+0.300** | **+0.294** | **+0.296** |
| after it, the entry over the next | +0.197 (C_P⁰) | +0.263 (C₁) | +0.207 (C_P⁰) | +0.347 (C₁) |
| **C_P⁰ ÷ 2** (wherever it enters: the entries, 𝔎, route (𝔯)'s 𝔯_ϱ^f) | **0.000** | **0.000** | **0.000** | **0.000** |
| **υ on [7⁻³, 7³]** in place of [1/7, 7] (the price of thm:tl5-hfr's range; the parts with ϱ and η₀ would then need their own proof) | **+0.002** | **+0.002** | **0.000** | **0.000** |
| (G0s, on P-GRD17: C₁^k(ΓB) ÷ 2; 𝔨_♯K_rec ÷ 2; C₁ ÷ 2) | (+0.289; +0.297; +0.004) | (+0.290; +0.300; +0.005) | (+0.291; +0.295; +0.002) | (+0.292; +0.297; +0.002) |

- **The leading entry's C₁ part still pays nearly its whole 0.30 in D\*** (+0.289 / +0.288). C₁^υ(ΓB) is 97 % of 𝔐_r^(2)
  at the operative point.
- **In D_A it pays only up to the one-word C₁**, which is now 0.271 / 0.262 below the entry (0.399 / 0.390 in G0s).
  - The gains +0.271 / +0.262 are those margins.
  - After the halving, C₁ holds 𝔰_\*'s supremum, 0.013 / 0.021 above the entry.
- **So C₁ is the ceiling.** Halving C₁ alone pays only +0.003 to +0.009, through the 𝔷₁ term. Halving C₁^υ and C₁
  together pays +0.294 to +0.300, the whole factor.
- **After that, C_P⁰ is the next ceiling at seed 1**, 0.197 (D_A) and 0.207 (D\*) below the entry; at seed 2 it is C₁
  again, 0.26 / 0.35 below. C_P⁰ ÷ 2 alone pays nothing now (it leads nowhere). This round does not touch it.
- **The bound 1/7 costs 0.002 in D_A, and nothing in D\*** (where υ₀ ≈ 0.18–0.30 is admissible).
  - The level-6 profile keeps falling below 1/7, but slowly: at level 4 the same point gains 0.004 more from 1/7 to
    0.081.
  - This agrees with the review's m3 estimate (0.004). The range is not worth a new proof.
- **C₁^υ(ΓB), C₁ and C_P⁰ ÷ 2 together** (seed 1 only): +0.296 (D_A) and +0.294 (D\*), the same as without C_P⁰. After
  the two halvings, C_P⁰ is still 0.20 below the entry, so its halving can only pay for a further fall of the entry.

**Level 4** (against the P-GRD18 targets of §G0t.0; thm:tl5-hfr4):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^υ ÷ 2** (in 𝔨_rec^r) | **+0.209** | **+0.224** | **+0.295** | **+0.285** |
| after it: what binds; 𝔰_\*'s supremum | the closing (𝔰_\* 0.00); C_P⁰ leads, C₁ 0.026 and the entry 0.069 below; x 0.05 → 0.06 | the closing (𝔰_\* 0.33); C₁ leads, the entry 0.032 below | 𝔰_\* (closing 0.34); the entry leads C_P⁰ by 0.013 | the closing (𝔰_\* 0.01); the entry leads C₁ by 0.044 |
| **every factor at p ÷ 2** (K_♯^υ, 𝔷₁^υ, 𝔷₂^υ, in 𝔨_rec^r) | **+0.209** | **+0.225** | **+0.301** | **+0.292** |
| **C₁ (one word) ÷ 2** (the entry C₁ and the 𝔷₁ term) | **+0.004** | **+0.009** | **+0.003** | **+0.004** |
| **C₁^υ ÷ 2 and C₁ ÷ 2 together** | **+0.212** (at μ 10⁻⁵, x 0.06) | **+0.254** | **+0.301** | **+0.292** |
| after it: what binds; 𝔰_\*'s supremum | the closing (𝔰_\* 0.28); C_P⁰ leads, the entry 0.015 below | the closing (𝔰_\* 0.35); the entry leads C_P⁰ by 0.166 | 𝔰_\* (closing 0.34); the entry leads C_P⁰ by 0.007 | the closing (𝔰_\* 0.01); the entry leads C₁ by 0.337 |
| **C_P⁰ ÷ 2** (wherever it enters) | **0.000** | **0.000** | **0.000** | **0.000** |
| **C₁^υ ÷ 2 and C_P⁰ ÷ 2** (seed 1 only) | **+0.236** | – | **+0.295** | – |
| **C₁^υ, C₁ and C_P⁰ ÷ 2 together** (seed 1 only) | **+0.286** (at μ 10⁻⁵, x 0.02, ϑ 0.0019 / 0.01, 𝔰₁^v 1.97 × 10⁻⁵) | – | **+0.301** | – |
| (G0s's level-4 price, on round 16: kind 1 taking ω) | (+0.255) | (+0.221) | (+0.120) | (+0.131) |

- **The leading entry's C₁ part pays +0.21 to +0.30 at level 4.** In D\* that is nearly the whole factor. In D_A it stops
  earlier, for two reasons:
  - at seed 1 C_P⁰ (0.198 below the entry) and C₁ (0.248 below) take 𝔰_\*'s supremum, and the closing comes to bind with
    them;
  - at seed 2 the closing binds already, and C₁ (0.251 below) takes 𝔰_\*'s supremum.
- **After it the closing binds in three of the four cases** (at seed 1 D\* 𝔰_\* still binds, 0.34 from it). So at level 4
  the next lever after the entry is S_F as much as 𝔰_\*.
- **The one-word C₁ and C_P⁰ lead nowhere at the optimum**, so halving either alone pays +0.003 to +0.009 (C₁, through
  the 𝔷₁ term) or nothing (C_P⁰).
- **Halved together with C₁^υ, C₁ adds +0.003 to +0.030** (+0.212 / +0.254 / +0.301 / +0.292).
  - After that, C_P⁰ is the ceiling at seed 1 (D_A: it holds 𝔰_\*'s supremum; D\*: 0.007 below the entry).
  - Halving C_P⁰ too gives +0.286 at seed 1 D_A, at μ = 10⁻⁵ with a new pair and 𝔰₁^v (confirmed on μ = 10⁻⁴ … 3 × 10⁻⁶).
    It gives nothing more at seed 1 D\*, where the entry still leads (C_P⁰ is 0.007 below it there).

## G0t.5 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4).
- **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at level 4), as in S-RULE §1 and §G0s.4.
- Figures are log₁₀ at the max-min optimum of each case. One tenth is the same figure minus 1.

**Level 4, P-GRD18's constants (thm:tl5-hfr4, υ per point by `min`, the last level-4 theorem):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point; median) | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−21.49** | **−21.38** | f, by 0.11 | **−22.49; −22.38** | 3 × 10⁻⁶ | 0.05 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.6 | 0.081; 0.069 | 𝔰_\* (closing 0.04 away) | ε (𝔯: −19.53; 𝔰_\*: −16.01) |
| **(2, D\*)** | **−25.54** | **−25.10** | f, by 0.44 | **−26.54; −26.10** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.1 | 0.182; 0.132 | 𝔰_\* (closing 0.00 away) | ε (−21.13; −17.61) |
| **(1, D\*)** | **−28.38** | **−28.17** | f, by 0.21 | **−29.38; −29.17** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.6 | 0.296; 0.103 | 𝔰_\* (closing 0.36 away) | ε (−24.95; −19.52) |
| (2, D_A) | −20.45 | −20.40 | f, by 0.05 | −21.45; −21.40 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−17.6 | 0.121; 0.064 | the closing (𝔰_\* 0.30 away) | ε (−18.16; −14.90) |
| (G0s, round 16: f; ϱ) | (−21.65; −21.51 / −25.66; −25.22 / −28.49; −28.28 / −20.60; −20.55, in this order) | | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1, the 𝔯 budget 10⁻³ and 𝔤₁ at 𝔰_♭ = 10⁻⁴.

**Level 6, P-GRD18 (thm:tl5-hfr), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point; median) | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.32** | **−24.58** | f, by 3.74 | **−29.32; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 1 | 0.999; 10^−21.6 | 1/7; 1/7 | 𝔰_\* (closing 3.28 away) | 𝔰_\*'s ϱ term (−21.67; −23.01) |
| **(2, D\*)** | **−32.82** | **−27.50** | f, by 5.33 | **−33.82; −28.50** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 4.4 × 10⁻⁴; 0.01 | 10⁻⁴; 1 | 0.999; 10^−24.2 | 0.182; 0.155 | 𝔰_\* (4.43) | 𝔰_\* (−23.32; −24.64) |
| **(1, D\*)** | **−37.06** | **−30.01** | f, by 7.05 | **−38.06; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.999; 10^−25.0 | 0.296; 0.155 | 𝔰_\* (4.91) | 𝔰_\* (−27.94; −26.48) |
| (2, D_A) | −26.31 | −23.30 | f, by 3.00 | −27.31; −24.30 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 1 | 0.999; 10^−20.7 | 1/7; 1/7 | 𝔰_\* (2.65) | 𝔰_\* (−19.45; −22.30) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **f is the stricter in every case at both levels**, as in G0s.
  - At level 4 by 0.05–0.44 only, because the split of ε (0.95) balances the two.
  - At level 6 by 3.0–7.1 decades. ϱ does not move at level 6: the parts with ϱ and η₀ are kept.
- **f rises by the headline gains; ϱ rises by +0.13 / +0.12 / +0.11 / +0.15 at level 4.** The split is the same and ϱ is
  ε's, so ϱ follows leps, the margin of 𝔰_\* and the closing.
- **At level 4 the pair can be traded along the split** (deduced, from the rule's formulas at the optimum's other
  parameters). f moves by log₁₀(sp/0.95) and ϱ by log₁₀((1 − sp)/0.05), until 𝔯's or 𝔰_\*'s bound on ϱ takes over:

| split sp (f; ϱ) | 0.99 | 0.95 (the optimum) | 0.8 | 0.5 |
|---|---|---|---|---|
| (1, D_A) | −21.47; −22.08 | −21.49; −21.38 | −21.56; −20.78 | −21.77; −20.38 |
| (2, D\*) | −25.52; −25.80 | −25.54; −25.10 | −25.62; −24.50 | −25.82; −24.10 |
| (1, D\*) | −28.36; −28.87 | −28.38; −28.17 | −28.45; −27.57 | −28.66; −27.17 |
| (2, D_A) | −20.43; −21.10 | −20.45; −20.40 | −20.52; −19.80 | −20.73; −19.40 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy 1.0 decade of ϱ for 0.28 of f
  (sp = 0.5), as in G0s. 𝔯's bound on ϱ is 1.8–4.0 decades away and does not bind before sp = 0.5.
- At level 6, ϱ is set by 𝔰_\*'s ϱ term, so the split does not move it; f falls by log₁₀(sp/0.999).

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
- **The weights are kept** (the Remark: 𝔲₀, 𝔲₁, … unchanged). 𝔲₁ and the code's three face-weight searches use the
  brackets with 𝔨_♯K_rec. Re-forming 𝔲₁ from the brackets with index r is admissible (𝔲₁ is a free positive function,
  and the code keeps 𝔲₁ ≥ 1, which C_(1,ϱ)^l needs) and adds 0.001–0.024 (§G0t.1). Re-optimising the face weights was
  not tried.
- **𝔥 = HMAX** (2.0 × 10⁻⁴ in D_A, 4.5 × 10⁻⁵ in D\*, ≥ 𝔰₁^v in every row) in K_rec^r, 𝔨_T, 𝔨_R and 𝔨_tr, as for 𝔨_♯.
  These are nondecreasing in 𝔥, so this is conservative, by O(𝔥) ≈ 10⁻⁴ relative.
- **Kinds 2 and 3 take one factor ω^υ**, kind 3 through the code's stacked-rows bound with weighted rows (G0s's
  convention), not the operator norm 𝔞_𝔄^υ. Kind 3's share is 0.000–0.028 (§G0t.3), so this is worth ≤ 0.003 decades.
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
- **The container restart** (about 19:48) cut off one job, switch 1 alone at seed 1 D_A level 6, before it wrote its
  record.
  - Its partial log is kept as `r_s1_N6_-2.0_face.log.cut`. The whole switch-off queue was rerun from the start.
  - Every record used here was written at its job's end (the program writes its json once, last), and parsed.
- **G0s's `G0S_C1E` acted at level 6 only.** The first level-4 runs of the one-word-C₁ prices therefore scaled nothing,
  and are kept as `*.noC1E.json`. `patchT.py` now scales C₁ at level 4 too; the level-4 C₁ prices of §G0t.4 are the
  reruns.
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
- **The runner.** `runT.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19; an optional MU list replaces the μ
  grid. Its variants are `main`, `chk`, `chkf`, `smoke`, `face`, `split`, `cap`, `u1r`, `u1rs`, `c1k`, `ks`, `c1e`,
  `css`, `cp0`, `wide`, `c1kc1e`, `c1kcp0`, `allh` and `dg`.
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
