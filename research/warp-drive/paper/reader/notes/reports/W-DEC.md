# W-DEC: why the proved W rises at (1, D_A), and how far admissible choices bring it down

*R-W-DEC's fixed copy (2026-12-11) of notes/reports/W-DEC.md (md5 43c6f89a). Every change is marked [R-W-DEC …] and
listed in S/reader/reviews/R-W-DEC.md; no figure of W changes. The code fix is in S/rwdec/code_fix/.*

W-DEC, 2026-12-11. Work in S/wdec (S = the session scratchpad). Repository read only; nothing committed. Every W is
log₁₀ in the record's normalisation. "Proved" means an outward-rounded enclosure over every cell of a cover of D^κ of
PORT-B's letter-free parts and of the new choices, in WPF's sense: the letters, couplings and rates are the evaluator's
FLOAT readings (WPF §4), so no proved W here is a bound on the text's W. Everything at nodes or points, and every
target, is FLOAT and says so. [R-W-DEC M2]

## Summary

1. WPF's rise of +0.6314 decades over the record at (1, D_A) splits exactly into: the record's maximum node lies outside
   D^κ (−0.109) and the text's weight φ(τ₁, τ₂) replaces the evaluator's φ(u, v) (+0.090), both WPF's findings; PORT-B's
   choices and letter-free parts at the nodes (+0.358); PORT-B's face tables (+0.047); the query's cells (+0.245).
2. Switched in the order PORT-B → evaluator with the zeroth-order choices first, the +0.358 is all first order: the
   first-order family (PORT-B reuses its zeroth-order forms with ℓ_γ = 0; the evaluator has its own forms and L per
   face) +0.217, the coarse 𝔷′/𝔯_♯ table +0.105, 𝔲₁'s single s_u +0.034; 𝔲₀, t, the zeroth-order forms, 𝔥 and 𝔤₁
   move W by at most 10⁻⁴ there, because 𝔨_rec leads at the W node in every state of that chain. The split depends on
   the order (E is a maximum of four terms): switched first order first, the zeroth-order choices take
   0.219 of it (t 0.149, 𝔲₀ 0.070) and the first order 0.139, the family itself only 0.009, because it puts
   𝔤₁C_S^h on top; on the admissible path of §2.3 t and 𝔲₀ move W by +0.024 and −0.084. What holds in every order: at
   PORT-B's base 𝔨_rec leads, so no zeroth-order choice moves W until the first-order ones have lowered it; after
   that they move it by tenths of a decade (0.219 in that order, 0.060 net on the admissible path). [R-W-DEC m1]
3. Every evaluator choice is admissible under chapter 87, so none of them makes the record too low. WPF's two findings
   stand: the out-of-domain node puts the record 0.109 too high, and the evaluator's φ puts it 0.090 too low.
4. The lowest proved W (proved in WPF's sense: the letters, couplings, rates and leaf scalars in it are FLOAT, so it
   is not a bound on the text's W [R-W-DEC M2]) is **11.591370 at WPF's leaf** (+0.2943 over the record, −0.3371
   against WPF) and **11.588716 at RC7cr's rule-row leaf** (+0.2949 over its record). It comes from new admissible
   choices, each enclosed (the ζ₁ factor once its rounding is made outward, R-W-DEC M1, which leaves W the same to the
   last bit) and behind a switch; the ζ₁ scaling, the LEAF switch and `covq` have no selftest of their own [R-W-DEC
   m4]. W settles there: the point floor is within 0.002 and refinement stops after four rounds.
5. With the evaluator's rates (FLOAT), the (1, D_A) pins become (−20.76, −20.91) against WPF's (−21.09, −21.24). The
   (2,1) margin is 0.97 (0.70 after R-PHI-C; 0.65 and 0.38 with WPE's depth-2 cost) and RC7cr's rule-row margin 0.49
   (0.22 after the allowance; 0.17 with WPE's depth-2 cost; **−0.10 with both**, so on this additive reading no margin
   is left at the rule row's leaf once every cost is counted). (2, D_A)'s +0.86 has the same anatomy. [R-W-DEC m5]

**The decomposition** (signed shift of W, record → WPF's proved W; nodal steps FLOAT, the ends exact):

| choice or step | (1, D_A) | (2, D_A) |
|---|---|---|
| record's maximum node outside D^κ | −0.109176 | 0 |
| text φ(τ₁, τ₂) for the evaluator's φ(u, v) | +0.090431 | +0.065246 |
| first-order family: zeroth-order forms, ℓ_γ = 0 (PORT-B) for its own forms with L (evaluator) | +0.217010 | +0.324975 |
| first-order letter-free parts: the coarse 𝔷′, 𝔯_♯ table for the evaluator's | +0.104688 | +0.080542 |
| 𝔲₁: one s_u for the pointwise optimum | +0.033695 | +0.081901 |
| z coefficients in 𝔨_rec | +0.004630 | +0.012967 |
| K_rec^r at 𝔥 = 2·10⁻⁴ for the evaluator's K(υ) at HMAX; u1n | −0.001990 | −0.001666 |
| zeroth order: 𝔲₀ rule, 𝔶₀^h and t, forms, ingredients | +0.000131 | +0.000259 |
| 𝔤₁ (text 1 + 2𝔰_♭ for G1X = 1.02): on W / on 𝔤₁C_S^h | 0 / −0.0084 | 0 / −0.0086 |
| PORT-B's face tables over its cover | +0.046912 | +0.069357 |
| the cell part: WPF's query cells | +0.245077 | +0.231135 |
| **total** | **+0.631409** | **+0.864715** |

**Admissibility.** 𝔲₀, 𝔲₁, both families of face forms, 𝔶₀^h and t, 𝔥 = HMAX ≥ 𝔰₁, and G1X ≥ 𝔤₁ are admissible
choices of the evaluator (the last two conservative), and each can be made per cell in a proved evaluation through a
rule with a proved cell enclosure. The evaluator's 𝔰₁ misses the 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ (WPH's F1), which is
below 10⁻¹⁵ decades on W. Its weight φ(u, v) (record 0.090 too low at the nodes) and its out-of-domain maximum node
(0.109 too high) are WPF's findings, not choices.

**Costs.** One leaf from nothing takes about 2,250 CPU-s: the evaluator dump 119, the base build 248, O2 on 9,817 cover
cells 837, the ζ₀ cover build 356, and the final run 691. A second leaf adds 673. Peak memory is 1,043 MB (the
evaluator) and 792 MB in the proved runs.

## 1. What was read, and how W was measured

Read: WPF.md §§1, 2.2–2.4, 4.1, 4.1a and S/wpf's code; PORT-B.md with R-PORT-B.md (M1, m1–m5) and S/portb (copied
to S/wdec/pb, md5-identical); levelM_dz.py (38c26247) at the lines WPF cites and at the choice code (rf_u/rfn_u, G0r,
G0w, the one first-order family, krec, LSUP, P23FREE); WPH.md §§1.3–1.5, 4.7; PREFLIGHT 70–90; chapter 87
(134adfed) at 5623 (𝔤₁), 7913 (lem:tl5-hff-zero, 𝔶₀^h ∈ (0, μ⁻²]), 8952 (lem:tl5-hfa-zero, 𝔲₀), 9151 and 9189
(lem:tl5-hfj-forms, lem:tl5-hfj-face), 9962 (lem:tl5-hfxi-thresholds; (c) at 9989, (i) at 9998–10005), 10296
(lem:tl5-hfxi-choices), 11141 (lem:tl5-hfomega-zero); R-WPF's code fix (S/rwpf/code_fix).

W is the coefficient of 𝔜 in 𝔰_*^ℵ[𝔜]: W = sup over D^κ of μ⁻² e^(φ/2) E, E = (1 − 𝔵^ψ_q)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁,
𝔨_rec), in the record's normalisation (C_(E,0)(𝔶) in, as WPF's revision of 2026-12-11 has it). All W are log₁₀.

Every proved number below comes from a copy of WPF's proved code (wpfrun.py and PORT-B's modules, S/wdec) with new
choices behind switches. With every switch at its old setting the copy reproduces WPF's W bit for bit
(11.928497971430184, the same four query levels of 512/624/736/848 cells), from a fresh build and from the cached
build. R-WPF's fix (the case's 𝔰_♭ in 𝔤₁, not 3·10⁻⁴) is applied in my copies of wdproved.build and wpfrun.py; at
(1, D_A) it changes nothing (𝔰_♭ = 3·10⁻⁴ there).

The evaluator end is the evaluator itself, rerun at (1, D_A) with WPF's settings and a dump patch (levelM_wdec.py =
levelM_wpf.py + mkpatch_wdec.py, ffc7df3e); its arrays equal WPF's dump array by array.

## 2. The node part, decomposed

### 2.1 Method

`wdnm.py` takes every evaluator node provably inside D^κ (12,150 of the 13,320 grid nodes; WPF's 1,000, which the brief
names, are among them) and forms W there in the text's normalisation, W_nodes := max over those nodes of μ⁻² e^(φ/2) E,
E = (1 − 𝔵^ψ_q)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁, 𝔨_rec), φ the text's weight at the node. The two ends are exact and checked:

- the PORT-B end is PORT-B's own `terms2` at each node taken as a degenerate chart box (`wdnodes.py`); it is the proved
  code evaluated at a point, so no cell width enters. Its maximum is 11.683421 at node (23, 24, 14), and `wdrun2.py`'s
  independent node pass gives the same number at the same node.
- the evaluator end is its own node arrays. `wdev.py` rebuilds x_CSfm, x_CShm, w_C1W1 and w_C1W7 from its dumped choices
  and integrands to 2·10⁻¹⁶; two negative controls (a wrong ρ, L = 0) fail by 0.055 and 0.57 decades.

Between the two ends each choice is a switch in a model of the face constants at the nodes. The model was validated in
both directions before any switch was read (all at the 12,150 nodes):

- the text's zeroth-order algebra (cs3, ways 1–3) with the evaluator's ingredients reproduces the evaluator's integrand
  at every t and L₀ to 5·10⁻¹⁶; with PORT-B's ingredients at rule C it reproduces PORT-B's I_f³ and I_h³ to 1.2·10⁻¹³;
- PORT-B's first-order integrand at its own 𝔲₁ reproduces its brackets to 3·10⁻¹⁵, and the evaluator's first-order
  integrand rebuilt from its components reproduces its own to 3·10⁻¹⁶;
- PORT-B's table value at a node's piece reproduces its C_S^f to 4·10⁻¹³, and 𝔨_rec at both ends to 6·10⁻¹⁶.
- **All together**: with every switch at the evaluator's setting, the model gives the evaluator's own node values of
  C_S^f, C_S^h and C₁ to 5.1·10⁻⁸ in log₁₀ (1.2·10⁻⁷ relative) and 𝔨_rec to 2.3·10⁻⁹ in log₁₀, and the same W
  (difference 0). [R-W-DEC n1] The 5.1·10⁻⁸ is one
  field, the normalisation z_f, which PORT-B encloses and the evaluator rounds (log₁₀ ratio −1.9·10⁻⁸ median, −5.1·10⁻⁸
  at worst). So the proved code at the evaluator's choices reproduces the evaluator to rounding, and nothing is left
  unattributed.

### 2.2 The whole rise, from the record to the proved W (decades, signed)

| step | W after | shift | attributed to |
|---|---|---|---|
| the record, lsupW (max over all 13,320 nodes) | 11.297089 | | |
| its maximum node (23, 36, 12) lies outside D^κ (τ₁ = −1.9947 > u* = −2); max over the 12,150 inside nodes | 11.187914 | −0.109176 | the record (not new: WPF §4.1) |
| the text's φ(τ₁, τ₂) in place of the evaluator's φ(u, v) | 11.278345 | +0.090431 | the text (WPF §4.1: +0.0626 on the stub) |
| PORT-B's choices and letter-free parts in place of the evaluator's, nodal faces | 11.636509 | +0.358164 | §2.3 |
| PORT-B's face tables over its cover cells in place of nodal faces | 11.683421 | +0.046912 | PORT-B's cover (cell part, read at nodes) |
| the query's cells in place of points | 11.928498 | +0.245077 | the cell part (§4) |
| **total** | | **+0.631409** | |

The +0.358164 splits, in the order switched (evaluator ← PORT-B), into first order +0.358033 and zeroth order +0.000131:
𝔲₁ +0.033695, the first-order letter-free parts +0.104688, the evaluator's 𝔲₁ in place of the optimum −0.000080, the
first-order family +0.217010, K −0.001910, the z coefficients +0.004630, 𝔤₁ 0; the zeroth-order switches together
+0.000131. At every stage of the chain 𝔨_rec leads at the W node.

### 2.3 One choice at a time, from PORT-B's nodal base (11.636509)

Signed shift when the one choice is switched from PORT-B's setting to the evaluator's; quantities as median over the
inside nodes [min, max], W as the max over them. All FLOAT (point models at nodes, anchored as above).

| choice: PORT-B → evaluator | C_S^f | C_S^h | C₁ | 𝔨_rec | W |
|---|---|---|---|---|---|
| 𝔲₀: rule C → the pointwise optimum | +0.095 [−0.092, +0.136] | −0.072 [−0.099, 0] | 0 | 0 | 0.0000 |
| 𝔲₀: rule C → the evaluator's own (G0r) | +0.126 [−0.083, +0.182] | −0.044 [−0.083, +0.023] | 0 | 0 | 0.0000 |
| 𝔶₀^h: t = 0.01 → 10⁻⁶ (integrand and ρ(t)) | 0 | −0.140 [−0.211, +0.024] | 0 | 0 | 0.0000 |
| zeroth-order face forms: PORT-B's per piece → the evaluator's (form, L₀) per face | −0.096 [−0.287, +0.014] | −0.064 [−0.226, +0.018] | 0 | 0 | −0.0001 |
| zeroth-order letter-free parts | 0 | 0 [0, +0.015] | 0 | 0 | 0.0000 |
| 𝔲₁: s_u rule → the pointwise optimum | 0 | 0 | −0.008 [−0.052, 0] | −0.005 [−0.045, 0] | −0.0337 |
| 𝔲₁: s_u rule → the evaluator's u1n | 0 | 0 | −0.004 [−0.052, +0.045] | 0 [−0.045, +0.044] | +0.0362 |
| first-order letter-free parts (𝔷′, 𝔯_♯ from the coarse table → the evaluator's) | 0 | 0 | −0.013 [−0.144, −0.003] | −0.016 [−0.140, −0.003] | −0.1404 |
| — the 𝔩_D^Π part (the evaluator's b_Π, formed with HMAX), alone [R-W-DEC m2] | | | | | +0.0036 |
| — all eleven first-order ingredients together (the chain's switch) | | | | | −0.1365 |
| first-order family: PORT-B's (the zeroth-order forms, ℓ_γ = 0) → the evaluator's (its forms, L per face) | 0 | 0 | −0.129 [−0.466, +0.002] | −0.127 [−0.468, +0.002] | −0.1470 |
| — its forms only (L = 0) | | | −0.092 | −0.092 | −0.1042 |
| — its L only (PORT-B's forms) | | | 0 [−0.270, 0] | 0 [−0.272, 0] | −0.0687 |
| — the best of PORT-B's 169 forms per face (L = 0) | | | 0 [−0.132, +0.045] | | 0.0000 |
| 𝔥 and K: K_rec^r at 𝔥 = 2·10⁻⁴ → the evaluator's K(υ) at HMAX | | | | +0.006 [0, +0.011] | +0.0056 |
| z coefficients (𝔷₁, 𝔷₂, 𝔯_♯ in 𝔨_rec) → the evaluator's | | | | −0.012 [−0.018, 0] | −0.0046 |
| 𝔤₁: 1.0006 → G1X = 1.02 | | +0.0084 on 𝔤₁C_S^h | | | 0.0000 |

**An admissible path** (every step admissible, §3), from PORT-B's nodal base to the evaluator's choices, at the nodes:
11.6365 → 𝔲₁ optimum 11.6028 → the best of PORT-B's 169 first-order forms 11.6028 → the evaluator's first-order family
11.4895 (𝔤₁C_S^h now leads) → t = 10⁻⁶ 11.5132 → 𝔲₀ optimum 11.4293 → its zeroth-order forms 11.4293 → its 𝔷′, 𝔯_♯
11.2750, which is the evaluator's nodal value (11.2783) to 0.003.

Every zeroth-order switch moves C_S^f and C_S^h by tenths of a decade (t alone −0.14 on C_S^h at the median node; at
the W node the zeroth-order switches together take 𝔤₁C_S^h from 0.00343 to 0.00135, −0.41, and C_S^f from 0.00273 to
0.00101, −0.43, while 𝔨_rec stays at 0.00481) and W by at most 10⁻⁴, because 𝔨_rec leads at the W node in every
state of the chain. That is a property of the order: on the admissible path above, once the evaluator's first-order
family is in, t moves W by +0.024 and 𝔲₀ by −0.084; from the evaluator's end t alone moves it by +0.080; switched
first order first (R-W-DEC's run of this node model), the zeroth-order choices take 0.219 of the +0.358 (t 0.149,
𝔲₀ optimum 0.070) and the first order 0.139 (the family only 0.009, since 𝔤₁C_S^h takes the lead from 𝔨_rec at that
step). [R-W-DEC m1] **In the chain's order the node
part of the rise is all first order**: of +0.358, the first-order family (PORT-B's
zeroth-order forms with ℓ_γ = 0 against the evaluator's own forms with L per face) +0.217, the first-order letter-free
parts from the coarse table +0.105, 𝔲₁'s single-s_u rule against the pointwise optimum +0.034, the z coefficients
+0.005, K −0.002. One at a time the same order holds (−0.147, −0.140, −0.034). The parts of the evaluator that sit
above PORT-B (its u1n, +0.036; its K(υ) at HMAX, +0.006; its b_Π with HMAX, +0.004) are conservative.

**The 𝔤₁ branch, separately.** The text's 𝔤₁ = 1 + 2𝔰_♭ is 1.0006 at (1, D_A) (87:5623; R-WPF's fix changes nothing
here). The evaluator's G1X = 1.02 multiplies 𝔤₁C_S^h by 10^0.0084 (log₁₀(1.02/1.0006)), which is WPF's −0.0084 seen from
the other side. On W it is 0 at every state of the chain and in the record, where 𝔨_rec leads at the W node; it is
+0.008 only in a state where 𝔤₁C_S^h leads there (the admissible path above, once the evaluator's first-order family
is in). In the proved runs it can act only where 𝔤₁C_S^h leads (o2, o2s1, o2s1s0 at the x ≈ ±1 ends, §4), by 0.0084
at most; at the lowest W (§5) 𝔤₁C_S^h is 0.29 decades
below 𝔨_rec, so 0. At (2, D_A) see §6.

## 3. Admissibility, choice by choice

Two questions per choice: may the proved evaluation make it per cell (one value over a cell, or a rule whose bound holds
over the cell), and is the evaluator's choice admissible under the text at all. Chapter 87 at md5 134adfed.

**𝔲₀.** lem:tl5-hfa-zero (8952) asks only for "a positive continuous function on D̄", with 𝔲₀^a = 𝔲₀ + 4|D̂∂_γ| on the
faces; lem:tl5-hfxi-choices (10296–10318) says the theorems use 𝔲₀ only through point values and continuity, and that
functions fixed before the constants are evaluated, continuous on D̄, and multilinear on finitely many closed cells with
vertex values in range, are admissible. 7710 asks for one weight function for all faces and families of its steps.
- Per cell: yes, through any rule whose cell enclosure is proved. PORT-B's rule C (u₀ = (k_γ/((6k₂′ + 7k₀)μZ₀²))^(1/2),
  Z₀ = 6.7) is one. ζ₀·rule C (§5.1) is another: ζ₀ is one fixed trilinear interpolant on the evaluator's node grid,
  vertex values in [2.43, 7.32], positive and continuous, so ζ₀·u₀^C is positive and continuous on D̄, and it is the same
  function on every face and in both families.
- The evaluator: its G0r is a per-node optimum. As a choice of values it is admissible (interpolated, it is a function of
  exactly the kind lem:tl5-hfxi-choices allows, which is what ζ₀ is), but the evaluator reads it only at its nodes and
  never forms a bound over a cell; that is the cell part (§4), not an inadmissible choice.

**𝔲₁.** The same lemmas name 𝔲₁ with 𝔲₀. PORT-B's s_u((k_dir^Λ + μk₂′)/(μk₂′))^(1/2) with one scanned s_u is admissible
and enclosed per cell (upper bounds of 𝔲₁ and of 1/𝔲₁ separately); ζ₁ times that rule is admissible on the same
grounds as ζ₀. The evaluator's per-node u1n is admissible as values and read only at nodes.

**Face forms.** lem:tl5-hfj-face (9189) (b): two families of forms per face, one for the zeroth-order and one for the
first-order steps; non-constant forms carry 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ; lem:tl5-hfomega-zero (11141) gives the third
way with Θ_Ω any finite subset of (0, 1); 5995: α, β, ϱ fixed per face.
- Per piece of the face table (PORT-B's SEL, 256 slabs × 128 thresholds) the form is one value over every cell that
  feeds the piece, so the table is a proved bound for that choice. The selections SEL0 'pi1' and SEL1 'own' are float
  heuristics over a finite candidate list; any choice from the list gives a valid table, so the heuristic needs no proof.
- The evaluator's (form, L₀) per face and its first-order family (TSL forms, L per face) are admissible under (b) and
  lem:tl5-hfomega-zero; again read only at nodes.

**𝔶₀^h and t.** lem:tl5-hff-zero (7913): 𝔶₀^h ∈ (0, μ⁻²], one number. PORT-B's 0.01μ⁻², the evaluator's t = 10⁻⁶ from
its list per μ, and §5's 10⁻⁶μ⁻² are all admissible.

**𝔥, 𝔰₁ and HMAX.** lem:tl5-hfxi-thresholds (9962; (a) at 9967, (c) at 9989): with 𝔰₁^Ξ ∈ (0, 𝔰₁^v] every constant is
formed with 𝔥 = 𝔰₁^Ξ, and (c) every number through which 𝔰₁^Ξ enters — 𝔨_♯, K_♯^υ, K_rec^r, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ among them
— is nondecreasing in it; the rec lemmas are applied under |H| ≤ 𝔥 ((i), 9998–10005). So any 𝔥 at or above the leaf's 𝔰₁
gives upper bounds of the numbers formed with 𝔰₁: admissible and conservative.
- PORT-B's 𝔥 = 2·10⁻⁴ covers both leaves (𝔰₁ = 1.16365·10⁻⁴ at WPF's, 9.6907·10⁻⁵ at RC7cr's). Lowering it to the
  leaf's 𝔰₁ is admissible and worth ~5·10⁻⁵ decades on K_rec^r: from PORT-B's own exact-rational constants,
  𝔨_♯² = 5.0027324 at 2·10⁻⁴ and 5.0015895 at 1.16365·10⁻⁴, 𝔨_tr² = 1.000542 and 1.000315. Not worth a new table.
- The evaluator's HMAX = 7.49989·10⁻⁴ is above 𝔰₁ and so conservative: it raises the record's K_rec^r by ≤ 3·10⁻⁴
  decades through 𝔥 (𝔨_♯² 5.010257, 𝔨_tr² 1.002033). Its K(υ) form, a per-node υ from a grid, adds the rest of the
  +0.0056 in §2.3. Its own b_Π (the 𝔩_D^Π coefficient, formed at HMAX) adds +0.0036 at the nodes (§2.3; +0.0033 at
  (2, D_A)). [R-W-DEC m2] None of these lowers the record, so there is no finding against it here.

**𝔤₁.** The text's 𝔤₁ = 1 + 2𝔰_♭ (87:5623) is 1.0006 at (1, D_A) and 1.0002 at (2, D_A) [R-WPF fix]. The evaluator's
G1X = 1.02 is larger, hence conservative: +0.0084 decades on 𝔤₁C_S^h wherever that term leads (WPF's −0.0084 the other
way), 0 on the record's W, where 𝔨_rec leads.

**Weight φ.** The text's weight is φ(τ₁, τ₂); the evaluator uses its own φ(u, v), which is smaller at the W node by
0.0904 decades (§2.2). That is a finding about the record — its W is too low by this much against the text's quantity
— and it is WPF's (+0.0626 on the stub's branch and bound, §4.1), not a loss to recover.

**Order-2 enclosures, finer cells, a given cover.** Not choices. The per-cell values of 𝔷′, 𝔯_♯ (and 𝔷₁^u, 𝔷₂^u) are
the same theorem and code as PORT-B's lookup table (supbb ORDER 2: order-2 jets, order2.cell_bounds2, lf3.item4 at its
equaliser, h = 2·10⁻⁴), applied to the cell itself instead of read from the coarse table's cells; min(table, own) is
then an upper bound. A finer cover, finer query cells, or any set of cells covering D^κ give the same theorem's bounds.

**Verdict.** Every choice the evaluator makes is admissible under the text. Where the record's W sits below the proved
one it is not because of an inadmissible choice but because (i) the record reads its choices and floats at nodes, and
neither the cell part (+0.29 decades with PORT-B's cover) nor the enclosure of 𝔷′ and 𝔯_♯ is in it; (ii) its weight is
φ(u, v), not the text's φ(τ₁, τ₂) (+0.090 at nodes). (iii) works the other way: its maximum node is outside D^κ, which
puts the record 0.109 too high.

| choice | may the proved evaluation make it per cell? | the evaluator's choice under the text |
|---|---|---|
| 𝔲₀ | yes, through a rule with a proved cell enclosure (rule C; ζ₀·rule C, §5) | admissible (its per-node optimum, as values) |
| 𝔲₁ | yes (the s_u rule; ζ₁·rule) | admissible (u1n) |
| zeroth-order face forms | yes, one form per piece of the face table | admissible ((form, L₀) per face; L₀ is lem:tl5-hfomega-zero's) |
| first-order family | yes, per piece (own forms: SEL1; with L: not yet in the code) | admissible (its forms, L per face; lem:tl5-hfj-face (b)) |
| 𝔶₀^h and t | one number in (0, μ⁻²] | admissible (t = 10⁻⁶) |
| 𝔥 | any 𝔥 ≥ the leaf's 𝔰₁ (monotone by (c)) | HMAX 7.49989·10⁻⁴ ≥ 𝔰₁: admissible and conservative (≤ +3·10⁻⁴ on K_rec^r) |
| 𝔰₁ | the leaf's | the leaf's; WPH's F1: it misses the text's 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ on rows it keeps, which moves W by less than 10⁻¹⁵ decades and no pin |
| 𝔤₁ | 1 + 2𝔰_♭ | G1X = 1.02 ≥ 𝔤₁: conservative (+0.0084 on 𝔤₁C_S^h) |
| the weight | the text's φ(τ₁, τ₂) | φ(u, v) is not the text's weight: the record is 0.090 too low at the nodes (WPF's finding, §4.1) |
| the domain | D^κ | LSUP takes its maximum at a node outside D^κ: the record is 0.109 too high (WPF's finding) |

No evaluator choice is inadmissible in a way that lowers the record. WPF's two findings pull opposite ways and
together leave the record 0.019 above the text's quantity at the inside nodes (11.2971 against 11.2783).

## 4. The cell part: how the upper end falls, and where it settles

Three numbers are measured with the same proved code. The **node floor** is the code at the 12,150 inside nodes taken as
degenerate boxes (each reads its cover cell's tables); the **point floor** is the code at 5³ points in each of the 8
highest query cells, a floor for what any finer query on that cover can give; the **query** is W itself, the proved
upper bound. The floors are values of the same bounds at points: they say where W can settle, and prove nothing.

### 4.1 Finer query cells alone

On WPF's setting the query keeps falling slowly with depth: 4 levels (WPF) 11.9285; 12 levels (2,560 cells) 11.8711,
the last steps −0.001 a level (12.1367, 11.9954, 11.9363, 11.9016, 11.8903, 11.8848, 11.8805, 11.8772, 11.8749,
11.8731, 11.8721, 11.8711). The deep query moves the maximum from WPF's coarse box (t [−0.054, −0.023],
σ [0.875, 0.9375], x [0.8125, 0.875]) to the corner t ≈ −0.037, σ ≈ 0.94, x ≈ 0.99 of D^κ, next to the record's
(outside) maximum node, and it stays in that corner in every later setting except o2/o2s1 (x ≈ −0.9, where 𝔤₁C_S^h
leads). Finer query cells explain −0.057 of WPF's +0.245 query-over-nodes; the rest is in what the query cells read
from the cover.

### 4.2 What the cover's cells carry, and per-cell choices

| setting (each adds to the row above unless said) | W (query) | levels / cells | node floor | point floor | lead at W |
|---|---|---|---|---|---|
| WPF | 11.928498 | 4 / 848 | 11.683421 | | 𝔨_rec 0.00550 (C₁^Γ 0.00528), 𝔤₁C_S^h 0.00383 |
| deep query | 11.871107 | 12 / 2,560 | 11.683421 | | 𝔨_rec 0.00480 |
| + O2 on the 9,817 cover cells near u* | 11.715738 | 15 / 3,164 | | | 𝔤₁C_S^h 0.00367, 𝔨_rec 0.00337 |
| + SEL1 own (58 of 2,374 forms) | 11.715187 | 15 / 3,134 | | | 𝔤₁C_S^h 0.00366, 𝔨_rec 0.00237 |
| + SEL0 pi1 (51 forms) | 11.705178 | 6 / 1,298 | 11.507610 | | 𝔤₁C_S^h 0.00327, 𝔨_rec 0.00298 |
| the same, refined (REF 1–3) | 11.704899 | (36,063 cover cells) | 11.507610 | | as above |
| deep query + ζ₀, 𝔶₀^h = 10⁻⁶μ⁻² (own refined cover, 26,170 cells) | 11.877715 | 12 / 2,476 | | | 𝔨_rec 0.00487; 𝔤₁C_S^h 0.00157 |
| + O2 `cov`, ζ₁, SEL1, SEL0, fine | 11.836176 | 7 / 1,588 | | | 𝔨_rec 0.00442 (O2 reached 10,722 of 26,170 cells) |
| the same with O2 `cov2` | 11.824470 | 7 / 1,656 | 11.629254 | | 𝔨_rec 0.00474 (O2 on 11,022) |
| **the same on the base cover (COVER)**, O2 on all 9,817 | 11.612093 | 12 / 2,476 | 11.538899 | 11.609141 | 𝔨_rec 0.00264 (C₁^Γ 0.00253) |
| — without ζ₁ | 11.634974 | 11 / 2,210 | 11.475047 | 11.633104 | 𝔨_rec 0.00280 |

Read down the table:

- **The coarse table.** WPF's 𝔷′ and 𝔯_♯ come from sup_s1_S_o2.npz, whose 2,240 cells are 0.0625 × 0.125 × 0.125 in
  (t, σ, x), refined only where each quantity peaks. Enclosed on each cover cell by the same theorem (O2), 𝔷′ falls by
  0.225 decades (median), 𝔯_♯ by 1.19, 𝔷₁^u by 0.15 and 𝔷₂^u by 0.72, and W by 0.155 below the deep query. This is
  most of §2's "first-order letter-free parts" (+0.105 at the nodes) plus their share of the cell part: the table cell
  around a query cell is far larger than the query cell.
- **Then the zeroth order leads** (𝔤₁C_S^h at the x ≈ ±1 ends): per-piece forms take 0.010; refinement of the cover
  (PORT-B's refine_ent, which targets the largest weighted piece bound) changes nothing, because its target is not where
  the query's maximum sits.
- **ζ₀ removes the zeroth-order lead**: with 𝔲₀ = ζ₀·rule C and 𝔶₀^h = 10⁻⁶μ⁻², 𝔤₁C_S^h at the W cell falls from
  0.00331 to 0.00157 (−0.32 dec) and C_S^f from 0.00263 to 0.00118 (−0.35). But ζ₀ changes the cover cells' bounds, so
  PORT-B's refinement then builds a different cover (26,170 cells), on whose cells the O2 values (computed on the base
  cover's cells) reach only 41 % (`cov`, a cell inside a source) or 42 % (`cov2`, covered by sources). Building on the
  base cover itself (COVER, with `cov`) puts every O2 value in use: −0.212 at once against the `cov2` row, −0.224
  against the `cov` row. [R-W-DEC n6]
- **ζ₁** raises the first order at the node floor's node (22, 32, 14) by 0.064 (11.4750 → 11.5389) and lowers it at the
  corner where W sits (𝔨_rec 0.00276 → 0.00256 after refinement, −0.033): W follows the corner. ζ₁'s vertex values
  were made from the evaluator's float letter-free parts, not from the O2 enclosures in use; a ζ₁ made from those is
  left (§7).

### 4.3 Refining the cover, and where W settles

On the base cover with every new choice (z0cb), REF steps (one refine_ent round, then a query):

| step | cover cells | W | refine + query CPU-s |
|---|---|---|---|
| query | 24,921 | 11.612093 | — |
| REF 1 | 24,977 | 11.605436 | 12 + 4 |
| REF 2 | 25,311 | 11.599899 | 14 + 4 |
| REF 3 | 26,987 | 11.596595 | 23 + 5 |
| REF 4 | 35,760 | 11.595850 | 81 + 5 |
| REF 5–7 | 35,760 | 11.595850 | 15 each (nothing hot) |
| point floor on the refined cover | | 11.594024 | |
| query with the query cells' own order-2 𝔷₁^u, 𝔷₂^u, 𝔯_♯ (`covq`, 2,832 cells) | 35,760 | **11.591370** | 317 |

Without ζ₁ the same steps give 11.633212, 11.631452, 11.631081, 11.630323, 11.629776 (46,178 cells at step 5), then
nothing; point floor 11.626718; `covq` 11.625240.

So W settles. On a given cover the query stands within 0.002–0.003 of the point floor after 11–12 levels, and the
cover's refinement stops lowering it after four rounds: **with these choices W settles at 11.5959 on the refined cover
(point floor 11.5940), and 11.5914 once the query cells carry their own order-2 parts**, 0.294 decades over the record.
At RC7cr's leaf the same steps give 11.609443, 11.602788, 11.597254, 11.593951, 11.593189 (35,739 cells), point floor
11.591274, `covq` 11.588716. What remains above the node floor (0.057) is the maximum sitting between the
evaluator's nodes, in the corner, not query-cell width (the query stands 0.0018 above the point floor; both floors read
the cover cells' tables, so the cover's piece width is inside them) [R-W-DEC n3]; to go lower one has to lower the
corner's 𝔨_rec, whose 96 % is
K_rec^r C₁^Γ — the first-order face constant along the face (a sup over q ≤ b by its definition, which the table
carries per piece).

### 5.1 The new choices, each behind a switch

Each switch's old setting is WPF's (PORT-B's), and with all of them old the copy reproduces WPF's W bit for bit (§1).

| switch | old (WPF / PORT-B) | new | what it is, and why the bound holds |
|---|---|---|---|
| QTOP, QLEV, QTOL, QMAX | 16, 3, 0, 8 | 32, 3, 0.002, 14 | the query: bisect the 32 highest query cells per level, at least 3 levels, and go on (up to 14) while the last two levels lowered log₁₀ W by 0.002 or more. Any set of query cells covering D^κ gives an upper bound (WPF's own loop, deeper). |
| O2 | off | `cov` (`covq`, `cov2`) | 𝔷′, 𝔯_♯, 𝔷₁^u, 𝔷₂^u enclosed on each cover cell by PORT-B's own order-2 theorem and code (supbb.py's ORDER 2: cells3 order-2 jets, order2.cell_bounds2, lf3.item4 at its equaliser, 𝔥 = 2·10⁻⁴), applied to the cover cell instead of read from the 2,240 cells of sup_s1_S_o2.npz; the value used is min(table, own). A source value reaches a cell only if the cell lies inside the source cell (`cov`), or the sources meeting it cover it in volume, all finite (`cov2`, the largest of them; the volume test accepts a shortfall up to 10⁻⁹ of the cell, which should be no tolerance, R-W-DEC m3; `cov2` enters only the 11.824470 row); a failed enclosure is +∞ and the table value stands. `covq` also encloses the query cells' own 𝔷₁^u, 𝔷₂^u, 𝔯_♯. Computed for the 9,817 cover cells with τ₁ ≥ u* − 0.15 (the rest keep the table). |
| ZETA0, YF | rule C, 0.01μ⁻² | ζ₀·rule C, 10⁻⁶μ⁻² | 𝔲₀ = ζ₀ 𝔲₀^C, ζ₀ the trilinear interpolant on the evaluator's node grid (24 × 37 × 15) with positive vertex values (2.43 to 7.32, median 2.95: the nodal optimum of the zeroth-order objective at t = 10⁻⁶ over rule C, clipped to [1/8, 8]), clamped outside the grid, saved before any constant is formed. On a cell, ζ₀ lies in [min, max] of the vertex values of the grid cells it meets (a trilinear interpolant is a convex combination of its vertex values); every term of PORT-B's zeroth-order integrand is u₀ or 1/u₀ times a nonnegative enclosed factor and nondecreasing in it, so the upper bound takes U(u₀^C X)·ζ_hi and U(X/u₀^C)/ζ_lo, outward-rounded. 𝔶₀^h = 10⁻⁶μ⁻² ∈ (0, μ⁻²]. |
| ZETA1 | PORT-B's s_u rule | ζ₁·that rule | the same construction for 𝔲₁ (vertex values 0.45 to 0.90, median 0.71: the nodal optimum of the n = 7 bracket, √(min(b_o, b_Π)/X), with the evaluator's letter-free parts); PORT-B's separate upper bounds of 𝔲₁ and 1/𝔲₁ become 𝔲₁^up ζ_hi and (1/𝔲₁)^up/ζ_lo, rounded up with `rup(·, 2)` (W-DEC's code had `rup(·, 1)`, the identity in binary64; R-W-DEC M1, fixed in S/rwdec/code_fix; rerun with the fix, W is the same to the last bit). |
| SEL1 | the zeroth-order forms | `own` | a first-order form per piece of the face table, its own (lem:tl5-hfj-face (b): two families per face), chosen by a float scan among the candidates; any choice gives a valid table. |
| SEL0 | PORT-B's | `pi1` | the zeroth-order form per piece chosen on the third way's tables (If3/Ih3). |
| CANDS | 169 forms, step 0.5 | `fine` | PORT-B's 169 plus a grid of step 0.125 over the box of the forms in use, padded by 0.5 (2,374 on PORT-B's build, 1,850 on the ζ₀ build): the list the selections choose from. |
| COVER | own (64 × 32 × 8 grid, 12 refinement rounds) | a file's cells | the cells of the base build's cover, given to the build in place of its grid and refinement. The file's cells are the base build's cover cell for cell (selftest `cover`). This puts ζ₀'s build on the cells where the O2 values were computed. |
| ref_steps | none | k rounds | PORT-B's refine_ent (its refinement on the entry), one round per step, a query after each. |
| LEAF | WPF's (θ 0.6875, 𝔰₁ 1.16365·10⁻⁴) | `rc7cr` | RC7cr's rule-row leaf: 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵, 𝔵^ψ_q 0.00982948 (𝔥 = 2·10⁻⁴ is at or above both 𝔰₁). Only these scalars (FLOAT, from the record) are re-formed; θ (0.75 at RC7cr's row) is not switched, since the letters are per μ and R22, R22Q are the list maxima the RC7cr record also used. [R-W-DEC n4] |

The ζ factors are admissible by lem:tl5-hfxi-choices (10296): fixed before the constants, continuous on D̄, multilinear
on finitely many closed cells with vertex values in range, one function for all faces and families of its steps (7710).
Their vertex values are FLOAT choices; only the enclosure has to be proved, and it is.

### 5.2 Selftests, each with a negative control

`wdself2.py` (the first five tests: CPU 30 s, 396 MB; the O2-cover pair 5.4 s; `cover` 67 s, 304 MB; all seven
together about 99 CPU-s, 404 MB [R-W-DEC n2]; all OK):

| test | checks | result | negative control |
|---|---|---|---|
| zeta_range | Zeta.range against the interpolant at random points of random boxes | 0 violations | the range of the box shifted by its own width: 1,621 violations |
| zeta_boxes | Zeta.range on 3,000 chart boxes of PORT-B's cover, mapped to (u, v) | 0 violations at 18,000 points | a neighbouring cell's range: 950 |
| zeta0_cells | the patched cell bounds: ζ₀ off is PORT-B's function object; ζ₀ = 1 is within 6.7·10⁻¹⁶ of If3, Ih3 and never below; with a strongly varying ζ₀ the cell bounds dominate the float integrand at u₀ = ζ₀(p)u₀^C(p) | 0 violations at 720 points of 120 cells | the range swapped (ζ_lo on u₀, ζ_hi on 1/u₀): 1,440 |
| o2_cells | wdo2cov's per-cell enclosures of 𝔷′, 𝔯_♯, 𝔷₁^u, 𝔷₂^u dominate the same code's thin enclosures at random points | 0 violations at 96 points of 24 cells | one octant's enclosure against the whole cell: 12 (𝔷′), 16 (𝔷₂^u); 0 for 𝔯_♯ and 𝔷₁^u, so the control does not show the test can see those two [R-W-DEC m4] |
| o2_contain | a value reaches exactly the boxes inside its source | exact | an overlapping, not contained box: +∞ |
| o2_cover | `cov2`: the largest over covering sources | synthetic max right; exact on the 9,817 sources; equal to o2_contain there; the 8 halves of 64 sources take the parent's value | half outside the sources, or a source with +∞: +∞; boxes widened past the cover: +∞ |
| cover | the COVER file's cells are the base build's cover cell for cell, and meet pairwise in zero volume | 24,921 cells identical; overlap volume 0 | one duplicated cell: overlap > 0; one dropped cell: not identical |

Regressions: every switch old reproduces WPF bit for bit, from a fresh build and from the cache; the node pass
(`nodes`) on WPF's setting gives 11.683421 at node (23, 24, 14), equal to wdnm's independent P at the nodes; `defrc`
reruns WPF's setting at RC7cr's leaf (11.925994).

Not covered by a selftest [R-W-DEC m4]: the ζ₁ scaling in `EntryW._u1` and its rounding (R-W-DEC's
S/rwdec/code_fix/wdself3.py now covers it, and found M1), the LEAF switch, `covq` on query cells, `refine_ent`'s
inheritance of O2 values, and the `terms2` override against PORT-B's.

### 5.3 The lowest proved W at (1, D_A)

| leaf | setting | W | over its record | against WPF's setting at that leaf |
|---|---|---|---|---|
| WPF's (θ 0.6875, 𝔰₁ 1.16365·10⁻⁴) | every new choice on the base cover, 4 rounds of refinement, `covq` | **11.591370** | **+0.294281** (record 11.297089) | −0.337128 (11.928498) |
| RC7cr's rule row (𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵) | the same | **11.588716** | **+0.294947** (RC7cr's record 11.293769) | −0.337278 (11.925994) |

Both are proved upper bounds in WPF's sense: PORT-B's letter-free parts and every new choice are outward-rounded
enclosures over each cell (the ζ₁ factor with R-W-DEC's rounding fix, M1), every choice is admissible (§3, §5.1), and
the query's cells cover D^κ. The letters, couplings and rates are the evaluator's FLOAT readings and the leaf's 𝔰₁,
𝔵, 𝔵^ψ, 𝔵^ψ_q are record values, so neither number is a bound on the text's W. [R-W-DEC M2] The floors beside them
(FLOAT as floors): point floor 11.594024 and
11.591274 on the refined covers before `covq`; node floor 11.538899 and 11.536153. The lead at W is 𝔨_rec at the
corner (0.002531 and 0.002520 in the record's normalisation, 97 % K_rec^r C₁^Γ); 𝔤₁C_S^h is 0.00129 and C_S^f 0.00097.

Of WPF's +0.631409 the new choices take back 0.337128, and what is left over the record (+0.294281) is, by §2: the
record's out-of-domain node and the text's weight (−0.109 + 0.090 = −0.019 net), the part of PORT-B's first-order
choices the new ones do not reach (the first-order family's forms and L, §7), and the maximum between the nodes.

### 5.4 Costs

| item | CPU-s | wall s | peak memory |
|---|---|---|---|
| the evaluator at (1, D_A) with the dump (the ζ vertex values need its nodes) | 119 | 695 | 1,043 MB |
| base build (PORT-B's cover, 24,921 cells) with the node pass | 248 | 1,456 | 623 MB |
| O2 on the 9,817 cover cells with τ₁ ≥ u* − 0.15 (0.085 CPU-s a cell) | 837 | 4,571 | 262 MB |
| the ζ files | 5 | 27 | 420 MB |
| the COVER build with ζ₀ and the first query (z0cb) | 356 | 1,072 | 765 MB |
| the lowest W at one leaf from the cached build: forms (SEL0, SEL1) ~260, query 4, points, 7 refinement rounds + queries ~210, `covq` ~315 | 691 (WPF's leaf), 673 (RC7cr's) | 2,068, 1,457 | 767, 792 MB |
| selftests | 103 | | 396 MB |

From nothing, one leaf costs about 2,250 CPU-s (the O2 step is 37 % of it), a second leaf 673 more; peak memory
1,043 MB (the evaluator), 792 MB in the proved runs. The whole cover with O2 on every one of its 24,921 cells would
take about 2,100 CPU-s for the O2 step instead of 837, and the refined cover (35,760 cells) about 3,000; neither
changes W, which the query already bounds over all of D^κ.

### 5.5 What the lowest W does to the targets (FLOAT; the evaluator's rates)

By WPH's relation (0.6314 decades of W cost 0.618 of each target, ×0.979; WPH.md 704–716), with every other input the
evaluator's, the letters the stub's, and the **evaluator's rates**. WPH's two ε_*-rows also fit a one-for-one fall
with an offset (slack 0.0133 − Δ in ϱ_t, 0.0136 − Δ in f); the two readings differ by ≤ 0.007 here, and the second is
given in brackets.

| | record | WPF's proved W | lowest proved W |
|---|---|---|---|
| W at WPF's leaf (Δ over the record) | 11.297089 (0) | 11.928498 (+0.6314) | 11.591370 (+0.2943) |
| (1, D_A) pins ϱ_t / f | −20.47 / −20.62 | −21.09 / −21.24 | **−20.76 / −20.91** |
| printed pins missed by | met (+0.002) | 0.618 | **0.288 [0.281]** |
| element (2,1) margin | 1.26 | 0.64 | **0.97 [0.98]** |
| — after R-PHI-C's 0.27 | 0.99 | 0.37 | **0.70 [0.71]** |
| — with WPE's depth-2 rate cost (ϱ −0.320), added | 0.94 | 0.32 | **0.65 [0.66]** |
| — with both | 0.67 | 0.05 | **0.38 [0.39]** |
| W at RC7cr's leaf (Δ over RC7cr's record) | 11.293769 (0) | 11.925994 (+0.6322) | 11.588716 (+0.2949) |
| RC7cr rule-row margin on ϱ (PREFLIGHT) | 0.78 | 0.16 | **0.49 [0.50]** |
| — after the 0.27 allowance | 0.51 | −0.11 | **0.22 [0.23]** |
| — with WPE's depth-2 rate cost (ϱ −0.320), added [R-W-DEC m5] | 0.46 | −0.16 | **0.17 [0.18]** |
| — with both [R-W-DEC m5] | 0.19 | −0.43 | **−0.10 [−0.09]** |

WPE's cost is added as a separate shift (not measured jointly with W), and its depth-2 rule also raises (1, D_A)'s 𝔵
from 0.2 to 0.25 (𝔰₁ 1.45·10⁻⁴, WPE.md 568), a leaf where W was not measured here (𝔥 = 2·10⁻⁴ still covers it).

**With everything counted** — the lowest proved W, R-PHI-C's full allowance and WPE's depth-2 rate cost — the margin at
the rule row's leaf is −0.10 (−0.09 on the one-for-one reading), and a 1 % rate margin (WPE) would cost a further 0.039.
Without R-PHI-C's allowance it is +0.17. Every input here is FLOAT: the letters (the stub), the couplings, the rates
(the evaluator's), the leaf's 𝔰₁ and 𝔵, WPH's relation from W to the targets, PREFLIGHT's margins, R-PHI-C's allowance
and WPE's cost; and the shifts are added, not measured together. Only W itself is proved (in the sense of §1). The joint
run of §7 item 8 is what would settle the sign. [R-W-DEC m5]

## 6. (2, D_A): do the same choices explain its rise?

Yes. Measured the same way (μ = 3·10⁻⁵, θ 0.75, 𝔵 0.25, 𝔰₁ 4.87235·10⁻⁵; R-WPF's 𝔤₁ = 1 + 2𝔰_♭ = 1.0002):

- the evaluator rerun with the dump patch gives dumps byte-identical to WPF's (md5 a37626c7, 6eec1563, 7772afcc,
  37bd265a); CPU 134 s, 1,043 MB;
- the proved copy with 𝔤₁ = 1.0002 rebuilds PORT-B's cover (47,313 cells) and reproduces WPF's W to the last bit
  (10.711044631232388); 𝔤₁C_S^h at W is 0.0064007 against WPF's 0.006403 at 1.0006, and W does not move because
  𝔨_rec leads there (R-WPF's finding, confirmed);
- the node model passes the same validations (integrands to 1.2·10⁻¹³ and 4·10⁻¹⁶, brackets to 3·10⁻¹⁵, tables to
  3.7·10⁻¹³) and reproduces the evaluator's node values to 2.2·10⁻⁸ (the field z_f again; 𝔨_rec to 1.4·10⁻⁹).

| step | (1, D_A) | (2, D_A) |
|---|---|---|
| the record | 11.297089 | 9.846329 |
| its maximum node outside D^κ → inside nodes | −0.109176 | 0 (its maximum node is inside) |
| the text's φ | +0.090431 | +0.065246 |
| PORT-B's choices and letter-free parts, nodal faces | **+0.358164** | **+0.498977** |
| — first-order family (forms, ℓ_γ = 0 against the evaluator's forms with L) | +0.217010 | +0.324975 |
| — first-order letter-free parts (the coarse 𝔷′, 𝔯_♯ table) | +0.104688 | +0.080542 |
| — 𝔲₁: one s_u against the pointwise optimum | +0.033695 | +0.081901 |
| — z coefficients | +0.004630 | +0.012967 |
| — K (𝔥 = 2·10⁻⁴ against the evaluator's K(υ) at HMAX), u1n | −0.001990 | −0.001666 |
| — zeroth order, all switches | +0.000131 | +0.000259 |
| — 𝔤₁ | 0 | 0 |
| PORT-B's face tables | +0.046912 | +0.069357 |
| the cell part (WPF's query) | +0.245077 | +0.231135 |
| **total = WPF's proved W − the record** | **+0.631409** | **+0.864715** |

One at a time, from PORT-B's nodal base: first-order family −0.147 / −0.277 (its L alone −0.069 / −0.130, its forms
alone −0.104 / −0.065), letter-free parts −0.140 / −0.130 (𝔷′ and 𝔯_♯ alone), 𝔲₁ optimum −0.034 / −0.082, z
−0.005 / −0.012, K(υ) +0.006 / +0.009; every zeroth-order switch ≤ 2·10⁻⁴ on W, though t moves C_S^h by tenths of
a decade in both. The one difference in kind: at (2, D_A) the evaluator's own u1n is below PORT-B's rule (−0.039),
where at (1, D_A) it is above (+0.036). 𝔨_rec leads at the W node at every stage of the chain in both. [R-W-DEC m1]

**The 𝔤₁ branch at (2, D_A).** The text's 1.0002 against the evaluator's G1X = 1.02 is 0.0086 decades on 𝔤₁C_S^h
(log₁₀(1.02/1.0002)); 0 on W at every node state and in the record, since 𝔨_rec leads; WPF's run used 1.0006 (0.0084),
which R-WPF's fix removes without moving W.

**The cell part at (2, D_A).** On PORT-B's choices: node floor 10.479910 (node (23, 24, 0)); WPF's query 10.711045;
a deeper query (32 cells a level, 15 levels) 10.629048 and (64, 19 levels, 6,720 cells) 10.613070, with the point floor
10.606428 beside it. So finer query cells take 0.098 of the 0.231, and the query then stands 0.133 above the node
floor (the point floor 0.127; no refinement of the cover was run here) [R-W-DEC n5], at the x ≈ −0.86 end (t ≈ −0.037, σ
≈ 0.94), with 𝔨_rec leading (94 % K_rec^r C₁^Γ). At (1, D_A) that residue was mostly the coarse table and the
zeroth-order rule, which O2 and ζ₀ removed; the same is expected here but not measured: O2 at (2, D_A) needs the 22,893
cover cells with τ₁ within 0.02 of u* (refinement put half the cover there), about 1,950 CPU-s, or 2,700 for all 32,209
within 0.15.

So the rise at (2, D_A), +0.80 over the stub's text W (WPF's figure; +0.86 over the record), has the same anatomy as (1,
D_A)'s: in the chain's order all of the node part is first order, led by the first-order family, then 𝔲₁'s rule and the
coarse table (on the admissible path t and 𝔲₀ move W by +0.030 and −0.097 here; switched first order first, the
zeroth-order choices take 0.174 of the +0.499 and the first order 0.325 [R-W-DEC m1]), and the cell part is about a
quarter decade in both. (1, D*) and (2, D*) were not measured here.

## 7. What is left

In order of what each is worth, by the measurements above (nodal figures FLOAT):

1. **The first-order family with L per face.** At W the corner's 𝔨_rec is 96 % K_rec^r C₁^Γ, and C₁^Γ uses PORT-B's
   zeroth-order forms with ℓ_γ = 0. The evaluator's L per face alone is −0.069 at the nodes, its forms with L −0.147
   (§2.3); lem:tl5-hfj-face (b) admits a separate first-order family with non-constant forms at the cost 6ℓ_γ. Not
   in the proved code: it needs the first-order face table with L in its cost term, a scan over L per piece, and a
   selftest; a run would cost about what SEL1's scan costs (~100 CPU-s).
2. **ζ₁ from the order-2 ingredients.** The present ζ₁ was made from the evaluator's float letter-free parts; it lowers
   the corner (−0.033 on 𝔨_rec) and raises the node floor (+0.064). One made from the O2 enclosures in use (wdmkz with
   the O2 values) is a few CPU-seconds plus a rerun (~700 CPU-s).
3. **K_rec^r.** PORT-B's K_rec^r is one number for D^κ; enclosed per cover cell by its own lemma's ingredients it would
   lower the C₁^Γ factor directly. Not measured.
4. **The order-2 enclosures over the whole cover and on the query cells.** O2 covers the 9,817 cover cells with
   τ₁ ≥ u* − 0.15 (837 CPU-s); the rest keep the table, which is valid but does not set W. All 24,921 cells would cost
   about 2,100 CPU-s; on the query cells (`covq`) it gave −0.0045 for 317 CPU-s.
5. **A refinement aimed at the query's maximum.** refine_ent stops after four rounds because its target (the largest
   weighted piece bound) is not the query's corner; a refinement of the cover cells under the top query cells is
   worth at most the gap to the point floor (0.002).
6. **𝔥 → the leaf's 𝔰₁.** Admissible, worth ~5·10⁻⁵ decades on K_rec^r: not worth a new table.
7. **(1, D*) and (2, D*), and the proved choices at (2, D_A).** §6 measures (2, D_A)'s node part and its query; the
   new choices (O2, ζ₀) were run at (1, D_A) only. At (2, D_A) O2 needs about 1,950 CPU-s (22,893 cells within 0.02 of
   u*), and ζ₀ a rebuild of its zeta file (wdzeta.make_zeta0 is fixed to (1, D_A)'s node file and μ).
8. **The targets with W lowered, through H.** §5.5 applies WPH's relation; a rerun of WPH's `wnorm.py` with the lowest W
   (and with WPE's rates, at the leaf WPE's rule picks) would replace the relation by H's own numbers.

## 8. Files

All in S/wdec (S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad).

| file | md5 | what |
|---|---|---|
| wdproved.py | 937f1dcb | the proved code with the new switches (old settings = WPF); R-WPF fix in build |
| wdproved_v1.py | a187b67f | the first copy, = WPF's behaviour (kept) |
| wdrun2.py | a36c81e8 | variant runner: query, nodes, points, ref_steps, final_covq; WD_SEED picks the case |
| wdself2.py | 4a568e32 | selftests with negative controls (zeta_range, zeta_boxes, zeta0_cells, o2_cells, o2_contain, o2_cover, cover) |
| wdzeta.py | c6466004 | the zeta interpolants, their cell ranges and the patched cell bounds |
| wdmkz.py | 40e7c211 | writes the zeta files |
| wdingr.py | 4b6eef2c | float ingredients at nodes (zeta vertex values) |
| wdo2cov.py | 0bc6f0ba | per-cover-cell order-2 enclosures (O2) |
| wdnodes.py | 2289603a | base build, query and the proved code at the nodes |
| wdnm.py | f19a72e8 | the node model and the decomposition |
| wdev.py | 9beb3fb7 | the evaluator's node values rebuilt from its dump |
| wdz0.py | 758cc063 | nodal zeroth-order part under u0 rules |
| wdtargets.py | 20d4d35f | targets by WPH's relation |
| wdcount.py | a48109da | cover cells near u* per case |
| wpfrun.py | 62249a23 | WPF's runner, my copy with the R-WPF fix |
| wprov.py | d6aced61 | cases and dump paths |
| runN.sh | ae8646a7 | job wrapper (autogroup, oom, nice 19, one thread, free check, timeout, RUSAGE) |
| chain2A.sh | 07beb033 | the (2, D_A) chain |
| ev/levelM_wdec.py | ffc7df3e | the evaluator with the dump patch |
| ev/mkpatch_wdec.py | 5ff8b734 | the dump patch |
| ev/runW.sh | 0c99b7fe | the (1, D_A) evaluator run |
| ev/runW2A.sh | 149a1db7 | the (2, D_A) evaluator run |
| out/o2cov_s1_A_base.npz | 82557390 | O2 values on the 9,817 cover cells and the base cover (COVER file) |
| out/zeta0_t1e-06.npz | d254cb4c | zeta0 |
| out/zeta1_ev_lJ.npz | 175ebcdd | zeta1 |
| out/wdnm_base.json | 91bb82c8 | decomposition, (1, D_A) |
| out/wdnm_s2_base.json | dfc396b6 | decomposition, (2, D_A) |
| out/wdv_def.json | adf84901 | WPF's setting reproduced |
| out/wdv_q.json | b419fa36 | deep query |
| out/wdv_o2s1s0r.json | 6f92fa97 | O2 + forms on PORT-B's build, refined |
| out/wdv_z0cb.json | 93f8e608 | every new choice on the base cover |
| out/wdv_z0cbn1.json | 11f36f4e | the same without zeta1 |
| out/wdv_z0cbR.json | 3b3c61c2 | the lowest W at WPF's leaf |
| out/wdv_z0cbrc.json | 1ad7496b | the lowest W at RC7cr's leaf |
| out/wdv_defrc.json | 70d251c6 | WPF's setting at RC7cr's leaf |
| out/wdv_s2_def2.json | 897783f7 | (2, D_A): WPF reproduced, node floor |
| out/wdv_s2_q2deep.json | f501abff | (2, D_A): deep query |
| out/wdself2.json | a1d52448 | selftests |
| out/wdself2_o2_cover_o2_contain.json | f6ebad94 | selftests (O2 cover) |
| out/wdself2_cover.json | 993e0720 | selftest (COVER) |
| NOTES.md | 20d174e5 | working notes |

Logs: out/wdrun2_b1.log … b6.log, out/wdrun2_s2a.log, out/wdrun2_s2b.log, out/wdnodes_s*.log, out/wdnm_s2.log,
out/wdo2cov.log, ev/jw_s*_-2.0.log.
