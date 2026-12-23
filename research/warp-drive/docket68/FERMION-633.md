# A fermion in the bulk beside the graviton (item 633)

M, 633: "Yes, allow a fermion in the bulk and compute its offset".

Instrument: `lemmas/ell_fermion.py` (F0-F7, selftest 8/8, mutants 3/3). Nothing here moves a row. M gave no kind or
mass for the fermion, so every mass is computed.

**In short.** A bulk fermion can do what the graviton cannot: give the dark energy its positive sign, and free it from
the witness's scale. But one such fermion puts ℓ at 21 μm or more, above the window's top of 10.6 μm.

## 1. The fermion, done exactly (computed)

A Dirac fermion of mass m (in units of 1/ℓ), with one chirality zero on the plane. The method is item 632's: the modes
are Bessel functions, and the count per unit area is a sum over the zeros of one condition. No expansion in the
resolution and no conformal map is used.

- **Its running.** c4 runs as L(m) ln(μℓ), with L = −m(m−1)(m²−m−3)/2, exactly.
- **The check.** The massless case is published: Moss, Naylor, Santiago-German and Sasaki give 167/3840 = 0.043490. The
  exact sum gives 0.043488. Their "Majorana" spinor has 8 real components (READ, their section II), which are the four
  complex components of one Dirac fermion here. So the record's fermion figures in items 613 and 614 stand.

## 2. The running can stop (computed, exact)

The graviton's c4 runs with the witness's scale, as −(135/128) ln(μℓ). One fermion cancels that exactly when m(m−1) is
9/8 or 15/8. Then c4 is a pure number for every witness that resolves much finer than ℓ, and "no classical offset"
needs no named scale. That removes the difficulty item 630 found.

| fermion mass, in 1/ℓ (sign: the chirality kept) | c4 with the graviton | ℓ |
|---|---|---|
| +1.6726 | +0.557 | 21.5 μm |
| −0.6726 | +1.046 | 25.1 μm |
| +1.9577 | +1.845 | 29.0 μm |
| −0.9577 | +1.906 | 29.2 μm |

All four are de Sitter, the observed sign. All four are too large: the window needs c4 ≤ 0.0332.

- **Two equal fermions** give 23.3 μm at best, or anti-de Sitter.
- **Two unequal fermions** can be tuned into the window. The lighter mass has to lie between 1.015 and 1.023, a 0.7 %
  interval, with the heavier between 1.648 and 1.637. Nothing in the record picks those masses.

## 3. The gravitino, and a limit on the method (computed)

The natural fermion beside a graviton is its supergravity partner, the gravitino, with mass 3/2 and a graviphoton.
Supersymmetry on a flat plane should leave no vacuum energy.

- **The running cancels exactly:** (−135 + 216 − 81)/128 = 0.
- **The constants do not:** they leave −0.02233, which is −343/15360 to the accuracy computed. A rational number here
  is a local term on the plane, the kind a change of regularisation can shift.

So the constant part of c4 is uncertain by about 0.02 in this scheme, two thirds of the window's whole width. Two
things follow:
- the verdicts of section 2 are safe, since the smallest is 25 times larger;
- a claim that some field content lands inside the window is not, until the scheme is fixed. Supersymmetry's zero is
  one way to fix it.

Unbroken supergravity itself gives no dark energy.

## 4. What this says

- **Gained.** The sign and the scale problem of items 629 to 632 are both curable by a fermion in the bulk.
- **Not gained.** ℓ. One fermion is excluded by the window's top, and two need tuning that nothing in the record
  supplies.
- **B8 is untouched.** A fermion at rest leaves the bulk's law, and its vacuum solution, as they are.
- **Named, not proved:**
  - one loop;
  - the graviton as five scalars (item 629), and the gravitino as two of section 1's fermions;
  - the finite local term of section 3;
  - the thin directions' own vacuum energy (item 632) is not included.

*[Item 635 (`BULK-635.md`): if the bulk's mass is motion in flat or round thin directions, the four masses of section 2
are not available. A bulk fermion is then massless or about 10¹⁹ times too heavy.]*
