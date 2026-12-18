# R-RIG-AUD1: an adversarial reading of RIG-COND's Λ^R_0 enclosures and RIG-S2's closed-form thresholds

Reader: RIG-AUD1 (independent). Date: 2026-12-05.
Everything I ran is under `$S/aud1/` (S = the session scratchpad). I edited no repository file and nothing under
`rig2/`, `rig3c/`, `rig3f/` or `rig4l/`: the code under audit was copied unchanged to `aud1/orig/`, and every patch was
made in a separate copy, `aud1/run_patched/`. Every job ran under `nice -n 19` with autogroup 10 and
`OPENBLAS_NUM_THREADS=1`, one job at a time, each under 3 GB.

Labels: **demonstrated** means a test I wrote shows it, and the test is named. **Deduced** means an argument given
here. **Checked** means I read the code or the text and found it right.

## Verdicts

| claim | verdict |
|---|---|
| Λ^R_0 (1, D_A) ∈ [4.08643, 4.09409] | **CONFIRMED-WITH-FIXES** (M1, M2). Patched rerun: [4.086425175804162, 4.0940899094718874], bit-identical to the record |
| Λ^R_0 (2, D_A) ∈ [3.93307, 3.97215] | **CONFIRMED-WITH-FIXES** (M1, M2). Original rerun bit-identical to the record. Patched: U +1 ulp (3.9721457522497166) |
| Λ^R_0 (1, D*) ∈ [17.0926, 17.1236] | **CONFIRMED-WITH-FIXES** (M1, M2 including D*'s t_end sliver). Patched: L unchanged, U 17.12363321 → 17.12363474 (+8.9·10⁻⁸ relative) |
| Λ^R_0 (2, D*) ∈ [20.5382, 20.6755] | **CONFIRMED-WITH-FIXES** (M1, M2). Patched: L unchanged, U 20.67545157 → 20.67545366 (+1.0·10⁻⁷ relative) |
| RIG-S2 thresholds, D_A (u* = −2, c_* = 3/8) | **CONFIRMED**: exact rational recomputation agrees with `thresholds.json` to every printed digit |
| RIG-S2 thresholds, D* (u* = −11/10, c_* = 21/242) | **CONFIRMED-WITH-FIXES**: `thresholds.py` evaluates c at float(−1.1), not −11/10. Its "proved" balls for c_* and for the caps exclude the true values (lower ends 3.3–8.3·10⁻¹⁶ relative too high), and the binding term is ϑ₁'s in its output where it is ϑ₂'s at the true u*. The fix moves the D* caps by −3.3 and −3.4·10⁻¹⁶ relative and changes no admissibility verdict (§5) |

Nothing here is major. No claimed enclosure is refuted, and every printed enclosure survives the patched reruns.
- Every hole I found is about 10⁻¹⁵ relative, or a sliver of width 10⁻¹⁵ in u.
- Every patch I tested leaves the printed digits where they are.

## 1. Findings, ranked

### Major

None.

### Minor

**M1. `tmk.TMK.__mul__` is not outward at K = 3, the order of the proved runs (demonstrated).**
`tmk.py:69` (`S()`), `tmk.py:77` (`Adeg()`), `tmk.py:172–173`.
- `S()` and `Adeg()` are float sums of up to KC = C(K+3, 3) coefficients over axis 0. numpy adds those rows one after
  another, so a sum can fall short of the exact one by (KC − 1)U relative.
- `__mul__` uses those sums unrounded. Its `_up(r, pmax + 12)` (20U at K = 3, 24U at K = 4) does not cover that
  shortfall together with the roundings of `Sb + b.rad` and of `_up` itself.
- RIG-COND §7 fixed exactly this for `spread()`, but not for the sums inside `__mul__`.
- **Demonstration** (`aud1/tests/test_tmk_mul.py`, exact rationals):
  - Take a = a pure radius A (all coefficients 0), and b = 1 + Σ (KC − 1 coefficients equal to U), with radius U.
  - Then f = A·(b_poly + U) belongs to a·b, and f(1,1,1) = A(1 + KC·U).
  - The computed product has zero polynomial part, and its radius is short of f(1,1,1):
    - by **0.61 U relative at K = 3** (A = 1.03125 − 6U);
    - by **11.7 U at K = 4**.
  - So the product does not contain f. Containment fails.
- **Fix, tested:** round `S()` and `Adeg()` up as `spread()` already is, by the factor (1 + 2(KC + 1)U) and + ETA
  (`aud1/run_patched/tmk.py`). With it the same instances are contained, with margins of 43U (K = 3) and 60U (K = 4).
- Effect on the enclosures: §4. K = 4 enters only RIG-COND's width table, which is not a proved claim.

**M2. The branch and bound does not cover all of D^κ: two slivers (deduced exactly; patched and rerun).**
`bnbfull.py:95` (t-grid starts at −1.0) and `bnbfull.py:33` (D*'s t_end = 1.0).
- The chart uses the binary64 constants a, xa, h of `Chart(−10, −1.1, 0.5, 3.5)`, taken as exact.
- At t = −1 it gives u = −10 + 1.0518·10⁻¹⁵, so u ∈ [−10, −10 + 1.05·10⁻¹⁵) is never covered. This holds in all four
  cases.
- At t = 1 it gives u = −11/10 − 7.44·10⁻¹⁷.
  - In D*, points with u ∈ (−11/10 − 7.4·10⁻¹⁷, −11/10] and v near ½ lie in D^κ (τ₁ ≤ u* there).
  - They are never covered.
- D_A is fine at its upper end: t_end = t(−2)↑ is snapped up to the 2⁻²⁴ grid.
- |R̂| is continuous, so the slivers cannot change the supremum by more than about 10⁻¹⁵ relative. They are still
  outside what was proved.
- **Fix, tested** (`aud1/run_patched/bnbfull.py`), with both ends computed in ball arithmetic:
  - start the t-grid at T_START = ⌊t(−10)⌋ on the 2⁻²⁴ grid;
  - in D*, end it at ⌈t(−11/10)⌉ on that grid, with 0.1 enclosed by a ball.
- Moved numbers: §4.

**M3. RIG-S2's D* thresholds are computed at u* = float(−1.1), not at −11/10 (demonstrated).**
`rig2/thresholds.py:11` (`c(u) = … arb(u)`) with the CASES keys −1.1.
- arb(−1.1) is the dyadic −1.100000000000000088…, so c_* comes out as 0.0867768595041323032 instead of
  21/242 = 0.0867768595041322338.
- **The "proved" ball for c_* excludes 21/242.** Its lower end is 7.18·10⁻¹⁷ too high (8.3·10⁻¹⁶ relative).
- **The "proved" D* caps exceed the true caps:**
  - by 5.70·10⁻²⁰ for seed 1 (3.3·10⁻¹⁶ relative);
  - by 1.79·10⁻²⁰ for seed 2 (3.4·10⁻¹⁶ relative);
  - at both levels.
- **The binding term flips:**
  - In `thresholds.json` every D* row has term1 < term2, by 7.0·10⁻²⁰ and 2.3·10⁻²⁰. So the cap is reached through
    the **ϑ₁** term.
  - At u* = −11/10 the order reverses (term1 − term2 = +6.3·10⁻²⁰ and +1.7·10⁻²⁰), and the cap is reached through the
    **ϑ₂** term.
  - So RIG-S2's sentence "the cap … is 𝔰_(θ,Θ), through its ϑ₂ term, in every case" is true of the exact values but
    not of its own program's output.
- **Demonstration:** `aud1/tests/thr_exact.py` recomputes every case-level in exact rationals (`fractions.Fraction`),
  once at u* = −2 or −11/10 and once at u* = float(−1.1).
- **Fix:** `c(arb(-11)/10)`.
  - Exact D* caps: **1.735535883185362319·10⁻⁴** (seed 1) and **5.206607649556086142·10⁻⁵** (seed 2), against the
    json's 1.7355358831853629·10⁻⁴ and 5.206607649556088·10⁻⁵.
  - No admissibility verdict changes (§5).
- The branch and bound is not affected: `bnbfull.py` brackets u* by US_LO/US_HI = −1.1 ∓ 4.5·10⁻¹⁶, which contains
  −11/10.

### Nits

**N1. Log-series coefficients taken as exact** (`tmk.py:235`, `bjet.py:142`). `co.append(t * ((-1.0)**(k+1)/k))` puts
fl(1/3) into a Ball product as if exact.
- At K = 3 this is on the claimed path: `t_of_u_jet` → `BJet.log` (N = 2) → `TMK.log`.
- Deduced harmless. The error is ≤ (U/2)|co₃|, and it is absorbed by the (pmax + 2)·2U·Sa·Sb slack of the first Horner
  product in `_series`. That slack exceeds the coefficient-rounding error by ≥ (pmax + 4)U·S_D·|co₃|.
- `bjet.py`'s instance is reached only at N ≥ 3, which is never used.
- Fix in `run_patched`: multiply by `Ball(±1/k, 2U/k)`.

**N2. `TMK.exp` (`tmk.py:225`) and `TMK.sinh` (`tmk.py:260`)** take exp or cosh of the hull end, which is rounded to
nearest, not up.
- The remainder bound can be short by up to |hi|·U relative.
- That shortfall is absorbed by `_up(p.rad + remainder, 4)` whenever p.rad ≫ remainder, which holds on every cell.
- Not demonstrable. Fix in `run_patched`.

**N3. `Ball.exp` (`ball.py:154`) and `Ball.sinh` (`ball.py:186`).**
- `exp` does not count expm1's own libm error. Under the file's stated model (libm to 4 ulp) the first term can be about
  3U short.
- In `sinh`, cosh's argument |mid| + rad is rounded to nearest.
- With glibc, whose exp, expm1 and cosh are within 1 ulp, at least 3 ulp of the LIB allowance go unused. So neither is
  demonstrable.
- Fix in `run_patched`.

**N4. `cells.Background.enclose` (`cells.py:122–126`) and `enclose_tm` (`cells.py:208–213`)** form
`rest = tot − |c0.mid|` by a float subtraction, and the error budget `(cnt + 6)U` does not cover a cancellation there.
- Neither is on the branch-and-bound path. They serve point evaluations (cnt = 1, safe) and natural-extension widths.
- Recommended: sum over m ≠ 0 directly. No fix tested.

**N5. The setting.** κ = κ′ = 0.01 is the program's value (S-RIG l.155, G0x), not the chapter's: def:tl5-wg-domains
(87:2110) leaves κ, κ′ ∈ (0, 1/4] free.
- v* = 7/2 is the chapter's (87:3116; P-APPC2 eq:appc-regions).
- The definition's two conditions hold:
  - κ′(v* − ½) = 0.03 < u* + 10 = 8 or 8.9;
  - κ(u* + 10) = 0.08 or 0.089 < v* − ½ = 3.
- The enclosures are therefore Λ^R_0 for that choice. The report should label them so; this is not a defect.

## 2. Check 3: the closed form is |R̂| (numerical agreement, not symbolic equality)

The second system is the Wolfram connector (Wolfram 15). The derivation is independent of symR/rfrm:
- the metric eq:tl5-metric is built from five polynomial fields in (u, v, x, φ₁, φ₂);
- second-kind Christoffels come from g, ∂g and ∂²g;
- their derivatives come through ∂(g⁻¹) = −g⁻¹(∂g)g⁻¹;
- R^a_bcd = ∂_cΓ^a_db − ∂_dΓ^a_cb + ΓΓ − ΓΓ, lowered with g;
- the contraction is with k⁻¹ = g⁻¹ + 2E₀⊗E₀, with E₀ = T/|T| and T = ê₄ + cê₃ as in 87:2023.

The fields are 6 random quadratic sets with rational coefficients, each at 7 rational points. Five points per set are
generic; two are at 10⁻¹² from an axis, (−2, 1.7, 1 − 10⁻¹²) and (−11/10, 1.8, −1 + 10⁻¹²). Precision was 120 digits.

On the other side, rfrm.comps with rnew's weights was evaluated in mpmath at 80 digits, with exact derivatives of the
same polynomials (`aud1/symchk/`).

**All 42 values of |R̂|² agree to all 40 printed digits (relative difference 0 at that print).** This is numerical
agreement at 40 digits on 42 random points, not a symbolic identity. It also settles that JNAMES's lack of W_uu, W_vv
and s_uu is harmless: those jets do not enter |R̂|.

## 3. Checks 1, 2 and 4: rounding, the background on cells, branch and bound

**Rounding** (check 1): read line by line.
- `ball.py`: add, mul, recip, div, exp, log, sqrt, pow, sinh, arsinh, sum, einsum, segsum and hull. Only N3 was found.
- `tmk.py`: M1, N1, N2. The `_lin`, `einsum` and `segsum` budgets are right (deduced).
- `bjet.py`: N1 only. Chart composition by Faà di Bruno is checked.
- `cells3.py`, `rnew.py`:
  - `rnorm_bounds`' 19-term sum is rounded up by 42U, which covers the 18U of the sum;
  - its sqrt is rounded outward;
  - its lower end is max(S.lower, 0).

**The background on cells** (check 2):
- `remat` re-expands T_i(c + rτ) exactly in arb (300 bits), truncates at M = (8, 8, 7) and adds the tail to the m = 0
  radius.
- Derivatives are `chebder` of the global series, re-expanded with their own tails. A truncated local expansion is never
  differentiated.
- `a2ball` rounds outward.
- The tail as an m = 0 radius is valid pointwise in τ, and therefore as a TMK remainder.
- Binary64 conversion: the npz coefficients are stored as float64 (checked) and taken as exact dyadics. There is no
  conversion error, and the claim is about that polynomial, which is G0's approximant.
- Cover:
  - σ ↔ v (v = 3σ/2 + 2) is exact on [−1, 1] ↔ [½, 7/2];
  - every x-range closes at ±1;
  - t has the slivers of M2.

**Branch and bound** (check 4), checked:
- The D^κ filter is right. It drops a cell when τ₁ > US_HI or τ₂ > v* at the cell's lower corner, and τ₁ and τ₂
  increase in t and σ.
- `sure` (the lower corner in D^κ, with u ≤ US_LO) correctly licenses the cell's lower bound.
- The upper bound is the maximum over **all** kept cells, not only the hot ones, and x = ±1 is in every x-range.
- No cell failed in any run.
- `KAP = Ball(0.01, 2·10⁻¹⁸)` contains 1/100 (float 0.01 is 1/100 + 2.1·10⁻¹⁹), and `VSTAR = 3.5` is exact.
  `US_LO`/`US_HI` bracket −11/10 in D*, and −2 is exact in D_A.
- The S³ fibre reduces to x: ∂_φ₁ and ∂_φ₂ are Killing for ĝ and the frame is invariant, so |R̂| depends on (u, v, x)
  only.
- **The lower bounds are attained in D^κ** (`aud1/chk_lower.py`, independent evaluator `aud1/indep.py`: numpy
  Chebyshev fields, the chain rule by hand, rfrm's Wolfram-checked algebra, mpmath at 50 digits):

| case | point (u, v, x) | τ₁ − u* | τ₂ − v* | \|R̂\| (mpmath, 50 digits) | claimed L |
|---|---|---|---|---|---|
| (1, D_A) | (−2.01344733, 1.84472656, −0.99804688) | −6.2·10⁻⁸ | −1.58 | 4.0864251758079616 | 4.086425175804162 |
| (2, D_A) | (−2.01447271, 1.94726563, 0.93359375) | −5.2·10⁻⁸ | −1.47 | 3.9330716208448227 | 3.933071620843434 |
| (1, D*) | (−1.11185792, 1.68579102, −0.99951172) | −9.9·10⁻⁹ | −1.73 | 17.092576079116266 | 17.092576079096624 |
| (2, D*) | (−1.11385742, 1.88574219, 0.99804688) | −1.2·10⁻⁹ | −1.53 | 20.538236580004320 | 20.538236579996717 |

Each L lies below the true value by 3.5·10⁻¹³ to 1.2·10⁻¹² relative, which is the thin ball's width, and each point
is inside D^κ.

**Independent search for the maximum** (`aud1/sample.py`):
- a float grid over D^κ (61 t-uniform values of u × 31 of v × 33 of x, including ±1);
- a grid on the face τ₁ = u* (121 values of v × 65 of x, keeping those with τ₂ ≤ v*);
- SLSQP under both constraints from the best points.

The local maxima were pulled back onto τ₁ ≤ u*; SLSQP left them outside by 3·10⁻¹⁵ to 2·10⁻⁹. Each was re-evaluated
there (`aud1/proj.py`):

| case | float max of \|R̂\| on D^κ (local, SLSQP) | at (u, v, x) | claimed [L, U] | inside? | (max − L)/L | (U − max)/max |
|---|---|---|---|---|---|---|
| (1, D_A) | 4.088063561 | (−2.0134684, 1.8468413, −1) | [4.08643, 4.09409] | yes | 4.0·10⁻⁴ | 1.5·10⁻³ |
| (2, D_A) | 3.935269540 | (−2.0145304, 1.9530360, 0.9298690) | [3.93307, 3.97215] | yes | 5.6·10⁻⁴ | 9.4·10⁻³ |
| (1, D*) | 17.098979200 | (−1.1118925, 1.6892514, −1) | [17.0926, 17.1236] | yes | 3.7·10⁻⁴ | 1.4·10⁻³ |
| (2, D*) | 20.567784983 | (−1.1138316, 1.8831616, +1) | [20.5382, 20.6755] | yes | 1.4·10⁻³ | 5.2·10⁻³ |

- In every case the maximum lies on the face τ₁ = u*, where RIG-COND localises it.
- In three cases it lies **on an axis** (x = ±1 exactly). The branch and bound covers that, since every x-range closes
  at ±1.
- RIG-COND's lower-bound points sit near those axes, not on them. L could therefore be raised, to about 4.0880, 17.0989
  and 20.5677 (computed; not proved here).
- The search is computed, not proved. Its use is to test the proved enclosures from outside, and none is contradicted.

## 4. Check 6: the rerun, and the rerun with the holes patched

**The rerun reproduced the record exactly.** I reran the cheapest case,
`bnbfull.py 2 A 3 8 16 16 0.01 14 dk`, unchanged from `aud1/run_orig/` (`run_2A.log`):
- level by level it matched the record: 2,048 → 3,396 cells computed, 244 dropped, 0 failed, 5 levels;
- the result was **[3.9330716208434344, 3.972145752249716]**, bit-identical to `rig3c/bnbfull_s2_A_K3_dk.json`;
- it took 130 s here against the record's 84 s, on a shared machine.

**Patched rerun.** `aud1/run_patched/` applies M1 (`S()` and `Adeg()` rounded up), M2 (the t-grid from
T_START = −1 − 2⁻²⁴ in every case, and in D* to t_end = 1 + 2⁻²⁴) and N1–N3. I checked the new ends in mpmath with the
chart's float constants:
- u(T_START) = −10 − 1.2·10⁻⁶ ≤ −10;
- u(1 + 2⁻²⁴) = −11/10 + 1.3·10⁻⁸ ≥ −11/10.

I ran all four claimed cases patched, one at a time:

| case | record [L, U] | patched [L, U] | L moves | U moves | cells |
|---|---|---|---|---|---|
| (1, D_A), TOL 0.2 % | [4.086425175804162, 4.0940899094718874] | [4.086425175804162, 4.0940899094718874] | 0 | 0 (bit-identical) | 2,824 → 2,824 |
| (2, D_A) | [3.9330716208434344, 3.972145752249716] | [3.9330716208434344, 3.9721457522497166] | 0 | +1 ulp (1.1·10⁻¹⁶ relative) | 3,396 → 3,396 |
| (1, D*), TOL 0.2 % | [17.092576079096624, 17.12363321387851] | [17.092576079096624, 17.123634740015117] | 0 | +8.9·10⁻⁸ relative | 6,358 → 6,358 |
| (2, D*) | [20.538236579996717, 20.67545156596435] | [20.538236579996717, 20.67545366327428] | 0 | +1.0·10⁻⁷ relative | 4,406 → 4,406 |

**The claimed enclosures stand at their printed digits:** [4.08643, 4.09409], [3.93307, 3.97215], [17.0926, 17.1236]
and [20.5382, 20.6755].
- The two D* uppers move in the eighth digit. The cause is that the level-0 t-cells are slightly wider once the range is
  [−1 − 2⁻²⁴, 1 + 2⁻²⁴]; the roundings do not change them (deduced: in D_A, where the grid barely changes, the patched
  run moves U by one ulp at most).
- No cell failed in any patched run.

## 5. Check 5: RIG-S2's caps recomputed

Recomputed independently in exact rational arithmetic (`aud1/tests/thr_exact.py`), with G0x's floats taken as exact
dyadics, as RIG-S2 takes them, and κ = κ′ = κ_m = 1/100:
- c_* = c(u*) by definition (87:4568), and c_* is the minimum of c on [−10, u*]: c(−2) = **3/8**, c(−11/10) =
  **21/242** and c(−10) = 99/200.
- The cap is min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)), as eq:tl5-hftheta-s1 (def:tl5-hftheta-constants) and lem:tl5-hfxi-theta
  state it.
- 𝔰_(θ,Θ) = min(ϑ₁ m₁, ϑ₂ m₂) (lem:tl5-hftheta-quasi (c), 87:9679):
  - the first function falls in c for c > κ′ (derivative 2κ′(κ′² − c²)/(c² + κ′²)²), so m₁ is its value at c(−10);
  - the second rises for κc < 1, so m₂ is its value at c_*;
  - the script asserts c_* > κ′ and κc(−10) < 1.
- c is evaluated at u* = −2, **not at −2.0228**.

| case-level | exact cap (binding term) | thresholds.json cap | G0x 𝔰₁ against the exact cap |
|---|---|---|---|
| 4, (1, D_A) | 7.49989453273313365·10⁻⁵ (ϑ₂) | identical | below, by 4.97·10⁻⁶ |
| 4, (2, D_A) | 2.24996835981994016·10⁻⁵ (ϑ₂) | identical | below, by 8.32·10⁻⁶ |
| 6, (1, D_A) | 2.24996835981993983·10⁻⁴ (ϑ₂) | identical | **above, by 1.68·10⁻⁶ (0.74 %)**, as RIG-S2 says |
| 6, (2, D_A) | 2.24996835981993983·10⁻⁴ (ϑ₂) | identical | below |
| 4, (1, D*) | 1.735535883185362319·10⁻⁴ (ϑ₂) | 1.7355358831853629·10⁻⁴ (ϑ₁): 3.3·10⁻¹⁶ too high | above, by 8.4·10⁻²⁰. RIG-S2 flags it and recommends 1.7355358·10⁻⁴, which is below the exact cap |
| 4, (2, D*) | 5.206607649556086142·10⁻⁵ (ϑ₂) | 5.206607649556088·10⁻⁵ (ϑ₁): 3.4·10⁻¹⁶ too high | below, by 2.86·10⁻⁶ |
| 6, (1, D*) | 1.735535883185362319·10⁻⁴ (ϑ₂) | as at level 4 | below, by 3.53·10⁻⁵ |
| 6, (2, D*) | 5.206607649556086142·10⁻⁵ (ϑ₂) | as at level 4 | below, by 1.82·10⁻⁵ |

So the D_A caps are confirmed to every digit, and the D* caps need M3's fix, which moves them by −3.3 and −3.4·10⁻¹⁶
relative.
- Neither 𝔰_♭ nor c_*κ_m/2 binds anywhere. c_*κ_m/2 = 1.875·10⁻³ (D_A) and 4.339·10⁻⁴ (D*).
- RIG-S2's admissibility verdicts all stand.

## 6. Files

| file | what it is |
|---|---|
| `aud1/orig/` | the audited code, copied unchanged from rig3c |
| `aud1/run_patched/` | the same code with M1, M2 and N1–N3 patched (each change marked `RIG-AUD1`) |
| `aud1/tests/test_tmk_mul.py` | M1's demonstration (argument: `orig` or `run_patched`) |
| `aud1/tests/thr_exact.py` | M3 and §5, exact rationals |
| `aud1/symchk/` | check 3: `gen_cases.py`, `py_eval.py` (mpmath side), `wl*.txt` (Wolfram input and output) |
| `aud1/indep.py`, `aud1/chk_lower.py`, `aud1/sample.py`, `aud1/sample_*.log` | the independent evaluator, the lower-bound check and the maximum search |
| `aud1/run_orig/`, `aud1/run_patched/` (`*.json`, `*.log`) | the reruns of §4 |
