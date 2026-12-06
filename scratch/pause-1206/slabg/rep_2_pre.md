## 2. Machinery and interfaces

All code is in `S/slabg/` (stdlib + numpy; Fractions for every geometric and summed quantity). Files and md5 prefixes are
listed in §7.

### 2.1 Geometry and incidence (`slabg.py`)

- τ₁ = u + κ′(v − ½), τ₂ = v + κ(u + 10), κ = κ′ = 1/100 as Fractions; D^κ = D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*} with u* = −2
  (D_A) or −11/10 (D*, exact; the evaluator's float −1.1 is not used for the domain), v* = 7/2.
- A cell is a box with binary64 ends (exact dyadics) times the whole leaf. Its part in D^κ is clipped **exactly** (a
  Sutherland–Hodgman pass in Fractions against τ₁ = u* and τ₂ = v*); τ₁, τ₂ are linear, so their ranges over the
  polygon are exact min/max over its vertices. A cell meets the face Σ₁(t, v*) iff t is in its τ₁-range (the polygon is
  convex), so it meets a slab I_k iff its τ₁-range meets I_k: **the incidence is exact**, and for t ∈ I_k the face is
  covered by the cells meeting I_k. The same in τ₂ for Σ₂(u*, t) and J_l.
- Slabs: I_k = [s_k, s_(k+1)] in τ₁ over [−10, u*], J_l in τ₂ over [½, v*], with exact Fraction edges (uniform by
  default; any increasing edges are accepted).
- The base cells are the evaluator's grid rectangles; where the grid stops short of u* (in D_A its last node is
  −2.0228, 0.0228 short of u* = −2) a column [u_last, u*] is added and the stub there is the provider's clamp, counted
  and labelled (§4.6).

### 2.2 Per-slab maxima with branch and bound (`slabg.SlabMax`)

M_k[f] := max over the cells meeting I_k of an upper bound of f on the cell's part. A heap per slab; while the arg-max cell
straddles the slab (its τ-range is not inside I_k), is clipped by ∂D^κ, or its bound exceeds a value it attains by
more than rtol = 10⁻³ relative, and its depth is below dmax = 6 and its binary64 box can still be halved
(`Cells.splittable`: the D* extension column, §4.6, is 2·10⁻¹⁶ wide and cannot), it is replaced **in that slab** by those
of its four children that still meet the slab. Children are created once and shared by every slab and every bracket (the
boxes are kept as one growing array, so a bracket's cost does not grow with the number of cells already made). The loop
also stops after 400 refinements per bracket (`iters`) and after 12 refinements in a row that lowered the slab's maximum
by less than rtol (`patience`; a flat bracket otherwise refines to depth 6 everywhere). Every stop only leaves a larger
bound. M_k only decreases and stays an upper bound (a child covers its part of the parent; a child that misses I_k meets
no face of I_k). The value "attained" is the largest point value at the cell's corners and leaf nodes
(`provider.corners`): it decides refinement only and never enters a bound.

The slab integral is ∫_(I_k) sup_Σ F ≤ |I_k| M_k (or ≤ W_k M_k with the weight factored, §2.3); the sum over k is
formed exactly in Fractions and rounded up once (`iv_sum_up`).

### 2.3 Interval arithmetic and labels

`slabg.IV`: every binary64 operation followed by one `nextafter` step outward (round-to-nearest is within half an ulp).
Labels PROVED < MIXED < FLOAT; every result carries the weakest label that entered it (R-PORT-B: a value formed through
a FLOAT stub is FLOAT, however proved its other parts).

**The weight is factored out of the brackets and integrated per slab.** Φ is the exact Fraction primitive of the
piecewise-linear rates (`phi.PLRate`, copied from rig5w). In mode `tau` (the text, φ = Φ_o(τ₁) + Φ_i(τ₂),
prop:tl5-hf-linear), on Σ₁(t, v*) the first factor is e^(Φ_o(t)/2), common to the whole face, so

  ∫_(I_k) sup_(Σ₁(t)) F e^(φ/2) dt ≤ M_k[F e^(Φ_i(τ₂)/2)] · W_k,  W_k = ∫_(I_k) e^(Φ_o(t)/2) dt,

and only e^(Φ_i(τ₂)/2) stays inside the bracket, bounded per cell by `exp_half_up(up(Φ_i(τ₂,hi)))` (Σ₂: o and i
exchanged, with τ₁,hi clipped to u*). W_k is bounded by `wint`: the slab is cut at the rate's nodes and into 8 pieces;
on a piece [x₀, x₁] the rate is linear, so Φ(t) ≤ Φ(x₀) + a_max(t − x₀) and the piece gives at most
e^(Φ(x₀)/2)(e^(a_max h/2) − 1)/(a_max/2), with outward rounding. For constant rates this is exact (the S_M selftest's
slack is 8·10⁻¹⁵). The S_M weight w_t = e^(φ(t,v*)/2) = e^(Φ_o(t)/2) e^(Φ_i(v*)/2) is handled the same way, and the
S-norm's e^(−φ) by `wint_neg` (e^(−Φ/2), a_min). The first version kept the whole weight in the bracket at the slab's
right end; that costs a factor up to e^(a_o |I_k|/2) per slab, which at K = 50 put S_F 0.19 decades above the record.
Mode `uv` (the evaluator's weight φ = Φ_o(u) + Φ_i(v)) keeps the weight inside the bracket, so the effect of the
argument is measured separately (§4). The rates must be ≥ 0 (asserted in `wint`; they are).

### 2.4 Providers (`provider.py`): the one interface every letter, coupling and rate passes through

    prov.label                       PROVED | MIXED | FLOAT (the weakest it supplies)
    prov.cell(name, C, ids)          -> IV: enclosure of the point function `name` on each cell's box, leaf included
    prov.corners(name, C, ids)       -> (n, 4, m) point values at the box corners and leaf nodes (refinement only)
    prov.scalar(name)                -> (IV, label): couplings, counts, weights, option sets
    prov.rates()                     -> (PLRate a_o, PLRate a_i, label)
    prov.names(), prov.labels[name]

`integrals.py` and `slabg.py` see nothing else. **A Ball provider for the proved letters implements these four methods
and the machinery takes it without change**: `cell` returns its Ball enclosure (hi = mid + rad rounded up, lo likewise
down), `corners` any values it attains (or the mids), `scalar` its coupling Balls; per-name labels let a provider be
MIXED (proved letters with FLOAT couplings, say), and the result label follows.

- `GridFloatProvider` — **the FLOAT stub** of this package: each point function is the multilinear interpolant of the
  evaluator's node values on its (u, v, x) grid, piecewise linear in x between the 15 leaf nodes; its supremum over a box
  inside one grid rectangle times the leaf is the max over the four corners and the x nodes, so the stub's enclosure is
  exact **for the stub** (two outward steps) and a bound of nothing the text defines. Beyond the grid it is clamped.
  Everything it supplies is labelled FLOAT.
- `FuncProvider` — closed-form monotone functions with exact enclosures, labelled PROVED, used by the selftests.
- `BallProvider` — point functions written in Ball arithmetic (`ball.py`, the RIG-FAST layer copied from rig5w, md5
  379625b6): each cell's box enters as two Balls (mid, radius rounded up) and the result Ball's outward [lower, upper]
  is the enclosure; corners are the mids. Labelled PROVED. The selftest `t_ball` runs S_F through it unchanged and
  checks the result against the exact value and against `FuncProvider` (§3). This is the shape a provider of the proved
  letters takes.

Point functions and scalars by integral (names as in the code; the stub is fed from the evaluator's dump, §4.1):

| integral | point functions | scalars | rates |
|---|---|---|---|
| S_F | ao = 𝔞_o, ai = 𝔞_i | mu | a_o, a_i |
| S_M | Om = 2Ω̂²(1 + c/κ′)^(1/2), m = max(1, 𝔴)⁶R^(3/2), v6R3 = 𝔳₀⁶R⁻³, v8R3, v4R3, kk2 = 𝔨₂, k2p = 𝔨₂′, k0u = 𝔨₀^j, kmu = 𝔨₂^j, w1 = ϖ₁, w2 = ϖ₂, lG = 𝔩_D^Ω(𝔙_Γ), lJG = 𝔩_J^Ω(𝔙_Γ), LP2 = (𝔨_dir^Λ^(1/2) + 𝔩_D^(Ω,∂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂) (𝔨₂^j)^(1/2))², D = \|D̂∂_γ\|, dg2 = 2\|∂_γ\|², kg = 𝔨_γ, l2 = 𝔩(𝔙₂) | mu, cA = 𝔠^Mq₁, cB = 𝔠^Mq₂, C3 = C_(E,3), C4 = C_(E,4), U_Om (97 weights), UM (49 values of 𝔲_M) | a_o, a_i |
| 𝔯_w | bro, bri (the ϱ parts of 𝔟_o, 𝔟_i), b0o, b0i (the η₀ parts) | mu, t0b (the η₀ level) | none (no e^(φ/2) in 𝔯_w) |
| 𝔯_M, ε_M | those of S_M and v6 = 𝔳₀⁶, v4 = 𝔳₀⁴, k2z = k₂^z, vol = leaf density (2π²R³) | rmn = μ/ν, Tq = 𝔗(𝔶), xz = 𝔵^z | a_o, a_i |
| ε (𝒮) | so, si = vol·(2Ω̂²s)², vol·(2√c Ω̂²s)² for s = s_N[2R̂ic] and for the ϱ part | none | a_o, a_i (e^(−φ)) |

### 2.5 The integrals (`integrals.py`)

- **S_F** = μ^(−3/2)(Σ_k W_k M_k[𝔞_o e^(Φ_i(τ₂)/2)] + Σ_l W′_l M_l[𝔞_i e^(Φ_o(τ₁)/2)]), W_k = ∫_(I_k) e^(Φ_o/2),
  W′_l = ∫_(J_l) e^(Φ_i/2) (§2.3).
- **S_M** = μ^(−3/2) Σ_k W_k e^(Φ_i(v*)/2) M_k[Om] M_k[m] (cA X1_k Y1_k + cB X2_k Y2_k), X1_k = C3 M_k[v6R3]^(1/2) M_k[k2p + w1 k0u]^(1/2), X2_k = C4 M_k[v8R3]^(1/2) M_k[lG k2p^(1/2) + (lJG
  + μ^(1/2) w2^(1/2)) kmu^(1/2)], Y2_k = min((M_k[v4R3 max(1 + 8D², dg2)] M_k[kk2])^(1/2), M_k[v4R3 max(c₀ k0u,
  c₁ kg)]^(1/2) for the r = 2 option of least base-cell bound in that slab, that bracket then refined), Y1_k = the
  chosen option's bound. 𝔜^Ω_(2,t) is itself a minimum at each t, so any one option per slab is a valid upper bound;
  no choice is involved there. Every factor is nonnegative and each
  bracket at t ∈ I_k is at most its slab maximum, so the product of slab maxima bounds the integrand on the slab.
- **Options fixed per slab**: for each slab every option's bracket is bounded unrefined from the base cells (194 =
  97 weights × the two r = 3 forms), and ∘ = ((μ 𝔱_(3,0)(𝔲_M) + 𝔱_(3,1)(𝔲_M) M_k[l2]²) M_k[kk2])^(1/2) with 𝔲_M the
  best of the 49 values for that slab; the slab takes **the option of least upper bound, ∘ winning ties** (an option
  replaces the incumbent only if it is lower by more than 10⁻¹² relative (`TIE`), ∘ first, then ascending weight, form 1
  before form 2: the evaluator's order). The selection is made on the base-cell bounds, and only the chosen bracket is
  then refined by B&B in its slabs: the option's own bracket, or for ∘ its 𝔱_(3,0)(𝔲_M) bracket (𝔱_(3,1), [𝔩(𝔙₂)] and
  [𝔨₂] are refined plain brackets). Refinement only lowers the chosen bound, so the chosen option stays the least of
  the bounds compared. The same o_k (and 𝔲_M) is used in 𝔜′_(o_k) for 𝔯_M. A per-slab choice is constant on
  finitely many intervals, so each option is assigned on a Borel set (§1.4).
- **𝔯_w** = μ^(−3/2)(Σ|I_k| M_k[𝔟_o] + Σ|J_l| M_l[𝔟_i]) without weight; computed both for the two coefficients
  separately (the evaluator's split form, ϱR_ϱ + η₀R₀) and for the text's sup of the combination at the record's
  (ϱ, η₀).
- **𝔯_M, ε_M**: per slab with S_M's factors and ς_k = M_k[k₂^z](1 − 𝔵^z)⁻¹ A_k^(1/2), A_k the face-area bound below;
  𝔜′_(o_k) = 7(μ/ν)^(3/2)(c₁ M_k[v6R3 dg2]/2)^(1/2) ς_k ((∂_γ¹)² stubbed by \|∂_γ\|², as the evaluator does), 𝔜′_∘ =
  7(μ/ν)^(3/2)(M_k[v6R3 dg2]/𝔲_M)^(1/2) ς_k, 𝔜″₁ = μ^(3/2)π(98 M_k[𝔳₀⁶])^(1/2), 𝔜″₂ = μ^(3/2)π(686 M_k[𝔳₀⁴])^(1/2),
  𝔛′ = 301^(1/2) 𝔗 (μ/ν)² C4 M_k[v8R3]^(1/2) ς_k.
- **Face L² norms (ε) and face areas** (`Lines`, `face_sq_up`, `S_norm`): Σ₁(t, v*) is parametrised by v with
  dτ₂/(1 − κκ′) = dv (Σ₂ by u, dτ₁/(1 − κκ′) = du). A face of slab k meets grid row j only in cells of row j that meet
  slab k, in a v-set of measure at most the row's height h_j inside [½, v*]; so
  ∫_(Σ₁(t,v*)) g dv ≤ Σ_j h_j max_(cells of row j meeting I_k) [g]_cell for every t ∈ I_k, with g the squared integrand
  times the leaf density and e^(−Φ_i(τ₂)) bounded per cell from Φ_i(τ₂,lo) (Σ₂: e^(−Φ_o(τ₁)) from τ₁,lo), the face's
  common factor e^(−Φ_o(t)) taken out as above. The height of row j for slab k is the row's height cut to the largest
  extent any face of the slab has in that row (`top_k`: the face's v-range [½, v_top(t)] is concave in t, so its
  maximum over the slab is at an end or at the kink, exactly). The rows may be those of a regular sub-grid (`depth` d:
  every base cell split d times), which removes the partial-row slack. ‖·‖_(1,t) ≤ e^(−Φ_o(t)/2)(that sum)^(1/2) and
  𝒮 ≤ Σ_k W⁻_k (·)^(1/2) + Σ_l W′⁻_l (·)^(1/2), W⁻_k = ∫_(I_k) e^(−Φ_o/2) (`wint_neg`), rounded up.
