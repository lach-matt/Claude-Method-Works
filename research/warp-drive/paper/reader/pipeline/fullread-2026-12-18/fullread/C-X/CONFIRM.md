# C-X: confirming read of RR45-M1 (Step 10 of the proof of thm:class-stability)

Reader's edition, chapter `81-class-system.md` (Ch 51). Nothing in the repository was edited. Only the paper's own
chapters and the scratchpad patch sets were read. No file under method/, drive/, extracted/ or recovered/ was read.

## Inputs

| input | md5 |
|---|---|
| chapters/81-class-system.md (2536 lines) | 71e1dd94224011717ea238b377a534eb |
| chapters/82-vlasov.md | c37740b883dd126f45868d525e5ff208 |
| chapters/83-localised-data.md | 68354adc351ffbe441295f0a5c702c6d |
| RR45/patches.final.json (6 entries) | 8ab997d68f15365ee5e061ea680d1c20 |
| RR48/patches.final.json (7 entries) | 1a86b6ae9f5f5e80b8b49451df893042 |
| R2-V/xunit.json (2 entries) | ad3730b0b0f88503aceb00448f3fa59e |
| R2-X/REVIEW.md | 4d813e089994adcd70df9eec6eb5dd91 |
| chkpatch.py | 8599f6fdf09ba180dce610dcb25cd827 |

The checks ran under `python3` 3.13.18, with sympy 1.14.0 and mpmath 1.3.0. The `python3.11` here has no sympy.

## Verdict: CONFIRMED WITH CHANGES

As submitted, RR45-M1 settles three of the five questions: the partition blend, the use of U′, and a "δ1, ε small"
order with no circularity. One step, however, fails at a class of points that the theorem needs. These are points near
the axis points of an adapted boundary B **of the same family** A = A(B).

At those points the patch says that "the arc of U′ … lies in Ω_U as in Step 6". That is false. B_U is a leaf of U, and
it is not a level set of u_A until Δ_A = 0. A level set of u_A (an arc of U′) can therefore cross B_U between the axis
and the point. The arc then leaves Ω_U. Outside Ω_U the extension of p_A is not shown to be closed, so σ_A[U′] at the
point is not the shear of the true level set. As a result the display, with the middle term read through U′, is not the
defect equation there.

The case is live in cor:class-two-dust. Its inner boundary {R = a} is adapted to the ingoing family. The ingoing tube
{v_start − η ≤ v ≤ v_end + η} ∩ Ω₂ meets that sphere, and c_B(τ) = τ + a sweeps the packet's levels. The energy of Δ_A
is therefore needed at exactly these points.

The repair keeps the patch's structure and is set out below. It is `C-X/patches.final.json`: the RR45 set with
RR45-M1's `new` rewritten, its `old` extended to the end of the proof ("… so Δ_A = 0. ∎"), and one new entry, RR45-M1-s6,
for Step 6. It **replaces** RR45/patches.final.json. It does not go on top of it.

## Reasons, step by step

### 1. Is the tube in {ζ_A = 1}?

**As submitted: yes, but only away from the same-family boundary points.** L_A collected the points within δ1 of
T(S_A). 𝒯′_A then lies within C(δ1 + ε) of 𝒯̊_A, and ζ_A = 1 on a fixed neighbourhood of 𝒯̊_A.

That tube does not contain the whole set Σ_τ ∩ Ω_U ∩ 𝒰_(4δ_*)(z_B(τ)) near a same-family point z_B(τ). The arcs that the
near-B comparison needs (item 2) run through that set. Its points lie near 𝒦̊_B, the past P̊_A-curves through B's axis
points. They do not lie near T(S_A).

**Repair, in Step 6.** ζ_A = 1 also on a neighbourhood of 𝒦̊_B. This is consistent, for three reasons:

- The curves of 𝒦̊_B run in the axes, because the flow of P̊_A keeps them.
- They run in Ω by def:class-admissible (c), and they meet no other lateral component. At such a component a future
  causal vector points out of Ω, by def:class-admissible (b).
- 𝒦̊_B is compact, so it lies at a positive distance from every other component. Each r_(B′) can then be taken small
  enough that 𝒰_(r_(B′)) misses 𝒦̊_B.

**Repair, in Step 10.** L_A now also takes the leaves within δ1 of 𝒦̊_B ∩ Σ_τ0. So 𝒯′_A lies within C(δ1 + ε) of
𝒯̊_A ∪ 𝒦̊_B, which is inside {ζ_A = 1}.

The step from the axis point of z_B(τ)'s leaf to 𝒦̊_B uses |z_B − z̊_B| ≤ Cε (def:class-adapted). It also uses the
Lipschitz flow, which puts the P_A-curve through z_B(τ) within Cε of the P̊_A-curve.

### 2. Is the tube arc-closed?

**Not as submitted.** The checks/sliver.py script computes this exactly in the flat model with B_U: z = z_B + a r²,
Ω_U = {z < z_B + a r²} and level sets z = c + b r². In that model:

- A point x lies in Ω_U and has an arc that leaves Ω_U exactly when z_B + b r² ≤ z < z_B + a r².
- This set has width (a − b) r² and area (a − b) δ³/3 over 0 < r < δ.
- It is nonempty exactly when a > b. The sign of a − b is the sign of a quantity in Δ_A, so it cannot be excluded.
- Example: a = 2, b = 1, z_B = 0, x = (3/200, 1/10).
  - x lies in Ω_U.
  - Its level set meets the axis at c = 1/200 > z_B, which is outside Ω_U.
  - The level set crosses B_U at r = √2/20 < 1/10.
- The arc of U through x is a leaf of the same foliation as B_U, so it never crosses B_U.

**Repair.** The repair splits the near-axis region into two regimes.

- **Near z_B(τ).** Take O_B := Σ_τ ∩ Ω_U ∩ 𝒰_(4δ_*)(z_B(τ)).
  - O_B ⊂ E_τ := 𝒯′_A ∩ Σ_τ. The past P_A-curve stays in Ω_U, and it lands on a leaf of u_A whose axis point is within
    C(δ_* + ε) of 𝒦̊_B ∩ Σ_τ0, so in L_A.
  - The arcs **of U** through O_B ∩ 𝒰_(2δ_*) lie in 𝒰_(4δ_*) by lem:class-leaf-states (a), and in Ω_U by Step 6's
    argument for the leaves of U near B_U. So they lie in O_B.
- **Elsewhere within δ_* of the axes.** The arcs **of U′** are used, as the patch had it.
  - Such an arc stays within Cδ_*² in z, so it is more than δ_*/2 from every z_B(τ).
  - B_U meets {|y| < δ_*} within C_L δ_*² + Cε of the z_B(τ).
  - So the arc meets no adapted boundary of family A. As in Step 6, it meets no other lateral boundary either.
  - The flow argument puts it in E_τ.

### 3. Are the hypotheses of lem:class-leaf-states (c) met?

**Far regime.** (c) is applied with U′ in the first slot and D = E_τ.

| hypothesis | how it is met |
|---|---|
| G-invariance of E_τ | the flow of P_A commutes with K2: [P_A, K2] = 0 |
| arcs of the first slot through E_τ ∩ 𝒰_(δ_*) lie in E_τ | item 2 |
| U′ lies in the ball 𝔅′ of lem:class-leaf-differences, with bounds (M, c) | 𝒩_k controls div_g P_A at order k − 1 |
| δ_* ≤ r_1/2 | 4δ_* ≤ r_1 |

Where the arc of U′ lies in Ω_U away from the lateral boundary, it is the level set of u_A by the uniqueness in
lem:class-volterra. So σ_A[U′] = σ_u, the true level-set shear, and the bound is the one the display needs.

**Near-B regime.** (c) cannot be applied with U′ there, because its arcs are not in the set. The patch compares σ_A[U]
with σ_u along the arcs of U instead. It uses the slope field of the level sets, ς := −p_A(∂_r)/p_A(∂_z), and sets
w(r) := ς(r, ĥ(r)) and q := ĥ′ − w. The level sets solve (r h′)′ = G_(U′)(r, h, h′). From this,

  (r q)′ = G_U(r, ĥ, ĥ′) − G_(U′)(r, ĥ, w) − r ∂_z ς · q,

with q(0) = 0, |ς| ≤ C r and |∂_z ς| ≤ C.

checks/slope_identity.py verifies this identity in four ways:

1. Symbolically, for undetermined G_U, G_V, h and ς.
2. Exactly, for an explicit slope field and arc.
3. Numerically, at 30 digits, that a solved level set of the explicit field obeys the leaf equation.
4. Numerically, that the bound |r q| ≤ e^(K r) ∫|F| holds.

With the first two terms of (b)'s proof this gives eq:class-leaf-pointwise for σ_A[U] − σ_u, with f = |Δ_A| on the arc
of U. The proof of (c) then gives the L² bound on O_B ∩ 𝒰_(2δ_*) by ‖Δ_A‖ on O_B.

### 4. Does the partition-blend clause cover every point with 0 < ζ_A < 1?

**Yes, as submitted, and it is kept verbatim.** Wherever Step 6's partition uses the off-axes right side, P_A(Δ_A) is the
weighted combination of the display and eq:class-defect. The coefficient of Δ_A in the latter is bounded there. Points
with 0 < ζ_A < 1 lie outside 𝒯′_A in any case, because 𝒯′_A ⊂ {ζ_A = 1}. They enter only through that combination, so
the clause covers them.

### 5. Is "δ1 and ε small" free of a circular choice of constants?

**Yes, but the order was implicit, and the repair states it.** The middle term must vanish outside the δ_*-neighbourhood
of the axes, and L_A must hold every leaf that an arc through 𝒰_(δ_*) can reach. So δ_* has to be fixed after δ1, which
the submitted text left unsaid. The revised text fixes this order:

1. ζ_A, with 𝒦̊_B and the r_B.
2. δ1, which depends only on ů and the cut-offs.
3. δ_* of Step 6, with 4δ_* e^(L(τ1 − τ0)) ≤ δ1, 8δ_* ≤ δ_B and 4δ_* ≤ r_1.
4. ε.

L depends only on ů for ε small, and r_1 depends only on the bounds (M, c). Nothing chosen later feeds back into a
constant chosen earlier.

### 6. Notation

The submitted text named the slice set D := 𝒯′_A ∩ Σ_τ. That clashes with the gauge vector D in "g(∇_(P_A)D, P_A)" and in
"the energy of (D, Δ_A)" a few lines below. The repair renames the set E_τ. It also defines σ_A[□_g u_A] as the planar
shear σ_u of the level sets of u_A (eq:class-shear-leaf), so the display holds by definition wherever p_A = du_A. The
identification with σ_A[U′] is then a lemma used only in the far regime.

## The changes (C-X/patches.final.json, 7 entries)

| id | file | change |
|---|---|---|
| RR45-M1 | 81-class-system.md | Step 10 near the axes rewritten, as in items 1 to 6. Its old string now runs to "… so Δ_A = 0. ∎". |
| RR45-M1-s6 | 81-class-system.md | new: Step 6 "union of leaves of u_(A′). By (H2′) the leaves used at points of the domain lie in its closure." becomes "contains, with each of its points near the axes, the arc used there", plus the definition of 𝒦̊_B, the reason it misses the other components, and ζ_A = 1 near it |
| RR45-m1, m2, n1, n2, r2-1 | 81 / 83 | unchanged from RR45 |

**Checks run:**

- chkpatch reports "7 patches, 0 bad". Every old string occurs once, and every touched line is 120 characters or fewer.
- No continuation line of a new string starts with |, =, -, +, *, >, − or "N.".
- The new strings contain no file name, program name or code.
- The patched chapter has 112 lines over 120 code points; the original has 113. None of the 112 is a line that a patch
  touches. The one removed is RR45-n1's line.

## Later uses of thm:class-stability and Step 10

- **Ch 52 (82-vlasov, ~2190–2232).** It cites "the sets of Step 10" abstractly, and its Step 6 list of cut-off
  conditions. The new condition, ζ_A = 1 near 𝒦̊_B, can always be met:
  - Labels carry no adapted boundary of their own family.
  - For the families, the argument of item 1 uses only def:class-admissible.
  - No change is needed.
- **Ch 53 (83-localised-data, Step 6 ~4537–4545).** It uses the display and the blend with its own shell argument. Its
  face sections are leaves of both U and U′, so no sliver arises there. It is consistent with the revised Step 10 and
  needs no change.
- **cor:class-two-dust.** It verifies only the theorem's hypotheses: (H1), (H2′) and spacelike lateral boundaries with
  Ω₂ to the past. The new Step 6 property is derived from def:class-admissible, which lem:two-dust-domain (b), (c) give,
  so no hypothesis is added.
- **Front matter, 03-theorems:374 and 90-scope:195.** These are statement-level. The statement of thm:class-stability is
  unchanged, so they are unaffected.

## The other five patches

**RR45-r2-1 (83:3259)** still matches the new Step 10. Its wording reads: "a region on which ζ_A equals 1 and which
contains, with each of its points near the axis, the arc of the leaf through that point from the axis". This is the
property the revised tube has: arcs of U near z_B(τ), arcs of U′ elsewhere.

**RR45-m1 (81:2070), m2 (2201), n1 (2065) and n2 (1681)** were re-read in context. They are correct as written, and they
agree with R2-X's review.

**RR48 and R2-V do not conflict.** checks/overlap.py applies C-X (in place of RR45), RR48 and R2-V jointly, in both
orders:

- Every old string is unique in the originals.
- 0 overlapping spans.
- No new string recreates another set's old string.
- RR45-r2-1 (83:3259) and RR48-r2-2 (83:3237) are different remarks.
- RR48-x1 and x2 (83:1210, 1212) are far from every RR45 site.

## Confidence

| claim | confidence |
|---|---|
| The gap: U′-arcs crossing B_U near same-family boundary points, live in cor:class-two-dust | ≈ 0.9 |
| The repair closes it | ≈ 0.7 |

Three places carry the residual risk:

1. The near-B pointwise bound reuses only the first two terms of (b)'s proof, with w in place of the U′-leaf slope. The
   reuse holds because the identity has the same structure and q(0) = 0. I checked the identity, not a full re-run of
   that proof.
2. "B_U meets {|y| < δ_*} within C_L δ_*² + Cε of z_B(τ)" uses def:class-adapted's C_L for the leaves of the states
   near ů.
3. The new Step 6 sentence reads "another component B′" as covering the non-adapted components too.

## Files written (C-X/)

| file | purpose |
|---|---|
| patches.final.json | the corrected set, which replaces RR45's |
| CONFIRM.md | this file |
| checks/apply.py | applies a set to copies of the chapters |
| checks/build_patch.py | builds patches.final.json: wraps, and asserts the line rules |
| checks/overlap.py | joint application with RR48 and R2-V |
| checks/sliver.py | exact sliver-point model and example |
| checks/slope_identity.py | the comparison identity: symbolic, exact, numeric |
| patched/ | RR45 as submitted, applied |
| patched2/ | C-X applied: 81-class-system.md has md5 3dad270fede4b5168bb3daeb4b74ad9e, 83-localised-data.md has md5 1f99036b3e6d28c81010a5e42c2f8732 |
