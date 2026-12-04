# Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants: Dual-Basis Closure, RG Evolution, and UV Consistency Bounds

**Twenty-six measured numbers are placed in one index of four tiers, and five instruments are taken to the point where each stops: a permutation of the index, whose identities hold for every assignment of positive numbers; a change of unit basis, which moves no dimensionless number; five closure operators, which see the shape of the index and not its values; one-loop running, which carries three of the values from one scale to another without fixing any of them; and the consistency inequalities proposed for quantum gravity, which the measured values satisfy. No value among the twenty-six is derived.**

**Matthew Lach** · Independent Researcher · 4 December 2026

---

## Abstract

The Standard Model of particle physics with massive Dirac neutrinos, together with a cosmological constant, has twenty-six dimensionless parameters in Baez's count: three gauge couplings, the cosmological constant in Planck units, the Higgs mass and vacuum value, four quark-mixing and four lepton-mixing parameters, and twelve fermion masses, every mass divided by the Planck mass. This paper arranges them in an index of four tiers holding 4, 10, 6 and 6 slots and reports what can be established about the arrangement and about the values, each statement with its status.

Four facts concern the arrangement alone. The index permutation S, a tier swap composed with a generation shift, has two 6-cycles, three 4-cycles and two fixed points, has order 12, and is unchanged by the relabelling that moves the cosmological constant to the first slot; 7.293 × 10²¹ permutations of 26 points share its cycle type. The product of the step ratios around any cycle of any permutation equals 1 for every assignment of positive numbers, so no cycle product tests a value. The unit basis (G, ℓ, ħ), with ℓ the Planck length, is related to (c, ħ, G) by an invertible change of exponents of determinant −3/2 and leaves every dimensionless number where it was. And the five closure operators of the hierarchy law return 34, 34, 28, 34 and 26 cells on the 26 addresses: the excess is produced by rows of unequal length, depends on the order in which the tiers are listed, and vanishes on each of the four blocks the index is made of.

Three measurements concern the values. The index pairs each quark with the lepton in the same slot; the variance of the six log-ratios is 20.43, and 129 of the 720 possible pairings have a smaller one. The mean step of the values under S is 12.74 decades against 10.76 ± 1.69 for a log-uniform control, and two steps, into and out of the cosmological constant, carry 243 of the 331 decades. At one loop the three gauge couplings cross pairwise at 1.0 × 10¹³, 2.4 × 10¹⁴ and 9.2 × 10¹⁶ GeV, four decades apart, and agree with published three-loop values to better than one percent up to 10¹² GeV.

Two conjectured consistency conditions are evaluated at the measured values. The Festina Lente inequality holds for the electron with a margin of 34 decades, and the magnetic weak-gravity cutoff lies at 7.4 × 10¹⁷ GeV, a factor 8 above the highest crossing. The de Sitter entropy is 3.31 × 10¹²². The fourth root of the vacuum energy density, 2.24 meV, lies a factor 3.9 below the square root of the smaller neutrino mass-squared splitting, a proximity that is recorded and not explained. A model in which a local readout factor multiplies a probe's rest energy is examined as a hypothesis: it is the geodesic motion of a conformally rescaled metric, and it turns fourteen of the twenty-six constants into fields. As stated it predicts nothing, because four things it needs are not given. Supplied in the most economical way, they make it a scalar–tensor theory of gravity with a Yukawa force of strength α² and range λ, in which the density is averaged over the range and the coefficient of the density term is −4πα²(λ/ℓ)². Published tests of the inverse-square law exclude gravitational strength at every range above 38.6 μm, and the one version with a fixed range, the Compton wavelength 88.1 μm of the vacuum energy scale, is refuted at gravitational strength.

---

## §0 · The result

**Every exact statement in this paper is a statement about the index; every statement about the values is a measurement; no value is derived.**

A hierarchy of constants can mean two things. It can mean an arrangement: a table with rows and columns, a rule for moving between slots, a choice of units. Or it can mean an explanation: a reason the numbers are the numbers they are. The two are easy to confuse, because an arrangement produces identities, and an identity that holds on the measured values looks like a law they obey. The work of this paper is to separate the two for one arrangement of the twenty-six dimensionless parameters of known physics. Each instrument applied to the index is followed until it is clear which kind of statement it makes.

The title names three instruments. The law is the hierarchy law of mathematical languages (Lach 2026), which fixes how five closure operators on a finite index contain one another; what it deduces here is the content of §8, and it deduces nothing about a value. The dynamics is the renormalisation-group running of §6, the one place in the paper where a value changes. The consistency bounds are the inequalities of §7.

**What is established.**

1. **The permutation.** S has cycle type 6², 4³, 1² and order 12; the tier swap and the generation shift commute; the relabelling to the gravity-first layout commutes with S, so the two layouts carry the same permutation of the constants. EXHAUSTIVE over the 26 slots, and PROVED (Proposition 2). The cycle type is shared by 7,293,320,694,563,904,000,000 permutations. PROVED (Proposition 3).

2. **The telescoping identity.** Around every cycle of every permutation of a finite set, the product of the step ratios of any positive assignment is 1. PROVED (Theorem 1); SAMPLED on 200 random rational assignments.

3. **The two unit bases.** In the basis (G, ℓ, ħ) the speed of light is (Għ/ℓ²)^(1/3), the Planck mass (ħ²/(Gℓ))^(1/3), and the change of basis is invertible. PROVED (Theorem 2), each identity verified on exact rational exponent vectors. A dimensionless number has the same value in both (Corollary 2), and the one relation among c, G, ħ and ℓ distinguishes no three of them (Proposition 4).

4. **The reference values.** Table 1 gives the twenty-six at stated conventions, every input CITED. The cosmological constant in Planck units is Λℓ² = 2.85 × 10⁻¹²², MEASURED from the Planck 2018 parameters; the values span 122 decades.

5. **The pairing test.** The slot pairing of quarks with leptons has variance 20.43 in log₁₀ of the mass ratio; 129 of the 720 bijections have less. EXHAUSTIVE over the 720. Of the 20.43, a single gap between charged leptons and neutrinos carries 20.14. MEASURED.

6. **The step-ratio control.** Mean step 12.74 decades; control 10.76 ± 1.69. SAMPLED, 20,000 draws, seed 2026. Two steps of the 26 carry 243 of 331 decades. MEASURED.

7. **One-loop running.** Pairwise crossings at 1.0 × 10¹³, 2.4 × 10¹⁴ and 9.2 × 10¹⁶ GeV; no common point; the one-loop values lie within one percent of published three-loop values at 10⁵, 10⁸ and 10¹² GeV. MEASURED from CITED couplings and CITED coefficients.

8. **The consistency conditions.** Festina Lente for the electron: 3.07 × 10⁻⁹⁰ against 2.08 × 10⁻¹²⁴. Magnetic weak-gravity cutoff: 0.0604 Planck masses. De Sitter entropy 3.31 × 10¹²². All MEASURED; the inequalities themselves are conjectures, CITED.

9. **The five closures.** Sizes 34, 34, 28, 34, 26 on the 26 addresses; the seven lawful containments hold; the order excess is 8 in the stated tier order and 0 in exactly two of the 24 orders; no order closes the index in all five languages; each of the four blocks is closed in all five. EXHAUSTIVE. The order excess is the sum over tiers of the longest tier so far minus the present one. PROVED (Proposition 6).

10. **The readout hypothesis.** The probe action with a readout factor Φ is the geodesic action of the metric Φ²g. PROVED (Proposition 7). It makes the fourteen mass slots position-dependent (Corollary 4). Completed by a field equation, Φ is a Yukawa field of strength α² and range λ, the density is averaged over λ, and the coefficient of the density term is −4πα²(λ/ℓ)². PROVED (Proposition 8). With the coherent rate at its quantum bound, the ratio χ is constant in matter and κ cannot exceed 2/π. PROVED (Proposition 9). Gravitational strength is excluded at every range above 38.6 μm, CITED, and the version whose range is 88.1 ± 0.6 μm, the Compton wavelength of the vacuum scale, is refuted at that strength. MEASURED.

**What is not established.** No relation in this paper fixes any of the twenty-six from the others or from fewer inputs. The slot pairing of quarks with leptons is not distinguished by the test applied to it. The three gauge couplings do not meet at one loop with the field content assumed. The proximity of the vacuum energy scale to the neutrino mass scale is a ratio of 3.9, with no mechanism offered. The readout hypothesis as stated makes no prediction; completed as in §9.2 it has two free parameters, and nothing in this paper fixes either. §10 says what a derivation would have to look like.

**Status words.** PROVED: a proof is written out here; where the statement has an arithmetic instance, the paper's check computes that instance in exact integers or rationals. EXHAUSTIVE: a procedure visited every case of a named finite family (the 26 slots, the 720 bijections, the 24 tier orders). SAMPLED: a seeded pseudorandom sweep of a stated size. CITED: taken from the literature, with the source. MEASURED: a number computed from cited data by a stated procedure, at the precision printed. REFUTATION: a claim disproved by an explicit witness. A hypothesis is called a hypothesis in plain words and carries no status.

---

## §1 · Definitions

**D1 (The twenty-six).** Baez (2011) counts the dimensionless parameters of the Standard Model with massive neutrinos and a cosmological constant: six quark masses; four parameters of the Cabibbo–Kobayashi–Maskawa matrix; six lepton masses; four parameters of the Pontecorvo–Maki–Nakagawa–Sakata matrix; the Higgs mass; the Higgs vacuum value; the U(1), SU(2) and SU(3) couplings; and the cosmological constant. Masses and the vacuum value are divided by the Planck mass m_Pl = (ħc/G)^(1/2), and the cosmological constant Λ is multiplied by the square of the Planck length ℓ = (ħG/c³)^(1/2).

The count rests on three conventions, all Baez's and all kept here. Neutrinos acquire Dirac masses; Majorana masses would add two phases. The strong CP angle is not counted. And the list is a set of coordinates on a parameter space, not the space itself: a coupling may be replaced by its square, an angle by its sine, the hypercharge coupling g′ by g₁ = √(5/3) g′. A statement that changes under such a replacement is a statement about the coordinate. The neutrino masses are those of the mass eigenstates ν₁, ν₂, ν₃, which is where a mass belongs.

**D2 (The index).** The index X is the set of 26 addresses (t, j) with tier t ∈ {1, 2, 3, 4} and slot j running from 1 to nₜ, where (n₁, n₂, n₃, n₄) = (4, 10, 6, 6). Slot (t, j) is written t.j. Tier 1 holds the three gauge couplings and Λℓ². Tier 2 holds the Higgs mass and vacuum value in slots 1 and 2, the quark-mixing parameters in slots 3 to 6 and the lepton-mixing parameters in slots 7 to 10. Tier 3 holds the quark masses in the order u, d, c, s, t, b, and tier 4 the lepton masses in the order e, ν₁, μ, ν₂, τ, ν₃, so that slot j of tier 3 and slot j of tier 4 belong to the same generation. Table 1 lists the 26 with their reference values; §4 gives the sources. The four-tier arrangement is this paper's and is not part of Baez's count. Baez remarks that 22 of the 26 describe the Higgs boson or its interactions with other particles; those 22 are tiers 2, 3 and 4, and the four that remain are tier 1.

**Table 1. The index and its reference values.**

| slot | constant | reference value | convention |
|---|---|---|---|
| 1.1 | g₁ = √(5/3) g′ | 4.612 × 10⁻¹ | MS-bar, 91.1876 GeV |
| 1.2 | g₂ | 6.510 × 10⁻¹ | MS-bar, 91.1876 GeV |
| 1.3 | g₃ | 1.210 | MS-bar, 91.1876 GeV, six flavours |
| 1.4 | Λℓ² | 2.845 × 10⁻¹²² | from H₀ and Ω_Λ |
| 2.1 | m_H / m_Pl | 1.025 × 10⁻¹⁷ | |
| 2.2 | v / m_Pl | 2.017 × 10⁻¹⁷ | v = (√2 G_F)^(−1/2) |
| 2.3 | sin θ₁₂, quarks | 2.252 × 10⁻¹ | standard parametrisation |
| 2.4 | sin θ₂₃, quarks | 4.189 × 10⁻² | |
| 2.5 | sin θ₁₃, quarks | 3.763 × 10⁻³ | |
| 2.6 | δ, quarks | 1.154 | radians |
| 2.7 | sin² θ₁₂, leptons | 3.070 × 10⁻¹ | |
| 2.8 | sin² θ₂₃, leptons | 5.330 × 10⁻¹ | normal ordering |
| 2.9 | sin² θ₁₃, leptons | 2.170 × 10⁻² | normal ordering |
| 2.10 | δ, leptons | 3.801 | radians; 1.21 π |
| 3.1 | m_u / m_Pl | 1.769 × 10⁻²² | MS-bar, 2 GeV |
| 3.2 | m_d / m_Pl | 3.850 × 10⁻²² | MS-bar, 2 GeV |
| 3.3 | m_c / m_Pl | 1.043 × 10⁻¹⁹ | MS-bar, at m_c |
| 3.4 | m_s / m_Pl | 7.609 × 10⁻²¹ | MS-bar, 2 GeV |
| 3.5 | m_t / m_Pl | 1.414 × 10⁻¹⁷ | direct measurement |
| 3.6 | m_b / m_Pl | 3.429 × 10⁻¹⁹ | MS-bar, at m_b |
| 4.1 | m_e / m_Pl | 4.185 × 10⁻²³ | pole mass |
| 4.2 | m_ν₁ / m_Pl | 8.191 × 10⁻³² | benchmark, 1 meV |
| 4.3 | m_μ / m_Pl | 8.654 × 10⁻²¹ | pole mass |
| 4.4 | m_ν₂ / m_Pl | 7.187 × 10⁻³¹ | benchmark |
| 4.5 | m_τ / m_Pl | 1.455 × 10⁻¹⁹ | pole mass |
| 4.6 | m_ν₃ / m_Pl | 4.113 × 10⁻³⁰ | benchmark |

**D3 (The permutations).** The tier swap τ exchanges (3, j) with (4, j) for every j and fixes tiers 1 and 2. The generation shift σ sends (t, j) to (t, j + 2), slots taken modulo 6, in tiers 3 and 4; sends (1, j) to (1, j + 1) modulo 4; advances the quark-mixing slots 2.3 → 2.4 → 2.5 → 2.6 → 2.3 and the lepton-mixing slots 2.7 → 2.8 → 2.9 → 2.10 → 2.7; and fixes 2.1 and 2.2. The index permutation is S = σ ∘ τ. The relabelling ρ sends (1, j) to (1, j + 1) modulo 4 and fixes every other address; it carries the gauge-first layout of tier 1, (g₁, g₂, g₃, Λℓ²), to the gravity-first layout, (Λℓ², g₁, g₂, g₃). The permutation in the gravity-first layout is S_G = ρ ∘ S ∘ ρ⁻¹.

**D4 (Assignments and steps).** An assignment is a function v from a finite set X to the positive reals. For a permutation π of X the step ratio at x is r(x) = v(π(x)) / v(x), and the step at x is ∣log₁₀ r(x)∣, in decades. The cycle product of a cycle C of π is the product of r(x) over x in C.

**D5 (The two unit bases).** The gauge-first basis is (c, ħ, G). The gravity-first basis is (G, ℓ, ħ), in which the Planck length ℓ is taken as given and c is expressed through it.

**D6 (The five closures).** Let X be a finite set of integer points in d ≥ 2 coordinates. Its observed alphabets are the coordinate projections Aᵢ = πᵢ(X), and its box is Box(X) = A₁ × … × A_d, ordered coordinatewise. The five closures are those of the hierarchy law (Lach 2026):

- *order*, the staircase R(X) = {x ∈ Box(X) : xᵢ ≤ φᵢⱼ(xⱼ) for all i ≠ j}, where φᵢⱼ(a) = max{yᵢ : y ∈ X, yⱼ ≤ a};
- *algebra*, the smallest subset of Box(X) that contains X and is closed under coordinatewise maximum and minimum;
- *information*, the smallest superset J(X) of X closed under coordinatewise maximum;
- *geometry*, G(X) = {x ∈ Box(X) : (xᵢ, xⱼ) lies in the convex hull of πᵢⱼ(X) for all i < j};
- *statistics*, St(X) = {x ∈ Box(X) : πᵢⱼ(x) ∈ πᵢⱼ(X) for all i < j}.

**D7 (Excess and demanded cells).** The excess of X in a language is the number of cells its closure adds to X. The added cells are the cells the language demands. X is closed in a language when the excess is 0.

---

## §2 · The permutation

**Proposition 1 (structure of S).** The tier swap τ has six transpositions and 14 fixed points. The generation shift σ has four 3-cycles, three 4-cycles and two fixed points. The two commute. S = σ ∘ τ has two 6-cycles, three 4-cycles and two fixed points, and order 12. Its cycles are those of Table 2.

**Proof.** τ moves only tiers 3 and 4 and exchanges them slot for slot: six transpositions. On tiers 3 and 4, σ adds 2 modulo 6 to the slot, which splits each tier into the 3-cycles (1, 3, 5) and (2, 4, 6); on tier 1 and on each mixing block it is a 4-cycle; the Higgs slots are fixed. τ changes the tier and σ changes the slot by a rule that is the same in tiers 3 and 4, so στ = τσ. On tiers 3 and 4, S sends (3, j) to (4, j + 2) and (4, j) to (3, j + 2). The slot returns at every third application and the tier at every second, so an address first returns at the sixth, and every orbit has length 6. The parity of the slot is preserved, so there are two orbits, of odd and of even slots. On the remaining 14 addresses S equals σ. The order is the least common multiple of 6, 4 and 1. ∎

EXHAUSTIVE over the 26 slots: each of these statements is checked by listing the map, and Sᵏ is not the identity for any k from 1 to 11.

**Table 2. The cycles of S.**

| cycle | length |
|---|---|
| g₁ → g₂ → g₃ → Λℓ² → g₁ | 4 |
| sin θ₁₂ → sin θ₂₃ → sin θ₁₃ → δ → sin θ₁₂, quarks | 4 |
| sin² θ₁₂ → sin² θ₂₃ → sin² θ₁₃ → δ → sin² θ₁₂, leptons | 4 |
| u → μ → t → e → c → τ → u | 6 |
| d → ν₂ → b → ν₁ → s → ν₃ → d | 6 |
| m_H | 1 |
| v | 1 |

The first 6-cycle holds the three up-type quarks and the three charged leptons; the second holds the three down-type quarks and the three neutrinos.

**Proposition 2 (the two layouts carry one permutation).** ρ commutes with S. Hence S_G = S.

**Proof.** Let T be tier 1. S maps T to T and the complement of T to itself, and ρ equals S on T and the identity elsewhere. For x in T, ρ(S(x)) = S(S(x)) because S(x) is in T, and S(ρ(x)) = S(S(x)). For x outside T, ρ(S(x)) = S(x) because S(x) is outside T, and S(ρ(x)) = S(x). So ρS = Sρ, and ρSρ⁻¹ = S. ∎

EXHAUSTIVE over the 26 slots: S_G(x) = S(x) at every address. In both layouts the constants of tier 1 follow one another in the same cyclic order, g₁, g₂, g₃, Λℓ². Moving the cosmological constant to the first slot changes which address is called first and nothing else.

**Proposition 3 (how many permutations look like S).** The number of permutations of n points with mₖ cycles of length k is n! / ∏ₖ (k^mₖ · mₖ!). For n = 26 and the cycle type of S this is 26! / (1² · 2! · 4³ · 3! · 6² · 2!) = 7,293,320,694,563,904,000,000, which is 7.293 × 10²¹.

**Proof.** Write the cycles in a fixed order of lengths and fill the 26 positions with the points in one of n! ways. Two fillings give the same permutation exactly when they differ by rotating cycles, in k ways for each cycle of length k, and by reordering cycles of equal length, in mₖ! ways for each k. Each permutation is therefore counted ∏ₖ k^mₖ · mₖ! times. For S the divisor is 2 · 64 · 6 · 36 · 2 = 55,296. ∎

The cycle type therefore singles nothing out. S is one of 7.293 × 10²¹ permutations of the same shape, and what distinguishes it is that its cycles are written along the rows of the index. It is a description of the layout.

**Theorem 1 (telescoping).** Let π be a permutation of a finite set X and v an assignment on X. For every cycle C of π the cycle product equals 1. Consequently the signed log-steps log₁₀ r(x) sum to zero over every cycle, and the product of all step ratios over X equals 1.

**Proof.** Write C = (x₀, x₁, …, xₖ₋₁) with π(xᵢ) = xᵢ₊₁, indices modulo k. The cycle product is ∏ᵢ v(xᵢ₊₁) / v(xᵢ). As i runs over the residues modulo k so does i + 1, so numerator and denominator are both ∏ᵢ v(xᵢ), a positive number, and the quotient is 1. Taking logarithms gives the sum; taking the product over the cycles of π gives the product over X. ∎

**Corollary 1.** The cycle products of S on the reference values equal 1, and they would equal 1 on any other twenty-six positive numbers. They are properties of the word "cycle".

SAMPLED: on 200 assignments of random positive rationals (seed 26), every cycle product of S and of 200 random permutations is exactly 1 in rational arithmetic. In double-precision arithmetic on the reference values the products differ from 1 by at most four units in the last place, which is rounding. The identity fails, as it should, on an open path: the product of the steps from g₁ to g₂ to g₃ is g₃/g₁, not 1.

One further identity of the same kind deserves naming because it is easily mistaken for a closure statement. The image of X under any bijection has as many elements as X, so ∣S(X)∣ − ∣X∣ = 0. This holds for S, and for 1,000 random permutations (SAMPLED, seed 1). It is not the closure excess of D7, which compares X with its closure in a language, and §8 shows that excess is not zero.

---

## §3 · Two unit bases

**Theorem 2 (the gravity-first basis).** Let ℓ = (ħG/c³)^(1/2). Then

**(a)** c = (Għ/ℓ²)^(1/3);

**(b)** the Planck time is ℓ/c = (ℓ⁵/(Għ))^(1/3);

**(c)** the Planck mass is (ħc/G)^(1/2) = (ħ²/(Gℓ))^(1/3);

**(d)** the coupling of Einstein's equation is 8πG/c⁴ = 8π ℓ^(8/3) G^(−1/3) ħ^(−4/3);

**(e)** G m_Pl / c² = ℓ, so the Schwarzschild radius of a Planck mass is 2ℓ;

**(f)** ħ / (m_Pl c) = ℓ, so the reduced Compton wavelength of a mass m is ℓ divided by m/m_Pl;

**(g)** the map from (c, ħ, G) to (G, ℓ, ħ) is a bijection of triples of positive numbers.

**Proof.** (a) Squaring the definition gives ℓ² = ħG/c³, so c³ = Għ/ℓ². (b) ℓ/c = ℓ · (ℓ²/(Għ))^(1/3) = (ℓ⁵/(Għ))^(1/3). For the rest, substitute c = (Għ)^(1/3) ℓ^(−2/3) and collect exponents of (G, ħ, ℓ). (c) m_Pl² = ħc/G has exponents (1/3 − 1, 1 + 1/3, −2/3) = (−2/3, 4/3, −2/3), and its square root (−1/3, 2/3, −1/3). (d) G/c⁴ has exponents (1 − 4/3, −4/3, 8/3) = (−1/3, −4/3, 8/3). (e) G m_Pl / c² has exponents (1 − 1/3 − 2/3, 2/3 − 2/3, −1/3 + 4/3) = (0, 0, 1). (f) ħ / (m_Pl c) has exponents (1/3 − 1/3, 1 − 2/3 − 1/3, 1/3 + 2/3) = (0, 0, 1). (g) In logarithms the map is linear: ln G, ln ℓ and ln ħ are given by the rows (0, 0, 1), (−3/2, 1/2, 1/2) and (0, 1, 0) applied to (ln c, ln ħ, ln G). The determinant of that matrix is −3/2, which is not zero. ∎

Each of (a) to (g) is also verified on exponent vectors in exact rational arithmetic, and on the CODATA 2022 values, where ℓ²c³/(ħG) = 1 and (Għ/ℓ²)^(1/3) returns c, both to five figures.

**Corollary 2 (invariance).** The natural units of the two bases coincide: c = ħ = G = 1 holds exactly when G = ℓ = ħ = 1 holds. Every quantity therefore has the same numerical value in the natural units of either basis, and a dimensionless quantity has that value in every system of units. In particular each of the 26 reference values, every step ratio and every cycle product is the same number whether the basis is (c, ħ, G) or (G, ℓ, ħ).

**Proof.** If c = ħ = G = 1 then ℓ = (ħG/c³)^(1/2) = 1. If G = ℓ = ħ = 1 then c = (Għ/ℓ²)^(1/3) = 1 by (a). The two conditions define one system of units. A dimensionless quantity is one whose value is unchanged by every rescaling of the units of length, time and mass, so it has in every system the value it has in that one. ∎

**Proposition 4 (no preferred triple).** The four quantities c, G, ħ and ℓ satisfy exactly one relation, 3 ln c − ln G − ln ħ + 2 ln ℓ = 0, and all four of its coefficients are non-zero. Any three of the four determine the fourth, and the relation does not distinguish one triple from another.

**Proof.** The relation is the logarithm of ℓ² = ħG/c³. A linear relation with every coefficient non-zero can be solved for each variable in terms of the other three. ∎

The gravity-first basis therefore derives the speed of light in the sense in which the gauge-first basis derives the Planck length, and in no other. Each basis takes three of four quantities as given and computes the fourth from the one relation among them. The two presentations of the hierarchy are two labellings of one table, and by Proposition 2 they carry one permutation. This is what the dual basis of the title amounts to, and it is a complete statement: nothing further is hidden in the choice.

---

## §4 · The reference values

Every input is CITED; every entry of Table 1 that is not itself an input is MEASURED from the inputs by the arithmetic stated.

**Units and Planck quantities.** CODATA 2022 (Mohr et al. 2025): m_Pl = 1.220890 × 10¹⁹ GeV, ℓ = 1.616255 × 10⁻³⁵ m, the electron and muon masses 0.51099895069 MeV and 105.6583755 MeV, the Fermi constant G_F = 1.1663787 × 10⁻⁵ GeV⁻², and the inverse fine-structure constant 137.035999177.

**Gauge couplings.** Huang and Zhou (2021) give the couplings of the full Standard Model in the MS-bar scheme at μ = 91.1876 GeV: g′ = 0.357254, g = 0.65100 and g_s = 1.2104. Slot 1.1 is g₁ = √(5/3) g′ = 0.4612. Three consequences check the reading of those numbers. The tree-level combination g′²g²/(g′² + g²) gives an inverse electromagnetic coupling of 128.1 at that scale. The ratio g′²/(g′² + g²) is 0.23145, which is 5 × 10⁻⁵ above the value 0.23140 ± 0.00006 that the Review of Particle Physics (Particle Data Group 2026) gives for the weak mixing angle in the scheme without decoupling. And g_s²/4π is 0.1166: this is the coupling of the theory with six active flavours, and it is lower than the five-flavour value 0.1180 that the Review quotes at the same scale, as it should be.

**The cosmological constant.** Planck 2018 (Planck Collaboration 2020), base ΛCDM: H₀ = 67.36 km s⁻¹ Mpc⁻¹ and Ω_Λ = 0.6847. Then Λ = 3 Ω_Λ H₀² / c² = 1.089 × 10⁻⁵² m⁻², and Λℓ² = 2.85 × 10⁻¹²². The corresponding energy density is ρ_Λ / ρ_Pl = Λℓ²/(8π) = 1.13 × 10⁻¹²³.

**The Higgs sector.** m_H = 125.13 GeV (Particle Data Group 2026) and v = (√2 G_F)^(−1/2) = 246.22 GeV. The top Yukawa coupling √2 m_t / v is 0.991.

**Mixing.** The quark-mixing sines 0.22517, 0.04189 and 0.003763 and phase 1.154 are the Review's global fit in the standard parametrisation. The lepton-mixing values sin² θ₁₂ = 0.307, sin² θ₂₃ = 0.533, sin² θ₁₃ = 0.0217 and δ = 1.21 π are the Review's, for normal mass ordering where the two orderings differ. The index stores sines for the quarks and squared sines for the leptons because those are the forms in which each sector is tabulated; by D1 that is a choice of coordinate.

**Fermion masses.** Quark masses are the Review's: 2.16 MeV, 4.70 MeV and 92.9 MeV for u, d and s, in the MS-bar scheme at 2 GeV; 1.2729 GeV and 4.186 GeV for c and b, in the MS-bar scheme at the mass itself; 172.60 GeV for t, from direct measurements. The τ mass is 1776.93 MeV. These are not masses at one scale: three are quoted at 2 GeV, two at their own mass, and four are pole or directly measured masses. §5 repeats its test with all nine charged-fermion masses run to the single scale 91.1876 GeV (Huang and Zhou 2021), where the light-quark masses are 0.57 of their values at 2 GeV.

**Neutrino masses.** Oscillation experiments fix two splittings and not the absolute scale: Δm²₂₁ = 7.60 × 10⁻⁵ eV², and Δm²₃₂ = 2.445 × 10⁻³ eV² for normal ordering or −2.52 × 10⁻³ eV² for inverted (Particle Data Group 2026). Slots 4.2, 4.4 and 4.6 therefore hold a benchmark and not a measurement: normal ordering with m₁ = 1 meV, which gives m₂ = 8.77 meV and m₃ = 50.22 meV, a sum of 59.99 meV that lies under both cosmological bounds of §7.4. §5 and §7 vary the benchmark.

![](figures/span.png)

**Figure 1.** The 26 reference values on a logarithmic axis, by block. The axis is shown in three windows; the gaps between them hold no entry. Λℓ² stands alone 105 decades below the vacuum value; the masses occupy the 14 decades from the lightest neutrino to the vacuum value; couplings, mixing parameters and phases lie within three decades of 1.

The values span 122 decades, from Λℓ² to the lepton phase. From Λℓ² up to v/m_Pl is 105 decades, and up to (v/m_Pl)² is 88. The other 25 values span 32 decades.

The couplings, and as parameters of the Lagrangian the masses and mixing angles, depend on the renormalisation scale. Table 1 is a table at stated scales and conventions, and §6 shows how far three of its entries move.

---

## §5 · Two tests on the values

The index makes two choices that could carry information about the values: which lepton it sets beside which quark, and the order in which S steps through the slots. Each is tested against the alternatives.

### 5.1 The pairing of quarks with leptons

Tiers 3 and 4 pair u with e, d with ν₁, c with μ, s with ν₂, t with τ and b with ν₃. There are 6! = 720 bijections from the six quarks to the six leptons. For each, take the six values of log₁₀(m_lepton / m_quark) and their population variance. The sum of the six logarithms is the same for every bijection, so the variance measures one thing: how evenly a bijection spreads the lepton-to-quark ratio.

**Table 3. The slot pairing: log₁₀ of lepton mass over quark mass.**

| pair | reference conventions | common scale, 91.1876 GeV |
|---|---|---|
| e / u | −0.63 | −0.41 |
| ν₁ / d | −9.67 | −9.43 |
| μ / c | −1.08 | −0.78 |
| ν₂ / s | −10.02 | −9.78 |
| τ / t | −1.99 | −1.99 |
| ν₃ / b | −10.92 | −10.75 |
| variance | 20.43 | 20.31 |
| bijections with a smaller variance, of 720 | 129 | 129 |
| mean variance over the 720 | 28.13 | 28.29 |

The slot pairing has variance 20.43. Over the 720 bijections the variance runs from 11.84 to 44.42 with mean 28.13, and 129 bijections have a smaller variance than the slot pairing: it stands at the 17.9th percentile. EXHAUSTIVE over the 720.

![](figures/pairing.png)

**Figure 2.** The variance of the six log-ratios for each of the 720 bijections of quarks to leptons, at the reference conventions. The slot pairing (blue) lies below the mean and well inside the distribution; the pairing aligned with weak isospin (orange) lies above the mean.

Three variations leave that reading where it is.

*A common scale.* With all nine charged-fermion masses at 91.1876 GeV the variance is 20.31 and 129 bijections lie below. Moving to a common scale changes the variance by 0.12.

*The neutrino benchmark.* With the lightest neutrino at 10 meV or at 30 meV in the normal ordering, and at 1 meV or at 30 meV in the inverted ordering, the variance is 18.98, 17.87, 21.10 and 17.80, and the number of bijections below is 135, 138, 164 and 150. Across the five cases the slot pairing is never the pairing of least variance and never in the lowest tenth.

*The other natural pairing.* The slot pairing sets each charged lepton beside an up-type quark and each neutrino beside a down-type quark. Weak isospin does the opposite: the neutrino is the partner of the up-type quark. The isospin-aligned pairing, ν₁ with u, e with d, ν₂ with c, μ with s, ν₃ with t and τ with b, has variance 28.95, and 375 of the 720 lie below it.

What the 20.43 consists of is visible in Table 3. The three ratios that involve a charged lepton average −1.23 and the three that involve a neutrino average −10.21. The gap between the two groups, 8.975 decades, contributes (8.975/2)² = 20.14 to the variance, and the spread inside the two groups contributes the remaining 0.30; before rounding the two parts are 20.135 and 0.298. All but 0.30 of the slot-pairing variance restates one fact: set against the quarks, neutrinos sit some nine decades below the charged leptons. The three generations contribute the 0.30.

The test therefore finds no evidence that the slot pairing is distinguished. A rank of 129 in 720 is what an unremarkable pairing looks like, and the statistic was chosen after the pairing was.

### 5.2 The steps of S against a control

Under S each slot x has a step ∣log₁₀ v(S(x)) / v(x)∣. Table 4 lists them by cycle.

**Table 4. The 26 steps of the reference values under S, in decades.**

| cycle | steps, in cycle order |
|---|---|
| g₁ → g₂ → g₃ → Λℓ² → g₁ | 0.15, 0.27, 121.63, 121.21 |
| quark mixing: sin θ₁₂ → sin θ₂₃ → sin θ₁₃ → δ | 0.73, 1.05, 2.49, 0.71 |
| lepton mixing: sin² θ₁₂ → sin² θ₂₃ → sin² θ₁₃ → δ | 0.24, 1.39, 2.24, 1.09 |
| u → μ → t → e → c → τ | 1.69, 3.21, 5.53, 3.40, 0.14, 2.92 |
| d → ν₂ → b → ν₁ → s → ν₃ | 8.73, 11.68, 12.62, 10.97, 9.27, 7.97 |
| m_H; v | 0; 0 |

The mean step over the 26 slots is 12.74 decades; the steps total 331.

The control draws 26 values independently and log-uniformly on [10⁻³⁵, 1] and computes the same mean under the same S. Over 20,000 draws (seed 2026) the control mean is 10.76 with standard deviation 1.69. SAMPLED. The control mean is also known exactly: two slots are fixed and contribute zero, and for two independent uniform variables on an interval of length L the expected distance is L/3, so the mean is (24/26)(35/3) = 10.77. PROVED, by the integral ∫∫ ∣a − b∣ da db / L² = L/3.

The observed mean lies 1.18 control standard deviations above the control mean. It is not distinguished from the control.

The comparison is weaker than that sentence makes it sound, in a direction that matters. Two of the 26 steps, the step from g₃ into Λℓ² and the step from Λℓ² out to g₁, carry 243 of the 331 decades. Without them the mean over the other 24 slots is 3.69. The control cannot produce such a step at all: its range is 35 decades, and it holds only 22 of the 26 reference values, since Λℓ² lies below it and three values lie above 1. The comparison says that the reference values are one extreme number and 25 others spread over 32 decades, which Figure 1 shows directly.

Neither test supports reading S as a dynamical law. S is a permutation of labels of order 12, and applying it twelve times returns every label to its place. A step of S is not a step in time, and Theorem 1 shows that the one exact relation its steps satisfy holds for every assignment.

---

## §6 · One-loop running of the three gauge couplings

The one dynamical statement available about the values is how they change with the renormalisation scale μ. Write αᵢ = gᵢ²/4π. At one loop

αᵢ⁻¹(μ) = αᵢ⁻¹(M) − (bᵢ / 2π) ln(μ / M),

with (b₁, b₂, b₃) = (41/10, −19/6, −7) for the Standard Model with three generations and one Higgs doublet, α₁ in the normalisation of D1; the general formulas are those of Machacek and Vaughn (1983). CITED. Two couplings i and j are equal at the scale μᵢⱼ = M exp(2π (αᵢ⁻¹ − αⱼ⁻¹) / (bᵢ − bⱼ)), the inverse couplings taken at M.

At M = 91.1876 GeV the cited couplings give α₁, α₂, α₃ = 0.01693, 0.03373, 0.1166, with inverses 59.08, 29.65 and 8.58. At 10¹⁰ GeV the one-loop values are 0.02128, 0.02565 and 0.03424, that is g₁, g₂, g₃ = 0.517, 0.568 and 0.656. The ordering g₁ < g₂ < g₃ of Table 1 holds at both scales. MEASURED.

![](figures/running.png)

**Figure 3.** The three inverse couplings at one loop from 100 GeV to 10¹⁹ GeV. The lines cross pairwise at three different scales. The dotted line marks 10¹⁰ GeV.

**The crossings.** The one-loop couplings are equal in pairs at

- g₁ = g₂ at 1.0 × 10¹³ GeV,
- g₁ = g₃ at 2.4 × 10¹⁴ GeV,
- g₂ = g₃ at 9.2 × 10¹⁶ GeV.

The three scales span four decades. The couplings do not meet at one point with this field content, which is the familiar result. Above 1.0 × 10¹³ GeV the ordering of Table 1 no longer holds, so the ordering of the first three slots is a property of the scale at which they are quoted. The highest crossing lies two decades below the Planck mass. The inverse of α₁ reaches zero, at one loop, at 10⁴¹ GeV, 22 decades above the Planck mass, where the one-loop formula has long ceased to mean anything.

**How much the truncation costs.** Huang and Zhou (2021) tabulate the couplings at higher scales from three-loop running with matching. Table 5 sets the one-loop values beside them.

**Table 5. One-loop couplings against published three-loop values.**

| scale, GeV | one loop: g₁, g₂, g₃ | three loops: g₁, g₂, g₃ | difference, percent |
|---|---|---|---|
| 10⁵ | 0.4801, 0.6154, 0.8760 | 0.4805, 0.6164, 0.8711 | −0.1, −0.2, +0.6 |
| 10⁸ | 0.5013, 0.5855, 0.7225 | 0.5019, 0.5869, 0.7182 | −0.1, −0.2, +0.6 |
| 10¹² | 0.5345, 0.5516, 0.6050 | 0.5355, 0.5533, 0.6017 | −0.2, −0.3, +0.5 |

The one-loop truncation costs less than one percent in each coupling up to 10¹² GeV. The crossing scales depend exponentially on differences of inverse couplings and are correspondingly less certain; they are quoted to two figures as one-loop numbers and should be read as such.

**What is left out.** Two-loop and higher terms, the Yukawa and quartic couplings that enter them, the thresholds of any particle heavier than the top quark, and gravity. The running of the masses and mixing parameters is not computed here; the one figure used, that the light-quark masses at 91.1876 GeV are 0.57 of their values at 2 GeV, is CITED.

Running relates the value of a coupling at one scale to its value at another. It does not fix either. The three boundary values at 91.1876 GeV are inputs, and §6 adds no relation among the twenty-six.

---

## §7 · Consistency conditions at the two ends

The smallest entry of Table 1 is a statement about the largest scales, and the couplings are statements about the smallest. Several proposed conditions tie the two ends together. Each is evaluated at the reference values. The conditions of §7.2 and §7.3 are conjectures in the literature; what is MEASURED here is whether the values satisfy them and by how much.

### 7.1 The cosmological constant as a horizon

A universe dominated by Λ has a horizon of radius √(3/Λ) = 1.66 × 10²⁶ m, which is 1.03 × 10⁶¹ Planck lengths. Its Gibbons–Hawking entropy is one quarter of the horizon area in Planck units, 3π/(Λℓ²) = 3.31 × 10¹²², or 4.78 × 10¹²² bits (Gibbons and Hawking 1977). The entropy is a function of slot 1.4 alone and restates it.

### 7.2 Festina Lente

Montero, Van Riet and Venken (2020) argue that in de Sitter space with Hubble rate H every particle of mass m and charge q under a U(1) with coupling g satisfies m² ≳ √6 g q M_P H, where M_P is the reduced Planck mass; Montero, Vafa, Van Riet and Venken (2021) develop its consequences. The inequality is parametric: it is stated up to factors of order one, and the √6 is that of the original argument.

In the units of Table 1 it reads as follows. Square it: m⁴ ≥ 6 g² q² M_P² H². Insert M_P² = m_Pl²/(8π), H² = Λ/3 in a universe dominated by Λ, and g² = 4πα. With q = 1,

(m / m_Pl)⁴ ≥ 6 · 4πα · (1/8π) · (Λℓ²/3) = α Λℓ².

For the electron the left side is 3.07 × 10⁻⁹⁰ and the right side 2.08 × 10⁻¹²⁴, with α the low-energy value. The inequality holds by a factor 1.5 × 10³⁴. It would fail only if Λℓ² exceeded 4.2 × 10⁻⁸⁸, 34 decades above its value. Equivalently, it requires every particle of unit charge to be heavier than (αΛℓ²)^(1/4) m_Pl = 1.5 meV. The electron is the lightest charged particle, so every charged particle of the Standard Model satisfies it.

### 7.3 The magnetic weak-gravity cutoff

Arkani-Hamed, Motl, Nicolis and Vafa (2007) conjecture that a U(1) gauge theory with coupling g coupled to gravity must be completed below a scale of order g M_P. With M_P = m_Pl/√(8π), that scale is 0.0604 m_Pl = 7.4 × 10¹⁷ GeV for the electromagnetic coupling at low energy, and 0.0713 m_Pl = 8.7 × 10¹⁷ GeV for the hypercharge coupling at 91.1876 GeV. All three crossings of §6 lie below both; the highest, 9.2 × 10¹⁶ GeV, lies a factor 8 below the lower one. The crossings of §6 therefore all lie below the scale at which this conjecture says the description must change.

### 7.4 The meV scale

The energy density of the vacuum defines a mass: ρ_Λ^(1/4) = (Λℓ²/8π)^(1/4) m_Pl = 2.24 meV. Without the factor 8π the same combination is (Λℓ²)^(1/4) m_Pl = 5.01 meV. The threshold of §7.2 is 0.65 times the first.

The neutrino splittings define two more: √Δm²₂₁ = 8.72 meV and √Δm²₃₂ = 49.4 meV, which are 3.9 and 22 times ρ_Λ^(1/4). The lightest neutrino mass is not measured. Table 6 lists what the splittings imply for several choices of it.

**Table 6. Neutrino mass sums for several values of the lightest mass.**

| ordering | lightest mass | sum of the three, meV | under 120 meV | under 64 meV |
|---|---|---|---|---|
| normal | 0 | 58.93 | yes | yes |
| normal | 1 meV, the benchmark of Table 1 | 59.99 | yes | yes |
| normal | ρ_Λ^(1/4) = 2.24 meV | 61.5 | yes | yes |
| normal | 10 meV | 74.46 | yes | no |
| normal | 30 meV | 119.7 | yes | no |
| inverted | 0 | 99.64 | yes | no |
| inverted | ρ_Λ^(1/4) = 2.24 meV | 102.0 | yes | no |

The two bounds are cosmological upper limits on the sum at 95 percent confidence in ΛCDM: 120 meV from Planck 2018 with baryon acoustic oscillations (Planck Collaboration 2020), and 64 meV from DESI with the microwave background (DESI Collaboration 2025). Both orderings satisfy the first at their minimum. Only the normal ordering can satisfy the second, and only with a lightest mass below 4.0 meV: the sum reaches 64 meV at a lightest mass of 4.03 meV, and 120 meV at 30.1 meV.

Two things follow for this paper. First, the benchmark of Table 1, a lightest mass of 1 meV in the normal ordering, satisfies both bounds, with 4.0 meV of the sum to spare under the tighter one. Nothing exact depends on the benchmark, and the measured results of §5 are given at 1, 10 and 30 meV. Second, a lightest mass equal to ρ_Λ^(1/4) is allowed by both bounds in the normal ordering. That is a statement of compatibility. The proximity of the vacuum energy scale to the neutrino mass scale has been remarked on many times; here it is a ratio of 3.9 between two measured numbers, and nothing in this paper explains it or tests it.

### 7.5 The two CP invariants

The mixing blocks of tier 2 have the same shape, and S treats them alike. The values differ. The Jarlskog invariant (Jarlskog 1985) of the quark-mixing matrix, from the entries of Table 1, is 3.16 × 10⁻⁵, the value the Review prints. For the leptons the mixing angles are 33.65°, 46.89° and 8.47°, the largest value the invariant could take is J_max = 0.0332, and at δ = 1.21 π the invariant is −0.0203. The quark invariant is three decades below the leptonic maximum. The index places the two blocks in the same eight slots of one tier and records nothing of that difference.

---

## §8 · The five closure languages on the index

The hierarchy law (Lach 2026) concerns the five closures of D6 on an arbitrary finite index. It proves seven containments among them, the lawful ones: order and algebra coincide, information lies inside both, statistics lies inside order, algebra and geometry. It leaves the other thirteen ordered pairs free, to hold on one index and fail on another, and it proves that no total ranking of the five holds on every index. Applied to the 26 addresses, with tier and slot as the two coordinates and a box of 4 × 10 = 40 cells, it gives the following.

**Table 7. The five closures of the 26 addresses.**

| language | cells in the closure | excess | cells demanded |
|---|---|---|---|
| order | 34 | 8 | slots 7 to 10 of tiers 3 and 4 |
| algebra | 34 | 8 | the same eight |
| information | 34 | 8 | the same eight |
| geometry | 28 | 2 | slots 7 and 8 of tier 3 |
| statistics | 26 | 0 | none |

EXHAUSTIVE on the index, by the hierarchy law's own instrument. The seven lawful containments hold, as they must. Of the thirteen free ones, six hold here: algebra inside information, order inside information, statistics inside information, and geometry inside each of algebra, order and information. On this index the five closures happen to form a chain, 26 ⊂ 28 ⊂ 34 = 34 = 34. That is a property of this index. Geometry inside order is not lawful, and the hierarchy law exhibits indexes on which it fails.

The index is not closed in the tier order in which it is written. REFUTATION, by witness: the address (3, 7) is the coordinatewise maximum of (2, 7) and (3, 1), both of which are in the index, and (3, 7) is not.

Three propositions say what these numbers do and do not carry.

**Proposition 5 (the closures do not see the values).** Each closure of D6 is a function of the set of addresses. Two assignments of values to the same index have the same closures.

**Proof.** D6 refers to X, its projections and its box, and to nothing else. ∎

No statement of this section can constrain a value, and none does. In two coordinates the statistics closure is moreover trivial: the only pair of coordinates is the pair itself, so St(X) = X for every X, and the zero in the last row of Table 7 is a property of the number of coordinates.

**Proposition 6 (the order excess is a property of the listing).** Let an index consist of rows t = 1, …, T with row t holding slots 1 to nₜ. Its order closure is {(t, j) : j ≤ max of nₛ over s ≤ t}, and its order excess is the sum over t of (max of nₛ over s ≤ t) − nₜ. The index is closed under order exactly when the row lengths are non-decreasing.

**Proof.** In D6 take the slot as coordinate i and the tier as coordinate j: φ(t) is the largest slot that occurs in any row s ≤ t, which is the maximum of nₛ over s ≤ t. In the other direction, every row holds slot 1, so the largest tier with a slot at most j is T for every j, and that constraint removes nothing. The closure is therefore the stated set; row t gains (max of nₛ over s ≤ t) − nₜ cells; and the sum vanishes exactly when each row is at least as long as every row before it. ∎

For the lengths 4, 10, 6, 6 the excess is 0 + 0 + 4 + 4 = 8, as in Table 7. EXHAUSTIVE over the 24 orders of the four tiers: the order excess takes the values 0, 2, 4, 6, 8, 10 and 14 and agrees with the formula in every one; it is 0 in exactly the two orders in which the lengths read 4, 6, 6, 10; algebra and information have the same excess as order in every one of the 24; the geometry excess takes the values 1, 2, 4 and 5 and is never 0. No order of the tiers closes the index in all five languages.

The eight demanded cells are therefore produced by writing a row of ten above two rows of six. They are slots 7 to 10 of the quark and lepton tiers: a seventh to a tenth quark mass and lepton mass. A demanded cell is the nearest thing an index has to a prediction: an address its closure requires and it does not hold. This index demands eight particles that its own tier order invents and that another tier order removes.

**The blocks.** The index is the union of four blocks: the three couplings with Λℓ², 4 cells; the two Higgs parameters, 2; the eight mixing parameters, 8; the twelve fermion masses, 12. Each has a natural address in which it is a full box: 1 × 4; 1 × 2; 2 × 4, by matrix and parameter; and 2 × 3 × 2, by sector, generation and member of the doublet. A full box is its own closure in every language, and each of the four is closed in all five. EXHAUSTIVE on each block.

That is the law's verdict on the hierarchy. The four-tier index is four closed blocks laid in a ragged array. Its excess measures the raggedness. The blocks demand nothing: no missing constant, no further generation, no relation among the entries.

**What a projection cannot show.** In two coordinates a set is its own pairwise projection. From three coordinates on, the hierarchy law shows that the information closure is not determined by lower-dimensional projections, and the smallest witness has three cells. Let W = {000, 011, 101}. Its join-closure adds 111 and stops at four cells. The pairwise projections of the closure are {00, 01, 10, 11}, {00, 01, 11} and {00, 01, 11}. The cell 001 has every one of its pairwise projections in those sets and is not in the closure. REFUTATION of the claim that pairwise data determine the join-closure, with witness 001; EXHAUSTIVE over the 8 cells. The same construction works in every dimension: for X_d consisting of the origin and the points eᵢ + e_d for i < d, the join-closure has 2^(d−1) cells and omits e_d, although every projection of e_d onto fewer than d coordinates is a projection of a cell of the closure. CITED from the hierarchy law and re-verified here, EXHAUSTIVE for d from 3 to 8. A closure statement checked on the two-coordinate index cannot be carried to a refinement with more coordinates by inspecting projections; it has to be recomputed there, as it was for the fermion block.

---

## §9 · A readout model, as a hypothesis

The following model is a hypothesis. It is included because it is the one place where the hierarchy has been proposed to act on something measurable, the rate of a clock, and because what it implies can be stated exactly. §9.1 states it and follows it as far as it goes unaided. It stops there for want of four things, and §9.2 supplies them, saying of each whether it is forced or chosen. §9.3 sets the completed model against published measurements.

### 9.1 The hypothesis and what follows from it

**The hypothesis.** Along the worldline of a probe of mass m₀, a dimensionless readout factor Φ multiplies the rest energy. The action of the probe is

S[γ] = −m₀ c ∫ Φ(x) √(−g_μν ẋ^μ ẋ^ν) dλ,

and Φ depends on position through two local quantities, a commitment rate Γ, expressed in Planck units, and a ratio χ of two rates:

Φ = 1 + λ_χ ln(χ / χ₀) · Γ / (Γ + Γ_c) + λ_Γ Γ^a, with Γ = Γ₀ + κ ρ / ρ_Pl.

Here ρ is a local matter density, ρ_Pl = m_Pl/ℓ³ = 5.155 × 10⁹⁶ kg m⁻³ is the Planck density, Γ₀ is a vacuum floor, Γ_c a crossover scale, a ≥ 1 an exponent, and λ_χ, λ_Γ, κ and χ₀ are dimensionless parameters. None of the parameters is fixed by the hypothesis.

**Proposition 7 (the model is a conformal rescaling).** For any positive function Φ, the action above is the action of a free particle of mass m₀ in the metric g̃ = Φ² g. Its extremals are the timelike geodesics of g̃, and the proper time of g̃ along a worldline is Φ times the proper time of g.

**Proof.** Since Φ > 0, Φ √(−g_μν ẋ^μ ẋ^ν) = √(−Φ² g_μν ẋ^μ ẋ^ν) = √(−g̃_μν ẋ^μ ẋ^ν). The action is therefore −m₀ c ∫ √(−g̃_μν ẋ^μ ẋ^ν) dλ, whose extremals are the timelike geodesics of g̃ and whose integrand is c times the element of g̃ proper time. ∎

**Corollary 3 (the weak-field limit).** In a static weak field with g₀₀ = −(1 + 2U/c²) and ∣ln Φ∣ ≪ 1, a slow probe moves in the potential Ũ = U + c² ln Φ: its acceleration is −∇U − c² ∇ ln Φ, and a clock at rest runs at the rate 1 + Ũ/c² relative to coordinate time.

**Proof.** g̃₀₀ = −Φ² (1 + 2U/c²) = −(1 + 2U/c² + 2 ln Φ) to first order in the two small quantities. The geodesic equation of a slow particle in a static weak field is ẍ = (c²/2) ∇g̃₀₀, and the rate of a clock at rest is √(−g̃₀₀). ∎

Four consequences follow without further assumption.

**The equivalence principle is not the test.** If Φ depends on position alone, every probe has the same acceleration and the Eötvös parameter is zero. The MICROSCOPE result, η = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ for titanium and platinum (Touboul et al. 2022), constrains only a readout factor that differs from one body to another. A universal Φ is invisible to it.

**Corollary 4 (fourteen constants become fields).** Under the hypothesis the rest mass of a probe at x is m₀ Φ(x), while G, ħ and c are constants. The fourteen entries of Table 1 that are a mass divided by the Planck mass, slots 2.1 and 2.2 and tiers 3 and 4, are then functions of position proportional to Φ(x). Their ratios to one another, and the other twelve entries, are unchanged.

**Proof.** In the description of the hypothesis, m_Pl = (ħc/G)^(1/2) is constant and every rest mass is m₀Φ(x), so a mass divided by the Planck mass is Φ(x) m₀/m_Pl. The vacuum value sets the elementary masses and scales with them. In the equivalent description of Proposition 7, lengths and times are measured with g̃; there the masses are constant, and the Einstein–Hilbert term of g, rewritten in g̃, carries Newton's constant G Φ², so the Planck mass is m_Pl/Φ and the ratio is again Φ(x) m₀/m_Pl. The two descriptions agree, as they must for a dimensionless number. A ratio of two masses contains Φ twice and loses it. Λℓ² is unchanged: in g̃ the cosmological constant is Λ/Φ² and the squared Planck length ℓ²Φ². The couplings and mixing parameters do not involve a mass. ∎

The hypothesis cannot both modulate the rest energy and leave the twenty-six where they are. Wherever Φ varies, it replaces fourteen constants by fourteen fields with one common profile. A position-dependent ratio of particle masses to the Planck mass is a varying gravitational coupling, an established subject with its own bounds (Uzan 2011), and the hypothesis belongs to it.

**The size of the density term.** Take a = 1 and the readout of the surrounding medium. The floor Γ₀ cancels in differences, and the density term changes ln Φ by λ_Γ κ Δρ/ρ_Pl. Air at sea level, 1.225 kg m⁻³, is 2.38 × 10⁻⁹⁷ Planck densities; the residual atmosphere at 400 km, 3.0 × 10⁻¹² kg m⁻³, is 5.8 × 10⁻¹⁰⁹. The difference in gravitational potential between the ground and 400 km is 4.11 × 10⁻¹¹ in units of c²; the uniform-field estimate g h/c² gives 4.36 × 10⁻¹¹ and overstates it by six percent. For λ_Γ κ = 1 the density term is 86 decades below the redshift. Read the other way: a comparison of clocks that confirms the redshift between those two heights to a fractional precision ε bounds ∣λ_Γ κ∣ below 1.73 × 10⁸⁶ ε. At ε = 2.48 × 10⁻⁵, the precision reached on a different orbit with the eccentric Galileo satellites (Delva et al. 2018), that bound would be 4.3 × 10⁸¹. For the hypothesis as stated, no clock constrains the product to within eighty decades of 1. For a > 1 the term is smaller still.

**Which density.** The hypothesis does not say on what scale ρ is taken, and the answer changes the prediction from something to nothing. A clock is made of matter. Water is 1.94 × 10⁻⁹⁴ Planck densities, lead 2.2 × 10⁻⁹³, nuclear matter 4.5 × 10⁻⁸⁰. If ρ is the density of the clock's own material at its atoms, the term is the same on the ground and in orbit and cancels in every comparison of like clocks. If ρ is taken at the scale of a nucleus it is larger again and cancels in the same way. Only if ρ is the density of the medium around the clock does a difference between the ground and orbit arise, and that is the reading used above. Until the averaging scale is stated, the density term predicts no observable difference.

Three further gaps are of the same kind. The logarithmic term depends on the ratio χ, for which no value, equation or measurement procedure is given. It depends on the factor Γ/(Γ + Γ_c), which lies anywhere between 10⁻⁹⁷ and 1 according to a crossover scale that is not specified, so that no size can be assigned to it. And Φ is prescribed as a function of position. A probe moving through it gains or loses momentum at the rate −m₀ c² ∇ln Φ with nothing to take up the recoil. Conservation of energy and momentum requires Φ to be a field with its own action and its own stress-energy, and none is given.

The hypothesis is therefore well posed as far as Proposition 7 and its corollaries, and not further. Four things are missing: the scale over which ρ is averaged, a procedure that fixes χ, the crossover Γ_c, and an equation for Φ.

### 9.2 A completion

The four can be supplied. The completion given here is not the only one. It is the one with the fewest additions, and each step is marked as forced by the hypothesis or chosen.

**What is forced.** Momentum is conserved only if Φ is a field with an action of its own, so that the field takes up the recoil of the probe. The bound on the Eötvös parameter requires every body to see the same Φ. Proposition 7 then says how such a field enters: every form of matter moves in the one metric g̃ = Φ² g.

**What is chosen.** Two choices give the field its equation, each the simplest of its kind. The metric g obeys Einstein's equations, with the field's stress-energy among the sources. And the field σ = ln Φ has an action with two derivatives and a quadratic potential about σ = 0, so that Φ = 1 far from matter. With ψ standing for the matter fields, the action is

S = (c³/16πG) ∫ [R − (2/α²)(g^μν ∂_μσ ∂_νσ + σ²/λ²)] √(−g) d⁴x + S_matter[ψ; e^(2σ) g].

It has two parameters, a dimensionless coupling α and a length λ, and it is a scalar–tensor theory of gravity in the form of Damour and Esposito-Farèse (1992), with a mass term. Varying σ gives the equation the hypothesis lacked,

□σ − σ/λ² = −(4πG α²/c⁴) T,

where T is the trace of the stress-energy of matter. For matter at rest T = −ρc², and the equation is ∇²σ − σ/λ² = 4πG α² ρ/c².

**Proposition 8 (the density term is a field of finite range, and the averaging scale is that range).** For a static distribution of matter in a weak field, the solution that vanishes far from matter is

ln Φ(x) = −(α² G/c²) ∫ ρ(x′) e^(−∣x−x′∣/λ) / ∣x−x′∣ d³x′ = −4π α² (λ/ℓ)² ρ_av(x)/ρ_Pl,

where ρ_av is the density averaged with the weight w(r) = e^(−r/λ)/(4πλ²r), whose integral over space is 1. In particular:

**(a)** Outside a point mass M, the potential of Corollary 3 is Ũ = −(GM/r)(1 + α² e^(−r/λ)).

**(b)** Inside a medium that is uniform over many λ, ln Φ = −4π α² (λ/ℓ)² ρ/ρ_Pl, and at the flat surface of such a medium it is half of that.

**(c)** For λ larger than the system, ln Φ = α² U/c².

**Proof.** The function −e^(−r/λ)/(4πr) is the Green function of ∇² − 1/λ² that vanishes at infinity, which gives the integral. The integral of e^(−r/λ)/r over space is 4π ∫ r e^(−r/λ) dr = 4πλ², so w has unit integral and the factor before ρ_av is 4πG α² λ²/c². Since G m_Pl/c² = ℓ, G ρ_Pl/c² = ℓ⁻², and that factor is 4π α² (λ/ℓ)²/ρ_Pl. Case (a) is the integral for a point source, added to U = −GM/r. Case (b) is the integral with ρ constant; over a half-space the weight integrates to one half. Case (c) is the limit in which the exponential is 1. ∎

Proposition 8 settles two of the four items and the exponent. The equation for Φ is the field equation. The scale over which the density is averaged is the range λ, with the weight w; the average includes the clock's own material and everything else within a few λ. And the density term of the hypothesis is case (b), with a = 1 and

λ_Γ κ = −4π α² (λ/ℓ)².

The sign is fixed: a field of positive energy attracts, Φ is less than 1 near matter, and the product is negative. The magnitude is not of order 1. For α² = 1 and a range of one metre it is 4.8 × 10⁷⁰, and λ_Γ κ = −1 corresponds to αλ = ℓ/√(4π) = 0.28 ℓ. MEASURED. The 86 decades of §9.1 are the distance between a range of one Planck length and a range a laboratory could detect. The three readings of the density in §9.1 are three ranges: a range shorter than the clock reads the clock's own material, a range between the size of the clock and the height of the orbit reads the surrounding medium, and a range longer than the Earth reads the Newtonian potential itself, multiplied by α².

**The ratio χ.** The hypothesis calls Γ a commitment rate and χ = Γ_q/Γ the ratio of a coherent rate to it, with Γ ≤ Γ_q, and it does not define Γ_q. Quantum mechanics bounds every such rate: a system whose mean energy is E above its ground state cannot pass to an orthogonal state in less than πħ/(2E) (Margolus and Levitin 1998). The choice made here, the third of this section, is to take Γ_q at that bound for the energy held in one Planck volume, counted per Planck time, which is the normalisation in which Γ is written.

**Proposition 9 (χ is constant in matter).** With that choice Γ_q = (2/π) ρ_tot/ρ_Pl, where ρ_tot is the density of matter plus the vacuum density ρ_Λ, and

χ = (2/π) (ρ + ρ_Λ) / (ρ_Pl Γ₀ + κρ).

Wherever κρ/ρ_Pl exceeds the floor, χ = 2/(πκ). The requirement Γ ≤ Γ_q holds in matter exactly when κ ≤ 2/π, and in vacuum exactly when Γ₀ ≤ (2/π) ρ_Λ/ρ_Pl. If the floor follows the law of matter, Γ₀ = κ ρ_Λ/ρ_Pl, then χ = 2/(πκ) everywhere and the logarithm of χ over its vacuum value vanishes identically.

**Proof.** The energy in a Planck volume is ρ_tot c² ℓ³, the bound on the rate is 2ρ_tot c² ℓ³/(πħ), and in Planck times it is (2/π)(ρ_tot/ρ_Pl)(m_Pl c² t_Pl/ħ) = (2/π) ρ_tot/ρ_Pl, because m_Pl c² t_Pl = ħ. The remaining statements are the quotient of two linear functions of the density. ∎

The vacuum density is 1.13 × 10⁻¹²³ Planck densities, so the bound on the floor is 7.2 × 10⁻¹²⁴, and 2/π = 0.637. In every medium of §9.1, from the residual air at 400 km to lead, χ equals 2/(πκ) to twelve figures. MEASURED. Three things follow. The procedure that fixes χ is the pair of rates just defined, and it leaves nothing to measure: χ is a constant of the model. The value κ = 1, the simplest that could be tried, gives χ = 0.637 and breaks the model's own inequality. And the logarithmic factor is one constant in all matter: writing L = λ_χ ln(χ/χ₀) there, L = λ_χ ln(ρ_Pl Γ₀/(κ ρ_Λ)) when χ₀ is the vacuum value, and L = 0 when the floor follows the law of matter. Had the two rates been independent properties of a body, χ would differ from one material to another, Φ would not be universal, and the bound on the Eötvös parameter would fall on λ_χ directly.

**The crossover.** With χ constant the kernel is a function of one variable, the averaged commitment rate X = Γ₀ + κ ρ_av/ρ_Pl:

ln Φ = F(X) = L X/(X + Γ_c) + λ_Γ X.

**Corollary 5 (the crossover is where the range changes).** A kernel F that is not linear is a potential for σ that is not quadratic. In a medium of rate X, small disturbances of the field have the range λ(X) given by

4π α² (λ(X)/ℓ)² = −κ F′(X) = −κ [λ_Γ + L Γ_c/(X + Γ_c)²].

The field is stable in every medium exactly when the right-hand side is positive for every X; λ_Γ ≤ 0 and L ≤ 0, not both zero, suffice.

**Proof.** Write the static field equation as ∇²σ = W′(σ) + 4π α² ρ/(ℓ² ρ_Pl), with W the potential; the quadratic choice above is W = σ²/(2λ²). In a uniform medium the field rests where the right-hand side vanishes, and the kernel says that this value is F(X). Differentiating that condition with respect to ρ gives W″(σ) F′(X) κ/ρ_Pl = −4π α²/(ℓ² ρ_Pl), and W″ is the inverse square of the range of small disturbances. F′(X) = λ_Γ + L Γ_c/(X + Γ_c)² by differentiation. ∎

The crossover is therefore not a free scale of the kernel alone. It is the commitment rate, equivalently the density Γ_c ρ_Pl/κ, at which the range of the field begins to shorten as the medium grows denser. Far below it the squared range exceeds its dense-medium value by κ∣L∣/Γ_c in units of ℓ²/(4πα²); far above it the excess falls as 1/X². It is measured by comparing the range of the force in two media. A field whose range shortens in dense surroundings is the chameleon field of Khoury and Weltman (2004), and the logarithmic term, when L is not zero, is a field of that kind. As an illustration, for ∣L∣ = 1 and a crossover at the vacuum density, where κ cancels, the logarithmic term alone would give a field of gravitational strength a range of 0.65 m in air at sea level, 70 μm in lead and 2.6 × 10¹¹ m in the residual air at 400 km. MEASURED. The bounds on such a field depend on how extended bodies screen it; they are those of the literature on chameleon fields and are not derived here.

When L = 0, which Proposition 9 gives if the floor follows the law of matter, the crossover drops out and the completed model has two parameters, α² and λ.

### 9.3 The completed hypothesis against measurement

With L = 0 the completed model predicts five things, for any α² and λ.

1. No violation of the equivalence principle: the Eötvös parameter is zero.

2. A departure from the inverse-square law of the form of Proposition 8(a): a Yukawa term of strength α² and range λ.

3. For a range longer than the solar system, a deflection and delay of light with the post-Newtonian parameter γ − 1 = −2α²/(1 + α²) (Damour and Esposito-Farèse 1992).

4. No anomaly in a comparison of clocks. A clock and a falling body see the same potential Ũ (Corollary 3), so a redshift test, which compares the rate of a clock with a potential inferred from the motion of bodies, finds agreement whatever α² and λ are, up to the departure from the inverse-square law that the potential itself contains. The clock bound of §9.1 was a bound on a prescribed Φ; for the field it is replaced by bounds on forces.

5. The fourteen mass ratios of Corollary 4 differ from place to place by the difference of ln Φ, which is α² times the Yukawa part of the difference in potential.

**Table 8. Published bounds on the strength α², by range.**

| measurement | range λ | bound | 4π α² (λ/ℓ)² at the bound |
|---|---|---|---|
| torsion balance (Lee et al. 2020) | 38.6 μm and above | α² = 1 excluded | 7.2 × 10⁶¹ at 38.6 μm |
| torsion balance (Kapner et al. 2007) | 56 μm and above | α² = 1 excluded | inside the row above |
| lunar laser ranging (Merkowitz 2010) | 1.92 × 10⁸ m | α² < 5.9 × 10⁻¹¹ | 1.05 × 10⁷⁷ |
| Cassini radio links (Bertotti, Iess and Tortora 2003) | longer than the solar system | α² < 1.25 × 10⁻⁵ | not defined |

The torsion-balance limits are at 95 percent confidence. The lunar bound follows from an anomalous precession of the perigee below 1.6 × 10⁻¹¹ of the orbital frequency, through δω/ω = (α²/2)(a/λ)² e^(−a/λ) (Adelberger, Heckel and Nelson 2003) at λ = a/2, half the radius a = 3.844 × 10⁸ m of the Moon's orbit, where the test is most sensitive. The Cassini bound is the measured γ − 1 = (2.1 ± 2.3) × 10⁻⁵ taken at two standard deviations. All four are CITED, and the last column is MEASURED from them.

Three readings of the table. At gravitational strength the range is below 38.6 μm, and the coefficient of the density term is then below 7.2 × 10⁶¹ in magnitude: twenty decades inside the 4.3 × 10⁸¹ that a clock comparison could reach. The density term itself is at most 1.6 × 10⁻³¹ between vacuum and the interior of lead and 1.7 × 10⁻³⁵ in air at sea level, 20 and 24 decades below the redshift of §9.1. At long range the bound falls on α² alone: the Earth's potential at its surface is 6.96 × 10⁻¹⁰ in units of c², so the Earth's own field changes the fourteen mass ratios between its surface and a distant point by less than 8.7 × 10⁻¹⁵. And the product λ_Γ κ has no single bound: it is bounded range by range, most tightly where forces are measured best.

**One number.** The model fixes neither parameter, and a prediction that can fail needs one more choice. Take the mass of the field to be the vacuum scale of §7.4, ρ_Λ^(1/4) = 2.24 meV, the mass that the energy density of the vacuum defines. The range is then its Compton wavelength,

λ = ħ/(ρ_Λ^(1/4) c) = 88.1 ± 0.6 μm,

the uncertainty being that of the Planck 2018 values of the Hubble constant and Ω_Λ taken as fully correlated; taken as independent they give 0.4 μm. This is the length that the torsion-balance experiments call the dark-energy length; they quote 85 μm for a density of 3.8 keV cm⁻³, and the Planck 2018 values used here give 3.27 keV cm⁻³. At 88.1 μm a field of gravitational strength is excluded by both torsion-balance results of Table 8. The completed hypothesis with the vacuum-scale range and α² = 1 is refuted, at the confidence of those limits. With that range it survives only for α² below the published exclusion curve at 88 μm, which lies below 1 and is not read off here; the coefficient of the density term is then 3.7 × 10⁶² α². The number depends on a convention. With the mass taken as (Λℓ²)^(1/4) m_Pl = 5.01 meV, without the factor 8π, the range is 39.4 μm, which is 0.8 μm inside the excluded region. The experiments have reached both versions.

**What the completion leaves open.** Nothing in this paper fixes α² or λ. When L is not zero there are two more parameters, L and Γ_c, and their bounds are not derived. The evolution of the field over cosmic time, strong fields, and the stability of a small mass for a field coupled to all matter are not examined. The completion also has a cost. It keeps the kernel's dependence on density and gives up its vocabulary: Γ and χ are no longer independent quantities, the readout factor is a scalar field of a known kind, and the model predicts nothing that distinguishes it from a scalar–tensor theory with a Yukawa or a chameleon field. What the completion gains is that the model can now be wrong, and one version of it is.

---

## §10 · What a derivation would be, and what is open

Nothing in §2 to §9 derives a value. It is worth saying what would.

A derivation of one of the twenty-six is a relation that fixes it from the others, or from fewer inputs, and that is stated before the value is used. It names the scheme and scale at which the relation holds, because most of the twenty-six run. It gives a number and an uncertainty that the measurement could contradict. By that standard the identities of §2 fail because they hold for every assignment; the basis change of §3 fails because it moves no dimensionless number; the tests of §5 fail because they find nothing distinguished; the running of §6 fails because its boundary values are inputs; the conditions of §7 fail because they are inequalities, satisfied with room to spare; the closures of §8 fail because they do not see the values; and the hypothesis of §9 fails because, even completed, its two parameters are free; the one version that fixes a range gives a number, 88.1 μm, and at gravitational strength the measurements contradict it.

What remains open, in the order of how sharply it can be posed:

1. **The vacuum scale and the neutrino scale.** ρ_Λ^(1/4) = 2.24 meV and √Δm²₂₁ = 8.72 meV differ by a factor 3.9. A measurement of the lightest neutrino mass, or of the sum to better than 10 meV, would say whether the lightest mass lies near the vacuum scale. Whether a relation exists is not known.

2. **The crossings.** The one-loop crossings span four decades. Any field content that brings them together changes the coefficients of §6 and is a prediction of new particles, which is a different paper.

3. **The pairing.** No statistic has been found under which the slot pairing of quarks with leptons is distinguished among the 720. A statistic stated in advance, with a reason, would be a test; the variance of §5 is not one.

4. **The natural index.** §8 shows that the four-tier index is four closed blocks. Whether some other coordinates on the twenty-six, with more structure than a full box, carry a closure with a non-trivial demand is not examined here.

5. **The readout hypothesis.** The strength α² and the range λ of §9.2, which nothing here fixes; the logarithmic term, whose bounds are not derived when L is not zero; and the exclusion curve at 88 μm, which decides how much of the vacuum-scale version survives.

---

## §11 · Verification record

Every number in this paper is recomputed by the check that accompanies it or is marked CITED. The check runs **150 obligations**, all of which pass: **39 EXHAUSTIVE**, **90 MEASURED**, **16 PROVED** in the sense of an exact-arithmetic instance of a statement proved above, **4 SAMPLED** and **1 CITED**. Its self-test adds **41 negative controls**, false statements each of which the same code must refute, and it refutes all 41. Nothing here is machine-checked by a solver: every finite claim is small enough to enumerate, and the largest family visited is the 720 bijections. The five closure operators are those of the hierarchy law's own instrument, imported and not re-implemented.

**Table 9. The verification record, by object.**

| object | status | family, domain or witness |
|---|---|---|
| structure of τ, σ and S; S_G = S (Propositions 1, 2) | PROVED; EXHAUSTIVE | the 26 slots |
| count of the cycle type (Proposition 3) | PROVED | exact integer arithmetic; 7.293 × 10²¹ |
| ∣S(X)∣ = ∣X∣ | SAMPLED | S and 1,000 random permutations, seed 1 |
| telescoping (Theorem 1) | PROVED; SAMPLED | 200 rational assignments on S and 200 random permutations, seed 26 |
| unit identities (a) to (g) (Theorem 2) | PROVED | exponent vectors in exact rationals; determinant −3/2 |
| the same on CODATA values | MEASURED | to five figures |
| one relation, four coefficients (Proposition 4) | PROVED | coefficients 3, −1, −1, 2 |
| gauge couplings at 91.1876 GeV | CITED | Huang and Zhou 2021 |
| Table 1; Λℓ²; the span | MEASURED | CODATA 2022, Review 2026, Planck 2018 |
| pairing variance and rank | MEASURED; EXHAUSTIVE | the 720 bijections; five neutrino cases; two scales |
| step mean and its two largest terms; Table 4 | MEASURED | the 26 slots |
| control for the steps | SAMPLED | 20,000 draws, seed 2026 |
| exact control mean | PROVED | (24/26)(35/3) |
| one-loop values, crossings, pole | MEASURED | coefficients CITED |
| one loop against three loops | MEASURED | three scales, three couplings |
| horizon, entropy, vacuum scale | MEASURED | formula CITED |
| Festina Lente in Planck units | PROVED; MEASURED | 6 · 4 · (1/8) · (1/3) = 1; the electron |
| magnetic cutoff | MEASURED | two couplings |
| neutrino sums; Table 6; where the sum meets each bound | MEASURED | seven cases; bisection |
| CP invariants | MEASURED | both sectors |
| closure sizes and demanded cells | EXHAUSTIVE | the index, 40-cell box |
| lawful and free containments | EXHAUSTIVE | 7 of 7; 6 of 13 |
| the index is not closed as written | REFUTATION | (3, 7) = (2, 7) ∨ (3, 1) |
| order excess formula (Proposition 6) | PROVED; EXHAUSTIVE | the 24 tier orders |
| the four blocks closed | EXHAUSTIVE | boxes 1 × 4, 1 × 2, 2 × 4, 2 × 3 × 2 |
| pairwise data do not fix the join-closure | REFUTATION; EXHAUSTIVE | witness 001; the 8 cells; d = 3 to 8 |
| conformal form and weak field (Proposition 7, Corollaries 3, 4) | PROVED | |
| densities, potential difference, bound | MEASURED | air, water, lead, nuclear matter |
| Gρ_Pl/c² = ℓ⁻²; m_Pl c² t_Pl = ħ (Propositions 8, 9) | PROVED | exponent vectors in exact rationals |
| the Yukawa weight and its equation | MEASURED | Simpson's rule to nine figures; three radii |
| the coefficient 4πα²(λ/ℓ)² at 1 m, 38.6 μm, 88.1 μm and 1.92 × 10⁸ m | MEASURED | limits CITED |
| the vacuum-scale range and its uncertainty | MEASURED | Planck 2018; 85 μm at the experiments' density |
| χ in matter; the bound on κ | MEASURED | three media, twelve figures |
| the slope of the kernel (Corollary 5) | PROVED; MEASURED | an exact rational difference quotient; both limits |
| the lunar and Cassini bounds on α²; Table 8 | MEASURED | limits CITED |

**The negative controls.** The 41 false statements fall in seven groups; the following are among them. On the permutation: that S has order 6, that the gravity-first permutation differs from S, that an open path telescopes, that fewer than a million permutations share the cycle type. On the cosmological constant: that Λℓ² is 1.0 × 10⁻¹²² to two figures, with the entropy, horizon and mass scale that would follow from it. On the couplings: that the cited g₃ is the five-flavour coupling, that the couplings meet within a factor 2, that the top Yukawa coupling is 0.995. On the pairing: that the slot pairing has the least variance of the 720, that it lies in the lowest tenth, that a common scale raises the variance by more than 1, that lowering the lightest neutrino mass from 10 meV to 1 meV leaves the rank and the mean step where they were. On the consistency conditions: a mis-stated right-hand side for Festina Lente, a margin of 35 decades, a sum under 64 meV at a lightest mass of 10 meV, a lightest neutrino mass at the vacuum scale excluded for inverted ordering by the splittings. On the readout: that Gρ_Pl/c² is one inverse Planck length, that κ = 1 respects the model's inequality, that the coefficient of the density term is of order 1 at a range of one metre, that a field of gravitational strength at 88.1 μm lies inside the published limit, that lunar ranging allows a strength of 10⁻⁹, that the Cassini result allows α² = 10⁻⁴, that the slope of the kernel is the same below and above the crossover. On the closures: that exactly four containments are lawful, that geometry inside order or inside algebra is among them, that the index is closed as written, that the order excess does not depend on the tier order, that the projection of the witness closure is {00, 11}. Each is refuted by the code that passes the obligations.

**What is not checked.** The cited inputs are taken as printed by their sources. The proofs of Theorem 1, Theorem 2 and Propositions 2 to 9 are on the page; the check computes instances of them and cannot replace them. The inequalities of §7.2 and §7.3 are conjectures, and the check evaluates them without supporting them. The one-loop coefficients are cited, not derived. The experimental limits of Table 8 are taken as their sources print them; the exclusion curves themselves are not re-read, and the variation of the field equation in §9.2 is done by hand, not by the check.

---

## References

- Adelberger, E. G., Heckel, B. R. and Nelson, A. E. (2003). Tests of the gravitational inverse-square law. *Annual Review of Nuclear and Particle Science* **53**, 77–121. arXiv:hep-ph/0307284.
- Arkani-Hamed, N., Motl, L., Nicolis, A. and Vafa, C. (2007). The string landscape, black holes and gravity as the weakest force. *Journal of High Energy Physics* 06, 060. arXiv:hep-th/0601001.
- Baez, J. C. (2011). How many fundamental constants are there? 22 April 2011. https://math.ucr.edu/home/baez/constants.html
- Bertotti, B., Iess, L. and Tortora, P. (2003). A test of general relativity using radio links with the Cassini spacecraft. *Nature* **425**, 374–376. 10.1038/nature01997
- Damour, T. and Esposito-Farèse, G. (1992). Tensor-multi-scalar theories of gravitation. *Classical and Quantum Gravity* **9**, 2093–2176. 10.1088/0264-9381/9/9/015
- Delva, P. et al. (2018). A gravitational redshift test using eccentric Galileo satellites. *Physical Review Letters* **121**, 231101. arXiv:1812.03711.
- DESI Collaboration (2025). DESI DR2 results II: measurements of baryon acoustic oscillations and cosmological constraints. *Physical Review D* **112**, 083515. arXiv:2503.14738.
- Gibbons, G. W. and Hawking, S. W. (1977). Cosmological event horizons, thermodynamics, and particle creation. *Physical Review D* **15**, 2738–2751. 10.1103/PhysRevD.15.2738
- Huang, G.-y. and Zhou, S. (2021). Precise values of running quark and lepton masses in the Standard Model. *Physical Review D* **103**, 016010. arXiv:2009.04851.
- Jarlskog, C. (1985). Commutator of the quark mass matrices in the standard electroweak model and a measure of maximal CP nonconservation. *Physical Review Letters* **55**, 1039.
- Kapner, D. J., Cook, T. S., Adelberger, E. G., Gundlach, J. H., Heckel, B. R., Hoyle, C. D. and Swanson, H. E. (2007). Tests of the gravitational inverse-square law below the dark-energy length scale. *Physical Review Letters* **98**, 021101. arXiv:hep-ph/0611184.
- Khoury, J. and Weltman, A. (2004). Chameleon fields: awaiting surprises for tests of gravity in space. *Physical Review Letters* **93**, 171104. arXiv:astro-ph/0309300.
- Lach, M. (2026). *The Hierarchy Law of Mathematical Languages*. This collection.
- Lee, J. G., Adelberger, E. G., Cook, T. S., Fleischer, S. M. and Heckel, B. R. (2020). New test of the gravitational 1/r² law at separations down to 52 μm. *Physical Review Letters* **124**, 101101. arXiv:2002.11761.
- Machacek, M. E. and Vaughn, M. T. (1983). Two-loop renormalization group equations in a general quantum field theory: (I). Wave function renormalization. *Nuclear Physics B* **222**(1), 83–103. 10.1016/0550-3213(83)90610-7
- Margolus, N. and Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D* **120**, 188–195. arXiv:quant-ph/9710043.
- Merkowitz, S. M. (2010). Tests of gravity using lunar laser ranging. *Living Reviews in Relativity* **13**, 7. 10.12942/lrr-2010-7
- Mohr, P. J., Newell, D. B., Taylor, B. N. and Tiesinga, E. (2025). CODATA recommended values of the fundamental physical constants: 2022. *Reviews of Modern Physics* **97**, 025002. arXiv:2409.03787.
- Montero, M., Van Riet, T. and Venken, G. (2020). Festina Lente: EFT constraints from charged black hole evaporation in de Sitter. *Journal of High Energy Physics* 01, 039. arXiv:1910.01648.
- Montero, M., Vafa, C., Van Riet, T. and Venken, G. (2021). The FL bound and its phenomenological implications. *Journal of High Energy Physics* 10, 009. arXiv:2106.07650.
- Particle Data Group (2026). Review of Particle Physics. *International Journal of Modern Physics A* **41**, 2630011.
- Planck Collaboration (2020). Planck 2018 results. VI. Cosmological parameters. *Astronomy and Astrophysics* **641**, A6. arXiv:1807.06209.
- Touboul, P. et al. (2022). MICROSCOPE mission: final results of the test of the equivalence principle. *Physical Review Letters* **129**, 121102. arXiv:2209.15487.
- Uzan, J.-P. (2011). Varying constants, gravitation and cosmology. *Living Reviews in Relativity* **14**, 2. arXiv:1009.5514.
