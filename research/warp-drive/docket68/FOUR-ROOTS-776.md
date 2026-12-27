# The thread's four-root warp: well made, but its two numbers don't come out (entry 8125552635, on 8124188876)

*[A helper's page, seated 2026-12-27. One hand. The thread has it, with the two tests of section 1.]*
*[The thread's answer, 2026-12-27, entry 8126533146: settled.* Its 33 were a plain projection of an operator that isn't
its own mirror image, with gravity's rules not kept point by point, so no bound held for it and it could lie below. It
gives the set. With 12 functions more its pair moves to -0.00294188 and +0.02380004, next to ours, and its quadratic test
gives -0.00338113 and +0.02377596. It withdraws the 33 values as masses. So the two are -0.00295 and +0.02380 (two hands,
to 1e-5), and both signs stand. *We took its numbers from the entry and didn't rerun its projection.]*
Script `lemmas/four_roots_776.py`: 9 checks, 9 mutants caught, about 50 s each way, own code. Labels: exact, computed,
deduced, READ, once (computed, not in the script). Assumed: Einstein's law, first order, no quantum terms. Units: R = 1.
**Verdict.** F is well made. **The two numbers aren't this warp's.** Both signs are right, and the claim stands on them.

## 1. What is wrong or missing, first
| eps 0.1, d 1/4 | entry | here (computed, F5) | entry lies below by |
|---|---|---|---|
| A = 0 | -0.00306219 | **-0.0029510** | 1.11e-4 (3.8%) |
| A = 1 | +0.02366581 | **+0.0238035** | 1.38e-4 (0.6%) |

- **Below is the wrong side** (deduced). If gravity's rules hold at every point, a projection can only lie *above* the
  lowest m^2. Mine keep them. From degree 4 to 6 they move by 1e-7, and at degree 8 no further than 2e-8 (once).
- **So it isn't truncation** (deduced). Either gravity's rules or the shape's own equations aren't kept in the entry's
  sum, or its code holds another warp than the text.
- **Not given:** which 33 functions, for which fields, with what powers of F; whether gravity's two rules hold at each
  point or on average; how the sum over the sphere is done. *N' at a fixed sheet label* isn't part of this: it answers
  point 1 of `FORCE-776.md`, 0, and there is no fluid in the two numbers. Point 2 there (the hidden room) is still open.
- **My guess at the 33** (assumed): polynomials in x1^2 and z up to degree 5, so 12 for the trace of S, 10 for its
  Hessian part, 11 for the fields' shift. With the rules kept on average that gives -0.002888 and +0.023876 (F6).
  Other sets of 33, sets with x_i^4, and N as a field of its own (once) give no match either. All lie above mine.
- **One way it could happen** (computed, F7; not shown to be theirs). A sum with only 8 angles round the circle leaves
  the round pair at -0.002617 and +0.026714, and moves both four-root numbers *down*, by 2.2e-4 and 1.9e-4. Round warps
  can't see such a fault. I tried 116 coarse sums (once), and none gives the entry's pair.
- **Two tests would settle it:** the first change of the action on the four-root shape (nought; here 2e-7), and the
  entry's own numbers for the quadratic warp with 0.01 on one axis (-0.003429 and +0.023776 here and in 776).
- **Against mine:** they are bounds from above too, so +0.0238 rests on convergence and isn't a proof. One hand.

## 2. Is F well made? Yes, with one warning
- **Smooth** (exact). Under each root stands at least d^2, and F is never below 1. H and U solve the equations (F2).
- **C** makes the sum grow with slope 1 far out along one wall's direction, as for thin walls (exact, F1). On a closed
  sphere nothing is far out, so there C only sets a scale.
- **B** makes the second slopes at z = 1 equal to eps (0.01, 1, 1, 1), for every d and A (exact). So all these warps
  are alike at our pole, and alike with the quadratic one.
- **A** lifts the far pole to 1 + 2 eps A and leaves our pole's second slopes alone. It brings in the one-lobed part
  -eps A z, and only that part holds the size (`SIZE-MODE-759.md`).
- **Limits.** eps -> 0: the quadratic warp, for each d. d large: one round valley, sqrt(1 + |v|^2). d = 0: kinks.
- **Warning** (exact). At eps 0.1 the walls' reach is a = R sqrt(B/eps) = 5.3 R and their thickness d a = 1.3 R. So the
  sphere's radius is less than one wall's thickness. It holds the crossing's middle and none of its arms.
- **A has a price** (exact, F1). At the far pole, along the 0.01 direction, the fields' stiffness H falls to nought at
  eps = 1/(2A - 0.02), so at 0.505 for A = 1. "Small positive warp" has to mean below that, whatever d is.

## 3. What the signs mean for the claim in 8124188876
- **The claim:** on the sphere with the raised pole a broad, weak, given fluid has a complete still branch.
- **A = 1, plus: that is what it needs.** The hidden size has a mass, m R = 0.154, so it reaches 6.5 R, answers a still
  load by a finite amount and settles. "Weak" means 8 pi G rho R^2 well under 0.024 (estimate). The branch isn't proven.
- **A = 0, minus: no such branch.** The size runs off, and still fields swing instead of settling. A minus is safe.
- **The slips change neither sign.** Shakings of other symmetry start at 3.9, so none is lower (computed, F9).
- **Other eps and d** (computed, F8; more once). For d from 0.05 to 1 and eps from 0.02 to 0.3: minus at A = 0, plus at
  A = 1. At A = 1 also at eps 0.45 and 0.5 for d 0.1, 0.25, 1. For d under 0.1 with eps 0.3 my sums are rough.
- **As eps -> 0, d drops out** (exact): m^2/eps^2 goes to -0.339451 and +2.975977. The next order agrees to 0.6% (F4).
- **Where the sign turns:** at A = 0.266 for eps 0.1, d 1/4, and at 0.285 for weak warps. Over d 0.1 to 1 and eps up to
  0.3 it lies between 0.21 and 0.28 (once). So A = 1 is well inside.
- **Our crossing isn't closed,** so none of our pages rests on this. `FORCE-776.md`, 0, item 3 can now say: checked.

**For M, in plain words.** The other reader sent the shape we had asked for, and the shape is sound. Its two numbers are
a little off, by 4 and 0.6 parts in a hundred, on the side where a careful estimate can't fall. We name two tests that
would show where the slip is. What the numbers were meant to show still holds: with the far pole raised, the closed
hidden space keeps its size, and without that it runs away. Two cautions: the raising works only up to a limit we now
know, and this small closed space is only the middle of a crossing, not the whole of ours.
