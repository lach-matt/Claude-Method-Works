# SOURCES.md — provenance map for constants26 (not published)

Paper: `PAPER.md`, "Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants:
Dual-Basis Closure, RG Evolution, and UV Consistency Bounds". Prepared 2026-12-04 from the author's
manuscript of the same title, version 13.1, by adversarial verification, repair and reformatting into
the house paper format (`papers/method/PAPER-SPEC.md`). `AUDIT.md` records what was found; this file
records where each part of the paper comes from, what was changed, and what is left to the author.

Every number in the paper is produced by `check.py` or is CITED. `check.py` is stdlib-only and imports
the hierarchy-law instrument `research/warp-drive/hlaw.py` **by path**; it re-implements none of the
five closures.

Section and table numbers in this file are those of the present edition, the one after the author's
second round of decisions on 4 December 2026 (`AUDIT.md` Part D; its D.5 maps the earlier numbers).

## The manuscript

| | |
|---|---|
| title | Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants: Dual-Basis Closure, RG Evolution, and UV Consistency Bounds |
| version | 13.1 |
| where | the author's Google Drive, the "Baez Hierarchy" folder of the research tree's folder |
| PDF | Drive id `1CehPgQ5HUSH6sjcU0TJq5jSvAk_qEz1K`, 759,558 bytes, modified 2026-12-03T18:56:41.898Z |
| Google Doc | Drive id `1ehC86WeGaTAyVLzMFdFTfEIia-roJkKKKlZNOWT0VJc` |
| read by | the Drive connector, by id, on 2026-12-04 |

Two files hold what was read, unedited, as the source witness:

| file | what | lines | bytes | md5 |
|---|---|---|---|---|
| `source/V13.1-doc-as-read.md` | the Google Doc as the connector returned it (Markdown, mathematics as escaped TeX) | 1,036 | 134,614 | `bbaf57ea4f50042a4ae82b7672a5f350` |
| `source/V13.1-pdf-as-read.txt` | the PDF's text as the connector returned it | 1,585 | 109,637 | `6380fc62533a049b97940e7ce07701c9` |

These are texts as read, not byte copies of the Drive files, so they are **not mirror content**:
`drive/` was not written and `drive/MANIFEST.tsv` has no row for either. All line numbers below and in
`AUDIT.md` are lines of `source/V13.1-doc-as-read.md`.

An earlier version of the manuscript under a different title ("Structural Hierarchy and Index Closure
of the 26 Dimensionless Fundamental Constants: A Dual-Basis Framework") sits in the same folder. It was
read first by mistake and set aside on the author's correction; nothing in the paper is drawn from it.

## Where each section draws from

| paper section | manuscript (V13.1, line numbers) | outside sources |
|---|---|---|
| title | line 1, kept as the author wrote it | |
| thesis, abstract, §0 | abstract (5–15); the syntheses A.8 (195–201), B.8 (456–462), C.4 (662–668), D.6 (830–843), read for what they claim | |
| §1 D1 (the twenty-six) | A.1 (19–48) | Baez 2011, read at source: the list, the count, "22 describe the Higgs boson or its interactions", masses "divided by the Planck mass", θ not counted. The grouping into four tiers of 4, 10, 6, 6 is the manuscript's, not Baez's |
| §1 D2, Table 1 (the index, the reference values) | A.6 (128–162), B.6 (378–412) for the layout and conventions; **no value is taken from them** | every value from the sources of "The inputs" below |
| §1 D3, §2 (the permutation) | A.2 (50–65), A.3 (77–99), B.2 (244–264), B.3 (321–343) | |
| §1 D4, Theorem 1, Corollary 1 (telescoping) | A.3's cycle-product theorem; A.7.3 (174–187); B.7.3 (424–437); C.2 (542–550), where the manuscript itself says the products hold for any positive array | |
| §1 D5, §3 (the two unit bases) | B.1 (205–242), B.2.1 (266–275), D.2 (694–768) | CODATA 2022 for the numerical check |
| §1 D6, D7, §8.1 (the five closures) | Part D (670–843) for the intention; **the statement of the law is not taken from Part D** (AUDIT M36–M40) | *The Hierarchy Law of Mathematical Languages* (`research/warp-drive/paper/THE-HIERARCHY-LAW.md`) and its instrument (`research/warp-drive/hlaw.py`) |
| §4 (the reference values) | A.6, B.6, C.1 (466–482) | "The inputs" below |
| §5.1 (the pairing) | A.7.1 (166–168), B.7.1 (416–418) | Huang and Zhou 2021 for the common-scale masses |
| §5.2 (the steps against a control) | A.5 item 1 (121), C.2 Bridge 2 (549) | |
| §6 (one-loop running) | A.7.2 (170–172), B.7.2 (420–422), C.1.1 (484–490) | one-loop coefficients, Machacek and Vaughn 1983; couplings at four scales, Huang and Zhou 2021 |
| §7.1 (horizon, entropy) | C.1.2 (492–540), C.3.1 (570–592) | Gibbons and Hawking 1977; Planck 2018 |
| §7.2 (Festina Lente) | C.1.2, lines 518–535 | Montero, Van Riet and Venken 2020; Montero, Vafa, Van Riet and Venken 2021, both read for the form of the bound |
| §7.3 (magnetic cutoff) | C.1.2, line 518 onward | Arkani-Hamed, Motl, Nicolis and Vafa 2007 |
| §7.4, Table 7 (the meV scale, neutrino sums) | C.3.2 (594–616), C.3.3 (618–634) | Review 2026 for the splittings; Planck 2018 and DESI 2025 for the two bounds on the sum |
| §7.5 (CP invariants) | C.3.4 (636–660) | Jarlskog 1985; Review 2026 |
| §9.1 (the readout model as stated) | B.2.2 (277–320), B.5 item 7 (372–376) | Touboul et al. 2022; Delva et al. 2018; Uzan 2011 |
| §9.2, §9.3 (the completion and its confrontation with measurement) | **not in the manuscript**; written at the author's instruction of 4 December 2026 (AUDIT C.4) | Damour and Esposito-Farèse 1992; Margolus and Levitin 1998; Khoury and Weltman 2004; Lee et al. 2020; Kapner et al. 2007; Adelberger, Heckel and Nelson 2003; Merkowitz 2010; Bertotti, Iess and Tortora 2003 |
| §9.3, the limit at 88.1 μm | **not in the manuscript**; read on the author's decision of 4 December 2026 (AUDIT D.1) | Lee et al. 2020, the lower panel of their Figure 5, read with `source/readcurve.py` |
| §10 (what a derivation would be) | the open questions A.7.4 (189–193), B.7.5 (450–454) | |
| §12 (verification record) | — | the check's own output |
| §3, Table 3 and the two closing paragraphs (the speed of light in both bases; how many constants a system of units needs; 19 against 26) | D.2 (694–768), the six identities ID-1 to ID-6, rewritten as exponent identities; the unit-system references of the survey (447, 596) | Duff 2015; Matsas et al. 2007; Sheykin and Manida 2020; Muntz 2026; Neslušan 2012; CODATA 2022 |
| §5.3 (three bridges from a step to time) | C.2, the three bridges (542–550) | the running of §6 |
| §7.6, Table 8 (the four steps as a chain) | C.3, the four quests (552–660), restored as a chain with each link named for what it is (AUDIT D.2) | the inputs of §7.1 to §7.5; nothing new is cited |
| §7.7 (programmes that address the first tier) | the survey paragraphs of Part C (481–482, 500–523, 572) | Litim 2011; Christiansen and Eichhorn 2017; Eichhorn and Held 2018; Montero, Vafa and Valenzuela 2023; Vafa 2026; Ellis et al. 2011; Bousso 2000; Barrow and Shaw 2011; Page 2011; Shaposhnikov and Zenhäusern 2009; Buttazzo et al. 2013; Planck 2018 for the curvature; Lee et al. 2020 for the 30 μm |
| §8.2, Table 10 (the law clause by clause) | Part D, D.1 to D.5 (670–828), applied to the 26 addresses in place of the unit relation (AUDIT D.2) | *The Hierarchy Law of Mathematical Languages*, each clause as that paper states it, and its instrument |
| §9.4 (where the hypothesis sits) | the survey paragraphs of Part B (445–446, 448) | Khosla and Altamirano 2017; Pikovski et al. 2017; Saldanha and Yokomizo 2026; Bassi, Großardt and Ulbricht 2017; Altamirano et al. 2017 |
| §11, Tables 12 and 13 (the index as a ledger) | the manifest appendix (874–1030) and the unit tests of A.4 and B.4 (109–113, 353–358), **given as a ledger and eleven tests; the appendix itself is not carried and is not named** (AUDIT D.3); the worked cycles of A.7.3 and B.7.3; the Yukawa form of the masses, C.1 | Huang and Zhou 2021 for the masses at one scale |
| §12, the Edition paragraph | the byline (3) | |
| References | **none of the manuscript's 22 is used as printed** (AUDIT A.3); 21 of them are now represented, each under its right identifier or its right authors (AUDIT D.4) | each of the 45 verified at its record (16 at the first seating, 8 added with §9.2 and §9.3, 21 with the restored sections) |

## The inputs

The manuscript names no edition or paper for any number. The paper's inputs were each read at the
source named, and are the `DATA` table of `check.py`.

| input | source | where the manuscript's differs (line) |
|---|---|---|
| c, G, ħ, the Planck length, time and mass, α⁻¹(0), G_F | CODATA 2022 (Mohr, Newell, Taylor, Tiesinga 2025) | — |
| g′, g, g_s at 91.1876 GeV (0.357254, 0.65100, 1.2104) and at 10⁵, 10⁸, 10¹² GeV | Huang and Zhou 2021, the full Standard Model in the MS-bar scheme | g₁ and g₂ agree to four figures (137–138); g₃ printed 1.212 beside α₃ = 0.1180 (139, 172) |
| running masses of the nine charged fermions at 91.1876 GeV | Huang and Zhou 2021 | u, d, s printed 1.13, 2.47, 49.1 MeV (168) against 1.23, 2.67, 53.16 |
| quark masses, τ mass, Higgs mass, α_s, sin²θ_W, CKM fit, Jarlskog invariant, neutrino mixing and splittings | Review of Particle Physics 2026 | m_s 93.5 MeV (154) against 92.9; m_t 172.5–172.7 GeV (155) against 172.60; sin θ₁₃ 0.00370 (145) against 0.003763; δ 1.14 (146) against 1.154; Δm²₂₁ 7.5 × 10⁻⁵ eV² (160) against 7.60 × 10⁻⁵ |
| e and μ masses | CODATA 2022 | — |
| H₀ = 67.36 km s⁻¹ Mpc⁻¹, Ω_Λ = 0.6847 | Planck 2018, base ΛCDM, TT,TE,EE+lowE+lensing | Λℓ² taken as 1.0 × 10⁻¹²² (180, 527, 558) against 2.85 × 10⁻¹²² |
| Earth's GM and radius, standard gravity, air densities at sea level and 400 km, the densities of water, lead and nuclear matter | standard reference values, used for orders of magnitude only | potential difference taken as g h/c² (317) |
| the Eötvös parameter; the redshift coefficient (0.19 ± 2.48) × 10⁻⁵ | Touboul et al. 2022; Delva et al. 2018 | not cited in the manuscript |
| upper bounds on the sum of neutrino masses, 120 meV and 64 meV | Planck 2018; DESI 2025 | "0.07–0.12 eV" (158), unsourced |
| ranges above which a Yukawa term of gravitational strength is excluded, 38.6 μm and 56 μm; the 85 μm and 3.8 keV cm⁻³ those papers quote | Lee et al. 2020; Kapner et al. 2007 | not in the manuscript |
| anomalous lunar precession below 1.6 × 10⁻¹¹; the Moon's orbit, 3.844 × 10⁸ m | Merkowitz 2010, with the formula of Adelberger, Heckel and Nelson 2003 | not in the manuscript |
| γ − 1 = (2.1 ± 2.3) × 10⁻⁵ | Bertotti, Iess and Tortora 2003 | not in the manuscript |
| the uncertainties of H₀ and Ω_Λ, 0.54 and 0.0073 | Planck 2018 | not in the manuscript |
| the 95 percent upper limit on the strength of a Yukawa term between 31 and 125 μm, as 40 vertices, and the 2007 limit between 50 and 97 μm, as 23 | Lee et al. 2020, Figure 5, lower panel, **read from the figure's vector paths** by `source/readcurve.py` (arXiv:2002.11761v1, page 4; file md5 `ae249dcc6ea6fcc355e8851ed107b61d`) | not in the manuscript |
| the largest radius of a toroidal extra dimension, 30 μm | Lee et al. 2020 | not in the manuscript |
| spatial curvature 0.0007 ± 0.0019 | Planck 2018 with baryon acoustic oscillations, equation (47b) | not in the manuscript |
| a predicted curvature of −0.0055 | Barrow and Shaw 2011 | the paper is cited there under another paper's identifier |
| a top pole mass of 171 GeV; the edge −3.3 of the viable range; the gravitational term of the gauge beta functions | Eichhorn and Held 2018, read in the text of arXiv:1707.01107v3 | cited there under another paper's identifier |
| a species scale of 10⁹ to 10¹⁰ GeV and a length of a micrometre | Montero, Vafa and Valenzuela 2023, abstract | cited as printed |
| the 64th power of the fine-structure constant; agreement of logarithms within 17 percent | Page 2011, abstract | the paper's identifier is printed there under another paper's name |
| the Standard Model's 19 dimensionless parameters | Duff 2015 | cited there under another paper's identifier |

The neutrino masses in slots 4.2, 4.4 and 4.6 are **a benchmark and not a measurement**, in the
manuscript and in the paper alike. The manuscript's is normal ordering with a lightest mass of 10 meV.
**The paper's is 1 meV, by the author's decision of 4 December 2026**; the manuscript's value stays a
case of Table 7 and of §5.1. The paper says so in D1 and §4 and varies it in §5 and §7.

## What the paper has that the manuscript does not

- **Proposition 2** as a proof: the gravity-first relabelling is S restricted to tier 1, so it commutes
  with S and the two layouts carry one permutation.
- **Proposition 3**: the number of permutations sharing the cycle type of S,
  7,293,320,694,563,904,000,000.
- **Proposition 4**: the one relation among c, G, ħ and ℓ has four nonzero coefficients and
  distinguishes no three of them.
- **The variance decomposition of §5.1**: of 20.43, the gap between charged-lepton and neutrino ratios
  carries 20.14; the weak-isospin pairing; five neutrino cases and two scales.
- **Table 5 and the two-step remark**: the 26 steps slot by slot, and that two of them carry 243 of
  331 decades. The exact mean of the control, (24/26)(35/3).
- **Table 6**: the one-loop couplings against published three-loop values at three scales.
- **Table 7**: neutrino sums at several lightest masses against two published bounds.
- **§8.1 in its entirety as measurement**: the five closure sizes on the index (34, 34, 28, 34, 26), the
  demanded cells, the six free containments that happen to hold, the four closed blocks, and
  **Proposition 6**, the order excess as Σₜ (longest row so far − this row), with its values over the
  24 orders of the tiers.
- **Proposition 7 and Corollaries 3 and 4**: the readout model is the geodesic motion of the metric
  Φ²g; its weak-field limit; and that it turns the fourteen mass entries into fields. The bound
  ∣λ_Γ κ∣ < 1.73 × 10⁸⁶ ε, and the dependence of the prediction on which density is meant.
- **§9.2 and §9.3, the readout hypothesis completed** (AUDIT C.4): a field equation for Φ, which makes
  the model a scalar–tensor theory with a Yukawa field of strength α² and range λ; **Proposition 8**, the
  averaging scale is the range and λ_Γκ = −4πα²(λ/ℓ)²; **Proposition 9**, with the coherent rate at the
  Margolus–Levitin bound χ is constant in matter and κ cannot exceed 2/π; **Corollary 5**, the
  crossover is the density at which the range changes; **Table 11**, published bounds by range; and the
  one version with a fixed range, 88.1 ± 0.6 μm, refuted at gravitational strength, and surviving
  only below a strength of 0.099, read from the published exclusion curve.
- **§10**: a statement of what a derivation of a value would have to be.
- **In the restored sections** (AUDIT D.2), beside what the manuscript had: Table 3, the speed of
  light at six places in both bases, and the count 19 − 1 + 3 + 4 + 1 = 26; the three bridges followed
  to their end, with the scales at which running would have to arrive (a factor 290 above the Planck
  mass; 18 decades below the weak scale; a logarithm of 1.4 × 10²⁴⁴); the chain's four links named, with
  the sums 61.5 and 65.5 meV on either side of the 64 meV bound; five published programmes set against
  the paper's own numbers; the closures under the three reversals, over the 24 orders of the tiers and
  under one added cell; and the ledger's counts, worked cycles and scale caution.
- **The check, its 57 negative controls, the three figures, and a reference list with sources for the
  numbers.**

## What could not be reproduced

`AUDIT.md` Part A gives every case with its line, the printed value and the measured one. The ones a
reader comparing the two documents will meet first:

| quantity | manuscript | paper |
|---|---|---|
| Λℓ² | 1.0 × 10⁻¹²² | 2.85 × 10⁻¹²² |
| de Sitter entropy | 9.42 × 10¹²² "bits/nats" | 3.31 × 10¹²² nats |
| horizon radius | 1.73 × 10⁶¹ ℓ | 1.03 × 10⁶¹ ℓ |
| "IR floor" (Λℓ²)^(1/4) m_Pl | 3.861 meV | 5.01 meV; the vacuum energy scale ρ_Λ^(1/4) is 2.24 meV |
| log₁₀(m_ν₂ / m_s) | −10.03 | −9.85 at the manuscript's 10 meV; −10.02 at the paper's 1 meV (AUDIT C.3) |
| variance of the slot pairing | 19.27, 19.3rd percentile | 18.98, 18.8th percentile (135 of 720) at 10 meV; 20.43, 17.9th (129 of 720) at 1 meV |
| the same at a common scale | 22.72 | 18.87 at 10 meV; 20.31 at 1 meV |
| top Yukawa coupling | 0.995 | 0.991 |
| 1/α from the printed couplings | 127.9 | 128.1 |
| Festina Lente margin for the electron | 1.26 × 10³⁵ | 1.5 × 10³⁴ |
| inverted ordering, m₃ = 0 | 47.98, 48.76 meV | 49.44, 50.20 meV |
| mean step and control | 12.69; 10.75 ± 1.68 | 12.65 at 10 meV, 12.74 at 1 meV; 10.76 ± 1.69 |
| potential difference, ground to 400 km | 4.36–4.37 × 10⁻¹¹ | 4.11 × 10⁻¹¹ |
| 2–3 projection of the witness closure | {00, 11} | {00, 01, 11} |
| join-closure of the witness family X_d | X_d plus one cell | 2^(d−1) cells |

Confirmed as printed: the cycle structure and order of S; the 6-cycles; g₁ = 0.4612 and g₂ = 0.6510;
the one-loop coefficients; the 1–2 crossing near 10¹³ GeV; v/m_Pl = 2.017 × 10⁻¹⁷ and
m_H/m_Pl = 1.025 × 10⁻¹⁷; m_e/m_Pl = 4.185 × 10⁻²³; the reading of the step control (inside the
control's distribution); and the manuscript's own conclusion that the cycle products and the pairing
are bookkeeping and not dynamics.

## Decided by the author, 4 December 2026

The first seating left eight items to the author. Five were answered on 4 December 2026, in the words
"1 - keep the title · 2 - yes, please do so after everything else is completed · 3 - 1 meV · 4 -
address this · 5 - agreed". `AUDIT.md` Part C records what each changed.

1. **The title: kept.** Exactly as written. §0 still says what each of its words refers to and that no
   value is derived. The two alternatives offered at the first seating are withdrawn.
2. **The release: yes, last.** The PDF of this edition, `research/warp-drive/paper/pdf/HIERARCHY-OF-THE-26-CONSTANTS.pdf`,
   is to be released to the Prints & Proofs folder after everything else, and the released copy seated
   in the mirror by `tools/drive_sync.py --adopt`. **Done the same day**: the file was uploaded to that
   folder through the Drive connector from the repository's copy, under a sha256 reference to it
   (Drive id `1JQiKoYHkjwUqIzAVs7vplXHAKQaoLzje`, 360,011 bytes, the local byte count), and adopted as
   `drive/The Method Prints & Proofs/HIERARCHY-OF-THE-26-CONSTANTS.pdf`, row `ok-adopted`, md5
   `3b2f3c8a12fb0312a751b97de57df5e3`, mirror 833 → 834. What is and is not witnessed: the upload was
   made from this file and Drive reports its byte count; the Drive copy was **not downloaded again**
   and Drive's own md5 was not compared, which is what `ok-adopted` says. The version 13.1 PDF in the
   research folder of Drive is untouched. **That release is of the 24-page edition and is superseded by
   the second release below**; its Drive file and its mirror row are kept.
3. **The neutrino benchmark: 1 meV.** Normal ordering, lightest mass 1 meV: the three masses are 1,
   8.77 and 50.22 meV, the sum 59.99 meV, under both cited bounds. Slots 4.2, 4.4 and 4.6 of Table 1,
   Tables 4, 5 and 7, Figures 1 and 2 and every figure that depends on them were recomputed and
   re-pinned (AUDIT C.3 lists each at both benchmarks). The manuscript's 10 meV is kept as a case.
4. **The readout hypothesis: addressed.** The four missing items are supplied in §9.2 as a completion,
   each step marked forced or chosen, and §9.3 sets the result against published measurements. **The
   completion is this paper's reading of "address this"; it is not in the manuscript.** Three choices
   were made that the author may wish to make differently: Einstein gravity with a quadratic potential
   for the field; the coherent rate at the Margolus–Levitin bound; and, only to obtain a number, the
   field's mass at the vacuum scale. What it found: the completed model is a scalar–tensor theory with
   a Yukawa field; the manuscript's benchmark κ_b = 1 breaks its own inequality under that reading of
   the coherent rate; and the version with the vacuum-scale range and gravitational strength is
   excluded by published torsion-balance results (AUDIT C.4).
5. **The card's wording: agreed.** Read as agreement with the card as built, which opens "the paper as
   seated" (`RESEARCH_PAPERS` in `tools/webindex.py`, key `lead`). If the author meant that he adopts
   the edition as his own wording, deleting that key restores "the paper as the author wrote it" at the
   next build.

**Two further questions were put to the author the same day, one at a time** (`AUDIT.md` Part D).

6. **The completion of §9: kept as written.** His answer to whether §9.2 and §9.3 should stay was
   "Keep as written (Recommended)", the option that also had the limit at the vacuum range read from
   the published exclusion curve. It was read: 0.099 at 88.1 μm, from the lower panel of Figure 5 of
   Lee et al. 2020 with `source/readcurve.py`, which reproduces the two ranges the papers print in
   words (38.6 and 56 μm) to 0.1 and 0.8 percent. It is a reading of a drawn curve and is marked so.
7. **What was not carried over: restored, the manifest appendix excepted.** His answer: "Restore all
   but the JSOM manifest appendix, which can be removed entirely along with any of its references in
   the body. Any information/data they represent, must be represented in another way in the paper".
   The chain is §7.6, the bridges §5.3, the survey the end of §3 with §7.7 and §9.4, the law clause by
   clause §8.2, the version history the Edition paragraph of §12. Each is restored in repaired form,
   with the findings of `AUDIT.md` Part A applied to it. The appendix is not carried and nothing names
   it; what it held is §11, Tables 12 and 13 (`AUDIT.md` D.3 maps every field). The reference list
   went from 24 entries to 45.
8. **The second release.** The restored edition is a new render: 35 pages, 423,454 bytes, md5
   `6633fc16144de1f00a02bad5698b8dd3`, at the same repository path. It was uploaded to the Prints &
   Proofs folder as a second file of the same title (Drive id `1sD9VUTU00sNvRp-2JrbI6OGJFiOGI87A`,
   modified 2026-12-04T20:28:27.004Z; the connector cannot replace a file's content) and adopted as
   `drive/The Method Prints & Proofs/HIERARCHY-OF-THE-26-CONSTANTS__1sD9VUTU00sNvRp-2JrbI6OGJFiOGI87A.pdf`,
   row `ok-adopted`, mirror 834 → 835. **Both files are in the Drive folder; the newer one is the
   paper.** As before, the Drive copy was not downloaded again and Drive's own md5 was not compared.

## Still left to the author

1. **Dirac neutrinos.** Baez's count of 26 gives the neutrinos mass "just like the quarks", through
   the Higgs, with a four-parameter lepton mixing matrix. Majorana masses would add two phases; the
   paper states the Dirac assumption in its first sentence and does not count them. §7.6 names the
   experiment that tests it.
2. **The date and the byline.** 4 December 2026; "Independent Researcher", as the manuscript has it.
3. **The readout completion's three choices** (item 4 above). The author has decided the completion
   stays; the choices inside it are still his to change.
4. **The older file in the Drive folder.** The 24-page first release is still beside the 35-page
   second. Nothing here removed it; whether it stays is the author's call.
5. **Settled here by the default the earlier decisions imply, and reversible** (`AUDIT.md` D.7): the
   ledger's column gives the term of the Lagrangian in place of the manifest's channel codes;
   manuscript reference 17 is not cited; the version history is a paragraph of §12 and not a line of
   the byline; no figure was added for the restored sections.
6. **Not obtained:** the experimenters' own tabulated limit at 88.1 μm, against which the reading of
   the curve could be checked.
