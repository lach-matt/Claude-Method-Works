# W-L2: the levers on the proved W, and the joint run at (1, D_A)

W-L2, 2026-12-11. Work in S/wl2 (S = the session scratchpad). The repository was read only and nothing was committed.
Every W is log₁₀ in the record's normalisation, rounded up at the sixth decimal. "PROVED" means PROVED in WPF's sense: an
outward-rounded enclosure over every cell of a cover of D^κ, with the FLOAT inputs named (§1, §7). Everything at nodes or
points, every record input to H, and every pin and margin is FLOAT and says so.

*R-W-L2's fixed copy (2026-12-12) of notes/reports/W-L2.md (md5 e4b58e56). Each change carries its finding's label
[R-W-L2 M1, m1, n1–n4] and is listed in S/reader/reviews/R-W-L2.md; the new floors of §5 come from R-W-L2's runs pf_wpf
and pf_rc7cr with S/rwl2/code_fix/wdrun2.py. Nothing else is changed.*

## Summary

1. **The levers.** (a), the first-order family with L per face, is the one that moves W: −0.1732 at WPF's leaf and
   −0.1738 at RC7cr's after refinement, measured alone on W-DEC's setting. (b), ζ₁ from the order-2 enclosures, raises W
   by 0.027 to 0.031 at both leaves and was dropped. (c) has nothing to give: K_rec^r is already formed per query cell.
   (d), the row's own 𝔵^ψ and 𝔵^ψ_q in place of the list maxima, gives −0.0089 and −0.0057 alone (first query) and
   −0.0111 and −0.0071 on (a); a deeper query and the query cells' own order-2 enclosures (`covq`) give −0.0094 more.
   On the same cover, query cells and first-order choices, no choice of (t, 𝔲₀) can lower any of these W by more than
   0.00166 decades, which is proved (§2.4). A re-run with re-optimised (t, 𝔲₀) would also refine, split and scan forms
   differently, which that bound does not cover; it was not run. [R-W-L2 m1]
2. **The lowest proved W** (evaluator's rates) is **11.402181 at WPF's leaf and 11.402907 at RC7cr's rule-row leaf**:
   −0.1892 and −0.1858 against W-DEC's lowest, +0.1051 and +0.1091 over the records. It sits 0.0003 above its own
   setting's point floor taken at the top cells of its own query (11.401882 and 11.402607) and 0.0737 above the node
   floor (both FLOAT as floors). At W, 𝔨_rec leads 𝔤₁C_S^h by 0.109 decades. [R-W-L2 M1]
3. **The same setting on the other rates** shifts W almost uniformly: WPE's depth-2 rates +0.1764, WPE-K's V0 −0.1085,
   V0x −0.0677. On all four rate sets the deep and `covq` W sit at one cell at the x = 1 edge of D^κ, and wherever the
   points were taken there the refinement setting's W meets its point floor to 0.0003–0.0007; `covq` goes 0.004 lower,
   and on the evaluator's rates its own point floor is 0.0003 below it. [R-W-L2 M1]
4. **The joint run** (R-WPH's H with each case's proved W, every other input the record's; FLOAT). Element (2,1)'s
   margin, without and with R-PHI-C's allowance:

   | | evaluator's rates | WPE's depth-2 rates | V0 | V0x |
   |---|---|---|---|---|
   | present pin's leaf (θ 0.6875, 𝔵 0.2) | 1.1638 / 0.8938 | 0.9938 / 0.7238 | 1.2738 / 1.0038 | 1.2338 / 0.9638 |
   | rule row (RC7cr's settings: θ 0.75; 𝔵 0.17, 0.2) | 0.6838 / 0.4138 | 0.4838 / 0.2138 | not run | not run |
   | WPE's depth-2 leaf (θ 0.6875, 𝔵 0.25) | 1.1338 / 0.8638 | 0.9538 / 0.6838 | 1.2038 / 0.9338 | 1.1638 / 0.8938 |

   The pins are in §6.2. The own split and the fifteen swept splits give the same pins in every case. On WPE's evaluator
   V0's and V0x's rule row is the present pin's leaf; RC7cr's evaluator cannot take V0 without a port (§6.4).
5. **The answer.** (1, D_A) is not certified at the rule row: the rates, the record's f, ϱ and leaf scalars, the
   letters, couplings and ϖ′, P-RES2's 2.187, B3 and the allowance are FLOAT. What is found is that with W proved,
   every margin computed at (1, D_A) is positive, the smallest 0.2138, at the rule row on WPE's depth-2 rates with the
   allowance (0.4138 on the evaluator's rates).
6. **Basis.** Every W includes the strip [u_N, u*]. The records' f and ϱ include it for RC7cr, RW1, the depth-2 rows,
   V0 and V0x, and omit it for the present pin and WPE's leaf on the evaluator's rates (XSC, B0); so V0 against
   WPE's depth-2 rates is like for like, and V0 against the evaluator's rates at the present pin is not (§6.5).
## 1. What was read, and how W was measured

Read: W-DEC.md (all), R-W-DEC.md (all), R-W-DEC's fixed wdproved.py (md5 2aa481d8) and wdself3.py, W-DEC's wdrun2.py,
wpfrun.py, pb/ (face.py, entry_pi.py, entry_pi2.py, entry_p0.py, lf3.py, portrun.py, cs.py, cs3.py), wdzeta.py; WPH.md
§§1.3–1.5 and 4.7 with R-WPH's fixed h.py (f9c4165b), conv.py (da36e584), validate.py, wnorm.py; WPE.md §§5.5–5.6 with
its evaluator copy levelM_wpe.py (910f5f3e) and run scripts; R-PREFLIGHT's levelM_pf7c.py and rc7cr.sh; chapter 87
(md5 134adfed): lem:tl5-hfj-forms (9151), lem:tl5-hfj-face (9189–9262), lem:tl5-hfxi-choices (10296–10318),
eq:tl5-hfr-krec (8686) and K_rec^r's closed form (8443–8444), and the leaf conditions. For the coordinator's addition:
WPE-K.md as adopted from R-WPE-K's fixed copy (md5 4c26b41f), §7, and R-WPE-K.md (d14e6553), m2; WPE-K's V0 and V0x
(phi_1A_V0.npz 21164782, phi_1A_V0x.npz a5b2eb64, copied to S/wl2/r with equal md5s) and its solo evaluator records
(…_V0.json 6efe0228, …_V0x.json 4db0b042).

Every W here is the proved code's W (WPF's EntryAleph over PORT-B's pb/, W-DEC's switches, R-W-DEC's fix), now with the
switches of §2: W = sup over D^κ of μ⁻² e^(φ/2) E with E = (1 − 𝔵^ψ_q)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁, 𝔨_rec), bounded over
query cells that cover D^κ, in the record's normalisation (log10). It is **PROVED in WPF's sense**: PORT-B's letter-free
parts and every choice are outward-rounded enclosures over each cell, every choice is admissible, and the cells cover
D^κ; the letters, couplings and ϖ′ (WPF's ChartStub, FLOAT), the rates (the evaluator's, WPE's depth-2 fit, or WPE-K's V0
and V0x: FLOAT), and the
leaf's 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q (record values, FLOAT) are inputs, so no W here is a bound on the text's W. Each W is printed
rounded up at the sixth decimal (at least 10⁻¹² decades above the computed value, which covers the float log10 and the
last rounding of the entry, below 10⁻¹⁵ decades; R-W-DEC M1's kind of gap sits there too: `1/rdn(1 − 𝔵^ψ_q, 1)` and the
product before `rup(·, 2)` can leave the entry up to about 2⁻⁵⁴ relative below the exact product, 2·10⁻¹⁷ decades).

A run is a sequence of stages on one admissible setting: the first query on the base cover (24,921 cells), five rounds
of cover refinement each followed by a query (REF 1–5), a deeper query (QTOL 0.0005, QMAX 30) and a last query with the
query cells' own order-2 enclosures (`covq`). Each stage is a proved bound for its own choices, so the least stage is the
run's W. The query settings of every stage up to REF are W-DEC's (QTOP 32, QLEV 3, QTOL 0.002, QMAX 14), so stages
compare one to one with W-DEC's runs z0cbR (WPF's leaf) and z0cbrc (RC7cr's leaf). Two floors are given beside each W,
both FLOAT as floors: the point floor (the same proved code at several hundred points of a query's top cells, for that
query's setting; a maximum over points is a lower bound on the supremum for these choices) and the node floor (at the
12,150 evaluator nodes inside D^κ). After REF the point floor was taken at REF 5's top cells, which in four of the ten
finals do not hold W's cell; §5 gives the floors at the deep and `covq` queries' own top cells. [R-W-L2 M1]

Jobs ran one at a time under the brief's rules (autogroup, oom_score_adj 800, nice 19, one thread, started only above
4,000 MB available, each under 100 minutes); peak memory was 1,057 MB.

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
`Kr = Q['Krecr'][0]` per query cell (wdproved.py 651 [R-W-L2 n2]), the closed form of lf3.item4 'opt' (lf3.py 148, eq.
8443–8444) evaluated on that query cell's own jets by entry_pi2.EntryPi._krecr (235–246), and on the cover the face
cells carry their own K (I['K'], 1.424 to 1.705 over the 24,921 cells, in the ells of each face cell). Per query cell is
finer than per cover cell, so this lever has nothing left to give: its effect is 0.

### 2.4 Lever (d): what else lowers W

- **The row's own 𝔵^ψ and 𝔵^ψ_q (LEAF wpf_own, wpe_own, rc7cr_own, rw1_own).** WP-F's stub, and every leaf W-DEC ran,
  forms 𝔵^ψ = 𝔵 R₂₂ and 𝔵^ψ_q = 𝔵 R₂₂Q with the list maxima of the XSC record (R₂₂ 0.0033022, R₂₂Q 0.0578205), which are
  maxima over θ and s_b. The text forms them with the row's own θ and s_b (PREFLIGHT item 3). The leaves `*_own` take,
  for θ 0.6875 and s_b 3·10⁻⁴, the B0 record's p22 values (R₂₂ 0.0016917, R₂₂Q 0.0199038; equal in B0 and R1c2p), and
  for RC7cr's θ 0.75 the RC7cr record's own R₂₂ at θ 0.75 (0.0021243) with R₂₂Q its maximum over the three θ rows
  (0.0284082, an upper value of the row's own, which the record does not keep per θ). `rw1_own` is the rule row of
  RC7cr's settings on WPE's depth-2 rates (θ 0.75, 𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴); its p22 values equal RC7cr's (they do not
  depend on the rates), so its R₂₂, R₂₂Q are `rc7cr_own`'s. These are leaf scalars (FLOAT) like 𝔵 and 𝔰₁. They lower the
  first-order brackets (𝔵^ψ enters the ells) and the factor (1 − 𝔵^ψ_q)⁻¹.
- **A deeper query** (QTOL 0.0005, QMAX 30 for the final queries, against W-DEC's 0.002 and 14): the query's cells cover
  D^κ at every depth, so a deeper query is as proved as a shallow one.
- **(t, 𝔲₀).** R-W-DEC m1 asks for the zeroth-order choices to be re-optimised after each lever. On a fixed cover, fixed
  query cells and fixed first-order choices they cannot lower W by more than the share below, and this is proved, not
  measured. 𝔶₀^h = t μ⁻² and 𝔲₀ = ζ₀ 𝔲₀^C enter only cs/cs3 `cell_terms` (wdzeta.py
  docstring, pb/cs.py 140, cs3.py 53), that is C_S^f and C_S^h; 𝔲₁ = ζ₁ s_u ((k_dir^L + μk₂′)/(μk₂′))^(1/2) has no 𝔲₀ in
  it. C_S^h enters 𝔨_rec only as μ (𝔷₂^u + (1 − 𝔰₁)⁻¹ 𝔯_♯) C_S^h, and 𝔷₂^u ≤ 190.354, 𝔯_♯ ≤ 297.926 on every cell (the
  maxima of the lookup table pb/sup_s1_S_o2.npz, which O2 can only lower), so that part is at most 4.89·10⁻³ C_S^h. At a
  W cell where 𝔨_rec leads, any change of (t, 𝔲₀) leaves W ≥ (1 − 4.89·10⁻³ C_S^h/𝔨_rec) times its old value; the share
  is given with each lowest W in §4 and §5 (at most 0.0038 of 𝔨_rec in every final, so at most 0.00166 decades, and that
  only if C_S^h fell to zero). [R-W-L2 m1] The bound does not cover a re-run with other (t, 𝔲₀): refine_ent's hot pieces
  (`_hot_fam1`, wdproved.py 302–309) and the query's splits are scored with the whole entry, zeroth-order terms included,
  and FCANDS 'used' takes SEL0's forms, which (t, 𝔲₀) select, into FAM1's scan. Such a re-run would refine, split and
  scan differently; it was not made, and its effect is not measured.

### 2.5 Rates on their own knots (switch `rates_grid` 'own' in wdrun2.py)

WPE-K's V0 and V0x sit on their own 47 × 70 knots, not on the evaluator's grid, and W-DEC's runner asserts the
evaluator's grid. The weight itself needs no grid: phi.py's PLRate is exact for any increasing knots, holds a rate
constant before its first knot and past its last, and Weight clips τ₁ at u*. With 'own' the runner checks instead that
the first knots are u = −10 and v = 1/2 (V0's first u knot is −10 + 1 ulp, so the check allows 10⁻¹²; before it the rate
is held constant, as WPE's evaluator does) and that the last knots are at or below u* and v* = 3.5. The default 'eval'
keeps the old assert, so every earlier run is unchanged. wdv0chk.py checks the weight against WPE's evaluator (§3).

## 3. Checks, each with a negative control

| check | what it asserts | result | negative control | CPU-s, peak |
|---|---|---|---|---|
| old setting (W_z0cb_chk) | W-DEC's z0cbR switches through the new code: first query and one refinement step equal R-W-DEC's fixed figures (11.61209320706091, 11.605435679711126) to the last bit | equal: first query 11.61209320706091 and refinement 1 11.605435679711126, both bit for bit, with the same level table, the same at-W row, 24,977 cover cells and 63/65 forms | — (an equality of binary64 numbers) | 177 CPU-s, 695 MB |
| ident (wdself4) | FAM1 'L' with LG1 '0' and JF 1 selects exactly SEL1 'own''s forms, its TOP table equals FT7L2, and every one of the eleven `terms2` outputs on 1,995 query cells is bit-identical to SEL1 'own''s | OK | JF 2 changes 6 cells and never raises one | 36, 517 MB |
| fam1 (wdself4) | on 159,304 (piece, cover cell) pairs of 60 query cells, the TOP/DEEP table value is never below the direct maximum of g(C) e^(−L(τ₂(p) − t2hi(C))) over the cells (with τ₂(p) at the piece's lower end), and `terms2`'s C₁, C₁^Γ are never below the direct maximum; DEEP sets the value on 22,927 pieces; every L bracket ≥ the L = 0 one | OK, 0 and 0 below | DEEP decayed to b′_i instead of b′_(i−1): 22,927 pieces below; cells decayed from t2lo instead of t2hi: 117,554; DEEP dropped: 22,927; `terms2` over-decayed: 8 | 42, 496 MB |
| zeta1 (wdself4; R-W-DEC m4) | on 300 cells × 6 points, PORT-B's u₁ times the interpolant at the point is ≤ the code's u₁^up (ζ_hi) and 1/u₁ ≤ u₁inv^up/ζ_lo | 0 / 1,800 violations each | ζ_lo and ζ_hi swapped: 1,682 and 1,759 | 25, 547 MB |
| covq (wdself4; R-W-DEC m4) | on 10 query cells × 4 points, 𝔨_rec and the entry at the point (with the point's own O2 𝔷₁^u, 𝔷₂^u, 𝔯_♯) are ≤ the cell's `covq` bound; the 𝔨_rec formula is wired to the O2 values | 0 violations | 𝔷's set to zero in the bound: 12 | 28, 547 MB |
| leaf (wdself4; R-W-DEC m4) | LEAF rc7cr: 𝔰₁, 𝔵^ψ, 𝔵^ψ_q are the leaf's; the n = 7 brackets by hand at the leaf equal the table's; b7 at rc7cr ≤ at wpf; 𝔨_rec at the leaf's 𝔰₁ by hand equals `terms2`'s | OK | WPF's brackets differ on all 24,921 cells; WPF's 𝔰₁ changes 711 cells | 26, 552 MB |
| leafown (wdself4) | LEAF wpf_own, wpe_own, rc7cr_own, rw1_own: the stub's R₂₂, R₂₂Q are the XSC list maxima (so the switch changes something); 𝔰₁, 𝔵^ψ, 𝔵^ψ_q are the leaf's; b7 by hand at the own 𝔵^ψ equals the table's and is ≤ b7 at the list 𝔵^ψ (and ≤ WPF's); the entry is the maximum of the four terms times the own (1 − 𝔵^ψ_q)⁻¹ to 10⁻¹²; for rc7cr_own and rw1_own, θ 0.75, 𝔰₁ (field 13), 𝔵 (field 22) and p22's R₂₂, R₂₂Q are read back from the RC7cr and RW1 records | OK at all four | b7 at the list 𝔵^ψ differs on 24,921 cells; the list factor misfits 660, 660, 661 and 662 of 662 cells | 88, 473 MB |
| rates (RW0) | RC7cr's evaluator (pf7c) forms the same rates as WPE's phi_1A_ev.npz | equal bit for bit at both pairs | — | 113, 1,057 MB |
| evaluator copies (EVX, EVXc) | levelM_wl2.py with WL2_XROWS reproduces B0 and R1c2p: rule rows and every other key of the record JSON identical | identical | — | 118 and 113, 1,056 MB |
| H (jointH on record rows) | R-WPH's h.py with each record's own W reproduces its pins: XSC (−20.47, −20.62), RC7cr (−20.95, −21.20), R1c2p (−20.78, −20.81), B0 (−20.47, −20.62); and W × 10^0.6314 at XSC gives R-WPH's (−21.09, −21.24) | reproduced | the W × 10^0.6314 row is the control (the pins move as R-WPH found) | 0.3 |
| rates independence (RW1) | RC7cr's evaluator with WPE's depth-2 φ file (RW1) against RC7cr: every key that does not depend on the rates (p22, kappa, krr, levels, u1n and the rest) is equal; only patt, rule, rule_th and pfront differ | equal | the differing keys are the control (the φ file reached the evaluator) | 387, 1,057 MB |
| V0 records (EVV0, EVV0x) | WPE's evaluator copy with WL2_XROWS and WPE_PHI V0 / V0x (tau mode) reproduces WPE-K's solo records (6efe0228, 4db0b042) | all 29 keys of each identical; rule_thx is the one key added | — | 103 and 102, 1,056 MB |
| own-knot weight (wdv0chk) | W's exact φ (phi.py, Fractions, strip to u* included) against WPE's evaluator's φ (levelM_wpe.wpe_phi, tau mode, copied verbatim) at the 888 evaluator nodes and 480 points between them (1,368), for V0 and V0x | max relative difference 5.7·10⁻¹⁶ (V0), 5.5·10⁻¹⁶ (V0x); the outward bracket holds at every point | V0 resampled onto the evaluator's 24 × 37 grid: φ differs by up to 0.135; strip dropped (clip at u_N): 118 points fall short, by up to 0.171; the other pair's rates: 0.233 | 0.3, 35 MB |
| repeat (W_ad_wpf_V0, W_ad_wpe_V0) | the V0 finals rerun with `covq` repeat the earlier runs without it: first query, the five REF stages and the deep query equal bit for bit | equal | — | in the V0 runs' cost |
| H on record rows (H_rec2) | the same H with each record row's own W: WB0x's 𝔵 = 0.25 row, WR1x's 𝔵 = 0.2 row and WB0x's 𝔵 = 0.2 row give the pins their ϱ implies, (−20.59, −20.62), (−20.67, −20.82), (−20.47, −20.62) | reproduced (F1 lowers 𝔰₁ on one row at the own split, fifteen when swept, on WB0x 𝔵 = 0.25) | — | 0.2 |

## 4. Each lever's effect on W, at both leaves

Every figure in this section is log10 W, PROVED in WPF's sense (§1; FLOAT inputs: the letters, couplings and ϖ′, the
evaluator's rates, the leaf's 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q), rounded up at the sixth decimal. Differences are of the unrounded
values. "First" is the first query on the base cover (24,921 cells), "REF 5" the query after five rounds of cover
refinement; both use W-DEC's query settings (QTOP 32, QLEV 3, QTOL 0.002, QMAX 14), so they compare one to one with
W-DEC's z0cbR (WPF's leaf: 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴, θ 0.6875) and z0cbrc (RC7cr's rule row: 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵,
θ 0.75). W-DEC's refinement stalls after REF 4; its REF figure is the stalled one.

### 4.1 One lever at a time, on W-DEC's setting

| lever alone | WPF's leaf: first | REF 5 | RC7cr's leaf: first | REF 5 |
|---|---|---|---|---|
| none (W-DEC's z0cbR, z0cbrc) | 11.612094 | 11.595850 | 11.609443 | 11.593190 |
| (a) first-order family, L per face (FAM1 L, L ∈ {0, ¼, ½, 1, 2, 4, 8, 16}, JF 4) | 11.446918 (−0.165176) | 11.422680 (−0.173170) | 11.443513 (−0.165930) | 11.419385 (−0.173805) |
| (b) ζ₁ from the order-2 enclosures | 11.642874 (+0.030780) | 11.623151 (+0.027300) | 11.639824 (+0.030381) | 11.621035 (+0.027845) |
| (c) K_rec^r per cover cell | 0 (already per query cell, §2.3) | 0 | 0 | 0 |
| (d) the row's own 𝔵^ψ, 𝔵^ψ_q (LEAF wpf_own, rc7cr_own; first query only) | 11.603154 (−0.008940) | not run | 11.603765 (−0.005679) | not run |

(a) is the lever that moves W: 0.17 decades at both leaves, all of it in 𝔨_rec and C₁ (at W, 𝔨_rec falls from 0.00264
to 0.00189 at the first query). The chosen L is 0 on 36 % of the fine pieces and 16 on 0.7 %; its shares are in NOTES.

(b) raises W at both leaves by 0.03 decades at the first query and 0.028 after refinement. The new ζ₁ is the pointwise
optimum of the n = 7 bracket with the O2 enclosures put in, but only 375 of the 12,150 nodes lie in an O2 source cell,
and on the O2 cells it is further from the cell optimum than W-DEC's ζ₁: a FLOAT diagnostic (wdzcell.py) puts the
uniform scale c* = (B/A)^(1/2) that would minimise A c + B/c + C on each cover cell at a median 0.926 (n = 7 bracket) and
0.838 (n = 1) for W-DEC's ζ₁ and 0.867 and 0.778 for the new one. Against no ζ₁ at all (W-DEC's z0cbn1, REF 11.629776)
the new one still gains 0.0066. So (b) as specified is not a lever here, and the cumulative path keeps W-DEC's ζ₁.

(c) has nothing to give (§2.3).

(d) alone lowers W by 0.008940 at WPF's leaf and 0.005679 at RC7cr's at the first query (74 and 73 CPU-s). Of that, the
factor (1 − 𝔵^ψ_q)⁻¹ gives 0.003319 and 0.002188 (𝔵^ψ_q from 0.011564 to 0.003981, and from 0.009829 to 0.004829); the
rest comes through 𝔵^ψ in the first-order brackets.
(d) on (a): the row's own R₂₂, R₂₂Q lower W by 0.011144 (first) and 0.011127 (REF 5) at WPF's leaf, where the list
maxima overstate the row's R₂₂ by a factor 1.95 and R₂₂Q by 2.91, and by 0.007013 and 0.007108 at RC7cr's, where R₂₂ is
overstated by 1.55 and R₂₂Q by 2.04 (the record keeps R₂₂Q at θ 0.75 only as the maximum over its three θ).

### 4.2 Cumulatively

| step | WPF's leaf | RC7cr's leaf |
|---|---|---|
| W-DEC's lowest (its `covq` query on the refined cover) | 11.591371 | 11.588717 |
| (a), REF 5 | 11.422680 | 11.419385 |
| + (b) (rejected: it raises W) | 11.455245 (+0.032565 on (a)) | not run (one-at-a-time effect as at WPF's leaf) |
| + (c) | no change | no change |
| + (d), REF 5 | 11.411553 | 11.412277 |
| + the deep query (QTOL 0.0005, QMAX 30: 21 levels, 4,600 cells) | 11.406815 | 11.407538 |
| + `covq` at the deep setting (4,554 cells) | **11.402181** | **11.402907** |
| total against W-DEC's lowest | **−0.189190** | **−0.185810** |
| over the record's own W (11.297089, 11.293769; FLOAT) | +0.105092 | +0.109138 |

(t, 𝔲₀) were not re-optimised after any lever because §2.4 proves that on the same cover, query cells and first-order
choices it cannot pay: at both lowest W the lead is 𝔨_rec
(0.0016435 and 0.0016449 in the record's normalisation) over 𝔤₁C_S^h (0.0012789), and the C_S^h part of 𝔨_rec is at most
4.89·10⁻³ C_S^h ≤ 4.89·10⁻³ 𝔤₁C_S^h (𝔤₁ = 1.02), a share of 0.0038 of 𝔨_rec. So on those cells and choices no choice of
(t, 𝔲₀) can lower either W by more than 0.00166 decades; a re-run that refines again is not covered (§2.4; R-W-L2 m1).

### 4.3 The final setting on each rate set

The joint run needs W at each case's leaf on each rate set. Each run below is the final setting of §4.2 ((a) and (d),
W-DEC's ζ₁, five rounds of refinement, the deep query, then `covq` at the deep setting) at one leaf on one rate set; the
selection files are those of the evaluator-rate run at the same leaf (the selections do not use φ). The rates enter W
only through the weight e^(φ/2), so at a given leaf the entry at W is the same on every rate set (𝔨_rec 0.0016435 at the
present pin's leaf, 0.0016526 at WPE's leaf, 0.0016515 at RW1's) and the rate sets shift W almost uniformly.

| rates | leaf (θ, 𝔵, 𝔰₁) | first | REF 5 | deep | `covq` = lowest W | CPU-s |
|---|---|---|---|---|---|---|
| evaluator's | present pin, `wpf_own` (0.6875, 0.2, 1.16365·10⁻⁴) | 11.435775 | 11.411553 | 11.406815 | **11.402181** | 843 |
| evaluator's | RC7cr's rule row, `rc7cr_own` (0.75, 0.17, 9.6907·10⁻⁵) | 11.436499 | 11.412277 | 11.407538 | **11.402907** | 834 |
| evaluator's | WPE's leaf, `wpe_own` (0.6875, 0.25, 1.45452·10⁻⁴) | 11.438617 | 11.414405 | 11.409636 | **11.405019** | 843 |
| WPE's depth-2 (c2p) | present pin, `wpf_own` | 11.609363 | 11.583425 | 11.583228 | **11.578594** | 685 |
| WPE's depth-2 (c2p) | RW1's rule row, `rw1_own` (0.75, 0.2, 1.14006·10⁻⁴) | 11.612164 | 11.586267 | 11.586071 | **11.581451** | 746 |
| WPE's depth-2 (c2p) | WPE's leaf, `wpe_own` | 11.612149 | 11.586246 | 11.586049 | **11.581431** | 634 |
| WPE-K's V0 | present pin = V0's rule row, `wpf_own` | 11.325150 | 11.299235 | 11.298314 | **11.293680** | 636 |
| WPE-K's V0 | WPE's leaf, `wpe_own` | 11.327941 | 11.302057 | 11.301135 | **11.296518** | 633 |
| WPE-K's V0x | present pin = V0x's rule row, `wpf_own` | 11.365688 | 11.339351 | 11.339076 | **11.334442** | 627 |
| WPE-K's V0x | WPE's leaf, `wpe_own` | 11.368457 | 11.342206 | 11.341897 | **11.337279** | 609 |

Against the evaluator's rates at the same leaf, WPE's depth-2 rates raise the lowest W by 0.1764 (present pin) and 0.1764
(WPE's leaf), V0 lowers it by 0.1085 and 0.1085, and V0x by 0.0677 and 0.0677. The leaf moves W by at most 0.0029 on any
rate set. In every final the (t, 𝔲₀) share bound of §2.4 is at most 0.0038 of 𝔨_rec (at most 0.00166 decades), and
𝔤₁C_S^h sits 0.109 to 0.111 decades below 𝔨_rec at W [R-W-L2 n4].

## 5. What remains above the floors

| | WPF's leaf | RC7cr's leaf |
|---|---|---|
| lowest W (PROVED, FLOAT inputs named) | 11.402181 | 11.402907 |
| point floor of the `covq` setting at the `covq` query's own top cells (425 points inside D^κ; FLOAT as a floor; R-W-L2) | 11.401882 (W − 0.000298) | 11.402607 (W − 0.000298) |
| deep query (the refinement setting) | 11.406815 | 11.407538 |
| point floor of the refinement setting at the deep query's own top cells (425 points; FLOAT as a floor; R-W-L2) | 11.406521 (deep − 0.000293) | 11.407244 (deep − 0.000293) |
| point floor after REF (950 points of REF 5's top cells, which do not hold W's cell; FLOAT as a floor) | 11.358767 | 11.359495 |
| node floor after REF (the 12,150 evaluator nodes inside D^κ; FLOAT as a floor) | 11.328491 (W − 0.073690) | 11.329172 (W − 0.073734) |
| W-DEC's node floor (its setting) | 11.538899 | 11.536153 |

(a) and (d) lower the node floor itself (by 0.210 and 0.207 decades), so the lowest W now sits 0.137 and 0.133 decades
below W-DEC's node floors and 0.0737 above its own. In all ten finals the deep and `covq` W sit at one cell at the x = 1
edge of D^κ (t −0.03627 to −0.03603, s 0.94287 to 0.94336, x 0.99951 to 1), between nodes. The floors after REF were
taken at REF 5's top eight cells, and on the evaluator's rates (all three leaves) those are interior cells (t −0.0539 to
−0.0234; best point t −0.049, s 0.903, x 0.653) that do not hold W's cell. The 0.0434 between W and those floors is
therefore not the query's cell part; an earlier version of this section said it was. Taken at the queries' own top cells
(wdrun2.py with R-W-L2's switches points_deep and points_covq), the best point is at the edge (t −0.036197, s 0.942920,
x 0.999951), and each setting's W is at its floor: at both leaves the refinement setting's floor is 0.000293 below the
deep W and the `covq` setting's floor (each point its own order-2 enclosure) 0.000298 below the lowest W (the new floors
are rounded down at the sixth decimal). Of W's 0.0737 above the node floor, 0.0734 lies between the nodes and the best
point at the edge (the maximum between the nodes, FLOAT) and 0.0003 is the query's cell part. At the lowest W the
zeroth-order term 𝔤₁C_S^h is 0.109 decades below 𝔨_rec, so first-order levers alone can lower W by at most 0.109 decades
at that cell before the zeroth order leads. [R-W-L2 M1]

The other rate sets show the same, which the earlier version set against the evaluator's rates as a contrast. With WPE's
depth-2 rates, V0 and V0x, REF 5's top cells hold the edge cell in six of the seven runs (t −0.036, s 0.943, x 0.9996 to
0.9998), and there the refinement setting's point floor is within 0.0003 to 0.0007 of that setting's W at the deep
query. `covq` (each query cell's own order-2 enclosure) is a different setting, and its W falls 0.0040 to 0.0043 below
that point floor, as at the evaluator's rates (0.0043 at WPF's leaf, against the floor at the deep query's top cells).
The exception is V0x at WPE's leaf, whose REF 5 top cells also miss the edge (best point at x 0.952), so that floor is
0.0054 below the deep stage. The node floor is at the same node in every case.

| rates, leaf | lowest W (`covq`) | deep query | point floor after REF | REF 5's top cells hold W's cell | node floor after REF |
|---|---|---|---|---|---|
| evaluator's, WPE's leaf | 11.405019 | 11.409636 | 11.361634 | no | 11.331094 |
| WPE's depth-2, present pin | 11.578594 | 11.583228 | 11.582574 | yes | 11.469160 |
| WPE's depth-2, RW1's rule row | 11.581451 | 11.586071 | 11.585416 | yes | 11.471800 |
| WPE's depth-2, WPE's leaf | 11.581431 | 11.586049 | 11.585395 | yes | 11.471764 |
| V0, present pin | 11.293680 | 11.298314 | 11.298012 | yes | 11.192397 |
| V0, WPE's leaf | 11.296518 | 11.301135 | 11.300834 | yes | 11.195001 |
| V0x, present pin | 11.334442 | 11.339076 | 11.338449 | yes | 11.230525 |
| V0x, WPE's leaf | 11.337279 | 11.341897 | 11.336473 | no | 11.233129 |

## 6. The joint run at (1, D_A)

### 6.1 How it was run

`h/jointH.py` runs R-WPH's fixed H (h.py f9c4165b and conv.py da36e584, copied unchanged) on one record row at a time,
as wnorm.py's variant (c) does: the row at its own split, then again with the evaluator's fifteen splits swept; the
printed pins as provisional pins where the case has them; A1 at the targets; and F1, R-WPH's 𝔰₁ lowering, where a row
needs it. The row's W is replaced by a proved W from §4.3 (log10 in the record's normalisation, rounded up at the sixth
decimal; a larger W can only lower the pins, so rounding W up is safe). Every other input is the record's own and is
FLOAT. Element (2,1)'s margin is pin_ρ_t − 2.187 − log10(1.2·10⁻²⁴) = pin_ρ_t + 21.733819 (PREFLIGHT 525–534: P-RES2's
factor 10^2.187 and the expected B3 = 1.2·10⁻²⁴, both FLOAT); R-PHI-C's allowance takes 0.27 more. Margins are printed
rounded down at the fourth decimal.

Each case pairs a W with the record row whose leaf it was computed at (θ, 𝔵, 𝔰₁ and the row's own R₂₂, R₂₂Q), with the
same rates on both sides:

- **evaluator's rates**: the present pin, XSC's rule row (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴), and the same row of the B0
  run made here with WL2_XROWS (WB0x, identical to B0); the rule row, RC7cr's (θ 0.75, 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵); WPE's
  depth-2 leaf, the best 𝔵 = 0.25 row of WB0x (θ 0.6875, 𝔰₁ 1.45452·10⁻⁴);
- **WPE's depth-2 rates** (phi_1A_c2p.npz): the present pin's leaf, the 𝔵 = 0.2 row of WR1x (R1c2p's settings with
  WL2_XROWS, identical to R1c2p); the rule row, RW1 (RC7cr's settings with WPE_PHI; its rule picks θ 0.75 again but at
  𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴, so W was computed at that leaf, `rw1_own`); WPE's depth-2 leaf, R1c2p's own rule row (𝔵 0.25);
- **WPE-K's V0 and V0x** (the coordinator's addition): WPE's evaluator with WL2_XROWS (WV0, WV0x, every key of WPE-K's
  records reproduced exactly). V0's rule row there is the present pin's leaf (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴), and the
  𝔵 = 0.25 row is WPE's depth-2 leaf (𝔰₁ 1.45452·10⁻⁴). RC7cr's evaluator could not take V0 (§6.4).

**The strip [u_N, u*] = [−2.0228, −2].** Every W in this report includes it, whatever the rates: the proved code's D^κ
reaches u*, and its weight (phi.py) continues each rate constantly past its last knot. That is a choice of rates, not
something the text's φ does: lem:tl5-hf-identity takes Φ_o ∈ C¹[−10, u*], and whether the continued rate is admissible
on the strip (def:tl5-hf-rates) is part of the rates' FLOAT status. [R-W-L2 n1] The records' f and ϱ do not all include
it:
- WPE's evaluator (and COMB27's, which made XSC) on the evaluator's own rates stops at the last u node: XSC, B0 and WB0x
  omit the strip (R-WPE m3).
- WPE's evaluator with a φ file reads Φ_o at τ₁ clamped to u* (WPE_PHIMODE tau): WR1x, R1c2p, WV0 and WV0x include it
  (R-WPE-K m2).
- RC7cr's evaluator (pf7c) runs with PF_TAU strip and tauw, which carry the face integrals S_F and S_M^u on to u* with
  the τ-form of φ (levelM_pf7c 370–396): RC7cr and RW1 include it, on either rates.

So the present pin and WPE's leaf on the evaluator's rates are on B0's basis (no strip in f, ϱ); every other case is on
the strip-included basis; and W is strip-included in every case. R-WPE-K puts the strip at about 0.035 decades of f and
ϱ at (1, D_A) (estimated).

### 6.2 Pins and margins

All FLOAT (H's inputs other than W are the record's). "W" is the case's lowest proved W (`covq` stage, §4.3), "over
record" is W less the row's own record W, "binding" is what sets the pins (s_* or the closing ε), and the margin is
element (2,1)'s, then with R-PHI-C's allowance. The last column repeats the case with the record's own W. The pins and
margins at the own split and with the fifteen splits swept are identical in every case, so one is shown.

**The present pin's leaf** (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (XSC, rule row) | 11.402181 | +0.1051 | (−20.57, −20.72), s_* | 1.1638 | 0.8938 | (−20.47, −20.62); 1.2638, 0.9938 | no strip |
| evaluator's (WB0x, 𝔵 0.2 row = B0's rule row) | 11.402181 | +0.1232 | (−20.57, −20.72), s_* | 1.1638 | 0.8938 | (−20.47, −20.62); 1.2638, 0.9938 | no strip |
| WPE's depth-2 (WR1x, 𝔵 0.2 row) | 11.578594 | +0.0736 | (−20.74, −20.89), s_* | 0.9938 | 0.7238 | (−20.67, −20.82); 1.0638, 0.7938 | strip |
| V0 (WV0, rule row) | 11.293680 | +0.0734 | (−20.46, −20.61), s_* | **1.2738** | **1.0038** | (−20.41, −20.56); 1.3238, 1.0538 | strip |
| V0x (WV0x, rule row) | 11.334442 | +0.0736 | (−20.50, −20.65), s_* | **1.2338** | **0.9638** | (−20.44, −20.59); 1.2938, 1.0238 | strip |

**The rule row** (RC7cr's evaluator and settings):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (RC7cr, θ 0.75, 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵) | 11.402907 | +0.1091 | (−21.05, −21.31), s_* | **0.6838** | **0.4138** | (−20.95, −21.20); 0.7838, 0.5138 | strip |
| WPE's depth-2 (RW1, θ 0.75, 𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴) | 11.581451 | +0.1108 | (−21.25, −21.41), s_* | **0.4838** | **0.2138** | (−21.17, −21.34); 0.5638, 0.2938 | strip |
| V0, V0x | not run: RC7cr's evaluator cannot take them without a port (§6.4); on WPE's evaluator their rule row is the present pin's leaf above | | | | | | |

**WPE's depth-2 leaf** (θ 0.6875, 𝔵 0.25, 𝔰₁ 1.45452·10⁻⁴):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (WB0x, 𝔵 0.25 row) | 11.405019 | +0.1231 | (−20.60, −20.62), s_* | 1.1338 | 0.8638 | (−20.59, −20.62); 1.1438, 0.8738 | no strip |
| WPE's depth-2 (R1c2p, rule row) | 11.581431 | +0.0736 | (−20.78, −20.81), closing | 0.9538 | 0.6838 | the same | strip |
| V0 (WV0, 𝔵 0.25 row) | 11.296518 | +0.0734 | (−20.53, −20.56), closing | 1.2038 | 0.9338 | the same | strip |
| V0x (WV0x, 𝔵 0.25 row) | 11.337279 | +0.0736 | (−20.57, −20.60), closing | 1.1638 | 0.8938 | the same | strip |

### 6.3 What the table shows

- Every row is admissible and A1 holds at the targets in every case. F1 (R-WPH's 𝔰₁ lowering) acts on the 𝔵 = 0.25
  rows only, one row at the own split and fifteen when swept; no other row needs it.
- The proved W lowers the pins by 0.01 to 0.10 where s_* binds. Where the closing ε binds (WPE's leaf on the depth-2
  rates, V0 and V0x), W at this size does not reach the pins at all.
- At the deep stage's W (0.0046 higher than `covq`'s) the pins fall by at most 0.01: both pins at the present pin on
  the depth-2 rates and ρ_t at RC7cr's row (their margins fall by 0.01), f alone at RW1's row and at WPE's leaf on the
  evaluator's rates. Those rows are in h/out_final.json.
- Against W-DEC (lowest W 11.591370, evaluator's rates): the present pin's margin rises from 0.97 (0.70) to 1.1638
  (0.8938) and RC7cr's from 0.49 (0.22) to 0.6838 (0.4138).
- V0 and V0x lie above the evaluator's rates and WPE's depth-2 rates at both leaves where they were run. At the present
  pin V0 gains +0.11 in ρ_t over the evaluator's rates and +0.28 over WPE's depth-2 rates; V0x +0.07 and +0.24.
- The rule row costs 0.48 (evaluator's rates) and 0.51 (WPE's depth-2 rates) of margin against the present pin. If it
  cost the same under V0, V0's rule-row margin would be 0.76 to 0.79 (0.49 to 0.52 with the allowance). That is an
  extrapolation from two rate sets, FLOAT, and not a run (What is left, item 2).

### 6.4 RC7cr's evaluator and V0

RC7cr's evaluator (R-PREFLIGHT's levelM_pf7c, copied here as ev7/levelM_pf7w.py with W-L2's rates hook wl2_rates)
asserts that a rates file sits on its own node grid, and forms φ by trapezoids on those nodes, with its strip and τ forms
built on the node arrays. V0's 47 × 70
knots are not that grid. Resampling V0 onto it would change φ by up to 0.135 (the first control of the own-knot check in
§3), so it would no longer be V0; running V0 through pf7c needs a port of its φ to arbitrary knots, which was not done.
V0 and V0x therefore went through WPE's evaluator, as WPE-K ran them. That evaluator's case line fixes θ = 0.6875 at
(1, D_A), so its rule row under V0 and V0x is the present pin's leaf (𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴). RC7cr's settings sweep θ
over {0.625, 0.6875, 0.75} and the split over {0.99, 0.9, 0.8}; on the evaluator's rates and on WPE's depth-2 rates
their rule picks θ 0.75 (at 𝔵 0.17 and 0.2). Which row they pick under V0 is not known, and RC7cr's rule row under V0 and
V0x is left (What is left, item 2).

### 6.5 Which basis the V0 figures use

The coordinator asked which basis the figures use (R-WPE-K m2). Every W in this report includes the strip [u_N, u*]
(§6.1). The V0 and V0x records were made as WPE-K made them (WPE_PHIMODE tau, Φ_o read at τ₁ clamped to u*), so their f
and ϱ include the strip too: every V0 and V0x figure here is on the strip-included basis throughout. Like for like:

- V0 and V0x against WPE's depth-2 rates (R1c2p, WR1x) and against RC7cr and RW1: the same basis.
- V0 and V0x against the evaluator's rates at the present pin and at WPE's leaf (XSC, B0, WB0x): not the same basis.
  There f and ϱ omit the strip, which R-WPE-K estimates at about 0.035 decades. V0's +0.11 in ρ_t over the evaluator's
  rates at the present pin would then be nearer +0.14 like for like (an estimate, FLOAT).

## 7. What is still FLOAT

- **In W:** the letters, couplings and ϖ′ (WPF's ChartStub); the rates in every case (the evaluator's, WPE's depth-2
  fit, WPE-K's V0 and V0x, which their reader has confirmed but which are still fitted floats); the leaf scalars 𝔰₁, 𝔵
  and the row's R₂₂, R₂₂Q (record values; 𝔵^ψ = 𝔵 R₂₂ and 𝔵^ψ_q = 𝔵 R₂₂Q follow from them; at RC7cr's and RW1's rows R₂₂Q
  is the maximum over the record's three θ, an upper value of the row's own).
- **Beside W:** the point and node floors, as floors.
- **In H:** every record input other than W (f, ϱ, the split, θ, the ε's, K₃, C_ρε and the rest of the row); the
  targets; the pins and margins, which H labels FLOAT.
- **In the margin:** P-RES2's factor 10^2.187, the expected B3 = 1.2·10⁻²⁴ and R-PHI-C's allowance 0.27.
- **Estimates in this report, labelled where they occur:** the strip's 0.035 (R-WPE-K's), the like-for-like +0.14 of
  §6.5, and the extrapolated rule-row margin under V0 of §6.3.

## 8. Costs

42 jobs, one at a time, **11,134 CPU-s** in all, peak 1,057 MB (VmHWM; the final W runs 878 to 881 MB). Disk: 26 MB.

| item | CPU-s |
|---|---|
| selftests and checks (§3) | 895 |
| levers one at a time, and on (a) (§4.1) | 1,979 |
| finals on the evaluator's rates, three leaves | 2,522 |
| finals on WPE's depth-2 rates, three leaves, and the RW1 record | 2,457 |
| V0 and V0x: the two records (210), four finals with `covq` (2,508), two earlier finals without `covq` whose stages the later ones repeat bit for bit (561), two failed starts (2) [R-W-L2 n3] | 3,280 |
| H on every case | 2 |

The coordinator's addition (V0, V0x) took 3,280 CPU-s against the 220 to 440 estimated for the records and H alone: the
proved W at each leaf on each rate set is a separate run of about 620 CPU-s with `covq`.

## What is left

1. **(2, D_A)** was not started.
2. **RC7cr's rule row under V0 and V0x.** RC7cr's evaluator needs a port of its φ to arbitrary knots (its strip and τ
   forms are built on its node arrays, §6.4); then RC7cr's settings on V0 and V0x (about 390 CPU-s each), W at the new
   rule row's leaf if it moves (about 630 CPU-s each with `covq`), and H. Until then the rule row's margin under V0 is
   known only as the extrapolation of §6.3.
3. **Certification needs the FLOAT inputs of §7 proved or enclosed**: above all the rates, the record's f and ϱ, and
   the letters, couplings and ϖ′. W itself is now proved in WPF's sense, on FLOAT inputs of its own (§7).
4. **What is left of W.** On every rate set the deep and `covq` W sit at one cell at the x = 1 edge of D^κ, and where
   the point floor was taken there each setting's W is at it to a few 10⁻⁴ decades (the refinement setting 0.0003 to
   0.0007, `covq` 0.0003 on the evaluator's rates; §5, R-W-L2 M1): a deeper query has nothing left to give. At every W
   cell 𝔨_rec leads 𝔤₁C_S^h by 0.109 to 0.111 decades [R-W-L2 n4], so first-order levers alone can give at most that
   much at that cell before the zeroth order leads. A ζ₁ built per cover cell from the uniform-scale optimum
   (wdzcell.py's diagnostic) was not built, and its gain is not measured. L above 16 is unlikely to matter (L = 16 is
   chosen on 0.7 % of the fine pieces); a finer JF than 4 was not tried.
5. On every rate set, the evaluator's included, the maximum sits at the x = 1 edge of D^κ, between nodes, and each
   setting's point floor leaves almost nothing to gain there (§5); a lower W needs a better setting, as `covq` is, or
   other choices. [R-W-L2 M1]

## Files

All under S/wl2 (S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad).

| file | what it is | md5 |
|---|---|---|
| code/wdproved.py | R-W-DEC's fixed proved code (2aa481d8) with the switches FAM1, LG1, JF, FCANDS, REFSEL, SELFILE, LEAF (wpf_own, wpe_own, rc7cr_own, rw1_own) | 2d0d9f3e7982597d787f7cb2126f72d7 |
| code/wdrun2.py | W-DEC's runner with deep and `covq` finals, nodes after REF, partial records, per-variant rates and `rates_grid` | c284c4a4c45bc07535acb0d444dcfdc7 |
| code/wdself4.py | the selftests of §3 (ident, fam1, zeta1, covq, leaf, leafown) with their negative controls | 03a67c520cdc9930372ea6f4829dddbd |
| code/wdv0chk.py | the own-knot weight check against WPE's evaluator, with three controls | 7804f32a84d7c76120a97f67ce9eaaac |
| code/wdmkz2.py, code/wdzcell.py | lever (b)'s ζ₁ files; the cell-scale diagnostic (FLOAT) | 234a8b144b0c7c61455995ff321fbc4d, 417e2121cb5d9447b60e2cb16009da41 |
| code/phi.py | the exact weight (unchanged copy) | 82d0cd910565efdbca802075e59a26c4 |
| h/h.py, h/conv.py | R-WPH's fixed H, copied unchanged | f9c4165bcd35a7f2730c3408ed102fca, da36e5840f844bd0e7448794696b1338 |
| h/jointH.py, h/mkspec.py | the joint run, and its case list from the W records | b7a91fa0c512db67b928602b4730798b, 9604241e407ed2faee3c31cd30c1251c |
| h/spec_final.json, h/out_final.json | the joint run's spec and output (33 rows: proved W, deep-stage W and record W for each of 11 cases) | a4874eb25c91728a99bcbcdad9ba4a09, e2ea9b0e9b5f2e3dcd91e42a82e29455 |
| scripts/finals.py, scripts/tabH.py | tables of the W runs and of the joint run | 9c0a2fd49bf6a764834f82aabe4f7dbc, f3581892d38c04a86bb2d5644808b300 |
| ev/levelM_wl2.py, ev/run1.sh | WPE's evaluator (910f5f3e) with WL2_XROWS, and its run script | 65dec3dab17c7690d630c221ac1f0f16, 61225dc7a1db513592197d9f96162ecf |
| ev7/levelM_pf7w.py, ev7/rc7w.sh | R-PREFLIGHT's pf7c with the rates hook, and its run script | 73c5f7ef1c1d726ead59115f5a10bf46, 1fbbca9c583286cdcd7df9bd1711d0b7 |
| ev/levelV_s1_4_-2.0_vq_dDK_WB0x.json | B0's settings with WL2_XROWS (evaluator's rates) | c9a741a67d0e26d37877aa3ab42ed54d |
| ev/levelV_s1_4_-2.0_vq_dDK_WR1x.json | R1c2p's settings with WL2_XROWS (WPE's depth-2 rates) | 72275e9c271a5e186b7450a2de3feb43 |
| ev/levelV_s1_4_-2.0_vq_dDK_WV0.json, …_WV0x.json | WPE-K's V0 and V0x through WPE's evaluator with WL2_XROWS | 08d9f4d46d6846ed46d7b2a1e8662098, 8e40834603893c052e9c420edeb45a96 |
| ev7/levelV_s1_4_-2.0_vq_dDK_RW1.json | RC7cr's settings with WPE's depth-2 rates | f3af1ae02cc7c9f27ef8f09d4fdc8239 |
| r/phi_1A_V0.npz, r/phi_1A_V0x.npz | copies of WPE-K's V0 and V0x | 21164782b4032b7b69ef2e6e3308f1b1, a5b2eb642be868eb957181d5791ec921 |
| code/out/wdv_ad_wpf.json, …_ad_rc7cr, …_ad_wpe | the finals on the evaluator's rates | 3a4c8acb2409bf0ddb858b6d40f72c50, f8efd3b99a46885cd3b5badd89d6f39e, 8127a675861062c8e013b83acd8b2899 |
| code/out/wdv_ad_wpf_c2p.json, …_ad_rw1_c2p, …_ad_wpe_c2p | the finals on WPE's depth-2 rates | 9b6be93c9a10ddff103c20dfa3815bf3, cf46d9ddc1ccb3b7bf35de0a2f98edda, c69f5f6685b2f38ee80368a9f61afa09 |
| code/out/wdv_ad_wpf_V0.json, …_ad_wpe_V0 | the finals on V0 | a59778a2b96ea2d25abe1feb15b96ae0, 0f2e84e1ec3d121532c3af1bc7c362cc |
| code/out/wdv_ad_wpf_V0x.json, …_ad_wpe_V0x | the finals on V0x | 591693ede5cfd3f9d32144dfac0cfc63, 28ed834ba34d42bd338c472133f3f528 |
| code/out/wdv_d_wpf.json, …_d_rc7cr | lever (d) alone | 01f695490115179dbc5af5ce79ba7c35, 95d9b209f1e7bb7aafd055a749e8ab74 |
| code/out/wdv_z0cb_chk.json | the old-setting check | 60fab99d8675be7f9ebe4ed98674db43 |
| code/out/wdself4.json | the last selftest record | 7837c5271995498bb1cdfd996e751fe6 |
| job.sh, chain7.sh, chain8.sh | the job wrapper and the last two chains | a4a55db4bfd066497f96bacb822c6e4f, 532782dc0e82da84f402b0967919bdad, 28d22dff302aff6828937cb876ac7276 |
| NOTES.md | the working notes | 818089bb3aefa7764a85516fd841d60b |
| S/rwl2/code_fix/wdrun2.py (R-W-L2) | wdrun2.py with the point floors at the deep and `covq` queries' own top cells (switches points_deep, points_covq); records S/rwl2/code/out/wdv_pf_wpf.json, wdv_pf_rc7cr.json | 4cd247735c55bb13778f2757bcf37028 |

The one-at-a-time and earlier runs (wdv_a_*, wdv_b_*, wdv_ab_wpf, wdv_a0_wpf), the earlier V0 runs without `covq`
(wdv_ad_*_V0_nocovq), every variant file (var1_*.json) and every log (logs/) are beside them.
