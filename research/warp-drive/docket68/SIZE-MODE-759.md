# If the four hidden directions close up, is their size held? (check of thread entry 8115532238, on 759)

*[The board's own check, 2026-12-27. One hand; no second reader yet.]*

Script `lemmas/size_mode_759.py`: 7 checks, 7 mutants caught, about 10 s each way. Labels: exact, computed, deduced.
The entry follows `SPIN0-759.md`. It asks for the sign of one thing: the change of size of a hidden space that is closed
like the surface of a ball. *Our crossing isn't closed, so nothing on our pages rests on this.*

**Verdict.** The entry is right, in the formula, in both examples and in its new form of the constraint. The formula is
for weak warps, and the first correction isn't small.

**Words.** F = 1 + eps g: how the warp differs from place to place. mu: 4, 10, 18, 28 for a warp of 1, 2, 3, 4 lobes.
*Size mode*: the whole hidden space swells or shrinks. m²: its mass squared, in units of 1/R². Below nought it runs off.

## 1. The sign (Z1, Z2, Z3)
- **m²R² = eps² ⟨8 |dg|² − (Lap g)²⟩ holds.** I built the eight-dimensional equations from the metric itself and solved
  them without any trial shape. For 1 to 4 lobes m²/(eps² ⟨g²⟩) comes out as 16.00, −20.00, −180.00, −560.01, and
  mu (8 − mu) is 16, −20, −180, −560 (computed).
- **It holds for every g, not only for ball-symmetric ones** (deduced). At eps = 0 the size mode is one state that no
  turn of the ball changes. So its eps² shift is a sum over lobes, with one number for each count of lobes.
- **So only the one-lobed part of a warp holds the size.** Every other part makes it run off.
- **The trial energy is right** (exact): it is least at B = −1, C = −12/mu, and there it is 12 (8 − mu). Without the
  added piece it is 72 for every mu, so the sign is missed, as the entry says.

## 2. The two examples (Z4)
−0.339451 and 2.975977 are right (exact, 0.01 on one direction). The sign turns at A = 0.2850. With all four directions
alike it turns at 0.2109, and the two values are −8/35 and 16/5.

## 3. Warps that aren't weak (Z5, computed, all four directions alike)
| A | eps | m²R² | part of the weak formula |
|---|---|---|---|
| 0 | 0.1 | −0.00262 | 1.15 |
| 0 | 0.4 | −0.0664 | 1.82 |
| 1 | 0.1 | 0.0267 | 0.83 |
| 1 | 0.4 | 0.289 | 0.56 |
| 1 | 1 | 1.103 | 0.34 |
| 1 | 2 | 2.64 | 0.21 |

The sign stays in both, as far as every field's stiffness stays above nought. For A = 0 that ends before eps = 0.7.

## 4. How hard it pulls (Z7, computed)
Beside gravity's own pull it is 2/3 for ordinary probes and 0 for tension, as eps → 0. At A = 1 it falls soon: 0.63 at
eps = 0.03, 0.56 at 0.1, 0.32 at 1. The tension probe gets 0.0005, 0.004 and 0.045 there, at the north pole.

## 5. The constraint's −1/6 (Z6)
The bracket 6n² + 12n div_w Y − |∇ᵢYⱼ − ∇ⱼYᵢ|² is right, summed over both i and j. I checked it against the action's own
second change in a flat valley with no symmetry, to 1e-3 of its size. Slopes for Y force n to be one constant, and that
constant gives −(ΣT)(ΣT′)/(6Vp²), as in `SPIN0-759.md`, 4.

## 6. Not worked
A closed space with a flat core and a cap. A star that isn't a point. Warps with 0.01 on one direction beyond eps².
