# P-GRD21: writer's report (sec:tl5-hfchi; the forms of the leaves over the sphere)

Writer's report. One route holds and is drafted at both levels (N = 4 and N ≥ 6), and it pays almost nothing; the lever
that the measurement points to is not drafted.
- **(a), a leaf inequality for forms that vary over S³: proved and drafted.** The cost is the derivatives of the
  coefficients along the rotations, and at the operative weights it is negligible. But the gain is too: at the operative
  points the one family's face constants are already within 0.000–0.025 decade of their values at p alone. The upper
  figure (no family can do better) is +0.024 / +0.000 / +0.001 / +0.000 at level six and +0.025 / +0.001 / +0.000 /
  +0.000 at level four. G0v's price of the per-point condition factor (+0.15–0.21) used median ratios and is not reached.
- **(b), an ℓ² bound of the nonlinear part over the words: not drafted. It is the lever that pays.** Priced as
  hypothetical scalings, halving the nonlinear parts (43n)^½𝔵^z/(1 − 𝔵^z) of the 𝔩 gives +0.107 to +0.121 at level six.
  Removing them gives +0.191 to +0.378. What would be needed is stated in §1 (b).
- **(c), the diagonal entries in the recovery, and (d), the direction-resolved first-order step: not attempted.** (c)'s
  bound is attained as it stands. For both, what would be needed is stated in §1.
- **(e):** the localisation over the sphere is part of (a), and it is contained in (a)'s upper figure.
- **The optional level-four items:** not attempted.

**File:** research/warp-drive/paper/reader/proofs/P-GRD21.md, md5 e7d54c4d6c49fec91a68141c11f3ef04, 522 lines, copied
once.
- Base: HEAD cbceb504, chapter md5 431c1a7b, 9163 lines.
- Layout: chapter text 1–232 (12 labels), Placement 234–257, Comparison 259–507, crosswalk rows 509–522.
- Assembled numbering:
  - Section 57.36;
  - Lemmas 57.282 (lem:tl5-hfchi-leaf), 57.283 (lem:tl5-hfchi-face) and 57.284 (lem:tl5-hfchi-steps);
  - Definition 57.285;
  - Theorems 57.286 (thm:tl5-hfchi4, N = 4) and 57.287 (thm:tl5-hfchi, N ≥ 6);
  - Remark 57.288;
  - displays (57.201)–(57.204).
- Merged, the chapter has 9397 lines, and the section is 87:9166–9397.
- **Index χ, label prefix tl5-hfchi.**
  - Why no Latin letter: section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a and
    j, and l, h and ♯ are constant indices. b, i, m and o are free as section letters but not as indices: b is the word
    length, i and o index e_i, e_o and 𝔣₂^(o,j), 𝔣₂^(i,j), and m is the order in 𝔐^(m).
  - After the heading of sec:tl5-hf (87:3596), χ occurs only as the number χ(k) of sec:tl5-hfd (87:7145–7147, 87:7262).
    Before that heading it occurs in the null second fundamental forms (trχ, χ̂, χ̲).
  - No C₁^χ, C_S^χ, 𝔐_χ^(m), η_χ, A_χ, B_χ, Y_χ, S_F^χ, 𝔯^χ, ε^χ or 𝔨_rec^χ occurs (checked by grep). The labels are
    ASCII, so no Greek letter is a section letter.
  - Near-clashes a reader may flag: χ(k), about 2,000 lines earlier; A_χ and B_χ beside the background functions A, B.
    K′ for a second rotation is the existing use (lem:tl5-hf-sobolev).
  - New numbers: ℓ_ω, ℓ_(ωω) and C_(E,r)^χ(𝔶). Proof-local: ℓ_K, ℓ_(KK′), ψ_t, E_t, Ξ_K, Ξ_(KK′), Θ₀–Θ₂, y, y′. None
    occurs after 87:3596; ψ, Ξ and Θ do not occur there at all.
  - Avoided: ν (= μ^θ at level four), σ (Y_σ), τ (τ₁, τ₂), and 𝔡 and 𝔪, which are taken.
- **Drafts** in scratchpad/reader/pgrd21/:
  - src.md and chapter.md;
  - rest_template.md, comp.md, scope.md, numbers.md, open.md, rest.md and ptr.txt;
  - tools/ (adapted: merge.py, build.py, check.sh, numcheck.py and mkrest.py);
  - orig/ and tree/;
  - NOTES.md and P-GRD20_ff24220a.md.
- **Spot checks** in scratchpad/p21n/:
  - levelY.py, built by mkY.py from g0v/levelX.py, which is left untouched;
  - runY.sh and schedY.sh, the queues q*.txt and runs.done;
  - the printers prY.py and entY.py;
  - the records levelV_*_v{S,PT,X,X2,NL5,NL0,FKC}_w5.json and the logs y_*.log.

  No handoff note was needed.

## 1. What each candidate became

**(a) A leaf inequality for forms that vary over S³: proved and drafted; its ceiling is small.**
- **Where the constancy is used.**
  - lem:tl5-hft-leaf needs SO(4) to preserve h₀ (87:5785–5786), and lem:tl5-hfd-leaf needs it for its kernels
    (87:7120).
  - lem:tl5-hfj-forms applies eq:tl5-hfd-leaf once, on the leaf of p, with that leaf's numbers (87:8952).
  - Every other use of the form is pointwise: 𝔴₀(p), 𝔳₀ on the face and on S_a, and ℓ_γ.
- **The route** (lem:tl5-hfchi-leaf).
  - On the leaf of p, M rescales the slots along du, dv and S³ by α₀/α, β₀/β and ρ₀/ρ against a fixed form h₀, so that
    |MA|₀ = |A|_h.
  - The rotations preserve the three slot types, so ℒ_K(MA) = M(ℒ_K A + Ξ_K A), where Ξ_K multiplies each type by
    −Σ_i K log ξ_(t_i). The second derivatives bring Ξ_(KK′).
  - eq:tl5-hfd-leaf is applied to MA. The terms with Ξ are bounded against the words of the next shorter length, whose
    weights are 𝔶₀ against 𝔶₁, and 𝔶₁, 𝔶₀ against 1.
  - The factor is C_(E,r)^χ/C_(E,0) = 1 + sup (r²ℓ_ω²(𝔶₁/𝔶₀ + 4/𝔶₁) + (rℓ_(ωω) + r²ℓ_ω²)²/𝔶₀)^½.
  - Of the three costs the brief names, only the derivatives of the coefficients are needed. There is no comparison
    with the constant form and no covering.
  - At 𝔶 at s = 1 the excess squared is 5μr²ℓ_ω² + μ²(rℓ_(ωω) + r²ℓ_ω²)².
- **Regularity.** C² on the leaf of p; continuous on the face, with continuous ∂_v at fixed ω. Then ℓ_γ := max(0,
  −∂_v log α, −∂_v log β, −∂_v log ρ) is a function on the face (lem:tl5-hfchi-face).
- **The cost, computed.**
  - Forms fitted to the shape of the frame over the sphere of each leaf have ℓ_ω ≤ 0.82 and ℓ_(ωω) ≤ 6.7 over the four
    cases.
  - So C_(E,3)^χ/C_(E,0) − 1 ≤ 0.0095 and C_(E,2)^χ/C_(E,0) − 1 ≤ 0.0064 at the largest μ of the grids. For the word h
    (𝔶₀^h = tμ⁻²) the excess is 0.005–0.029 at t = 0.01.
  - ℓ_γ ≤ 0.40 (seed 1 D*; 0.015–0.09 elsewhere).
- **What it can reach (proved, rem:tl5-hfchi-what).** No family gives a constant with a supremum over the face below the
  one formed with the value at p alone of the function under the supremum, with p's form, ℓ_γ = 0 and C_(E,0).
  𝔴₀(p)𝔳₀(p) is at least the least condition number at p against the diagonal forms. That least condition number is
  attained by the seed shape (computed); what remains is the squashing P, Q of the leaves and the shift b̂.
- **Why the gain is small (computed).** The upper figure replaces every first-order constant of the one family, and
  C_S^(f,j), C_S^(h,j) and C_S^l, by its point value. At the headline's operative points this lowers:
  - the entry by 0.024 / 0.000 / 0.001 / 0.000 at level six;
  - 𝔨_rec^j by 0.025 / 0.001 / 0.000 / 0.000 at level four.

  So the suprema already sit at p, and the per-face forms already fit the frame there.
- **G0v's price is not reached.** G0v §G0v.4 priced the factor at +0.150 / +0.147 / +0.206 / +0.202 (L6) and +0.137 /
  +0.064 / +0.206 / +0.203 (L4). That price scaled C₁ by (κ_point/κ_face)³ formed from medians, which is not the ratio
  at the operative point.

**(b) An ℓ² bound of the nonlinear part over the words: not drafted; what would be needed.**
- **Where the 43^½ comes from.** It is the Euclidean norm over the 43n pairs of a bound uniform in the pair (87:6754).
- **That bound** is (1 − 𝔰₁^v)⁻¹|𝔑′_C| ≤ 𝔵^z(2μ^(−(|C|+1)/2)𝒥_g + 𝔐) of lem:tl5-hfz-words (b) (87:6522). Behind it is
  the one-word bound |ℒ^I N(h) − H D̂²Ψ_I| ≤ 𝔠_(|I|)𝔰𝔧 (eq:tl5-hf-g, 87:4259), with 𝔧 ≤ 2𝒥₁ + M₂ formed over all
  words (87:4338), and its graded forms (lem:tl5-hfg-products, 87:5197, and after).
- **Where it enters:** 𝔩_D and 𝔩_J (87:6659–6660), and for ΓB with 43^½𝔨_Γ^υ/K_♯^υ.
- **What would be needed.** A bound of (Σ_(J,B) 𝔬_J²|𝔑′_(JB)|²)^½ by a constant times 𝒥_g and the ℓ² norm of the
  family's second derivatives, with the constant not growing with the count. That is, the products of 𝔑′_C written over
  the family: each monomial is a factor at the point times a subword, counted by how many pairs share that subword. The
  quasilinear H D̂²Ψ_C would be absorbed in ℓ² directly.
- **Worth (prices, computed; not bounds).**
  - Level six: parts × ½ +0.121 / +0.118 / +0.107 / +0.116; parts × 0 +0.231 / +0.191 / +0.331 / +0.378. At × 0 the
    entry falls 0.33–0.41 and C_P⁰ then leads in D_A.
  - Level four: × ½ +0.037 / +0.039 / +0.063 / +0.100; × 0 +0.037 / +0.088 / +0.289 / +0.315. At seed 2 D* the optimum
    is at the end of its μ grid.

**(c) The diagonal entries in the recovery: does not hold as it stands (P-GRD19 confirmed).**
- G ≤ 2X − ξ₀² − ξ₁² + (1 − 𝔥)⁻²(ξ₀ + √3ξ₁ + √2𝔥X^½)² (87:8308–8309) is maximal at ξ₀² = X_T, ξ₁² = X_R.
- **What would be needed:** D̂²Ψ(0, 0) = x_T(F₀) and D̂²Ψ(j, j) = x_j(F_j) (87:8295–8296) bounded apart, that is face
  energies of D̂_(E₀)ℒ_TΨ and D̂_(f_j)ℒ_KΨ by direction. P₁ does split by direction (87:8651–8652), but the bracket does
  not keep the directions apart; that is (d).

**(d) The direction-resolved step: not attempted.** What would be needed:
- (i) |D̂_(∂_γ)B| kept in place of |∂_γ||D̂B| (87:8597, 87:7321).
- (ii) A recovery of D̂²Ψ(∂_γ, ·) at the face points.
  - Its columns 0 and j are |T|⁻¹D̂_(∂_γ)ℒ_TΨ and Σc^ab_j D̂_(∂_γ)ℒ_(K_ab)Ψ up to the 𝔷 terms (87:8295–8296).
  - These are bounded with 𝔨₁ (87:8654–8656, 87:4176–4177) in place of |∂_γ|²𝔨₂′ (87:6650).
  - Only column 1 (D̂²Ψ(1, 0), D̂²Ψ(1, 1) and the trace) keeps 𝔨₂′.
- (iii) lem:tl5-hfp-words, the 𝔄 couplings and the nonlinear part in that form.

Not priced.

**(e) Found on the way.**
- **The localisation over the sphere.** It is a factor λ² of the form over the leaf of p (rem:tl5-hfchi-what), and it is
  contained in (a)'s upper figure.
- **Fitting the scale too loses.**
  - Fitting the form's scale to the frame at each point (S) gives up a weight that constant forms take for nothing: the
    growth of the frame towards p (𝔴₀(p)𝔳₀(q) carries the ratio of the frame at q to the frame at p).
  - S at level four: −0.067 / −0.003 / −0.062 / −0.002, with C_P⁰ rising by 0.08–0.30 (computed).

**The level-four items** (S_F or 𝔨_B at seed 2 D_A; the ϱ coefficient in ε at seed 2 D*): not attempted, as no route was
found that was cheap and fully provable.

**What was proved (the chapter text):**
- **lem:tl5-hfchi-leaf:** the leaf inequality for α²du² + β²dv² + ρ²γ₀ with α, β, ρ C² on the leaf, every rank and all
  weights, at C_(E,r)^χ(𝔶).
- **lem:tl5-hfchi-face** (a), (b): the transport with forms over the face, at the cost 2rℓ_γ, with C_(E,r)^χ(𝔶)(p).
- **lem:tl5-hfchi-steps:** both orders of step with two families over each face, equal to index j for forms of v alone.
- **def:tl5-hfchi-constants**, **thm:tl5-hfchi4** (N = 4, route (𝔰)) and **thm:tl5-hfchi** (N ≥ 6, either route).

## 2. Containment, checks, crosswalk

**Labels (12):** sec:tl5-hfchi, lem:tl5-hfchi-leaf, eq:tl5-hfchi-leaf, lem:tl5-hfchi-face, lem:tl5-hfchi-steps,
def:tl5-hfchi-constants, eq:tl5-hfchi-constants, thm:tl5-hfchi4, eq:tl5-hfchi-closing4, thm:tl5-hfchi,
eq:tl5-hfchi-closing, rem:tl5-hfchi-what.

**Containment.** Take forms that depend on v alone along the curves (P-GRD20's families), with the same υ, 𝔲₀, 𝔲₁ and
𝔫. Then the theorems contain the old ones with equality.
- On the leaf of p, ℓ_ω = ℓ_(ωω) = 0, so C_(E,r)^χ = C_(E,0) and eq:tl5-hfchi-leaf is eq:tl5-hfd-leaf.
- lem:tl5-hfchi-face is then lem:tl5-hfj-forms.
- lem:tl5-hfchi-steps then gives every replaced constant equal to its index-j counterpart. So ε^χ = ε^j, η_χ = η_j, A_χ
  = A_j, B_χ = B_j, Y_χ = Y_j and 𝔰_*^χ = 𝔰_*^j (the last claims of both theorems).
- So the hypotheses of thm:tl5-hfj4 and thm:tl5-hfj are those of the new theorems.
- No earlier text is edited, so the present closing conditions stay valid.
- Both levels are kept, with the routes and υ ranges of sec:tl5-hfj.

**Checks** (fresh scratch tree from cbceb504, section merged):
- `lint.py --chapters`: 62 files, 5406 labels, 0 hits.
- `assemble.py --check`: 0 problems.
- In-memory check: `[] 0`.
- Numbering: 0 of the 5,394 existing numbers change; 12 are added.
- Lines:
  - chapter text at most 120 characters, also with every label resolved;
  - the notes at most 121, apart from the crosswalk rows;
  - no wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|";
  - no file or program names in the chapter text.
- Merged lines 9166–9397 equal P:1–232 byte for byte, and lines 1–9163 are unchanged.
- Pointer line: 108 characters, 97 resolved:

  "[[sec:tl5-hfchi]] lets the forms of the leaves vary over the sphere ([[thm:tl5-hfchi4]], [[thm:tl5-hfchi]])."

  Resolved: "Section 57.36 lets the forms of the leaves vary over the sphere (Theorem 57.286, Theorem 57.287)."
- Crosswalk: 12 rows, ASCII, 4-space indent, 4 tab-separated columns, each at its label's line.

**Crosswalk rows** (P-GRD21.md@PENDING:<line>):

| label | line |
|---|---|
| sec:tl5-hfchi | 1 |
| lem:tl5-hfchi-leaf | 28 |
| eq:tl5-hfchi-leaf | 43 |
| lem:tl5-hfchi-face | 78 |
| lem:tl5-hfchi-steps | 110 |
| def:tl5-hfchi-constants | 137 |
| eq:tl5-hfchi-constants | 153 |
| thm:tl5-hfchi4 | 155 |
| eq:tl5-hfchi-closing4 | 161 |
| thm:tl5-hfchi | 182 |
| eq:tl5-hfchi-closing | 189 |
| rem:tl5-hfchi-what | 211 |

## 3. Gains

**How they were computed** (my runs, computed):
- a patched copy of G0v's program, at nice 19, two at a time;
- G0v's three-value μ grids and headline settings: one family, L per face, the face density, 𝔫 by w = ½, G0u's 𝔲₀ and
  𝔲₁ rules, and 𝔶 at s = 1;
- switched off, it reproduces G0v's headline exactly in every rule key (seed 1 D_A, both levels: −20.963, −28.006);
- costs taken in full: ℓ_γ at each point, in 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ, and the leaf factor at its largest value over
  the faces at the largest μ.

**Assumption: every supremum at one point.** These are gains of runs at the parameters named. They are not bounds at
other choices.

The gains are on G0v's headline: −28.006 / −25.762 / −36.850 / −32.345 (L6) and −20.963 / −19.744 / −28.164 / −25.009
(L4).

| | seed 1, D_A | seed 2, D_A | seed 1, D* | seed 2, D* |
|---|---|---|---|---|
| **L6, upper figure (point values)** | **+0.024** | **+0.000** | **+0.001** | **+0.000** |
| L6, X2 (per-face forms × the seed shape over each leaf; the theorems' family) | +0.010 | −0.001 | −0.003 | −0.002 |
| L6, X1 (ρ fitted too) | +0.002 | −0.001 | −0.011 | −0.002 |
| **L4, upper figure** | **+0.025** | **+0.001** | **+0.000** | **+0.000** |
| L4, X2 | +0.009 | −0.001 | −0.004 | −0.003 |
| L4, X1 | −0.001 | −0.001 | −0.013 | −0.004 |
| L4, S (seed form at each point, scale included) | −0.067 | −0.003 | −0.062 | −0.002 |
| price (b): L6, the nonlinear parts × ½ | +0.121 | +0.118 | +0.107 | +0.116 |
| price (b): L6, × 0 | +0.231 | +0.191 | +0.331 | +0.378 |
| price (b): L4, × ½ | +0.037 | +0.039 | +0.063 | +0.100 |
| price (b): L4, × 0 | +0.037 | +0.088 | +0.289 | +0.315 |

- **Negative X figures** are a uniform choice of the new family on every face. The old family remains a choice, so the
  theorems give at least the better of the headline and X2 (deduced).
- **In the upper figure C_P⁰ falls by 0.17–0.19 in D_A**, mostly through the localisation along the curves (deduced),
  which sec:tl5-hfj's zeroth-order forms already allow. It does not reach the target while the entry leads.
- **Per-point condition numbers** (min / median / 90 % / largest, computed): 1.000 / 1.007 / 1.059 / 1.161, 1.000 /
  1.002 / 1.015 / 1.069, 1.000 / 1.021 / 1.223 / 1.581 and 1.000 / 1.006 / 1.059 / 1.204.

## 4. What is left open

- **(b)**, the lever that pays: the products of 𝔑′_C over a family of words in ℓ², as in §1 (b).
- **(c) and (d)** as stated in §1.
- **Forms of non-diagonal type** (a general leaf part, or a du dx term) would remove P, Q and b̂ as well. They would
  need a general M and a general ℓ_γ. Their extra gain at p is at most the factor κ(p)^r of the point's remaining
  condition number, 1.002³–1.021³ (0.003–0.027 decade) at the medians; not measured at the operative points.
- **The level-four items** of the brief.
- **For the evaluator:**
  - at the parameters named, nothing in sec:tl5-hfchi gives more than its upper figure;
  - after the entry falls, the next ceiling at level six in D_A is C_P⁰, which sec:tl5-hfj's zeroth-order forms lower
    (G0v §G0v.4).

No repository file other than proofs/P-GRD21.md was written, and nothing was committed. Only my own jobs, under
scratchpad/p21n/, were started, at nice 19 and at most two at a time. Every job took under 10 minutes, no background
command (schedulers and wait loops) ran past about 45 minutes, and nothing was killed. g0v/ and p20n/ were not touched:
g0v/levelX.py was read and copied, as were its runner, scheduler and printers. No process of anyone else was touched;
PID 15912 was not seen running.
