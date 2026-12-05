# AUDIT — A Structural Index and Consistency Ledger of Positive Geometries

The audit of the manuscript *The Positivity-Invariant Relational Manifold (PIRM)* and of the paper made
from it, which carries the title above by the author's decision (Part C).

What the manuscript printed, what was measured, and what was done about each difference.
Nothing here is in `PAPER.md`; the paper states results and this file records how they were reached.

**One hand audited, inline, at the author's request.** Part B's three reader passes are the same
hand with three briefs, not three independent readers.

## The manuscript

| | |
|---|---|
| title | The Positivity-Invariant Relational Manifold (PIRM): A Structural Index and Consistency Ledger Across Positive Geometries, Dual-Basis Bookkeeping, and Multi-Language Closures |
| dated | December 3, 2026, 9 pages |
| Drive | one file of that title, a PDF of 423,487 bytes, in the folder that holds the constants manuscript; read by id through the Drive connector |
| witness | `source/PIRM-pdf-as-read.txt`, the PDF's text exactly as the connector returned it, 22,766 bytes, md5 `efcae90162a6fa053600a8469c7b8adc`; the PDF's own bytes were not downloaded |

Line numbers below are lines of the witness.

## Part A — the manuscript, finding by finding

The manuscript is more careful than its title: it calls itself an index and not a law, and it says
"by analogy" where it means analogy. The findings are therefore mostly of three kinds. Figures and
labels it inherits from the unpublished manuscript of the constants paper and which that paper's
published edition no longer has. Descriptions of a window that the window's own literature
contradicts. And pairings that are offered without a test, each of which was given one here.

**The central finding (P1).** The abstract says the paper "enforces four verification checks"
(line 7). No check is applied to any window anywhere in the nine pages. The one computation the
manuscript carries out, the worked example of §5.2, has an error in it (P2). The repaired paper
gives each check a definition a computation can decide and runs it on the smallest member of each
window; that is what the paper now consists of.

### A.1 The worked example

| | line | printed | measured | disposition |
|---|---|---|---|---|
| P2 | 187 | π₂₃(J(X₃)) = {(0,0), (1,1)} | {(0,0), (0,1), (1,1)}: the image of (1,0,1) is (0,1), omitted | corrected in §5; the check also evaluates the printed set and finds what follows from it: a cylinder of three cells that loses (1,0,1) and has no spurious cell, contradicting line 191 (REFUTATION, and a negative control). Inherited from the constants manuscript, line 782, finding M14 of that audit |
| P3 | 185, 191 | J(X₃) and the five-cell cylinder with (0,0,1) spurious | as printed | kept |
| P4 | 181 | order/algebra, geometry and statistics are 2-determined; join-closure fails k-determinacy for every k ≤ d − 1 when d ≥ 3 | as the law states. Over the 255 non-empty subsets of the cube: 0, 0, 0, 0 closures not 2-determined for the four, 54 for join-closure; the family X_d verified for d = 3..8 | kept, with the counts |

### A.2 Figures inherited from the unpublished constants manuscript

| | lines | printed | measured, or as published | disposition |
|---|---|---|---|---|
| P5 | 49, 141, 165, 193, 251 | Λ·ℓ² ∼ 10⁻¹²² | 2.85 × 10⁻¹²² from the cosmology the constants paper cites | the published value is quoted in §6 |
| P6 | 49, 141, 165 | S_dS ≈ 9.42 × 10¹²² | 3.31 × 10¹²²; 9.42 is 3π/10⁻¹²² exactly, the rounded input carried through | published value quoted |
| P7 | 49, 141, 165, 193, 251 | "fourth-root infrared scale", "IR floor", E_IR = (G1.1)^(1/4) m_Pl c² ≈ 3.861 meV, 3.8608 in the manifest | 3.861 is (10⁻¹²²)^(1/4) m_Pl exactly. At the measured Λℓ² the same formula gives 5.01 meV; the fourth root of the vacuum energy density, which has an 8π, is 2.24 meV. It is a scale and bounds nothing | published value quoted; the words "floor" and "infrared" are not used |
| P8 | 21, 33, 47, 103, 161, 227, 251 | "index-set closure (∣X∣ = ∣X_G∣ = 26, ledger excess E = 0)" | ∣S(X)∣ − ∣X∣ = 0 holds for every bijection of every finite set. The closure excess in the law's sense is 8, 8, 2, 8, 0 (order, algebra, geometry, information, statistics) on the 26 addresses | §7 says which is which |
| P9 | 161 | "S = S_gen ˆ S_tier and S_G = π_R ˆ S ˆ π_R⁻¹" as two permutations | S_G = S on all 26 slots; the circumflex is a lost ∘ | §7.1 states it |
| P10 | 123, 141 | "cyclic index diagnostics (d = 3, 4)", "d = 5 coupled scale chain" | the number is the length of a cycle or of a chain of statements, not a dimension. S has cycle type 6², 4³, 1² and no cycle of length 3; the 3-cycles belong to the generation shift alone | §7, with the cycle types |
| P11 | 193 | neutrino mass ratios "(G4.2–G4.6)" | the neutrino masses are slots 4.2, 4.4 and 4.6; 4.3 and 4.5 are the muon and the tau | corrected |
| P12 | 49, 141, 193, 251 | slot labels G1.1 (Λℓ²), G2.10, H1–H4 / G1–G4 | the published index writes slots t.j and holds Λℓ² at 1.4; the second labelling is the same permutation (P9) | published labels used |
| P13 | 61–153, 193, 219, 281 | the constants paper cited as "(V13.1)" by "Sections A.2–A.5, B.2–B.5", "Part C", "Sections D.3–D.4", "Quests 1–4" | the published second edition has §0 to §12 and none of these labels | every anchor remapped; the table at the end of this part |
| P14 | 141, 193 | "Quests 1–4", "the coupled scale or neutrino chain" | the published paper's §7.6 shows the four links to be a restatement, a definition with a convention in it, an assumption and a juxtaposition | §6 cites that section |

### A.3 What the two anchor papers are said to say

| | lines | printed | found | disposition |
|---|---|---|---|---|
| P15 | 93, 131, 195 | "§8c adjudication", "§8c empirical adjudication", "physical scale logic and empirical measurements (§8c adjudication) govern selection" | the law's second supplementary section concerns the word `logic` as an interpreter whose tie-breaks must be stated. It contains no physical or empirical principle. Inherited: finding M38 of the constants audit | removed; §6 states the rule on its own authority and says the law does not contain it |
| P16 | 193 | "this non-k-determinacy result warns that multi-parameter relations — such as c = (Gℏ/ℓ²)^(1/3) … — cannot be treated as independent lower-dimensional projections" | stated as a result here and as a "cautionary analogy" at line 37. Clause D concerns sets of cells; the unit relation is one linear equation. The published constants paper says so in its §8.2 and proves the property the equation does have (Proposition 4 there) by linear algebra | §5 tests the caution window by window, on sets of cells, where it means something; §5.7 says that the third check does not apply to the unit relation, and why |
| P17 | 73 | W1, convex polytopes: "Clause D 2-determinacy" | the law's geometry closure is the intersection of the cylinders over the pairwise hulls, which is 2-determined by definition. A convex hull in three dimensions is not: the alternating tetrahedron projects onto the full square three times, so its cylinder is the cube (8 cells) and its hull holds 4. In two dimensions the two agree (all 511 subsets of the 3 × 3 grid) | §5, REFUTATION |
| P18 | 25, 171–177 | the law's five operators, seven containments, four relabelling groups, Clause D and the general family | as the law states. The display at line 173 holds all seven: one, two, two, and the two directions of order = algebra. One imprecision: geometry's group *contains* the coordinate reversals on evenly spaced boxes; the law does not say it equals them | kept, with "contains" |
| P19 | 21, 33, 161, 163 | telescoping product equal to 1 on positive values; dimensionless ratios invariant under (c, ℏ, G) → (G, ℓ, ℏ); c = (Gℏ/ℓ²)^(1/3), m_Pl = (ℏ²/(Gℓ))^(1/3) | Theorem 1, Corollary 2 and Theorem 2 of the published paper | kept |

### A.4 What the windows are said to be

Each row was held against the window's own papers, read in their arXiv first versions.

| | lines | printed | found at source | disposition |
|---|---|---|---|---|
| P20 | 121, 241 | W5: "cyclic, non-planar, and Stokes or resurgence boundary structures" | Stokes polytopes are the positive geometries of *planar* tree amplitudes with quartic vertices (Banerjee, Laddha and Raman, abstract), accordiohedra of *planar* amplitudes with higher and mixed vertices (Raman; Aneesh, Jagadale and Kalyanapuram, abstracts), and the cyclohedron of one-loop tadpole diagrams (Arkani-Hamed, He, Salvatori and Thomas). None of the four papers contains the word resurgence, and "non-planar" is the opposite of their scope: of the ten six-point quartic trees the Stokes polytopes carry the three planar ones | the row is rewritten from the sources |
| P21 | 139, 245 | W7: "dual-cone emergent time" | the source says "dual polytope". "Emergent time" is its phrase, in its introduction. Old-fashioned perturbation theory is a triangulation of the dual polytope with no new vertices; the time-integral representation is one that introduces spurious poles, which cancel | reworded |
| P22 | 141 | W7 paired with Λℓ², the de Sitter entropy, the neutrino ordering and δ | the cosmological polytope is defined for a toy model of scalars with time-dependent couplings (abstract). Its canonical form is a rational function of the energies of a graph, and no cosmological parameter enters it. The pairing rests on the word | graded as a shared word |
| P23 | 195 | "applied by analogy to a three-site cosmological polytope … reasoning from lower-dimensional slices alone can miss global multi-variable constraints" | the three-site wavefunction is given by a recursion from the one- and two-site ones, in closed form: here the lower data determine the higher. Verified against the time-integral representation at three and four sites | §5 states that the caution has no instance in this window |
| P24 | 101–103 | W3: permutations S, S_G ∈ S₂₆ beside positroid cells | cells are indexed by decorated permutations, and the type of the cell is the number of anti-exceedances, which depends on a linear order of the letters. For S it is 9 in the published listing and in all 24 orders of the tiers, and ranges from 5 to 19 over all listings | §7, Proposition 5 |
| P25 | 111, 113, 163 | W4: "boundary strata matching associahedron subdivisions"; the unit-basis change beside moduli reparametrisation | the strata are the *faces* of the associahedron. A Möbius map preserves the canonical form exactly; the change of unit basis multiplies the logarithmic volume form by −3/2 and is not algebraic. What the two share is that each has invariant functions: cross-ratios, and dimensionless numbers | §4, Propositions 2 and 3 |
| P26 | 145–153, 247 | W8: "Tropical & Convex Optimization Positive Spaces"; "log-concavity"; "log-ratio checks" beside tropical fans; "sublattice hulls" beside them | the cited literature has the positive tropical Grassmannian and positroid dissections of the hypersimplex. It has no class of that name, and the manuscript cites nothing for log-concavity or optimisation. Taking a logarithm is not tropicalisation. The fan is closed under none of addition, coordinate-wise minimum and coordinate-wise maximum (witnesses at four leaves) | the window is named for what its sources contain; the pairings are graded |
| P27 | 7, 13, 17 | the general description of positive geometry: logarithmic poles on the boundary, residues that restrict to the boundary, triangulations that sum to one form, positroid cells and the hypersimplex | as the sources state | kept, with the sources named |
| P28 | 93–95, 105, 125, 131–133 | pairings with no stated relation: W2 with Yukawa inputs and running; W3 with Clause G; W5 with reversal and Clause E; W6 with the flavour hierarchy | none of the eight windows' theories contains any of the 26 constants: tree amplitudes of massless scalars, planar maximally supersymmetric gauge theory, a toy model of conformally coupled scalars | graded "none"; §6 states the count |

### A.5 The name, the checks, the manifest, the notation

| | lines | printed | found | disposition |
|---|---|---|---|---|
| P29 | 1, 29 | "Manifold" | the object is a table of eight rows; no smooth structure is defined or used. Finding M24 of the constants audit is the same word | kept at first, by the author's decision on the earlier paper, with §0 saying what each word meant; then changed by the author (Part C). §0 keeps the first name in one sentence |
| P30 | 1, 33 | "Positivity-Invariant" | the exact statements the manuscript lists hold for every positive input, and more: Theorem 1 holds with no sign condition at all, and the simplex identities for points in any position. Positivity is what makes each side a triangulation; it is not what makes the identity true | §0 and §3 |
| P31 | 203 | VC-01: an invariance that "holds identically for arbitrary positive inputs" is bookkeeping | the family of inputs must be named. Factorisation of the planar cubic amplitude holds at every kinematic point and, among weighted sums over cubic trees, at exactly one point of the family | D4 and Proposition 1 |
| P32 | 205 | VC-02: "… while keeping multi-parameter couplings intact" | the clause has no stated meaning | dropped; D5 and §4 say what is invariant and what is not |
| P33 | 209 | VC-04 | a rule of method, not a check a computation can decide | stated as a rule in §6, with the one fact that can be counted |
| P34 | 213–251 | "PIRM V13.1 JSON Manifest Entry" | the block breaks off: no closing brackets, a key with spaces, a list without commas | not carried, by the author's ruling on the earlier paper's manifest appendix; every field is in the paper another way (table below) |
| P35 | 113, 161, 163, 195 | G for Newton's constant, for the second layout's tiers, for the geometry closure and for a graph; "ℂG"; "lPl2" | four meanings of one letter | the paper writes G_N for the constant where the others are in play, G(X) for the closure, and names the chain by its sites |

### A.6 The reference list

Eight entries (lines 261–287). Each was resolved at its record.

| # | as printed | found | disposition |
|---|---|---|---|
| 1 | Arkani-Hamed and Trnka, The Amplituhedron, JHEP 1410, 030, arXiv:1312.2007 | correct | kept |
| 2 | Arkani-Hamed, Benincasa and Postnikov, arXiv:1709.02813 | correct; a preprint | kept |
| 3 | Arkani-Hamed, Bai and Lam, JHEP 1711, 039, arXiv:1703.04541 | correct | kept |
| 4 | Arkani-Hamed, Bai, He and Yan, JHEP 1805, 096, arXiv:1711.09102 | correct | kept |
| 5 | Lam (2024), Moduli Spaces in Positive Geometry (lecture notes) | no identifier. It is arXiv:2405.17332, published in Le Matematiche 80 (2025) 17–101 | completed |
| 6 | "Łukowski, Parisi and Williams (2020–2023). Works on …" | a description, not a reference | replaced by the two papers it describes: arXiv:2002.06164 and arXiv:2104.08254 (the second with Sherman-Bennett) |
| 7 | Lach (2026a), Version 13.1 | the unpublished manuscript | the published second edition, cited as Lach (2026b) |
| 8 | Lach (2026b), The Hierarchy Law | correct | kept, cited as Lach (2026a) |

The paper's two labels are the reverse of the manuscript's: the law is the earlier paper and is
Lach (2026a), the constants paper Lach (2026b).

**Named and not cited.** The manuscript names the positive Grassmannian and its positroid cells,
the tropical positive Grassmannian, accordiohedra, cyclohedra and Stokes polytopes, dihedral
coordinates, and the scattering equations, and cites nothing for any of them. The repaired list
has a source for each, every one resolved at its INSPIRE, arXiv or Crossref record and its text
read where the paper says something specific about it.

### A.7 The anchors, remapped

| the manuscript's anchor | where it is in the published papers |
|---|---|
| Sections A.4–A.5 and B.4–B.5: telescoping product, ledger excess | constants paper §2 (Theorem 1) and §8.1 (the closures) |
| Section B.2: the basis change | constants paper §3 (Theorem 2, Corollary 2) |
| Section D.3: c = (Gℏ/ℓ²)^(1/3) under the law | constants paper §8.2 |
| Part C: tiers, Yukawa inputs, one-loop running | constants paper §1 (Table 1), §4, §6 |
| Sections D.3–D.4, Quests 1–4 | constants paper §7.1, §7.4, §7.6 |
| G1.1, G2.10, G4.2–G4.6 | slots 1.4, 2.10, and 4.2, 4.4, 4.6 |
| Clauses B, D, E, F.2, G, H, §8d | the law, same labels: the clauses, and its third supplementary section for the general family |
| §8c | the law's second supplementary section, which does not say what is attributed to it (P15) |

### A.8 The manifest, field by field

| field | where its content is in the paper |
|---|---|
| framework name, acronym, role | §0, which gives the first name and its acronym; the title until the decision of Part C |
| reference works | the reference list |
| the three guardrails | §0, as what is and is not claimed |
| the four checks | D4 to D7, and §3 to §6 |
| the eight windows with their emphasis | Table 1 |
| cardinality 26, ledger excess 0 | §7 |
| basis inversion | §4 |
| horizon vacuum scale, "IR mass floor" | §6, with the published values |
| seven containments | §1 and §5 |
| the three-cell witness | §5 |

### A.9 What the tests returned that the manuscript does not have

The manuscript proposes pairings and tests none. Each test below was run because a row of the lookup
table, or one of the four checks, called for it; none of the results is in the nine pages.

| | result | where | bears on |
|---|---|---|---|
| R1 | the telescoping identity of the constants index and the sum of the canonical forms of consecutive intervals around a circle are one identity, under v = x − c | Theorem 1 | W1 with the constants index: the one pairing graded an identity |
| R2 | among the weighted sums over the triangulations of a polygon, factorisation on every diagonal holds at exactly one point | Proposition 1 | VC-01: bookkeeping is relative to a family, and the family must be named |
| R3 | the form of an interval is invariant under every Möbius map; the change of unit basis has determinant −3/2 | Propositions 2, 3 | VC-02, and W4 with the unit bases: an analogy, not an identity |
| R4 | the faces of the associahedron are the statistics closure of its vertices for n ≥ 5 and not for n = 4; the information closure of the same vertices needs k = 3 at five points and k = 4 at six | Proposition 4, Table 2, §5.3 | W2 and W4 with Clause D: the caution is true of the join-closure and is not about the polytope's faces |
| R5 | the faces of the cyclic polytope on six points are decided by triples and not by pairs; the two non-face triples are the cuts of its two triangulations | §5.5 | W6 with Clause D: the one window where the caution has an instance |
| R6 | the law's geometry closure equals the convex hull within the box for every subset of the 3 × 3 grid, and not in three coordinates | §5.2 | W1 with Clause D (P17) |
| R7 | which cell a permutation labels depends on a listing; for S it is 9 in the published listing and 5 to 19 over all listings | Proposition 5 | W3 with the permutation (P24) |
| R8 | positivity of the maximal minors survives 12 of the 720 orders of six columns, the rotations and reflections | §7.2 | W3 with the law's statistics closure |
| R9 | none of the theories behind the eight windows contains any of the 26 constants | Table 3 | VC-04, and every pairing graded "none" or "word" |
| R10 | the sixteen grades: 1 identity, 3 instances, 3 analogies, 3 shared words, 6 with no relation | Tables 4, 5 | the lookup table as a whole |

Three sets of closures were computed while the tests were designed and are not printed, because the
paper states nothing that rests on them. In the order order, algebra, geometry, information,
statistics: the witness X₃ has 5, 5, 4, 4, 4 cells; the alternating tetrahedron 8, 8, 8, 5, 8; the nine
facets of the cyclic polytope, as sets of four of six vertices, 64, 64, 16, 16, 16.

---

## Part B — the repaired paper

### B.0 Every printed number against the check

Every number of two or more digits printed in `PAPER.md` was looked for, mechanically, in the output
of `check.py --selftest --values` and in the check's source. Sixteen strings were not found, and none
is a miss: fourteen are subsection numbers (3.1 to 7.3); "1.00" is the refuted rounded Λℓ² that §9
names among the negative controls, and the control is in the check under that value; "3.31" is the
de Sitter entropy, which the check prints as 3.31e+122.

Pinned whole: Table 2's ten counts (two rows of five closures) and the cylinders 32, 16 and 512, 265,
150; the counts of triangulations, quadrangulations, symmetric triangulations and terms of the
recursion; the faces 1, 6, 15, 18, 9 of the cyclic polytope; the closures 34, 34, 28, 34, 26 of the
26 addresses; the anti-exceedances 9, 15 and the range 5 to 19; the column orders 12 of 720, 2 of 120
and 10 with signs; Table 7's counts, which are the check's own (14 + 47 + 13 + 2 + 2 + 3 = 81; 31
controls). The output is byte-identical under Python 3.11, 3.12 and 3.13.

Numbers the paper prints that are **cited and compared, not derived**: the four counts of cells of
the non-negative Grassmannian (33, 131, 473, 883), which are the polynomials of the source's table at
q = 1 and which the check's own count of decorated permutations reproduces; the slots of the published
index that hold Λℓ², the leptonic phase and the neutrino masses. The formula n² − n for the facets of
the cyclohedron is the source's, and the check's count of orbits of diagonals reproduces it for
polygons of 4 to 10 sides. The three cosmological figures of §6 are the constants paper's, recomputed
from the cosmology it cites (MEASURED).

### B.1 First reader: a mathematician

Brief: every definition used as stated, every proof followed line by line, every "exactly" and
"every" held against what the check quantifies over.

| | finding | disposition |
|---|---|---|
| M1 | Theorem 1 was stated for m ≥ 2, and the check runs it on cycles of length 1 (the fixed slots of S), where it reads (x − c₀)/(x − c₀) = 1 | the theorem says m ≥ 1 |
| M2 | "the geometry closure is the set of grid points of the convex hull": the check compares the two within the box of observed alphabets, and outside that box the sentence says nothing | "the cells of Box(X) that lie in the convex hull", in the abstract, §5.2, Table 5 and Table 6 |
| M3 | §5.3 said the caution "has no instance" in W2. Computed: the information closure of the triangulations is not 2-determined. It has 16 cells at n = 5, with 2-cylinder 32 and least k = 3; 150 at n = 6, with cylinders 512 and 265 and least k = 4 | the paragraph is rewritten: the caution is true of the object it names, and that object is not the set of faces. Two obligations and one negative control added; abstract, §0, Table 5 and the ledger follow |
| M4 | §5.5 called the six cuts "the loci where the denominators of the six brackets vanish", which is true of all fifteen four-subsets | computed and restated: nine are facets, each once on each side; six are cuts, the three containing {1, 3, 5} and the three containing {2, 4, 6}. One obligation added |
| M5 | §7.2 said that cyclic symmetry "is all the symmetry that positivity has". False: reversal of the columns multiplies every maximal minor by one sign. Computed: 12 of the 720 orders of six columns keep the minors of one sign, the rotations and the reflections; for a 2 × 5 matrix 2 of 120, and 10 when signs on the columns are allowed | the sentence is removed and the computed statement stands in its place. Three obligations and one negative control added. Which cell the reflection carries a given cell to is not stated, because it was not checked at a source |
| M6 | the ledger gave "k = 3" for the witness in three coordinates. D6 asks k < d, so 3 is not a cylinder there | the entry says "not 2-determined" |
| M7 | "pairs suffice for the tropical fan": the relations involve four leaves, which is pairs of pairs and not pairs of coordinates | "four leaves" |
| M8 | "closed in one language of the five, statistics": every set in two coordinates is its own 2-cylinder, so this says nothing about the index | the clause "as every set in two coordinates is" is added |
| M9 | the proofs, re-derived by hand: the identity of Proposition 2; both determinants of Proposition 3; the two-site numerator; the sign pattern of the alternating sum against the printed identity; the construction of Proposition 5 at both ends of its range; the four-point scattering equation in the gauge (0, σ, 1, ∞) | no finding |

### B.2 Second reader: a physicist

Brief: every statement about a theory or a source held against the source's own words; every word
that carries more than the computation behind it.

| | finding | disposition |
|---|---|---|
| F1 | D8 called the 26 parameters those of "the Standard Model with a cosmological constant"; the count needs massive neutrinos | "with massive neutrinos and a cosmological constant" |
| F2 | §6 said no theory behind a window "has a cosmological constant" without qualification, and W7 is a model in an expanding background | the sentence now says how the background enters W7's model, through the time dependence of the couplings, and that the canonical form is a function of the energies alone |
| F3 | W7: "pieces" of the wavefunction, and which representation has spurious poles, were stated loosely | reworded from the source's abstract: old-fashioned perturbation theory is a triangulation of the dual polytope with no spurious poles; the time-integral representation is a triangulation of the polytope whose spurious poles cancel. The counts 9 terms in 24 ordered integrals and 27 in 192 against 5 are the check's |
| F4 | "Stokes polytopes, introduced by Baryshnikov": the paper was not read; what was read is the report of it | "were found, according to Banerjee, Laddha and Raman (2019), by Baryshnikov" |
| F5 | §6 said the law's supplementary sections "adjudicate" among operators; held against the law's section headings, they settle which operators count as languages and prefer no value | reworded |
| F6 | Table 3, row by row against each source's abstract | no further finding |

### B.3 Third reader: a referee

Brief: does the abstract promise what the paper delivers; does every table agree with the text; is
every claim of scope stated where it is made.

| | finding | disposition |
|---|---|---|
| G1 | the associahedron was "in four rows" in §2's heading and in three in its text | three rows, "and its relatives in a fourth"; the caption of Figure 1 follows |
| G2 | after Table 6: "in every window where a physical statement is made" overstated a count of four | "in four of them, W2 to W5" |
| G3 | the ledger's entries for W1, first and second checks, and for W6, first check, named the object and not the family or the chart | each names it |
| G4 | the grade totals in §7 and the abstract were re-added from Tables 4 and 5: 1, 3, 3, 3, 6 | agree |
| G5 | "the kinematic pentagon of §2" was used in §3.2 before §2 had named it | §3.2 introduces it |
| G6 | the abstract called the cyclic polytope "the simplest" case of the amplituhedron | "smallest identity of the amplituhedron" |
| G7 | each figure against its caption, and each caption against the text: the line styles of Figure 1; the five points and the mesh constants of Figure 2; the counts of Figure 3, which the figure script asserts before it draws | Figure 1's caption was rewritten to name all four line styles; otherwise agree |
| G8 | every reference is cited in the body, and every citation has an entry | 21 of 21 |

### B.4 The render

The PDF was rendered three times and every page read as an image each time. Defects found and
repaired:

1. A product written with an underscore subscript and a braced one in the same line was taken by the
   converter as emphasis, the braces printed literally. Subscripts are now Unicode wherever a glyph
   exists (cₜ, cₘ₋₁, Tₙ, 2ᵈ⁻¹), and where none exists the letter follows an underscore with no braces
   (G_N, X_d, w_T), as in the papers beside this one.
2. Tables set with equal columns gave the one-word first column a fifth of the width. The separator
   rows are now proportional. The first column keeps at least two dashes, which the site's renderer
   needs to recognise a table.
3. Three figure defects before the first full render: a label over the dashed line of Figure 1 and a
   label clipped by a box; arc labels over the circle of Figure 2; blank space in Figure 3.

The render is 22 pages; it was 24 before repairs 1 and 2. One cosmetic point is left: the title line of
Table 6 stands at the foot of a page and the table begins on the next. The letter subscripts come from
a fallback font and are slightly heavier than the text.

### B.5 What the check does not cover

- **The proofs.** Theorem 1 and Propositions 1 to 5 are proved in the text. The check verifies exact
  instances of each and proves nothing about arbitrary n: Theorem 1 for m = 1 to 8 on 200 sets of
  points and on the seven cycles of S; Proposition 1 at n = 5, 6 and 7; Proposition 2 on 192
  instances; Proposition 3 exactly, being one determinant; Proposition 4 for n = 5 to 9 by
  enumeration of all pairs of diagonals, with n = 4 as the sharp bound; Proposition 5 for S, both ends
  of its range attained by a listing the check constructs.
- **The cited theorems.** That a triangulation's forms sum to the form of the whole; that the three
  associahedra are one; that decorated permutations label the cells; that the three-term relations
  suffice. Each is CITED and the check touches instances only.
- **The sampled identities.** Thirteen obligations are SAMPLED: identities of rational functions at
  seeded random rational points. A sample can refute and cannot prove.
- **Table 3.** What each theory contains is a reading of its source's abstract or introduction; no
  computation stands behind a statement that a paper does not mention a mass.
- **The grades.** A grade is a judgement on a computed ground. The check fixes the ground and not the
  grade.
- **Everything beyond the smallest members.** Each window is tested on its smallest non-trivial case:
  five and six points, six vertices, chains of up to four sites (six for the count of terms), trees
  of up to seven leaves. No statement is made about larger ones except where a proposition is proved.

---

## Part C — the author's decisions

### C.1 The release (4 December 2026)

Asked once the paper was seated, the author approved the release. The render of that day,
`THE-POSITIVITY-INVARIANT-RELATIONAL-MANIFOLD.pdf` (22 pages, 424,179 bytes, md5
`a04f25289e1352b5a132e19a2eb653f3`), was uploaded to the Prints & Proofs folder through the Drive
connector from the repository's copy (Drive id `16rsWnQcNzOSoanUV1I3XPfAngw0Kbsip`), not read back,
and adopted in the mirror (`ok-adopted`).

### C.2 The title (5 December 2026)

Finding P29 left the title to the author. Asked whether to merge, he asked for suggestions instead.
Five were put to him, each with its reason:

| | title | what it does |
|---|---|---|
| 1 | A Structural Index and Consistency Ledger of Positive Geometries: Eight Families, Four Checks, Sixteen Graded Pairings | the manuscript's own subtitle promoted, with the paper's three counts |
| 2 | The Positivity Index and Relational Matrix (PIRM): A Structural Index and Consistency Ledger Across Eight Families of Positive Geometry | keeps the acronym and changes what it stands for |
| 3 | One Identity Among Sixteen: An Index of Positive Geometries Against the Constants Index and the Hierarchy Law | leads with the finding |
| 4 | The Positivity-Invariant Relational Manifold (PIRM): An Index and Consistency Ledger of Eight Positive Geometries | the name kept, the subtitle trimmed |
| 5 | the manuscript's title, unchanged | |

**He chose the first.** The reasons given for a change were P29 and P30, and a third: the subtitle
listed "Dual-Basis Bookkeeping" and "Multi-Language Closures" as things the index ranges across,
and they are the two earlier papers the windows are set beside.

What changed in `PAPER.md`, and nothing else did:

| site | before | after |
|---|---|---|
| the title line | the manuscript's title | the chosen title |
| §0, fourth paragraph | "The title is kept as the index was named, and its words mean the following here": six glosses | what each word of the new title names (Table 1, Table 6, the windows, D4 to D7, Tables 4 and 5), then one sentence giving the first name and its acronym and what each of its words describes |
| §9, Edition | "the manuscript of the same title" | the manuscript named, and the present title said to be the author's |

**Reader pass over the changed text.** Each statement of the new paragraph was held against the
paper: the index is Table 1 and the ledger Table 6; D4 to D7 are the four checks in order; Tables 4
and 5 hold eight pairings each, sixteen in all, every one graded under D9; the three glosses of the
first name are the earlier paragraph's, unchanged in substance. A first draft of the paragraph
ended "no invariance under a group is claimed". That is false, since Proposition 2 is an invariance
under the Möbius group, and the clause was removed before the render. The three counts of the title
are the abstract's.

**What did not change.** `check.py` (81 obligations, 31 negative controls, 0 failed), the figures
and their record, the date and byline, the directory name and the paper's address on the site.
The lint returns 0 hits.

**The render and the second release.** The new render is 22 pages, 421,480 bytes, md5
`cc3e886286183e5ae2c74a65486525e7`. The page breaks are those of B.4, with the title line of Table 6
still at the foot of page 17; the running head carries the new title. The file is named for the
title, `../pdf/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf`, so that the two releases cannot be
confused. It was uploaded to the Prints & Proofs folder the same way (Drive id
`1JPjK6YTBO_g0GW9irDrtuA5yc2Pf-I3e`), not read back, and adopted (`ok-adopted`). The first release is
superseded; the author said he would remove it from the Drive folder himself. The mirror keeps its
row and its copy until a sync pass prunes them, since the manifest is written only by the sync tool.

