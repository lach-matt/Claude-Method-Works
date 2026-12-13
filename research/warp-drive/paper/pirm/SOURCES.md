# SOURCES.md — provenance map for pirm (not published)

Paper: `PAPER.md`, "A Structural Index and Consistency Ledger of Positive Geometries: Eight
Families, Four Checks, Sixteen Graded Pairings". Prepared 2026-12-04 from the author's manuscript
"The Positivity-Invariant Relational Manifold (PIRM): A Structural Index and Consistency Ledger
Across Positive Geometries, Dual-Basis Bookkeeping, and Multi-Language Closures", dated 3 December
2026, and retitled by the author on 2026-12-05 (`AUDIT.md` Part C), by
adversarial verification, repair and reformatting into the house paper format
(`papers/method/PAPER-SPEC.md`). `AUDIT.md` records what was found; this file records where each part
of the paper comes from, what was changed, and what is left to the author.

Every number in the paper is produced by `check.py` or is CITED. `check.py` is stdlib-only. It imports
**by path**, and copies none of, three things: the hierarchy-law instrument
`research/warp-drive/hlaw.py` (the five closures), `research/warp-drive/decomposable.py` (join-closure
and k-determinacy from their definitions), and the constants paper's own check
`../constants26/check.py` (the 26 slots, the permutation S and its two factors, the relabelled
permutation, the exponent vectors of the units, the cited cosmology).

## The manuscript

| | |
|---|---|
| title | The Positivity-Invariant Relational Manifold (PIRM): A Structural Index and Consistency Ledger Across Positive Geometries, Dual-Basis Bookkeeping, and Multi-Language Closures |
| dated | December 3, 2026; 9 pages |
| where | the author's Google Drive, the folder that holds the constants manuscript |
| PDF | Drive id `1RTG5-iOsbncUyA9XN4z6hyooByumcAEl`, 423,487 bytes |
| read by | the Drive connector, by id, on 2026-12-04 |

One file holds what was read, unedited, as the source witness:

| file | what | lines | bytes | md5 |
|---|---|---|---|---|
| `source/PIRM-pdf-as-read.txt` | the PDF's text as the connector returned it | 306 | 22,766 | `efcae90162a6fa053600a8469c7b8adc` |

The PDF's own bytes were not downloaded, and Drive's md5 of it was not compared.

## What the manuscript is, and what the paper is

The manuscript is an index: a lookup table of eight "windows" of positive geometry (W1 to W8), each
with an "emphasis", an anchor in the constants manuscript and an anchor in the hierarchy law; three
guardrails; four "verification checks" (VC-01 to VC-04), stated and not applied; one worked example,
inherited from the constants manuscript with its error; and a machine-readable entry that breaks off.
It proves nothing and computes one thing.

The paper keeps the index, its eight windows, its four checks and its sixteen pairings, and does what
the manuscript says it does: each check is given a definition a computation can decide (D4 to D7),
each is run on the smallest member of every window (§3 to §6), and each pairing is graded (§7). That
is where every theorem, proposition, table and figure of the paper comes from; none is in the
manuscript.

## Where each section draws from

| section | from the manuscript | from the sources, read | computed here |
|---|---|---|---|
| §0 | the title, the three guardrails | | the meaning given to each word of the title; the six results |
| §1 D1, D2 | the general description of a positive geometry (lines 7 to 17) | Arkani-Hamed, Bai and Lam 2017: the definition, the null geometry, the simplex form (their eq. 5.4) | the interval and simplex identities on grids |
| §1 D3 | the windows | | |
| §1 D4 to D7 | VC-01 to VC-04 | | the definitions; the manuscript's wording decides nothing (`AUDIT.md` P31 to P33) |
| §1 D8 | the anchors | the constants paper as published (its §1, §2, §3, D3) and the law (its definitions and Clauses B to H) | |
| §1 D9 | | | the five grades |
| §2, Table 1, Figure 1 | the lookup table (lines 53 to 153) | each window's own papers, in their first arXiv versions; the relations among windows from Arkani-Hamed, Bai, He and Yan 2018, Brown 2009, Speyer and Williams 2005, Arkani-Hamed and Trnka 2014, Arkani-Hamed, Benincasa and Postnikov 2017, Łukowski, Parisi and Williams 2023 | the smallest members |
| §3.1, Theorem 1 | "telescoping product" as W1's anchor | the constants paper's telescoping theorem | the theorem, its proof, the dictionary v = x − c |
| §3.2 | "triangulations sum to one form" | the bracket sum of Arkani-Hamed and Trnka 2014; the kinematic polytope of Arkani-Hamed, Bai, He and Yan 2018 | the alternating sums at m = 1, 2, 4; the moment-curve identity; the pentagon on its grid |
| §3.3, Proposition 1 | VC-01 | | the proposition and its proof; the bijection behind factorisation |
| §3.4 | | Banerjee, Laddha and Raman 2019 (the three Stokes polytopes of the hexagon, the weights, the count of quadrangulations); Arkani-Hamed, Benincasa and Postnikov 2017 (the recursion, the two representations); Speyer and Williams 2005 (the positive tropical relation); Brown 2009 and Arkani-Hamed, He, Lam and Thomas 2023 (dihedral coordinates and the u-equations) | every identity, on the members named |
| §4, Propositions 2, 3 | VC-02; the pairing of W4 with the unit bases | the scattering equations of Cachazo, He and Yuan 2014; the constants paper's two unit bases | both propositions; the four-point map; homogeneity of the chain |
| §5.1 | the worked example (lines 181 to 191) | the law's witness and its general family | the corrected projection; the counts over the cube; X_d for d = 3 to 8 |
| §5.2 | W1's anchor "Clause D 2-determinacy" | the law's definition of its geometry closure | the 511 subsets of the grid; the 255 of the cube; the tetrahedron |
| §5.3, Proposition 4, Table 2 | W2's and W4's anchors | | the proposition and its proof; the five closures at n = 5, 6; the cylinders of the information closure |
| §5.4 | W5's anchor | Arkani-Hamed, He, Salvatori and Thomas 2022 (the cyclohedron, n² − n facets) | symmetric triangulations; faces for the hexagon and the octagon |
| §5.5 | W6's anchor | Arkani-Hamed and Trnka 2014 (one row is a cyclic polytope) | facets, faces, cylinders, non-faces, cuts |
| §5.6 | W3's, W7's and W8's anchors | Speyer and Williams 2021 (the three-term relations suffice) | the minors witness; the closed form at three sites; the fan's failures |
| §5.7 | line 193, the unit relation | the constants paper, Proposition 4 and §8.2 | |
| §6, Table 3 | VC-04; the list of quantities "awaiting adjudication" | the abstract or introduction of each source of Table 1; the constants paper §1, §7.6 | the three values recomputed from the constants paper's cited cosmology |
| §7, Tables 4, 5 | the sixteen pairings, as the lookup table proposes them | Postnikov 2006 (decorated permutations, Definition 13.3; total positivity and the cyclic shift, Remark 3.3); Williams 2005 (the counts of cells) | the grades; Proposition 5; the counts of anti-exceedances; the column orders |
| §8, Table 6 | the lookup table and the manifest | | the ledger |
| §9 | | | the record |

## The inputs

`check.py` takes no data file. Its inputs are:

- the constants paper's check, loaded by path: the slots, the permutation, the units and the cosmology
  it cites (Planck 2018 as printed there). The three numbers of §6 are that paper's;
- the published counts of cells of the non-negative Grassmannian, 33, 131, 473 and 883 (Williams 2005:
  the polynomials of its Table 1 at q = 1), entered as CITED and compared with the count of decorated
  permutations made here;
- the fixed points of each test, written in the code: six points of the moment curve at
  t = 1, 2, 3, 5, 8, 13; mesh constants and grids for the pentagon; two 3 × 3 matrices;
- one seed, 20261204, for every random sample.

## The sources, and how each was read

All 21 references were resolved at their INSPIRE, arXiv or Crossref record, and the text of each was
read where the paper says something specific about it (`AUDIT.md` A.6 has the manuscript's eight
entries one by one). The arXiv first version was the text read in every case; where a statement might
differ in the journal version the paper cites the arXiv identifier beside the journal.

Three papers were resolved and read and are **not** cited, because the paper says nothing that rests
on them: Salvatori (arXiv:1806.01842), Arkani-Hamed, He and Lam (arXiv:1912.08707), Arkani-Hamed, Lam
and Spradlin (arXiv:2003.03904). Works that a source cites and that were not themselves read are not
cited either: Baryshnikov on Stokes sets (reported in §7.3 as Banerjee, Laddha and Raman report it),
Stasheff, Bott and Taubes.

## What could not be reproduced, and what is taken on citation

- **The definition of a positive geometry and the theorem that a triangulation's forms sum to the
  form of the whole** are CITED. The check verifies instances (intervals, triangles, a pentagon, a
  cyclic polytope) and no general statement.
- **That the kinematic polytope, the closure of the moduli space and the dual of the tropical fan are
  one associahedron** is CITED, relation by relation. The check computes on the combinatorial object
  (sets of non-crossing diagonals) and, for n = 5, on the kinematic pentagon; it does not construct
  the moduli space, and it reaches the fan only through the points of planar trees on four to seven
  leaves.
- **The labelling of cells by decorated permutations** is CITED. The check counts decorated
  permutations and matches four published counts of cells; it does not construct a cell.
- **Which cell the reversal of the columns carries a given cell to** is not stated in the paper. What
  is computed is narrower and is all the paper says: reversal of the listing and inversion of S each
  exchange 9 with 15, and the two together return 9.
- **The recursion for the chain** is CITED and then used; its agreement with the time-integral
  representation is SAMPLED at three and four sites, PROVED at two.
- **The sampled identities** (the alternating sums of simplex functions, the residues, the
  u-equations, the tropical relation over weights) are identities of rational functions. The samples
  support them and do not prove them; §9 says so.
- **Table 3** rests on a reading of each source's abstract or introduction.

## Decided here without asking, each reversible

| | what was done | why |
|---|---|---|
| the title | kept as the manuscript had it, until the author changed it (below) | the author kept the title of the earlier paper against the same finding (the word "Manifold") |
| the date | 4 December 2026 | the day the paper was prepared; the manuscript is dated 3 December |
| the manifest entry | not carried; nothing names it | the author's ruling on the earlier paper's manifest appendix. Its content is in Tables 1 to 6 (`AUDIT.md` A.8) |
| the anchors | given as the two earlier papers are published | the manuscript cites the unpublished constants manuscript by section labels its published edition does not have (`AUDIT.md` A.7) |
| the name of W8 | "the positive tropical Grassmannian" | the manuscript's "Tropical & Convex Optimization Positive Spaces" names no class in the cited literature (`AUDIT.md` P26) |
| the reference labels | the law is Lach (2026a), the constants paper Lach (2026b) | order of date; the manuscript has them the other way |
| the status words | the six of §0 | MACHINE-CHECKED is not used: in the house specification it means a solver's result, and no solver is run here |
| three closures computed and not printed | the witness X₃ (5, 5, 4, 4, 4), the tetrahedron (8, 8, 8, 5, 8), the facets of the cyclic polytope (64, 64, 16, 16, 16) | they add nothing to the statements made of those sets |

## Still left to the author

- **Date and byline.**
- **The name of the eighth window**, and whether the manuscript's wider intent for it (optimisation,
  log-concavity) should be taken up with sources of its own. Nothing was found in the cited
  literature to support it, and the paper does not carry it.
- **The grades.** Each is argued in §7 and each is a judgement on a computed ground. Three analogies
  and three shared words are this reading's; a different reader could move an analogy to a word, or
  the reverse, without changing any computed entry.

## Settled by the author since

- **The release** (4 December 2026). The render of `PAPER.md` under the manuscript's title,
  `THE-POSITIVITY-INVARIANT-RELATIONAL-MANIFOLD.pdf` (22 pages, 424,179 bytes, md5
  `a04f25289e1352b5a132e19a2eb653f3`), was released to the Prints & Proofs folder on the author's
  approval: uploaded from this repository's copy through the Drive connector (Drive id
  `16rsWnQcNzOSoanUV1I3XPfAngw0Kbsip`), not read back, and adopted in the mirror by
  `drive_sync.py --adopt` (`ok-adopted`).
- **The title** (5 December 2026). The author chose "A Structural Index and Consistency Ledger of
  Positive Geometries: Eight Families, Four Checks, Sixteen Graded Pairings" from five suggestions
  (`AUDIT.md` C.2). Three sites of `PAPER.md` changed: the title line, the paragraph of §0 that
  glosses the title, and the edition note of §9. §0 keeps the first name, the Positivity-Invariant
  Relational Manifold (PIRM), in one sentence. The directory and the site address keep `pirm`.
- **The second release** (5 December 2026). The retitled paper's render,
  `../pdf/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf` (22 pages, 421,480 bytes, md5
  `cc3e886286183e5ae2c74a65486525e7`), was uploaded and adopted the same way (Drive id
  `1JPjK6YTBO_g0GW9irDrtuA5yc2Pf-I3e`) and is the paper. The first release is superseded; the author
  removes it from the Drive folder himself. The PDF is not re-rendered without a new release.
