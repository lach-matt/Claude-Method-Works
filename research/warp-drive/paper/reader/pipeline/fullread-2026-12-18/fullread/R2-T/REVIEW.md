# R2-T — second reading of RR42

**Verdict.** RR42: **CONFIRMED.** Both findings stand at the grades given, and both patches are right. The final patch set
is the referee's patches unchanged.

| Unit | Verdict | RR42-m1 (m) | RR42-n1 (n) | Own findings |
|---|---|---|---|---|
| RR42 | CONFIRMED | CONFIRMED, grade m, patch kept as is | CONFIRMED, grade n, patch kept as is | none (M 0, m 0, n 0) |

**What was read.** The file is `chapters/71-explicit-constants.md`, md5 d20a4a1cdd862000326dafc2955ba20c, the version the
referee read. Line numbers below refer to it. I read the following myself:

- in that file:
  - sec:tr, 5749–5865;
  - lem:tr-split, lem:tr-c-v, lem:tr-small and lem:tr-large in full, 5865–6105;
  - lem:tr-slopes;
  - prop:tr-eps and prop:tr-inputs;
  - def:tr-excess, lem:tr-z3, prop:tr-lambda and the proof of thm:tr-transfer, 6250–6385;
  - prop:tr-measure, prop:tr-fail and prop:tr-mu-small;
  - prop:uc-data-order and its proof, 5614–5734;
  - thm:tr-flat and its proof, 6663–6710;
  - lem:is-reduction;
- elsewhere:
  - prop:np-10-54 and prop:s14-scalar-every-h in `33-s14-constraint-damping.md`;
  - every use of prop:uc-data-order and of its numbers, in `03-theorems.md`, `46-s27-nonlinear.md`, `63-own-data.md`,
    `90-scope.md` and the chapter itself.

**Times.** 2026-12-18, 07:24 to 07:45 UTC (both by `date -u`).

## RR42-m1 (m), 71-explicit-constants.md:6287: CONFIRMED

**The text.** "for l ≥ 123, ι_B > min(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h". It sits in the proof of lem:tr-z3 (a), in
the chain that gives the lower bound 2 + 1.4646·10⁻¹⁰ for every element of Z(h).

**The failure, recomputed independently.** The min is 2 + x − 1/100 exactly when x < 1/50. So the printed second
inequality fails exactly when κ < 1/(100h) + 7687. The cases by exact integer search:

| h | the printed chain fails for |
|---|---|
| 10⁻⁶ | 123 ≤ l ≤ 131 |
| 5·10⁻⁷ | 123 ≤ l ≤ 165 |
| 10⁻⁷ | 123 ≤ l ≤ 327 |
| h_m | 123 ≤ l ≤ 14,493 |

At l = 123 it fails at every h ≤ 10⁻⁶, as 1/(100h) ≥ 10⁴. At (l, h) = (123, h_m) the min is 1.99000073, below 2. This
agrees with the referee's figures: 2.005375 against 2.007687 at (123, 10⁻⁶), and l up to 14,493 at h_m. The step is
false as written.

**The fix: lem:tr-large (a) gives both lower bounds wherever lem:tr-z3 needs them.**

- **Its range covers lem:tr-z3's.** lem:tr-large holds for 0 < h ≤ 10⁻⁶, l ≥ 123 and x ≤ 70, which covers every (l, h)
  at which lem:tr-z3 (h ∈ [h_m, 10⁻⁶]) speaks of ι_B; ι_B is defined only for x ≤ 70 (def:tr-exceptional (b)). The
  degrees with x > 70 are covered in the same chain by (R_h).
- **The first bound: |ι_B − 2 − x| < 1/100, so ι_B > 2 + x − 1/100.** This is the Rouché argument on |s| = 1/100
  (5994–6024). I rechecked two of its rows by hand: the lower bound at [0, 1/2] is 3.836·10⁻³ and at [55, 70] is 14.45;
  the upper bound at [55, 70] is 11.82. I also rechecked:
  - the distance of the roots of 𝒬 from 2 + x: (3(1 − ϖ)y/2)^(1/2) ≥ 0.449 when non-real; (2 − x)/4 − Δ^(1/2)/4 > 0.27
    when real, as then x ≤ 0.01866 and Δ ≤ 0.775;
  - the constants 0.40392 and 26.296875.
- **The second bound: for x ≤ 1/2, ι_B ∈ (2 + x/2, 2 + 3x/2).** On |s| = x/2:
  - |𝒬| ≥ 3(1 − ϖ)y − x ≥ 0.3885, as |(x − 2)s| + 2|s|² = x there;
  - |U| ≥ 0.194x and e|F| < 0.0025x;
  - the one root in |s| < x/2 is the root in |s| < 1/100, by nesting.
  
  Both sides scale with x, so this holds down to the smallest x (7.3·10⁻⁷ at (123, h_m)).
- **Above x = 1/2 the max is the first bound.** For x > 1/2, 2 + x − 1/100 > 2 + x/2, so the max is 2 + x − 1/100.

So ι_B > max(2 + x/2, 2 + x − 1/100) at every (l, h) concerned. The max is at least 2 + x/2 ≥ 2 + 7687.5h, as
κ ≥ 123·125 = 15375.

**Orientation: the root itself.** This is a computation, not a proof. I built P_l from the printed split U + eF, checked
the transcription by P_1(2) = 0 at three values of h, and located ι_B by exact-rational bisection on [2 + x − 1/100,
2 + x + 1/100]. That was done at 53 points (l, h), with l from 123 to 10⁵ and h from h_m to 10⁻⁶, including the 34 at
which the printed chain fails. At every point:

- ι_B exceeds both the max and 2 + 7687h;
- for x ≤ 1/2, ι_B lies in (2 + x/2, 2 + 3x/2).

In fact |ι_B − 2 − x| < 6·10⁻⁴x at all 53 points. The statement of lem:tr-z3 (a) is true; only the step is wrong.

**The grade: m is right.** No result breaks. The statement holds, the repair is one word, and the cited lemma already
contains what the repair needs. The same bound is stated correctly in prop:tr-eps (a) at 6164–6166: "ι_B ∈ (2 + x/2,
2.031), with x/2 = hκ/2 ≥ 7687h".

**Downstream.** The statement of lem:tr-z3 (a) does not change; only its proof does. It is used at:

- prop:tr-lambda (a), 6322 and 6329;
- prop:tr-lambda (b), (c), 6333 and 6339, through (b);
- the proof of thm:tr-transfer (iii), 6358;
- sec:tr-flat, 6577, 6585, 6588, 6618–6625 and 6649.

Every one takes the statement (Re > 2 + 1.4646·10⁻¹⁰, no real part in [3, 3 + ε_Υ), non-real roots above 2.1) or (b),
never the intermediate bound 2 + 7687h. The least of the lower bounds is still the one of ι₂(h). I checked that
(40/13)h_m(1 − 5·10⁴h_m) = 1.4646119·10⁻¹⁰ > 1.4646·10⁻¹⁰, and that 40/13 < 3.1 < 7687, so nothing changes. No other
place in the chapters uses min(2 + x/2, ·); grep for "2 + x/2" and "7687" finds 5995, 6164–6166, 6287, 6296, 6449 and
6735, all of them correct except 6287.

**The patch.** "ι_B > min(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h" becomes "ι_B > max(2 + x/2, 2 + x − 1/100) ≥ 2 + 7687h".

- Its old text occurs once.
- The line keeps its length, 117 characters.
- It has no names or code.
- It is correct and complete. The reader who checks the max against lem:tr-large (a) has both bounds for x ≤ 1/2, and
  for x > 1/2 the max is the bound the lemma gives.

**A local look, 6267–6307 and lem:tr-large (a): nothing new.** I rechecked the following:

- in lem:tr-z3 (a), the case split at |ι − 1| = 50;
- "Re ι ≥ 2" for hκ > 70, which is prop:s14-scalar-every-h: no root in [−1/(2h), 2) except 2 at l = 1;
- Re ι_P ∈ [3, 3 + ε_Υ) ⇒ h ∈ 𝖩, by def:tr-exceptional (c) with n = 3, l ≥ 143;
- Re ι_P > a − ϱ ≥ 2.45 at h ≥ h_m;
- in (b), the thresholds x < 1.01 and x < 11/15 (a − 1/20 = 3 + 3(x − 11/15)/4);
- the counts 425 and 426 = 1 + 2 + 3·141;
- the monotonicity of g_B and g_P, the comparison of the sum with ∫ g(ht²) dt, and the count "fewer than (c/h)^(1/2)
  degrees";
- 0.626246 + 2·0.138158 = 0.902562 < 0.90257 and 1.01^(1/2) + 2(11/15)^(1/2) = 2.717685 < 2.7177;
- in def:tr-excess and prop:tr-lambda (c):
  - the shift 1.69·10⁻⁶ > 𝔡₀ + 𝔡₁;
  - 3.39·10⁻⁶;
  - 426.0015 + 0.90258h^(−1/2);
  - 4.961·10¹⁴ and 1.0155·10¹².

All right.

## RR42-n1 (n), 71-explicit-constants.md:5635–5641: CONFIRMED

**The finding.** After "L_P ≤ 39 in the class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½", statement (d) gives
K ≤ 22D_NM + 345, d_1 ≤ 22D_NM + 331 and N ≤ 22D_NM + 348 with no class named. They hold in the first class only. The
integers come from L_P ≤ 39:

- K = 22d + 306 + L_P (eq:uc-data-order, defined in (b) for the class of eq:vii-0-1);
- d_1 = K − 14 and N = K + 3;
- the proof at 5725 writes K = 22d + 306 + L_P ≤ 22d + 345.

In ℰ_0^½ the proof itself gives d_1 ≤ 22d + 336 (5730). There k1 = d_1 + 4 ≤ 22D_NM + 340 is what the statement prints
next, so the unscoped d_1 ≤ 22D_NM + 331 is not proved in that class. The order in that class is K*(a, M, k1) of (c),
bounded separately. I recomputed with exact integers:

- 22D_NM = …159,980;
- 22D_NM + 345 = the printed …160,325 < 3.13622·10³⁹;
- 22D_b + 345 = …263,105 < 1.5682·10³⁹;
- 22 · 1.40639·10²⁰ = 3.094058·10²¹;
- the K* bounds 3.93435·10⁷⁹ and 1.27642·10⁴³, from k̄ = 22D_NM + 340.

**The grade: n.** The scope is recoverable: K and N exist only in the first class, and the next sentence opens "In the
class ℰ_0^½" and gives 340 = 336 + 4. No use reads the bound in the wrong class. It is close to m, since read in ℰ_0^½
the d_1 bound would be unproved, but no reader is forced into that reading.

**The later uses: all in the first class.** The referee names thm:tr-flat (6675, 6708) as "the one later use"; there are
more, all of K < 3.13622·10³⁹ for the approximant of thm:settling (K = d_1 + 14, L_P ≤ 43):

- `03-theorems.md`:313–318;
- `71-explicit-constants.md`:41–45;
- `90-scope.md`:78–80.

The class-ℰ_0^½ uses take only (c) and L_P ≤ 48 (`63-own-data.md`:66–70 and 296–298, `90-scope.md`:150–152,
`46-s27-nonlinear.md`:1608–1610), not the (d) bounds. No use of d_1 ≤ 22D_NM + 331 or N ≤ 22D_NM + 348 exists outside
(d). Nothing changes.

**The patch.** "… ℰ_0^½. With D_NM of [[thm:uc-integer]]," becomes "… ℰ_0^½. In the first class, with D_NM of
[[thm:uc-integer]],".

- Its old text occurs once, on line 5636 (the paragraph begins on 5635).
- The new line has 109 characters.
- Its references resolve.
- It changes nothing else. The following sentence ("For the fixed seminorms …, K < 1.5682·10³⁹; and K > 22d …") still
  reads as the first class, before the explicit "In the class ℰ_0^½".

The proof of (d) at 5724–5725 has the same unscoped "K = 22d + 306 + L_P ≤ 22d + 345" right after "L_P ≤ 39, resp. 44".
It is recoverable in the same way, because K is the first class's, and I leave it unpatched.

## Patches

| Patch | Old text occurs | New line ≤ 120 | No names or code | References resolve |
|---|---|---|---|---|
| RR42-m1 | once, line 6287 | 117 | yes | yes |
| RR42-n1 | once, line 5636 | 109 | yes | yes |

**Runs on temporary copies, never on P.** The copies are under `S/fullread/R2-T/tmp/`: chapters, `assemble.py`, `lint.py`
and `OUTLINE.md`. On each, `assemble.py --check` and `lint.py --chapters` were run:

| Copy | What was applied | assemble.py --check | lint.py --chapters |
|---|---|---|---|
| base | nothing | 5511 labels, 0 problems, exit 0 | 0 hits, exit 0 |
| patched-ref | RR42 patches.json | 0 problems, exit 0 | 0 hits, exit 0 |
| patched-final | RR42 patches.final.json | 0 problems, exit 0 | 0 hits, exit 0 |
| combined | RR41 patches.json, then R2-M xunit.json (snapshot md5 b5cadc0d57b5475a1577d6f0dc0ea45a, written 07:32 UTC), then RR42 patches.final.json | 0 problems, exit 0 | 0 hits, exit 0 |

On the combined copy every old text occurred once at the time it was applied.

**No overlap with the other patches.** The RR42 patches sit at lines 5636 and 6287:

- RR41's are at 3728 and 3987;
- the cross-unit RR26-x7 is at 2486–2489;
- RR26-x1 to x6 are in other files.

The diff of patched-final against base is the two one-line changes only.

**The final patch set.** `S/fullread/RR42/patches.final.json` holds the referee's two patches unchanged. It is
byte-identical to `patches.json`, md5 89a5e12b1769ea7263579e5a9c7ddf19. I added nothing and refuted nothing.

## The referee's checks

All were run with Python 3.13.18, sympy 1.14.0 and mpmath 1.3.0, at nice 19, one at a time.

| Check | Result | Does it test what it claims? |
|---|---|---|
| c07_iotaB_bound.py, the evidence for m1 | runs; 9 of 15 samples fail the printed chain; the max asserts pass | It is exact and can fail: it asserts the repaired chain at each sample. It does not test that ι_B exceeds the bounds, which it takes from lem:tr-large (a), and its general statement is a hand argument. Adequate for the finding. My r2_01 adds the exact failure set and the root itself. |
| c01_split.py | runs; every identity prints 0 except two | Two lines print residuals that are not 0, though the findings say "All zero": "𝒬 = 2(ι − a)² − Δ/8" prints −2ϖy + 2x, and "U(a) = (2 − x)Δ/32" prints −ϖxy/2 + ϖy + x²/2 − x. Both vanish under x = ϖy, which I checked with sympy. The paper is right; the script omits that substitution for those two lines. |
| c02_majorants.py, c02b_c0.py, c03_large_c.py | 0 BAD; c₀ = 4646945.957 < 4,646,946 | Compare exact values with the printed bounds, so they can fail. |
| c04_counts.py, c05_flat.py | no BAD, no failure | Compare exact values with the printed bounds, so they can fail. |
| c06_linear.py | all True | Compares with the printed bounds, so it can fail. |

c01 to c06 concern the referee's "found right" list, not the two findings.

## My checks

| Script | md5 | What it does |
|---|---|---|
| `S/fullread/R2-T/checks/r2_01_iotaB.py` | 62eddda858cede07ef7328c6b9e1c5ae | Exact rationals. The failure set of the printed min-chain at four values of h. P_l from the printed split, checked by P_1(2) = 0. ι_B by bisection at 53 points against max(2 + x/2, 2 + x − 1/100), 2 + 7687h and (2 + x/2, 2 + 3x/2). Orientation only for the root locations. |
| `S/fullread/R2-T/checks/r2_02_orders.py` | 38adbf54a95234b64d8b42e7b208ca3d | Exact integers. The constants 345, 331, 348 (first class) and 336, 340 (ℰ_0^½), 22D_NM + 345 equal to the printed integer, and the K* upper bound. |
| `S/fullread/R2-T/checks/apply_patches.py` | 69906060239e93f6753c838ffc6c3a52 | Applies patch lists to a copy, asserting that each old text occurs once and that new lines are at most 120 characters. |

I also checked by hand with exact integers the 1.5682·10³⁹, 3.094058·10²¹, 9.83587336·10⁷⁸ and 1.27642·10⁴³ of (d).
