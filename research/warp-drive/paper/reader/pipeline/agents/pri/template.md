# P-RI: the index-0 step of prop:iv6-1-1 (chapter 33), proved

This is a proof file for the coordinator. No file was written in chapters/ or crosswalk/, and none in proofs/ except
this one. Every old text below is copied from chapters/33-s14-constraint-damping.md at HEAD, after the P-T49 merge.
That file has md5 9571426c902bea231329690543c17455, and it is also the working-tree file. Each old text occurs in it
exactly once, and line numbers are those of that file. The texts were applied to scratch copies and checked there
(section 7).

## 1. Summary

**The gap.** The index-0 part of the proof of prop:iv6-1-1 moves the b-weight at r = 0 sector by sector. It reads the
change of index off thm:std-relative-index ([Mel93, Theorem 6.5]), which is stated for b-elliptic operators on a compact
manifold with boundary. At r = ∞ the operator is a scattering operator with radial sets, so the theorem does not cover
the step. The rewrite also closes two further points in the old text:
- Step (ii) asserts the Fredholm property at a weight β₁ that is root-free for one sector only. But the estimates of the
  chapter, and those of chapter 22, need a weight that is root-free for the whole indicial family.
- Steps (i) and (iii) need the rank of each root (the dimension of its formal solutions) to equal its multiplicity as a
  zero of the determinant of the sector's indicial matrix.

**The route: (iii).** It is route (i) as the paper already carries it out. Chapter 34 proves the relative index formula
that route (i) asks for. It does so for the transition face normal operator N_tf(P̂, e^(iθ)) of any P̂ satisfying
(H1)–(H2), on the spaces of thm:i-c-4-3.
- **lem:iii-f1-3-1 (Relative index).** For tf weights β_1 < β_2 < β_1 + 1, neither the real part of a root,
  ind(β_2) − ind(β_1) = dim F.
  - Its Steps 1–2 are the localisation at r = 0: a Mellin contour shift with residues, the formal solutions cut off near
    ztf, and a right inverse of the normal operator on a line.
  - It restricts to steps of width < 1. That is why formal solutions of the normal operator alone are enough, and no
    higher-order formal solutions are needed.
  - Its *Multiplicity* paragraph proves that the rank equals the order of vanishing of the determinant, on each isotypic
    block, by the Smith form over the ring of germs of holomorphic functions. This is the identity rank = ord det that
    the reader of P-G24b (R-P-G24b, M1 (β)) and the coordinator's note ask for. It is stated and proved there, in the
    generality needed here.
- **lem:iii-f1-2-4 (Roots in a strip, uniformly) and *Types and representations* (sec:iii-f1-1).** Together they reduce
  the count to the type-wise matrices, uniformly in a compact parameter set.
- **The proof of prop:iii-f1-3-3 (iii).** It deforms chapter 34's operator to the free operator, using the invariant
  G(τ) = ind_τ(β″) − Σ_π (n_π(τ, β″) − dim W_π). That argument never needs a weight below all roots.

The new text runs the same argument for □^C_b, with γ_C deformed to 0. As the coordinator's note asks, it combines this
with chapter 33's own counts, lem:iv4-1-3 (a) and prop:np-10-54 (i), which count the roots of P_0, P_l and p_(v) with
multiplicity. Every weight it uses is root-free for the whole indicial family. So the Fredholm property at every λ comes
directly from thm:i-c-4-3 (3).

**Options weighed.**
- **Route (i), written out in chapter 33.** This means a sector-wise Mellin lemma plus a companion-matrix or Smith-form
  count. It works, and I drafted it. But it duplicates lem:iii-f1-3-1, and it still needs a separate argument for the
  Fredholm property at weights that are root-free for one sector only. Section 3.6 describes the draft; it is not
  proposed.
- **Route (ii), a homotopy at fixed weight to an invertible model.** It fails as stated. As h⁻¹ runs from 0 to h_f⁻¹,
  the paper proves nothing about the roots at intermediate h. So it cannot exclude that a root of the sector crosses
  the fixed weight line during the deformation, which would break the Fredholm property. The invariant G is what makes
  the deformation work, and G needs the relative index formula.
- **Route (iii), the paper's own lemmas.** Chosen. Two texts change, no label is added, and no new Appendix A entry is
  needed.

**Not circular.**
- lem:iii-f1-3-1 and lem:iii-f1-2-4 are general lemmas. Their proofs use thm:i-c-4-3, lem:i-c-2-3 to lem:i-c-2-5,
  eq:i-c-2-1 and eq:i-c-2-2 (chapter 22), and the representation theory of SO(4) in sec:iii-f1-1 (with the type bases of
  chapter 30, eq:iii-a1-2-9). They use nothing of chapter 33.
- Chapter 34 uses chapter 33 (thm:iii-e-1-1 (4)) only in prop:iii-f1-3-3, not in these lemmas.
- Chapter 33 already cites chapter 34 (prop:iii-f1-2-3, sec:iii-f1-1, lem:iii-f-2-1).
- If the coordinator prefers no forward citation in a proof step, the "Weights" paragraph of sec:iii-f1-3, lem:iii-f1-2-4
  and lem:iii-f1-3-1 can move unchanged to chapter 22, after thm:i-c-4-3. That is an editorial choice; correctness does
  not need it.

## 2. The new chapter text

No new lemma is needed. The index-0 part of the proof of prop:iv6-1-1 becomes the text below; it ends the proof, so it
ends with ∎. The overview sentence of sec:iv6 now names the formula used. Section 4 gives the exact old and new texts.

```text
@@N0@@
```

## 3. Notes for the readers (not chapter text)

### 3.1 Each input, and why it applies

- **P̂_λ satisfies (H1)–(H2).** The proof of lem:iv4-1-6 gives both.
  - (H1) comes from the principal symbol of □_(g_b) ⊗ Id, as E^C has order 0.
  - (H2) comes from lem:iv4-1-2, whose proof, from prop:np-10-21 (i), holds for any value of the damping constant.
  - Only the statement "spectrum … all positive" of lem:iv4-1-2 uses γ_C > 0, and (H2) does not ask for it.
  - At λ = 0, P̂_0 is the spectral family of 2δGδ* = □_(g_b) on 1-forms.
- **N_tf(P̂_λ, ·).** This is lem:iv6-0-1 (d) and its proof.
  - N_tf is built from S_0 and N(P^(0)) only.
  - lem:iv4-1-2 gives these as λh⁻¹S̄ and the normal operator of the model with damping λh⁻¹.
  - thm:i-c-4-3 and lem:iii-f1-3-1 use only these data (first paragraph of sec:iii-f1-3).
- **The orders.** The free order is > −½ at R_in and < −½ at R_out.
  - The thresholds of P̂_λ are −½ + λh⁻¹(1 − e)(1 − v) at R_out and −½ − λh⁻¹(1 − e)(1 + v) at R_in. These are
    prop:np-10-21 (i) and eq:s14-theta-in with λh⁻¹ for h⁻¹.
  - So the order pair of lem:i-a-7-1 with the free thresholds is an admissible 𝗋_± for every P̂_λ: thm:i-c-4-3 (1),
    with θ ∈ {0, π} ⊂ Θ_±.
  - The constant 𝗋_mid < −½ is allowed in thm:i-c-4-3 (2), with I = {θ}.
  - With these orders the map of eq:iv6-1-1 is the map 𝒳_(tf,θ) → 𝒴_(tf,θ) of sec:i-c-4 at q = β. sec:iv6-4
    identifies the spaces for any such orders.
- **s = 2.** lem:iii-f1-3-1 asks s ∈ ℤ.
  - With s = 2, the Mellin transforms in its Steps 1–2 are taken of L²-functions, as eq:i-c-2-1 requires.
  - The choice costs nothing: the index of eq:iv6-1-1 does not depend on the admissible (s, ℓ, β), by the paragraph
    before "Index 0" in the proof of prop:iv6-1-1.
- **ind_λ(γ) is the ind of sec:iii-f1-3,** the index at q = 2 − γ, with tf weight γ.
  - lem:iii-f1-3-1 gives ind(β_2) − ind(β_1) = dim F.
  - dim F is the number of roots ι of I with β_1 < Re ι < β_2, with multiplicity. This is its last sentence: "when J is
    an indicial family as in lem:iii-f1-2-4, it is the multiplicity of −μ as a root of I on those components".
  - I_λ is such a family. It has the form of lem:i-c-2-4, by (H2) and eq:i-c-1-3. Its coefficients are affine in λ.
    It is SO(4)-equivariant on 1-forms in the Cartesian frame; lem:iii-f1-2-4 covers T* of ℝ^(1+4) explicitly.
- **W_π and the type-wise matrices.**
  - For 1-forms, *Types and representations* gives W_π = ℂ^k ⊗ π, with k = n_C = 2, 3, 3, 1, 1 at s0, s1, sl, v1, vl
    (sec:iii-f1-2). I_λ acts on it as N ⊗ Id_π.
  - At λ = 1, the map (A, B, C) ⊗ S ↦ A S dt + B S dr + C r dS from ℂ³ ⊗ ℋ_l is SO(4)-equivariant and injective, with
    image of dimension 3 dim π. So its image is W_π.
  - In that basis prop:np-10-12 (ii) gives N = N_l. Its determinant is det N_l = h⁻³P_l, as P_l := det(hN_l)
    (prop:np-10-12 (iii)).
  - Likewise for N_0, with det N_0 = h⁻²P_0.
  - 𝒱_l has two vector-type components, ((l + 1)/2, (l − 1)/2) and ((l − 1)/2, (l + 1)/2). Each has
    N = N_(v,l) = h⁻¹p_(v).
- **The count at λ = 1.** This is the coordinator's "combine with lem:iv4-1-3 (a)".
  - By lem:iv4-1-3 (a), no root has real part in [−100, 2). Here γ = 2 − β ∈ [−C_0, 2) ⊂ [−100, 2). So the roots with
    real part < γ are those with real part < −100.
  - prop:np-10-54 (i) counts them with multiplicity: two for P_0, three for P_l (l ≥ 1), and one for p_(v).
  - On W_π each is multiplied by dim π, which gives k dim π = dim W_π.
  - So every term of the sum is 0 at (1, 2 − β), and G(1, 2 − β) is the index sought.
- **The count at λ = 0.**
  - The free operator acts componentwise, so I_0(ι) = −(ι + d)(ι − d − 2) on H_d ⊗ ℂ⁵ (proof of prop:i-c-5-3).
  - W_π is the sum of its intersections with these invariant spaces, and the intersections are nonzero only for
    d ≥ d(π). So W_π carries dim W_π roots ≤ −d(π) and dim W_π roots ≥ d(π) + 2.
  - Type by type these are the roots of lem:iii-a1-2-3 on 1-forms. With the sign changed, they are those of
    lem:s14-tf-inputs (v).
  - For γ ∈ (0, 2) every term is 0.
  - ind_0(γ) = 0 by prop:i-c-5-3 and cor:i-c-5-2 (a): the free gap is (0, 2), and q = 2 − γ ∈ (0, 2).
- **Finiteness and continuity.**
  - lem:iii-f1-2-4 gives d_0, taken > X. Beyond it, no root on W_π meets {|Re ι| ≤ X}, for any λ.
  - The roots on each W_π depend continuously on λ: the determinant there has degree 2 dim W_π and leading coefficient
    (−1)^(dim W_π).
  - So the terms with d(π) ≥ d_0 vanish for all λ. And near any λ_0 there is one weight γ ∈ (−X, X) that is root-free
    for all λ near λ_0.
- **Local constancy of ind_λ(γ).**
  - The λ-dependent terms of N_tf(P̂_λ, e^(iθ)) are −2iσλh⁻¹ρS̄ (eq:iv6-0-2) and λh⁻¹ times the stationary part of
    𝓛_c (lem:s14-box-c).
  - The stationary part of 𝓛_c is a first-order operator. Its coefficients of order k are homogeneous of degree k − 2
    (lem:s14-tf-inputs (i)). So r² times it is a dilation-invariant element of Diff¹_b(X), and it lies in ρ²Diff¹_b.
  - Both terms map H^(s,(ℓ,q))_(sc,b) into H^(s−1,(ℓ+1,q−2))_(sc,b). At the scattering end, ρ²Diff¹_b ⊂ ρDiff¹_sc.
    Near r = 0, ρ = r⁻¹ lowers the b-weight by 1, and ρ² lowers it by 2.
  - So the domain does not depend on λ, and the family is affine in λ in operator norm.
  - A norm-continuous family of Fredholm operators has locally constant index. Chapters 20, 22 and 34 use this too.

### 3.2 What the new text replaces, and why the old steps could not be kept

- **Steps (i) and (iii).** The old text cites [Mel93, Theorem 6.5] outside its hypotheses. lem:iii-f1-3-1 replaces it.
- **Step (ii).** The old text claims the Fredholm property at β₁ "by the estimates above". There β₁ lies below all roots
  of one sector, for all h⁻¹.
  - Those estimates, like thm:i-c-4-3, need β − 2 not to be the real part of any root of the full family.
  - β₁ is not of that kind in general, since other sectors have roots all along the real axis.
  - The new text uses only weights that are root-free for the whole family, at each λ.
- **The counts.** The old counts "with multiplicity" (j = 2, 3, 1 per sector) left out the multiplicity dim π of the
  harmonics. This did not affect the conclusion, as the same factor occurs on both sides. The new count is per isotypic
  block, with the factor dim π explicit.

### 3.3 Two typographical repairs inside the rewritten sentence

The old sentence reads "that of [[lem:i-a-7-1]] with θ_in = 0 and S̄ = 0 for θ ∈ {0, π}, or r_mid for θ ∈ (0, π)".
- The threshold of lem:i-a-7-1 is ϑ_in, so the new sentence writes "ϑ_in = 0".
- The constant order of chapter 22 is 𝗋_mid (cor:i-c-5-2 (b)), so the new sentence writes "a constant 𝗋_mid < −½".

### 3.4 Effect on other items

- **lem:s14-tf-inputs (v).** Only the old step (iii) cited it. After the change no chapter cites it. It stays correct;
  the coordinator may keep it as a check of the λ = 0 count, or remove it.
- **thm:std-relative-index.** It stays in Appendix A. The overview sentence of sec:iv6 cites it as attribution: it is the
  formula for b-elliptic operators on compact manifolds with boundary. No proof step uses it.
- **The sector decomposition.** prop:iv6-1-1 no longer uses it, and no longer cites ch:s11.
  - Nothing else in chapter 33 depends on the removed sentences.
  - Elsewhere in the chapter, "sector" occurs only in lem:s14-tf-inputs (v) and, at line 2541, as an angular sector
    of σ.
- **P-G24b.** This file settles its §6.1 and its classification (c) of [Mel93, Theorem 6.5]. The citation
  [Hin26a, p. 91] in the old step (i) goes with it.

### 3.5 The coordinator's note

For route (i), the note asks for an identity: the rank of an indicial root equals the order of vanishing of the
determinant of the indicial family there. The note asks for it to be stated and proved in the paper, or quoted, and
combined with lem:iv4-1-3 (a).
- **The paper proves the identity.** It is the *Multiplicity* paragraph of the proof of lem:iii-f1-3-1.
  - On each isotypic block it writes J = E diag((ι − μ)^(k_i)) F′, the Smith form.
  - The space F_μ of formal solutions at μ then has dimension Σ k_i = ord_μ det J.
- **The localisation (α) of R-P-G24b M1** is Steps 1–3 of the same proof.
- **The new text** cites lem:iii-f1-3-1 for both. At λ = 1 it combines them with lem:iv4-1-3 (a) and
  prop:np-10-54 (i).
- So no Appendix A quotation is needed.

### 3.6 The self-contained alternative (drafted, not proposed)

The draft works in one sector, with coefficient space 𝔼 and indicial family J(μ) = −μ² + μa + b at r = 0.
1. **Formal solutions.** The space of formal solutions r^μ p(log r) at μ has dimension ord_μ det J. The reason: the
   companion matrix of the Euler system has characteristic polynomial (−1)^(dim 𝔼) det J, and the formal solutions at μ
   correspond to its generalised eigenspace.
2. **The domain.** For β − β₁ ≤ 1, the Mellin argument gives {u ∈ X_β₁ : Pu ∈ Y_β} = X_β ⊕ χF.
3. **The index.** An elementary computation then gives the relative index formula, given the Fredholm property at β₁. It
   uses two facts: Y_β is dense, so the range at β₁ meets Y_β in a subspace of the same codimension; and the domain is
   a finite-dimensional extension of X_β.
4. **The Fredholm property at β₁.** At a weight root-free for the sector only, it needs either a sector version of
   lem:i-c-2-6 or a detour through a weight that is root-free for the whole family.

All of this is lem:iii-f1-3-1 again, so it is not proposed.

## 4. Placement

### P-RI-1. The overview of sec:iv6 (lines 2168–2169)

Old (2 lines):

```text
@@OI@@
```

New (4 lines):

```text
@@NI@@
```

The next line is unchanged: "([[sec:iv6-2]]), by the arguments of [[sec:iv5]]; and the kernel argument of [Hin26a,
Section B.4] ([[sec:iv6-3]])."

### P-RI-2. prop:iv6-1-1, the index-0 part of the proof (lines 2394–2426)

Old (33 lines, from "*Index 0.*" to the end of the proof):

```text
@@O0@@
```

New (62 lines):

```text
@@N0@@
```

### Interplay with P-G24b and P-G1

**P-G24b.** None of its 43 old texts meets either old text above, so P-RI-1 and P-RI-2 apply in either order.
- Its T23–T29 end at line 2385, before the paragraph "So [[eq:iv6-1-1]] is Fredholm"; T30 starts at line 2455.
- A script confirmed this. It applied all 43 pairs of P-G24b to the HEAD chapter, with T41 in its variant for the current
  text. Afterwards each of the two old texts above still occurred exactly once, unchanged, and P-RI-1 and P-RI-2 applied
  as given.
- If P-G24b is merged, nothing here needs adjusting. The new text does not cite the "estimates above" at all: the
  Fredholm property at each λ comes from thm:i-c-4-3 (3).
- P-G24b §6.1 should be dropped, or marked as closed by this file.

**P-G1.** Its chapter-33 texts C33-1 to C33-20 do not meet these lines. The nearest is C33-19, in sec:iv6-2 ("give the
parameterised scaled bounded geometry ([[prop:np-10-65-a]]).", line 2429), after the end of the proof.

## 5. Appendix A

No new entry. thm:std-relative-index is kept, and is now cited only for attribution (P-RI-1).

## 6. Crosswalk

No label is added, so no row is added. The row of prop:iv6-1-1 (line 114 of crosswalk/33-s14-constraint-damping.tsv)
gets an extended note.

Old row:

```text
@@ROWOLD@@
```

New row (4 tab-separated fields):

```text
@@ROWNEW@@
```

## 7. Checks (on scratch copies)

**Scratch copy A** is in
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pri/tree/.
It holds the HEAD chapters/, crosswalk/, assemble.py and lint.py, and OUTLINE.md, which lint reads for the exported
labels.

Before:

    $ python3 lint.py --chapters
    chapters: 62 file(s), 4649 label(s) defined, 0 hit(s)
    $ python3 assemble.py --check
    labels 4649, computations cited 0, problems 0

After P-RI-1 and P-RI-2:

    $ python3 lint.py --chapters
    chapters: 62 file(s), 4649 label(s) defined, 0 hit(s)
    $ python3 assemble.py --check
    labels 4649, computations cited 0, problems 0
    $ python3 assemble.py && python3 lint.py --paper
    PAPER.md: 0 hit(s)

Lint gives the same result when OUTLINE.md is left out of the copy.

**Scratch copy B** is in …/scratchpad/pri/tree2/. It has all 43 texts of P-G24b applied, then P-RI-1 and P-RI-2:
- lint: 0 hits over 4665 labels;
- assemble: 0 problems;
- PAPER.md: 0 hits.

Further checks:
- **Old texts.** Each occurs exactly once in the HEAD chapter (md5 9571426c902bea231329690543c17455).
- **Line lengths.** No line of the assembled chapter 33 exceeds 121 characters, in copy A or in copy B. In the new texts,
  no line exceeds 121 characters even with every label replaced by "Proposition 33.123".
- **Typography.** No new line starts with "+ ", "- ", "* ", "> ", "#", "=", "|" or "<". There is no backslash, and no
  label is added or changed.
