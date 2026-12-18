# RR12 — Ch 18, 27-s08-iota-normal.md

**Unit.** RR12, chapter 18 (normal operator at ι⁺), lines 1–1680 of the chapter, read in full and in order.

**Files read** (md5 taken at the start; line numbers below refer to these versions):

| file | md5 | lines read |
|---|---|---|
| chapters/27-s08-iota-normal.md | b3c0e02799f923bc7b0e28991131d57c | 1–1680 (all) |
| chapters/24-s05-dynamics.md | abecb1c6d11d31d3ab4355fc1457ef14 | 653–700, 800–1030, 1140–1180, 1260–1300 (cited statements only) |
| chapters/21-s02-spectral-high.md | e45967d8ccbbdebe011df02980dae224 | 108–130, 222–235, 845–960 (cited statements only) |
| chapters/26-s07-energy.md | 2a1fb9ba24ca49141801283b0550ea60 | near 182 (the constant C ≥ 4(r′_0 + 1)) |
| chapters/20-s01-spectral-bounded.md, 22-s03-spectral-low.md | 37499aa4…, 2314990b… | labels only |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | all |

**Time.** Started Fri Dec 18 06:03:28 UTC 2026 (`date -u`); ended Fri Dec 18 06:44:06 UTC 2026 (`date -u`), for
this session. The work was interrupted once and resumed; nothing from an earlier referee existed (RR12/ was empty).

**Checked by computation.** Python 3.13.18, sympy 1.14.0 (exact symbolic), mpmath 1.3.0 (Bessel residuals and
asymptotics, numeric samples), fractions.Fraction (exact sampling). No program of the paper's pipeline was used. All
scripts are in RR12/checks/ and each ends with "ALL PASS":

- c01_setting.py: coordinate fields of eq:ii-f-1-1, density and weights, Mellin and Plancherel shift, both forms of
  eq:ii-f-1-6, the Minkowski check in dimension n, eq:ii-f-1-8, both forms of eq:ii-f-1-13 and their consistency.
- c02_hamilton.py: eq:ii-f-3-9 to eq:ii-f-3-12 from canonical coordinates, the normalisation of eq:ii-f-1-15/1-16,
  radial points for real z, β_ϱ and 𝖧ϕ in (R1)–(R4), the flows on o_sf, and the dilation conjugacy of the families.
- c03_thresholds.py: 𝐤, κ̃ at F_I and F_K, Y_𝐨 and 𝐨*, the four thresholds 𝒯 of (R1)–(R4) and their reduction to
  eq:ii-f-1-17 and eq:ii-f-3-1, including the comparison with the 3+1 case.
- c04_imparts.py: Q_0 = −R⁻¹(4 + 2 Re S_0), real and imaginary parts, eq:ii-f-3-7, the commutators of Lemma 4-1, the
  density correction in dimension n, the symbol of h(−2R⁻¹R∂_R), (R3)(ii).
- c05_lemma21.py: Lemma 2-1 (a)–(c) (finding n1, finding m2).
- c06_tf.py: eq:ii-f-3-14, N_tf, the remainder class, weight conversions and steps (2)–(4) of Lemma 3-6 (finding m1).
- c07_misc.py: covering of σ by the families, the scaling P_(h,z) = z²P_(h/z,1), Lemma 4-1 (a), (c), the symbols of
  L and z⁻¹L, the time-function constants.
- c08_lowfreq.py: the Bessel reduction of Lemma 5-4 (ODE residuals, weights, asymptotics, Wronskian, adjoint),
  Lemma 5-8 (conjugations, Fourier rules on a Gaussian, eq:ii-f-5-12 to 5-14, ρ_0f and ρ_K in v).
- c09_monotone.py: the local example of finding M1.
- make_patches.py: builds patches.json and checks each old string occurs once and each new line is ≤ 120 characters.

**Counts.** M: 1. m: 3. n: 4.

---

## Findings

### RR12-M1 (M) — monotonicity of 𝖻_+ on a neighbourhood is not established (lem:ii-f-3-4 (c), (e))

**Where.** 27-s08-iota-normal.md:963–967 (proof of [[lem:ii-f-3-4]] (c), used again in (e) and line 989, and so in
[[prop:ii-f-3-1]] and the uniform estimates built on it, e.g. 28-s09 line 202 and 38-s19 line 1017).

**Text.**
> 𝖻_+ is non-increasing along 𝖧 on a neighbourhood of these curves by [[eq:ii-f-1-17]] ([[def:ii-c-2-4]] (1) pulled
> back). Along o_sf use [[prop:ii-f-2-5]] for 𝐏 = P̃, ς = +1, … 𝖻_+ is non-increasing along 𝖧 = 2R∂_R on o_sf (the same
> flow as at z = 1), and 𝖻_mid is constant.

**What is wrong.** [[prop:ii-f-2-5]] (line 679) asks for "a neighbourhood U_0 of γ([−T, 0]) on which ς𝖧_z𝖻 ≤ 0 for
z ∈ Z", and the requirement is real: in (D7) the commutator of the weight carries 𝖧𝖻 times log ρ_sf⁻¹ on the whole
support of the commutant, and ch. s02 says so itself (sec:i-b-1-4, line 121: monotonicity "on a neighbourhood W of
Σ"; the remark after cor:i-b-4-6-prime, line 877: "a positive value of 𝖧𝖻 off the characteristic set but on the
support of a commutant could not be absorbed"). Two things are missing.

1. What is cited gives the sign on the characteristic set only. [[def:ii-c-2-4]] (1) (24-s05:834) is "±𝖧𝗌 ≤ 0 on
   ∂Σ^±", [[prop:ii-c-5-1]] (2) (24-s05:1152) is "±𝖧_G𝗌 ≤ 0 on ∂Σ^± over Ω_*", and its proof (24-s05:1269–1294)
   works on ∂Σ⁺ only; the chapter's own transfer (line 228) says "𝖻_± is non-increasing along the future flow over
   sf". Nothing gives 𝖧𝖻_+ ≤ 0 off Σ_1, for 𝐏 = P (z = 1 field) along Σ_1 ∖ o_sf either.
2. Along o_sf the operator is P̃ with c_z = z⁻¹, z = 1 + iy. Its field over sf is that of p_t = 2ξ + t((1 + 2R)ξ² +
   |η|²), t = Re(z⁻¹) = 1/(1 + y²) (by (D8) and eq:ii-f-3-11 at ĥ = 0). It equals the z = 1 field on o_sf only; off
   o_sf it is the fibre-dilation conjugate of it (c02), so even a sign on a neighbourhood for z = 1 does not give
   one for z = 1 + iy. The chapter makes the same point itself for real z in rem:ii-f-families (lines 736–739).

**Evidence.** c09_monotone.py (sympy, exact): near o_sf over R ∈ [½, 2] (no radial set there), 𝖻 = cξ + (c − ε)Rξ²
+ ¼(2c + ε′)|η|² has 𝖧_1𝖻 = −2εRξ² − ε′|η|² + O(3) < 0 on a whole punctured neighbourhood of o_sf (sampled maximum
−2.4·10⁻⁹ for c = 1, ε = ε′ = 1/100), while 𝖧_t𝖻 = 2R(c(1 − t) − ε)ξ² − (2c(1 − t) + ε′)|η|² + O(3), which is > 0 at
η = 0, R = 1, ξ = ±10⁻³ for t = 9/10 (z = 1 + i/3). On Σ_t itself 𝖧_t𝖻 < 0, so the example is consistent with every
property cited; the positive part sits off Σ_t, where (D7) needs the sign.

**Repair.** REPAIR NEEDED. Two routes.
(a) Strengthen the order requirement: ask in [[prop:ii-c-5-1]] (2) and [[def:ii-c-2-4]] (1), hence in
eq:ii-f-1-17, for ±𝖧𝗌 ≤ 0 on a neighbourhood of ∂Σ^± (the form s02 already uses), and check that the construction of
sec:ii-c-5-2 gives it (there 𝖧𝗌 = −(s_in − s_out)𝖧χ and 𝖧χ ≥ 0 is shown on ∂Σ⁺ only, 24-s05:1269–1292; it must be
shown, or arranged by the choice of the cut-offs, on a neighbourhood). Near o_sf over (ι⁺)° take 𝖻_± depending on the base point only; then 𝖧_t𝖻 = (∂_ξp_t)R∂_R𝖻
there and ∂_ξp_t = 2 + O(|ξ|), so 𝖧_t𝖻 ≤ 0 for every t as soon as R∂_R𝖻 ≤ 0, which is the z = 1 sign on o_sf.
(b) Keep the hypothesis on Σ only and absorb the excess: near o_sf the positive part of 𝖧_t𝖻 is O(p_t²) at η = 0
(c09: ½(c(1 − t) − ε)Rp_t² to leading order) and in general O(|ζ|²); with log ρ_sf⁻¹ in front it is controlled by
the case-(B) term ℓσ(𝒜) for Im z ≥ ν, and elsewhere by ‖G𝐏u‖ at the cost of a logarithm, which the ρ_sf^(δ) margins
of the orders can pay.
Confidence that the gap is real: high. Confidence that the lemma survives by (a): fairly high; by (b): moderate.

### RR12-m1 (m) — an inequality in step (2) of lem:ii-f-3-6 is false; the lemma survives

**Where.** 27-s08-iota-normal.md:1086–1088.

**Text.** "ρ_tfρ_sf^(2δ_♭−1) = ρ_tf^(2δ_♭)ρ_tf^(1−2δ_♭)ρ_sf^(2δ_♭−1) ≤ (ρ_tfρ_sf)^(2δ_♭) = h^(2δ_♭)", then "≤ h^(2δ_♭)"
and "bounded by Ch^(2δ_♭)‖u‖_𝐨".

**What is wrong.** On supp χ_tf put q = ρ_tf/ρ_sf < 1. Then ρ_tfρ_sf^(2δ_♭−1)/h^(2δ_♭) = q^(1−δ_♭)h^(−δ_♭), which is
unbounded as h → 0 for fixed q; the printed bound fails. The correct bound is ρ_tfρ_sf^(2δ_♭−1) =
ρ_tf^(2δ_♭)q^(1−2δ_♭) ≤ ρ_tf^(2δ_♭) ≤ (ρ_tfρ_sf)^(δ_♭) = h^(δ_♭) (as ρ_tf² < ρ_tfρ_sf = h).

**Evidence.** c06_tf.py: exact identity, and mpmath values at δ_♭ = 1/16, q = 0.99: the ratio is 0.551, 0.313,
0.0991, 0.00991 at h = 10⁻⁴, 10⁻⁸, 10⁻¹⁶, 10⁻³², against h^(2δ_♭) = 0.316, 0.1, 0.01, 10⁻⁴ (fails) and h^(δ_♭) = 0.562,
0.316, 0.1, 0.01 (holds).

**Consequence.** The contribution of step (2) is Ch^(δ_♭)‖u‖_𝐨, not Ch^(2δ_♭)‖u‖_𝐨. The lemma's eq:ii-f-3-16 carries
h^(δ_♭) and the absorption in the proof of [[prop:ii-f-3-1]] needs only a positive power, so no result changes.

**Repair.** patches.json, id RR12-m1 (lines 1086–1089 rewrapped).

### RR12-m2 (m) — wrong operator classes in lem:ii-f-2-1 (c); the conclusion holds

**Where.** 27-s08-iota-normal.md:386–387.

**Text.** "R⁻¹(iz + hR∂_R) ∈ ρ_cf⁻¹Diff¹_(𝒱_ħ), hR∂_R + h(c + S_0) ∈ Diff¹_(𝒱_ħ)".

**What is wrong.** R⁻¹ = ρ_cf⁻¹ρ_tf⁻¹ (up to smooth positive factors), so R⁻¹·iz is not in ρ_cf⁻¹Diff¹ (ρ_cf R⁻¹ is
unbounded at R = h → 0); the correct classes are ρ_cf⁻¹ρ_tf⁻¹Diff¹ and ρ_tfDiff¹. The product, which is what (c)
needs, is still in ρ_cf⁻¹Diff² ⊂ ρ_cf⁻²Diff²: hR∂_R + h(c + S_0) = (h + R)(V_1 + ρ_sf(c + S_0)) and R⁻¹(iz +
hR∂_R)(h + R) = ρ_cf⁻¹(iz + (h + R)V_1) + h.

**Evidence.** c05_lemma21.py (sympy, exact): both identities, and ρ_cf·R⁻¹ → ∞ along R = h → 0.

**Repair.** patches.json, id RR12-m2 (lines 386–387 rewrapped).

### RR12-m3 (m) — "ℓ𝒜 is part of 𝒫_1" for a second-order 𝒜

**Where.** 27-s08-iota-normal.md:681 ([[prop:ii-f-2-5]]), used at 896 ((R2) of [[lem:ii-f-3-3]]) and 965.

**Text.** Line 681: "|ℓ| ≤ Ch (then ℓ𝒜 ∈ Ψ^(𝐦−𝐞), as h ≤ 2ρ_sf, and is part of 𝒫_1)"; line 896: "when ℓ < 0, |ℓ| ≤
hγ_+ and ℓ𝒜 is part of 𝒫_1".

**What is wrong.** The parenthetical is right for 𝒜 ∈ Ψ^(𝐦−𝐞_1) as in (D3) (line 570). At lines 896 and 965 it is
applied with 𝒜 = h² Re N⁰(0), which [[lem:ii-f-3-2]] (b) (lines 756–757) places in Ψ^𝐦: then ℓ𝒜 ∈ hΨ^𝐦 has differential
order 2 and is not in Ψ^(𝐦−𝐞), the class (D3) requires of 𝒫_1. It is in that class microlocally at finite
frequencies, which is all the commutator argument uses (the commutant is microsupported in U_0, and [[rem:i-b-4-7]]
(a) treats such a term the same way), so no result changes; the hypothesis as stated is not met.

**Evidence.** Classes read from (D3), lem:ii-f-3-2 (b) and 𝐞 = (1; 0, 0, 0; 1), 𝐞_1 = (1; 0, 0, 0; 0).

**Repair.** patches.json, two entries with id RR12-m3 (line 681 and line 896).

### RR12-n1 (n) — lem:ii-f-2-1 (a): 2h should be 4h

**Where.** 27-s08-iota-normal.md:379. **Text.** "so h ≤ 2ρ_sf ≤ 2h". **What is wrong.** With ρ_K ∈ [½, 1], ρ_sf =
h/(h + ρ_K) ≤ 2h, so 2ρ_sf ≤ 4h; ρ_sf ≤ h fails at ρ_K = ½ (h = 1/100 gives ρ_sf = (100/51)h). The half used later
(h ≤ 2ρ_sf, line 681) is right. **Evidence.** c05_lemma21.py. **Repair.** patches.json, RR12-n1: "2h" → "4h".

### RR12-n2 (n) — a stray factor i

**Where.** 27-s08-iota-normal.md:796. **Text.** "−2h²R⁻¹R∂_R(c + S_0) = −2ĥR(1 + ĥ)iV_1(…)". **What is wrong.** With
V_1 = (h/(h + R))R∂_R and ĥ = h/R, h²R⁻¹R∂_R = ĥR(1 + ĥ)V_1; there is no i. Nothing depends on it (the term vanishes at
R = 0 either way). **Evidence.** c04_imparts.py. **Repair.** patches.json, RR12-n2.

### RR12-n3 (n) — position of the radial sets for real z

**Where.** 27-s08-iota-normal.md:738 (rem:ii-f-families). **Text.** "for real z ≠ ±1 these sets lie at ξ_cħ = ∓2z".
**What is wrong.** For real z the incoming radial set over cf lies at ξ_cħ = −2z for both signs (at z = ±1 this is
∓2, eq:ii-f-1-14); with the lower sign the printed value 2z is near −2 for z near −1, where the set is near +2. The
remark's point is unaffected. **Evidence.** c02_hamilton.py (radial points at R = 0: ξ_cħ ∈ {0, −2z}). **Repair.**
patches.json, RR12-n3.

### RR12-n4 (n) — normalisation of eq:ii-f-1-15

**Where.** 27-s08-iota-normal.md:200–202. **Text.** "its Hamilton field … is 𝖧_I := H_(x_I⁻²G_(ι,1)) = (ξ − 1)(…)".
**What is wrong.** In the chapter's convention (H the Hamilton field in canonical coordinates, eq:ii-f-3-9 writing
h⁻¹H_g), the right side is h⁻¹H_(x_I⁻²G_(ι,1)); line 832 itself identifies eq:ii-f-1-15 with h⁻¹H_g on {p = 0}, while
eq:ii-f-1-16 is H itself. A positive factor; no sign or conclusion changes. **Evidence.** c02_hamilton.py (ratio of
classical field to the printed right side is h in each component). **Repair.** patches.json, RR12-n4.

---

## Hardest steps checked and found right

- The four thresholds of [[lem:ii-f-3-3]] (R1)–(R4), the orders 𝐤 and κ̃ at F_I and F_K, and their reduction to
  eq:ii-f-1-17 and eq:ii-f-3-1, including the comparison with the 3+1 case (c03).
- The Hamilton fields eq:ii-f-3-9 to eq:ii-f-3-12 from canonical coordinates, the source/sink types and β_ϱ at the
  four radial sets, and 𝖧ϕ in each case (c02).
- Q_0 = −R⁻¹(4 + 2 Re S_0) exactly, eq:ii-f-3-7 and eq:ii-f-3-8, and the density correction −nĥξ in dimension n (c04).
- [[lem:ii-f-4-1]] commutators and [[lem:ii-f-4-2]] 𝒯^(k) ≥ 𝒯 (c07, c03).
- The tf normal operator eq:ii-f-3-14 and the weight conversions of [[lem:ii-f-3-6]] apart from m1 (c06).
- The Bessel reduction and adjoint in Lemma 5-4, and the Fourier and conjugation identities and exponents of Lemma 5-8
  (c08); the dyadic sums of Lemma 5-7 (by hand).
- [[lem:ii-f-1-4]] time-function constants (C′(1 + C/2) ≤ 1, C ≥ 4 ⇒ R ≥ 2) and the uniqueness argument of
  sec:ii-f-1-4 (c07 and by hand).
- Lemma 2-2, (D3) and (D6), the Schur-test exponents, the index argument of Lemma 5-6 and Corollary 5-9 (by hand).

Checked and not reported: at the boundary |σ| = √2/h_0 of the families the value h = h_0 is reached, which is
immaterial; [[lem:ii-f-3-2]] (b) "𝔢 does not depend on R … on all of ι⁺" is a choice each estimate can make.

**Lines not reached.** None.
