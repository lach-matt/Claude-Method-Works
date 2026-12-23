# The 8D witness of 610-612 (item 632)

M, 632: "Yes, try the 8D witness of 610–612".

Instrument: `lemmas/ell_witness8.py` (V0-V7, selftest 8/8, mutants 4/4). Nothing here moves a row. M-OBS-LAW stays a
named reading under 441.

**In short.** The 8D witness does not give the dark energy its sign, in either count. The calculation also confirms
item 629's measure term by a second route, and it corrects a sign in items 630 and 631.

## 1. The witness, in M's words

- 610: the witness is "an 8D object and the bulk itself is 8D".
- 611: "relative to me as a 4D object it is 5+3, however, 4+4 seems relative to 8D".
- 612: "every witness cell carries it own time".
- 607: "any whole spacetime represented as a single pixel".

The eight directions are our four, the depth, and three more that must be thinner than about 6 l₅ at our plane (the
board's replies at 611 and 612). So there are two cases to compute:
- **5+3:** a witness that resolves the bulk itself, with the bulk's own cell;
- **4+4:** a witness to whom our four directions are the inside of one pixel.

Item 631's sign result covers witnesses that weigh the plane's own momenta. It does not reach the first case.

## 2. The bulk witness's sum, done exactly (computed)

Each graviton polarization is a minimal scalar, Neumann on the plane, on our side of AdS₅. Its modes are Bessel
functions of imaginary order. The number of modes per unit area up to a given eigenvalue is then a sum over the zeros
of one function, N(λ) = Σ p_n⁴/(32π²). A witness that resolves the bulk down to L has

16π²ℓ⁴ρ = −8π² ∫ N(λ) e^(−L²λ) dλ/λ.

No expansion is used, so the result holds at every L, including L = ℓ.

**Check on item 629.** With the power-law terms classical and L → 0, the constant is −0.027707. Item 629's is
−0.027700, with the measure term −53/5120 included. This route works in the physical frame and never uses the
conformal map. It therefore confirms the measure term independently. It also closes 631's escape (ii) for a bulk
witness, because the measure term is already inside the sum.

## 3. The sign (computed)

| resolution L/ℓ | 0.05 | 0.2 | 0.5 | 1 | 2 | 10 | 30 |
|---|---|---|---|---|---|---|---|
| c4, power-law terms classical | −3.01 | −1.62 | −0.82 | −0.38 | −0.15 | −0.017 | −0.0047 |

- **Power-law terms classical.** What is left after they are removed is positive at every eigenvalue sampled, and so
  is its limit. So every bulk witness gives a negative offset, at every resolution and for every way of damping short
  times. It rises to zero only as the witness resolves nothing.
- **Power-law terms counted.** The total is negative exactly, because a heat trace is positive. The plane's part
  alone is negative too.

## 4. Five plus three: the bulk's own cell and the thin directions (computed)

- **The cell.** The bulk's unit is l₅. There c4 runs from −41 to −48 across the window.
- **The thin directions stop the running.** Taken as a flat cubic torus of side a, they freeze the scale at
  μ = 2.0687/a, however finely the witness resolves. At a = 6 l₅, c4 runs from −40 to −47.
- **Their own vacuum energy.** Each even polarization puts −0.05644 ħc/a⁴ on the plane, which is c4 = −8.91 (ℓ/a)⁴.
  For the graviton's five polarizations at 6 l₅ that is about −10⁷⁸. It is finite, so it is not an artefact of a
  cutoff. Something would have to cancel it, as the board said at 610.

## 5. Four plus four: our universe as one pixel (computed)

This witness resolves none of our plane's momenta, so its quanta contribute less than 10⁻⁹⁰ to c4. For it, all of the
dark energy we measure is classical, and "no classical offset" would mean no dark energy at all. That agrees with the
exact law of 630: the split belongs to the witness, and only the total is shared.

## 6. A correction to items 630 and 631

Two rows were wrong in sign. Both were proper-time cutoffs at L = ℓ, computed from an expansion stopped at a₂:

| row | as reported | exact |
|---|---|---|
| all terms (630's S5; 631 section 5, last row) | c4 = +0.142, ℓ = 15.25 μm | c4 = −0.407, anti-de Sitter |
| the plane's terms only (631 section 5, third row) | c4 = +1.70, ℓ = 28.4 μm | c4 = −0.406, anti-de Sitter |

- **What falls.** The 15.25 μm and 28.4 μm figures, and 630's band for this reading, L/ℓ in (0.9451, 0.9568].
- **What stands.** 630's exact law, its κ band in zeta-function regularisation, and all of 631's sections 2 to 4.
- **What it shows.** The two rows cut in the plane's momentum (+16.06 and +47.45) stand and are positive, while the
  proper-time rows are negative. So the sign of the power-law terms depends on how the cut is made. Counting them,
  631's escape (i), predicts nothing without a principle that picks the cut.

The old figures are kept where they were recorded, with a note beside each.

## 7. What is left

- **Failed:** escape (iii), the witness off the plane.
- **Closed for a bulk witness:** escape (ii), a measure term of the other sign.
- **Without a prediction:** escape (i), counting the power-law terms.
- **Open:**
  - escape (iv), beyond one loop or beyond the graviton as five minimal scalars;
  - a bulk field that counts with the other sign, which means a fermion. Cancelling the running is not enough: five
    graviton polarizations with three odd minimal scalars have no logarithm, and c4 = −4.75. *[Item 633
    (`FERMION-633.md`): computed. A fermion turns the sign and can stop the running, but one puts ℓ at 21 μm or
    more.]*
- **Named, not proved:**
  - one loop, and the five-scalar equivalence (item 629);
  - the thin directions as a flat cubic torus at the plane *[item 635 (`BULK-635.md`): gravity and a cosmological
    constant alone do not allow that beside AdS₅; something else must hold them]*;
  - the remaining polarizations of an 8D graviton (20 in all, against the five computed).
