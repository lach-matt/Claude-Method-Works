# P-UB1: a proved admissible choice for the repaired set Λ at the computational point

Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is the
only file written there, and nothing was committed. Every old text below is copied from the chapter files at HEAD
bce54b51 (the same files as at b7553023, and equal to the working tree): 71-explicit-constants.md md5
427412e02c74261f1f87da24b60ddbca, 96-tables.md md5 f577ca6233dec4e08e68ef2262f451fb (the same 71 as P-UB2 read). Each old
text occurs exactly once in its file as whole lines, and no two overlap; line numbers are those of these files. All texts
were applied to scratch copies of chapters/ and checked there (section 8). The texts assume the repair of chapter 41 that
P-I11 carries (V-I11 §4.1): def:iii-i10-1-1 defines 𝒵, the indicial roots μ of L̂_b(0) with 0 < Re μ < 3, and lists 1 + 𝒵
among the generators of Λ.

## 0. The inputs for the rest of the chain

All exact; each is proved in the texts of section 5 (T-numbers) or unchanged at HEAD.

- **ε_K = 1.6747·10⁻¹⁷ = 16747/10²¹** (def:uc-choice, T3; admissible by lem:uc-admissible, T4–T6).
- **ε_+ = 1.67478·10⁻¹⁷ = 167478/10²²**, so ε_K < ε_+ < 10⁻¹³ (def:uc-choice; (G⁺) by thm:is-gap).
- ε_Υ = ε_g = 1.4619·10⁻¹⁰, unchanged.
- Δβ_0 = 0.999²ε_K = **1.6713522747·10⁻¹⁷** exactly (16713522747/10²⁷), the factor 0.999² kept (eq:uc-deltas, T4);
  Δτ_0 = 0.999ε_Υ = 1.4604381·10⁻¹⁰, unchanged; ε ≤ 10⁻³ε_g, unchanged.
- ε′_0 = ½(ε_+ − ε_K) = 4·10⁻²² < 0.001ε_K, so 0.999ε_K ≤ α − 4 ≤ ε_K as before (lem:uc-admissible, T6).
- **N̄_Λ = 909,507,124,095,312**: N_Λ ≤ N̄_Λ for every ε_+ ∈ (0, δ̄), and N_Λ > 1.85753·10¹⁴ (prop:is-count (a), T10,
  T11).
- **k̄_0 = 3** (the least admissible bound), **η_0 = 𝔡₁**, **J_* = 15,000,015**, **l_* = 50**, so
  **J′ = (J_* + 1)(l_* + 1) = 765,000,816**: all unchanged, confirmed (prop:is-count (b), (c), cor:sp-lstar; section 3).
- **The gap**: (G) ⟺ ε_K < μ_Z and (G⁺) ⟺ ε_+ < μ_Z, with 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷; so every ε_K with
  which (G) holds is below 1.6747859·10⁻¹⁷ (thm:is-gap, label unchanged; eq:is-mu-z in the new lem:is-gap-z).
- **Non-real elements**: every non-real element of Λ ∩ {Re ≤ 3 + ε_+} has real part above 2.514, and every element of
  Λ of real part at most 2.514 is real (prop:is-lambda, T7).
- **Lower bound** (new, optional): at every admissible choice R > 4.0836·10²⁶, d_NM ≥ d_acc ≥ 3R > 1.2250·10²⁷ and
  N_NM > 2.5725·10²⁸; at the choice 3R > 1.2251·10²⁷ (cor:is-lower, T9).

For P-UB2's requirements (its §1.4): R1 holds (eq:uc-deltas, ε ≤ 10⁻³ε_g, ε_Υ, a♭_K − 2 ≥ Δβ_0 and ε_K < ε_+ < 10⁻¹³
are kept; lem:uc-admissible gives (G), (G⁺) and the hypotheses of prop:ec-upper). R2: prop:is-count (a) gives the
integer bound N_Λ ≤ 909,507,124,095,312, so lem:uc-lambda (a) can read N̄_Λ := 909,507,124,095,312; (b), (c) are
unchanged; lem:uc-gaps stands. R3: prop:is-lambda says more (real part above 2.514, not only above 2). R4: thm:is-gap,
under its old label, states that every ε_K with which (G) holds is below 1.6747859·10⁻¹⁷; P-UB2's texts that say
"below 1.67488·10⁻¹⁷" remain true and may keep that number or take 1.6747859·10⁻¹⁷. R5 is P-I11's. P-UB2's provisional
inputs differ from these only in ε_+ (1.67475·10⁻¹⁷ there) and N̄_Λ (910,000,000,000,000 there); its evaluation step is

    python3 mkproof.py 1.6747e-17 1.67478e-17 909507124095312 3 15000015 50 --final

(in its scratch directory). The chain's lem:uc-lambda (c) and lem:cs-fourier (b) are P-UB2's repairs and are not
touched here; the sec:is statements below allow non-real elements throughout.

## 1. Summary

- **Step 4 (smaller index sets, other h): no better route that the paper can prove.** Omitting 𝔡₀ from ℰ_ind is
  admissible exactly when the coefficient c_b of def:is-cb vanishes at every rotating b near b₀ (thm:is-d0); that
  coefficient is a global connection coefficient of the stationary gauge problem on the rotating background, and
  nothing in the paper, nor any symmetry, decides it (section 2.1). If it vanished, the gain would be enormous: (G)
  would hold for every ε_K < ε_Υ and N_Λ ≤ 3,683,190,611, d_NM of order 10³⁸ instead of 10⁵⁶ (cor:is-flat as rewritten
  here, a proved conditional statement). Another computational point h ∈ (0, 10⁻⁶) would, numerically, raise the
  least excess by up to a factor of about 90, but h = 10⁻⁶ enters proofs in chapters 33, 70 and 71 and the tables of
  chapter 96; it is not changed (section 2.2).
- **Step 1, the roots.** The set Z of prop:is-iota has exactly 2629 elements of real part below 3 (1269 real, 1360
  non-real, all from C and the P_l with l ≤ 999), and every other element has real part above 3 + 4.99·10⁻⁶
  (lem:is-z3, new). Each is enclosed to within 10⁻²¹: real roots by a sign change of the integer polynomial 𝒫_l at
  two printed 21-decimal rationals, non-real roots by a Rouché criterion proved once (lem:is-disc, new) and checked per
  row at a printed 22-decimal centre. The count uses only the existing location lemmas of chapter 33. The two tables
  (1269 and 680 rows) are a new section sec:tab-is of chapter 96.
- **Step 2, the least excess.** For each root the reduction lemma lem:is-reduction is run on the printed interval; the
  tables print the minimising (p, q) and a lower bound. The least excess over all of Λ is
  μ_Z = ι_* + 356327𝔡₀ + 1116082𝔡₁ − 3 with ι_* the real root of P_390 near 2.152870531513212732616134, and
  1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷ (lem:is-gap-z, new, ι_* enclosed to 10⁻²⁴); the next is above 1.1076·10⁻¹⁵.
  So (G) ⟺ ε_K < μ_Z and (G⁺) ⟺ ε_+ < μ_Z (thm:is-gap, rewritten), and the choice ε_K = 1.6747·10⁻¹⁷,
  ε_+ = 1.67478·10⁻¹⁷ is admissible (def:uc-choice, lem:uc-admissible).
- **Step 3, the counts.** 1.85753·10¹⁴ < N_Λ ≤ 909,507,124,095,312 (prop:is-count (a), rewritten: Λ_ℬ contributes at
  most 1.67472·10¹³ as before, the 2629 families ι + p𝔡₀ + q𝔡₁ at most 8.9276·10¹⁴). k̄_0 = 3, J_* = 15,000,015,
  l_* = 50, η_0 = 𝔡₁ are unchanged, with reasons in section 3.
- **Also proved.** The lower bound for the index sets as constructed rises from 1.2497·10²⁴ to 1.2250·10²⁷ at every
  admissible choice (cor:is-lower, new; optional, see section 4). R-V-I11's census figures (56 elements in
  (3, 3 + 1.6416·10⁻¹⁴], 1144 in (3, 3 + 4.2·10⁻¹³]) are reproduced by the tables.
- **Not proved.** c_b at a rotating b; whether ℰ_ind can omit 𝔡₁; anything at another h. A lower bound for N_Λ that
  counts the real families as well (it would need ι − ι′ ∉ ℤ𝔡₀ + ℤ𝔡₁ for real roots; not needed for any bound).

## 2. Step 4

### 2.1 Omitting 𝔡₀

thm:is-d0 (c) at HEAD: an index set serving everywhere with 𝔡₀ ∉ π_1ℰ′_ind exists iff c_b(Ȧ) = 0 for every
b = (m, A) near b₀ and every Ȧ ∈ ker ad_A, c_b(Ȧ) being the coefficient of ρ^(2+𝔡₀) in
ω̇_b(0, Ȧ) = −(□^Υ_b)^(0)⁻¹η_b(0, Ȧ) (eq:iii-f3-2-1). It vanishes at A = 0 and on im ad_A, and is SO(4)-equivariant.
What blocks a decision:

1. *Symmetry does not force it.* The equivariance makes X ↦ c_b(X) a linear form −tr(X_A ·) with X_A ∈ ker ad_A and
   X_(OAOᵀ) = OX_AOᵀ. Writing 𝔰𝔬(4) = 𝔰𝔬(3)₊ ⊕ 𝔰𝔬(3)₋, these conditions allow X_A = φ₊(|A₊|, |A₋|)A₊ + φ₋(|A₊|, |A₋|)A₋
   with arbitrary φ_±, so nothing of the form "X_A is equivariant and commutes with A" kills it. The parity φ does not
   separate (the rotation corrections and the type s0 root 2 + 𝔡₀ are both even, lem:is-roots (c)); time reversal is
   not a symmetry of the gauge-fixed operator (the damping 1-form c = r⁻¹(dt − v dr) and t_* single out the future).
2. *It is a global quantity.* The coefficient of the homogeneous solution ρ^(2+𝔡₀) is not determined by the expansion
   at ∂X: it is fixed by solving the stationary s0 problem on the whole exterior, through the horizon modification
   c_(Υ,H) (whose parameter γ_(Υ,H) the paper does not fix). Even its first order in A, the s0 part of the coupling of
   the v1 rotation correction to the background rotation at order |x|⁻³ fed through (□^Υ_(b₀))^(0)⁻¹ at type s0, has no
   closed form in the paper; a nonzero first-order value would show the omission impossible, and vanishing would have
   to hold at every order.

So the omission stays conditional. What it would buy is now proved (cor:is-flat, T12): with ℰ′_ind, the elements of
Λ near 3 from Z₃ are ι + q𝔡₁ only, the least excess is μ♭_Z = (n⁺ + 1)𝔡₁ − y at the non-real root of P_700, with
3.548125563·10⁻¹⁰ < μ♭_Z < 3.548125564·10⁻¹⁰ (the next 4.2406·10⁻¹⁰ at l = 869), above ε_Υ; so (G) would cost
nothing beyond ε_K < ε_Υ, and 1,283,560,912 ≤ N_Λ ≤ 3,683,190,611. With P-UB2's scaling d_NM ≈ 2J′N̄²/(0.998ε_K), that
is about 2·7.65·10⁸·(3.683·10⁹)²/(1.459·10⁻¹⁰) ≈ 1.4·10³⁸ (ε_K just below ε_Υ, which Step 4 of prop:iii-i11-3-1 caps
at about 0.998ε_Υ), against about 7.6·10⁵⁵ for the index sets as constructed. Omitting 𝔡₁ instead (also undecided)
would give the analogous one-offset lattice in 𝔡₀; not evaluated.

### 2.2 Another computational point

Why h = 10⁻⁶: sec:ec-point and rem:ec-point-outside take the right end of the interval (0, 10⁻⁶] on which
prop:np-10-52 (iii) defines ε_ind and on which the paper's root lemmas are stated; at it every location, simplicity
and exceptional-set statement was proved (sec:s14-pa, sec:s14-exc-point), and it gives the fewest roots below 3 (the
degrees with roots below 3 run up to l ≈ h^(−1/2)). Numerically (60 digits, not proved), the least excess over the roots
in (2, 3) and Σ(3 − Re ι)² are:

| h | roots in (2, 3) | least excess | next | Σ(3 − Re ι)² |
|---|---|---|---|---|
| 1·10⁻⁶ | 2629 | 1.6748·10⁻¹⁷ | 1.1076·10⁻¹⁵ | 793.56 |
| 9.9·10⁻⁷ | 2642 | 7.7731·10⁻¹⁶ | 1.7811·10⁻¹⁵ | 797.32 |
| 9.8·10⁻⁷ | 2655 | 1.5451·10⁻¹⁶ | 3.1115·10⁻¹⁶ | 801.14 |
| 9.7·10⁻⁷ | 2668 | 8.6169·10⁻¹⁶ | 9.1666·10⁻¹⁶ | 805.02 |
| 9.6·10⁻⁷ | 2683 | 1.4605·10⁻¹⁵ | 2.0143·10⁻¹⁵ | 808.96 |
| 9.5·10⁻⁷ | 2696 | 7.0909·10⁻¹⁶ | 7.0909·10⁻¹⁶ | 812.96 |
| 9·10⁻⁷ | 2771 | 4.1155·10⁻¹⁶ | 1.2599·10⁻¹⁵ | 833.97 |
| 8·10⁻⁷ | 2939 | 6.5076·10⁻¹⁶ | 6.5076·10⁻¹⁶ | 881.79 |
| 5·10⁻⁷ | 3719 | 1.1925·10⁻¹⁵ | 1.2435·10⁻¹⁵ | 1103.61 |

(the "next" equal to the least is the conjugate of a non-real root). h = 10⁻⁶ is an unlucky point: at the other eight
values the least excess is 9 to 87 times larger, while Σ(3 − Re ι)², which fixes N_Λ, grows by at most 11% down to
8·10⁻⁷. As d_NM scales like N̄_Λ²/ε_K, the best of these, h = 9.6·10⁻⁷, would lower it by a factor of about 84. Not
done, because every statement at h = 10⁻⁶ would have to be re-proved: chapter 33 sec:s14-pa
(lem:s14-delta50 does not depend on h; lem:s14-vector-distance, lem:s14-scalar-zero, lem:s14-sextic-split,
lem:s14-sextic-count, cor:s14-remote-point, lem:s14-sextic-small, lem:s14-sextic-large, lem:s14-crossings,
prop:s14-damping-distance, cor:s14-eps-ind-point, rem:s14-eps-ind-scope) and sec:s14-exc-point (prop:t49-simple,
prop:t49-pairs, thm:t49-point, cor:t49-right); chapter 70 prop:rb-quasimode-point and the remark near 70:1696
(γ_C = 10⁶); chapter 71 def:ec-point, rem:ec-point-outside, prop:is-iota, prop:is-mult, sec:sp-point (lem:sp-roots,
lem:sp-exceptional, thm:sp-spectrum, cor:sp-lstar), and this file's sec:is texts; chapter 96 sec:tab-a (all five
tables), sec:tab-t49 (the discriminant and resultant tables) and the new sec:tab-is; besides, 03:316, 63:70, 90:72–80
name the point. Each would need a new proof at the new h, and the new h must avoid the countable exceptional sets.

## 3. Why k̄_0, J_*, l_* and η_0 do not change

η_0 and J_* = ⌈5/η_0⌉ + 2 read the increments π_1(ℰ_ind ∪ ℰ^ι_ind) ∪ {1}; the repair adds the generator 1 + 𝒵 and no
increment. l_* bounds logarithmic orders of ℰ_ind ∪ ℰ^ι_ind ∪ ℰ^C_I, pole orders and multiplicities, none of which
involves Λ. k̄_0 bounds ℰ⁰_src ∪ ℰ_++ ∪ 𝒢 ∪ (2 + ℰ_col) below 2λ_♯; there ℰ⁰_src = 𝒢 ∪ (ℰ_rows ∩ {Re < 2}) and the
new rows (s1, 1 + μ, k) have λ = 1 + μ of real part above 2 + 2.9·10⁻⁶, so ℰ_rows ∩ {Re < 2} is unchanged, and
Λ ∩ {Re < 2} = π_1ℳ is unchanged (lem:iii-i10-1-2 (a) after V-I11 §4.4). So prop:is-count (b), (c) and cor:sp-lstar
stand as written, and N_Λ is the only count that moves.

## 4. Merge notes

- **Order and overlaps.** T1–T13 are in chapter 71, T14 in chapter 96; they are pairwise disjoint and may be applied in
  any order. They overlap none of P-UB2's blocks (its M1–M26, O1–O4, F1–F9, FO1–FO7): P-UB2's M8 covers thm:uc-reduction
  (iii), so this file has no text there.
- **Merged together with P-UB2's main set** (M1–M26, O1–O4; P-UB2 at md5 69990efadbb064fb43ca5679c0b9d705) on a
  scratch copy: no overlap, lint.py --chapters 0 hits, assemble.py 0 problems, lint.py --paper 0 hits.
- **V-I11 §5.1–5.4 must not be applied** together with these texts: they are the interim versions of T1 (rem:gap-sums),
  T7 (prop:is-lambda) and T8–T9 (thm:is-gap, its lem:is-gap-z and rem:is-gap-z); this file replaces them. The label
  lem:is-gap-z is reused here for the proved lemma; V-I11's rem:is-gap-z (a numerical observation) is not needed and
  does not appear. V-I11 §5.5 is superseded by P-UB2's M1, O1–O4.
- **Dependence on P-I11.** T1, T2, T7, T13 cite "the generator 1 + 𝒵 of [[def:iii-i10-1-1]]"; if P-I11 names the set
  differently, those four texts take its name.
- **cor:is-lower is optional.** It raises a lower bound that the brief keeps; if it is not wanted, drop it from T9 (the
  last paragraph) and drop the clause "and it raises the lower bound … ([[cor:is-lower]])" from T2. Nothing else cites
  it. If it is kept, thm:uc-integer's eq:uc-lower and the summaries that quote 1.2497·10²⁴ could cite it; that is P-UB2's
  and the coordinator's choice.
- **eq:is-mu** keeps its label and its display (μ_G, now the least excess of the part Λ_ℬ); the new threshold is
  eq:is-mu-z. Sites that cite eq:is-mu for the admissible ε_K at HEAD (lem:uc-admissible) are rewritten here (T5).

## 5. Placement

This part and the crosswalk rows are instructions for merging; they are not chapter text. Each old text is quoted
exactly between the fences, and each new text replaces it as a whole, with the line breaks shown. The line numbers are
those of the chapters at HEAD (md5s above) and serve only to find the place. Equation labels are right-aligned so that
no line exceeds 121 characters, also after the labels resolve.
