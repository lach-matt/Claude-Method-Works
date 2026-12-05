# RIG-LIE2: where K₃'s maxima lie, a proved lower bound per case, and what the |B| ≥ 1 words cost

RIG-LIE2 continues S-RIG's letters and K₃ for the reader's edition of *Five-Dimensional Vaidya Black Holes as
High-Frequency Limits of Vacuum Spacetimes*. This report follows RIG-LIE (`notes/reports/RIG-LIE.md`).

- **Work directory:** `$S/rig4l2/`, where S =
  `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
- **Engine files:** the fixed ones (tmk 2e5430af, ball 379625b6, rhat 206050ee), copied from rig4l/ after checking them
  against rig3f/.
- **Discipline:** every job ran alone, at nice 19, with single-threaded BLAS, autogroup 10, `oom_score_adj` 800 and an
  address-space limit of 3 GB. No job exceeded 1.0 GB resident or 95 minutes of wall time.
- **CPU available:** `rule` and `solver_qd_fix` held about 3.3 of the 4 cores throughout. Each nice-19 job therefore ran
  at **0.19–0.24 of a core**, measured as CPU time over wall time on every job.
- **Repository:** no repository file was edited, and nothing was committed.

## 0 Summary

**1. Proved lower bounds.** For every case, K₃ ≥ L, with L proved as follows:
- L is the k₃ lower end at the engine's thin balls, at a point that bnbk3's ball filter proves to lie in D^κ.
- The point's letters are bounded below by the T-words alone.
- k₃ is nondecreasing in every letter.

| case | G0x's float | **proved L** | at (t, σ, x) | all-word upper end of k₃ at that point | threshold (8/cap − 8)/5 | threshold / L |
|---|---|---|---|---|---|---|
| (1, D_A) | 2,741.6 | **3,791.25** | (−0.02794, −0.315, −1) | 3,830.47 | 21,332.03 | 5.63 |
| (2, D_A) | 13,536.0 | **8,614.12** | (−0.02876, −0.18965, 0.999) | 8,754.49 | 71,110.3 | 8.26 |
| (1, D*) | 5,620.0 | **6,944.90** | (0.93841, −0.009, −1) | 6,950.81 | 9,217.45 | **1.33** |
| (2, D*) | 26,013.3 | **12,753.06** | (0.94974, −0.20165, 1) | 12,793.63 | 30,729.5 | 2.41 |

**G0x's floats are wrong in all four cases, in both directions.**
- **(1, D_A) and (1, D*) are too low, proved:** the floats sit 27.7 % and 19.1 % below L (L is ×1.38 and ×1.24 the
  float).
- **(2, D_A) and (2, D*) are too high at G0x's own nodes, proved there:** the engine's all-word upper end is ×3.4 and
  ×3.1 below the float at those nodes.
- Against L those two floats are ×1.57 and ×2.04 high. That K₃ itself is that far below them is a float statement: at
  every L point the all-word upper end is within 0.1–1.6 % of L, and no scanned point beats L.

**Appendix C's targets change accordingly.** In particular, (1, D*) has a threshold margin of only ×1.33, not ×1.64.

**2. The (2, D*) question.** G0x's maximising node does not answer the question as RIG-LIE §3.4 posed it, because the
node lies outside D^κ.
- The node is (t, σ, x) = (1, −0.0872, 0.99452), that is u = u* = −1.1 and v = 1.869. Here x is the outermost
  Chebyshev node, with 1 − x² = 0.011.
- Its τ₁ = u + κ(v − ½) = −1.086 exceeds u*. G0x maximised over the rectangle u ≤ u*, not over D^κ.
- The float did not come from lie5c. It came from G0x's growth-model letters (levelX), whose Λ_1 there is 123.7. The
  engine's upper end there is 51.4.
- The engine gives k₃ ∈ [5,040.5, 8,328.1] at that node, so the float is ≥ ×3.1 too high there.
- lie5c's own letters ("lam") at the rectangle's argmax give 13,661.8. The engine gives [13,891.1, 13,891.1] there, so
  lie5c is right to 1.7 % at x = 0.99452.
- The true maximum over D^κ lies on D^κ's boundary τ₁ = u* at the axis x = 1, at σ ≈ −0.20. It is ≥ 12,753.06 there.
- The point is not in tn K3's hot cells (σ ∈ [0.875, 1]), so tn K3's cell bound 7,387 does not conflict with it.

**3. Conditioning (part 2).** Measurements are on tn K3's cells against thin balls at 27 points per cell. Containment
held in every run (0 violations).

| route | result |
|---|---|
| (a) mean-value form | **Worse** than TMK at K = 1 and at K = 3. The cell enclosures of the words' first derivatives blow up like the words do. |
| (d) subdividing in t alone | **Saturates.** Three halvings in t leave the worst word at ×6–7. |
| One isotropic halving at K = 3 (half-width 2⁻⁵) | Brings every letter within ×1.0–3.2 of the sampled maximum, and **k₃ within 2–8 % of the sampled maximum** (×2.2–4.7 at 2⁻⁴). |
| K = 1 at 2⁻⁶ | Gives the same quality at about the same CPU per unit volume. |
| K = 4 at 2⁻⁴ (one more order) | Buys only ×1.2–2.4. |
| (b) symbolic simplification, (c) anisotropic order | Not built; reasons in §2.6. |

**The cover's cost is not set by conditioning any more. It is set by CPU per cell.**
- The coarsest level the engine supports is half-width 2⁻⁴ with 4,080 cells, which alone costs ≈ 23 core-hours.
- The estimate per seed is **26–130 core-hours**.
- At 0.2, 0.45 and 0.7 of a core, that is **130–650, 58–290 and 37–186 wall-hours**.
- On four free cores it is **6.5–33 hours**.

**4. Part 3: the (1, D_A) cover was not started.** No route comes under 30 wall-hours per seed at the CPU available
(≈ 0.2 of a core), nor at 0.7 of a core.

## 1 Part 1: G0x's maximising nodes, and L

### 1.1 What G0x maximised

The program's per-node letters and k₃ were dumped on G0w's grid by `k3nodes.py`, which is levelS with a hook after
`L2 = Lk[2]`.
- **The grid:** 48 × 37 × 15 nodes in (t, σ, x), with x at Chebyshev–Gauss nodes, so |x| ≤ 0.99452.
- **Two letter sets:**
  - "base": G0x's own growth-model letters (levelX, every switch off). These reproduce G0x's K₃ exactly:
    2,741.63, 13,535.96, 5,620.01 and 26,013.3.
  - "lam": RIG-S1's lie5c letters.
- **The rectangle:** G0x maximises over u ≤ u*. At u* = −1.1 that rectangle includes nodes with
  τ₁ = u + κ(v − ½) > u*, which lie outside D^κ.
- **Files:** `k3n_anal.json`, and `bdry_interp.json` (the program's k₃ interpolated in u to D^κ's boundary).

| case | base: argmax over the rectangle (t, σ, x) | in D^κ? | base: max over D^κ (nodes / boundary) | lam: rectangle / D^κ boundary |
|---|---|---|---|---|
| (1, D_A) | 2,741.6 at (−0.0334, −0.4226, 0.99452) | yes | 2,741.6 / 2,762 (extrapolated) | 3,436.8 / 3,447 |
| (2, D_A) | 13,536.0 at (−0.0334, −0.5, 0.99452) | yes | 13,536.0 / 13,710 | 8,373.6 / 8,457 |
| (1, D*) | 5,620.0 at (1, −0.5736, 0.99452) | **no** | 5,102.5 / 5,206 | 6,395.9 / 5,591 |
| (2, D*) | 26,013.3 at (1, −0.0872, 0.99452) | **no** | 17,628.7 / 19,628 | 13,661.8 / 11,808 |

### 1.2 The engine at G0x's nodes and at lam's

The engine gives proved bounds at each node (`part1.py`, `nodeval.py`):
- **Lower end:** the T-words.
- **Upper end:** every word, with the triangle bound over each real word's complex expansion.

| case | point | engine k₃ | program there |
|---|---|---|---|
| (1, D_A) | G0x's node (−0.0334, −0.4226, 0.99452) | [1,908.2, 2,218.6] | 2,741.6 |
| (2, D_A) | G0x's node (−0.0334, −0.5, 0.99452) | [3,971.8, 3,974.1] | 13,536.0 (Λ_2 252 against 27.8 in lam) |
| (1, D*) | G0x's node (1, −0.5736, 0.99452), outside D^κ | [4,946.5, 4,955.5] | 5,620.0 |
| (2, D*) | G0x's node (1, −0.0872, 0.99452), outside D^κ | [5,040.5, 8,328.1] | 26,013.3 |
| (2, D*) | G0x's argmax in D^κ (0.92065, −0.0872, 0.99452) | [4,623.3, 6,904.4] | 17,628.7 |
| (2, D*) | lam's rectangle argmax (1, −0.1736, 0.99452) | [13,891.1, 13,891.1] | 13,661.8 (lam) |
| (2, D_A) | lam's argmax (−0.0334, −0.1736, 0.99452) | [8,391.6, 8,516.6] | 8,373.6 (lam) |

At (2, D*)'s G0x node the letters are:

| source | Λ_1, Λ_2, Λ_3 |
|---|---|
| growth model | 123.7, 665.5, 8,053.5 |
| engine, upper ends | 51.4, 706.7, 2,380.8 |

**The growth model's error is in Λ_1 and Λ_3. lie5c, where it was used, agrees with the engine to about 2 %.**

### 1.3 L: scans along D^κ's boundary

Every maximum on G0w's grid lies at the grid's last node before D^κ's boundary in t, and at the outermost x node. The
proved L therefore comes from T-word scans along the boundary
u_b(v) = min(u* − κ(v − ½), (7/2 − v)/κ − 10) − 10⁻⁷, at x = ±1 and ±0.999. Four scans were run:

| scan | what it covered |
|---|---|
| `part1.py` | G0x's and lam's argmaxes, their top twelve, and boundary points at five σ offsets |
| `part1b.py` | σ ± 0.06 around part 1's best, step 0.002 |
| `part1c.py` "glob" | σ ∈ [−1, 1], step 0.02, x = ±1 |
| `part1c.py` "fine" | step 0.001 around the new peaks |

The landscape **oscillates in σ** with a period of about 0.44. For example, (1, D_A) at x = −1 has peaks of 3,791 at
σ = −0.315 and 3,637 at σ = 0.12. Part 1's first L for (1, D_A) and for (1, D*) was therefore on a lower peak.

| case | part 1 L | part 1b | global scan | fine scan: **final L** |
|---|---|---|---|---|
| (1, D_A) | 3,619.73 | 3,637.95 | 3,789.24 (σ = −0.32, x = −1) | **3,791.25** |
| (2, D_A) | 8,493.53 | **8,614.12** | 8,573.04 (step 0.02) | — |
| (1, D*) | 6,140.68 | 6,695.42 (at the window's edge) | 6,933.01 (σ = 0, x = −1) | **6,944.90** |
| (2, D*) | 12,626.76 | **12,753.06** | 12,751.86 | — |

Earlier full-mode evaluations (part 1) put the all-word upper end within 0–1.5 % of the T-word lower end at every
boundary maximum. Two examples:
- (2, D*) at (0.95045, −0.21365, 1): [12,626.8, 12,667.7].
- (1, D_A) at (−0.03089, 0.13365, −1): [3,619.7, 3,657.1].

At the final points the upper ends are 3,830.47, 8,754.49, 6,950.81 and 12,793.63: L + 1.0 %, + 1.6 %, + 0.09 % and
+ 0.3 % (`finalpts.py`: 1,567 s wall, 304 s CPU, 213 MB).

**What the scans do not cover.** The maxima were sought on D^κ's boundary at the axis, where G0w's grid put every
maximum. The interior is sampled only by G0w's nodes and lam's letters. **L is a proved lower bound of K₃. Its closeness
to K₃ is a float statement:** K₃ is presumably within a few per cent of L, not proved so.

### 1.4 What changes in Appendix C

The K₃ targets should be the engine's values, not G0x's floats:

| case | K₃ (target) | threshold margin |
|---|---|---|
| (1, D_A) | ≥ 3,791 | ×5.6 |
| (2, D_A) | ≥ 8,614 | ×8.3 |
| (1, D*) | ≥ 6,945 | **×1.33**, against the ×1.64 G0x's 5,620 implied |
| (2, D*) | ≥ 12,753 | ×2.4, against ×1.18 |

In every case, 𝔰₁ = cap remains admissible if K₃ is close to L. **(1, D*) is now the tight case:** a proof that K₃ is
below its threshold needs k₃ bounds within ×1.33 of the truth in the hot region.

## 2 Part 2: conditioning of the |B| ≥ 1 words

### 2.1 The truth, and the baseline against it

`mvtruth.py` computed every word in thin balls at the 27 points {lo, mid, hi}³ of each of tn K3's eight cells. That is
216 points, taking 2,378 s of wall time and 723 MB (`ptw_tn.npz`).

RIG-LIE's K = 3, 2⁻⁴ letters were compared against the largest sampled triangle bound per cell (smax; `basetruth.py`).

| cell | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Λ_1 | 8.3 | 9.3 | 3.0 | 7.4 | 7.5 | 1.9 | 1.5 | 3.6 |
| Λ_2 | 33 | 44 | 7.6 | 7.4 | 7.5 | 4.1 | 2.7 | 12 |
| Λ^R_1 | 9.3 | 9.5 | 2.8 | 6.9 | 7.0 | 6.1 | 1.5 | 3.4 |
| Λ^R_2 | 39 | 38 | 7.1 | 6.8 | 6.9 | 14 | 2.6 | 11 |
| ℋ′_2 | 13 | 13 | 18 | 16 | 16 | 2.9 | 1.3 | 20 |
| **k₃: cell / samples** | 7,387 / 1,571 | 7,386 / 1,504 | 4,489 / 2,069 | 4,341 / 1,605 | 4,337 / 1,601 | 1,066 / 1,048 | 1,058 / 1,049 | 4,741 / 1,978 |

RIG-LIE's "cell max over node max" divided by the node value. The node is one point of the cell, and its value is
0.0003–1 of the cell's sampled maximum. For maxima across cells the two measures agree:

| measure | Λ_1 | Λ_2 | Λ^R_1 | ℋ′_2 |
|---|---|---|---|---|
| cell max over node max | 9.6 | 13 | 15.6 | 13.5 |
| cell max over smax | 5.1 | 11.9 | 3.7 | 13.4 |

### 2.2 The routes, word by word

Measured on ten words: four with B = ∅, four with |B| = 1, and two with |B| = 2. The words were taken on two parents,
tn cell 0 (chart side B, hot, σ, x ∈ [0.875, 1]) and tn cell 3 (side A). Each entry is the word's norm bound over the
cell's children against the largest sampled norm, given as p0 / p3. Runs: `test_split.py` (K = 1, 3, 4) and
`test_mv.py`.

| word (code label) | K3, 2⁻⁴ | K3, t split ×8 | K3, isotropic 2⁻⁵ | K4, 2⁻⁴ | K1, 2⁻⁴ | K1, 2⁻⁵ | K1, 2⁻⁶ |
|---|---|---|---|---|---|---|---|
| R(0, ()) = R̂ | 1.87 / 1.17 | 1.07 / 1.02 | 1.01 / 1.00 | 1.25 / 1.07 | 16.3 / 3.7 | 2.2 / 1.23 | 1.16 / 1.04 |
| G2(1, ()) | 3.14 / 2.81 | 1.41 / 1.80 | 1.07 / 1.07 | 1.77 / 2.04 | 36 / 17 | 4.3 / 2.2 | 1.42 / 1.15 |
| G2(1, (0)) | 15.9 / 7.3 | 2.35 / 3.89 | 1.17 / 1.29 | 7.5 / 5.2 | 192 / 32 | 12.8 / 2.8 | 2.5 / 1.31 |
| G2(1, (2)) | 5.6 / 3.9 | 1.94 / 2.62 | 1.11 / 1.04 | 2.6 / 3.1 | 89 / 23 | 8.9 / 2.8 | 2.2 / 1.23 |
| R(0, (1)) = ℒ^B R̂ | 3.4 / 2.9 | 1.47 / 1.82 | 1.10 / 1.07 | 1.86 / 2.1 | 44 / 18 | 5.2 / 2.3 | 1.52 / 1.16 |
| G2(0, (2, 1)) | **50.8 / 11.2** | **5.96 / 6.94** | **1.99 / 1.27** | 21.6 / 9.0 | 823 / 41 | 51 / 3.4 | 8.5 / 1.29 |
| R(0, (1, 1)) | 6.7 / 10.4 | 1.87 / 6.22 | 1.08 / 1.06 | 2.8 / 7.8 | 106 / 63 | 11.6 / 7.2 | 2.4 / 1.93 |

Code labels are kind(z, B): kind G2 is RIG-LIE's D̂Γ′ word, z = 0 is π^T and z = 1 is π^(Z₊₊), and B is the Killing
word. The P and H words tested, |π^(Z₊₊)|, ℒ^B π for B = (3) and H for B = ∅, stay within ×1.55 at K3 2⁻⁴ on p0. On p3
the tiny-valued ones (sampled maxima 10⁻⁶ to 10⁻⁴) reach ×4.6–12 and fall to ≤ 1.23 at 2⁻⁵.

For the t splits, the sequence ×2 / ×4 / ×8 for G2(0, (2, 1)) on p0 was 9.5 / 6.8 / 6.0: the gain stops after the first
halving.

**The mean-value form (route a).** S ≤ S(centre) + Σ_a sup|∂_a S| r_a, with the derivatives enclosed by order-6 jets
kept to order 1 through the k-norm (`mvcell.py`). These bounds are on S = |word|²; TMK's is in brackets, the sampled
maximum after it.

| K | word | p0 | p3 |
|---|---|---|---|
| 1 | R̂ | 5,444 (1,026); 3.84 | 1,095 (314); 23.2 |
| 1 | G2(1, (0)) | 1.6·10⁸ (2.0·10⁷); 541 | — |
| 3 | R̂ | 65.0 (13.5); 3.84 | 63.3 (31.6); 23.2 |
| 3 | G2(1, (0)) | 1.26·10⁶ (1.37·10⁵); 541 | 9.2·10⁴ (1.1·10⁴); 208 |

The derivative enclosures are words one order higher and condition worse than the words. Their u component dominates
(for example 9.4·10⁵ against 1.2·10⁵ and 2.1·10⁵ for v and x), but the v and x components alone already exceed the
value. **This is why both MV and t-only splitting fail: the remainder grows in all three directions.**

### 2.3 Full letters on refined cells (the cover's own computation, `fullsplit.py`)

Each entry is the largest bound over a parent's children against the parent's sampled maximum. "k₃" compares the
children's largest bound, the samples' maximum, and the 2⁻⁴ parent bound.

| run | parent | Λ_1 | Λ_2 | Λ_3 | Λ^R_1 | Λ^R_2 | Λ^R_3 | ℋ′_2 | k₃: children / samples / parent |
|---|---|---|---|---|---|---|---|---|---|
| K3, 2⁻⁵ | 0 | 1.07 | 1.89 | 3.2 | 1.10 | 3.0 | 3.1 | 1.39 | 1,604 / 1,571 / 7,387 |
| K3, 2⁻⁵ | 2 | 1.06 | 2.65 | 2.35 | 1.06 | 2.66 | 2.34 | 1.22 | 2,138 / 2,069 / 4,489 |
| K3, 2⁻⁵ | 3 | 1.40 | 1.13 | 1.73 | 1.42 | 1.13 | 1.74 | 1.19 | 1,734 / 1,605 / 4,341 |
| K3, 2⁻⁵ | 7 | 1.08 | 2.16 | 1.94 | 1.08 | 2.04 | 1.91 | 1.24 | 2,052 / 1,978 / 4,741 |
| K1, 2⁻⁶ | 0 | 1.42 | 2.11 | 1.96 | 1.52 | 2.42 | 1.91 | 1.34 | 1,772 / 1,571 / 7,387 |
| K1, 2⁻⁶ | 3 | 1.21 | 1.08 | 1.10 | 1.20 | 1.08 | 1.11 | 2.47 | 1,689 / 1,605 / 4,341 |

**Result: at K = 3 and half-width 2⁻⁵, the k₃ bound is within 2–8 % of the sampled maximum; at K = 1 and 2⁻⁶, within
5–13 %.** The 2⁻⁴ parent bound was 2.2–4.7 times the sampled maximum.

Measured against RIG-LIE's node values, as RIG-LIE measured, K3 at 2⁻⁵ gives cell max over node max of:

| letter | Λ_1 | Λ_2 | Λ_3 | Λ^R_0 | Λ^R_1 | Λ^R_2 | Λ^R_3 | ℋ′_0 | ℋ′_1 | ℋ′_2 |
|---|---|---|---|---|---|---|---|---|---|---|
| K3, 2⁻⁵ | 1.99 | 2.91 | 2.95 | 1.00 | 5.14 | 2.90 | 2.93 | 1.06 | 1.33 | 1.61 |
| K3, 2⁻⁴ (same four cells) | 9.5 | 12.9 | 4.6 | 1.19 | 17.9 | 9.3 | 4.5 | 1.27 | 3.9 | 15.5 |

RIG-LIE's K = 1, 2⁻⁵ cells (tn K1), against the samples at their corners, give k₃ at ×1.0–3.0 of the samples
(`k1truth.py`). So **K = 1 at 2^−(e+1) matches K = 3 at 2^−e in quality**, and §2.4 shows it also matches in cost per
unit volume.

### 2.4 Seconds per cell

| run | cells (batch, sides) | wall s/cell | CPU s/cell | max RSS |
|---|---|---|---|---|
| RIG-LIE tn K3: K3, 2⁻⁴, all letters | 8 (two sides) | 391 | ≈ 86 (at ≈ 22 %) | 403 MB |
| fullsplit: K3, 2⁻⁵, all letters | 32 (24 + 8) | 142 | 34.1 | 996 MB |
| fullsplit: K1, 2⁻⁶, all letters | 128 (64 + 64) | 33.2 | 6.4 | 717 MB |
| test_split: K3, 10 words | 46 | 11.4 | 3.0 | 535 MB |
| test_mv: K3, MV (N = 6 and N = 5) plus 54 points | 2 | 161 | 33 | 252 MB |

The per-batch overhead is **≈ 278 CPU-s per chart side**, the same at K = 1 and K = 3. It is Python's per-operation cost,
paid once for each chart side a batch contains.

| | K = 3 | K = 1 |
|---|---|---|
| marginal CPU per cell | 16.7 s | 2.09 s |
| memory per cell | ≈ 25 MB | ≈ 4 MB |
| one-side batch under 2 GB | 72 cells | 450 cells |
| CPU per cell in such batches | **20.6 s** | **2.71 s** |

These two figures rest on RIG-LIE's 8-cell runs taken at an assumed 22 % share, so they are uncertain by about ±15 %.
**Batching by chart side** halves the overhead that RIG-LIE's mixed batches paid.

### 2.5 The cover's cost per seed

The model is `cost_est3.py`, with five inputs and rules:
- **Base letters:** a cell's letters are the largest lam-node values in its block of G0w's grid, times a per-letter
  factor for its level.
- **Factors:**
  - Level 0 (K3, 2⁻⁴): §2.1's factors, as the max or the median over cells 0–4 and 7.
  - Level 1 (K3, 2⁻⁵): §2.3's.
  - Further levels: 1.25.
  - The K1 route uses tn K1's factors and then §2.3's K1 factors.
- **Pass rule:** a cell passes when k₃ is below the threshold of every case whose D^κ it meets.
- **Refinement:** a failing cell is cut into 8.
- **Cost:** the CPU per cell from §2.4.

| route | seed 1: cells | seed 1: core-hours | seed 2: cells | seed 2: core-hours |
|---|---|---|---|---|
| K3: 2⁻⁴ then 2⁻⁵ … | 15.8–19.7 k | 90–112 | 11.2–15.0 k | 64–86 |
| K1: 2⁻⁵ then 2⁻⁶ … | 98–145 k | 74–109 | 35–83 k | 26–63 |
| mixed: K3 2⁻⁴, then K1 2⁻⁶ | 97–128 k | 93–116 | 61–91 k | 66–89 |
| K3, seed 1, thresholds ÷ 1.24 (see below) | 18.3–22.8 k | 105–130 | — | — |
| floor: level 0 only, everything passing | 4,080 at K3 (32,640 at K1) | ≈ 23 (K3), ≈ 25 (K1) | same | same |

The "÷ 1.24" row corrects for the lam letters: at (1, D*)'s maximum, lie5c's letters give 5,591 where the engine gives
≥ 6,945. With that correction the seed-1 cover reaches 2⁻⁸ in a few hundred cells.

Level 0 fails on 22–53 % of its cells. Level 1 (K3, 2⁻⁵) passes ≥ 99.7 %.

| seed | core-hours | wall-h at 0.2 core | at 0.45 core | at 0.7 core | four free cores |
|---|---|---|---|---|---|
| 1 | 74–130 | 370–650 | 163–290 | 105–186 | 18–33 |
| 2 | 26–89 | 130–445 | 58–197 | 37–127 | 6.5–22 |

**How this compares with RIG-LIE §3.5.** RIG-LIE estimated 220–440 core-hours per seed. This estimate is 1.7–17 times
lower, for three reasons:
- The thresholds need only k₃ < (8/cap − 8)/5, not Λ_1 to 5 %.
- Only the cells that fail are refined.
- The cost per cell is measured, with one-side batches.

**What the model assumes:**
- tn's hot-cell factors hold everywhere, which is conservative for cold cells.
- lam's letters stand for the truth, which is optimistic for seed 1, as the ÷ 1.24 row shows.

**What the program would be:** `coarse.py` at 16 × 16 × 16 with K = 3, then `bnbk3.py` per case with
TOL = threshold / L − 1 and `--rd 1`, so that hot cells get all their letters recomputed at each cut.

### 2.6 Routes not built

**(b) Symbolic simplification of the T- and Z-words.** Not built.
- The words are straight-line programs over five-index tensors of order-5 jets, built generically in `che.py` (Lie and
  covariant derivatives, contractions, the k-norm).
- Simplifying them symbolically means re-deriving each word in closed form in the jets, z^q and Φ₁, and then auditing a
  new evaluator. That is not a session's work.
- The data also shows that what remains is the TMK remainder's growth with cell size. Going from 2⁻⁴ to 2⁻⁵ divides the
  worst word's overestimate by about 25, roughly h⁴·⁶. That fits a remainder of order K + 1 = 4 compounded along the
  chain, more than it fits a cancellation that simplification would remove.

**(c) Higher order in fewer variables.** Not built.
- The engine's TMK is total-degree isotropic. An order raised in t alone would be a new, unaudited engine.
- It would also saturate as the t-only splits did, because the remainder is not confined to t (§2.2).
- The isotropic K = 4 that the audited engine supports was measured instead: ×1.2–2.4 at 2⁻⁴, far below one isotropic
  halving.

## 3 Part 3: the cover

**Not started.** Every estimate exceeds about 30 wall-hours per seed at the available CPU of ≈ 0.2 of a core: the floor
alone, 4,080 cells at half-width 2⁻⁴, is ≈ 120 wall-hours there. They also exceed it at 0.7 of a core (≥ 37 h).

What would bring it under 30 hours per seed:
- **Four free cores.** Seed 2 then takes 6.5–22 h and seed 1 18–33 h. Run one-side batches of about 70 cells at K = 3
  (2 GB each); `coarse.py` resumes after every batch.
- **Skipping level 0** where the float landscape already predicts failure, which saves about 10 %.
- **A cheap pre-screen** at K = 1, 2⁻⁴ (2.7 CPU-s per cell) to discharge cold cells. Its pass rate was not measured.

## 4 Files (all in `$S/rig4l2/`)

**Part 1:**
- `k3nodes.py` → `k3n_s{1,2}_{-2.0,-1.1}_{base,lam}.npz`
- `anal_k3n.py` → `k3n_anal.json`
- `bdry_interp.py` → `bdry_interp.json`
- `nodeval.py`: thin-ball words at points, L, D^κ membership
- `part1.py` → `part1_<case>.json`
- `part1b.py` → `part1b_<case>.json`
- `part1c.py` → `part1c_<case>_{glob,fine}.json`
- `finalpts.py` → `finalpts.json`

**Part 2:**
- `mvtruth.py` and `ptwords.py` → `ptw_tn.npz`
- `basetruth.py` → `basetruth.json`
- `k1truth.py` → `k1truth.json`
- `test_split.py` → `testsplit_K{1,3,4}_*.json`
- `test_mv.py` → `test_mv_job.log` (K = 1) and `test_mv_K3.log`
- `mvcell.py` and `mvpost.py`: the MV machinery
- `fullsplit.py` → `fullsplit_K3_2x2x2.json`, `fullsplit_K1_4x4x4.json`
- `cost_est2.py`, `cost_est3.py` → `costest3_*.json`
- the factor files `fac_*.json`

**Checkpoint:** `RIG-LIE2.md`.

**Jobs:** run through `job3.sh` and `job4.sh`, the latter recording wall time, CPU time and max RSS.
