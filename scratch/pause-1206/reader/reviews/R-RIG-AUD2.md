# R-RIG-AUD2: an independent reading of RIG-FAST's fast Taylor-model engine (rig3f)

Reader: RIG-AUD2 (independent). Date: 2026-12-05.

S is the session scratchpad: `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.

**Where things ran**
- Everything I ran is under `$S/aud2/`.
- The code under review was copied unchanged to `aud2/code/`. Its md5s match `rig3f/` for tmk, ball, bjet, cells, cells3,
  rnew, rfrm, rhat and bnb_demo.
- The fixes were made in two separate copies:
  - `aud2/fix/` holds all three fixes;
  - `aud2/fixeng/` holds the engine fixes only (tmk.py and ball.py).
- `aud2/{g0, rig2, rig3c, aud1}` are symlinks, so that the code's relative paths resolve.
- I edited no repository file and nothing under `rig3f/` or any other agent's directory.

**How jobs ran**
- Every job ran under `nice -n 19`, with autogroup 10, OOM score 800 and `OPENBLAS_NUM_THREADS=1`.
- Jobs ran one at a time, each under a 3 GB address-space limit. Pilot and benchmark reruns used the builder's own
  `run.sh`.

**Platform:** numpy 2.5.3, python-flint 0.9.0, Python 3.13, scipy-openblas 0.3.34.

**Labels**
- **Demonstrated**: a test I wrote shows it, and the test is named.
- **Checked**: I read the code and found it right.

## Verdict: **CONFIRMED-WITH-FIXES**

| item | verdict |
|---|---|
| The engine's rigour under E1–E4 (tmk, ball, bjet, cells, cells3), on every path the benchmark and the pilot use | **CONFIRMED** |
| One latent hole in the engine (m1: `_spein` with a size-1 broadcast letter), reached by no caller | **fix tested** |
| Two nits in the engine (n1 is the non-finite guard) | **fix tested** |
| One hole outside the five files, on the pilot's path (m2: `rhat.py:84–85`) | **fix tested** |
| RIG-FAST's pilot interval [3.9154639074821125, 3.9914166948568863] | **true**, and reproduced bit for bit. On the pilot's own data the stated bound holds, but the proof needs m2's fix. With the fix: **[3.915463907481877, 3.991416694857126]** (−6.0·10⁻¹⁴ / +6.0·10⁻¹⁴ relative); the five printed decimals [3.91546, 3.99142] are unchanged |
| RIG-FAST's benchmark (2, D_A), the bnbfull logic run on rig3f | **bit-identical** with all fixes: the same 3,197 final cells and every bound to the last bit; interval [3.9330716208434384, 3.9721457522495087], 5.3 s CPU |
| The builder's quick selftest | 307 checks, 0 failed, both on the original copy and on the fixed one |

There are no major findings. No claimed enclosure is refuted.

## 1. Findings, ranked

### Major

None.

### Minor

**m1. `tmk.py:588–660` (`_spein`), the term-list einsum, drops the terms of a broadcast letter. Demonstrated; latent.**

How the hole arises:
- `einsum` (tmk.py:521–524) gives each letter the largest of its stored sizes, `sizes[ch] = max(...)`, which is numpy's
  broadcasting rule.
- The dense path follows numpy and broadcasts.
- `_spein` checks only that the batch prefix has equal shapes (tmk.py:602). It then builds its term list from the
  *stored* shapes (`_mkplan(ai, bi, oi, a.shape[nb:], b.shape[nb:], …)`, tmk.py:614, 663–686).
- So a letter stored with size 1 in one operand and size > 1 in the other keeps only index 0 of the larger operand.
- The radius covers only the listed terms. The enclosure is therefore wrong, and nothing at run time says so.
- `dense` is counted with the broadcast sizes, so the short list looks sparse and gets chosen.

Demonstration: `aud2/t_bcast.py`.
- Setup: A of shape (2, 3, 1) and B of shape (2, 4, 5), K = 2, coefficients in [0.5, 1], radius 0, contracted as
  `'pab,pbc->pac'`. The reference is the exact rational value of numpy's contraction at three points per entry.

| run | path chosen | containment violations | worst \|f − p\| / rad | c₀ at entry (0, 0, 0) |
|---|---|---|---|---|
| original code | term list | **30 of 90** | 5.81 | 0.652 |
| original code, dense path forced | dense | 0 of 90 | — | 2.584 (numpy: 2.584) |
| `aud2/fix/` | dense (term list declined) | 0 of 90 | — | 2.584 |

**Reach.** No caller in rig3f reaches the hole:
- `rnew` and `rfrm`, the benchmark's formula, call no `TMK.einsum`.
- `cells` and `cells3` contract Balls with `ball.einsum`, which broadcasts consistently.
- `rhat`'s einsums all have full shapes. `aud2/t_bcast_reach.py` wraps `tmk.einsum` on the pilot's box: 18 calls over 18
  specs, **0 with a broadcast letter**, 12 term-list plans.
- RIG-FAST §9 item 4 states the term list's other condition (exact zeros) but not this one.

**Fix (tested)**, inserted after tmk.py:603:
```python
    if any(d != sizes[ch] for ch, d in zip(A, a.shape)) or any(d != sizes[ch] for ch, d in zip(B, b.shape)):
        return None
```

Effect of the fix:
- t_bcast: 0 violations.
- Where no letter is broadcast, the code path is unchanged.
- Pilot (`fixeng/`): bit-identical.
- Benchmark (2, D_A): bit-identical.
- Quick selftest: passes.

**m2. `rhat.py:84–85`: the bound on |R̂| from 625 squares uses the fixed factor (1 ± 10⁻¹⁴), which E1 does not cover. In
the pilot's memory layout numpy adds the terms left to right. Demonstrated.**

Where this sits:
- `rhat.py` is not one of the five files. It is identical (md5 01c806d6…) in rig2, rig3c and rig3f, and serves the
  pilot (`bnb_demo.py`, RIG-FAST §8).
- The benchmark's branch and bound uses `rnew.rnorm_bounds`, which rounds its sum with depth n + 2 and is sound.

The lines:
```python
up[sl] = np.sqrt((a_up ** 2).sum(axis=1)) * (1 + 1e-14) + 1e-300
lo[sl] = np.sqrt((a_lo ** 2).sum(axis=1)) * (1 - 1e-14)
```

Why the factor falls short:
- E1, as RIG-FAST states it ("any order"), allows the float sum of m = 625 terms to be off by γ₆₂₅ ≈ 625 U relative, or
  about 312 U after the square root.
- 10⁻¹⁴ is about 45 U.
- This is not only a matter of E1's generality. `aud2/t_rhat_layout.py` measured `a_up = Rf.absup().reshape(n, -1)` in
  the pilot: it is **F-contiguous**, with strides (8, 8n), because the batch axis is fastest in `Rf.c`.
- `aud2/t_rhat_order.py` confirms that for this layout `.sum(axis=1)` equals the left-to-right sum, entry for entry.
  This is the mechanism of R-RIG-AUD1's M1. A C-contiguous copy would be summed pairwise.

`aud2/t_rhat.py` uses exact rationals.

Upper bound, data a = (1, 10⁻⁸ × 624):

| order | old upper | fixed upper |
|---|---|---|
| left to right (the pilot's) | **misses \|R̂\| by 2.12·10⁻¹⁴** | clear by 3.9·10⁻¹⁴ |
| numpy pairwise | clear | clear |
| BLAS dot | clear | clear |

Lower bound, data a = (1, √(1.01 U) × 624), whose left-to-right sum rounds up at every step:

| order | old lower | fixed lower |
|---|---|---|
| left to right (the pilot's) | **lies above \|R̂\| by 2.43·10⁻¹⁴** | sound |
| numpy pairwise | sound | sound |
| BLAS dot | sound | sound |

**On the pilot's own data** (`aud2/t_pilot_sums.py`: all 2,048 cells, exact rationals), the old bounds hold:
- the smallest margin of an upper bound is +9.16·10⁻¹⁵ relative;
- the smallest margin of a lower bound is +9.42·10⁻¹⁵.

So RIG-FAST's printed interval is true, but it is not proved by the argument as written.

**Fix (tested):** depth m + 2 by E1/E2, ETA by E4, and sqrt and the product within (1 + 4U):
```python
m = a_up.shape[1]; Uu = 2.0 ** -53
s_up = (a_up ** 2).sum(axis=1) * (1 + 2 * (m + 2) * Uu) + 1e-300
s_lo = np.maximum((a_lo ** 2).sum(axis=1) * (1 - 2 * (m + 2) * Uu) - 1e-300, 0.0)
up[sl] = np.sqrt(s_up) * (1 + 4 * Uu) + 1e-300
lo[sl] = np.sqrt(s_lo) * (1 - 4 * Uu)
```

Why this is sound:
- Upper: (1 − γ_m)(1 + 2(m+2)U)(1 − U) > 1.
- Lower: (1 + γ_m)(1 − 2(m+2)U)(1 + U) < 1.
- ETA covers squares that underflow, and sqrt is correctly rounded.

Effect on the pilot, measured with `bnb_demo.py 2 -0.043619990348815918 0.8660249710083008` through `run.sh`:

| code | lower | upper | rel gap | hot cells | CPU |
|---|---|---|---|---|---|
| rig3f record (RIG-FAST §8) | 3.9154639074821125 | 3.9914166948568863 | 1.94 % | 0 | 8.0 s |
| `aud2/code` (original copy) | 3.9154639074821125 | 3.9914166948568863 | 1.94 % | 0 | 8.0 s |
| `aud2/fixeng` (m1, n1 only) | 3.9154639074821125 | 3.9914166948568863 | 1.94 % | 0 | 7.7 s |
| `aud2/fix` (m1, m2, n1) | **3.915463907481877** | **3.991416694857126** | 1.94 % | 0 | 7.9 s |

The whole change comes from m2:
- lower: −2.35·10⁻¹³ absolute (−6.01·10⁻¹⁴ relative);
- upper: +2.40·10⁻¹³ (+6.01·10⁻¹⁴ relative).

The printed [3.91546, 3.99142] is unchanged. The fixed interval still lies inside RIG-S2's
[3.9154639074804023, 3.991416694858756], by 1.5·10⁻¹² at the bottom and 1.6·10⁻¹² at the top, although RIG-S2's rig2 run carries the same
unproved factor.

### Nits

**n1. `tmk.py:275–289` and `ball.py:82–98`: the non-finite guard is incomplete in tmk.py and absent in ball.py.
Demonstrated.**

What is promised:
- tmk.py:273–274 says a non-finite model "gives the trivial bound, never a nan".
- The error-model table (RIG-FAST §6) says "NaN → trivial bound".

Where the guard leaks:
- The guard tests `isnan(s)`, where s = c₀ ± spread, not the returned expression.
- With c₀ = −∞ and a finite spread, s = −∞ and `s + 2U|s|` = −∞ + ∞ = NaN. The same happens for `lower()` at c₀ = +∞,
  and for `abslo()` at |c₀| = ∞.
- An engine operation can produce this. The product's radius is formed as S_a(r_b + 2(p_max+1)U S_b), which does not
  overflow when c₀ = a₀b₀ does.
- On the small path, `SM @ (pair products)` spreads 0·∞ = NaN into every coefficient, so spread = ∞ and the guard holds.
- On `_cmul`'s large path (npair·n > CMUL_SMALL, tmk.py:149, 157) the other coefficients stay finite.
- `ball.py`'s bounds have no guard: the Ball product −1e155 · 1e155 gives (−∞, ∞), and `upper()` returns NaN.

Demonstration: `aud2/t_nan.py`, with n = 1,786 entries at K = 2.
- Original: TMK c₀ = −∞, radius 1.1·10²⁹⁵. `upper()`, `lower()` and `abslo()` are NaN, as are Ball's `upper()`,
  `lower()` and `abslo()`: **7 of 7**.
- Fixed: 0 of 7.

Downstream:
- `bnb_demo.py:33` aggregates with Python's `max`. It drops a NaN that is not first: `max(3.9, nan) = 3.9`,
  `max(nan, 3.9) = nan`.
- In the pilot, `absup` (the only bound that feeds the upper bound) is fully guarded, so the upper bound cannot be NaN.
- The magnitudes in this problem are far from 10¹⁵⁰, so the leak is not reached.

**Fix (tested):**
- tmk.py `upper`, `lower` and `abslo`: `np.where(np.isfinite(s), <expression>, ±inf / 0.0)` under
  `np.errstate(invalid='ignore')`.
- ball.py: the same in `upper`, `lower` and `abslo`, and `isnan → inf` in `absup`.
- For finite s nothing changes. The pilot and the benchmark are bit-identical, and the quick selftest passes.

**n2. RIG-FAST §9 item 8's "rig3f's own sums lose at most about 5 U on the layouts tried" holds only at the selftest's
batch size. Demonstrated; no effect on rigour.**

`aud2/t_sloss.py` computes the degree sums `_ad()` (DSEL @ |c|) on t_aud1mul's layouts, replicated over n entries. BLAS
changes kernel with the shape:

| K | layout | n = 1 | n = 2 | n ≥ 10 |
|---|---|---|---|---|
| 2 | top | — | 4.95 U | 4.95 U |
| 3 | top | 2.91 U | 0.91 U | 8.91 U |
| 4 | top | 3.86 U | 1.86 U | **13.86 U** |

At n ≥ 10 the K = 4 figure is the full sequential loss of the 15-term top block. `t_aud1mul.py` (in t_fast) uses 2
entries, so the selftest never sees the production order. This is the point of item 8 itself.

The rup covers it. `aud2/t_m1big.py` runs R-RIG-AUD1's M1 instance at n = 1, 10, 1000 and 20,000, which reaches
`_cmul`'s large path at n ≥ 1000 for K ≥ 3 and at 20,000 for K ≤ 2. Over K = 1–4 and all three layouts, every product
radius is clear, by margins of 52 U to 198 U. Increasing n narrows the margin by at most 11 U.

Suggested: replace the figure with "≤ 13.9 U at production batch sizes (K = 4)", and run `t_m1big.py`'s batch sizes in
t_fast. Its exit code is 0 on rig3f.

### Observation (already recorded by the builder; measured)

**Global flint precision.** `rnew._kball` (rnew.py:59–65) sets `ctx.prec = 200` and never restores it. After the first
rnew constant, every `cells.remat` runs at 200 bits instead of cells.py's 300; RIG-FAST §9 item 10 records this.
- Nothing assumes 300 bits for rigour: arb tracks its own error, and `a2ball` converts outward.
- `aud2/t_prec.py`: the precision is 300 after `import cells` and 200 after `ArRig.SQ(3)`. `remat` on 40 random 2⁻⁷
  intervals at 300 and at 200 bits gives **0 of 9,360 entries different**.

Other results that depend on call order are all covered by E1, and none affects rigour:
- the summation order of `_cmul` switches at npair·n = 50,000;
- BLAS kernels change with the shape (n2);
- the `_PLAN` cache stops growing at 5,000 entries; the plans are rebuilt identically.

## 2. What I checked and found sound

**Depths and γ_n (E1, E2).** Every `rup`, `rupz`, `rupm` and `_up` depth is at least the true expression depth. I
counted crudely, taking the unrounded S and A_d at depth KC + K − 1 each.

| operation | true depth | depth passed |
|---|---|---|
| product (tmk.py:340–364): the radius `Sa*(rb + 2(pmax+1)U Sb) + ra*(Sb + rb) + Σ A_d·tail` | ≤ 2KC + 2K + 3 | DEPTH = 2KC + 3K + 16 (tmk.py:117) |
| dense einsum | DEPTH + (K + 3)n + 4 covers the n·pmax products per entry plus the unrounded sums | DEPTH + (K + 3)n + 4 |
| term-list einsum | the per-term product rule plus the segment sum | DEPTH + cnt + 6 |
| `_mmrad` | n + 3 | 2n + 12 |
| `tmk_from_D` (cnt = 448 for M = (8, 8, 7)) | γ_cnt·A3 | (cnt + 8)U·A3, a margin of about 8U·A3 |
| `spread()` (tmk.py:215–218) | KC − 1 | KC + 2 |
| `_addc` / `_lin` / `_scal` | ≤ 2 / ≤ KC + 1 / ≤ KC + 2 | 3 / KC + 2 / KC + 4 |

The γ_n of every contraction:

| contraction | n in γ_n |
|---|---|
| dense einsum | n·pmax |
| term list | pmax, plus the segment sum's cnt |
| ball contractions and the BLAS products of `cells` and `cells3` (`enclose_tmk_shared`) | n, through `_up(·, 2n + 12)` |
| `SM @ products` | pmax; the 0/1 entries are exact zeros, as E1 allows |

`aud2/t_m1big.py` (above) checks the product's margin through the BLAS kernels and both `_cmul` paths.

**Bounds.**
- `spread`, `upper`, `lower`, `absup` and `abslo` are outward for finite input. `upper`'s 2U|s| + ETA was checked for
  both signs of s.
- `_hull3` rounds the inflated spread and the hull ends outward. It feeds every Lagrange remainder, which removes
  rig2's gap 3.

**Series and Lagrange remainders (E3).** The coefficients are Balls or exact floats. The remainder's derivative bound
is taken, by monotonicity, at the outward hull end:

| function | where the bound is taken | rup |
|---|---|---|
| recip | the end nearest 0 | rup(·, 2K + 4) |
| log | 1/lo; 1/k is a Ball | rup(·, 2K + 3) |
| exp | exp(hi) | rup(·, 10) |
| pow | max(lo^e, hi^e) | rup(·, 11) or rup(·, 2K + 13) |
| sinh | cosh at the rounded-up argument | rup(·, 11) |

- Each libm value enters with depth ≥ 9 (8U for 4 ulp, plus one rounding).
- pow's exactness test `Fraction(p - k) == Fraction(p) - k` (tmk.py:449–475, ball.py, bjet.py over range(N + 1))
  compares the float p − k with the exact p − k. It is exact, and it falls back to x^p(1/x)^k otherwise.

**Separable composition** (`bjet._univariate`, `_upowers`, `_compose_separable`, which cells3 uses). It is
mathematically the composition of univariate chart jets. Univariateness is tested at run time from the exact-zero
masks (`_nz`), and the power-of-two scaling by the `frexp` test.

**Fast paths are all verified at run time:**
- `_iscst`, `_nz`/keep, `_is_one` and `frexp`;
- the term list's zero masks, which are part of the plan key;
- `np.any(a.rad)`;
- arb `== 0`, which is true only for an exact zero;
- `ArRig.K`'s dyadic test.

Apart from m1, none assumes a shape, an exact zero or an exact constant that it does not check.

**remat** (cells.py:28–68, 100–115):
- arb runs at 300 bits, or 200 (see the observation).
- `a2ball` returns `float(mid)` rounded to nearest, and r = float(|x − m| upper) · (1 + 4U) + ETA.
- The tail is added as `float(tail.upper())·(1 + 4U)`.
- Rounding the float sum `rad + tail` is covered by those (1 + 4U) factors.
- ETA is missed only where float(|x − m|) underflows to 0 while the true value is positive (below 2⁻¹⁰⁷⁵).
  `aud2/t_remat_small.py` ran 16 intervals at degree 48, M = 9, centred on 0, ±2⁻²⁵ and random points. The smallest
  nonzero |mid| was 1.1·10⁻²⁸ and the smallest nonzero radius 4.4·10⁻⁴⁴, far from that range.
- `remat_c`'s row-slicing cache is identical to direct calls (RIG-FAST's `t_remat.py`).

**`cells3.share_plan` for N > 2** builds its degrees from `basis(N)`'s shapes, so it is correct for every N.

**Underflow and special values (E4):**
- `rupz` and `rupm` omit ETA only where the result is exact: subnormal additions are exact, and a product with an
  identically zero factor is exactly zero. For a normal c, 2U|c| ≥ 2⁻¹⁰⁷⁴ > 0, so `rupz`'s `r > 0` test is right.
- `np.maximum` and `np.minimum` propagate NaN, and the engine uses no `fmax`, `fmin` or `nanmax`. `spread()` maps NaN to
  ∞; n1 covers the remaining leaks.

**rnew.rnorm_bounds** (rnew.py:137–144), the benchmark's formula:
- up = min(S.upper(), Σ t.upper()·(1 + 2(n + 2)U)), a sequential sum of nonnegative terms;
- lo = max(S.lower(), 0);
- then sqrt·(1 + 4U) + ETA and sqrt·(1 − 4U).
All are sound.

## 3. Runs

All commands were run from `$S/aud2/`, one job at a time.

| test | command | result |
|---|---|---|
| builder's quick selftest, original copy | `cd code && python3 t_fast.py --quick` | 307 checks, 0 failed (`t_fast_quick.log`) |
| builder's quick selftest, fixed copy | `cd fix && python3 t_fast.py --quick` | 307 checks, 0 failed, 10 s CPU (`t_fast_quick_fix.log`) |
| m1 demonstration | `python3 -I t_bcast.py code` / `fix` | 30/90 violations → 0/90 (`t_bcast.log`) |
| m1 reach on the pilot | `python3 -I t_bcast_reach.py code` | 0 broadcast calls (`t_bcast_reach.log`) |
| m2 rational demonstration | `python3 -I t_rhat.py` | old misses (up −2.12·10⁻¹⁴, lo +2.43·10⁻¹⁴); fixed sound (`t_rhat.log`) |
| m2 layout in the pilot | `python3 -I t_rhat_layout.py code` | a_up F-contiguous, strides (8, 8n) |
| m2 numpy order on that layout | `python3 -I t_rhat_order.py` | F-layout sum = left to right (`t_rhat_order.log`) |
| m2 on the pilot's data | `python3 -I t_pilot_sums.py code` | old bounds hold, margins ≥ 9.16·10⁻¹⁵ (`t_pilot_sums.log`) |
| n1 demonstration | `python3 -I t_nan.py code` / `fix` | 7/7 NaN → 0/7 (`t_nan.log`) |
| n2 and M1 at batch size | `python3 -I t_sloss.py code`; `python3 -I t_m1big.py code` | losses up to 13.86 U; all contained, ≥ 52 U clear (`t_sloss.log`, `t_m1big.log`) |
| global precision | `python3 -I t_prec.py code` | 0 / 9,360 remat entries differ (`t_prec.log`) |
| remat's smallest magnitudes | `python3 -I t_remat_small.py code` | smallest nonzero radius 4.4·10⁻⁴⁴ (`t_remat_small.log`) |
| pilot | `{code,fixeng,fix}/run.sh bnb_demo.py 2 -0.043619990348815918 0.8660249710083008 0.02 2 bnb_demo_s2_aud2.json` | table in m2 (`pilot_*.log`) |
| benchmark (2, D_A) | `code/run.sh bnbbench.py $S/aud2/{code,fix} 2 A 3 8 16 16 0.01 14 dk` | bit-identical to each other and to `rig3f/bench/rig3f_bnbfull_s2_A_K3_dk.json` (`bench_compare.log`) |

The other three benchmark cases, (1, D_A), (1, D*) and (2, D*), were not rerun. They are unaffected by construction:
- `bnbbench` does not import `rhat`;
- n1 changes nothing for finite values;
- m1 changes nothing where no letter is broadcast, and `rnew` and `rfrm` call no `TMK.einsum`.

## 4. Files (all under `$S/aud2/`)

- `R-RIG-AUD2.md`: this review. A copy is at `$S/reader/reviews/R-RIG-AUD2.md`.
- `code/`: the unchanged copy of rig3f.
- `fix/`: tmk.py and ball.py (m1, n1) plus rhat.py (m2).
- `fixeng/`: tmk.py and ball.py only. md5s: tmk 2e5430af…, ball 379625b6….
- Tests: `t_bcast.py`, `t_bcast_reach.py`, `t_rhat.py`, `t_rhat_layout.py`, `t_rhat_order.py`, `t_pilot_sums.py`,
  `t_nan.py`, `t_sloss.py`, `t_m1big.py`, `t_prec.py`, `t_remat_small.py`, each with its `.log`.
- Run records: `pilot_{code,fixeng,fix}.log`, `bench_{code,fix}.log`, `bench_compare.log`, and
  `code/bench/{code,fix}_bnbfull_s2_A_K3_dk.json`.
