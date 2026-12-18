# P-UB3: the chain at h = 10⁻⁶ without its two side hypotheses, and its evaluation

Proof file for the coordinator. Nothing in chapters/, crosswalk/ or elsewhere in the repository was edited; this is the
only file written there, and nothing was committed. The old texts of section 6 are quoted from the chapters at HEAD
@@HEAD@@ (chapter 71 md5 bb53f3e845095a3cd821bf51f8c12414, unchanged since 2b9cb2ea; 00-front 7304f875…, 01-introduction
648eb9ee…, 03-theorems aef99018…, 90-scope f771640b…) **with P-D0's sixteen texts applied**: proofs/P-D0.md md5
1265f3bd480c2df7bf0300e8a43d4c4f, the version after its review R-P-D0 (T1–T13 of the first version 5f41b63f, with the
new texts of T3 and T5 revised, and T14–T16 added). P-D0's old texts were checked against HEAD: each occurs exactly
once, as whole lines, and applied in the order of P-D0's section 6 each still occurs once, so they are disjoint and
apply at HEAD; chapter 71 with them has md5 1b1056faa127f742e1a2fc46b8cbf9e2. Of the texts below, U11–U15 replace
P-D0's new texts of T6–T9 and T12 (unchanged since 5f41b63f); every other old text occurs verbatim and once at HEAD as
well, and none overlaps a P-D0 text (U42 takes the last two lines of thm:tr-transfer (iii), which P-D0's T16 leaves).
All texts were applied together to a scratch copy (the working tree + P-D0 + these): lint --chapters 0 hits, assemble
--check 0 problems, assembled-paper check `[] 0` (section 7).

## 0. Outcome

- **Part 1 (a): the hypothesis 4k̄_max + 24 > I_base + 22,119 is removed, by proof.** It is T_11 < T_12, and it is used
  only to write T_12 for max(T_11, T_12) in the orders of the reads of Step 4′ (lem:uc-small-orders (d), (e),
  rem:uc-small-reading). prop:uc-dependence now holds without it, with D′_* := max(T_11, T_12) + 18 + … (text U20); the
  cost is max(0, T_11 − T_12) ≤ I_base + 22,119 added to D_NM. At P-D0's ε_K = 9.99·10⁻¹⁴, ε_+ = 9.995·10⁻¹⁴ this lets
  N̄_Λ be the proved count 3,683,190,611 and gives **d_NM ≤ D_NM < 2.08183·10⁴¹** (P-D0 estimated 2.08·10⁴¹).
- **Part 1 (b): the cap ε_+ < 10⁻¹³ is replaced, by proof, by ε_K < 0.998ε_Υ (and nothing on ε_+ beyond
  admissibility).** ε_+ < 10⁻¹³ is used only for one numerical bound (3.000005·10⁶ and the count 3,000,004 in I_lev),
  which every admissible ε_+ < ε_ind ≤ δ_50 < δ̄ < 10⁻⁷ meets; and ε_K < 10⁻¹³ was used tacitly for ε_K + ε < ε_g and
  ε_K < ε_g − 2ε, which ε_K < 0.998ε_Υ gives (ε ≤ 10⁻³ε_g). ε_Υ itself cannot be passed: def:iii-i10-1-3 asks ε_K < ε_Υ
  and the construction uses it (Step 4 of prop:iii-i11-3-1); the last factor 0.998 is worth less than 0.21 % of D_NM.
- **The choice evaluated (Part 2):** ε_K = 1.4589·10⁻¹⁰, ε_+ = 1.459·10⁻¹⁰, N̄_Λ = 3,683,190,611, with k̄_0 = 3,
  J_* = 15,000,015, l_* = 50, J′ = 765,000,816, ε_Υ = 1.4619·10⁻¹⁰ unchanged and the index sets ℰ^φ_ind, ℰ^(ι,φ)_ind of
  P-D0. At it T_11 < T_12 holds (X_12 = 11,270,575,291,594,154,340 > R_base + 22), so the texts of lem:uc-small-orders
  and rem:uc-small-reading keep T_12; (a) is used only in prop:uc-dependence in general and in sec:tr (N₁ removed).

| | HEAD (constructed sets) | P-D0 | (a) alone | (a) + (b), the texts |
|---|---|---|---|---|
| ε_K | 1.6747·10⁻¹⁷ | 9.99·10⁻¹⁴ | 9.99·10⁻¹⁴ | 1.4589·10⁻¹⁰ |
| N̄_Λ | 909,507,124,095,312 | 77,112,616,084 | 3,683,190,611 | 3,683,190,611 |
| D_acc < | 3.78623·10⁵⁵ | 4.56265·10⁴³ | 1.04092·10⁴¹ | 7.12778·10³⁷ |
| D_NM < | 7.57245·10⁵⁵ | 9.12529·10⁴³ | 2.08183·10⁴¹ | 1.42556·10³⁸ |
| 21D_NM + 6 < | 1.59022·10⁵⁷ | 1.91631·10⁴⁵ | 4.37183·10⁴² | 2.99367·10³⁹ |
| K ≤ 22D_NM + 345 < | 1.66594·10⁵⁷ | 2.00757·10⁴⁵ | 4.58002·10⁴² | 3.13622·10³⁹ |
| 3R at the choice > | 1.2251·10²⁷ | 2.0538·10²³ | 2.0538·10²³ | 1.40639·10²⁰ |

**The final numbers (all in the texts).** D_e = 1.41633·10²⁰ (first line of eq:ec-upper), L_< = 6,868,208,951,
L_> = R_b = 6,868,208,953, N_ι = 5,188,959,638,229,843,970,554,286,700, C_lev = 10,377,919,276,459,687,944,791,764,540,
C_* = 31,133,758,693,167,165,978,342,162,162,

- D_acc = 71,277,718,119,225,469,720,805,142,747,913,308,950 < 7.12778·10³⁷;
- D_NM = 142,555,436,217,695,100,271,475,851,685,218,689,090 < 1.42556·10³⁸;
- N_NM ≤ 21D_NM + 6 = 2,993,664,160,571,597,105,700,992,885,389,592,470,896 < 2.99367·10³⁹;
- K ≤ 22D_NM + 345 = 3,136,219,596,789,292,205,972,468,737,074,811,160,325 < 3.13622·10³⁹;
- for the fixed seminorms of lem:uc-small-orders (d): d_NM ≤ D_b = 71,277,718,129,603,389,008,535,406,246,925,875,580
  < 7.12778·10³⁷, N_NM < 1.4969·10³⁹, K < 1.5682·10³⁹;
- in the class ℰ_0^½: 1.27642·10⁴³ < K* < 3.93435·10⁷⁹ (was 9.684·10⁵⁶ < K* < 1.11014·10¹¹⁵).

**The lower bounds that move.** At the choice 3R > 1.40639·10²⁰ and D_e < 1.0071 · 3R (was 1.2251·10²⁷, 1.0072);
K > 22d > 3.094058·10²¹ (was 2.695·10²⁸); K* > 1.27642·10⁴³ (was 9.684·10⁵⁶); d_NM > 0.3168h⁻² exceeds the bound for
h ≤ 4.71·10⁻²⁰ (was 6.46·10⁻²⁹); prop:tr-fail: ε_ind(h) < 1.45·10⁻¹⁹, giving more than 1.4268·10³⁸, for
0 < |h − h_c| < 1.447·10⁻²⁵ (was 1.99·10⁻²⁸, 7.5755·10⁵⁵, 1.986·10⁻³⁴). Unchanged and still stated: d_acc > 1.403·10²⁰
at every admissible choice (thm:loss-d (ii)); 1.2250·10²⁷ and 2.5725·10²⁸ for the index sets as constructed
(cor:is-lower, eq:uc-lower, now qualified); 2.0517·10¹⁰/μ(h) at other h, for the index sets as constructed.

## 1. Part 1 (a): the hypothesis 4k̄_max + 24 > I_base + 22,119

**What it is.** With X_12 := 4k̄_max + 24, T_11 := 20,183 + 1,914 + I_base + 22 + C_lev + I_lev and
T_12 := C_lev + I_lev + X_12 of lem:cs-rest, and R_base = 22,097 + I_base, T_12 − T_11 = X_12 − (R_base + 22) =
4k̄_max + 24 − (I_base + 22,119). So the hypothesis is T_11 < T_12.

**Where it is used.** A search of all chapters for T_11, T_12, X_12, "22,119", "22,083", "4k̄_max" and N₁ finds:

1. lem:uc-small-orders (d): the statement "ρ < T_12 in Steps 4′ and 4", from the proof's sentence "In Step 4′, C^rot is
   read through thm:iii-i12-3-1 at (0, 0) and p⃗′_0 through thm:iii-i11-4-1, charged at most C_lev − 11 + I_lev + X_12
   and T_11 (lem:cs-rest), both less than T_12". The first charge is T_12 − 11 in every case; the second is below T_12
   exactly when the hypothesis holds.
2. lem:uc-small-orders (e), proof: "So ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 < T_12 + 14, as X_12 = … exceeds
   R_base + 22, so that also T_11 < T_12 in (d)". This is the numerical check of the hypothesis at the choice; the
   inequality it serves, C_lev + I_lev + R_base + 5 < T_12 + 14, needs only R_base < X_12 + 9.
3. rem:uc-small-reading: "ρ_K ≤ T_12 + 2 + C_lev − 11 + I_lev, Step 4′ reading the solution at α at an order below
   T_12 + 2", where the order of the Step 4′ read is the ρ of item 1.
4. prop:uc-dependence: the hypothesis, and the sentence of its proof that names items 1–3.
5. Consequences only: P-D0's lem:uc-lambda (a) (N̄_Λ = 77,112,616,084 chosen to meet it) and thm:tr-transfer (iii) with
   its proof (N̄_Λ := max(N̄(h), N₁), N₁ the least integer with 3,060,003,264N₁ > I_base + 22,083, which is the same
   inequality, as 4k̄_max + 24 = 4 · 765,000,816N̄_Λ + 36 at k̄_0 = 3).

Nowhere else: lem:cs-rest uses T_11 and T_12 only as summands of the bound eq:cs-c0 for c_0, and prop:cs-cstar writes
that sum out; neither compares them.

**The improved statement (text U20).** prop:uc-dependence holds without the hypothesis, with

    D′_* := max(T_11, T_12) + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base

and D_NM := D_acc + D′_* + d̄_Φ, and every other part of the statement as before; when T_11 < T_12, D′_* is the number
of rem:uc-small-reading.

**Proof.** *The fixed seminorms of lem:uc-small-orders (d).* The regularity ρ of the fixed seminorm of a step is the
order at which the maps that read the coefficients from its forcing are bounded, and a map built by the rules of
def:ec-accounted-loss is bounded from the order of its charge into the coordinates, the coefficient functionals being
bounded by the order 0 (lem:cs-elem (a)); this is how (d) bounds ρ at the levels. In Step 4′ the reads are C^rot through
thm:iii-i12-3-1 at (0, 0), charged at most C_lev − 11 + I_lev + X_12 = T_12 − 11, and p⃗′_0 through thm:iii-i11-4-1,
charged at most T_11 (lem:cs-rest); Step 4 applies thm:iii-i12-3-1 again. So ρ ≤ max(T_11, T_12) in Steps 4′ and 4,
whatever the sign of T_12 − T_11. The conditions there are read at b₀ (Step 4′ is a step of thm:iii-i14-3-1, at b₀, and
prop:iii-i15-2-5 has no Step 4′), so by (F3) and the comparisons of (d) each has order at most
ρ + 14 ≤ max(T_11, T_12) + 14. A condition read at a reference point (0, p⃗_b) with b ≠ b₀ occurs only at a level, where
ρ ≤ C_lev − 11 + I_lev, and has order at most ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 = T_11 − 17. The orders of
(a)–(c) are at most 2R_base + 16. Hence every order named in the proof of lem:iii-j2-2-3 is at most
max(2R_base + 16, max(T_11, T_12) + 14), which is at most D′_* as just defined.
*The seminorms of rem:uc-small-reading.* There Step 4′ reads the solution at α at the order ρ + 2 ≤ max(T_11, T_12) + 2,
so ρ_K ≤ max(T_11, T_12) + 2 + C_lev − 11 + I_lev; the recursion ρ_k ≤ ρ_(k+1) + 2 + C_lev − 11 + I_lev above 3 and
ρ_k ≤ ρ_(k+1) + 20,565,308,337 below 3, with at most L_> levels above 3 (β_K among them) and L_< below, gives
ρ_k ≤ max(T_11, T_12) + 20,565,308,337L_< + (C_lev + I_lev − 9)L_>; the base norms are needed at most at
ρ_1 + 2R_base + 4, and every order is at most ρ_1 + 2R_base + 18 ≤ D′_*. Nothing else in rem:uc-small-reading uses
T_12.
*The conclusion.* prop:uc-d-small (a) gives d_NM = max(d_R, d_* + d_F + d_Φ) with d_F ≤ d_R ≤ D_acc (lem:cs-sharp, whose
proof does not involve T_11 or T_12 beyond c_0 ≤ C_*), d_* ≤ D′_* and d_Φ ≤ d̄_Φ; so d_NM ≤ D_acc + D′_* + d̄_Φ = D_NM,
and N_NM = 21d_NM + 6 ≤ 21D_NM + 6. The monotonicity statements hold because each of T_11 and T_12 is a polynomial with
non-negative coefficients in N̄_Λ, k̄_0, J′, L_<, L_>, R_b, and the larger of two non-decreasing functions is
non-decreasing. ∎

**Cost and effect.** D′_* exceeds the hypothesis-form value by max(0, T_11 − T_12) = max(0, I_base + 22,119 −
4k̄_max − 24) ≤ I_base + 22,119. At P-D0's ε_K, ε_+ and N̄_Λ = 3,683,190,611 this is 224,694,281,620,649,059,325, about
10⁻²¹ of D_NM. Evaluated there (D_e := 2.06834·10²³ ≥ F_1 = 2.068334379…·10²³, T_11 > T_12):
D_acc = 104,091,154,057,447,763,009,291,737,694,910,244,814,011 < 1.04092·10⁴¹,
D_NM = 208,182,308,114,874,770,522,794,546,328,109,871,464,022 < 2.08183·10⁴¹, 21D_NM + 6 < 4.37183·10⁴²,
22D_NM + 345 < 4.58002·10⁴². These are not drafted as texts, since (b) improves on them.

## 2. Part 1 (b): the hypothesis ε_+ < 10⁻¹³

**Where it is used.** Explicitly in two places, and tacitly, as a smallness of ε_K beyond ε_K < ε_Υ, in two more:

1. prop:uc-explicit: "As η_2 − η_1 < ε_+ < 10⁻¹³, (1 + η_2 − η_1)/𝔡₁ + 2 < (1 + 10⁻¹³) · 3.0000026·10⁶ + 2 <
   3.000005·10⁶". This bounds T_2 and gives, in lem:cs-iterations (a), "at most (1 + η_2 − η_1)/𝔡₁ + 1 < 3,000,004" at
   level 2, the term 3 · 3,000,004 of I_lev = 34,268,829,852, which lem:uc-small-orders (d) and rem:uc-small-reading
   also use.
2. prop:uc-dependence: the hypothesis, and its proof's list.
3. lem:uc-admissible, Step 4 of the proof of prop:iii-i11-3-1: a δ₄ > 0 with δ₄ + ℓ_3 + 2ε < ε_g, ℓ_3 = α − 4 − ε < ε_K;
   it needs ε_K + ε < ε_g.
4. lem:cs-rest, item (6) of Step 1 ("τ_0 = 2 + ε_g − 2ε exceeds α_1 − ε′, α_1 − 2 < ε_K < ε_g − 2ε"), and the bases of
   sec:cs-small ("Each of these levels is below τ_0 = 2 + ε_g − 2ε"): the level α_1 < 2 + ε_K must be below τ_0, so
   ε_K ≤ ε_g − 2ε is needed.

Every other occurrence of ε_K or ε_+ in sec:uc-eval, sec:cs and sec:cs-small was checked: it uses ε_K < ε_+, ε_K < ε_Υ,
ε_+ < ε_ind, (G), (G⁺) or a bound true for ε_K < ½ (lem:uc-n-iota "4 + ε_K < 5"; prop:uc-explicit
"ε_K/Δβ_0 = 1/0.998001 < 2"; lem:cs-fourier (b) "⌈3/2 + ε_K⌉ = 2", "−μ ≥ ε_ind > ε_K", "every other degree has real
part above ε_K" by (G); def:cs-choices (f) "a_K is at least 4 + ε_K"; lem:uc-admissible "α_1 < 2 + ε_K < 2 + ε_g" and
"ε′_0 < 0.001ε_K"; prop:ec-rounds and lem:ec-counts, which hold for every admissible choice). prop:tr-lambda's own
"0 < ε_+ < 10⁻¹³" belongs to sec:tr, for the index sets as constructed (where ε_+ < μ(h) < 1.65·10⁻¹⁴ anyway), and is
not this cap.

**The improved statement (text U20).** prop:uc-dependence holds for all ε_K, ε_+ with 0 < ε_K < ε_+ and ε_K < 0.998ε_Υ
for which the choice is admissible.

**Proof.** Item 1: admissibility gives ε_+ < ε_ind (eq:iii-i9-1-1), ε_ind ≤ δ_50 (prop:np-10-52 (iii)) and
δ_50 < δ̄ = 1.94137057·10⁻⁸ (def:ec-point); so η_2 − η_1 < ε_+ < 10⁻⁷, and with 1/𝔡₁ < 3.0000026·10⁶,
(1 + η_2 − η_1)/𝔡₁ + 2 < (1 + 10⁻⁷) · 3.0000026·10⁶ + 2 = 3,000,004.90000026 < 3.000005·10⁶. So the bound for T_2 and
the count 3,000,004 hold, and I_lev is unchanged; F_1 carries ε_+ exactly, through the factor 1 + ε_+. Items 3 and 4:
at the computational point ε_ind = δ_50 > ε_Υ, so ε_g = ε_Υ (lem:uc-admissible), and def:uc-choice takes ε ≤ 10⁻³ε_g.
If ε_K < 0.998ε_Υ, then ε_K + ε < 0.999ε_g < ε_g and ε_g − 2ε ≥ 0.998ε_g > ε_K. Nothing else changes. ∎

**Why ε_Υ cannot be passed.** cor:is-flat gives (G) for the index sets of def:uc-choice for every ε_K < μ♭_Z, and
μ♭_Z > ε_Υ; but def:iii-i10-1-3 itself asks ε_K < ε_Υ, so that ε_K < ε_g, and the construction uses this: Step 4 of the
proof of prop:iii-i11-3-1 asks δ₄ > 0 with δ₄ + ℓ_3 + 2ε < ε_g, where ℓ_3 + 2ε = α − 4 + ε > ε_K − ε′_0 + ε, and
ε_g ≤ ε_Υ (def:s21-eps-g). So ε_K < ε_Υ is a hypothesis of the theorem whose loss is being bounded, not of the chain,
and nothing in this paper allows it to be dropped. Within [0.998ε_Υ, ε_Υ) the chain would need ε < ½(ε_g − ε_K) in
def:uc-choice besides ε ≤ 10⁻³ε_g; this is allowed (def:uc-choice imposes ε ≤ 10⁻³ε_g "besides" the conditions placed
on ε) but not drafted, as D_NM is of the order L_>C_lev ∝ 1/ε_K and the gain is below a factor 0.998: the formulas give
1.42273·10³⁸ at ε_K = 1.4618·10⁻¹⁰, an estimate only.

**The choice.** ε_K := 1.4589·10⁻¹⁰ < 0.998ε_Υ = 1.4589762·10⁻¹⁰; ε_+ := 1.459·10⁻¹⁰, so that
ε′_0 = ½(ε_+ − ε_K) = 5·10⁻¹⁵ < 0.001ε_K (needed for 0.999ε_K ≤ α − 4 ≤ ε_K) and ε_+ < μ♭_Z, ε_+ < ε_ind, ε_+ < δ_♯;
η_1 < η_2 in (ε_K, ε_+) gives η_1 < ε_g. N̄_Λ := 3,683,190,611, the count of cor:is-flat for ε_+ ∈ (0, μ♭_Z).

## 3. The evaluation

**Reproduction first.** The formulas of prop:uc-dependence (with D′_* in the hypothesis form T_12) were coded in exact
rational arithmetic, reusing P-UB2's chain script. At the inputs of HEAD (ε_K = 1.6747·10⁻¹⁷, ε_+ = 1.67478·10⁻¹⁷,
N̄_Λ = 909,507,124,095,312, D_e = 1.23382·10²⁷) they give exactly the chapter's L_<, L_>, R_b, N_ι, k̄_max, d̄_Φ,
C_lev, I_base, R_base, X_12, T_12, D_*, C_*, D_♭ = D_acc, D′_*, D_b, D_NM, 21D_NM + 6, 22D_NM + 345, 22D_b + 345 and
k̂_0 (21 integers, each asserted equal); and at P-D0's inputs (D_e = 2.06834·10²³) P-D0's D_acc and D_NM.

**At the choice.** Every integer printed in the texts is computed exactly and every decimal is rounded outward: an
upper bound is the least decimal of the stated length strictly above the number, a lower bound the greatest strictly
below, and each comparison printed in a proof (for instance 1.4559836589 · 6.868209 > 10, (1 + Δβ_0/2)² < 1 + 1.5·10⁻¹⁰,
T_< < 2.3514208·10¹⁹ · (1 + 1.5·10⁻¹⁰) + 6.87·10⁹ < 2.35143·10¹⁹, 1.0071 · 1.40639·10²⁰ > 1.41633·10²⁰,
0.3168/(4.71·10⁻²⁰)² > 1.42556·10³⁸, 1002001 · 1.447·10⁻²⁵ < 1.45·10⁻¹⁹) was asserted. The first line of eq:ec-upper:
D_e = 1.41633·10²⁰ > 1.4114762·10²⁰ + 4.84721·10¹⁷ + 2.74·10¹⁰ > F_1 = 1.41631…·10²⁰. The floors:
14,559,836,589 · 6,868,208,951 < 10²⁰ < 14,559,836,589 · 6,868,208,952 < 10²⁰(1 + ε_K) < 14,559,836,589 · 6,868,208,953,
so L_> = L_< + 2 = R_b as before.

| quantity | value at the choice |
|---|---|
| Δβ_0 | 1.4559836589·10⁻¹⁰ (exact) |
| L_<, L_>, R_b | 6,868,208,951, 6,868,208,953, 6,868,208,953 |
| N_ι | 5,188,959,638,229,843,970,554,286,700 < 5.18896·10²⁷ |
| k̄_max, d̄_Φ, 62N̄_Λ + 10 | 2,817,643,822,898,538,579, 228,357,817,884, 228,357,817,892 |
| C_lev | 10,377,919,276,459,687,944,791,764,540 < 1.0378·10²⁸ |
| I_base, R_base, k̂_0 | 161,579,883,606,166,913, 161,579,883,606,189,010, 3,200,585,392,700 |
| X_12 | 11,270,575,291,594,154,340 |
| T_11 | 10,377,919,276,621,267,862,666,783,424 |
| T_12 | 10,377,919,287,730,263,270,654,748,732 |
| D_* = T_12 + 14 | 10,377,919,287,730,263,270,654,748,746 < 1.0378·10²⁸ |
| C_* | 31,133,758,693,167,165,978,342,162,162 < 3.11338·10²⁸ |
| D′_* | 71,277,718,098,469,630,550,670,708,708,947,562,256 < 7.12778·10³⁷ |
| D_acc, D_NM, 21D_NM + 6, 22D_NM + 345 | as in section 0 |

## 4. The sites changed

Chapter 71 (texts U1–U47 of section 6, with U3a, U6a, U22b, U41a, U43a, U44a):

- the opening (U1–U3): the bounds at the computational point, the choice "of the index sets", and the sentence on other
  h qualified "for the index sets as the proofs construct them";
- rem:ec-point-outside, last sentence (U3a): the transfer, for the index sets as constructed;
- thm:loss-d, the paragraph after (iii) (U4, U5);
- rem:ec-lb-unbounded (U6, U6a): the threshold h ≤ 4.71·10⁻²⁰, and the last sentence qualified;
- rem:ec-upper-point (U7), rem:ec-upper-open (U8), sec:uc-close (U9);
- lem:uc-fourier-count, last sentence (U10): which index sets J_* = 15,000,015 and lem:uc-n-iota refer to;
- def:uc-choice (U11), lem:uc-admissible (U12–U14), lem:uc-lambda (U15): P-D0's T6–T9, T12 at the new choice; U14 adds
  ε_K < 0.998ε_Υ ≤ ε_g − 2ε, which the bases use;
- lem:uc-n-iota (U16, U17), prop:uc-explicit (U18), thm:uc-integer (U19: "with the index sets of def:uc-choice",
  eq:uc-lower qualified as cor:is-lower, for the index sets as constructed, beside 1.403·10²⁰ at every choice and
  3R > 1.40639·10²⁰ at the choice), prop:uc-dependence (U20: Part 1, and either family of index sets, which sec:tr
  needs), rem:uc-missing (U21);
- cor:is-lower (U22, U22b): the clause and the sentence on ε_K = 1.6747·10⁻¹⁷, the former choice, removed (true but
  pointing at a choice the paper no longer makes; optional);
- sec:cs opening (U23), lem:cs-levels (U24), lem:cs-iterations (U25), lem:cs-rest (U26), prop:cs-cstar and
  rem:cs-sharpness (U27), sec:cs-small opening (U28, R_base), lem:cs-sharp (U29, U30), lem:uc-small-orders (U31–U35),
  rem:uc-small-reading (U36), prop:uc-d-small (U37–U39), prop:uc-data-order (d) (U40, U41); "with the index sets as
  constructed and the choices of def:uc-choice" becomes "with the choices of def:uc-choice" in prop:cs-cstar,
  lem:uc-small-orders, prop:uc-d-small and prop:uc-data-order (d);
- sec:tr: the opening (U41a: the section keeps the index sets as constructed; the smaller sets are shown to serve at
  the computational point only); thm:tr-transfer (iii) (U42: N̄_Λ := N̄(h), N₁ removed; "with the index sets as
  constructed" is P-D0's T16); rem:tr-scope (U43a, U43: (iii) concerns the index sets as constructed; the
  threshold 1.45·10⁻¹⁹; the lower bounds of (ii) and prop:tr-mu-small are for the index sets as constructed; the flat
  sets are proved to serve at the computational point only); sec:tr-proof (iii) (U44a, U44, U45: lem:uc-admissible with
  the index sets as constructed, ε_K < μ(h) ≤ μ_G < 0.998ε_Υ instead of N₁); prop:tr-fail (U46); the paragraph after
  prop:tr-mu-small (U47).

Other chapters: 00-front (U48), 01-introduction (U49), 03-theorems (U50 after thm:settling; U50a, the constants item:
"of the index sets" and the transfer for the index sets as constructed), 90-scope (U51–U53).

Not changed, and still true: cor:uc-two-offsets, thm:is-gap (its "ε_K = 1.6747·10⁻¹⁷ is admissible" is a statement
about the index sets as constructed), lem:is-gap-z, prop:is-count, rem:gap-sums, the "as constructed" sentences of
sec:sp, thm:uc-reduction as P-D0 leaves it (its closing sentence already says "for the index sets as constructed"),
lem:uc-gaps (P-D0's T10, T11), lem:uc-dr, def:cs-choices, lem:cs-elem, lem:cs-transforms, lem:cs-null, lem:cs-fourier,
lem:cs-base, prop:ec-rounds, prop:tr-lambda, def:tr-excess, prop:tr-mu-small.

## 5. sec:tr once the flat set serves (listed, not rewritten)

The texts above keep sec:tr for the index sets as constructed, where every statement stays true. A version for
ℰ^φ_ind, ℰ^(ι,φ)_ind at h ≠ 10⁻⁶ would first need thm:is-flat-serves proved at h (its index-set part concerns □^Υ_b,
which does not involve h, and the physical states, whose offsets are at least 1, so the extension is plausible but is
not proved). Then:

- **def:tr-excess.** μ(h) (through m(y) of lem:is-reduction, with the increments 𝔡₀ and 𝔡₁) and N̄(h) (through
  1/(2𝔡₀𝔡₁)) would be replaced by μ♭(h) := min({μ♭} ∪ {(⌊y_ι/𝔡₁⌋ + 1)𝔡₁ − y_ι : ι ∈ Z₃(h)}), with μ♭(h) ≥ μ(h) as
  Λ^φ ⊂ Λ, and a count linear in the y_ι, N̄♭(h) := 59,377,257 + Σ_(ι∈Z₃(h))(⌊(y_ι + ε_+)/𝔡₁⌋ + 1), the analogue of
  the count in cor:is-flat; its bound would grow like h^(−1/2) with another constant.
- **prop:tr-lambda.** (a) "the increments of real part below 1 are 𝔡₀ and 𝔡₁" becomes 𝔡₁ alone, and the description
  becomes {ι + q𝔡₁ : q𝔡₁ ≤ y_ι + ε_+}; (b) "(G) iff ε_K < μ(h)" stays true for the index sets as constructed and would
  read "(G) iff ε_K < μ♭(h)" for Λ^φ, with ε_K < ε_Υ asked besides; (c) the linear count.
- **thm:tr-transfer.** (ii) is a lower bound for the index sets as constructed only; for Λ^φ the bound of
  prop:ec-rounds at ε_K < min(ε_Υ, μ♭(h)) would replace it, and it exceeds the universal 1.403·10²⁰ only where
  μ♭(h) < ε_Υ. (iii) would take ℰ^φ_ind, ε_K < ε_+ < min(μ♭(h), 0.998ε_Υ) and N̄_Λ := N̄♭(h); its closing sentence
  (μ(10⁻⁶) = μ_Z, cor:is-lower) would refer to μ♭_Z and cor:is-flat.
- **prop:tr-mu-small** uses w_* = 356327𝔡₀ + 1116082𝔡₁, so 𝔡₀ as an increment, and does not apply to Λ^φ; its analogue
  would come from a root y_ι(h) crossing a multiple of 𝔡₁ and would need its own proof.
- **The sec:tr opening** (input (e), "the gap of (G) becomes the least excess μ(h)"), **sec:tr-proof (iii)** (the list
  of h-independent statements would need def:is-flat-set through thm:is-flat-serves, and cor:is-flat is h-dependent
  through Z₃), **rem:tr-scope** ("its bound is a number only once μ(h) is known", "N̄(10⁻⁶) ≤ 909,507,124,095,312"),
  and the sentences built on them (chapter 71 opening, rem:ec-point-outside, rem:ec-lb-unbounded, 03-theorems constants
  item, 90-scope) would follow.
- prop:tr-fail, prop:tr-measure, the roots of sec:tr-roots and prop:tr-eps, prop:tr-inputs do not depend on the index
  sets and would stay.

## 6. Texts
