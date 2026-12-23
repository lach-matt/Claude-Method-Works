# The measure term of one de Sitter brane in AdS5, at the record's numbers (item 613)

M at 610 and 613: read Moss, Naylor, Santiago-German and Sasaki and work out the measure term, in the frame of 612
(five large directions, three thinner than about 6 l5, one time direction with a clock in each cell). Read in full:
I. G. Moss, W. Naylor, W. Santiago-German, M. Sasaki, "Bulk quantum effects for de Sitter branes in AdS5", Phys.
Rev. D 67, 125010 (2003), hep-th/0302143 (READ). Instrument: `measure_term.py`, selftest 9/9.

## 1. What the paper computes

The Euclidean bulk is ds^2 = dr^2 + l^2 sinh^2(r/l) dOmega_4^2: our plane is a four-sphere of radius R = l sinh(r/l)
= 1/H, and the bulk behind it ends at r = 0, the horizon of the board's 607 reply. The bulk is conformal to a cylinder.
In zeta-function regularisation, which needs no infinite counterterm, the one-loop action of a conformal field is the
cylinder's plus a cocycle function, the measure term, given in closed form by local heat-kernel invariants (their
eqs. 7, 36, 38). With one brane the cylinder part vanishes, which is the zero cited at 609; the cocycle does not, and
in the actual metric it is the whole result (their section V). At the brane (their eq. 40):

    W = (1/6) [c0 + c2 S^2 + c4 S^4 - alpha0 log(mu l S)],   S = sinh(r/l) = R/l,

with the coefficients for a Dirichlet scalar, a Robin scalar, a Majorana fermion with mixed conditions, and a scalar
crossing the plane as a delta-function potential (their Tables I and II).

## 2. What was checked

- M1 (computed): Table II follows exactly from Table I, in fractions, for all four rows, by the derivatives of the
  conformal factor on the brane (omega_z = cosh(r/l), omega_zz = -S^2, ...). The delta row is the Dirichlet row plus
  the Robin row in both tables, as the paper says. An altered coefficient breaks the reproduction (the control).
- M2 (computed): the energy density each term induces on the plane, rho = R W'(R)/(4 V4), V4 = (8 pi^2/3) R^4:
  - c4 gives rho = c4/(16 pi^2 l^4), a constant on the plane: a shift of its tension (the paper says the same);
  - c2 gives c2 H^2/(32 pi^2 l^2), which in de Sitter is a shift of G by the fraction -c2 (l_P/l)^2/(12 pi);
  - alpha0 gives -alpha0 H^4/(64 pi^2), the anomaly-sized term;
  - c0, a constant action, gives nothing.

## 3. The result: the measure term has exactly the tie's form

The record's dark energy is the tension's detuning d sigma (D2, SMS (18)), and its tie is d sigma = lam^4 hbar c/l^4
(D5: d sigma/(sigma - 2 d sigma) = (4 pi/3) lam^4 (l_P/l)^2). The c4 term is a tension shift of exactly that form,
with a fixed coefficient. So if the bulk fields' measure term is the whole detuning, lam^4 = c4/(16 pi^2) per field
(M3, computed; L_DE = 88.097 um, the Casimir lam_C = 0.08432, the window's top lam = 0.12040 at 10.607 um since 624,
0.15851 at 13.964 um before):

- a scalar crossing the plane (delta row): lam 0.0936, l = 8.24 um, inside the window, 1.11 lam_C;
- a Majorana fermion on one side: lam 0.1288, l = 11.35 um, above the window's top (inside before 624);
- a Majorana fermion on both sides (twice the one-sided row, by the paper's doubling rule): lam 0.1532, l = 13.50 um,
  above the top (inside, just below the old top, before 624);
- *[Item 633: the paper's "Majorana" spinor has 8 real components, one Dirac fermion of four complex ones. The row is
  reproduced by an exact sum over modes, `lemmas/ell_fermion.py` F2.]*
- a Dirichlet (odd) scalar: lam 0.1687, l = 14.86 um, above the window's top;
- a Robin (even) scalar: lam^4 = -7.33e-4, negative, an anti-de Sitter shift.

Every other term is negligible at the tie (M4, computed): the c2 term shifts G by about 1e-63 of itself, and the
alpha0 term is about 1e-126 of rho_Lambda. So the measure term turns D2's "a brane energy hbar c/l^4 ... its
coefficient is not calculable there" into a calculable coefficient, under conditions. That is the finding.

## 4. The conditions, each of which decides whether this is the dark energy

1. No bare detuning. The c4 term is a tension shift, and the tension is also a classical parameter. The term is the
   dark energy only if the classical tension is exactly the flat (Randall-Sundrum) value and all of d sigma is the
   bulk fields' measure term. That is 608's "likely yes" stated as a condition. The paper's own caution is the same:
   with brane matter giving infinite renormalisations of the tension, c4 would be absorbed in a finite
   renormalisation; its proposed resolution is to keep to theories whose brane-field divergences vanish at one loop.
2. The field content. lam^4 is the sum of c4/(16 pi^2) over every bulk field, with sign. The paper computes conformal
   scalars and Majorana fermions only; a mass or a non-conformal coupling changes the numbers but not the form (their
   conclusion), and the bulk graviton is not computed *[item 629:
   computed at 629 (`lemmas/ell_graviton.py`): its c4 runs with the renormalization scale]*. If the primordial field is
   a scalar, as in the primordial scalar wave gravity work, the delta row is the nearest case: a conformal scalar living
   on both sides of the plane.
3. The delta row's own caution. The authors note that a thin but finite wall would give a vanishing cocycle, unlike
   the delta-function plane, and say the delta-row result "should perhaps be taken with care" until that is resolved.
4. The record's asymmetric sides. Position 2's side takes its radius from the junction, 2 l at 139 (1)'s quarter and
   l/6 to l/3 at the twelve destinations (`WARPTHEOREM.md`, FAR at the small end). The paper's sides are equal. For a
   field held on each side, the far side adds (l/l2)^4 to lam^4: a factor 1.062 at 2 l (lam 1.5% higher), 82 at l/3
   and 1297 at l/6 (lam 3.0 and 6.0 times higher). At the destinations that would dominate, and it is not computed.
5. The frame of 612. The three thin directions must stay thinner than about 6 l5 for this five-dimensional result to
   stand; their own vacuum energy is not included.

*[Item 614: point 4 is superseded by the record's own reading. Its one-way split (276, `p2_offset.py` V5) has our
side's Gauss equation read our side alone, so our dark energy takes our side's fields at radius l, and the far
side's term enters position 2's offset instead. There the junction (B = 0, x = d1/2) asks position 2's side for 8
or 16 times our side's c4 sum: `lemmas/ell_cocycle.py` C5.]*

## 5. What it changes, and what it does not

- No register row changes: the theorem is stated for every l in the window. A register or lemma change is M's.
- The dark-energy tie of `lemmas/ell_de.py` now has a candidate mechanism with a computed coefficient, from a
  published calculation in exactly the geometry of the 607 reply: lam^4 = sum of c4/(16 pi^2), if condition 1 holds.
- The item 609 cypher run coded the one-brane result as zero (version 2) or uncertain (version 3). Read in full, the
  one-brane result in the actual metric is not zero: at the tie it is of the dark energy's size. Row 9's magnitude was
  coded on the cylinder's zero and would need recoding.
- The numbers are a prediction only under the conditions: for one conformal scalar on both sides, l = 8.24 um; for
  one Majorana fermion on both sides, 13.50 um; both under the 38.6 um bound of Lee et al.; the scalar inside the
  window, the fermion above its top since 624.

## Files

- `measure_term.py [--selftest]`: Tables I and II as read, M1 to M4, nine checks with one negative control.
