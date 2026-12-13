# G0r: the fifteenth sharpening (P-GRD15, route (𝔯) for the parts with ϱ and the zeroth order through the shorter words) on top of P-GRD14, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0r/` and ran
under `nice -n 19`, at most two at a time. No background command ran past 100 minutes. I touched no process except my own
jobs; the seed-1 reference solver (PID 11454) ran throughout. I read nothing under method/, drive/, extracted/ or
recovered/. G0q (`g0p/G0q.md`) is the baseline throughout.

**What I evaluated.** P-GRD15: sec:tl5-hff, Section 57.30, from the chapter at becf0eb0. Its section is identical to
proofs/P-GRD15.md (md5 21ef7990) apart from one trailing blank line. I applied it on top of the P-GRD14 code of G0q.

**Implemented, lever 3a (lem:tl5-hff-zero, eq:tl5-hff-cs).**
- **C_S^f.** At each face point the smaller of the two ways is taken.
  - The first way: 𝔲₀^♯X + 2𝔲₀⁻¹𝔨₁, with X = 1/(2Ω̂²z̲) and 𝔲₀^♯ = 𝔲₀ + 8𝔲₀⁻¹|D̂∂_γ|².
  - The second way: max(6μ𝔷²𝔨₂𝔲₀^♯ + 2𝔲₀⁻¹𝔨₁, 7μ𝔷²𝔨₂𝔲₀^♯).
  - 𝔷 is the code's pointwise 𝔷 (the one behind 𝔨_B = max(𝔷, 𝔤₁)); 𝔨₁ and 𝔨₂ are those of C_S^l.
- **C_S^h, the own leaf weight.**
  - The own leaf weight is 𝔶₀^h = tμ⁻², with t on a 14-value grid (1, ½, 0.3, 0.2, 0.1, 0.05, 0.03, 0.02, 0.01,
    3 × 10⁻³, 10⁻³, 10⁻⁴, 10⁻⁶, 10⁻⁸).
  - Per μ, the chosen t is the one that minimises sup C_P⁰, ties going to the smaller sup C_S^h.
  - Its cost ρ_h = C_(E,0)(𝔶^h)/C_(E,0)(𝔶) is computed with G0m's `ceq.py` at 𝔶 = (μ⁻², μ⁻¹).
- **C_(0,0)^h := ρ_h C_(0,0).** This is an upper bound: it drops the factor 𝔗(𝔶^h)/𝔗(𝔶) ≤ 1.
- **One 𝔲₀.** The text fixes one 𝔲₀ for both constants.
  - At each point, 𝔲₀ minimises max(the bracket of C_S^f, (𝔤₁ρ_h)² times the bracket of C_S^h).
  - The search is a refined log grid, with the old 𝔲₀ = (Y/X)^½ and C_S^f's own optimum among the candidates.
  - With either part off, 𝔲₀ is the old one, which is then the minimiser.
- **The face weights.** Per face, for each constant, the best of G0p's two searches and one new search per μ.

**Implemented, def:tl5-hff-constants.**
- C_P⁰ = max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ = max(𝔤₁C_(0,0)^h, C_(0,0)) replace 𝔤₁C_S^l and 𝔤₁C_(0,0) at every G0q site
  of lem:tl5-hfc-h, and in 𝔎 and 𝔎₀.
- C_S^h and C_(0,0)^h go into 𝔨_rec^p and 𝔨_rec^(0,p).
- 𝔐_p^(m) takes C_S^h at b = 0 and C_S^f at b ≥ 1.
- max(C_(0,0)^h, C_(0,0)) goes into the η₀ parts of lem:tl5-hfp-low's step (k₁ × max(C_(0,0), C_(1,0)) in C_(P,0)^v and
  C_(∞,0); at level 4, inside the form with ν).

**Implemented, lever 4 (lem:tl5-hff-rho, route (𝔯) of eq:tl5-hff-routes), level 6.**
- 𝔯_ϱ^f = ϱ 𝒮₀[μ⁻¹(1 − 𝔵^z)⁻¹ 𝔤^l_(ϱ,t) k₂^z C_P⁰] is added to the ϱ part of the 𝔯 budget.
- In ε's coefficient of ϱ, 𝔰₁^v is replaced pointwise by μ⁻¹C_(P,0)⁰η₀.
- 𝒮₀ is the code's `Snorm` with weight 1, which is the bound the code already uses for 𝒮.
- Both routes are evaluated at every grid point and the better is kept, as the theorem allows. The records keep each route
  apart.

**Unchanged.** η₀ is taken at its largest admissible value, the code's convention since G0m. Lever 1 (Y_f, bounded
through the closing margin 4AB ≤ 0.1) and 𝔤₁ (at the largest 𝔰_♭ of the grid) are as in G0q. The weights 𝔶 are taken at
s = 1 only: G0q's eight optima all take s = 1, and that is where ρ_h is formed. The main grid is G0q's.

**Checks** (computed).
- With P-GRD15 switched off, the code reproduces G0q: 10^−21.731 at level 4 and 10^−31.72 at level 6 (seed 1 D_A,
  μ = 10⁻⁵).
- In the runs with both C_S levers off, the route-(𝔰) records reproduce all four G0q level-6 targets to 0.001.
- The single-μ diagnostic runs reproduce the main optima to 0.001.
- `levelR.py` is built by the recipe that rebuilds `g0p/levelQ.py` byte for byte.

**Coordinator's additions.** Both are evaluated, in §G0r.4. Round 16 is implemented from the draft at 8776cb9a. Its
confirmed text (proofs/P-GRD16.md at 810ef3a6, md5 03dc1572) differs from the draft in wording only (four passages), with
every display and constant unchanged.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0r/` (§G0r.6);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0q, P-GRD15 or P-GRD16, cited.

---
