# Solving for ℓ and σ (item 648)

M, 648: "We need to treat ℓ and σ as coefficients and evaluate each to explicit values, put them to the cypher program
again, but in the form of math equations/problem...solve for ℓ and σ as variables."

Carried as M-SOLVE, a direction. Instruments: `lemmas/ell_solve.py` (Y0-Y8, selftest 8/8, mutants 2/2) and
`cypher-solve-2026-12-23/solve_on_cypher.py`, which runs the cypher program. No register row rests on this, and none
changes.

**In short.**
- **The system solves exactly.** ℓ and σ both follow from one pure number, c₄, which counts the fields in the bulk.
- **Explicit values exist for each choice of fields.** One extra field that crosses our plane gives **ℓ = 8.24 μm and
  σ = 4.25 × 10⁵³ J/m³**, with gravity's own vacuum energy left out.
- **Gravity alone has no real solution.** Its c₄ is negative, so ℓ⁴ would be negative.
- **The cypher program agrees, and this time it says yes.** With the two equations we have, it says ℓ and σ are not
  fixed, and names what is missing. With a third equation of any of three kinds, it says they are.

## 1. The equations (computed, exact)

Known, measured: G, c, ħ and the dark energy ρ = 5.25 × 10⁻¹⁰ J/m³. Unknown: ℓ, σ and c₄.

| | Equation | Where it comes from |
|---|---|---|
| (1) | (σ − 2ρ) ℓ² = 3c⁴/(4πG) | the strength of gravity on our plane |
| (2) | 16π² ρ ℓ⁴ = c₄ ħc | the dark energy is the bulk fields' vacuum energy (your 608) |

The solution:

- **ℓ = (c₄/16π²)^(1/4) L**, with L = (ħc/ρ)^(1/4) = 88.1 μm
- **σ = 3 √(ρ ρ_P / c₄) + 2ρ**, with ρ_P the Planck density. The 2ρ is 1 part in 10⁶³.

So σ is three times the geometric mean of the dark energy's density and the Planck density, divided by √c₄.

**As coefficients.** Write ℓ = A·L and σ = B·√(ρρ_P). Then A = (c₄/16π²)^(1/4), B = 3/√c₄, and A²B = 3/(4π) whatever
c₄ is. The two coefficients are one coefficient.

## 2. One equation short (computed)

There are three unknowns and two equations. Stretch ℓ by t, σ by t⁻² and c₄ by t⁴, and nothing measured so far changes.
One more equation closes it. Gravity tests limit it already: ℓ below 10.607 μm means 0 < c₄ ≤ 0.0332.

## 3. The explicit values (computed)

| Third equation | c₄ | ℓ | σ (J/m³) | A | B | Standing |
|---|---|---|---|---|---|---|
| gravity is the only field (B8) | −0.14 to −73 | none | none | | | no real solution |
| **one conformal field crossing our plane** | **31/2560** | **8.244 μm** | **4.25 × 10⁵³** | **0.0936** | **27.3** | inside the window; gravity's own share not counted |
| the dark dimension's circle | 0.00798 | 7.43 μm | 5.24 × 10⁵³ | 0.0843 | 33.6 | inside; a different geometry from ours |
| gravity and one fermion that stops its running | 0.56 to 1.91 | 21.5 to 29.2 μm | 3.4 to 6.2 × 10⁵² | 0.24 to 0.33 | 2.2 to 4.0 | excluded by gravity tests |
| the Higgs tie | 5.2 × 10⁻¹⁹ | 0.667 nm | 6.5 × 10⁶¹ | 7.6 × 10⁻⁶ | 4.1 × 10⁹ | at the window's lower edge; its c₄ looks like no list of fields |

*[Item 663 (`FOURTH-663.md`), a correction: the crossing field's 31/2560 is for a plane with no thickness. On a smooth
plane, which ours is since 660, it gives exactly nothing. So 8.24 μm is an example only.]*

**Few fields, few values.** Conformal fields come with fixed numbers: 131/1024 for an odd scalar, −593/5120 for an even
one, 167/3840 for a Majorana fermion. I tried all 164 lists of up to eight of them. In the window they give only five
values of ℓ: **8.24, 8.65, 9.80, 10.05 and 10.28 μm**. The single crossing field, an odd and an even scalar together, is
the lowest. From nine fields up, lower values appear.

## 4. On the cypher program

Run on the collaboration's main at 869e67fa, on the pinned engine.

**The units.** All six equations, the two solutions among them, pass the program's dimension check. A control with a
wrong power fails it.

**The solving.** Each equation is a row of powers: (1) is (2, 1, 0) in (ℓ, σ, c₄), and (2) is (4, 0, −1). Products and
quotients of equations are rows too. A quantity is solved for when the program says the row that holds it alone is
demanded by the others.

| Given | ℓ | σ | c₄ |
|---|---|---|---|
| (1) and (2) | not fixed | not fixed | not fixed |
| and the list of fields | **yes**, as ℓ⁴ | **yes**, as σ² | given |
| and a gravity balance that reads ℓ² | **yes**, as ℓ² | **yes** | **yes** |
| and ℓ itself: LISA's note, or the Higgs tie | **yes** | **yes** | **yes** |

With the two equations alone, all five languages would accept ℓ⁴, and the program still refuses, because of an exact
law it finds in the rows: **1·ℓ − 2·σ + 4·c₄ = 0**, on the powers. That is section 2's free direction, found by the
program from the rows. A wider range of powers gives the same answer.

**The values.** I gave the program the exact solutions for other lists of fields and asked it to fit the one left out,
four times. Each time exactly one pair of values fits, and it is the one in section 3. The two laws it reads off are the
two equations of section 1.

## 5. What a measurement would do (computed)

In the force between two masses, ℓ² is the coefficient of the second term: β = (2/3)ℓ². So σ = c⁴/(2πGβ), and one
measured number gives both. Today β ≤ 7.5 × 10⁻⁵ mm². The crossing field needs 4.53 × 10⁻⁵ mm². So a balance **1.66 times
sharper** than HUST's would test all five values of section 3.

## 6. What is still open

*[Item 649 (`LEAK-649.md`): you ruled the primordial field separate from gravity, and leaking into our universe. With
both counted, a scalar gives a real solution inside the window when its leak is b = 2.48. So the first two points below
are answered for that field; what sets the leak is open.]*

- **Which fields are in the bulk.** The theorem has gravity alone, and that has no solution. So either there is another
  field, or equation (2) is not the whole of the dark energy, as 639 allows.
- **Gravity's own share.** The graviton is always there. Counted with its scale at the pixel it adds −0.14, which
  outweighs the crossing field's +0.012 and leaves no solution. So 8.24 μm stands only if gravity's share is counted as
  part of the plane's own push. Which part of a field's energy counts that way is also behind 647's uncertain constant.

## 7. Limits

- Equation (2) is one loop, and rests on Moss, Naylor, Santiago-German and Sasaki's table (2003). They advise care with
  the crossing field's row.
- "Yes" from the program means the equations fix the quantity. It does not test whether the equations are true.
- The list of fields is limited to conformal ones. Others are possible, with other numbers.
