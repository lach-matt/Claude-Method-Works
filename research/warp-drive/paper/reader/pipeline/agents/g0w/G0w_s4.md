
## G0w.3 Prices for round 23, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with P-GRD22 in force as in the headline (both changes, one family per face
for each order of step, L and L₀ per face, the face density, 𝔫 by the rule w = ½), on three-value μ grids around each optimum
(`mkqG.py`, `runP.sh`). "After it" is what binds and the lead of 𝔰_\*'s θ-weighted supremum at the new optimum; a parameter
list is given where the optimum moved.
- **The thresholds.** "1/(2 sup k₃) × 2" is `G0S_K3S=0.5` (the threshold 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)) with sup k₃ halved, k₃
  everywhere else unchanged); "𝔰_♭ freed" is `G0W_SBF=1` (𝔰₀ = 1/(2 sup k₃), 𝔰_♭ kept in the counts). Both let x = 𝔰₁^v (5/8)
  (1 − 𝔰₁^v)⁻¹ sup k₃ exceed 1/4, which the program capped (and which, at the doubled threshold, reaches 5/16): in these runs
  x is not capped below 0.45 and the x grid is extended by 0.2, 0.3, 0.35, 0.45 (`G0W_XCAP`, `G0L_XL`), so each x is honest.
  **The text's 𝔵 ≤ 1/4 (87:6357) is then not kept**; kept, it allows 𝔰₁^v ≤ (2/5)/sup k₃ = 1.6/(4 sup k₃) (deduced), so where
  1/(4 sup k₃) binds a threshold freed but 𝔵 ≤ 1/4 kept is worth at most log₁₀ 1.6 = +0.204 at the pair.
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

- **The thresholds are now the largest single lever at level 6**: doubling 1/(2 sup k₃) is worth +0.10 / +0.25 / +0.12 / +0.29,
  and with 𝔰_♭ freed as well +0.17 / +0.25 / +0.12 / +0.30. At seed 1 D_A the doubled threshold stops at 𝔰_♭/2 = 5.0 × 10⁻⁵
  (+0.099, the reader's +0.10, R-P-GRD22 n8) and with 𝔰_♭ freed at 𝔰_θ = 5.9 × 10⁻⁵ (+0.171, the writer's +0.17), both with
  x ≤ 1/4 (0.196, 0.232). Elsewhere the optimum moves to a larger pair (ϑ₁, ϑ₂), whose 𝔰_θ no longer caps, and x reaches 5/16:
  so those figures need the 𝔵 ≤ 1/4 of 87:6357 dropped as well; with it kept they are at most +0.204 at the pair (deduced).
  The target follows log₁₀ 𝔰₁^v (one for one at seed 1 D_A, less the larger pair's cost in η elsewhere: 0.06 at seed 2 D_A, 0.08 at seed 2 D\*, 0.40 at seed 1 D\*, where ϑ₂ = 0.1; 𝔰_\* still
  binds, the closing 2.8–5.5 decades away), and the larger x costs little, the factors being 1 to 10⁻³ and the numerators
  carrying 𝔵^ψ.
- **In D\* the ϑ-cap is the next one**: 𝔰_θ × 2 is worth +0.215 at seed 1 D\* (then 1/(4 sup k₃) binds) and +0.068 at seed 2.
- **The entries pay only together**: C_P⁰ ÷ 2 pays up to the entry in D_A (+0.025 / +0.021), the entry's C₁ part ÷ 2 up to
  C_P⁰ in D\* (+0.043 / +0.046), both together +0.26–0.29, up to C₁; the one-word C₁ pays +0.000–0.005. C_S^(h,j) ÷ 2 gives
  what C_P⁰ ÷ 2 gives (h leads C_P⁰ at every point, as in G0v).
- S_F, 𝔨_B and the parts with ϱ are not priced at level 6 (the closing is 3–6 decades away and ϱ 2–6.5 decades above f; deduced
  0.000).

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
  𝔰_♭ = 10⁻⁴ and μ = 10⁻⁵, the end of the price's μ grid, so +0.135 may be larger on a wider grid (not run), at x = 0.30 > 1/4.
- **In D\* the ϑ-cap is the lever**: 𝔰_θ × 2 gives +0.133 / +0.106, after which 1/(4 sup k₃) binds.
- **The entries**: in D_A C_P⁰ ÷ 2 pays +0.062 at seed 1 (up to 𝔨_rec and the closing) and +0.004 at seed 2 (the closing
  binds); the entry's C₁ part ÷ 2 pays in D\* (+0.021, up to C_P⁰; +0.114 at seed 2, where the optimum moves and ϱ comes to
  set the target) and +0.056 at seed 2 D_A through S_F.
- **S_F ÷ 2 pays +0.110 at seed 2 D_A**, where the closing binds, and nothing at seed 1 D_A; 𝔨_rec ÷ 2 (every factor at p)
  gives what the entry's C₁ part ÷ 2 gives in D\* (+0.021 / +0.114).
- **So at level 4 the next ceilings are**: in D_A C_P⁰ (seed 1: +0.062 for a halving) and S_F (seed 2: +0.110), with 𝔰_♭'s cap at
  seed 1 (+0.071 freed); in D\* the ϑ-cap (+0.13 / +0.11) and 𝔨_rec (+0.02 / +0.11), the threshold paying at seed 2 (+0.135).
