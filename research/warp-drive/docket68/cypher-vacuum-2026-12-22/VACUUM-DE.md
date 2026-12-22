# Is the primordial field's vacuum energy the dark energy? The question on the cypher program (item 609)

M at 608: "whether the primordial field's vacuum energy is the dark energy - likely yes. This would be a good question
to put to the new cypher program"; at 609: "No, go ahead and run it please." So the board coded the question as a
binding and ran it on the collaboration's program, with no review of the coding first. This file records what was
declared, what the program returned, how to read it, and what the literature found on the way says on its own.

## 1. The question as a cell

The program decides one predicate, `demanded-by-other-rows`: given declared rows, does every language admit a
candidate cell from the exact rows other than the candidate's own? A true means the candidate fits the structure the
rows already have. It is not a proof, and every result states `existence: NOT-ASSESSED`.

So the question becomes a candidate cell over coordinates that describe a vacuum-energy mechanism, and the rows are
established mechanisms. The candidate's coordinates come from M's rulings, not from the answer wanted:

- `field_dim` 5: the field's wavelength is ell (606), and ell is the bulk's curvature length, so it is a bulk field;
- `calculable` 1: to be the dark energy (608) its coefficient lam^4 must be fixed, not absorbed in the tension (D2);
- `bounded_by` horizon: the de Sitter bulk of the board's 607 reply, which ends at a horizon;
- `length` meso: ell in the window, 0.611 nm to 13.964 um (the floor 0.667 nm since 620, at one PDG 2026 edition;
  the top 10.607 um since 624, at Tan et al. 2020's 68 % bound);
- `power` 4: rho = lam^4 hbar c/ell^4, the dark-energy tie of `lemmas/ell_de.py`;
- `magnitude` match: the hypothesis itself (608).

Three variants are declared beside it: H0, the theorem's bulk as D2 has it (`bounded_by` none); Hc, a compact
direction (`bounded_by` closed), which is the dark dimension's own cell; H4, a four-dimensional primordial field.

## 2. The index

Six coordinates, each with its full order:

- `field_dim` 4 < 5 < 6, the dimension the vacuum field propagates in;
- `calculable` 0 < 1: 1 if the coefficient is fixed by field content and geometry, 0 if a free counterterm absorbs
  it (orientation-free: a binary is issued only if both directions agree);
- `bounded_by` none < horizon < closed, what bounds the field's region: nothing, a horizon, or a boundary or compact
  direction (orientation-free);
- `length` planck < meso < hubble, the length that sets rho: about l_P, 1e-12 m to 1 m, about L_H;
- `power` 2 < 4, with rho ~ hbar c l_P^(p-4)/L^p;
- `magnitude` low < match < high, rho/rho_Lambda at the mechanism's own length: below 1e-3, 1e-3 to 1e3, above 1e3.

The rows, each coded by the board (`make_binding.py`), with its source:

1. Zero-point energy with a Planck cutoff, (4, 0, none, planck, 4, high). S. Weinberg, Rev. Mod. Phys. 61, 1
   (1989): cancelled by a counterterm; (L_DE/l_P)^4/(16 pi^2) = 5.6e120. Exact.
2. Casimir plates, (4, 1, closed, meso, 4, high). H. B. G. Casimir, Proc. K. Ned. Akad. Wet. 51, 793 (1948);
   G. Bressi et al., Phys. Rev. Lett. 88, 041804 (2002), measured at 0.5-3.0 um; (pi^2/720)(L_DE/a)^4 = 1.0e4 to
   1.3e7 there. Exact.
3. Kaluza-Klein circle, (5, 1, closed, planck, 4, high). T. Appelquist, A. Chodos, Phys. Rev. Lett. 50, 141 (1983):
   one-loop Casimir energy of five-dimensional gravity on a circle, at the Planck radius. Exact.
4. The RS-II brane term, (5, 0, none, meso, 4, high). L. Randall, R. Sundrum, Phys. Rev. Lett. 83, 4690 (1999); the
   record's D2: a brane energy hbar c/ell^4 from bulk fields is local and absorbed in the tension; at coefficient one
   (L_DE/ell)^4 >= 1.58e3 across the window. Exact.
5. The de Sitter trace anomaly, (4, 1, horizon, hubble, 4, low). A. A. Starobinsky, Phys. Lett. B 91, 99 (1980);
   S. W. Hawking, T. Hertog, H. S. Reall, Phys. Rev. D 62, 043501 (2000): ~ hbar c H^4, (L_DE/L_H)^4 = 7.9e-122.
   Exact.
6. Cohen-Kaplan-Nelson at the horizon, (4, 1, horizon, hubble, 2, match). A. G. Cohen, D. B. Kaplan, A. E. Nelson,
   Phys. Rev. Lett. 82, 4971 (1999): rho <= 3c^4/(8 pi G L^2), which rho_Lambda saturates at L_H = sqrt(3/Lambda).
   Exact.
7. The dark dimension, (5, 1, closed, meso, 4, match). M. Montero, C. Vafa, I. Valenzuela, JHEP 02 (2023) 022,
   arXiv:2205.12293. A proposal whose coefficient is fitted: uncertain.
8. Six-dimensional supergravity with two sub-millimetre dimensions, (6, 1, closed, meso, 4, match).
   Y. Aghababaie, C. P. Burgess, S. L. Parameswaran, F. Quevedo, Nucl. Phys. B 680, 389 (2004), hep-th/0304256.
   A proposal: uncertain.
9. Versions 2 and 3: one de Sitter brane in AdS5, (5, 1, horizon, meso, 4, low). W. Naylor, M. Sasaki, Phys. Lett. B
   542, 289 (2002), hep-th/0205277; E. Elizalde, S. Nojiri, S. D. Odintsov, S. Ogushi, Phys. Rev. D 67, 063515
   (2003), hep-th/0209242. Both abstracts: in the one-brane case the bulk vacuum energy of a conformal (and, in the
   second, a massive) scalar is zero by zeta regularisation; two branes give a non-zero value. Version 2 codes it
   exact. Version 3 codes it uncertain, because I. G. Moss, W. Naylor, W. Santiago-German, M. Sasaki, Phys. Rev. D
   67, 125010 (2003), hep-th/0302143, find (abstract) that the one-brane zero holds on the conformally related
   cylinder, while in the actual metric a path-integral measure term (the cocycle function) is non-zero, must be
   included, and in general cannot be removed by renormalisation; their hep-th/0303003 says the same for fermions.

Version 1 is the index as first declared. Row 9 was found by a coverage check after version 1 ran, because the
hypothesis's novelty rested on its pair (5D, horizon) and the first index had no row there. It is in exactly the
geometry of the 607 reply. Versions 2 and 3 differ only in whether its zero is taken as established.

The population is the whole box, all 324 combinations, so nothing is excluded in advance. That choice means no
`false` can come back: saturation always admits. The options are the program's: roster 33.1, statistics at order 2.

## 3. How it was run

On the collaboration's `main` at 24520d18 (the merge of PR #48), whose `cypher.py` hashes to the binding's monotone
pin, 5dfaaebd16fdb780b1c847db62933ec817712e4d7668e45b5d5dab22f3fefa5b. The program's own command first:

    python3 -B -m computational.cypher_binding --binding VACUUM-DE.binding.json --candidate 5 1 horizon meso 4 match

then `run_vacuum.py` for the four candidates and a census of every cell of the box, in each version, and
`--verify-trace` on the main trace, which replayed it (exit 3, the matching code for UNDECIDED). The binding files
were shortened in their source strings after a first run of versions 1 and 2, to keep each line within 121
characters; the decisions do not read those strings, and the census of both versions came back identical before and
after: the CENSUS files byte-identical, each trace differing only in the binding's own digest.

## 4. What the program returned

Every candidate, in every version, is UNDECIDED. The languages that admit each one, from the exact rows and then with
the uncertain rows counted:

- H, the hypothesis. Version 1: none; algebra, geometry and order. Version 2: algebra, geometry and order; those and
  statistics. Version 3: none; algebra, geometry, order and statistics. Information never admits it.
- H0, the theorem's bulk with nothing bounding it: no language admits it in any version, even counting the
  uncertain rows.
- Hc, a compact direction: none from the exact rows; algebra, geometry and order with the uncertain rows, in every
  version (its own cell is the dark dimension's, which the predicate leaves out).
- H4, a four-dimensional field: algebra, geometry and order from the exact rows in every version; statistics as
  well, with the uncertain rows, in versions 2 and 3.

The census calibrates this. In every version the program returns true for exactly the exact rows (six, seven, six),
by extensivity, and UNDECIDED for every other cell: the exact rows demand no cell beyond themselves. One non-row cell
is admitted by all five languages, (5, 1, closed, meso, 4, high), a calculable compact fifth dimension at a micron
length with a vacuum energy far above the dark energy, and it is withheld because it lies outside the integer lattice
the six exact rows generate. A congruence of so few rows is an accident of their numbers, not a law. So with this
index UNDECIDED is what every cell that is not a row receives, and what separates the candidates is how many languages
admit them (`rank_census.py`):

- version 1, from the exact rows: of the 316 cells that are no row, 286 are admitted by no language, 16 by two,
  9 by three, 4 by four and 1 by five; H4 has three (5 cells above it), and H, H0 and Hc none (30 above);
- version 2, from the exact rows: of 315, 276 by none, 21 by two, 11 by three, 6 by four, 1 by five; H and H4 have
  three (7 cells above them), H0 and Hc none; with the uncertain rows counted, H and H4 have four, with 2 cells above;
- version 3, from the exact rows: of 315, 285 by none, then as version 1 (H, H0 and Hc none, H4 three); with the
  uncertain rows counted, as version 2 (H and H4 four, 2 cells above).

## 5. How to read it

1. The hypothesis is not demanded by the established mechanisms. That is expected of a new hypothesis: demanded
   would mean it was already implied. The program does not say no either; on this population it cannot.
2. The bare bulk is the robust result. With nothing bounding the bulk (H0), no language admits a calculable dark
   energy at ell in any version, with or without the uncertain rows. That is the program's form of D2.
3. The horizon is what moves the hypothesis, and only through row 9. With the one computation in its own geometry
   taken as established (version 2), three of the five languages admit it from the established rows alone and four
   with the proposals; with that computation held uncertain (version 3), none admits it from the established rows,
   and four do once the uncertain rows, row 9 among them, are counted.
4. Information is the holdout, and the reason can be read off its rule: it admits only joins of the rows'
   join-irreducible elements, and the one established mechanism that matches the dark energy (row 6) sits at the
   Hubble length. Below the hypothesis's cell lies no established mechanism that matches at a shorter length. That is
   the coincidence itself: what the hypothesis must supply is a vacuum energy equal to the dark energy at a length
   other than the horizon. (This reading is the board's, from the rule; the program reports only the verdict.)
5. The statistics language names the new pairs. In version 1 the hypothesis's pairs absent from every exact row are
   (5D, horizon), (5D, match), (horizon, meso), (meso, match) and (power 4, match). Row 9 supplies the first and the
   third. The other three, all with "match", are the dark-energy coincidence again, and only the two proposals have
   them.

## 6. What the literature says on its own

Row 9 is the sharpest thing this run found, and it needs no program. The geometry of the 607 reply, one de Sitter
brane in AdS5 with the bulk ending at its horizon, is exactly where these one-loop computations were done:

- on the conformally related cylinder, the bulk vacuum energy of one brane is zero, for conformal and massive scalars
  (Naylor and Sasaki 2002; Elizalde, Nojiri, Odintsov and Ogushi 2003) and for fermions (Moss, Santiago-German,
  Naylor and Sasaki, hep-th/0303003);
- in the actual metric, the same authors find a non-zero contribution from the path-integral measure (the cocycle
  function), which induces higher-order curvature terms and in general cannot be removed by renormalisation; in the
  one-brane limit, they say, care must be taken over how physical results are extracted (Moss, Naylor,
  Santiago-German and Sasaki 2003);
- two branes give a non-zero value: a second boundary closes the bulk;
- G. Cognola, E. Elizalde, S. Zerbini, Phys. Lett. B 585, 155 (2004), hep-th/0312011, put a black hole in the bulk
  and find (abstract) a non-vanishing cosmological constant that can be positive; not coded, since its length and
  magnitude are not in the abstract.

So in the 607 geometry, the vacuum energy that would fix lam is a computed quantity whose free-field value is zero in
one frame and carries a non-zero measure term in the actual metric, whose size the abstracts do not give. That is the
open point the run lands on, and it is exactly the computation that working out lam (608) would be: the primordial
field's own vacuum energy in that geometry, including the measure term. If the field's vacuum energy is the dark
energy, either that term supplies it, or the field is not a free scalar or fermion, or the geometry has more than one
end: a second brane or a compact direction (Hc, supported here only by proposals), or a bulk black hole.

None of this is read beyond the abstracts and one search excerpt; the papers themselves are the next thing to read
before any of it enters the theorem.

## 6a. Version 4, after the measure term was read in full (item 614)

Section 6 rested on abstracts. Reading Moss, Naylor, Santiago-German and Sasaki in full (`../measure-term-2026-12-22/`,
`lemmas/ell_cocycle.py`) replaced row 9. The cylinder's zero is not the one-plane result. In the actual metric the
cocycle's c4 term is a tension shift of exactly the tie's form, rho = (c4/16 pi^2) hbar c/l^4. For the Majorana row,
c4 = 167/3840, which the authors do not flag, rho/rho_Lambda = 2.754e-4 (L_DE/l)^4. That is in the match class from
2.02 um to the window's top (1.31 there at 10.607 um since 624; 0.44 at 13.964 um) and in the high class below
2.02 um (1.2e17 at the floor; 8.4e16 at the floor of 620, 0.667 nm). Version 4 codes the two parts as two exact rows,
(5, 1, horizon, meso, 4, match) and (5, 1, horizon, meso, 4, high), both from that row, and drops version 2's and 3's
row 9.

What the program returned (`SUMMARY-v4.json`, census `CENSUS-v4.tsv`):

- H, the hypothesis: CONDITIONAL, true, by extensivity. Its cell is now an exact row, the measure term's own: a
  calculable five-dimensional vacuum energy bounded by the horizon, at l in the window, of the dark energy's size.
- H0, the bare bulk: UNDECIDED, admitted by no language from any rows, in this version as in every other.
- Hc, a compact direction: UNDECIDED; no language from the exact rows, four with the two proposals counted.
- H4, a four-dimensional field: UNDECIDED; algebra, geometry, order and statistics from the exact rows (two non-row
  cells have more); information alone holds out.
- The census returns true for exactly the eight exact rows and UNDECIDED for the other 316 cells. The rows still
  demand no cell beyond themselves. H's true is that its cell is a row, not that other rows demand it, and
  `rank_census.py` counts no languages for a row.
- Rerun at 624 with the top at 10.607 um (`run_v4_624.log`, engine checkout 0edb11ea): the four decisions, the
  summary and `CENSUS-v4.tsv` are identical to 620's; in the traces only the binding's hash moves.

What the true means and does not. The coordinates say what kind of mechanism a row is and how large its energy is at
its own length. The measure term is such a mechanism with that size, so the hypothesis's cell exists in established
physics. Whether the measure term is the whole of our dark energy is a further condition, that the classical tension
carries no offset (`lemmas/ell_cocycle.py` C6 (1)). That condition is no coordinate of the index, and the program
cannot decide it.

Version 4 and the paper's table are integrated into the collaboration's cypher program (M's standing rule, item
614) as `index.vacuum-energy-mechanisms`: PR #49, merged at main 295c7fa, tree identical to the tested head,
acceptance 32/32 (`collab/HANDOFF-LEDGER.md` CW-124).

## 7. Limits

- The coding is the board's, unreviewed by M's choice at 609; row 9 is coded from abstracts.
- The index is small: six exact rows (seven in version 2), which is why no cell beyond them can be demanded.
- The population is the whole box, so no false can be issued.
- A true would have meant "demanded by the declared rows", never "true of the world"; existence is not assessed.
- The census counts of admitting languages are the board's reading of the program's traces, not decisions.

## Files

- `make_binding.py [1|2|3]` writes `VACUUM-DE.binding.json`, `VACUUM-DE-v2.binding.json`,
  `VACUUM-DE-v3.binding.json` and `CANDIDATES.json`.
- `run_vacuum.py ENGINE [BINDING [TAG]]` runs the candidates and the census: `<name><TAG>.trace.json`,
  `CENSUS<TAG>.tsv`, `SUMMARY<TAG>.json`. The traces are the program's own output, unedited.
- `rank_census.py [TAG]` counts, per cell, the languages admitting it.
