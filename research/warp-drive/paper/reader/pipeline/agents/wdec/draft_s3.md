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
formed with 𝔥 = 𝔰₁^Ξ, and (c) every number through which 𝔰₁^Ξ enters — 𝔨_♯, K_♯^υ, K_rec^r, 𝔷₁^υ, 𝔷₂^υ, 𝔨_Γ^υ among them — is
nondecreasing in it; the rec lemmas are applied under |H| ≤ 𝔥 ((i), 9998–10005). So any 𝔥 at or above the leaf's 𝔰₁
gives upper bounds of the numbers formed with 𝔰₁: admissible and conservative.
- PORT-B's 𝔥 = 2·10⁻⁴ covers both leaves (𝔰₁ = 1.16365·10⁻⁴ at WPF's, 9.6907·10⁻⁵ at RC7cr's). Lowering it to the
  leaf's 𝔰₁ is admissible and worth ~5·10⁻⁵ decades on K_rec^r: from PORT-B's own exact-rational constants,
  𝔨_♯² = 5.0027324 at 2·10⁻⁴ and 5.0015895 at 1.16365·10⁻⁴, 𝔨_tr² = 1.000542 and 1.000315. Not worth a new table.
- The evaluator's HMAX = 7.49989·10⁻⁴ is above 𝔰₁ and so conservative: it raises the record's K_rec^r by ≤ 3·10⁻⁴
  decades through 𝔥 (𝔨_♯² 5.010257, 𝔨_tr² 1.002033). Its K(υ) form, a per-node υ from a grid, adds the rest of the
  +0.0056 in §2.3. Neither lowers the record, so there is no finding against it here.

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
