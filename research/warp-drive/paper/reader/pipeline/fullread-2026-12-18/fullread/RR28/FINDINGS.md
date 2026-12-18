# RR28: Chapter 33, "The expansion at the Kerr face"

## Header

Unit: RR28, Chapter 33 (ch:s22), the whole chapter.

Unit file, read in full, every line:
- P/chapters/41-s22-kerr-face.md, md5 2b7a7be9fae684d7c26199b8c7fbeebf, lines 1–1825. UNITS.tsv gives the range
  1–1826, but the file has 1825 newline-terminated lines, so the whole file was read.

Other files, read only in part to check cited statements. Their md5s were recorded when the files were first opened in
this session.
- 33-s14-constraint-damping.md, md5 8c40a5e302ab2a442d800e2765028360, lines 100–200 (eq:iv4-0-1, prop:np-10-12,
  eq:s14-nl, eq:s14-c0), 280–300 (prop:np-10-54), 870–1010 (eq:s14-f-two, lem:s14-line-two,
  prop:s14-scalar-every-h) and 1125–1175 (lem:iv4-1-3).
- 71-explicit-constants.md, md5 d20a4a1cdd862000326dafc2955ba20c, lines 1652–1700 (lem:ec-lb-ind), plus a grep for
  ε_K < ε_Υ.
- 34-s15-linearised.md, md5 86555dcd5b63c36b3c3266b8c7e14a3d, lines 280–305 ((C1)–(C4′)) and 425–525
  (prop:iii-f1-2-3).
- 35-s16-iota-plus.md, md5 bfd248965b938c68023768592a952d6c, lines 1400–1500 (sec:iii-g2-1, (C5),
  def:iii-g2-table-1-1, lem:iii-g2-1-2) and 1680–1712 (thm:iii-g2-4-2, eq:iii-g2-4-2).
- 36-s17-null-infinity.md, md5 d0a0f00b2ac0277e80e68380d2ab373f, lines 1255–1300 (eq:iii-g4-3-1, eq:iii-g4-3-2,
  thm:iii-g4-3-1), 1440–1560 (def:iii-g4-4-1, lem:iii-g4-4-2, lem:iii-g4-4-3, eq:iii-g4-4-2, prop:iii-g4-4-4) and
  1625–1700 (prop:iii-g4-5-1, eq:iii-g4-5-2).
- 37-s18-augmented.md, md5 f803ece3e930a233b26f05f94c64394e, lines 140–300 (eq:iii-h-2-2, lem:iii-h-2-4,
  lem:iii-h-2-5, eq:iii-h-2-6).
- 40-s21-parameters.md, md5 5d16c47e351684da58bfcbf1174e9a54, lines 151–175 (def:s21-eps-g), 700–760 (sec:iii-i8-1)
  and 1270–1380 (eq:iii-i9-1-1, (H1)–(H3), eq:iii-i9-gap, 𝒩, eq:iii-i9-1-3).
- 31-s12-mp-dynamics.md, md5 5a67db4fd8c2b450b4c1dfbc55b0b9ca, lines 41–52 (def:s12-radii).
- 39-s20-boost.md, md5 88a5dd79d57c49dc11cd5a6132b57029: a grep only, for the label prop:iii-i5-2-1.
- P/STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4, read in full. P/PAPER.md, md5 c20dcebef59a146fb1bcb7bf357dbc70,
  was not opened.

Every other cited statement was taken as stated, and only its hypotheses were checked against the use.

Times (`date -u`): start Fri Dec 18 06:38:36 UTC 2026; end Fri Dec 18 06:58 UTC 2026. The machine clock shows little
elapsed time for the work done. The times are reported as the clock gave them.

Computations:
- checks/c_roots.py (sympy, exact rationals; sympy nroots used only to locate the roots). This checks the lemma on the
  roots from □^C below 2 (lem:s22-c-roots):
  - It rebuilds the matrix of eq:s14-nl at v = 1/2 and C(ι) of eq:s14-c0.
  - It confirms P_0 = −(ι − 2)C, the stated values of C(2), C(3), P_1(3) and P_1(5/2), P_1(2) = 0 and P̃_1(2) = f₁ at
    κ = 3.
  - It checks every numerical inequality of the proof for h ∈ (0, 10⁻⁶].
  - At h = 10⁻⁶ and 10⁻⁸ it finds the real roots: 2.0000747 for C; 2, 2.000120 and 2.999958 for P_1; 2.0000029 for
    P_2. The last satisfies 0 < ι₂ − 2 < 40h/13.
  - Output: every identity holds.
- checks/c_tails.py (mpmath at 30 digits, and sympy). It checks four things.
  - The forward-tails lemma (lem:iii-i10-2-4):
    - the Fourier formula for both signs of σ, also against direct quadrature;
    - ℱ⁻¹s^±_z = c(z)t_+^(−z−1) and c̄(z̄)t_−^(−z−1);
    - the simple zeros of c at ℕ₀;
    - the 2 × 2 block determinant, −2i sin πz;
    - the jump function for z ∈ ℕ₀, with top coefficient 2πi(M + 1);
    - the Leibniz form of ℱ⁻¹s^+_(z,m), and its top logarithm at z ∈ ℕ₀.
  - The decomposition of lem:iii-i11-2-3 for both signs of σ:
    - the s1 and v1 terms, c_s1, c_v1 and −iσc_v1;
    - the identity α_0 − 2 − μ + β_μ = ⌊−μ⌋;
    - the points where β_μ = 0 for the c0/c1 rows and the class rows.
  - The formula for σ³ĥ^aug from eq:iii-h-2-6.
  - The two Taylor formulas of lem:iii-i12-2-2.
  - Output: ALL PASS.

## Counts by grade

M: 0. m: 0. n: 1.

## Findings

### RR28-n1 (n): d_s1 defined twice, with opposite signs

41-s22-kerr-face.md:1137. The text as it stands:

"d_ψ := μ for the rows other than the boosts and rotations, d_v1 := 0, and d_s1 := 1 for h^(≤k)_(b,s1), k ≥ 2."

What is wrong. The chapter keeps the shifts d_τ of sec:iii-i9-1 (line 101: "the types 𝒯 = {s1, v1, s0, s2, c0, c1}
with the shifts d_τ", e_ν = λ + d_τ). It uses them at lines 235–236, 246, 338–340, 419, 481, 524, 885 and 1536.

At 40-s21-parameters.md:1320 (eq:iii-i9-gap) those shifts are "d_s1 := −1, d_v1 = d_s0 = d_s2 := 0,
d_c0 := −μ_c0, d_c1 := −μ_c1".

Line 1137 defines a different quantity under the same letter: the ι⁺-order minus the K⁺-rate of a spacetime tower. It
sets d_s1 := 1, the opposite sign. On the types of 𝒯 the new d_ψ is −d_τ; for c0, for instance, d_ψ = μ_c0 while
d_c0 = −μ_c0.

The later uses at lines 1299–1303, 1339, 1355–1368 and 1468–1484 all carry the subscript ψ (or v1, where both
definitions give 0). They are correct in the new sense, so no conclusion changes. But a reader who carries d_s1 = −1
from line 101 meets a definition that conflicts with it.

Evidence. Take a generic row and a = t_*^(−z). The term a^((j))h̆^((μ),j) is t_*^(−z−j) times r^(j−μ), which is
homogeneous of degree −z − μ. So the K⁺-rate is z and the ι⁺-order is z + μ, as line 1138 says. Hence
d_ψ = ι⁺-order − K⁺-rate. The rows' shift is instead d_τ = K⁺-rate − ι⁺-exponent (e_ν = λ + d_τ).

For the boosts, h̆^j_(b,s1) has leading order ρ^(1−j) (line 1134), which gives degree −z − 1 and d = +1, against
d_s1 = −1 in eq:iii-i9-gap. The table of roots (35-s16-iota-plus.md:1449–1468) confirms that s0 and s2 are the rows with
μ = 0, so the two notions agree, up to sign, on all of 𝒯.

Repair (local; the same pair is in patches.json):

old: "d_ψ := μ for the rows other than the boosts and rotations, d_v1 := 0, and d_s1 := 1 for h^(≤k)_(b,s1), k ≥ 2.
Then for"

new: "d_ψ := μ for the rows other than the boosts and rotations, d_ψ := 0 for the rotations and d_ψ := 1 for the boosts
(h^(≤k)_(b,s1), k ≥ 2); these are not the shifts d_τ of the rows, for which d_s1 = −1. Then for"

The new text is two lines, of 113 and 95 characters. The old text occurs once in the file.

## Hardest steps checked and found right

1. lem:s22-c-roots, checked by computation (checks/c_roots.py):
   - the exact values of C and P_1 at 2, 5/2 and 3;
   - P̃_1(2) = f₁ < 0;
   - the inequalities, uniformly in h ∈ (0, 10⁻⁶];
   - the use of prop:np-10-54 and prop:s14-scalar-every-h to identify the roots;
   - the bound 0 < ι₂ − 2 < 40/(13γ_C) from lem:ec-lb-ind.

   At γ_C = 10⁶ the four roots of L̂_b(0) in (1, 2) are about 1.000075 (s0), 1.00012 and 1.99996 (s1), and 1.0000029
   (s2).
2. lem:iii-i10-2-4 (forward tails), checked by computation (checks/c_tails.py):
   - the constants of the Fourier formula, both signs, and the conjugate formula for s^−;
   - the change of basis for z ∉ ℤ;
   - for z ∈ ℕ₀, the jump function and the coefficient ((−1)^z a^− − a^+)/(2πi(M + 1)), with B^±_(z,M+1);
   - the descending induction on the logarithmic order;
   - claim (b): the log-free pieces of integer degree leave no tail.
3. prop:iii-i11-3-1, the level bookkeeping, checked by hand against the cited statements:
   - the hypotheses eq:iii-g4-4-2 of prop:iii-g4-4-4 at levels 1 and 2, with ℓ_zf = α − 2 − ε and α − 3 − ε,
     2 ≤ Re α_0 < 2 + η_1 and 1 + η_1 ≤ Re α_0 < 2 + η_2. The bound ℓ_zf − min(Re α_0 − 2, 0) < 3 and
     ℓ_zf ∉ ℕ₀ hold.
   - the hypotheses of prop:iii-g4-5-1 at level 3: α_κ ∈ (1, 2), w ∈ [−ε, 1), ℓ_3 ∈ (0, ε_K), and the zf order 0.
   - η_1 < ε_g needs ε_K < ε_Υ. The chapter imposes this at line 237.
   - the remainder gain ε_g ≤ ε_Υ of eq:iii-g4-5-1, which is on the safe side;
   - the termination of the loop;
   - β_tf − β_zf ∈ (0, 1) for the final inversion;
   - the same bookkeeping at every admissible level β (prop:iii-i13-2-1), including β < 4, where ℓ_3 < 0 and the
     level-3 zero energy solve drops out.

   A few strict inequalities need ε small relative to η_2 − ε_K and ε_+ − η_2, for example κ_3 > 1 + ℓ_3 and
   β′_+ + 2 + λ_♯ − ε > w_+. The chapter's "ε > 0 is taken small" covers them.
4. lem:iii-i11-2-3, checked by hand and by computation:
   - the exact splitting of |σ|^(α_0−2)u_b into Σ c_τT_τ + P_int, for both signs of σ;
   - the logarithmic cases α_0 = 2 and β_μ = 0, at α_0 = 2 + μ, 3 + μ and 4 + μ;
   - consistency with def:iii-g4-4-1 (h̆^(≤k)_(b,s1) without h_(b,s1)), lem:iii-g4-4-3 (G_s1, G_v1, G^exc_s1),
     eq:iii-g4-4-4, eq:iii-g4-5-2 and eq:iii-g4-3-2.
5. lem:iii-i12-2-2:
   - σ³ĥ^aug = −σΨh + σ²(∂_σΨ)h + iσ²Ψh̆, from eq:iii-h-2-6;
   - the convolution form;
   - the cancelling first moments in the Taylor formula;
   - K⁺-order a + 4 and ι⁺-order a + 5.
6. The logarithmic counts:
   - lem:iii-i10-1-2: k̄(λ) survives the raises, as (J_* + 1)(l_* + 1) ≥ l_* + J_*(l_* + 1);
   - lem:iii-i13-1-3: k + Σ l_i ≤ k̄(λ′) − m(J_*(l_* + 1) + 1).
7. The elimination and the expansion:
   - thm:iii-i11-4-1, the elimination as a perturbation of the identity;
   - thm:iii-i12-3-1, Steps 0–6, including the remark that the v1 coefficients and the rows with μ ≤ −1 lie in the
     stated spaces for every w_ψ;
   - lem:iii-i12-2-3 (the reduction, with a nullspace of dimension 7 + 4 = 11) and lem:iii-i12-2-4 (the ḃ = 0
     argument);
   - at a general b, lem:iii-i15-2-9 (V″ = −V_X/z_0) and cor:iii-i15-2-10 (K_v1 = 3, and rotation tower rates in
     [3 + η_2 − 2ε, 4)).

Every line of the unit was reached.
