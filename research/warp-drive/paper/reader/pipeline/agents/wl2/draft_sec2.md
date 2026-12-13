## 2. The constructions, each behind a switch

All code is in S/wl2/code: wdproved.py is R-W-DEC's fixed copy (md5 2aa481d8) with the switches below added; wdrun2.py
and wdself4.py are W-DEC's runner and a new selftest file. Every switch defaults to off, and off reproduces W-DEC's fixed
figures to the last bit (§3, check 1).

### 2.1 Lever (a): the first-order family with L per face (switch FAM1 'L')

*What the text admits.* lem:tl5-hfj-face (b) (ch. 87, 9189–9262) lets the steps of first order use their own family of
forms on each face Σ₁(a, b), with 𝔳₀ and 𝔴₀ of that family and 𝔲₁^a + 6ℓ_γ in place of 𝔲₁^a; lem:tl5-hfj-forms (9151)
gives the transport with forms h₀ = α(v)² du² + β(v)² dv² + ρ(v)² γ₀ along the curves and ℓ_γ = max(0, −α′/α, −β′/β,
−ρ′/ρ), the term 2rℓ_γ (r = 3 for C₁: 6ℓ_γ) joining 𝔲.

*The family used.* For the face of p (τ₁ = a, τ₂ ≤ b with a = τ₁(p), b = τ₂(p)), a candidate form h₀^c (one of the 1,850
forms of CANDS 'fine', constant along the curves) and a number L ≥ 0 give the form λ(v)² h₀^c with
λ(v) = exp((L/6)(1 − κκ′)(v_p − v)). Then:

- α, β, ρ are those of h₀^c times λ, positive and C¹ on [1/2, v_p], so lem:tl5-hfj-forms applies;
- −λ′/λ = (L/6)(1 − κκ′), so ℓ_γ = (L/6)(1 − κκ′) ≤ L/6 (0 < κκ′ < 1); the code puts lgam = L/6 rounded up
  (rup(·, 4)) into 𝔲₁ + 6|D̂∂_γ| + 6ℓ_γ, and the integrand is nondecreasing in it (entry_pi.selftest's monotonicity);
- a rank-3 norm scales as λ⁻³, so 𝔳₀⁶ becomes 𝔳₀⁶ λ(v)⁻⁶ = 𝔳₀⁶ exp(−L(1 − κκ′)(v_p − v)). On the face τ₁ = a,
  u = a − κ′(v − 1/2), so τ₂ = v + κ(u + 10) = (1 − κκ′) v + const and the factor is exp(−L(τ₂(p) − τ₂(q))) ≤ 1 at every
  face point q (τ₂(q) ≤ τ₂(p) on the past face);
- λ(v_p) = 1, so 𝔴₀(p) is that of h₀^c.

The choice of (c, L) is made per fine piece (slab k of τ₁, fine threshold interval (b′_(i−1), b′_i] of τ₂(p)), so it is a
function of the face (a, b), as the lemma requires. The selection (minimise 𝔴₀⁶ max(F₁, K² F₇) over the candidate forms
in use and L ∈ {0, 0.25, 0.5, 1, 2, 4, 8, 16}) is a float heuristic; every choice is admissible, so it needs no
enclosure. L = 0 is the old family.

*The bound (proved here).* Let g(C) be the outward upper bound of 𝔳₀⁶ R⁻³ × bracket over a cover cell C (the cell
enclosure W-DEC's code already forms for L = 0, with lgam added), and let the fine thresholds b′_i = JF·128 equal steps
nest the 128 coarse ones (asserted). For a query point p in slab k with τ₂(p) ∈ (b′_(i−1), b′_i] and a face point q in a
cover cell C (τ₁(C) meets slab k, τ₂(q) ≤ τ₂(p) ≤ b′_i, so t2lo(C) ≤ b′_i), the face value is at most
g(C) e^(−L(τ₂(p) − τ₂(q))). Two cases:

1. t2hi(C) ≥ b′_(i−1): the factor is ≤ 1, so the value is ≤ g(C) ≤ TOP[k, i] := max of g over such cells.
2. t2hi(C) < b′_(i−1): τ₂(q) ≤ t2hi(C) and τ₂(p) ≥ ℓ := max(t2lo(p's query cell), b′_(i−1)), so
   e^(−L(τ₂(p) − τ₂(q))) ≤ e^(−L(b′_(i−1) − t2hi(C))) · e^(−L(ℓ − b′_(i−1))), and the value is at most
   DEEP[k, i] · e^(−L(ℓ − b′_(i−1))) with DEEP[k, i] := max over such cells of g(C) e^(L t2hi(C)) · e^(−L b′_(i−1)).

The code forms g e^(L t2hi) with the exponent rounded up (yup) and exp_up = exp·(1 + 2⁻⁴⁰), e^(−L b′_(i−1)) with the
exponent rounded down (ydn) and exp_up, each product with rup(·, 2); at the query, ℓ − b′_(i−1) and L(ℓ − b′_(i−1)) are
rounded down (one relative 2U and 10⁻³⁰⁰ each) before exp, and the factor is capped at 1 (wdproved.py `_ftLw`,
`_fam1_query`). numpy's exp is within 1 ulp, far inside 2⁻⁴⁰. For i′ beyond the first fine interval of a query cell,
ℓ = b′_(i′−1) and the factor is 1. So the face supremum over every p of a query cell is bounded by the maximum over its
fine pieces of max(TOP, DEEP·factor), times the query cell's own 𝔴₀⁶ and C_(E,0)², which is what `terms2` takes for C₁
(n = 1) and C₁^Γ (n = 7). Neither the zeroth-order steps nor 𝔲₀ change.

### 2.2 Lever (b): ζ₁ from the order-2 enclosures in use (switch ZETA1 = a file made by wdmkz2.py)

ζ₁ is a positive continuous function fixed before any constant is evaluated (the trilinear interpolant on the evaluator's
24 × 37 × 15 node grid), so by lem:tl5-hfxi-choices (10296–10318) any such ζ₁ is admissible; the proved code encloses its
range on each cell (wdzeta.py, R-W-DEC's rounding fix). W-DEC's ζ₁ (zeta1_ev_lJ.npz) takes the pointwise optimum of the
n = 7 bracket at each node from the evaluator's float letter-free parts. wdmkz2.py makes the same optimum from the proved
code's own first-order ingredients at the node (face_terms on the degenerate chart box), with 𝔷′ and 𝔯_♯ lowered to the
O2 enclosure of the source cell that contains the node, and with the leaf's 𝔰₁ and 𝔵𝔯₂₂: one file per leaf
(zeta1_o2_wpf.npz, zeta1_o2_rc7cr.npz, zeta1_o2_wpe.npz). Only 375 of the 12,150 nodes fall in an O2 source cell; the
other nodes take the table's 𝔷′ and 𝔯_♯. Against W-DEC's ζ₁ the new one is larger at most nodes (ratio quantiles 5 %,
25 %, 50 %, 75 %, 95 %: 0.84, 1.03, 1.09, 1.27, 2.75; FLOAT).

### 2.3 Lever (c): K_rec^r per cell is already in the code

W-DEC §7 item 3 describes PORT-B's K_rec^r as one number for D^κ. In the code it is not: `terms2` takes
`Kr = Q['Krecr'][0]` per query cell (wdproved.py 642), the closed form of lf3.item4 'opt' (lf3.py 148, eq. 8443–8444)
evaluated on that query cell's own jets by entry_pi2.EntryPi._krecr (235–246), and on the cover the face cells carry their
own K (I['K'], 1.424 to 1.705 over the 24,921 cells, in the ells of each face cell). Per query cell is finer than per cover
cell, so this lever has nothing left to give: its effect is 0.

### 2.4 Lever (d): what else lowers W

- **The row's own 𝔵^ψ and 𝔵^ψ_q (LEAF wpf_own, wpe_own, rc7cr_own, rw1_own).** WP-F's stub, and every leaf W-DEC ran, forms
  𝔵^ψ = 𝔵 R₂₂ and 𝔵^ψ_q = 𝔵 R₂₂Q with the list maxima of the XSC record (R₂₂ 0.0033022, R₂₂Q 0.0578205), which are maxima
  over θ and s_b. The text forms them with the row's own θ and s_b (PREFLIGHT item 3). The leaves `*_own` take, for θ 0.6875
  and s_b 3·10⁻⁴, the B0 record's p22 values (R₂₂ 0.0016917, R₂₂Q 0.0199038; equal in B0 and R1c2p), and for RC7cr's θ 0.75
  the RC7cr record's own R₂₂ at θ 0.75 (0.0021243) with R₂₂Q its maximum over the three θ rows (0.0284082, an upper value
  of the row's own, which the record does not keep per θ). `rw1_own` is the rule row of RC7cr's settings on WPE's depth-2
  rates (θ 0.75, 𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴); its p22 values equal RC7cr's (they do not depend on the rates), so its R₂₂, R₂₂Q
  are `rc7cr_own`'s. These are leaf scalars (FLOAT) like 𝔵 and 𝔰₁. They lower the
  first-order brackets (𝔵^ψ enters the ells) and the factor (1 − 𝔵^ψ_q)⁻¹.
- **A deeper query** (QTOL 0.0005, QMAX 30 for the final queries, against W-DEC's 0.002 and 14): the query's cells cover
  D^κ at every depth, so a deeper query is as proved as a shallow one.
- **(t, 𝔲₀).** R-W-DEC m1 asks for the zeroth-order choices to be re-optimised after each lever. They cannot lower W here,
  and this is proved, not measured. 𝔶₀^h = t μ⁻² and 𝔲₀ = ζ₀ 𝔲₀^C enter only cs/cs3 `cell_terms` (wdzeta.py docstring,
  pb/cs.py 140, cs3.py 53), that is C_S^f and C_S^h; 𝔲₁ = ζ₁ s_u ((k_dir^L + μk₂′)/(μk₂′))^(1/2) has no 𝔲₀ in it. C_S^h
  enters 𝔨_rec only as μ (𝔷₂^u + (1 − 𝔰₁)⁻¹ 𝔯_♯) C_S^h, and 𝔷₂^u ≤ 190.354, 𝔯_♯ ≤ 297.926 on every cell (the maxima of the
  lookup table pb/sup_s1_S_o2.npz, which O2 can only lower), so that part is at most 4.89·10⁻³ C_S^h. At a W cell where
  𝔨_rec leads, any change of (t, 𝔲₀) leaves W ≥ (1 − 4.89·10⁻³ C_S^h/𝔨_rec) times its old value; the share is given with
  each lowest W in §4 and §5 (at most 0.0038 of 𝔨_rec in every final, so at most 0.00166 decades, and that only if
  C_S^h fell to zero).

### 2.5 Rates on their own knots (switch `rates_grid` 'own' in wdrun2.py)

WPE-K's V0 and V0x sit on their own 47 × 70 knots, not on the evaluator's grid, and W-DEC's runner asserts the evaluator's
grid. The weight itself needs no grid: phi.py's PLRate is exact for any increasing knots, holds a rate constant before
its first knot and past its last, and Weight clips τ₁ at u*. With 'own' the runner checks instead that the first knots
are u = −10 and v = 1/2 (V0's first u knot is −10 + 1 ulp, so the check allows 10⁻¹²; before it the rate is held
constant, as WPE's evaluator does) and that the last knots are at or below u* and v* = 3.5. The default 'eval' keeps the
old assert, so every earlier run is unchanged. wdv0chk.py checks the weight against WPE's evaluator (§3).
