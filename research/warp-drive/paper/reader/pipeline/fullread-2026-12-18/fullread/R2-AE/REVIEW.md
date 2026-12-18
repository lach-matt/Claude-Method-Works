# R2-AE: second reading of RR67, finding RR67-m1 only

**Unit.** RR67, Appendix B, 96-tables.md lines 4884–12359 and 12474–16115. As my launch message asked, I tested only the
one finding, RR67-m1. The referee's other statements ("hardest steps checked") were not re-examined, except where the
finding uses them.

**Times.** Start 2026-12-18 08:06 UTC. Review written 08:25 UTC.

**Files read, with md5 at the start.**

- chapters/96-tables.md, 9aeb0804a5326c45e0c79189df629544:
  - lines 4869–4900;
  - the second coefficient table, 8309–12359, which my parser reads;
  - 12474–12495, 13070–13160 and 13646–13687.
- chapters/87-ten-l5.md, 102eaeba528380ac7603eeddbef2c08b: lines 740–1158, and grep for every use.
- The referee's files: FINDINGS.md (3ce458aa…), patches.json (8569da80…), and checks/points.py, points_compare.py,
  rules.py, centre.py, jets.py (part) and variants.py (part).
- I wrote my own evaluator before I opened any referee script.

## RR67: NOT CONFIRMED

RR67-m1 is **REFUTED**. Following the text, the rules give 2.998834 u at (3, 9, 27). The printed 3 is therefore the
smallest integer, as the preamble says. The referee's 4 is an artefact of their own check. They enclosed the coordinate
x_27 ≈ 0.99398 by a float64 interval of width 4.4 × 10⁻¹⁶. Near x = 1 the formula amplifies that width by about 7 × 10⁵,
and this pushes f_xx past 3 u. The referee's patch would make the entry one larger than the smallest integer, which
contradicts the preamble at 96-tables.md:4877–4878, so it must not be applied. RR67/patches.final.json is the empty
list.

### RR67-m1 (m), 96-tables.md:13153: REFUTED

**1. The rule, implemented from the text** (checks/entry.py).

*What it implements.*

- The second coefficient table, parsed myself.
- The derivative map eq:tl5-cheb-derivative. The vectors 𝟙 are checked against the stated Θ values (25, 4,900, 586,040;
  31, 9,455, 1,754,848; 16, 1,240, 59,024).
- F̃_γ(c), computed exactly. The t- and σ-contractions use Fractions, and the 16 x-terms use 300-bit intervals.
- r_γ(c) and J^F_γ(c) of lem:tl5-centre, for |γ| ≤ 2.
- The inputs δ!·J^F_δ(c), from lem:tl5-jet-enclosure at order 0.
- eq:tl5-chain, eq:tl5-derivatives, eq:tl5-frame-derivatives and eq:tl5-components, in the order fixed in
  sec:tl5-formula (87-ten-l5.md:920–936):
  - ℓ_a = R_a·(1/R);
  - ℓ_ab = R_ab·(1/R) − ℓ_aℓ_b;
  - squares as products;
  - μ = 2√w·e^S·(1/R);
  - ϑ = (1/μ)(1/Ω²)/4;
  - X/(2Ω²) = X·(1/Ω²)/2;
  - ρ = (RR)(RR)/√72;
  - and so on.
- Endpoint rules throughout. With mpmath's iv, a·a is the four-product rule, not a square.
- At the point, x = x_27 = 1 − (d₀ + d₁)/2 and ξ are the exact reals, enclosed to about 10⁻⁸⁰. The constants a, h_ξ, 40/21
  and 1/√72 are handled the same way.
- Arithmetic: mpmath 1.3.0 intervals at 300 bits under python3 (3.13.18), with exact integers and Fractions.

*Result at (t, σ, x) = (−17/24, −5/24, x_27), second kind, u = 10⁻⁷* (work/entry_3_9_27.txt):

| ab | interval | max \|I\|/u |
| --- | --- | --- |
| xx | [−2.99883422 × 10⁻⁷, −2.97047418 × 10⁻⁷] | 2.998834 |
| 22 | [−2.98536 × 10⁻⁷, −2.95723 × 10⁻⁷] | 2.98536 |
| ll | [1.79308 × 10⁻⁷, 2.08449 × 10⁻⁷] | 2.08449 |
| 11 | [−1.60340 × 10⁻⁷, −1.55770 × 10⁻⁷] | 1.60340 |
| nn | [−8.68271 × 10⁻⁸, −8.64863 × 10⁻⁸] | 0.86827 |
| ln | [−3.00603 × 10⁻⁸, −2.21860 × 10⁻⁸] | 0.30060 |
| lx | [−1.84378 × 10⁻⁸, −1.69546 × 10⁻⁸] | 0.18438 |
| nx | [−1.18266 × 10⁻⁹, −9.77492 × 10⁻¹⁰] | 0.01183 |

- The maximum is 2.998834, so the smallest integer is **3**.
- The margin is 1.17 × 10⁻³ u = 1.17 × 10⁻¹⁰. That is 8 % of the f_xx radius (1.42 × 10⁻⁹), and 10⁷⁰ times the enclosure
  error of the arithmetic.
- The midpoint of the f_xx interval, −2.98465 × 10⁻⁷, agrees with the referee's direct Ricci value −2.984654 × 10⁻⁷.
- J^R_0 = 3.2572 there, so positivity holds.

*The same code checked against printed and referee numbers.*

- It reproduces all five printed f_ll intervals. At (0, 23, 10), first kind, it gives
  [−2.414239504, −2.414118368] × 10⁻³, the referee's numbers to every digit shown.
- At (3, 9, 14), where x = 3/32 is a float, it agrees with the referee's eight intervals to about 10⁻¹³.
- So the referee and I implement the same rules. The two results part only at irrational x near an axis.

**2. Why the referee obtained 4.**

points.py builds the x-jet from arb2iv (centre.py:24–27): a float64 interval widened by 2 ulps on each side, of width
4.44 × 10⁻¹⁶. My exact evaluator was given that same x-interval (variant xfloat2) and returns
f_xx ∈ [−3.000370 × 10⁻⁷, −2.968939 × 10⁻⁷], which gives 4. The referee's value is −3.000443 × 10⁻⁷; the remaining
7 × 10⁻¹² comes from their rounding after every operation.

How the result moves with the half-width h of the x-enclosure (centred on the exact x_27):

| h | max \|I\|/u | smallest integer |
| --- | --- | --- |
| 10⁻²⁰ | 2.998834 | 3 |
| 1.6 × 10⁻¹⁶ | 2.999941 | 3 |
| 1.7 × 10⁻¹⁶ | 3.000010 | 4 |

The amplification has a cause in the formula. With 1 − x_27 = 6.0 × 10⁻³, the terms 1/(2(1 − x)²) in B_xx (about 1.4 × 10⁴),
x/w and (1 + x²)/w² in ζ_x and ζ_xx, and their products with ζ_x and ψ_x carry ∂/∂x of order 10⁶–10⁷. Each occurrence of x
is a separate interval under the rules, so these sensitivities add. The FINDINGS argument that the excess is "far above
rounding" (relative 10⁻¹⁶) misses this.

The referee's two "other readings" (squares as ranges; the 1/(2Ω²) terms collected) were run with the same float x, so
they cannot test this cause. With the exact x, both give 2.998834, identical to the text's order to 12 digits.

**3. Is the text ambiguous here?**

Only in one place: the x-jet. lem:tl5-jet-enclosure (87-ten-l5.md:1036–1045) says "enclose the jets of x and of
ξ = ξ_a + (t + 1)h_ξ on 𝔟 (constant terms ranging over 𝔟 …)" and "The same evaluation with the intervals J^F_γ(c) at the
single point c …". Two readings follow:

- **(a) At a point, x is the number c₃.** This gives 2.998834, so 3. It is the reading under which "the interval … that
  the rules give" (96-tables.md:4875–4878) is one definite interval, and under which "the smallest integer" has a
  meaning. The text also treats the irrational scalings exactly (87-ten-l5.md:935–936). This is the text's reading.
- **(b) x is any machine enclosure of c₃.** This gives 3 or 4 depending on the enclosure, with the flip at h ≈ 1.65 × 10⁻¹⁶.
  The preamble's "smallest" would then not be well defined. This is not what the text says.

**4. Does the printed 3 make any statement false?**

No. It is the correct entry. The uses of the table, found by grep over chapters/:

- prop:tl5-points (87-ten-l5.md:1092–1117) uses only:
  - the two largest entries, 242 and 373;
  - the caps "every other entry is at most 239 … and 364", stated at 87-ten-l5.md:1115 and 96-tables.md:12488;
  - the widths w_pq;
  - the f_ll intervals at five points.
- prop:tl5-boxes-second uses the f_ll intervals.
- lem:tl5-positive uses the lower ends of J^R_0.
- rem at 87-ten-l5.md:3647 quotes 3.73 × 10⁻⁵.

No proof sums the entries or bounds them collectively. Even an entry of 4 would sit far below the cap of 364, and w_39 = 34
is set by f_ll at an interior r. So the grade question does not arise.

**5. The referee's test** (points.py, points_compare.py, read in full; points_compare.py rerun on their saved
work/points_out.pkl under python3.13).

- It reproduces their report: 0 mismatches in the first kind, and in the second kind 1 of 16,128, at (3, 9, 27), with
  printed 3 and recomputed 4 (3.000442562). It compares ceil(max|I|/u) with the printed integer, so it can fail, and it
  did once.
- **But its enclosures are outward and not tight near the axes.**
  - A recomputed integer above the printed one, as here, is not evidence against the table unless the excess beats the
    inflation. Here it does not: the inflation is 1.5 × 10⁻³ u and the excess is 4.4 × 10⁻⁴ u.
  - The reverse error is invisible to it: a printed integer one above the smallest whose float value sits just above an
    integer.
- I closed that gap with an exact recomputation (checks/batch.py, work/batch_out.tsv). It covers every entry whose
  float value lies less than 10⁻³ u (first kind; 20 entries) or 5 × 10⁻³ u (second kind; 80 entries) above an integer.
  **All 100 agree with the printed table**, (3, 9, 27) included.
- A sample of 128 near-axis points per kind (r ∈ {0, 1, 26, 27}; checks/inflation.py, work/inflation.txt) puts the float
  inflation at no more than:
  - 2.6 × 10⁻³ u in the second kind, the largest at (0, 9, 27);
  - 6 × 10⁻⁹ u in the first kind.
- No near-axis second-kind entry dominated by a component other than f_ll has its float value in [5 × 10⁻³, 3 × 10⁻²) u
  above an integer.
- So, measured exactly, I find no entry of the table that the rules contradict. The "one exception" is the check's,
  not the table's.

**6. The patch.**

- Mechanically it is clean:
  - its old string occurs once (96-tables.md:13153);
  - the new line has 118 characters;
  - chkpatch.py says OK;
  - assemble.py --check (0 problems) and lint.py --chapters (0 hits) pass on a copy of P/ with it applied, and on an
    unpatched copy.
- It is refuted on substance, so it is not kept. RR67/patches.final.json is `[]`, and chkpatch.py on it says 0 patches,
  0 bad.

### Own findings

None graded. I looked at the twenty lines around 13153 and at the statements the finding cites: the preamble
4874–4883, the table object 12476–12479, def:tl5-jets, sec:tl5-formula, lem:tl5-centre and lem:tl5-jet-enclosure.
Nothing is wrong as written.

*Observation only, no patch.* At points of G next to an axis, the integers depend on how a re-checker encloses x, down
to 1.7 × 10⁻¹⁶. A float64 check will report spurious excesses exactly as this one did. If the author wants to forestall
that, one sentence in rem:tl5-how-checked could say that x_r and ξ are exact reals and must be enclosed far more
tightly than float64 near x = ±1.

### Checks run (scripts in R2-AE/checks/, outputs in R2-AE/work/)

| script (md5) | what it does | output |
| --- | --- | --- |
| entry.py (2d9835a8…) | the rule at one point, with variants xfloat k, xhw h, squares-as-ranges and collected | work/entry_3_9_27.txt (3be15e7e…) |
| batch.py (bf678a49…) | exact recomputation of the 100 near-threshold entries | work/batch_out.tsv (796bf05f…) |
| inflation.py (01af7f25…) | float-x inflation at 128 near-axis points | work/inflation.txt (f504ddd8…) |

I also reran the referee's points_compare.py on their pickle, and the referee's patch went through chkpatch.py,
assemble.py --check and lint.py --chapters on copies in R2-AE/work/Pcopy and Pcopy2. Tools: python3 3.13.18 with mpmath
1.3.0 and numpy, all jobs at nice 19, one at a time.
