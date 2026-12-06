# PHI-C report: enclosures of 𝒢^Φ (SCOPE-R, work package C)

**Where to save this.** The harness refused this agent's Write of a report file, as it did for P-RES2. Please save this
text as `S/reader/reports/PHI-C.md` and record its md5. S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.

**Ground rules held.** I edited no repository file and committed nothing. I read the branch ccr-af9edcf6-9a60sz at
ce58471f; HEAD is now 5db88bc0 and the tree is clean. All work is in `S/phic/`, with a running log in `S/phic/NOTES.md`.
No job is still running.

## Summary

- **The code works and passes its selftest.** `S/phic/phic.py` (md5 024b73121e97a2c8f1603d0de76572fe) proves upper
  bounds for 𝒢^Φ_J and 𝒢^Φ_(j′). It has two entry points: one per cell (`gphi_cells`, callable beside the letters) and
  one per element domain (`gphi_element`). The selftest passes on the final code (210 s), and both of its negative
  controls (deliberately broken versions of the code) are rejected.
- **Every enclosure contains the float.** I checked 15 cells across both seeds and both μ. At every one, the enclosure
  is at least gres5's float at all 27 of the cell's nodes.
  - At the case μ, the enclosure is ×1.05–1.29 the float on 𝒢^Φ max and ×1.08–1.45 on 𝒢^Φ_(k), for k ≤ 4.
  - At μ = 1, with cell half-width 2⁻⁵ in t, it is ×1.05–1.87 at k3.
  - The one outlier is the seed-1 u* cell at μ = 1: ×12 against gres. Of that, ×5.8 comes from gres falling short of
    what the text defines (D2 below); the enclosure's own looseness is ×2.07.
- **Four findings bear on the full run:**
  - **F1:** the numbers depend on the background ĝ, so the real run needs production's ĝ.
  - **F2:** at μ = 1, gres reports up to ×5.8 less than the text's definition gives.
  - **F3:** cells must be no wider than 2⁻⁵ (half-width) in t.
  - **F4:** cells must be no wider than 2⁻⁴ in σ and x.
- **Costs:**
  - 𝒢^ϱ_ij over every element, standalone: about 76–85 CPU-hours (30,528 cells).
  - The inputs to 𝒞_f, standalone: about 1,440 CPU-hours. That is not feasible as the code stands.
  - Inside RIG-LIE2's cover, the k ≤ 3 numbers add about 8–9 CPU-s per cell, roughly 40 % of what the letters cost there.
- **I did not run 𝒢^ϱ_ij.** It is about 40 times the two-core-hour limit, and on the provisional background it would not
  give the paper's numbers (F1). Instead I ran two x-columns through the per-element entry point, as a working test of
  it (§5).

## 1. Transcription, and differences from the float code

**Sources:**
- Chapter 87, `chapters/87-ten-l5.md` (md5 6a21e38a, unchanged at 5db88bc0):
  - lem:tl5-hfphi-residual, lines 10509–10596;
  - lem:tl5-hfxi-residual, lines 10121–10175 (𝒢^q at line 10148, with N = 4);
  - the rules for a^U_α, lines 4040–4057.
- `proofs/P-APPC2.md` (md5 443c510e), lines 1205–1253.

**What the text defines (ch87 line numbers):**

- **n_α (10513).** n_α(u, v) = Σ_{b≤α₁} μ^((α₁−b)/2) |t_(α₁ b)| |h′|^(−α₂). It is taken pointwise in (u, v).
- **p^(i)_γ (10514).** p^(i)_γ = Σ_{γ′≤γ} C(γ, γ′) μ^(|γ−γ′|/2) (sup_x |∂^(γ−γ′) e^(2P_i)| + sup_x |∂^(γ−γ′) e^(−2S)|)
  n_γ′. The supremum runs over all of −1 < x < 1 at the point (u, v).
- **c^(q,α)_MN (10519).** c^(q,α)_MN = |Σ_U a^U_α (ℒ^(J∖U) 𝒲_q)(F_M, F_N)|, summed over U with |U| ≥ |α|. The sum over U
  sits inside the absolute value.
- **z (10521–10523).**
  - For q < 6: z = μ^((k−|α|)/2) n_α.
  - For the Δ terms with |α| < k: z = μ^((k−|α|−1)/2) (α₃+1)⁻¹ p_(α+).
  - For the Δ terms with |α| = k: z = min(α₃+1, 2) p_α/(1 ± x).
- **𝒴 and 𝒢^Φ_J (10525).** 𝒴_MN = Σ_q Σ_α z c. Then 𝒢^Φ_J(V) is the supremum, over V × S³ with |x| < 1, of (Σ_MN
  𝒴_MN²)^(1/2).
- **J = ∅ (10527–10528).** The slots (e₁, e₁) and (e₂, e₂) take ρ⁻¹. The closed form of 𝒢^Φ_∅ is at line 10532.
- **𝒢^Φ_(j′) (10539).** 𝒢^Φ_(j′)(V) = sup (Σ_{|J|=j′} Σ_MN 𝒴²)^(1/2). The words are added at one point first, and the
  supremum is taken after.
- **Part (c) (10545).** A maximum over |J| ≤ N−1, with μ = 1.

**What P-APPC2 adds:**
- **Lines 1216–1222.** 𝒢^ϱ_ij is the largest 𝒢^Φ_J(V) with |J| ≤ 3, where V = int U_ij in the element's own chart (t,
  σ), with 1 in place of μ. Int U_ij is also the set V_ℓ used for 𝒞_f, which takes the case μ.
- **Line 1219.** An element with no point of U_ij in the tilted domain needs no targets.
- **Line 1251.** f is re-formed with 𝒢^Φ_(j′) in place of 7^(j′/2)√15 ρ⁻¹.

**Differences from gres5.py** (`S/phic/fl/gres5.py`, md5 1b280829). Where they differ, the text governs. Its outputs
v4/v4w are P-RES2's targets; v5/v5w group the terms as the text does.

| | the text | gres5 | effect |
|---|---|---|---|
| D1 | supremum over all of V × S³ | maximum over sample points: 13 t × 10 v lattice nodes, 9 x-nodes, 16 phases and 4 orbit images (lines 35–41) | samples, not a bound |
| D2 | p's supremum over all x ∈ (−1, 1) | supremum over gres's own x-nodes only (lines 218–227) | large; see F2 |
| D3 | sum over U inside the absolute value | v4/v4w split it with the triangle inequality, which overestimates; v5 groups it as the text does | v4 ≥ text |
| D4 | top Δ terms min(α₃+1, 2) p_α/(1 ± x) | the same terms, with the (1 ± x) cancelled against ρ⁻¹e^(−2P_i) | same |
| D5 | lower Δ terms split by \|α\| < k | the same split | same |
| D6 | J = ∅ slots take ρ⁻¹; 15 symmetric components | the same | same |
| D7 | 𝒞_f takes one supremum per element, on V_ℓ = int U_ij | P-RES2 (levelS.py) interpolates log(G_j / old G_j) between lattice nodes | neither a supremum over sets nor per element |
| D8 | the approximant ĝ (production's) | the provisional background appC_R528 | see F1 |
| D9 | a^U_α is the coefficient of ∂^α in Z_U | walks real words at phase samples | same at points |

**Findings:**

- **F1: the numbers depend on the background.** 𝒢^Φ depends on ĝ: 𝒲_q is built from R, Ω, S, s, w and b, and p^(i) from
  P, Q and S. Runs on appC_R528 therefore validate the code and the sizes, not the paper's numbers. SCOPE-R §3 says
  otherwise. Production's ĝ is loaded by pointing `CL.APP[seed]` at its file, which has the same format and chart.
- **F2: gres understates the text at μ = 1 (D2).** At the seed-1 u* node, k3 is 3,623.8 with p taken as the text defines
  it, against 623.43 with p taken as gres does: ×5.8. At μ = 1e-6 the gap is small, 263.7 against 237.9. So any μ = 1
  table built from gres with p over a few x-nodes understates the text's number.
- **F3: a cliff in the t-width.** A cell's half-width in t must be at most 2⁻⁵. At 2⁻⁴ the enclosure is ×155 at A(1,0)
  and about ×10⁴ at the far cell of A(0,0), where even k0 is ×11. The likely cause is the order-3 Taylor-model
  remainders meeting the background's 264 Chebyshev modes in t; I have not verified this.
  - σ and x tolerate 2⁻⁴ away from u*.
  - At u*, the loss grows linearly with the width in every direction, σ the worst.
- **F4: σ and x cannot go wider than 2⁻⁴.** At σ half-width 0.256 and x half-width 0.5, the Taylor-model enclosure of
  the frame fails outright (`TMK recip: range contains 0` in `sD.recip`). Element covers therefore use σ and x
  half-widths of at most 2⁻⁴, the widest tested.

## 2. The code and its selftest

**Files**, all in `S/phic/`:

| file | md5 | role |
|---|---|---|
| `phic.py` | 024b73121e97a2c8f1603d0de76572fe | the instrument |
| `diag.py` | 01da3886fdd39589d83ce3c8b6c03cd9 | float diagnostic at a point; takes p as gres does or as the text does |
| `vcell.py` | eadfed1b65e2ad31a5c546ae64b6f970 | step-4 driver |
| `vtab.py` | eff7e94d0f8ba5b627e4b69fe1f600f9 | tables |
| `vmd.py` | 28b752c120fb364a00305dcec3938091 | tables |
| `vdiag.py` | 4c4912d10ad84dfab8e5f78463b45b0a | the text's number at a node |
| `t9.py` | b44b263f8b949dc929062e58bf3fdb14 | k = 4 batch |
| `t11.py` | 7989578168c54e593acf67150022dade | shared jets |
| `t12.py` | 8d4fa7295ec313c78c3e22d218e9bdb8 | width study |
| `t13.py` | 64c8b72dc9e746e04f872c1f2ac29d88 | x-columns through the element entry point |
| `val.py` | 12498d01c95f30bd5fd9d16dd8429cd3 | runs gres for comparison |

- The engine in `eng/` is copied unchanged from `S/rig4l2`: `ball` 379625b6, `bjet` b574e018, `cells` 981202bf, `cells3`
  efc7b11c, `che` 1ceccc22, `letters` acf54306, `tm` fce63af4, `tmk` 2e5430af.
- `fl/gres5.py` is a copy used only for comparison.
- `g0` and `g0c` are symlinks into S.

**Entry points:**

- **Per cell:** `gphi_cells(bg, cells, chart_h, chart_hv, mu, kmax, kmin=0, K=3, method='tm', nb=4, jets=None, ...)`
  - `cells` is an array of (t, σ, x) boxes in the global chart, shape (nc, 3, 2). The element's chart is given by h_i
    and h′_j.
  - For each k it returns: `GJ` (a bound on 𝒢^Φ_J for every real word J, shape 7^k × nc), `Gmax`, `Garg`, and `Gw` (the
    bound on 𝒢^Φ_(k)).
  - `jets=(F, (Ut, Vt, Xt))` accepts the letters' own order-4 or order-5 jets from `C3.cell_jets_tmk_shared` and
    truncates them. This is valid because the basis is ordered by total degree. t11 confirmed the results equal those
    from the code's own order-3 jets to 9.5e-15 relative.
- **Per element:** `gphi_element(bg, lay, i, j, mu, kmax, grid=None, nb=4, batch=12, cells=None)`
  - Returns, for each k, `GJ`, `Gmax`, `Garg` and `Gw`, plus G^ρ, the maximum over k ≤ kmax of `Gmax`. With μ = 1 and
    kmax = 3, G^ρ is the number eq:appc-target asks for.
  - By default it covers the closed use box U_ij × [−1, 1] with the grid from `element_grid(lay, i, j)`: half-widths of
    at most (2⁻⁵, 2⁻⁴, 2⁻⁴) in (t, σ, x), endpoints on the 2⁻²⁴ grid, rounded outward. Explicit `cells=` may be passed
    instead; they must cover U_ij × [−1, 1].
  - Cells per element at the default widths: 1,296 in layout A (4 elements), 1,728 in S1 (6 elements) and 2,448 in S2 (4
    elements).
- **Swapping the background:** `CL.Background(seed)` reads `CL.APP[seed]`.

**How the default method ('tm') works:**

1. **Stage 1** forms the complex words ℒ^(J∖U) 𝒲_q from the cells' Taylor-model jets, at order K = 3. The results become
   first-order Taylor models in w = (θ₁, θ₂, δt, δσ, δx).
2. **n_α:** a rigorous bound over the cell's u-range (`xi_derivs_ball`, `n_sup`).
3. **p^(i):** Taylor-model enclosures of ∂^δ e^(2P), ∂^δ e^(2Q) and ∂^δ e^(−2S) over the cell's (t, σ) box times 32
   x-pieces covering all of [−1, 1]. This is the text's supremum over x, so D2 is respected.
4. **Stage 2** (`stage2t`):
   - groups the sum over U inside the absolute value, as the text does;
   - covers the phase domain [0, π/4]² with nb × nb boxes and reaches the whole torus through the D4 × D4 symmetry and
     the orbits of the words;
   - linearises |c| where its sign is fixed;
   - bounds G_J² and 𝒢^Φ_(k)² as quadratic forms over each box;
   - bounds columns whose weight μ^((k−|α|)/2) is at most 10⁻² without phases.
5. Rounding is outward throughout (UR/ETA).

**Selftest.** `python3 phic.py --selftest` passed in 210 s on the final code (`out/selftest3.log`):
1. **Gram check of the frame:** deviation 0. The mutant `drop_epszb` is detected, at 0.768.
2. **Containment on a thin cell.** The cell is 2⁻²⁴ wide, at gres5's argmax node FIX_NODE (A(1,1), seed 1, μ = 1). The
   enclosure contains gres5's v5 floats at every k and stays within ×1.2 on Gmax and ×1.3 on Gw:

   | k | 0 | 1 | 2 | 3 |
   |---|---|---|---|---|
   | Gmax ratio | 1.000 | 1.032 | 1.063 | 1.085 |
   | Gw ratio | 1.000 | 1.063 | 1.095 | 1.164 |
3. **Negative control:** the mutant `drop_q5`, which drops the q = 5 terms, gives k1 at 0.896 of the float, so the
   selftest rejects it.
4. **Phase domain plus symmetry images against the whole torus:** they agree to 4.1e-16 relative over every word.

`diag.py` reproduces gres5's v5 at that node to seven digits: k1 1.3557487 against 1.3557485, and k3 12.376036 against
12.376035. That pins the float side of every comparison.

## 3. Validation

**Setup:**
- Each cell was compared with gres5 at its 3 × 3 × 3 nodes (`vcell.py`).
- The enclosures use method tm with nb = 4. They take μ = 1 for k ≤ 3, and the case μ for k ≤ 4 where marked. The case μ
  values are 1e-5 / 3e-5 for A (seeds 1 / 2), 1e-6 for S1 and 3e-6 for S2.
- Seed 1: the cells where gres's float is largest are S1(2,1) (the u* cell) and A(1,0). The typical cells are A(0,0)
  (far out) and S1(1,1).
- Seed 2: the cells where the float is largest are S2(1,0) (the u* cell) and A(1,0). The typical cells are A(0,0) and
  S2(0,1).
- Half-widths are given as t/σ/x. Every enclosure is at least gres's maximum at the 27 nodes.

**Results** (`out/val_s1.json`, `out/val_s2.json`, `out/val_s1b.json`):

| cell | μ | k | 𝒢^Φ max (enclosure) | gres v5 | ratio | 𝒢^Φ_(k) (enclosure) | gres v5 | ratio |
|---|---|---|---|---|---|---|---|---|
| s1 S1(2,1) u*, 2⁻⁵/2⁻⁵/2⁻⁵, u −1.115..−1.100, v 2.214..2.307, x −0.25..−0.1875 | 1 | 1 | 76.81 | 49.29 | 1.558 | 99.33 | 65.31 | 1.521 |
| | 1 | 2 | 480.2 | 149.7 | 3.208 | 954.3 | 341.2 | 2.797 |
| | 1 | 3 | 7,491 | 623.4 | 12.02 | 16,890 | 1,982 | 8.525 |
| | 1e-6 | 1 | 51.68 | 43.28 | 1.194 | 67.72 | 55.97 | 1.21 |
| | 1e-6 | 2 | 123.3 | 102 | 1.209 | 247.5 | 193.4 | 1.279 |
| | 1e-6 | 3 | 304.5 | 240.1 | 1.268 | 866.9 | 625.6 | 1.386 |
| | 1e-6 | 4 | 768.4 | 594.6 (v4) | 1.292 | 3,086 | 2,129 | 1.449 |
| s1 S1(2,1) u*, 2⁻⁴ in all three, x −0.25..−0.125 | 1 | 1 | 92.02 | 51.92 | 1.772 | 124 | 68.44 | 1.812 |
| | 1 | 2 | 687.3 | 158 | 4.351 | 1,534 | 356.5 | 4.303 |
| | 1 | 3 | 12,380 | 643.1 | 19.26 | 38,520 | 2,064 | 18.66 |
| s1 A(1,0), 2⁻⁴ in all three | 1 | 1 | 19.35 | 4.529 | 4.272 | 35.11 | 5.369 | 6.54 |
| | 1 | 2 | 239.2 | 10.67 | 22.41 | 653.2 | 21.8 | 29.97 |
| | 1 | 3 | 4,029 | 39.61 | 101.7 | 16,550 | 92.72 | 178.4 |
| s1 A(0,0), 2⁻⁴ in all three | 1 | 1 | 5.643 | 0.05892 | 95.76 | 6.899 | 0.06978 | 98.88 |
| | 1 | 2 | 150.6 | 0.1481 | 1,018 | 186.6 | 0.2729 | 684 |
| | 1 | 3 | 5,785 | 0.5442 | 10,630 | 6,819 | 1.151 | 5,923 |
| s1 S1(1,1), 2⁻⁴ in all three | 1 | 1 | 4.419 | 3.264 | 1.354 | 6.494 | 4.035 | 1.609 |
| | 1 | 2 | 16.09 | 8.409 | 1.914 | 49.6 | 17.46 | 2.84 |
| | 1 | 3 | 106.1 | 32.21 | 3.295 | 685.7 | 81.5 | 8.414 |
| s2 S2(1,0) u*, 2⁻⁵/2⁻⁵/2⁻⁵, u −1.115..−1.100, v 0.500..0.594 | 1 | 1 | 136.8 | 130.1 | 1.051 | 182.3 | 168.7 | 1.081 |
| | 1 | 2 | 371.9 | 341 | 1.091 | 806.1 | 692.1 | 1.165 |
| | 1 | 3 | 1,604 | 1,412 | 1.136 | 4,288 | 3,202 | 1.339 |
| | 3e-6 | 1 | 133.8 | 127.8 | 1.047 | 174.4 | 162.2 | 1.075 |
| | 3e-6 | 2 | 267.7 | 250.5 | 1.069 | 538.6 | 475.1 | 1.134 |
| | 3e-6 | 3 | 546 | 491.3 | 1.111 | 1,655 | 1,338 | 1.237 |
| | 3e-6 | 4 | 1,094 | 1,015 (v4) | 1.077 | 5,163 | 3,908 | 1.321 |
| s2 A(1,0), 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 1 | 8.569 | 7.802 | 1.098 | 11.14 | 9.348 | 1.192 |
| | 1 | 2 | 23.78 | 18.46 | 1.288 | 60.74 | 38.45 | 1.58 |
| | 1 | 3 | 109.4 | 68.8 | 1.59 | 534.8 | 165.6 | 3.229 |
| s2 S2(0,1), 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 1 | 0.3505 | 0.318 | 1.102 | 0.45 | 0.3749 | 1.2 |
| | 1 | 2 | 0.9785 | 0.8058 | 1.214 | 2.204 | 1.468 | 1.502 |
| | 1 | 3 | 4.335 | 2.991 | 1.449 | 15.41 | 6.254 | 2.464 |
| s2 A(0,0), 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 1 | 0.05442 | 0.04719 | 1.153 | 0.07437 | 0.05581 | 1.333 |
| | 1 | 2 | 0.1629 | 0.1183 | 1.376 | 0.4253 | 0.217 | 1.96 |
| | 1 | 3 | 0.8011 | 0.4341 | 1.845 | 4.153 | 0.9107 | 4.561 |
| s1 A(1,0), 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 1 | 4.312 | 3.881 | 1.111 | 5.634 | 4.589 | 1.228 |
| | 1 | 2 | 12.2 | 9.139 | 1.335 | 31.92 | 18.57 | 1.719 |
| | 1 | 3 | 59.28 | 33.88 | 1.75 | 315.1 | 78.77 | 4.001 |
| s1 A(0,0), 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 1 | 0.0547 | 0.04716 | 1.16 | 0.07484 | 0.0558 | 1.341 |
| | 1 | 2 | 0.1644 | 0.1185 | 1.388 | 0.4301 | 0.2179 | 1.974 |
| | 1 | 3 | 0.8118 | 0.4353 | 1.865 | 4.206 | 0.9183 | 4.58 |

**k = 4 batch** (t9): the cell v1c0, split in two along x, at μ = 1e-5. Against gres's v4 at its 27 nodes, for k = 1 to
4:
- Gmax ratios: 1.067 / 1.074 / 1.097 / 1.104.
- Gw ratios: 1.10 / 1.11 / 1.16 / 1.28.

**Separating D2 from the enclosure's own looseness** (`vdiag.py`, `out/vdiag_s1.json`). I evaluated the seed-1 u* cell's
argmax node (−1.1, 2.2136), at x from −0.25 to −0.1875:
- **With p taken as gres does:** k3 is 623.43, equal to gres's v5.
- **With p taken as the text does** (41 x-samples), for k = 1 to 3:
  - at μ = 1: 64.19 / 310.8 / 3,623.8;
  - at μ = 1e-6: 47.45 / 111.9 / 263.7.
- **The 2⁻⁵ cell's enclosure against the text's number at that node,** for k = 1 to 3:
  - μ = 1, nb = 4: ×1.20 / 1.55 / 2.07;
  - μ = 1, nb = 8: ×1.16 / 1.48 / 1.94;
  - μ = 1e-6: ×1.09 / 1.10 / 1.15.

**Width study** (t12). Cells are nested at a common corner, at μ = 1; ratios are against a thin 2⁻²⁴ cell. In the row
labels, "iso e" means half-width 2^(−e) in all three directions; t4 is t at 2⁻⁴ with σ and x at 2⁻⁷; s4 is σ at 2⁻⁴ with
t and x at 2⁻⁷; x4ts7 is x at 2⁻⁴ with t and σ at 2⁻⁷.

A(1,0) node at (−2.4995, 0.5, x −0.25):

| cell | k0 | k1 | k2 | k3 |
|---|---|---|---|---|
| thin | 0.6208 | 3.355 | 8.278 | 31.26 |
| iso4 | ×2.05 | ×6.04 | ×32.6 | ×154.8 |
| iso5 | ×1.01 | ×1.05 | ×1.12 | ×1.25 |
| iso6 | ×1.00 | ×1.02 | ×1.02 | ×1.04 |
| iso7 | ×1.00 | ×1.01 | ×1.01 | ×1.02 |
| t4 | ×1.37 | ×1.99 | ×6.02 | ×20.74 |
| s4 | ×1.00 | ×1.01 | ×1.02 | ×1.04 |
| x4ts7 | ×1.01 | ×1.03 | ×1.04 | ×1.07 |

S1 u* node at (−1.1, 2.2605, x −0.25):

| cell | k0 | k1 | k2 | k3 |
|---|---|---|---|---|
| thin | 9.066 | 66.66 | 371.1 | 5,081 |
| iso4 | ×1.06 | ×1.40 | ×2.01 | ×2.76 |
| iso5 | ×1.02 | ×1.17 | ×1.37 | ×1.58 |
| iso6 | ×1.01 | ×1.08 | ×1.18 | ×1.28 |
| iso7 | ×1.01 | ×1.04 | ×1.09 | ×1.14 |
| t4 | ×1.01 | ×1.06 | ×1.11 | ×1.18 |
| s4 | ×1.01 | ×1.28 | ×1.65 | ×2.12 |
| x4ts7 | ×1.05 | ×1.09 | ×1.16 | ×1.28 |

**Time per cell:**

| run | wall | CPU | memory |
|---|---|---|---|
| one cell, k ≤ 3 at μ = 1, nb = 4 | 51–72 s | ≈ 35 CPU-s | 772 MB |
| one cell, k ≤ 3 at μ = 1, nb = 8 | 73 s | — | — |
| one cell, k ≤ 4 at the case μ | 438–444 s (stage 1 words 280 s, stage 2 96–101 s) | — | 1.14 GB |

## 4. Costs

**Measured costs:**
- **k ≤ 3 at μ = 1:** about 7–9 CPU-s per cell in a batch, plus about 25 CPU-s per batch on each chart side. Memory is
  about 90 MB per extra cell: 16 cells in two batches of 8 took 167 CPU-s and 1.35–1.40 GB. Batches of up to about 18
  cells fit under 2.5 GB.
- **k ≤ 4 at the case μ:** about 145 CPU-s per cell plus about 70 CPU-s per batch, so about 170 CPU-s per cell. Memory
  is +0.44 GB per cell, so batches hold at most 3 cells. Two cells took 650 s wall, 360 CPU-s and 1.58 GB.
- **CPU share:** the jobs got about 0.55 of a core throughout (CPU time over wall time).

**Standalone:**
- **𝒢^ϱ_ij.** Element covers at the default widths come to 15,552 cells for seed 1 (A plus S1) and 14,976 for seed 2 (A
  plus S2): 30,528 in all. At 9–10 CPU-s per cell that is about 76–85 CPU-hours: about 140–155 wall-hours at 0.55 of a
  core, or about 20 hours on four free cores. The count falls if only elements with a point in the tilted domain are run
  (P-APPC2 line 1219); I did not count that subset.
- **𝒞_f inputs** (k ≤ 4 at the case μ) on the same cells: 30,528 × about 170 CPU-s ≈ 1,440 CPU-hours. That is not
  feasible as the code stands.

**Inside the jets pass on RIG-LIE2's cover.** RIG-LIE2 §2.5 puts the cover at 15.8–19.7 k cells for seed 1 and 11.2–15.0
k for seed 2, with the letters at 20.6 CPU-s per cell in one-side batches of 72 cells.
- **k ≤ 3 at μ = 1** costs about 8–9 CPU-s per cell, roughly 40 % of the letters: about 60–87 CPU-hours over both seeds.
  The level-0 cells that are not refined further are 2⁻⁴ wide in t, so they must be halved in t (F3). They are 47–78 %
  of 4,080 per seed, which adds about 8–16 CPU-hours.
- **Separate batches, not shared ones.** At about 90 MB per cell against the letters' 25 MB, a shared batch under 2 GB
  would hold about 15 cells instead of 72. The letters' overhead of about 278 CPU-s per chart side would then rise from
  about 3.9 to about 18 CPU-s per cell. Sharing jets saves less than 1 s per cell (t11). So 𝒢^Φ belongs in its own
  batches over the same cells, not inside the letters' batches.
- **k ≤ 4 at the case μ** costs about 170 CPU-s per cell, eight times the letters: about 1,280–1,640 CPU-hours.
- **Covering whole elements.** The cover's cells give an element's number only where the cover reaches all of U_ij ×
  [−1, 1]. A cell that meets two elements needs stage 2 once in each element's chart.

## 5. What was run now

I did not run 𝒢^ϱ_ij, for two reasons: it is about 40 times the two-core-hour limit, and on appC_R528 it would not be
the paper's number (F1). Instead I ran two x-columns through `gphi_element(cells=)` with t13. Each column has 16 cells
over x ∈ [−1, 1] at x half-width 2⁻⁴, poles included. Both worked: the per-element entry point runs, and the poles do
not break the frame.

| column (seed 1) | wall | CPU | memory | result (k3) |
|---|---|---|---|---|
| A(0,0) at U −7.4863, v 1.25; t/σ half-widths 2⁻⁵/2⁻⁴ | 279 s | 167.5 CPU-s | 1,400 MB | maximum 1.343 at x ∈ [−0.125, 0.125]; symmetric in x; 0.52 at the poles |
| S1(2,1) u* at U −1.1, v 2.2605; t/σ half-widths 2⁻⁵/2⁻⁵ | 298 s | 167.3 CPU-s | 1,350 MB | per k: 11.00 / 82.73 / 512.0 / 8,373.5; maximum at x ∈ [0, 0.125]; 3,980 and 5,295 at the two poles |

**What the columns suggest (indicative only, because of F1):**
- **A(0,0):** P-RES2's float for the whole element is 1.68. The column covers one (t, σ) cell only, so the two are not
  comparable.
- **S1(2,1), the u* element:** the element's bound is at least 8,374, against P-RES2's float of 4,626 there.
  - At these widths, ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) would fall by at least 0.26 decades.
  - The text's own number near u* is about 4.7–5.1 × 10³ (the thin cell gives 5,081 at x = −0.25). Refining the cells at
    u* could therefore bring the loss down toward about 0.04 decades.
- **𝒞_f:** at the case μ the enclosure of 𝒢^Φ_(k) sits ×1.08–1.45 above the float. I did not compute how that carries
  into log 𝒞_f.

## 6. What is left

1. **Production's ĝ (F1).** Point `CL.APP[seed]` at production's file and run there. The appC_R528 runs validate the
   code only.
2. **The full runs.** 𝒢^ϱ_ij needs about 76–85 CPU-hours; it is ready to call, one `gphi_element` per element with μ = 1
   and kmax = 3. The 𝒞_f inputs need a speed-up before they can run.
3. **A faster path at the case μ.** At one cell, stage 1 spends 280 of 440 s building every k = 4 word. Building ℒ^m𝒲_q
   only for m ≤ 1–2 where the weights are below 10⁻² should cut that sharply. Stage 2's prep is 50 s at k = 4 and about
   7 s at k ≤ 3, and can also be made faster.
4. **Tighter enclosures at the hot cells:**
   - refine cells at u*, where the loss is linear in the width (×1.58 at 2⁻⁵, ×1.14 at 2⁻⁷);
   - use more phase boxes only where they pay: nb = 8 takes k3 from ×2.07 to ×1.94.
5. **The t-width cliff (F3).** Try a higher Taylor-model order, using the letters' order-4 or order-5 jets, and confirm
   the cause, which is still unverified.
6. **Wider cells in σ and x.** Test σ and x at 2⁻³. That would cut each element's cell count by 2 to 4 times.
   Half-widths of 0.256 and 0.5 fail outright (F4).
7. **Cells shared by two elements** need stage 2 in each element's chart.
8. **Elements to run.** Only elements with a point in the tilted domain need targets (P-APPC2 line 1219). That list is
   not formed yet.
9. **Certificates.** The certificate format for [[pending:computational-appc-targets]] has not been produced.
10. **gres at μ = 1.** Any μ = 1 float built from gres with p over a few x-nodes understates the text's number (F2). The
    enclosures replace those floats; they do not correct them.
11. **More runs, if wanted.** `phic.py`'s jets argument and `element_grid` were added late. The selftest was re-run on
    the final code and passed, and t11 shows the jets path agrees, but the full validation table was run before those
    additions.
