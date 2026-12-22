# Which record outside sources verify, and why they differ (item 619)

M, 619: "Before we change anything. T1 - Which record was verified by outside sources, if both were verified, why do
they differ? Remember that the cypher program is supposed to be a precision tool. We must make sure anything we
integrate into it must be verified."

Nothing in the theorem changed. 618's restatement was withdrawn from the files and is held as a patch, and T2's draft is
set aside. This note records what was re-verified on 2026-12-22, against the primary sources, for the three sets of
values T1 compared:

- **the paper's Table 1**, `paper/constants26/check.py` DATA;
- **the record's table**, `address26` A2;
- **the run's inputs**, the inputs of `qb_baez` and `ell_higgs`, from `p2_offset` V1-V2.

## The answer

Both records were verified at outside sources when they were made, and every value checked again today matches its
source. They differ because they come from different editions, measurements or determinations. Neither carries an error
of transcription.

### Masses (record's table and paper): agree

The same edition. The record's capture `captures/PDG-2026.tsv` names PDG's own files, and the files scikit-hep's
`particle` 1.0.1 ships from PyPI hash to the same md5:

| file | md5 |
|---|---|
| `mass_width_2026.txt` | `e96a23be061430adc72d5b2ea5a93764` |
| `particle2026.csv` | `b6f460a16e4cd93a5cc721f3aee1d6c2` |

The first file was "generated on 11-May-2026 by the Berkeley Particle Data Group from the Review of Particle Physics
database". It prints m_H 125.13 ± 0.11, m_t 172.60 ± 0.27, m_W 80.362 ± 0.008 GeV, and the paper's other masses.

### Higgs mass: the run against both records

| run | record's table, paper | why |
|---|---|---|
| 125.09 ± 0.24 | 125.13 ± 0.11 | the run's is a measurement, not a PDG average |

The run's value is ATLAS+CMS Run 1, arXiv:1503.07589: "m_H = 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV". The board
re-read it today. It is M's figure, and the input of the stability papers the run is calibrated on. PDG 2024 prints
125.20 ± 0.11 (`mass_width_2024.mcd` of `particle` 0.25.4, md5 `c98c429456c398279b8ce8fcdffcbdcf`).

### Top mass: the run against both records

| run | record's table, paper | why |
|---|---|---|
| 172.57 ± 0.29 | 172.60 ± 0.27 | PDG 2024 against PDG 2026; both files re-read |

### W mass: in the run only

| run | PDG 2024 | PDG 2026 |
|---|---|---|
| 80.384 | 80.369 ± 0.013 | 80.362 ± 0.008 |

m_W is not one of the 26, but it enters the run. The run's 80.384 is Buttazzo et al.'s 2013 input and matches neither
edition; it is 2.8 σ from 2026's value.

### α_s: two determinations, both verified

| world average | electroweak fit |
|---|---|
| 0.1180 ± 0.0009 | 0.1187 ± 0.0017 |

- **The world average** is in the run and the paper. PDG 2024 eq. (9.25) and PDG 2026 both print it.
- **The electroweak fit** is in the record's table. PDG 2024 section 10 prints it as "from the global fit". It is one
  subfield of the evidence that enters the world average, not a rival value.

### CKM: two editions, both verified

| entry | record's table, PDG 2024 eq. (12.28) | paper, PDG 2026 eq. (12.28) |
|---|---|---|
| sin θ₁₂ | 0.22501 | 0.22517 |
| sin θ₁₃ | 0.003732 | 0.003763 |
| sin θ₂₃ | 0.04183 | 0.04189 |
| δ | 1.147 | 1.154 |

Both were read from PDG's reviews today. Each shift is under 0.4 σ.

### PMNS: two determinations, both verified

| entry | record's table, NuFIT 6.0 with SK-atm and IC24 | paper, PDG 2026 summary table |
|---|---|---|
| sin²θ₁₂ | 0.308 | 0.307 ± 0.012 |
| sin²θ₂₃ | 0.470 | 0.533 ± 0.018 |
| sin²θ₁₃ | 0.02215 | 0.0217 ± 0.0007 |
| δ | 212° | 1.21 π |

- **NuFIT's values** are reprinted in PDG 2026's own review table (sin²θ₁₂ 3.08e-1, sin²θ₂₃ 4.70e-1).
- **sin²θ₂₃ sits in opposite octants** in the two. The review says why: "There is no statistically significant
  preference for the octact of θ23 in any of the analysis."
- **What this is:** a real ambiguity in the data, not a disagreement between the records.

### Electroweak couplings: scheme

The record holds PDG 2024's MS-bar α̂(M_Z) and ŝ² = 0.23129, which PDG 2024 section 10 prints as "the SM best fit".
The paper holds Huang and Zhou's full-Standard-Model g′ and g. The two differ by 0.1-0.2 %, the difference between
schemes; the paper itself notes 0.23145 against PDG's 0.23140 without decoupling.

### Cosmological entry: one source, two precisions

Both are Planck 2018:

| | H₀ | matter or Λ | |
|---|---|---|---|
| record | 67.4 | Ω_m 0.315 | the abstract's rounding |
| paper | 67.36 | Ω_Λ 0.6847 | the full table |

They differ by 0.16 %.

## What the precision tool needs

Each value in the run is verified, but the run's set is not. It joins three epochs: m_H of 2015, m_t of 2024 and m_W
of 2013. At one edition, PDG 2026 for all four inputs, all verified above, the quartic's zero is 3.533e10 GeV and the
floor is ℓ_H = 0.667 nm. The floor's own spread at that edition, one input at a time:

| input, ±1σ | ℓ_H runs |
|---|---|
| α_s ± 0.0009 | 0.017 to 13.9 nm |
| m_t ± 0.27 GeV | 0.035 to 8.8 nm |
| m_H ± 0.11 GeV | 0.35 to 1.24 nm |
| m_W ± 0.008 GeV | 0.665 to 0.669 nm |

So the difference T1 found, 0.611 against 0.661 nm, is a few per cent, deep inside a spread of three decades.
- **The precise statement** is not a three-figure floor. It is the central value at one named edition, with its band.
- **The theorem is safe:** no row depends on the floor's third figure, since every row holds across the window.
- **The cypher program:** the vacuum-energy binding's measure-term table, merged as collaboration PR #49, carries the
  window as [6.11e-10, 1.3964e-05] m, the floor at the run's mixed inputs. No decision moves with it. The class
  boundary that decides is 2.02 μm, and the floor appears only in a locator's text. But under 619 it should carry one
  edition and its band.

## 621: T2's outside inputs

Item 621, "Continue with T2". Under 619, T2's outside inputs were re-read at their sources before T2 is reported, on
2026-12-22, through the Parallel fetch connector (arxiv.org itself is refused by the proxy here).

| input | T2 uses | verdict |
|---|---|---|
| Lee et al. 2020, arXiv:2002.11761, abstract | strength 1 excluded above 38.6 μm, 95 % | verified |
| Kapner et al. 2007, arXiv:hep-ph/0611184, abstract | above 56 μm, 95 %; λ_d ≈ 85 μm | verified |
| Adelberger et al. 2007, hep-ph/0611223v3, (18), Table I | k = 3, \|β₃\| ≤ 1.3e-4, 68 % | verified |
| Maartens, Koyama, arXiv:1004.3962v2, eq. (41) | V = GM/r (1 + 2ℓ²/3r²) | verified |
| Planck 2018 VI, arXiv:1807.06209v4, (14), (15) | H₀ 67.36 ± 0.54, Ω_Λ 0.6847 ± 0.0073 | verified |
| Lee et al. 2020, Fig. 5, lower panel | 0.099 at 88.1 μm; 2.40 at 30.9 μm | **not re-read here** |

What each source prints, as fetched:
- Lee 2020: "limiting with 95% confidence any gravitational-strength Yukawa interactions to ranges < 38.6 μm".
- Kapner 2007: "the inverse-square law holds (|α| ≤ 1) down to a length scale λ = 56 μm"; "λ_d ... ≈ 85 μm".
- Adelberger 2007: "TABLE I: 68% confidence laboratory constraints on power-law potentials ... 3 1.3 × 10⁻⁴".
- Maartens, Koyama: "V(r) ≈ GM/r (1 + 2ℓ²/3r²), (41)", for r ≫ ℓ on one RS brane.
- Planck 2018: "H₀ = (67.36 ± 0.54)" (14) and "Ω_Λ = 0.6847 ± 0.0073" (15), "68 %, TT,TE,EE+lowE+lensing".
- Lee 2020, Fig. 5: a curve, printed in no words.

Computed from the verified figures (CODATA 2018 G, ħ, c): ρ_Λ = 5.2447e-10 J/m³, so L_DE = (ħc/ρ_Λ)^(1/4) =
88.11 μm and ρ_Λ^(1/4) = 2.239 meV, 87.53 to 88.71 μm across Planck's 1σ. Kapner's 3.8 keV/cm³ gives 84.9 μm, their
85 μm: the same length at an older density. The window's top √(1.5 β₃) mm = 13.964 μm (MK (41) set equal to (18) at
k = 3).

**The one figure not re-read.** The curve's figures are the paper's own reading of Fig. 5's vector paths
(`source/readcurve.py`, arXiv:2002.11761v1, md5 ae249dcc6ea6fcc355e8851ed107b61d), tested by its crossings: 38.57 μm
against the printed 38.6, 55.55 μm against the printed 56. The PDF is not held here, and arxiv.org is refused, so the
md5 and the reading could not be repeated. Nothing in T2's result rests on them. That the record's lengths, 7.43 to
14.86 μm, are not excluded at strength 1 follows from the abstract alone (ranges below 38.6 μm are allowed). Neither
figure is in the cypher program, and neither goes into it until the PDF is re-read.

**A confidence the comparison mixes.** The Yukawa limits are 95 %. The window's top is 68 %, Table I's only level.
The odd scalar's 14.86 μm lies 6.4 % above that top, so its exclusion is a 68 % one. T3, which refits the 2020 data
for k = 3, is where a 95 % top would come from.

## 622: the curve's figures, and T3's sources

The two figures 621 could not re-read are now verified against a primary source. J. G. Lee's dissertation (University
of Washington 2020, *A Fourier-Bessel Test of the Gravitational Inverse-Square Law*, ResearchWorks, read through the
alphaXiv connector; not downloaded, so no md5) prints the 2020 fit as Table 11.4: α* ± σ_α and |α₉₅| at 66 ranges
from 5 μm to 8.9 mm.

| figure | the paper's reading of Fig. 5 | from Table 11.4 (log-log interpolation) | verdict |
|---|---|---|---|
| strength 1 crossing | 38.57 μm | 38.63 μm (the PRL prints 38.6) | verified |
| \|α₉₅\| at 88.1 μm | 0.0991 | 0.0992 | verified |
| \|α₉₅\| at 30.9 μm | 2.4032 | 2.414 | verified |

The table agrees with the PRL wherever both print: χ² = 274.99 with ν = 285, P = 0.654, the best Yukawa Δχ² = 3.3
at λ = 7.1 μm. T3's other sources: the PRL's supplement is paywalled here (HTTP 401), and the review of Murata,
Fujiie and Suzuki (arXiv:2605.18212v2) gives power-law limits only as "illustrative reconstructions" from point-mass
approximations, which its authors distinguish from confidence limits. Neither is used for a bound.

## 623: the published power-law bounds

Item 623 asked the board to look for the 2007 data where others cite them. The 2007 combined data are printed
nowhere found: the PRL (arXiv:hep-ph/0611184) defers to Kapner's thesis (University of Washington 2005), which
covers Experiment I only and is a scan with no text layer. The search did find two power-law fits published since
2007, through a 2023 review (Klimchitskaya and Mostepanenko, arXiv:2312.01422, Table 13.1) and the citations of the
HUST paper. All three use Adelberger's convention, V = -G m m'/r β_k (1 mm/r)^(k-1), and all are 68 %.

| source | data | k = 3, 68 % | the window's top | read at |
|---|---|---|---|---|
| Adelberger et al., PRL 98, 131104 (2007), Table I | Kapner et al. 2007 | 1.3 × 10⁻⁴ | 13.964 μm | arXiv (621) |
| Tan et al., PRL 124, 051301 (2020), Table I | HUST 2020 | 7.5 × 10⁻⁵ | 10.607 μm | the paper, ResearchGate |
| Lee et al., CQG 38, 085020 (2021), Table 1 | Eöt-Wash 2020 | 2.5 × 10⁻⁴ | 19.365 μm | accepted manuscript, CHORUS |

- HUST's table caption: "Constraints on the power-law potentials with 68% confidence from this work and from
  previous result of Ref. [8]". Its "previous" column is Adelberger's Table I to the digit, and its eq. (4) has the
  same form. Its abstract (Semantic Scholar, PubMed 32083933): "the constraints on the power-law potentials are
  improved by about a factor of 2 for k=4 and 5".
- The 2021 caption: "68% confidence limits from laboratory constraints of power law potentials from this work and
  [25]", with [25] being Tan et al. Its text: "These limits confirm constraints placed by Tan et. al".
- The review's Table 13.1, with r₀ = 1 fm, reprints the first two as 1.3 × 10²⁰ and 7.5 × 10¹⁹.

**Two corrections to 622.** T3 said no power-law fit of the 2020 data was published; the 2021 paper is one, and
622's search missed it. T3 also called 2007's bound the tightest published; HUST's is tighter. T3's floor holds
against the 2021 fit (2.5 × 10⁻⁴ ≥ 1.58 × 10⁻⁴).

## 624: the window's top restated

Item 624 approved restating the top at HUST's bound (M-TOP-HUST). The input is the one verified at 623, Tan et al.
2020, Table I, |β₃| ≤ 7.5 × 10⁻⁵ at 68 % for k = 3, carried into ℓ by Maartens–Koyama eq. (41): ℓ = √(1.5 β₃) mm =
10.6066 μm. `lemmas/b6p_scale.py` now reads it as `TAN_T1`; Adelberger's 1.3 × 10⁻⁴ (13.964 μm) stays in its READS
as superseded. No new source was read for 624.

## 625: T4's sources

| source | what was read | read at |
|---|---|---|
| AMNV, hep-th/0601001v2 | abstract; eqs. (1), (4), (12); section 3, forms (I)-(III) | the paper, alphaXiv |
| HHRR, arXiv:2201.08380v2 | eqs. (3.3)-(3.6), (3.12), (3.15); section 7.1.1 | the paper, alphaXiv |
| CODATA 2022 | α, m_e, G (ħ, c, e exact) | scipy 1.17.1 `_codata.py`, md5 f65f9f0e... (619) |
| PDG 2026 | the 572 rows' charges and masses; m_W, m_Z | `captures/PDG-2026.tsv` at its source md5s (619) |

AMNV is Arkani-Hamed, Motl, Nicolis and Vafa, "The String Landscape, Black Holes and Gravity as the Weakest Force",
JHEP 06 (2007) 060. HHRR is Harlow, Heidenreich, Reece and Rudelius, "The Weak Gravity Conjecture: A Review", Rev.
Mod. Phys. 95, 035003 (2023). The journal references were checked outside the papers: AMNV's as INSPIRE's
reference lists print it (JHEP 06 (2007) 060, e-Print hep-th/0601001), HHRR's by the DOI Semantic Scholar holds for
arXiv:2201.08380, 10.1103/RevModPhys.95.035003. The papers themselves were read in their arXiv versions.

- The review, (3.4)-(3.6): "e|Q|/M ext ≡ γ^(1/2) κ", "κ² = 8πG = 1/M_Pl^(D-2)", "γ = (D − 3)/(D − 2)" with no
  moduli, "we have of course set ℏ = c = 1". (3.15): "Λ_NP ≲ e M_Pl". 7.1.1: "e = √(4πα) ≈ 0.30, so the electron
  satisifies the WGC by more than 20 orders of magnitude" (the review's spelling).
- AMNV, section 3: "it is natural to take the (M/Q) ratio that is equal to one for large extremal black holes"; (II)
  "for the lightest charged particle", (III) "for the state with smallest mass/charge ratio".
- The Reissner-Nordström extremality relation, G M² = Q²/(4πε₀), is computed in `lemmas/t4_wgc.py` K2, not read.


## 626: the two works' journal identifiers, checked at Crossref

Before both works entered the cypher program's bibliography index (collaboration PR #53), each DOI was looked up in
the DOI registry (Crossref, through the doi.org metadata route), 2026-12-22.

| work | DOI | what Crossref returns |
|---|---|---|
| AMNV | 10.1088/1126-6708/2007/06/060 | "The string landscape, black holes and gravity as the weakest force"; Arkani-Hamed, Motl, Nicolis, Vafa; JHEP 2007, issue 06, page 060, issued 2007-06-15 |
| HHRR | 10.1103/RevModPhys.95.035003 | "Weak gravity conjecture"; Harlow, Heidenreich, Reece, Rudelius; Rev. Mod. Phys. 95, 035003, published 2023-09-06 |

- AMNV's DOI was not in the record before (625 gave the journal reference from INSPIRE's reference lists). Crossref
  confirms it, and the publisher's page, iopscience.iop.org/article/10.1088/1126-6708/2007/06/060, carries it.
- The journal titles the review "Weak gravity conjecture"; its arXiv title is "The Weak Gravity Conjecture: A
  Review". The bibliography index keeps the arXiv title, the version that was read.
- The ceiling's inputs are unchanged from 625 (CODATA 2022 through scipy 1.17.1; PDG 2026 at its source md5s).
- T5 (626) uses one outside figure beyond 625's: CODATA 2022's Planck length, 1.616255(18)e-35 m, read in the same
  NIST tables (scipy 1.17.1 `_codata.py`, md5 f65f9f0e...). `lemmas/t5_gravity_first.py` K6 checks it against them.
  T5's other source is the record's own constants paper (`paper/constants26/PAPER.md`, section 3).
