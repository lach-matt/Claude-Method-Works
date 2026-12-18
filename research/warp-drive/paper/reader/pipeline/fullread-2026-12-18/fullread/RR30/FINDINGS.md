# RR30 — Chapter 36 (Base points near b₀), referee findings

## Header

- Unit: RR30, Ch 36, P/chapters/44-s25-base-points.md, lines 1–737 (all read, in order; 736 newline-terminated
  lines plus a last line without newline), md5 dee0fdc336d336e6be2de3e7542d56b8.
- Brief: BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- Other chapter files read, only at the cited statements (md5, ranges):
  - 38a-s25a-base-points.md cf10b6ae231cd44af94c7582ce366055: 30–169 (def:s25-at-b, lem:iii-i15-1-1 (P1)–(P5),
    lem:s25a-ball, rem:iii-i15-1-2, prop:iii-i2-5-1-b).
  - 38-s19-forward-cone.md 98731dd841f9f16ad443bba00224aa8c: 422–440 (lem:iii-i-3-6).
  - 39-s20-boost.md 88a5dd79d57c49dc11cd5a6132b57029: 100–160 (lem:s20-rows, lem:s20-injective); 986–1090
    (prop:iii-i5-2-1 and its proof, the a_v1 term).
  - 40-s21-parameters.md 5d16c47e351684da58bfcbf1174e9a54: 449–470 (lem:iii-i15-2-11); 707–766 (sec:iii-i8-1);
    1129–1265 (prop:iii-i8-4-1); 1266–1625 (sec:iii-i9-1, sec:iii-i9-2, def:iii-i9-2-1, lem:iii-i9-2-2, lem:iii-i9-2-4,
    lem:iii-i9-2-6 (a)–(e)).
  - 41-s22-kerr-face.md 2b7a7be9fae684d7c26199b8c7fbeebf: 93–499 (sec:iii-i10-1, def:iii-i10-1-1, lem:iii-i10-1-2,
    def:iii-i10-1-3 (G), (G⁺), lem:iii-i10-2-1, lem:iii-i10-2-2, cor:iii-i10-2-3, prop:iii-i10-3-1); 543–575
    (lem:iii-i11-1-1); 678–917 (lem:iii-i11-2-3, prop:iii-i11-3-1); 1109–1215 (sec:iii-i12-1, ℰ_♯, lem:iii-i12-2-1);
    1341–1523 (thm:iii-i12-3-1 and the general form of its bounds); 1525–1825 (sec:iii-i13-1/2, lem:iii-i13-2-2,
    sec:iii-i15-2-7, lem:iii-i15-2-9, cor:iii-i15-2-10).
  - 42-s23-augmentation.md 3ac97a4542307532b4415abe32871913: 1–549 (sec:iii-i14-1, def:iii-i14-1-1..3,
    lem:iii-i14-2-1..5, thm:iii-i14-3-1, rem:iii-i14-3-2); 1016–1049 (sec:s23-base-points).
  - 43-s24-tame.md 89da882f77c317bd97fe1f7729d92d19: 162–330 (lem:iii-j2-2-1 (f), lem:iii-j2-2-3 and its proof at b);
    525–554 (def:iii-j3-1-3, (Ex1)–(Ex4)); 870–935 (prop:iii-j3-4-6, lem:iii-j3-4-7).
  - 35-s16-iota-plus.md bfd248965b938c68023768592a952d6c: 1615–1749 (thm:iii-g2-3-1, thm:iii-g2-4-2,
    eq:iii-g2-4-2/3).
  - 29-s10-nash-moser.md d032171d882683f9e46c0377c0d1adf0: 48–75 (thm:ii-g-2-1 (iii)).
- Start: Fri Dec 18 06:45:25 UTC 2026. End: Fri Dec 18 06:59:04 UTC 2026 (both by `date -u`; the session was
  interrupted by a context compaction, so the interval understates the reading time).
- Checked by computation:
  - checks/resolve_labels.sh (sh, grep): all 189 distinct cross-references (723 occurrences) resolve, each to exactly
    one chapter file.
  - checks/inequalities.py (Python fractions, exact rationals, 360 admissible tuples of δ_♯, ε_K < ε_+ < δ_♯,
    α ∈ (4, 4 + ε_K], η_1 < η_2 in (ε_K, ε_+), with real parts of exponents sampled on grids and filtered by (G),
    (G⁺)): every weight and exponent inequality the chapter uses — κ_ν − ε > α; 2λ_♯ + 2 > w_+; Re λ + 3 − ε > α for
    the dropped tower terms; rotation rows above the base level; λ_♯ + 1 > 2 + ε_K; b₀ rotation rates above α − 2;
    rates at k = K below α − 2; the level-2 v1 rate; the K⁺-weights of R_q m_rows and of r^ν against α_1;
    w_0 = λ_♯ − 1 < α − 2; the whole of *(Ex3) at b*; Re z ≤ 3 by (G⁺).
  - checks/cv1_algebra.py (sympy 1.14): σc_v1 = −i|σ|^(α₀−1)/(2 − α₀) on both half-lines (for RR30-n1).
  - checks/cv1_rate.py (mpmath 1.3, 40 digits; closed 1F1 forms checked against quadrature): decay rate of
    ℱ⁻¹(χc_v1) is α₀ − 1 and of ℱ⁻¹(χσc_v1) is α₀ (α₀ = 2.3, 2.5, 2.8) (for RR30-n1).
  - checks/check_patches.py: each patch's old text occurs exactly once; patched lines ≤ 111 characters; no backticks or
    process words.
  - Everything else (proof steps, uses of cited results, notation) was checked by hand against the cited statements.

## Counts

M: 0. m: 0. n: 2.

## Findings

### RR30-n1 (n) — 44-s25-base-points.md:202–203

Text: "Its rate is that of ℱ⁻¹(χc_v1), which at level 1 is α₀ (the piece is σu_((α₀,k)), and c_v1 contributes
|σ|^(α₀−1) to it)."

What is wrong: the scalar of the level-1 piece is σc_v1, not c_v1. By lem:iii-i11-2-3 (41-s22-kerr-face.md:689–694),
c_v1(σ) = −i sgn(σ)|σ|^(α₀−2)/(2 − α₀), so ℱ⁻¹(χc_v1) decays like t_*^(−(α₀−1)): its rate is α₀ − 1, not α₀; and c_v1
itself is not a multiple of |σ|^(α₀−1). The rate α₀ claimed in (b) (line 180) is right: it is that of
ℱ⁻¹(χσc_v1), since σc_v1 = −i|σ|^(α₀−1)/(2 − α₀) (lem:iii-i12-2-1 (b) with z = α₀ − 1 gives the exponent z + 1 = α₀).
The parenthesis shows the intended meaning, so no conclusion changes, but the sentence as written names the wrong
function.

Evidence: checks/cv1_algebra.py (σc_v1 identity); checks/cv1_rate.py (measured rates α₀ − 1 for c_v1 and α₀ for
σc_v1 at α₀ = 2.3, 2.5, 2.8, to 10⁻⁴); lem:iii-i12-2-1 (b) (41-s22-kerr-face.md:1168–1178): y = ℱ⁻¹(χc) with
c = |σ|^z sgn(σ)^δ has exponent z + 1.

Repair (local, in patches.json):
"Its rate is that of ℱ⁻¹(χc_v1), which at / level 1 is α₀ (the piece is σu_((α₀,k)), and c_v1 contributes
|σ|^(α₀−1) to it)." -> "Its rate is that of ℱ⁻¹(χσc_v1), which at / level 1 is α₀ (the piece is σu_((α₀,k)), and
σc_v1 is a multiple of |σ|^(α₀−1))." (the line break kept where it stands).

### RR30-n2 (n) — 44-s25-base-points.md:480

Text: "The bottom of m_ν(W), ν ∈ 𝒩_rot, is a_ν h_(b,v1)(W) = a_ν(ġ_b(ḃ_W) + h_b(S_W)), with coefficients
O(|b − b₀||W|) ([[rem:iii-i15-1-2]])."

What is wrong: S_W is defined nowhere in this chapter, and the cited statement has no such term: rem:iii-i15-1-2
(38a-s25a-base-points.md:149–152) states h_(b,v1)(V) = ġ_b(ḃ_V); its proof introduces S_V only to show S_V = 0
(38a:156–163). The displayed identity is true with S_W = 0, so nothing downstream changes, but the term suggests an
S-component of the bottom that the cited lemma excludes (compare line 133 of this chapter, which quotes the lemma
correctly).

Evidence: 38a-s25a-base-points.md:149–163 (statement 149–152, S_V = 0 at 161–163).

Repair (local, in patches.json): "is a_ν h_(b,v1)(W) = a_ν(ġ_b(ḃ_W) + h_b(S_W)), with" -> "is a_ν h_(b,v1)(W) =
a_ν ġ_b(ḃ_W), with".

## Hardest steps checked and found right

1. *The bound on A_k* (prop:iii-i15-2-5, lines 399–444): the direct, b-uniform bound |A_k| ≤ C(‖h‖ + |p⃗ − p⃗_b| +
   ‖q‖ + |b − b₀|); the term C(‖h‖ + |p⃗|)‖δu_0‖_(w), which does not vanish at (0, p⃗_b), is controlled by
   ‖δu_0‖_(w) ≤ C|δW′| (rows of K⁺-weight ≥ λ_♯ − 1 − ε ≥ w − ε) and |p⃗| ≤ |p⃗ − p⃗_b| + |b − b₀|; lem:iii-i14-2-3 is
   used with w = β_k − 2 inside its range β_(k+1) < β_k + α − 4; the base level via prop:iii-i15-2-12 (block-triangular,
   uniformly invertible), and below 3 via lem:iii-i8-3-2 with the same form of bound.
2. *eq:s25-motions-small* (lines 326–397): the decomposition D_(W⃗)P_5 = L_(h″,p⃗)m_rows + e_rows from
   def:iii-i14-1-2 and eq:iii-i15-1-1; the four terms of e_rows lie in 𝒴_2(α_1) with the stated weights (exactly
   checked); p⃗′_(α_1)(L_(h″,p⃗)m_rows) = 0 by the uniqueness of prop:iii-i8-4-1 (40-s21-parameters.md:1135–1188),
   m_rows vanishing for t^♭_* < 10 and meeting eq:iii-i8-4-2 at α_1 (s1 rows of 𝒩′ not at rate α_1 − 2 by
   admissibility).
3. *(Ex3) at b* (lines 687–697), checked exactly over admissible constants: α − 2 + i ∈ (2 + i, 2 + i + ε_K];
   rotation-row exponents λ + j never meet α − 2 + i; v1 exponents of q excluded by (G) at α − 2, α − 1 and reduced to
   b₀ at α; consistent with def:iii-j3-1-3 and def:iii-i14-1-1 (Re z < 3 + η_2 < 3 + ε_+).
4. *The rate shift of the v1 terms* (prop:iii-i15-2-2 (b)): rate α₀ at b and α₀ + 1 at b₀ at level 1, α₀ + 1 at
   level 2, below α − 2 only at Re α₀ = 2 by (G); consistent with lem:iii-i11-2-3 and prop:iii-i11-3-1 Step 6; the
   decay rates confirmed numerically.
5. *The spacetime phase* (prop:iii-i15-2-2 (a)): a_v1 = −λ₀⁻¹t_*^(−λ₀) (eq:iii-g2-4-2) gives the coefficient
   −λ₀⁻¹V^(−1)_1; the dropped tower terms have K⁺-weight Re λ₀ + 3 − ε > α; V^(−1)_1 is b-independent by (P2).
6. *lem:iii-i15-2-4*: no rotation row below β − 2 at b₀ (Re λ + 1 ∈ Re Λ above 2 + ε_K by (G)) nor for β < 3; the
   remainder u^rot_β − Σ m_ν(A_(b,ν)(G)) of K⁺-weight Re λ + 1 − ε > β − 2; consistent with lem:iii-i13-2-2.
7. *lem:s25-p6*: the identity is lem:iii-i9-2-6 (e) verbatim (40-s21-parameters.md, eq:s21-rows-at-b); E^ν has
   K⁺-weight κ_ν − ε > α and plain ι⁺-weight ≥ 2λ_♯ + 2 > w_+ above w_+; E^ν ∈ 𝒴(α_1) by ℰ^♮ ∩ {Re < 2} ⊂ ℰ_++.
8. *The b-independent ℰ_col* of item (iii): (2, 0) ∪ (2 + ℰ_ind) and (3, 0) ∪ (3 + ℰ_ind), +2 for the commutator,
   −4 for r⁴, +ℕ₀, give exactly the set of lem:iii-i11-1-1 (41-s22-kerr-face.md:543–575).
9. *Uniqueness and the reduction at b₀* (lines 466–477): with eq:iii-i15-2-2 the rotation rows drop from
   eq:iii-i15-2-3 and joint injectivity at b (lem:iii-i15-1-2) forces every non-rotation coefficient to vanish; at b₀
   the condition is C^rot = 0 of Step 4′.
10. *The ball ℬ_** (lines 47–51, 648–652): the radius 1/(2C_B) of lem:s25a-ball also meets the condition of
    lem:s20-rows, whose C_B is a supremum over that ball (39-s20-boost.md:124–148, 38a:123–147).
11. *Item (vi)* and *The augmentation at b*: the a_v1 term of prop:iii-i5-2-1 (39-s20-boost.md:1072–1074) has the
    weight the item states; the v1 rate Re z > 2 + ε_K at a rotating b (def:iii-i14-1-1); Re z ≤ 3 by (G⁺); η_E > 0
    and ℰ_+ ⊃ (ℰ_♯ ∪ ℰ^♮) ∩ {Re < 3 + ε_+} as in sec:iii-i14-1 (42-s23-augmentation.md:114–117).

Lines not reached: none.
