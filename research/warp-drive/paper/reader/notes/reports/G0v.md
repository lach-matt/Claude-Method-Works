# G0v: the twentieth sharpening (P-GRD20, the forms of the leaves along the curves and the parts with |Ψ|² of both densities) on top of P-GRD19, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0v/` and ran
under `nice -n 19`, at most two at a time.
- Each queue ran under its own scheduler, and every job wrote its record at its end (`levelV_*.json`, one line in
  `runs.done`). Two of my chain shells, which only waited for the queue before and then started a scheduler, ran past 100
  minutes (about 110 and 112): I stopped the second's shell, and the two waiting behind it, by PID, and from then on
  started every scheduler myself; no job was cut and no record lost (§G0v.6).
- I touched no process except my own, and killed only my own, by exact PID: the first scheduler of queue A and its two
  jobs, after a bug in an array dump (the queue was rerun), three chain shells (above) and one of my own wait loops. The
  reference solver under `bsolv/` (PID 15912, nice 5) ran beside mine throughout and was not touched.

I read nothing under method/, drive/, extracted/ or recovered/. G0u (`g0u/G0u.md`, also notes/reports/G0u.md) is the
baseline throughout; `g0u/` and `p20n/` are left as they were (I read p20n's records and rebuilt its program in `g0v/`).

**What I evaluated.** P-GRD20: sec:tl5-hfj, Section 57.35 of chapter 87, merged at 59758337 (branch ccr-af9edcf6-9a60sz,
87:8906–9163), from the reader's fixed copy `g0v/P-GRD20_ff24220a.md` (md5 dba0dcfa) with its Placement and Comparison,
and `g0v/ch87_59758337.md` (md5 431c1a7b); with them the writer's report notes/reports/P-GRD20.md and the reader's
review notes/reviews/R-P-GRD20.md (CONFIRMED WITH THE FIXED COPY; its m1 is item 1 below). I applied it on top of G0u's
code: P-GRD19 at both levels (both routes, the rebalanced weights, υ per point by G0t's rule), and everything G0u kept.

**The program.** `levelX.py`, built by `mkV.py` from the same three parts as the writer's `p20n/levelW.py` (G0l's head,
G0t's middle, G0u's tail). `mkV.py` first applies the writer's patches verbatim and writes `levelW_rebuilt.py`, which
equals `p20n/levelW.py` byte for byte (checked by cmp, computed), and then applies mine. The reader read the writer's
patch (R-P-GRD20 §6) and I found it sound: its weight, its cost and its two other switches are kept as they are.

**The three changes, as switches** (all off by default; with all of them off the program is G0u's):
- **The forms along the curves (lem:tl5-hfj-forms, lem:tl5-hfj-face (b)).**
  - On each face the family λ(v)² h₀ with λ = e^(L(v_p − v)/6) for the steps of first order. So ℓ_γ = L/6, the cost 6ℓ_γ =
    L is added to the coefficient of the part with |B|² of every first-order integrand (gNEW's cX), and 𝔳₀⁶ under
    every first-order face supremum carries the weight e^(−L(v_p − v)); 𝔴₀(p) does not change, as λ(v_p) = 1.
  - For the zeroth-order steps (`G0V_L0`) λ = e^(L₀(v_p − v)/4): the weight e^(−L₀(v_p − v)) on 𝔳₀⁴ and the cost 4ℓ_γ =
    L₀ added to 𝔲₀^a wherever 𝔲₀^a stands in eq:tl5-hfa-cs (the first way, both parts of the second, the word h).
  - The terms on S_a take the family's form there, λ(1/2)² h₀: they carry e^(−L(v_p − 1/2)) (the writer kept them
    unweighted, which is conservative; R-P-GRD20 §2 notes the fall). v runs over [1/2, 3.5] on these grids, so L of
    order one already localises the suprema near the leaf of p, and the cost L is small against 𝔲₁ (10²–10⁴).
- **The whole part with |Ψ|² of the face density (lem:tl5-hfj-face (a))**: the writer's `P20K0`, 𝔨₀^j = 1/(2Ω̂²(z̲ +
  κ′z)) in 𝔨₂^j = max(𝔨₀^j, 𝔨₂′) of the first-order bracket and in both ways of the zeroth-order steps.
- **The conversion through the parts of both densities (lem:tl5-hfj-conv), 𝔫 per point** (`G0V_NW = w`): at each point
  the share 𝔫 of a grid (0, 0.005, 0.01, …, 0.9, 1 and z̲/c, twenty values) whose pair (𝔣^o, 𝔣^i) is at most (𝔣₂^o,
  𝔣₂^i) in both entries and which minimises (1 − w) log(𝔣^o/𝔣₂^o) + w log(𝔣^i/𝔣₂^i); at a point where no share is
  dominated, the old pair (there is no such point here). w = 0 gives 𝔫 = 0 at every point, the writer's `P20CONV=0`; w =
  1/2 minimises the product 𝔣^o𝔣^i.

**One family per face for each order of step (the reader's m1; `G0V_ONE`).** The theorems take, for each face Σ₁(a, b),
one family of forms for all the steps of first order, their parts with ϱ and η₀ included, and one for those of zeroth
order. G0u's code (and the writer's) chooses the form of each face separately for each constant: three searches, each
constant taking per face the best candidate by its own face maximum, and separate searches for C_(1,ϱ) and for the terms
on S_a.
- **First order.** For each μ and each face, one pair (form, L): every first-order constant at that μ is formed with it,
  at every x and ω: the one word and the families 𝔚_b (n = 1, 7, 49, 343), C₁^(υ,j)(ΓB) at every ω of the grid, the s₂,
  s₃ diagnostics, C_(1,ϱ)^j and the terms on S_a (C_(1,0) for every ν). The pair is chosen per face by Γ's new integrand
  at x_D (max over the leaf of p of 𝔴₀(p)⁶ times the weighted face supremum of 𝔳₀⁶ g, the code's own objective) among
  the candidate forms G0u's three searches give and one more, a search retargeted to Γ's new integrand at L = 3, each
  with every L of the grid {0, 0.3, 1, 2, 3, 5, 10, 30}. The forms and L may depend on μ, which is a parameter of the
  theorems.
- **Zeroth order.** For each (μ, t) and each face, one of G0u's three candidate forms for C_S^(f,j), C_S^(h,j) and the
  terms on S_a (C_(0,0) and C_(0,0)^h = ρC_(0,0)), chosen by the face maximum of max(𝔤₁ρC_S^(h,j), C_S^(f,j)), that is
  C_P^(0,j)'s.
- Each constant of the family is evaluated exactly at its face's own form and L (`famLM`, `famF`: the leaf-by-leaf
  maximum over the face, the weight and the cost included), not through G0u's candidate machinery. The per-constant
  constants of the same run are kept beside it for the records (`onef`, `one0`).
- 𝔴₀ is a property of the face's form at p, so one family per face is one 𝔴₀(p) per face for all the first-order
  constants.
- **The level-4 products** keep lem:tl5-hfe-face (c) with their own forms (face4opt), as the text keeps them (R-P-GRD20
  §2).

**The weights.** The theorems hold for any positive continuous 𝔲₀, 𝔲₁ (and υ, 𝔫).
- 𝔲₁: G0u's rule (𝔲₁ := (Y′/X′)^½ of Γ's bracket of index r), with 𝔨₂^j in X′ and Y′ when the face density is on. The
  cost L does not move the pointwise minimiser of (𝔲₁ + 6|D̂∂_γ| + L)X′ + 𝔲₁⁻¹Y′, which is (Y′/X′)^½ for every L
  (deduced), so "rebalanced for the cost" is G0u's rule unchanged; 𝔲₁ ≥ 1/2 is kept (it is 10²–10⁴).
- 𝔲₀: G0u's rule (minimise max(g_f, (𝔤₁ρ)²g_h) per point) on the new brackets, with the cost L₀ when the zeroth-order
  forms are on.
- **The containment weights** (`G0V_WOLD = 1`): 𝔲₁, 𝔲₀ and the targets of the zeroth-order searches formed with the old
  𝔨₀ = 1/(2Ω̂²z̲), so exactly G0u's, and every integrand with the new 𝔨₀^j: the setting of the theorems' last claims.

**New prices** (hypothetical scalings, not proved): `G0V_CSHS` (C_S^(h,j) scaled wherever it enters), `G0V_KBS` (𝔨_B
scaled), `G0V_KBSPLIT` (every monomial of 𝔎^D converted through 𝒟_g alone, 2Ω̂²𝒟_g² ≤ (1/c)e_o + e_i, so the
Cauchy–Schwarz pair with 𝔨_o = 1/c and any 𝔨_i′ ∈ [1, 1/z], chosen per point by the rule and taken where dominated: an
upper figure for the 𝔨_B split), `G0V_CVRS` (the coefficient of ϱ in ε, conv_r, scaled). G0u's switches act as before
(`G0T_CP0S`, `G0S_C1K`, `G0S_C1E`, `G0U_SFS`, `G0K_C1RS`, `G0U_KAP1/KAP0`, …).

**Records.** The S_F split (log₁₀ of its e_o and e_i parts) in the rule record's dict; per μ the one family's choices
(the share of faces at each L and each candidate form) and its constants against the per-constant ones of the same run;
npz dumps (`G0V_NPZ`) of the first- and zeroth-order constants for the pointwise containment check.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0v/` (§G0v.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0u, P-GRD20, the writer's report or records (p20n/), or R-P-GRD20, cited.

**Checks** (computed).
- **With the three changes off** (`chk`: no P-GRD20 switch, G0u's full μ grid) the program reproduces G0u's main exactly
  in all eight cases, in every key of the rule record (largest difference 0):
  - level 6: −28.203 / −26.186 / −36.972 / −32.735;
  - level 4: −21.372 / −20.339 / −28.293 / −25.457.
  On four-value μ grids (`chkz`, the grids of the containment check) the eight targets are the same to the digit, and
  other entries of the record differ by up to 6 × 10⁻⁵: one of G0u's candidate face forms is searched at the middle μ of
  the run's grid, so the per-constant constants depend slightly on the grid. Every comparison below is on like grids.
- **The writer's program is reproduced:** `levelW_rebuilt.py` = `p20n/levelW.py` byte for byte, and my `w30` (the
  writer's settings: forms per constant at L = 30, the face density, 𝔫 = 0) gives the writer's `_wall30` records with
  difference 0 in every rule key (level 4 seed 1 D_A, level 6 seed 2 D_A, on the writer's grids).
- **The containment** (`cont`: forms constant, the face density and the conversion on, 𝔫 = 0, G0u's weights 𝔲₀, 𝔲₁
  exactly (`G0V_WOLD`), against `chkz` on the same grids; the arrays of every first-order constant at x_D and of
  C_S^(f,j), C_S^(h,j) for every μ compared point by point, `cmpV.py`):
  - **no supremum rises**: of the 25 (level 4) or 33 (level 6) first-order arrays, of C_P^(0,j), and of C_S^(h,j); the
    one exception is C_S^(f,j) at seed 2 D\*, μ = 10⁻⁵ (+0.008), where the leaf weight t of h chosen for C_P⁰ moved
    (0.05 against 0.03): at the same t no supremum rises, and C_P^(0,j)'s does not rise there either;
  - **pointwise**, the first-order constants rise nowhere by more than +0.0035 decade (seed 2 D\* at level 4; +0.0008 at
    level 6 seed 1 D_A) and fall by up to 0.03–0.11 at a point, and C_P^(0,j) rises by up to +0.0067 at a point (seed 1
    D\*): this is the per-face choice of the face form by the face maximum, as in G0u §G0u.6, not the constants;
  - **no target is worse**: level 4 +0.210 / +0.314 / +0.000 / +0.003, level 6 +0.000 in all four (the conversion alone,
    at G0u's weights).
- **One family at constant forms** (`O`: one family per face for each order of step, L = 0, the changes off) gives G0u's
  eight targets to the digit: the per-constant choice of the forms that G0f–G0u used is worth nothing at P-GRD19's
  optimum.

---
## G0v.0 The headline (computed)

All three changes, as the theorems allow: one family per face for each order of step (first order: one (form, L) per
face and μ for every first-order constant, C_(1,ϱ)^j and the terms on S_a included; zeroth order: one form per face and
(μ, t), constant along the curves), L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, 𝔫 per point by the rule w = ½, 𝔲₁ by
G0u's rule on the bracket with 𝔨₂^j (the cost does not move it), on three-value μ grids around the optimum (`FKC_w5`;
the same optima on the full grid with 𝔫 = 0, `FKC`).

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD20 (thm:tl5-hfj), one family** | **10^−28.006** | **10^−25.762** | **10^−36.850** | **10^−32.345** |
| G0u (P-GRD19) | −28.203 | −26.186 | −36.972 | −32.735 |
| **gain** | **+0.197** | **+0.424** | **+0.122** | **+0.391** |
| the writer's figure, forms per constant, L = 30 (record, `_wall30`) | −28.007 (+0.196) | −25.766 (+0.421) | −36.849 (+0.122) | −32.346 (+0.390) |
| writer's upper figure for the forms (record, `_wtip`; to the resolution of the form search) | +0.197 | – | – | – |
| of the gain: the forms; the face density; the conversion (§G0v.1) | +0.197; 0; 0 | +0.424; 0; 0 | +0.122; 0; 0 | +0.391; 0; 0 |
| what binds afterwards | 𝔰_\* (the entry 𝔐^(2)), closing 3.89 away | 𝔰_\*, 3.10 | 𝔰_\*, 6.00 | 𝔰_\*, 5.38 |
| f / ϱ | −28.01 / −24.58 | −25.76 / −23.26 | −36.85 / −30.01 | −32.35 / −27.44 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ (G0u's in all four) | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| log₁₀ S_F (G0u) | 17.59 (18.40) | 16.16 (17.04) | 23.80 (25.01) | 19.97 (21.31) |
| **level 4, P-GRD20 (thm:tl5-hfj4), one family** | **10^−20.963** | **10^−19.744** | **10^−28.164** | **10^−25.009** |
| G0u (P-GRD19) | −21.372 | −20.339 | −28.293 | −25.457 |
| **gain** | **+0.408** | **+0.594** | **+0.129** | **+0.448** |
| the writer's figure (record, `_wall30`) | −20.967 (+0.405) | −19.768 (+0.571) | −28.165 (+0.128) | −25.012 (+0.445) |
| writer's upper figure for the forms (record, `_wtip`) | +0.185 | – | – | – |
| what binds afterwards | 𝔰_\* (the entry 𝔨_rec), closing 0.09 away | the closing (𝔰_\* 0.11 away) | 𝔰_\*, closing 0.90 | 𝔰_\*, closing 0.40; **ϱ sets the target** (f −24.951) |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭; θ; split | 10⁻⁵; 0.06; 5.0 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴; 13/16; 0.95 | 3 × 10⁻⁵; 0.05; 1.97 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴; ⅞; 0.95 | 10⁻⁶; 0.03; 1.36 × 10⁻⁵; 0.0013; 0.03; 0.01; ⅞; 0.95 | 10⁻⁵; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴; 1; 0.7 |
| (G0u: μ; x; 𝔰_♭; θ; split) | (3 × 10⁻⁶; 0.05; 10⁻⁴; 13/16; 0.95) | (the same) | (10⁻⁶; 0.03; 10⁻⁴; ⅞; 0.95) | (3 × 10⁻⁶; 0.14; 10⁻⁴; ⅞; 0.95) |
| log₁₀ S_F (G0u) | 14.85 (15.56) | 13.76 (14.60) | 20.90 (21.69) | 18.07 (19.26) |

- **The gain is +0.122 to +0.424 at level 6 and +0.129 to +0.594 at level 4**, and at level 6 it is the forms' alone:
  the face density and the conversion give 0.000 there, the closing being 3–6 decades away (§G0v.1). At level 6 the
  optimum is G0u's in all four cases; at level 4 it moves at three (§G0v.5).
- **Measured as the theorems allow, with one family per face for each order of step, the figures are the writer's or a
  little above them** (+0.000 to +0.005 from L per face against L = 30; +0.018 at level 4 seed 2 D_A from 𝔫 per point).
  The per-constant choice of the forms that the writer's runs (and G0f–G0u) made is worth nothing here: like for like (L =
  3 everywhere, `pc3` against `one3`) and at constant forms (`O` against G0u) the targets are equal to the digit
  (§G0v.3).
- **At level 6 seed 1 D_A the gain reaches the writer's upper figure for the forms**, +0.197: no family can do better
  there (rem:tl5-hfj-what), to the resolution of the form search. The faces choose L mostly between 0 and 2 (median 0.3
  at seed 1, 1 at seed 2; above 3 at no more than 6 % of the faces): v runs over [1/2, 3.5], so a weight e^(−L(v_p − v))
  with L of order one already puts every face supremum at the leaf of p, and the cost L is about 0.1 % of 𝔲₁.
- **The conversion pays only at level 4**: alone +0.210 / +0.314 in D_A (the closing binds or nearly) and nothing in
  D\*; with the forms +0.408 / +0.594 / +0.129 / +0.448, more than the sum by +0.080 / +0.048 / 0.000 / +0.144 (§G0v.1).
- **The zeroth-order forms, which the writer kept constant, do pay where C_P⁰ is the ceiling**: on the forms alone at
  level 4 D_A they add +0.067 / +0.049, and at seed 1 D_A the forms of both orders reach the writer's upper figure
  there, +0.185; on all three they add +0.001, but they lower C_P⁰, the next ceiling at both levels, by up to 0.18 where
  𝔰_\* weighs it (§G0v.1, §G0v.2).
- **𝔫 per point adds +0.018 at level 4 seed 2 D_A**, the one case where the closing binds; S_F's e_i part leads its e_o
  part by 0.25–0.9 decades in every case, so a share of |Ψ|² through e_o lowers 𝔣^i, but the dominated shares are small
  (median 0.02 in D_A, 0.10 in D\*) and 𝔣^i falls by 0.01 (D_A) and 0.04 (D\*) more at the median (§G0v.3).

## G0v.1 Each change alone, and the pairs (computed)

One family per face for each order of step in every run; three-value μ grids around the headline's optimum (`mkq.py`); 𝔫
by the rule w = ½ wherever the conversion is on; L per face from the grid wherever the forms are on. The base is `O`,
P-GRD19 with one family at constant forms, which is G0u's target in all eight cases.

| target (gain on G0u) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, all three** | **−28.006 (+0.197)** | **−25.762 (+0.424)** | **−36.850 (+0.122)** | **−32.345 (+0.391)** |
| the forms alone (F) | −28.006 (+0.197) | −25.762 (+0.424) | −36.850 (+0.122) | −32.345 (+0.391) |
| the face density alone (K) | −28.203 (0.000) | −26.186 (0.000) | −36.972 (0.000) | −32.735 (0.000) |
| the conversion alone (C) | −28.203 (0.000) | −26.186 (0.000) | −36.972 (0.000) | −32.735 (0.000) |
| F and K; F and C; K and C | +0.197; +0.197; 0.000 | +0.424; +0.424; 0.000 | +0.122; +0.122; 0.000 | +0.391; +0.391; 0.000 |
| **level 4, all three** | **−20.963 (+0.408)** | **−19.744 (+0.594)** | **−28.164 (+0.129)** | **−25.009 (+0.448)** |
| the forms alone (F) | −21.254 (+0.118) | −20.107 (+0.232) | −28.164 (+0.129) | −25.156 (+0.301) |
| the face density alone (K) | −21.372 (0.000) | −20.338 (0.000) | −28.293 (0.000) | −25.457 (0.000) |
| the conversion alone (C) | −21.162 (+0.210) | −20.024 (+0.314) | −28.293 (0.000) | −25.454 (+0.003) |
| F and K | −21.254 (+0.118) | −20.107 (+0.232) | −28.164 (+0.129) | −25.156 (+0.301) |
| **F and C** | **−20.963 (+0.408)** | **−19.745 (+0.594)** | −28.164 (+0.129) | **−25.009 (+0.448)** |
| K and C | −21.162 (+0.210) | −20.024 (+0.314) | −28.293 (0.000) | −25.454 (+0.003) |
| F and C less the sum of F and C alone (deduced) | **+0.080** | **+0.048** | 0.000 | **+0.144** |
| **the zeroth-order forms on top of the forms alone**, L₀ = 0.3 / 1 (`FZ`) | **−21.187 (+0.185) / −21.187 (+0.185)** | **−20.058 (+0.280) / −20.062 (+0.276)** | not run | not run |
| the zeroth-order forms on top of all three, L₀ = 0.1 / 0.3 (`FKCz`) | 0.000 / 0.000 | +0.001 / +0.001 | 0.000 / 0.000 | 0.000 / 0.000 |
| 𝔫 = 0 in place of the rule (all three, full grid, `FKC`) | 0.000 | −0.018 | 0.000 | 0.000 |

- **The forms carry the whole gain at level 6 and the conversion none**; at level 4 the forms give +0.118 / +0.232 /
  +0.129 / +0.301 and the conversion +0.210 / +0.314 / 0.000 / +0.003.
- **The forms and the conversion together gain more than their sum at three cases of four** (+0.080 / +0.048 / 0.000 /
  +0.144, deduced from the computed targets), the writer's finding (record; +0.405 / +0.571 there) confirmed. The
  mechanism is the writer's "each frees the other's ceiling" (record, deduced there), and the runs show it (computed):
  - after the forms alone C_P⁰ leads 𝔰_\*'s supremum at seed 1 and seed 2 D_A and the closing is 0.10 / 0.04 away, so the
    closing is the next ceiling of the forms; the conversion lowers S_F by 0.55 / 0.57, and the forms' fall of the entry
    can then be taken (the optimum moves to μ = 10⁻⁵ at seed 1);
  - after the conversion alone 𝔰_\* binds with the closing 0.24 / 0.19 / 0.96 / 0.63 away, so 𝔰_\* is the ceiling of the
    conversion, which the forms lower;
  - at seed 2 D\* the forms alone end with the closing binding (𝔰_\* 0.02 away), and the conversion frees it: +0.448
    against +0.301; at seed 1 D\* 𝔰_\* binds after either, with the closing 0.30–0.96 away, and the two are additive.
- **The face density pays nothing**, alone or with either change, at either level (0.000; −0.001 at level 4 seed 2 D_A
  with the weights rebalanced for 𝔨₂^j). At G0u's weights it lowers the first-order constants by up to 0.03–0.11 at a
  point and none at its supremum, and it does not move C_P^(0,j)'s supremum (the containment check): 𝔨₀^j < 𝔨₀ matters
  only where 𝔨₀ > 𝔨₂′, and those points hold no supremum.
- **The zeroth-order forms pay wherever C_P^(0,j) is the ceiling.** On top of the first-order forms alone, where C_P⁰
  leads 𝔰_\*'s supremum, they add +0.067 / +0.049 at level 4 seed 1 / seed 2 D_A (L₀ = 0.3), and **at seed 1 D_A the
  forms of both orders then reach the writer's upper figure, +0.185** (record, `_wtip`, which replaces the zeroth-order
  faces by their last leaves too). On top of all three they add at most +0.001, as the conversion has moved the ceiling
  to the entry, but they lower C_P^(0,j) where 𝔰_\* weighs it by up to 0.18 (§G0v.2), so they pay again once the entry
  comes down (§G0v.4). The writer's reason for keeping them constant ("their weight is of order one, so 4ℓ_γ costs at
  once; and their face suprema sit at the leaf of p already", record) holds for the plain supremum of C_S (it rises by
  up to 0.006 with L₀), not for C_P⁰ at the operative point of 𝔰_\*: L₀ = 0.3 is a weight e^(−0.3(v_p − v)), up to
  e^(−0.9) on the earliest leaves, against 𝔲₀ of order one to ten.

## G0v.2 What binds afterwards (computed)

**Level 6.** The optimum (μ, pair, x, 𝔰₁^v, route) is G0u's in all four cases.
- **f binds, through 𝔰_\*'s term with A**; the closing is 3.89 / 3.10 / 6.00 / 5.38 decades away (G0u 3.28 / 2.65 / 4.91
  / 4.43: S_F falls by 0.81 / 0.88 / 1.21 / 1.34, the conversion's 0.6–1.0 and the entries'). ϱ is set by 𝔰_\*'s ϱ term
  and hardly moves (§G0v.5).
- **𝔰_\*'s θ-weighted supremum** at the optimum (log₁₀ of the entries of C_(∞,μ)^(2) at their weighted suprema):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the entry 𝔐_j^(2) over the next entry, now C_P^(0,j)** | **+0.231** | **+0.191** | **+0.358** | **+0.385** |
| C_P^(0,j) over C₁ (C₁ is now third) | +0.051 | +0.101 | +0.026 | +0.023 |
| (G0u: the entry over C₁; over C_P⁰) | (+0.285; +0.429) | (+0.275; +0.614) | (+0.382; +0.480) | (+0.367; +0.776) |
| the entries' own falls (same point as G0u's): 𝔐^(2); C₁; C_P⁰ | −0.197; −0.194; 0.000 | −0.424; −0.441; 0.000 | −0.122; −0.123; 0.000 | −0.391; −0.432; 0.000 |

- **The entry falls one for one with the target**, and the one-word C₁ falls with it (by as much at seed 1, by 0.02–0.04
  more at seed 2): both are first-order constants of the same family, weighted along the curves.
- **C_P^(0,j) does not move at all**: its zeroth-order family is constant along the curves, the face density lowers no
  supremum (the containment check: its supremum is unchanged, §Checks), and the conversion does not enter it. So it is
  now the next entry everywhere, 0.19–0.39 below the entry, and C₁ sits just under it.

**Level 4.**
- **What binds:** seed 1 D_A 𝔰_\* (the closing 0.09 away); seed 2 D_A the closing (𝔰_\* 0.11 away); seed 1 D\* 𝔰_\*
  (closing 0.90); seed 2 D\* 𝔰_\* (closing 0.40), with ϱ, through ε, setting the target at the split 0.7 (§G0v.5).
- **𝔰_\*'s θ-weighted supremum** (its entries are C_P^v's):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leader, by how much, over what** | **𝔨_rec^j by 0.023 over C_P⁰** | **C_P⁰ by 0.044 over 𝔨_rec^j** | **𝔨_rec^j by 0.157 over C_P⁰** | **𝔨_rec^j by 0.399 over C_P⁰** |
| the third entry, below the second | C₁, 0.246 | C₁, 0.275 | C₁, 0.188 | C₁, 0.028 |
| (G0u: the leader over the next) | (𝔨_rec by 0.152 over C_P⁰) | (𝔨_rec by 0.264 over C₁) | (𝔨_rec by 0.286 over C_P⁰) | (𝔨_rec by 0.361 over C₁) |
| the entries' falls at G0u's point: 𝔨_rec; C₁; C_P⁰ | −0.168; −0.167; 0.000 | −0.435; −0.447; 0.000 | −0.129; −0.130; 0.000 | −0.380; −0.431; 0.000 |

- **C_P^(0,j) is next to the entry or leads 𝔰_\*'s supremum in all four cases**, as the writer says (record): 0.023
  below it at seed 1 D_A, leading by 0.044 at seed 2 D_A (where the closing binds, so 𝔰_\*'s supremum does not set the
  target), 0.157 and 0.399 below it in D\*.
- **After the forms alone** C_P⁰ leads 𝔰_\*'s supremum at seed 1 and seed 2 D_A (by 0.064 / 0.140) with the closing 0.10
  / 0.04 away (the writer: 0.060 / 0.127 and 0.10 / 0.03, record); the conversion then lowers S_F, the optimum moves to
  μ = 10⁻⁵ at seed 1, and the entry and C_P⁰ end within 0.05 of each other.

**Where C_P⁰ stands.** C_P^(0,j) = max(𝔤₁C_S^(h,j), C_S^(f,j)) is 𝔤₁C_S^(h,j) at every point in every case (h leads at
100 % of the points). Its supremum falls on G0t's by 0.056 / 0.043 / 0.069 / 0.055 at level 6, G0u's own figures to
0.001, and at level 4, at the new optima, by 0.056 / 0.043 / 0.069 / 0.037: the route of P-GRD19, nothing of P-GRD20's.
It is the second entry at level 6 everywhere and first or second at level 4: **the next ceiling at both levels**.
- **The zeroth-order forms move it** (on top of all three, `FKCz`): at L₀ = 0.1 its θ-weighted entry at the optimum
  falls by 0.063 / 0.062 / 0.011 / 0.028 at level 4 and 0.063 / 0.062 / 0.011 / 0.035 at level 6, at L₀ = 0.3 by 0.148 /
  0.178 / 0.015 / 0.049 at level 4 (computed), while its plain supremum rises by up to 0.006 (the cost L₀ in 𝔲₀^a,
  against 𝔲₀ of order one to ten). The targets move by +0.001 at level 4 seed 2 D_A only: where C_P⁰ leads 𝔰_\*'s
  supremum (seed 2 D_A) the closing binds, and elsewhere the entry is above it. So the zeroth-order forms lower the next
  ceiling, which pays only once the entry has come down (§G0v.4).

**Where the part with ϱ stands.** At level 6 ϱ is 2.5–6.8 decades above f, set by 𝔰_\*'s ϱ term (its other two bounds, ε
and 𝔯, 1.7–4.6 decades higher). At level 4 ϱ is bound by ε in all four cases, 0.05–0.14 above f at three and 0.06 below
it at seed 2 D\* (the split 0.7; balanced at 0.67, §G0v.5); 𝔯's bound is 2.1–3.1 decades away and 𝔰_\*'s 4.8–8.6.
C_(1,ϱ)^j itself falls by 0.00–0.14 with the weight along the curves (its supremum, one family against the per-constant
search of the same run).

## G0v.3 The writer's figures against the full run (computed)

The writer's figures are those of the fixed copy's Comparison (record), with the writer's records in p20n/ read by my
printers; the full run is one family per face for each order of step, L per face, 𝔫 by the rule. Seed 1 D_A / seed 2 D_A
/ seed 1 D\* / seed 2 D\*.

| figure | writer (record) | full run (computed) |
|---|---|---|
| switched off | G0u's targets to the last digit | the same, and every rule key exactly on G0u's grid (§Checks) |
| **through the theorems, all three, level 6** | −28.007 / −25.766 / −36.849 / −32.346 (+0.196 / +0.421 / +0.122 / +0.390), forms per constant, L = 30, 𝔫 = 0 | −28.006 / −25.762 / −36.850 / −32.345 (**+0.197 / +0.424 / +0.122 / +0.391**), one family |
| **the same, level 4** | −20.967 / −19.768 / −28.165 / −25.012 (+0.405 / +0.571 / +0.128 / +0.445) | −20.963 / −19.744 / −28.164 / −25.009 (**+0.408 / +0.594 / +0.129 / +0.448**); with a refined split grid seed 2 D\* −24.970 (+0.487) |
| what the one family costs, like for like (L = 3 on every face, 𝔫 = 0: forms per constant `pc3` against one family `one3`) | "its constants may lie below those of any one family, by an amount not measured" | **0.000** in every case run (level 4 all four, level 6 D_A); at constant forms (`O`) 0.000 in all eight |
| what L per face adds over L = 3 everywhere (`FKC` against `one3`) | – | +0.001 / 0.000 / 0.000 / 0.000 at level 4, 0.000 at level 6 D_A |
| L = 30 against the per-face L (both at 𝔫 = 0) | L = 30 and L = 100 at level 6 seed 1 D_A: +0.196 / +0.192 | the faces take L 0–2 (median 0.3 at seed 1, 1 at seed 2; above 3 at no more than 6 % of the faces, 30 at none): v runs over [1/2, 3.5], so L of order one localises the suprema, and L = 30 costs 0.000–0.005 in the target |
| **the upper figure for the forms** (every face replaced by the leaf of p, the form searched again, the zeroth-order faces too) | +0.197 at level 6, +0.185 at level 4, seed 1 D_A, "to the resolution of the search of the forms" | the forms alone: **+0.197 at level 6 (the upper figure reached)**; +0.118 at level 4, where after them C_P⁰ leads 𝔰_\*'s supremum and the closing is 0.10 away; with the zeroth-order forms as well (L₀ = 0.3, `FZ`) **+0.185, the upper figure reached at level 4 too** |
| the forms alone at level 4 (+0.118 / +0.232; C_P⁰ comes to lead, by 0.060 / 0.127; the closing 0.10 / 0.03 away) | record | +0.118 / +0.232 (C_P⁰ leads by 0.064 / 0.140; the closing 0.10 / 0.04 away); +0.129 / +0.301 in D\* |
| the conversion alone at level 4 (+0.210 / +0.314; S_F 15.56 → 14.99 and 14.60 → 13.96) | record, 𝔫 = 0 | +0.210 / +0.314 with the rule w = ½ as with 𝔫 = 0 (S_F 14.95 and 13.93); 0.000 / +0.003 in D\*; 0.000 at level 6 |
| **the two together, more than their sum** (+0.405 at seed 1; +0.571 at seed 2 with the face density as well) | record (deduced there: "each frees the other's ceiling") | **+0.408 / +0.594 / +0.129 / +0.448** (forms and conversion, the face density off), against the sums +0.328 / +0.546 / +0.129 / +0.304: **+0.080 / +0.048 / 0.000 / +0.144 more than the sum** (deduced) |
| the face density adds 0.000 | record | 0.000 alone and in every pair, both levels (at the rebalanced weights −0.001 at level 4 seed 2 D_A, a rounding of 𝔲₁, 𝔲₀) |
| the conversion: 𝔣^o/𝔣₂ falls 0.38–1.20 (median 0.94) in D_A, 0.06–1.26 (0.48) in D\*; 𝔣^i/𝔣₂ 0.58–0.85 (0.74) and 0.64–1.09 (0.90); dominated everywhere | record, 𝔫 = 0 | the same at 𝔫 = 0; with the rule w = ½ the share is 0.007–0.31 (median 0.021) in D_A and 0.005–0.40 (median 0.10) in D\*, dominated at every point, 𝔣^i falls by 0.64–0.85 (0.75) and 0.71–1.17 (0.93), 𝔣^o by 0.35–1.20 (0.94) and 0.05–1.25 (0.47) |
| level 6 afterwards: the entry over C_P⁰ (C₁ was next) | 0.233 / 0.194 / 0.358 / 0.386 | 0.231 / 0.191 / 0.358 / 0.385, and C₁ now 0.051 / 0.101 / 0.026 / 0.023 below C_P⁰ |
| level 4 afterwards | 𝔰_\* at seed 1 D_A (closing 0.07; entry over C_P⁰ 0.027); the closing at seed 2 D_A (𝔰_\* 0.14; C_P⁰ leads by 0.035); 𝔰_\* at seed 1 D\* (closing 0.85; 0.158); 𝔰_\* at seed 2 D\* (closing 0.37; 0.402), ϱ sets the target (−25.012, f −24.954) | the same bindings: closing 0.09; 0.023 / 𝔰_\* 0.11; C_P⁰ leads by 0.044 / closing 0.90; 0.157 / closing 0.40; 0.399, ϱ −25.009 sets it (f −24.951) — at the split 0.7; at 0.67 they balance at −24.970 |
| the optima at the ends of their grids (μ = 10⁻⁵ at seed 2 D\*, 𝔰_♭ = 0.01 at seed 1 D\*) "so the gains there may be larger on wider grids" | record | not larger: on the full μ grid the optimum is μ = 10⁻⁵ again (`FKC`), and with 𝔰_♭ = 0.03 and 0.0625 on the grid the optimum and target are the same (`FKC_sb3`, `FKC_sb6`) |
| G0u's price of the per-leaf condition factor (+0.13–0.21 at the medians) is not a bound for this route | record | the route reaches the upper figure at level 6 seed 1 D_A (+0.197) through the weight along the curves, not the condition factor; the price on the new optimum is in §G0v.4 |

- **The writer's figures are reproduced or bettered by up to 0.023 wherever the setting differs only in L, 𝔫 and the one
  family**: the gains at L = 30 per constant (0.196–0.571) and at the per-face L with one family (0.197–0.594) differ by
  the cost of L = 30 (0.000–0.005) and, at level 4 seed 2 D_A, by the rule for 𝔫 (+0.018); elsewhere the rule for 𝔫 adds
  nothing.
- **The reader's m1 is settled numerically**: one family per face for each order of step, with C_(1,ϱ)^j and the terms
  on S_a formed with it, gives the per-constant targets to the digit (pc3 = one3, O = G0u), here. The leading constant's
  own choice of form is the family's, and the other constants do not bind.

## G0v.4 Prices for round 21, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with P-GRD20 in force as in the headline (one family, L per face, the
face density, 𝔫 by the rule w = ½), on three-value μ grids around each optimum (`prV.py`). "After it" is what binds and
the lead of 𝔰_\*'s θ-weighted supremum at the new optimum. A parameter list is given where the optimum moved.

**Level 6** (against the P-GRD20 targets of §G0v.0; the optimum is the headline's under every lever):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^(υ,j)(ΓB) ÷ 2** (in 𝔨_rec^j(B)) | **+0.231** | **+0.191** | **+0.288** | **+0.285** |
| after it, 𝔰_\*'s supremum | **C_P⁰ leads** by 0.051 over C₁ (the entry 0.001 below C₁) | **C_P⁰ leads** by 0.087 over the entry | the entry leads C_P⁰ by 0.069 | the entry leads C_P⁰ by 0.100 |
| **C₁ (one word) ÷ 2** (the entry C₁ and C₁^j({B}) in the 𝔷₁ term) | **+0.006** | **+0.008** | **+0.003** | **+0.004** |
| **C₁^(υ,j)(ΓB) ÷ 2 and C₁ ÷ 2** | **+0.231** | **+0.191** | **+0.294** | **+0.293** |
| after it | C_P⁰ leads by 0.064 | C_P⁰ leads by 0.103 | the entry leads C_P⁰ by 0.064 | by 0.093 |
| **C_P⁰ ÷ 2** (wherever it enters: the entries, 𝔎, route (𝔯)'s 𝔯_ϱ^f) | **0.000** | **0.000** | **0.000** | **0.000** |
| **C₁^(υ,j)(ΓB), C₁ and C_P⁰ ÷ 2 together** | **+0.295** | **+0.294** | **+0.294** | **+0.293** |
| after it | the entry leads C_P⁰ by 0.237 | by 0.198 | by 0.365 | by 0.394 |
| **C₁^(υ,j)(ΓB) ÷ 2 with the zeroth-order forms (L₀ = 0.3)** | **+0.282** | **+0.278** | **+0.288** | **+0.285** |
| after it | C₁ leads the entry by 0.001, C_P⁰ 0.097 below | the entry leads C₁ by 0.014, C_P⁰ 0.078 below | the entry leads C_P⁰ by 0.085 | the entry leads C₁ by 0.123 |
| **C₁^(υ,j)(ΓB) and C₁ ÷ 2 with the zeroth-order forms (L₀ = 0.3)** | **+0.295** | **+0.294** | **+0.294** | **+0.293** |
| **the per-point condition factor, median ratio** (G0u's ratios from G0t's kappa records: every C₁ × 0.708 / 0.712 / 0.623 / 0.627, C_S^f, C_S^h × (κ_point/κ_face)²) | **+0.150** | **+0.147** | **+0.206** | **+0.202** |
| (G0u, on P-GRD19: C₁^(υ,a)(ΓB) ÷ 2; C₁ ÷ 2; both; the condition factor) | (+0.284; +0.006; +0.295; +0.150) | (+0.275; +0.008; +0.300; +0.147) | (+0.289; +0.003; +0.294; +0.206) | (+0.289; +0.004; +0.296; +0.203) |

- **The leading entry's C₁ part still pays nearly its whole factor in D\*** (+0.288 / +0.285 of log₁₀ 2 = 0.301), **but
  in D_A only up to C_P^(0,j)**: +0.231 / +0.191, exactly the entry's lead over C_P⁰ (§G0v.2), after which C_P⁰ holds
  𝔰_\*'s supremum. In G0u the next ceiling was the one-word C₁ (0.285 / 0.275 below); the forms have lowered C₁ with the
  entry, so **C_P⁰ is now the ceiling at level 6 in D_A and the next one in D\***.
- **C_P⁰ ÷ 2 alone pays nothing** (it leads nowhere), **with the other two it pays the whole factor** (+0.293–0.295):
  there it adds +0.064 / +0.103 in D_A, where it is the ceiling, and nothing in D\*.
- **The zeroth-order forms are worth most of C_P⁰ ÷ 2 once the entry comes down**: with C₁^(υ,j)(ΓB) ÷ 2 they add +0.051
  / +0.087 in D_A (to +0.282 / +0.278), and with C₁ ÷ 2 as well they give the same +0.295 / +0.294 as C_P⁰ ÷ 2
  (computed). So the next ceiling at level 6 is reachable by the zeroth-order forms of this section, with no new
  mathematics, as soon as the entry falls.
- **The per-point condition factor is worth +0.15 to +0.21 at the medians**, G0u's figures to 0.001: it scales the
  entry, C₁ and C_S alike (C_S by the square), so the ceilings stay in their order. It needs a leaf inequality for forms
  that vary over S³, which this section does not give (rem:tl5-hfj-what), and the forms along the curves do not reach it
  (the condition factor of the face is that of its last leaf; the writer's records).

**Level 4** (against the P-GRD20 targets of §G0v.0; thm:tl5-hfj4):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^(υ,j) ÷ 2** (in 𝔨_rec^j) | **+0.037** (μ 10⁻⁵, x 0.07, θ ¾, split 0.99) | **+0.087** | **+0.239** (x 0.09, ϑ 0.0044 / 0.1, split 0.9) | **+0.287** |
| after it: what binds; 𝔰_\*'s supremum | 𝔰_\* (closing 0.11); **C_P⁰ leads** by 0.224, C₁ then 𝔨_rec | the closing (𝔰_\* 0.02); **C_P⁰ leads** by 0.319 | ϱ, 𝔰_\* (closing 0.43); the entry leads C_P⁰ by 0.024 | ϱ, 𝔰_\* (closing 0.29); the entry leads C_P⁰ by 0.112 |
| **C₁ (one word) ÷ 2** (the entry C₁ and the 𝔷₁ term) | **+0.006** | **+0.004** | **+0.003** | **+0.007** |
| **C_P⁰ ÷ 2** (wherever it enters) | **0.000** | **+0.001** | **0.000** | **0.000** |
| **C_S^(h,j) ÷ 2** (within C_P⁰ and wherever else it enters) | **0.000** | **+0.001** | **0.000** | **0.000** |
| **C₁^(υ,j) ÷ 2 and C_P⁰ ÷ 2** | **+0.193** | **+0.114** | **+0.295** | **+0.287** |
| after it | the closing (𝔰_\* 0.08); C₁ leads by 0.019 over the entry | the closing (𝔰_\* 0.30); C_P⁰ leads by 0.018 over C₁ | 𝔰_\* (closing 0.79); the entry leads C₁ by 0.050 | ϱ, 𝔰_\* (closing 0.29); the entry leads C₁ by 0.139 |
| **C₁^(υ,j) ÷ 2 with the zeroth-order forms (L₀ = 0.3)** | **+0.172** | **+0.106** | **+0.239** | **+0.287** |
| after it | the closing (𝔰_\* 0.01); C_P⁰ leads by 0.076 | the closing (𝔰_\* 0.18); C_P⁰ leads by 0.141 | ϱ (closing 0.43); the entry leads C_P⁰ by 0.040 | ϱ (closing 0.29); the entry leads C₁ by 0.139 |
| **S_F ÷ 2** (in the closing condition) | **0.000** | **+0.112** | **0.000** | **0.000** |
| after it | 𝔰_\* (closing 0.20) | 𝔰_\* (closing 0.01) | 𝔰_\* (closing 1.09) | 𝔰_\* (closing 0.59) |
| **𝔨_B ÷ 2** (in 𝔎, 𝔎^D and their parts) | **0.000** | **+0.112** | **0.000** | **0.000** |
| **the 𝔨_B split of 𝔎^D** (upper figure: every monomial through 𝒟_g, 𝔨_o = 1/c, 𝔨_i′ ∈ [1, 1/z] by the rule) | **0.000** | **+0.033** (S_F 13.76 → 13.69) | **0.000** | **0.000** |
| **C₁^(υ,j) ÷ 2 and S_F ÷ 2** | **+0.037** | **+0.112** | **+0.239** | **+0.287** |
| **C₁^(υ,j), C_P⁰ and S_F ÷ 2** | **+0.268** | **+0.194** | not run | not run |
| after it | the closing (𝔰_\* 0.00: they balance); C₁ leads by 0.019 over the entry | the closing (𝔰_\* 0.22); C_P⁰ leads by 0.018 over C₁ | | |
| **the part with ϱ: its coefficient in ε ÷ 2** (conv_r) | **0.000** | **0.000** | **0.000** | **+0.116** (split 0.8; f binds) |
| **the part with ϱ: C_(1,ϱ)^j ÷ 2** | **0.000** | **0.000** | **0.000** | **0.000** |
| **the per-point condition factor, median ratio** (G0u's, from G0t's kappa records: every C₁ × (κ_point/κ_face)³ = 0.708 / 0.712 / 0.623 / 0.627, C_S^f, C_S^h × the square) | **+0.137** (x 0.07, θ ¾, split 0.99) | **+0.064** | **+0.206** | **+0.203** |
| after it | 𝔰_\* (closing 0.01); C_P⁰ leads by 0.003 | the closing (𝔰_\* 0.15); C_P⁰ leads by 0.093 | 𝔰_\* (closing 0.83); the entry leads by 0.088 | ϱ, 𝔰_\* (closing 0.33); the entry leads by 0.331 |
| (G0u, on P-GRD19: C₁^(υ,a) ÷ 2; C₁ ÷ 2; S_F ÷ 2; the condition factor) | (+0.157; +0.004; +0.201; +0.133) | (+0.220; +0.008; +0.248; +0.125) | (+0.286; +0.003; 0.000; +0.206) | (+0.283; +0.004; +0.003; +0.196) |

- **The leading entry's C₁ part pays +0.24 / +0.29 in D\* but only +0.037 / +0.087 in D_A**, far below G0u's +0.157 /
  +0.220: C_P^(0,j) is now 0.023 below the entry at seed 1 D_A and leads at seed 2 D_A, so the halving runs into it at
  once. **C_P⁰ is the next ceiling at level 4 D_A**, and in D\* after the halving ϱ comes to set the target (the split
  moves to 0.9 at seed 1).
- **C_P⁰ ÷ 2 (or C_S^(h,j) ÷ 2, which holds it at every point) pays nothing alone and +0.156 / +0.027 / +0.056 / 0.000
  on top of the entry's halving** (+0.193 / +0.114 / +0.295 / +0.287 together). After both, the closing binds in D_A (C₁
  then leads 𝔰_\*'s supremum at seed 1, C_P⁰ still at seed 2), and S_F ÷ 2 adds +0.075 / +0.080 more (+0.268 / +0.194
  with all three).
- **The zeroth-order forms (L₀ = 0.3) give most of C_P⁰ ÷ 2 at seed 1 D_A** on top of the entry's halving (+0.172
  against +0.193, computed) and two thirds of it at seed 2 D_A (+0.019 against +0.027 on the halving, where the closing
  binds first). They need no new mathematics.
- **S_F ÷ 2 and 𝔨_B ÷ 2 pay +0.112 at seed 2 D_A, where the closing binds, and nothing elsewhere**; 𝔨_B enters S_F
  through the products of 𝔎^D, which lead S_F. The 𝔨_B split, priced as an upper figure (every monomial of 𝔎^D through
  𝒟_g, the free Cauchy–Schwarz weight 𝔨_i′ ∈ [1, 1/z] taken by the rule), lowers S_F by only 0.07 (its e_i part by 0.17,
  while its e_o part rises by 0.06, the rule trading the two) and pays +0.033 at seed 2 D_A.
- **The part with ϱ pays only at seed 2 D\***, where ϱ sets the target: halving its coefficient in ε gives +0.116 (the
  split moves to 0.8 and f binds again). A refined split grid gives +0.039 of it at no price (§G0v.5). C_(1,ϱ)^j ÷ 2
  pays nothing: ϱ is ε's at level 4, not 𝔯's or 𝔰_\*'s.
- **The one-word C₁ pays +0.003 to +0.007**, through the 𝔷₁ term, as in G0u.
- **The per-point condition factor is worth +0.14 / +0.06 / +0.21 / +0.20 at the medians**; at seed 2 D_A half G0u's
  (+0.064 against +0.125), as C_P⁰ (scaled by the square only) and the closing take over at once; at seed 1 D_A about
  G0u's (+0.133).
- **The open routes, priced or measured** (computed):
  - the per-point condition factor (forms varying over S³): +0.06 to +0.21 at level 4, +0.15 to +0.21 at level 6
    (medians; a scaling with G0u's ratios, not a bound for any route);
  - 𝔫 ≠ 0: measured, +0.018 at level 4 seed 2 D_A and 0.000 elsewhere (the rule w = ½ against 𝔫 = 0; §G0v.1);
  - the zeroth-order forms: measured, +0.049 / +0.067 on the forms alone at level 4 D_A and +0.001 on all three, and
    with the entry's C₁ part halved +0.135 / +0.019 at level 4 and +0.051 / +0.087 at level 6 D_A;
  - the 𝔨_B split of 𝔎^D: at most +0.033 (level 4 seed 2 D_A), 0.000 elsewhere (an upper figure).

## G0v.5 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4); **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3
  at level 4), as in S-RULE §1 and §G0u.5. Figures are log₁₀ at the max-min optimum of each case (the headline run
  `FKC_w5`). One tenth is the same figure minus 1.

**Level 4, P-GRD20's constants (thm:tl5-hfj4: one family per face for each order of step, L per face, the face density,
𝔫 by the rule w = ½, 𝔲₁ by G0u's rule on the bracket with 𝔨₂^j, υ per point by G0t's rule `min`):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.96** | **−20.82** | f, by 0.14 | **−21.96; −21.82** | 10⁻⁵ | 0.06 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−17.1 | 𝔰_\* (closing 0.09 away) | ε (𝔯: −18.56; 𝔰_\*: −15.35) |
| **(2, D\*)** | **−24.95** | **−25.01** | **ϱ, by 0.06** | **−25.95; −26.01** | 10⁻⁵ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.7; 10^−17.6 | 𝔰_\* (closing 0.40 away) | ε (−22.18; −17.75) |
| the same, split grid refined (`FKC_w5sp`, computed) | −24.970 | −24.967 | balanced | −25.97; −25.97 | 10⁻⁵ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.67; 10^−17.6 | 𝔰_\* | ε |
| **(1, D\*)** | **−28.16** | **−28.10** | f, by 0.06 | **−29.16; −29.10** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 0.01; ⅞ | 0.95; 10^−19.2 | 𝔰_\* (closing 0.90 away) | ε (−24.96; −19.52) |
| (2, D_A) | −19.74 | −19.70 | f, by 0.05 | −20.74; −20.70 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−16.7 | the closing (𝔰_\* 0.11 away) | ε (−17.62; −14.90) |
| (G0u, P-GRD19: f; ϱ) | (−21.37; −21.26 / −25.46; −25.02 / −28.29; −28.09 / −20.34; −20.29, in this order) | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1 and the 𝔯 budget 10⁻³. The optimum moves from G0u's at seed 1
D_A (μ 3 × 10⁻⁶ → 10⁻⁵, x 0.05 → 0.06), at seed 1 D\* (𝔰_♭ 10⁻⁴ → 0.01; with 𝔰_♭ = 0.03 and 0.0625 on the grid the
optimum and target are the same, `FKC_sb3`, `FKC_sb6`) and at seed 2 D\* (μ 3 × 10⁻⁶ → 10⁻⁵, x 0.14 → 0.10, θ ⅞ → 1,
split 0.95 → 0.7).

**Level 6, P-GRD20 (thm:tl5-hfj), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | split; η₀ | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.01** | **−24.58** | f, by 3.43 | **−29.01; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.999; 10^−21.6 | 𝔰_\* (closing 3.89 away) | 𝔰_\*'s ϱ term (−21.35; −22.22) |
| **(2, D\*)** | **−32.35** | **−27.44** | f, by 4.91 | **−33.35; −28.44** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 0.999; 10^−24.2 | 𝔰_\* (5.38) | 𝔰_\* (−22.84; −23.79) |
| **(1, D\*)** | **−36.85** | **−30.01** | f, by 6.84 | **−37.85; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.999; 10^−25.0 | 𝔰_\* (6.00) | 𝔰_\* (−27.74; −25.41) |
| (2, D_A) | −25.76 | −23.26 | f, by 2.50 | −26.76; −24.26 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.999; 10^−20.7 | 𝔰_\* (3.10) | 𝔰_\* (−18.90; −21.57) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1; μ, x, 𝔰₁^v, ϑ₁, ϑ₂ and 𝔰_♭ are
G0u's.

- **At level 4 f is the stricter in three cases, by 0.05–0.14, and ϱ in one**: at seed 2 D\* the optimum moves to the
  split 0.7, where ϱ = −25.009 sets the target and f = −24.951 (as the writer found, −25.012 / −24.954, record). That is
  the split grid: at the optimum's other parameters f moves by log₁₀(sp/0.7) and ϱ by log₁₀((1 − sp)/0.3) (deduced), so
  they balance at sp ≈ 0.67, at −24.969 (deduced); the run with a refined split grid gives sp = 0.67, f −24.970, ϱ
  −24.967, target −24.970 (+0.039 on the headline, +0.487 on G0u; computed). G0u's own seed 2 D\* would gain about
  +0.014 from the same refinement (f 0.44 below ϱ there, balance at sp ≈ 0.98; deduced). Both are refinements of the
  split's grid, not of the constants.
- **At level 4 ϱ moves by +0.44 / +0.01 / −0.01 / +0.59** (the order of the table: (1, D_A), (2, D\*), (1, D\*), (2,
  D_A)) against f's +0.41 / +0.51 / +0.13 / +0.59. ϱ is ε's, which follows the margin of 𝔰_\* and the closing: in D_A it
  rises with f at the same split 0.95; at seed 2 D\* the split moves to 0.7, which holds ϱ where it was while f rises;
  at seed 1 D\* the optimum takes 𝔰_♭ = 0.01, at which the coefficient of ϱ in ε is larger (its c^ρ terms grow with 𝔰_♭;
  deduced), so f gains 0.13 and ϱ none.
- **At level 6 ϱ hardly moves** (−24.58 / −27.44 / −30.01 / −23.26 against G0u's −24.58 / −27.50 / −30.01 / −23.30, in
  the order of the table): it is set by 𝔰_\*'s ϱ term, and although C_(1,ϱ)^j's supremum falls by 0.00–0.14 with the
  weight along the curves (computed, the `onef` records), that term moves by at most 0.06.
- **The split trade at level 4** (deduced, from the rule's formulas at the optimum's other parameters, as in §G0u.5):

| split sp (f; ϱ) | 0.99 | 0.95 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|
| (1, D_A) | −20.95; −21.52 | −20.96; −20.82 (the optimum) | −21.04; −20.22 | −21.10; −20.05 | −21.24; −19.82 |
| (2, D\*) | −24.80; −26.49 | −24.82; −25.79 | −24.89; −25.18 | −24.95; −25.01 (the optimum) | −25.10; −24.79 |
| (1, D\*) | −28.15; −28.80 | −28.16; −28.10 (the optimum) | −28.24; −27.50 | −28.30; −27.32 | −28.44; −27.10 |
| (2, D_A) | −19.73; −20.39 | −19.74; −19.70 (the optimum) | −19.82; −19.09 | −19.88; −18.92 | −20.02; −18.70 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy about 1.0 decade of ϱ for 0.28
  of f (sp 0.95 → 0.5) at seed 1 D_A, seed 2 D_A and seed 1 D\*, and 0.22 of ϱ for 0.15 of f at seed 2 D\* (0.7 → 0.5),
  as in G0u. 𝔯's bound on ϱ is 2.1–3.1 decades away and 𝔰_\*'s 4.8–8.6, so neither binds before sp = 0.5.
- At level 6, ϱ is set by 𝔰_\*'s ϱ term, so the split does not move it; f falls by log₁₀(sp/0.999).

## G0v.6 Caveats

- **Every supremum at one point.** Each constant is the program's supremum over its grid points, and each gain is that
  of a run at the parameters named. The theorems hold for every choice of the forms, L, 𝔫, 𝔲₀, 𝔲₁ and υ; the runs take
  one rule for each, so other choices may add to the gains (an upper figure exists only for the forms, the writer's tip
  runs).
- **The one family.** Per μ and per face one (form, L) for all the first-order constants, chosen by Γ's new integrand at
  x_D among five candidate forms (G0u's three searches and one retargeted at L = 3), each with the eight L of the grid;
  the scaled family ΓB at ω = 0.66 as the selector instead (`oneS`) gives the same targets. The zeroth-order family is
  constant along the curves in the headline and chosen per (μ, t) by C_P^(0,j)'s face maximum among G0u's three
  candidates. The forms may depend on μ (and the zeroth-order ones on t), which are parameters of the theorems; they do
  not depend on x or ω.
- **The terms on S_a** are formed with the family's form there, λ(1/2)² h₀, so they carry e^(−L(v_p − 1/2)) (and
  e^(−L₀(v_p − 1/2)) at zeroth order); the writer kept them unweighted. They are parts with η₀, and η₀ is at its largest
  admissible value (the code's convention since G0m), so they reach no target here.
- **𝔫 per point** is one rule (w = ½, the product 𝔣^o𝔣^i least among the dominated shares of a twenty-value grid), chosen
  from a scan of w ∈ {0, 0.2, 0.3, 0.4, 0.5, 0.7, 0.9} at level 4 (w 0.2–0.5 give +0.018 at seed 2 D_A, w ≥ 0.7 lose
  there, and nothing changes elsewhere). The share is a function on the grid points; a continuous 𝔫 through them exists,
  as the constants are suprema over those points.
- **The face density** lowers 𝔨₀ at every point but no supremum: at G0u's weights the first-order constants fall by up to
  0.03–0.11 at a point and not at all at their suprema, and C_P^(0,j)'s supremum does not move. With the weights
  rebalanced for 𝔨₂^j it costs 0.001 at level 4 seed 2 D_A (𝔲₁, 𝔲₀ re-formed; a rounding of the rule, not of the
  theorem).
- **𝔲₁** is G0u's rule on the bracket with 𝔨₂^j; the cost L does not move its pointwise minimiser (deduced), so no rule
  for the cost was needed. 𝔲₁ ≥ 1/2 holds everywhere (the shortcut for C_(1,ϱ)); 𝔲₁ is 10²–10⁴.
- **The containment check** compares, at G0u's weights and the same candidate forms, the arrays of every first-order
  constant at x_D and of C_S^(f,j), C_S^(h,j) for every μ: suprema never rise; pointwise rises of up to +0.0067 decade
  (C_P⁰) are the per-face choice of the face form by the face maximum (as in §G0u.6), and C_S^(f,j)'s +0.008 at seed 2
  D\* μ = 10⁻⁵ is a change of the leaf weight t chosen for C_P⁰ (0.05 against 0.03), at which C_P^(0,j)'s supremum does
  not rise.
- **The three-value μ grids** of the variants are centred on the headline's optimum; every optimum lies inside its grid
  except four, at G0u's μ = 3 × 10⁻⁶ at the small end: K at level 4 seed 1 D_A and K, C and KC at level 4 seed 2 D\*.
  There the changes add 0.000 / 0.000 / +0.003 / +0.003, and the containment run, on four-value grids reaching 10⁻⁶,
  takes 3 × 10⁻⁶ with the same +0.003 (computed), as G0u's own grid did. The headline's optimum was also found on the
  full μ grid (`FKC`, 𝔫 = 0). The split grid is G0u's; refining it changes level 4 seed 2 D\* only (+0.039, §G0v.5). The
  𝔰_♭ grid at level 4 is G0u's (0.01, 10⁻⁴, 10⁻⁶) and 𝔤₁ is taken at its largest value, as in G0u; adding 0.03 and
  0.0625 changes nothing.
- **The prices** are scalings of one term each, not proved bounds, on three-value μ grids around the headline's optimum,
  with the headline's one family, L per face and 𝔫 rule. "C_P⁰ ÷ 2" scales max(𝔤₁C_S^(h,j), C_S^(f,j)) wherever it
  enters, "C_S^(h,j) ÷ 2" C_S^(h,j) wherever it enters, "S_F ÷ 2" S_F in the closing condition only, "𝔨_B ÷ 2" 𝔨_B =
  max(𝔷, 𝔤₁) wherever it enters (𝔎, 𝔎^D and their parts), "the part with ϱ ÷ 2" the coefficient of ϱ in ε (conv_r) or
  C_(1,ϱ)^j. The 𝔨_B split is priced as an upper figure: every monomial of 𝔎^D converted through 𝒟_g alone, 2Ω̂²𝒟_g² ≤
  (1/c)e_o + e_i, so that the Cauchy–Schwarz pair may take any 𝔨_i′ in [1, 1/z] with 𝔨_o = 1/c, chosen per point by the
  same rule and taken where dominated by the old pair.
- **The level-4 products** keep lem:tl5-hfe-face (c) with their own forms, as the text keeps them; S_M leads nowhere.
- η₀ is at its largest admissible value (the code's convention since G0m), as in G0u.
- **Two of my chain shells ran past 100 minutes** (chain1, about 110 minutes, and chain2, 112 minutes, before I stopped
  its shell by PID): each only waited for the previous queue and then started a scheduler. No job was cut and no record
  lost; after that I started every scheduler myself when the previous queue had started its last job.

## G0v.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v/`)

- **The texts.** `P-GRD20_ff24220a.md` (md5 dba0dcfa, the reader's fixed copy with its Placement and Comparison) and
  `ch87_59758337.md` (md5 431c1a7b, chapter 87 as merged; sec:tl5-hfj at 87:8906–9163), saved beside the brief. The
  writer's report and the review are read in place (notes/reports/P-GRD20.md, notes/reviews/R-P-GRD20.md).
- **The program.** `mkV.py` builds `levelX.py` from `g0l/levelZ_head.py`, `g0t/levelT_mid.py` and `g0u/levelU_tail.py`:
  first the writer's patches verbatim (`levelW_rebuilt.py`, equal to `p20n/levelW.py`), then mine (written atomically,
  ast-checked). `mk_writer_copy.py` is a copy of the writer's `p20n/mk.py`. `ceq.py` is G0m's.
- **Switches.** The writer's `P20L` (uniform L, forms per constant), `P20K0` (the face density), `P20CONV` (𝔫 fixed),
  `P20TIP`; mine `G0V_ONE` (one family per face for each order of step), `G0V_LG` (the L grid per face), `G0V_LS`
  (retargeted searches), `G0V_SELW` (the selector's ω), `G0V_L0` (the zeroth-order forms), `G0V_NW` (𝔫 per point, rule
  w), `G0V_WOLD` (G0u's weights with the new constants), `G0V_NPZ` (array dumps), and the prices `G0V_CSHS`, `G0V_KBS`,
  `G0V_KBSPLIT`, `G0V_CVRS`. Every G0u switch acts as before.
- **The runner.** `runV.sh SEED N U* VARIANT MU` runs one case at nice 19, with G0u's settings; `G0V_SB`, `G0V_SPL`,
  `G0V_NWD`, `G0V_L0D`, `G0V_LGRID`, `G0V_LSRCH`, `G0V_SUF` in its environment override the 𝔰_♭ grid, the split grid, w,
  L₀, the L grid, the searched L and the tag. Variants: `chk`, `chkz`, `w30`, `wL30`, `cont`, `cont5`, `O`, `F`, `K`,
  `C`, `FK`, `FC`, `KC`, `FKC`, `FKCz`, `FZ`, `pc3`, `one3`, `oneS`, and the prices `p_c1k`, `p_c1e`, `p_c1kc1e`,
  `p_cp0`, `p_csh`, `p_sf`, `p_kb`, `p_kbs`, `p_c1r`, `p_cvr`, `p_kap`, `p_c1kcp0`, `p_c1ksf`, `p_c1kz`, `p_all`,
  `p_allz`.
- **The queues.** `schedV.sh QUEUE` runs a queue two at a time (`q0`, `qA`, `qC1`, `qB1`, `qB2`, `qC2`, `qD1a`, `qD1b`,
  `qD2`); `mkq.py TAG LEVELS VARIANT[:ENV] …` makes the three-value μ grids around a record's optimum; `G4.json` holds
  the four-value grids of the checks.
- **The printers.** `tabV.py N BASE TAG…` (targets and gains), `sumV.py TAG… [-N n]` (what binds, the leads, S_F's
  split, the family records), `chkV.py TAG [REF DIR]` (every rule key against G0u's or the writer's), `cmpV.py NEW OLD`
  (the containment, from the npz dumps `first_*`, `zero_*`), `prV.py N TAG…` (§G0v.4), `item6V.py TAG` (§G0v.5).
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>[suffix].json`, logs `r_*.log`, `runs.done`, the schedulers'
  `sched_*.out`, `HANDOFF-G0v.md`. The report's parts are `G0v_head.md`, `G0v_impl.md`, `G0v_body1.md`–`G0v_body4.md`,
  `G0v_headnotes.md`, `G0v_b1notes.md`, `G0v_prices.md`, `G0v_item6.md`, `G0v_tail.md` and `G0v_files.md`, assembled by
  `assembleV.py`.
