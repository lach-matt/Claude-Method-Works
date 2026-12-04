# AUDIT — constants26, "Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants: Dual-Basis Closure, RG Evolution, and UV Consistency Bounds"

Audited 2026-12-04. Two things are audited here and they are kept apart.

- **Part A** is the adversarial reading of the manuscript the paper was prepared from: version 13.1,
  held as read in `source/V13.1-doc-as-read.md` (1,036 lines; line numbers below are that file's)
  and `source/V13.1-pdf-as-read.txt` (1,585 lines). Every finding names its source line, what the
  manuscript prints, what is measured, and what became of it in the repaired paper.
- **Part B** is the audit of the repaired paper `PAPER.md` (543 lines, about 11,200 words, dated
  4 December 2026) against `papers/method/PAPER-SPEC.md`, with its check, its figures and its render.

**Who audited.** One hand, in one session, inline. The author asked that the work not be fanned out
to workflows or sub-agents; two fan-out passes that had been started (a lookup of the references and
a refutation pass over findings M1 to M41) were stopped before either returned, and **no verdict from
them is in this record**. Every finding below was then re-verified inline against its source line and
against `check.py`. The three reader passes of Part B (mathematician, physicist, referee) are the
same hand reading three times with three briefs, not three independent readers. That is weaker than
the three-reader audits the ten papers under `papers/method/` carry, and it is said here so that it
is not taken for one.

**What was run.**

| run | result |
|---|---|
| `python3 check.py` | **127 obligations — 39 EXHAUSTIVE, 70 MEASURED, 13 PROVED, 4 SAMPLED, 1 CITED — 0 failed**, exit 0, under 2 s |
| `python3 check.py --selftest` | the same 127, and **32 negative controls, 0 not refuted**, exit 0 |
| `python3 papers/method/lint.py research/warp-drive/paper/constants26` | 0 hits |
| `python3 figures.py`, then md5 of the three figures against `FIGURES.tsv` | all three match; a second run reproduces the same three md5s |
| `python3 papers/method/render.py research/warp-drive/paper/constants26` | 19 pages, 0.32 MB; all 19 read as images on the first render, pages 6, 15 and 16 re-read after the three rendering repairs of B.4 |

These runs were made with the container's `python3`, which is 3.13.18. The check is stdlib-only,
imports the hierarchy-law instrument `research/warp-drive/hlaw.py` by path, and returns the same 127
and 32 under Python 3.11 and 3.12 (measured). `figures.py` needs matplotlib, which here is 3.11.2 and
installed for Python 3.13 only; the md5s in `FIGURES.tsv` are of that version's output, and another
version may write different bytes for the same figure.

---

## Part A — the manuscript, read adversarially

### A.0 · The verdict in one paragraph

The manuscript's exact statements are true, and nearly all of them are true of any permutation, of
any change of unit basis and of any list of positive numbers.
Its numerical statements about the constants contain errors of arithmetic, of convention and of
input, of which the largest is the cosmological constant in Planck units, taken as 1.0 × 10⁻¹²² where
the cited cosmology gives 2.85 × 10⁻¹²²; a chain of printed figures follows from the rounded value. Its
statements about the hierarchy law misreport the law. Its reference list is the most serious defect:
of 22 entries, 4 are correct as printed. And nothing in it deduces a value, which is what the title's
"law-deduced" would be read to claim. The manuscript itself says as much in places ("physical
dynamics cannot be deduced from permutation closure alone", line 836; "Yukawa couplings remain
empirical inputs", the same line); the repaired paper makes that the first sentence of its result and
keeps what survives: the index, the permutation and its count, the telescoping theorem as a statement
of what it does not show, the unit-basis identities, two honest tests on the values, the one-loop
running against published three-loop values, three consistency inequalities evaluated at the cited
inputs, the five closures measured on the index with a new proposition that explains the measurement,
and the readout model stated as a hypothesis with its actual consequences derived.

### A.1 · Numerical findings

Each row: the finding, the source line, what is printed, what is measured, and the disposition.
"Control" means the printed figure is one of the 32 negative controls of the check's selftest and is
refuted there by the code that passes the obligations.

| id | line | printed | measured | disposition |
|---|---|---|---|---|
| M1 | 168 | log₁₀(m_ν₂/m_s) = −10.03 | −9.85 from the manuscript's own 13.2 meV and 93.5 MeV; −9.85 at the cited inputs | **stands.** Repaired in Table 3. Control |
| M2 | 168 | variance of the six logs 19.27, 19.3rd percentile, mean 26.36, min 10.77, max 41.76 | the population variance of the six logs as printed is 19.25; with the fourth corrected, 18.99. At the cited inputs 18.98, 135 of 720 below (18.8th percentile), mean 26.04, min 10.57, max 41.35 | **stands.** §5.1. Control (19.27) |
| M3 | 168, 418, 490 | "common-scale variance of 22.72" | of the six common-scale logs as printed, 22.69 is the **sample** variance (divisor 5) and 18.91 the population variance (divisor 6); the 19.27 beside it is a population variance. The reported rise from 19.27 to 22.72 is the change of divisor. At the cited running masses the population variance is 18.87 | **stands.** §5.1 states one convention and the common-scale figure. Two controls |
| M4 | 139, 172, 180, 486 | g₃ ≈ 1.212 beside α₃(M_Z) ≈ 0.1180 | the two disagree: √(4π · 0.1180) = 1.2177 and 1.212²/4π = 0.1169. The cause is two definitions of the strong coupling at one scale: 0.1180 is the five-flavour value the Review quotes, and a six-flavour full-Standard-Model value is what belongs with b₃ = −7 above the top mass | **stands as an inconsistency; my first correction is withdrawn.** I first proposed 1.218. On reading the cited running tables (Huang and Zhou 2021) the six-flavour value is 1.2104 ± 0.0051, and the printed 1.212 is inside that. The paper uses 1.2104, states both definitions, and pins α₃ = 0.1166 against 0.1180. Control |
| M5 | 273 | g_Y ≈ 0.3572 and g₂ ≈ 0.6510 "yield α(M_Z) ≈ 1/127.9" | they yield 1/128.1 (128.14 from the printed digits) | **stands; my first correction is withdrawn.** I first proposed replacing the couplings by ones that return 127.93. The printed g₁ = 0.4612 and g₂ = 0.6510 are the cited full-Standard-Model values to four figures and are **confirmed**; 127.9 is the five-flavour quantity and is not what they combine to. §4 says so. Control |
| M6 | 172, 482, 486 | α₁(M_Z) ≈ 0.01692 in two places, 0.01695 in a third | 0.01693 | **stands** (minor). One value, §6 |
| M7 | 480 | top Yukawa y_t ≈ 0.995 | 0.991 at the cited 172.60 GeV; 0.991 to 0.992 over the manuscript's own range 172.5–172.7 GeV (line 155) with its 246.22 GeV. 0.995 would need a top mass of 173.2 GeV | **stands.** Pinned. Control |
| M8 | 147, 650 | θ₁₂ ≈ 33.4° in the table, 33.65° later | sin²θ₁₂ = 0.307 is 33.65° | **stands** (minor). Pinned |
| M9 | 317, 550, 838 | potential difference over 400 km taken as g h/c² ≈ 4.36–4.37 × 10⁻¹¹ | GM(1/R − 1/(R + h))/c² = 4.11 × 10⁻¹¹; the uniform-field estimate overstates it by six percent | **stands.** §9 prints both. Control |
| M10 | 180, 519, 527, 558, 612 | Λℓ² ∼ 1.0 × 10⁻¹²²; entropy 9.42 × 10¹²²; horizon 1.73 × 10⁶¹ ℓ; (Λℓ²)^(1/4) = 3.1622776 × 10⁻³¹; "3.86079 meV" | Λℓ² = 2.85 × 10⁻¹²² from H₀ = 67.36 and Ω_Λ = 0.6847; entropy 3.31 × 10¹²² nats; horizon 1.03 × 10⁶¹ ℓ; (Λℓ²)^(1/4) m_Pl = 5.01 meV; ρ_Λ^(1/4) = 2.24 meV. The printed entropy, horizon, fourth root and 3.86079 meV all reproduce from 1.0 × 10⁻¹²² exactly, to the digits printed: they are eight-figure results of a one-figure input | **stands.** The largest numerical defect. §4, §7.1, §7.4. Four controls |
| M11 | 519, 540, 558, 580 | entropy in "bits/nats" as one number | A/4ℓ² is in nats; in bits it is 4.78 × 10¹²² | **stands** (minor). §7.1 |
| M12 | 273, 375 | "μ₀ = c⁻²"; proper-time intervals written "dt" | ε₀μ₀ = c⁻²; dτ | **stands** (minor). Neither sentence is carried |
| M13 | 168, 172, 422, 814 | light-quark masses at M_Z of 1.13, 2.47, 49.1 MeV from one factor 0.5254 | the cited tables give 1.23, 2.67, 53.16 MeV: a factor 0.57 for each of u, d, s | **stands.** §4, §5.1; the factor is pinned at 0.57 |
| M14 | 782 | π₂₃(J(X₃)) = {(0,0), (1,1)} | {(0,0), (0,1), (1,1)}. The printed set omits the image of (1,0,1), a cell of J(X₃) as the manuscript itself lists it, and the cylinder printed at line 786 could not contain (0,0,1) under it | **stands.** §8. Control |
| M15 | 828 | truncating sin θ₁₃ "from 0.00370 to 0.0037" shifts a product by +0.27 % | the two numbers are the same number | **stands** (minor). Not carried |
| M16 | 527, 535 | Festina Lente as m⁴ ≥ 2 g² M̄² H², then (m_e/m_Pl)⁴ ≥ (2/8π) e² Λℓ²/3, margin 1.26 × 10³⁵ | the published bound is m⁴ ≥ 6 (gq)² M_P² H² with the reduced Planck mass; with H² = Λ/3 and g² = 4πα it is (m/m_Pl)⁴ ≥ α Λℓ² exactly (6 · 4 · 1/8 · 1/3 = 1). The printed right-hand side is one third of that. At the cited inputs: 3.07 × 10⁻⁹⁰ against 2.08 × 10⁻¹²⁴, a margin of 1.5 × 10³⁴, 34 decades and not 35. The printed 1.26 × 10³⁵ reproduces from the printed form and Λℓ² = 10⁻¹²² | **stands.** §7.2. Two controls |
| M17 | 630 | inverted ordering, m₃ = 0: m₁ ≈ 47.983, m₂ ≈ 48.762 meV, sum 96.745, with ∣Δm²₃₂∣ ≈ 2377.7 meV² | the printed 2377.7 is already ∣Δm²₃₁∣ − Δm²₂₁, and the line subtracts Δm²₂₁ from it again. At the cited splittings: 49.44 and 50.20 meV, sum 99.64. The "un-subtracted" figures the same line dismisses (49.271, 50.030, 99.301) are the nearer ones | **stands.** Table 6. Control |
| M18 | 158–162 | the neutrino rows of the reference table: slot 4.2 "bound-limited", slot 4.4 a lower bound (≥ 8.7 meV), slot 4.6 a benchmark value (50.5 meV) | three rows of one table under three different readings | **stands.** D1 and §4 say the three slots hold one benchmark, name it, and vary it |
| M19 | 143–146 | CKM: 0.2251(8), 0.0419(4), 0.00370(8), 1.14 rad | the Review's fit in the standard parametrisation: 0.22517, 0.04189, 0.003763, 1.154. The printed central values agree to their own rounding except sin θ₁₃, where 0.00370 against 0.003763 is 0.8 of the printed uncertainty | **stands in part.** My first statement ("do not match") was too strong: three of four match. Table 1 carries the fit's values; the Jarlskog invariant computed from them is 3.16 × 10⁻⁵, the value the Review prints |
| M20 | 486 | crossings: 1–2 near 1.01 × 10¹³ GeV, 2–3 near 9.73 × 10¹⁶ GeV | 1.0 × 10¹³, 2.4 × 10¹⁴ (1–3) and 9.2 × 10¹⁶ GeV at the cited couplings. The printed pair reproduces from the manuscript's own inputs; the 2–3 crossing moves by about five percent when the six-flavour α₃ replaces the five-flavour one | **confirmed on its own inputs; restated on the cited ones.** §6, with the truncation measured against published three-loop values (Table 5), which the manuscript did not do |

Two further figures of the manuscript were recomputed and are not among M1 to M20.

- **The step control** (line 549): mean ∣log₁₀ step∣ printed 12.69 against a control of 10.75 ± 1.68,
  z = +1.15. Measured: 12.65 against 10.76 ± 1.69 (20,000 draws, seed 2026), z = 1.12; the control's
  exact mean is (24/26)(35/3) = 10.77. The manuscript's reading of it is right and is kept. What it
  does not say, and §5.2 now does: two of the 26 steps, into Λℓ² and out of it, carry 243 of the 329
  decades, and without them the mean is 3.59.
- **The gauge couplings** g₁ = 0.4612 and g₂ = 0.6510 (lines 137–138): confirmed at source, as M5 says.

### A.2 · Findings on the argument

| id | line | the manuscript | the finding | disposition |
|---|---|---|---|---|
| M21 | 79 | "the realization excess vanishes identically: E(S(X)) = ∣S(X)∣ − ∣X∣ = 0" | true of every bijection of every finite set, so it tests nothing; and it is not the closure excess of the hierarchy law, whose name it borrows | **stands.** §2 says so in one paragraph and checks it on 1,000 random permutations; §8 measures the excess that is not zero |
| M22 | 262 | "π_R shifts Tier 1 indices by −1 (mod 4)" | as the manuscript's own tables define it the shift is +1: slot 4 goes to slot 1 and slot j to j + 1 | **stands.** Proposition 2. Control |
| M23 | 207–262 | the conjugate S_G = π_R S π_R⁻¹ presented as a second operator | π_R is S restricted to tier 1, so it commutes with S and S_G = S slot for slot | **stands.** Proposition 2. Control |
| M24 | 458, 836 | the 26-element index is a "closed manifold", a "closed algebraic manifold" | it is a finite set | **stands.** The word is not used |
| M25 | 3, 664–814 | "d=3 / d=4 closure diagnostics" | the length of a permutation cycle is treated as a dimension | **stands.** Not carried; §8 uses the number of coordinates of an address, which is a dimension |
| M26 | 180, 549, 828 | cycle products verified numerically to sixteen digits | the products equal 1 for any positive numbers. The manuscript says this itself at lines 549 and 828 and still tabulates the products as audits | **stands.** Theorem 1 and Corollary 1; the check verifies it on 200 random assignments and 200 random permutations and shows it failing on an open path |
| M27 | — | the cycle type of S given as its signature | 26!/55,296 = 7,293,320,694,563,904,000,000 permutations share it | **stands.** Proposition 3. Control |
| M28 | 558, 612, 616, 629 | an "IR mass floor" of 3.861 meV; a normal-ordering benchmark whose lightest mass "matches (G1.1)^(1/4) identically" | 3.861 meV follows from the rounded Λℓ² (M10); the match is the benchmark's own definition, since its lightest mass was set equal to the floor | **stands.** §7.4 gives the dark-energy scale as 2.24 meV, states the coincidence of scales as a coincidence, and derives nothing from it |
| M29 | 796 | the floor "privileges Normal Ordering" | a lightest mass at that scale fits either ordering: sums 61.5 meV (normal) and 102.0 meV (inverted). The manuscript compares normal ordering with m₁ at the floor against inverted ordering with m₃ = 0 | **stands.** §7.4 and Table 6: what separates the orderings is the bound on the sum of masses, not the floor. Control |
| M30 | 168 | the slot pairing u–e, d–ν₁, c–μ, s–ν₂, t–τ, b–ν₃ | it is not the weak-isospin pairing. Its variance is unremarkable (135 of 720 below); the isospin pairing has variance 27.54 with 402 of 720 below. Of the 18.98, 18.40 is the gap between the three charged-lepton ratios and the three neutrino ratios | **stands.** The manuscript reaches the same reading ("an organizational ledger structure rather than a dynamical mass law") from wrong numbers; §5.1 reaches it from right ones and adds the decomposition. Two controls |
| M31 | 293–317 | the readout kernel and its low-orbit benchmark | the benchmark constrains nothing: for a unit coefficient the density term is 2.38 × 10⁻⁹⁷, 86 decades below the redshift it is set beside, so the coupling is bounded only by 1.73 × 10⁸⁶ ε; and the normalisation Φ = 1 at the vacuum value is never attained once the vacuum floor the manuscript imposes is present | **stands.** §9, with the bound pinned (4.3 × 10⁸¹ at ε = 2.48 × 10⁻⁵) |
| M32 | 309, 317 | a universal readout is said to satisfy equivalence-principle bounds; invariance under a change of units is offered as the model's consistency | a position-dependent rest energy is a conformal rescaling of the metric (Proposition 7): universality of free fall holds identically for any universal Φ and is therefore not a test of it; invariance under a change of units is true of every dimensionless number and addresses nothing | **stands.** Proposition 7, Corollary 3 |
| M33 | 318, 376 | ∇_μ T^(μν)(eff) = 0 listed as a falsification criterion | it is asserted and never derived; Φ is prescribed as a function of position with no action or stress-energy of its own, so a probe exchanges momentum with nothing | **stands.** §9, last paragraph; §10 lists it as open |
| M34 | 1, 3, 464 | "Law-Deduced" | the gauge couplings and Yukawa couplings are inputs; no value is deduced. Line 836 concedes it | **stands; the title is the author's.** The paper keeps the title, says in §0 exactly what "law", "dynamical" and "consistency bounds" refer to, and states in bold that no value is derived. See `SOURCES.md`, "Left to the author" |
| M35 | 481 | Λℓ² set against mass ratios across "105 orders of magnitude" | the count depends on which power of a mass scale is compared: 105 decades to v/m_Pl, 88 to its square | **stands.** §4 prints both |
| M36 | 674–682 | five operators named Standard, Generator-Induced, Join, Relational and Lattice Hull, with "the exact universal inclusion chain" St ⊆ G ⊆ H_lat, J ⊆ H_lat, and "four universal containments" | the law's five languages are order, algebra, geometry, information and statistics; the manuscript's five are not these and it gives no dictionary between them. The law states seven lawful containments, not four, and no chain of three. If G is read as geometry and H_lat as algebra, "G ⊆ H_lat" is a containment the law refutes: geometry ⊄ order = algebra, with a four-cell witness in the law's own table | **stands.** D6 and §8 state the law from the released paper and run its instrument. Three controls |
| M37 | 794 | J(X_d) = X_d ∪ {Σ eᵢ} | the join-closure of X_d has 2^(d−1) cells (4, 8, 16, …, 128 for d = 3 to 8); "X_d plus one cell" is right only at d = 3. The cell that pairwise reconstruction invents is e_d | **stands.** §8, exhaustive for d = 3 to 8. Control |
| M38 | 686, 688, 796 | non-k-determinacy attributed to "Clauses B, C, D, H"; "§8c dictates … physical admissibility adjudication" | in the law paper the result belongs to one clause and one later section; the sections the manuscript cites as adjudicating physical admissibility are candidate appendices on a residual language and say nothing of physical admissibility | **stands.** The paper cites the law by its statement and makes no clause-by-clause attribution |
| M39 | 786, 837 | "c = (Għ/ℓ²)^(1/3) is an irreducible three-parameter relation" proved by the three-cell witness | an analogy, not a consequence. The true statement is elementary and is Proposition 4: one linear relation among ln c, ln G, ln ħ and ln ℓ with four nonzero coefficients constrains no three of them | **stands.** Proposition 4 |
| M40 | 777, 836 | reversal "maps upper-bound constraints (such as the Festina Lente inequality) to dual lower-bound constraints"; "The Hierarchy Law proves that the 26-constant index set forms a closed algebraic manifold" | the law's duality exchanges join with meet on a finite lattice and says nothing about inequalities among physical quantities; the second sentence is false in each of its terms | **stands.** Neither is carried |
| M41 | — | (not in the manuscript) | the 26 addresses have closures of 34, 34, 28, 34 and 26 cells; the index is the union of four blocks each closed in all five languages; the first set of figures depends on the order in which the tiers are listed | **new, and the paper's §8.** Table 7; Proposition 6 gives the order excess in closed form, Σₜ (longest row so far − this row), which is 8 here, 0 exactly when the rows are listed shortest first, and takes the values 0, 2, 4, 6, 8, 10, 14 over the 24 orders. Three controls |
| M42 | 309, 374 | "modulating the local effective rest-energy baseline leaves every dimensionless ratio … strictly invariant"; falsified if varying the readout "induces non-zero shifts in any of the 26 dimensionless constants" | under the model as written the rest mass at x is m₀Φ(x) while G, ħ and c are constants, so the fourteen entries that are masses over the Planck mass are proportional to Φ(x). The model meets its own falsification criterion (a) wherever Φ varies | **stands; the most consequential finding on the model.** Corollary 4, proved in both conformal frames. The paper says the hypothesis replaces fourteen constants by fields and belongs to the literature on varying constants (Uzan 2011) |

### A.3 · The reference list

The manuscript prints 22 references (lines 847–868). Each identifier was resolved at its record.
**Four are correct as printed.** Eleven are real papers printed with an identifier that resolves to
an unrelated paper; three attach authors or a title to an identifier that belongs to different
authors; four are descriptions with no author in place of a title.

| # | as printed | the printed identifier resolves to | verdict |
|---|---|---|---|
| 1 | Bousso, hep-th/0007146 | a paper by Banks | wrong identifier; Bousso's is hep-th/0010252 |
| 2 | Arkani-Hamed, Motl, Nicolis, Vafa, hep-th/0601001 | itself | **correct** |
| 3 | Duff, 0711.4276 | Matsas, Pleitez, Saa, Vanzella | wrong identifier; Duff's is 1412.2040 |
| 4 | Shaposhnikov, Zenhäusern, 1006.0131 | Foot, Kobakhidze, Volkas | wrong identifier; correct 0809.3406 |
| 5 | Ellis, van Elst, Murugan, Uzan, 1010.5457 | Vacaru | wrong identifier; correct 1008.1196 |
| 6 | Litim, 1102.4624 | itself | **correct** |
| 7 | Barrow, Shaw, 1108.0111 | Page | wrong identifier; correct 1105.3105 |
| 8 | Uzan, 1206.0405 | Neslusan | wrong identifier; correct 1009.5514 |
| 9 | Buttazzo et al., 1406.2319 | the FlexibleSUSY paper | wrong identifier; correct 1307.3536 |
| 10 | "Kiefer & Polarski", 1605.05980 | Altamirano, Corona-Ugalde, Khosla, Mann, Milburn, "Emergent dark energy via decoherence in quantum interactions" | authors and title do not belong to the identifier |
| 11 | Pikovski, Zych, Costa, Brukner, 1611.09919 | Khosla, Altamirano | wrong identifier; correct 1508.03296 |
| 12 | Bassi, Großardt, Ulbricht, 1706.05677 | itself | **correct** |
| 13 | Christiansen, Eichhorn, 1710.07098 | Loizides et al. | wrong identifier; correct 1702.07724 |
| 14 | Eichhorn, Held, 1803.02355 | Bonanno et al. | wrong identifier; correct 1707.01107 |
| 15 | Montero, Van Riet, Venken, 1908.05275 | Stebbins, Krnjaic | wrong identifier; correct 1910.01648 |
| 16 | "Matsas, Pleitez, Saa, Vanzella", 2005.08196 | Sheykin, Manida | authors do not belong to the identifier (their paper is the one entry 3's identifier resolves to) |
| 17 | a description, no author, 2009.05574 | a paper by T. P. Singh | no author or title given |
| 18 | "Montero, Rudelius, Valenzuela", 2106.07650 | Montero, Vafa, Van Riet, Venken, "The FL bound and its phenomenological implications" | authors and title do not belong to the identifier |
| 19 | Montero, Vafa, Valenzuela, 2205.12293 | itself | **correct** |
| 20 | a description, no author, 2607.21695 | a 2026 paper by B. Muntz | no author or title given |
| 21 | a description, no author, 2610.04909 | a 2026 paper by C. Vafa | no author or title given |
| 22 | a description, no author, 2610.33220 | a 2026 paper by Saldanha and Yokomizo | no author or title given |

None of the 22 is a source for a number: the manuscript cites no edition of the Review of Particle
Physics, no CODATA adjustment, no Planck paper, no source for its running couplings, not Baez, and
not the hierarchy law it applies. The entries describe a literature the manuscript's argument does
not use. **Disposition:** the repaired paper's list is built from nothing in the manuscript's. It has
sixteen entries, each one used in the text and each verified at its record (authors, title, journal,
volume, year, identifier): the data sources, Baez, the hierarchy law, the three papers whose
inequalities §7 evaluates, the running tables, and the four experimental results §7 and §9 compare
against. Three of the manuscript's entries survive: 2 as printed, 8 and 15 under their right
identifiers; and entry 18's identifier survives under its right authors and title.

### A.4 · What the manuscript has that the paper does not carry

Stated so that nothing is dropped silently. Each is in the source witness and can be restored by the
author.

- **The appendix manifest** (a JSON listing of the tables) and the version history in the byline.
- **The "Quest" chain of Part C** (lines 558–660) as a chain. Its four numerical contents are kept and
  recomputed in §7; the framing that each step constrains the next is not, because M28 and M29 remove
  the two links it rests on.
- **The "bridges" between permutation steps and proper time** (line 548): an interpolation between
  slots is defined and nothing is done with it.
- **The survey paragraphs** on asymptotic safety, unimodular gravity, decoherence and quantum clocks
  that carried the manuscript's references 4 to 14 and 20 to 22. The argument does not use them, and
  eleven of the fourteen identifiers were wrong.
- **The clause-by-clause application of the hierarchy law to the unit relation** (lines 772–809),
  replaced by Proposition 4 and by the witness family measured (M37, M39).

---

## Part B — the repaired paper

### B.0 · Every printed number against the check

Each number in the abstract, §0, Tables 1 to 8, §2 to §9 and the three figure captions was located on
a line of the check's output. The printed tables are pinned whole: Table 1 as 26 four-figure strings,
Table 4 as 26 two-decimal steps, Table 5 as eighteen four-decimal couplings, Table 3's six logs,
Table 6's sums, Table 7's five sizes and the cells each language adds. Table 2 is the cycle
decomposition the check asserts cycle by cycle. Table 8's counts are the check's own (39 + 70 + 13 +
4 + 1 = 127; 32 controls).

Numbers the paper prints that are **cited and not computed**: the experimental results it compares
against (the MICROSCOPE Eötvös parameter, the Galileo redshift coefficient 0.19 ± 2.48 × 10⁻⁵, the
two cosmological bounds 120 meV and 64 meV, the Review's 0.23140 ± 0.00006 and 3.16 × 10⁻⁵), the
uncertainty 0.0051 on the cited g₃, and the three-loop couplings of Table 5's second rows. They are
entries of the check's input table under their source and are compared, not derived.

### B.1 · First reader: a mathematician

| # | finding | disposition |
|---|---|---|
| B1-1 | Proposition 1's proof argued the order of S from "orbit lengths" in a way that used the conclusion | **repaired**: the cycle type is exhibited, the order is the least common multiple of 6, 4 and 1, and S^k ≠ id for k < 12 is checked slot by slot |
| B1-2 | Corollary 2 said only that dimensionless numbers are unchanged, which is true of any change of units and proves nothing about these two bases | **repaired**: it now states that the natural units of the two bases coincide (c = ħ = G = 1 exactly when G = ℓ = ħ = 1), which is the content |
| B1-3 | Theorem 2's parts were lettered in the source and rendered as a numbered list, so the proof's "(a)" to "(g)" pointed at nothing | **repaired** (B.4) |
| B1-4 | Proposition 6 (the order excess) is new to this paper and its formula had no line in the check when it was written | **repaired**: the check now compares the formula with the instrument's order closure over all 24 orders of the four rows |
| B1-5 | the status of the exact identities was a word outside the house vocabulary | **repaired**: PROVED, with the docstring saying what the check does for a proved identity (its exact-arithmetic instance) |
| B1-6 | Proposition 3 counts the permutations of a cycle type; is that a result of the paper | **kept**: the formula is classical and is proved in the text in a few lines; what the paper claims is the number, which the check computes in integers |
| B1-7 | "EXHAUSTIVE" on the closure sizes is exhaustive over one index, not over indexes | **kept**: each such line names its family ("the index", "the block", "24 tier orders", "d = 3..8"), and §11 says the closure results are statements about this index |

### B.2 · Second reader: a physicist

| # | finding | disposition |
|---|---|---|
| B2-1 | the first draft said the quark masses were "six conventions at five scales" | **repaired**: three at 2 GeV, two at their own mass, four pole or directly measured, as the sources give them |
| B2-2 | Figure 1's caption gave the masses "14 decades … to the top quark" | **repaired**: 13 decades, lightest neutrino to the vacuum value; now pinned |
| B2-3 | "fifteen of the twenty-six run" miscounted which entries depend on the renormalisation scale | **repaired**: the sentence names the classes instead of a count |
| B2-4 | Corollary 4's proof invoked Corollary 2, which is about unit bases, for a statement about conformal frames | **repaired**: both descriptions are written out; in the rescaled frame Newton's constant is GΦ², the ratios m/m_Pl are again ∝ Φ, and Λℓ² is unchanged |
| B2-5 | the Galileo redshift precision was applied to a ground-to-400 km comparison it did not measure | **repaired**: qualified as the precision reached on a different orbit, giving what the bound "would be" |
| B2-6 | "larger by seventeen decades" for nuclear against atomic density was loose | **repaired**: the three densities are printed (1.94 × 10⁻⁹⁴, 2.2 × 10⁻⁹³, 4.5 × 10⁻⁸⁰) and pinned |
| B2-7 | the benchmark lightest mass of 10 meV gives a sum of 74.46 meV, over the tighter of the two cited cosmological bounds | **kept and stated**: Table 6 shows it against both bounds; the choice of benchmark is the author's (`SOURCES.md`) |
| B2-8 | the one-loop running is used up to 10¹⁹ GeV in Figure 3 | **kept and bounded**: Table 5 measures the truncation against published three-loop values to 10¹² GeV (under one percent in each coupling); §6 says what is left out above that and that the crossings are one-loop statements |
| B2-9 | the sin²θ_W from the cited couplings is 0.23145 against the Review's 0.23140 ± 0.00006 | **kept and stated**: 5 × 10⁻⁵, inside the quoted uncertainty; pinned |

### B.3 · Third reader: a referee

| # | finding | disposition |
|---|---|---|
| B3-1 | the title promises a deduction and dynamics the paper does not contain | **kept, by the author's choice of title, and answered in the text**: the thesis line, the abstract's first paragraph and §0 say what is exact, what is measured and that no value is derived; §0 says what each word of the title refers to; §10 says what a derivation would be. An alternative title is proposed in `SOURCES.md` |
| B3-2 | "three consistency inequalities" was a miscount of what §7 evaluates | **repaired** |
| B3-3 | "to within three percent" for the within-group share of the variance (0.58 of 18.98 is 3.06 %) | **repaired**: "All but 0.58" |
| B3-4 | a sentence said a demanded cell "is what an index predicts" under the hierarchy law, which overstates the law | **repaired**: neutral wording; §8 says the four blocks demand nothing |
| B3-5 | does the paper's negative result deserve publication | **the author's call.** The paper's positive content is Propositions 3, 4 and 6, the measured closures, Corollary 4 and the bound of §9; the rest is an honest account of why the visible regularities are properties of any list |
| B3-6 | the paper names its own reference "This collection" for the hierarchy law | **kept**: it is the site's convention for a paper on the same shelf |
| B3-7 | the readout model occupies a section although the paper concludes it predicts nothing observable until a density scale is fixed | **kept**: it is the one place the manuscript proposed a measurable effect, and the section's result (Corollary 4) is a finding about it |

### B.4 · The render

All 19 pages were read as images. Three defects, all repaired and re-read:

1. Lines beginning "(a) " to "(g) " in Theorem 2 became an ordered list numbered 1 to 7, so the
   proof's letters referred to nothing. The labels are now bold text.
2. A subscript written "x_(k−1)" rendered literally. It is now xₖ₋₁.
3. Γ with a combining tilde lost the tilde in the PDF font, leaving two different quantities with one
   glyph. The symbol is now a plain Γ (thirteen sites), and the sentence that had said "Γ/Γ_c of
   order 1 or 10⁻⁹⁷" now names the factor Γ/(Γ + Γ_c) it meant.

One figure defect was repaired before the render: two tick labels of Figure 1's left window collided.

Subscripts that have no Unicode form are written with an underscore (m_Pl, λ_Γ, Γ_c), as the papers
beside this one do; the site's own renderer prints them the same way.

### B.5 · What the check does not cover

- **The proofs.** Theorems 1 and 2, Propositions 1 to 7 and Corollaries 1 to 4 are proved in the text.
  The check verifies exact instances and, for Proposition 6, the formula against the instrument over
  all 24 orders; it proves nothing about arbitrary n. Proposition 7 and Corollaries 3 and 4 are
  derivations in the text and have no line in the check beyond the orders of magnitude they are
  applied to.
- **The inputs.** Every entry of the check's input table is cited, and each was read at its source in
  this session; the check cannot detect a mis-transcribed input except where two inputs constrain one
  another (the Planck units against c, ħ, G; the CKM values against the Review's Jarlskog invariant;
  the couplings against sin²θ_W).
- **Uncertainties.** Central values only. No number in the paper is given an error bar the check
  propagates; where the reading could turn on one (sin²θ_W, g₃, the Jarlskog invariant) the cited
  uncertainty is printed beside the difference.
- **Two-loop and threshold effects** above 10¹² GeV, and everything about physics beyond the Standard
  Model. The crossings and the Landau pole are one-loop statements with the Standard Model's field
  content and are labelled so.
