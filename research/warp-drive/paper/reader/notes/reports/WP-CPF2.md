# WP-CPF2: a faster ℱ module, the split near v = ½, and coarse levels


> **[R-WP-CPF2: fixed copy, 2026-12-12, of WP-CPF2.md md5 ad0d60e3. The text is unchanged; reader notes are inserted as
quoted blocks like this one. Review: S/reader/reviews/R-WP-CPF2.md (verdict CONFIRMED WITH THE FIXED COPY AND THE FIXED
CODE). Fixed code: S/rcpf2/code_fix, cpfmod2.py c097ac5a65143d1109d0bce12a11d4bf, cpfcheck2.py
0d7786e5fb4df67c029e2f54ba0efb3d, cpfself2.py a1efe38bd4f28e416c46fba9828d0520 (code_fix.md5 6a4eabc7). On a p1A whose
wpd.py is WP-GF's 15288c29 or 042da6c7 the frozen fb70b41c refuses at import (m1); the fixed code is the one to freeze.
Line numbers in these notes and in the review are the original's]**


WP-CPF2, 2026-12-12 (work 12:18–15:45 UTC). Revised `addq` module for the ℱ_(m,ϰ) enclosures (m = 0..3;
ϰ ∈ {+, −, ∥, 0}) of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", replacing
cpfmod 58dc59e4 (S/cpfmod_p1A) if confirmed. Labels: **PROVED** (with the inputs named), **computed** (run here, files
named), **FLOAT** (an engine centre value or the independent float, not an enclosure), **estimated** (arithmetic on
computed figures, or a judgement). S = the session scratchpad; every path below is under S/wpcpf2/ unless it says
otherwise.

## Summary

**The speed-up (A).** The frozen route spends 259 of its 284 profiled CPU-s per cell on per-word work: Lie brackets,
derivative loops and convolutions repeated for 781 words (§1). The new route (`cpfq.py`) does three things.
- It computes each word only once per orbit of the metric's two reflections z ↔ z̄ and φ₂ → −φ₂: 198 canonical words
  instead of 780. Every other word is read with exact signs and unchanged radii.
- It runs the derivative loops of many tensors as lanes of one call.
- It batches the frame contractions over words.

`cpf.family_bounds`, the recovery and the engine are called unchanged, and no frozen file is edited.

*Claim R*, that X[w] = d·X[can(w)] for every tensor of the ε-algebra at phase (0, 0), is **PROVED** from che's metric
form, `che.Chart.field_Z` and `cpl.frame`. The sign rule is also checked component by component on both charts, and a
control with a wrong sign is caught. Sign flips are exact in binary64 and the radii are carried unchanged, so every
upper end encloses the same quantity at every point, every radius and every rounding (§2: P-R, P-L, P-B).

Per production cell, frozen against new (computed): **m ≤ 3: 155.36 → 45.49 CPU-s (3.4×), VmHWM 890 → 365 MB; m ≤ 2:
23.28 → 8.22; m = 0: 3.46 → 3.75**. m = 0 gains nothing, because its cost is the frozen per-cell part. Against the frozen
sidecars on the pilot cells (§6.3, Appendix A, computed):
- every unsplit upper end is equal, tighter or looser by rounding only, within [−3.6, +2.2] × 10⁻¹⁵ relative;

> **[R-WP-CPF2: (m7) measured on the cells tried, not a consequence of the proof. At an axis cell of tB2's ĝ at m ≤ 3 (t
∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]) the new route is looser than the frozen one by 2.3 × 10⁻⁹ on FD_2,
7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0 (R-WP-CPF2 §2.1, res/symprod_m3.json). Each new upper end is an enclosure
by its own proof (Claims R, P-L, P-B); the differences are measurements]**

- every upper end checked lies above the independent float: 675 checks on the pilot runs (§6.4) and 45 more in the
  selftest, none below.

**The split (B, R-WP-CPF M1).** `cpfsplit.py` cuts a leaf in σ, t and, at the axis, x, into sub-boxes whose ends are
exact rationals rounded outward. The leaf's value is min(own, largest sub-box upper end). *Claim S* (the sub-boxes cover
the leaf, so the maximum bounds it) is **PROVED** from `edges`, `sub_boxes` and §2's enclosure (§4.1). The selftest
checks:
- the cover on 320 random leaves;
- the counts on 300;
- the split maximum against the float;
- isotony with the parent.

Its controls are caught: one sub-box left out, inward rounding, and the minimum in place of the maximum.

Measured on the production background at the store's level-5 leaf shape (2^−7.476, 2^−8.248, 2^−9) near v = ½
(computed against FLOAT):

> **[R-WP-CPF2: (m5) "the production background" here and below is the production code path (prodbg) on tB2's ĝ, PHI-G's
small case of (1, D_A), not p1A's ĝ. p1A has level 0 only; its leaves near v = ½ are unknown until its refinement
(driven by K3, not by this budget) ends. See R-WP-CPF2 §3 D for the check after the pass]**

- **Unsplit, the excess reaches 1.03 %** (x ≈ −0.048). It is over the budget only in the first four σ leaves above
  σ = −1 (v < 0.516). From v ≈ 0.52 it is under its band's 0.229 %, at v ≈ 0.68 it is 0.08 %, and in chart 2's band
  [3, 3.6) it is at most 0.80 % against 1.30 % (§4.4).
- **σ is what ℱ_(0,0) needs**: four σ parts give at most 0.072 % off the axis. t matters only for ℱ_(0,+), and the rule
  cuts t on every leaf coarser than 2^−7.35, as the brief asks.
- **The axis leaf x ∈ [−1, −0.996] is a separate case.** Its true δ_in lies in [0.197, 0.236] % unsplit, so it cannot be
  certified, and no σ or t cut helps. It is wide in the engine's ρ = √((1 + x)/2). Four x parts bring it to 0.039 %.
- At m ≥ 1 the unsplit leaves are already well inside what WPE tolerates (a factor of 3), so **the split is m = 0 only**.

**Recommended: `WPCPF_SPLIT=10.2,7.35,0,16,0.6,11` under the new NAME `cpf2`.**
- It splits leaves whose lower σ end lies at v < 0.6, about 3 % of a uniformly refined p1A.
- It cuts (4, 1, 1) at a level-5 leaf and (4, 1, 4) at a level-5 axis leaf.
- With the module's own counts at v = ½, ℱ_(0,0) is at most 0.072 % off the axis and 0.054 % at the axis leaves.
  Every measured leaf is under 0.199 % (§4.6).
- Cost: about +6 CPU-s per split leaf and +26 at an axis leaf, roughly +0.4 % of a pass (estimated).
- A level-0 or level-1 leaf near v = ½ cannot reach the budget by any split within 16 sub-boxes. That needs p1A's
  refinement to reach level 5 there.

**Coarse levels (C, R-WP-CPF m9)** (§8):
- **WPE reads only the cover's leaves**, the cells with no children (wpd.py's `refined_marks`). At a leaf it needs all
  16 (or 8) values finite, and tight only at m = 0.

> **[R-WP-CPF2: (m4) a requirement on WPE's provider, which does not exist yet (WPE.md 98e9ef30 §6 l.673–719, §8): it
must read only leaves, or treat +∞ on an interior cell as no information. wpd.py's k3at is wpd.py's own reader]**

- **A per-cell minimum with the coupling bound is allowed** (two upper bounds of the same number) **but buys nothing**.
  `F_m_k` is the smaller everywhere measured (0.17–0.68 of the coupling bound), and FD and FY are +∞ wherever F is.
- So **a level-0 leaf with +∞ at m ≥ 1 does not serve.**
- **Through the meet an interior cell's value bought a child nothing.** 0 of 320 child–parent comparisons on the
  production background, levels 1 to 4, ratios up to 0.996; 0 of 144 on s1x.

> **[R-WP-CPF2: (n7) measured with parents that were not split. A parent computed earlier as a split leaf (a level added
after the pass) lowered 7 of 96 child m = 0 values, to a ratio of 0.886 (R-WP-CPF2 n7)]**


Built: **`WPCPF_IMAX`**. IMAX = MMAX is full, IMAX = 0 is the COARSE form (m = 0 on interior cells, everything on
leaves), and IMAX = −1 is leaves only. `cpfcheck2.py` accepts +∞ only on a cell that is a parent in the level plans, and
only above IMAX. Recommended: IMAX = 0, which costs 3.75 CPU-s per interior cell and keeps a finite m = 0 record there.

**Costs (§7).** p1A's level 0 alone at m ≤ 3: **124 → 36 CPU-h** (estimated). In general about
45.5 × (leaves) + 3.75 × (interior cells) + the window term, against 155.4 × (all cells). A 32-cell chunk is about
1,456 CPU-s, so a 100-minute pass now finishes a chunk unless the job gets under a quarter of a core.

**The module.** cpfmod2.py **fb70b41cc9df79489f84a386790cdbc2**; cpfq.py fa8bf462, cpfsplit.py f6bb0f21,
cpfcheck2.py 0342c86d, cpfself2.py ce4889dc (21 tests, all pass, every control caught). It has a PIN of 25 files,
binding of twelve fields per sidecar, memguard, and refusals at import before addq registers anything (m5). The findings
n8, n9, m5 and m6 are answered (§5). It was tested on copies of s1, s1x, s2, tB2 and tB2b under wpd.py 1477e3e6 and
c0bb1c5a:
- addq and cpfcheck2 return 0 on all ten runs;
- verify returns 0 on eight;
- s1x's verify fails on its stub level-1 chunk under both wpd.py, on an untouched copy as well, so the failure is the
  fixture's (§6.2).

> **[R-WP-CPF2: (n1) the "untouched copy" was made from the nchunk-edited fixture (L01 md5 5e744615). On the original
(S/wpcpf/pilot/s1x, L01 82a50b60) verify fails earlier, KeyError 'nchunk' at wpd.py l.897. Both failures are the
fixture's stub level-1 chunk; the conclusion stands]**


The frozen copy for p1A is `cpfmod2_p1A/` (code.md5 000857d8; its quick selftest passes there).

**Where the addq goes on p1A.** The order of R-WP-CPF §2 is unchanged. The ℱ addq runs at step 5, after R-WP-L4 step 7's
worker exit, alone, then cpfcheck2, verify and finish. With IMAX < MMAX it should follow the last refinement pass. At
36 rather than 124 CPU-h, the earlier slot between steps 3 and 4 is cheaper than it was; that choice is the
coordinator's. The command lines are in §7.4.

**What is left (§10):**
- `cpf.family_bounds`: now 13.8 of the 45.5 CPU-s, with a batch penalty;
- the frozen per-cell part at m = 0;
- rank-2-only lanes;
- p1A's background memory (m8);
- wpd.py's registration before the first chunk;
- ℱ_(0,+) at the axis against the stub;
- the s1x stub;
- one stale code comment;
- refinement to level 5 near v = ½.

## 1. Where the 155 CPU-s go (the profile)

`scripts/prof_m3.py` ran the frozen route (cpfp.cell_F, cpfmod 58dc59e4's code, unchanged) under cProfile on one
production cell: tB2b's chunk L00/c00100, cell 200, element (2, 1), box (t, σ, x) = [−0.1803, 0.1791] × [0.4735, 0.6840]
× [−1, −0.875], m ≤ 3, N = 6 (`res/prof_m3.json`, `logs/prof_m3.log`). The values it produced equal WP-CPF's stored
`cpf3` sidecar (F_0_0 = 55.05983675992075, F_3_0 = 668775.1872052507). CPU 284.4 s and VmHWM 853 MB under the profiler,
which inflates the time; in production the same cell costs 155.4 CPU-s (WP-CPF's `cpf_cpu`).

The route's own timer (CPU-s under the profiler, computed):

| part | CPU-s | what it is |
|---|---|---|
| jets | 1.6 | cpl.jets_rho: ĝ's jets on the cell |
| rec | 8.4 | che.Chart, cpl.P0, cpl.frame, cpf.recovery: the cell's background and R^D, R^Y |
| words | 259.3 | cpfp.point_words: P, a, B, QY of every word, 780 words for k ≤ 4 |
| of which: word inputs | 204.5 | h, D̂h, D̂²h of every word (letters.get → che.lie, then cpfp.dense012) |
| of which: algebra | 54.3 | cpfp.algebra: the word convolutions (cpfp.conv) |
| gram | 15.1 | cpf.family_bounds: the Gram and vertex bounds of the 16 + 4 families |

The profiler's cumulative times (wall under the profiler, 1,453 s in all) give the same picture: word_inputs 1,086 s
(75 %), of which dense012 504 s (35 %), che.lie 394 s (27 %) and cov2 + tocov 185 s (13 %); algebra 249 s (17 %);
family_bounds 72 s (5 %). At the bottom, 1.65 million TMK multiplications (tmk.py `__mul__`, 464 s cumulative),
15,000 TMK einsums (400 s) and 6.3 million reshapes. Every one of these is per word: the same operations repeated for
780 words, most of which are mirror images of one another (§2).

So the cost is in the words, and in particular in the 780 Lie brackets and their three derivative tensors. That is what
§2 attacks. The Gram bounds and the recovery are per cell and were left alone.

## 2. The speed-up and its proof

The frozen route (cpfmod 58dc59e4, `cpfp.point_words`) computes the compact operators (P, a, B, c, G) of every complex
word of length k ≤ m + 1 over the five letters T, Z₊₊, Z₊₋, Z₋₊, Z₋₋: 781 words at m = 3 (the empty word and 5 + 25 +
125 + 625). For each word it runs the Lie recursion (`letters.Words.get`), the derivative loops (`cpfp.dense012`), the
covariant derivatives (`cov2`), the frame change (`tocov`) and the ε-algebra (`cpfp.algebra`, 16 convolutions over the
2^k splits of each word). `cpf.family_bounds` then reads the values of every word and forms the Gram and vertex bounds.

The new route (`code/cpfq.py`) changes three things and nothing else. The engine (tmk, bjet, che, letters, cells) and
`cpf.family_bounds` are called unchanged, and no file of the frozen code is edited.

### 2.1 (R) One word per orbit of the two reflections

**Claim R.** Let w be a complex word, can(w) = che.canon(w), and (f₁, f₂) the signs of the innermost letter of w that is
not T (che.canon's own rule; (1, 1) if there is none). Put d = (1, 1, 1, f₁, f₂) on the five indices of the stored frame
F̃ = (E₀, E₁, f₁, f₂, f₃). Then, for every tensor X of the ε-algebra (h, D̂h, D̂²h, Q, L, C, DQ, DL, DC, CC, ℛ^up, Ric,
ℛ_low, Γ, KQ, c, G₁, T₂, G₂, P, a, B, G) and every component,

  X[w]_(A B …) = d_A d_B ⋯ X[can(w)]_(A B …)   at every point of phase (0, 0),

exactly, in exact arithmetic.

**Proof.**
1. *Two isometries.* σ₁: φ₁ ↦ −φ₁ (in chart A, z ↦ z̄) and σ₂: φ₂ ↦ −φ₂. Every metric of che's form depends on φ₁ and φ₂
   only through dz dz̄, x = 2zz̄ − 1 and dφ₂², all three invariant, so σ₁*g = σ₂*g = g. Both fix every point of phase
   (0, 0). This holds for the provisional and the production ĝ alike: it is a property of the form, not of the numbers.
2. *The letters.* By `che.Chart.field_Z`, Z₍₊,s₂₎ has Z^z̄ = −2r₂, Z^f = s₂z/r₂, and Z₍₋,s₂₎ has Z^z = −2r₂, Z^f =
   s₂z̄/r₂, with e_f = i∂_(φ₂) and r₂ a function of invariant coordinates. σ₁ exchanges ∂_z and ∂_z̄ and z and z̄, so
   σ₁* Z₍s₁ s₂₎ = Z₍−s₁ s₂₎. σ₂ reverses e_f and nothing else, so σ₂* Z₍s₁ s₂₎ = Z₍s₁ −s₂₎. T is invariant.
3. *The words.* For an isometry σ, σ*(L_Y S) = L_(σ*Y)(σ*S) and σ*g = g. By induction on the length,
   σ*π^w = π^(σw), where σw applies σ to every letter. Every tensor of the ε-algebra of w is a natural expression in g,
   its connection and curvature and the π of the sub-words of w, with the sub-word structure carried letter by letter. So
   σ*X[w] = X[σw].
4. *At a fixed point.* At p = σ(p), (σ*X)(p) = dσ_p·X(p), with dσ_p acting on every slot. The frame of `cpl.frame` is
   E₀, E₁ (from T and the metric, invariant), f₁ = X₁/|X₁| with X₁ = ∂_z + ∂_z̄ (invariant), f₂ = X₂/|X₂| with
   X₂ = i(∂_z − ∂_z̄) (reversed by σ₁) and f₃ = X₃/|X₃| with X₃ = ∂_(φ₂) (reversed by σ₂), the norms taken with the
   invariant g. So in F̃, dσ₁ = diag(1, 1, 1, −1, 1) and dσ₂ = diag(1, 1, 1, 1, −1). For a diagonal ±1 map the
   contravariant and covariant transformation rules coincide.
5. che.canon(w) = σ₁^a σ₂^b w with (−1)^a = f₁ and (−1)^b = f₂: it multiplies every letter's signs by those of the
   innermost non-T letter, which makes that letter Z₊₊. Combining 3 and 4 gives X[can(w)] = d·X[w] componentwise, and
   d² = 1 gives the claim. ∎

The order of the letters in chart B is handled the same way by the engine. The sign pattern (the reflection of the
first sign of every letter reverses index 3, that of the second reverses index 4) was checked on both charts, for every
component of h, D̂h and D̂²h of all 31 words with k ≤ 2. The rule moved to index 2 disagrees by 0.49 (chart A) and 1.06
(chart B) (§3.1).

**How the route uses it.**
- Every quantity is computed and stored only at the canonical words: 2, 7, 32 and 157 of length 1 to 4, that is
  198 nonempty words of 780 at m = 3, plus the empty word.
- A word that is not canonical is read through `sgather`: the canonical word's Taylor model with every coefficient
  multiplied by the exact sign d_A d_B ⋯ and the radius unchanged.
- The Lie recursion stays on canonical words: dropping the outermost letter keeps the innermost non-T letter, so the
  parent of a canonical word is canonical (asserted when the plan is built).
- Each convolution (`conv_q`, `conv_seq_q`) evaluates cpfp.conv's formula for a canonical output word, reading its two
  sub-words through `sgather` whether or not they are canonical.
- The weights of QY = 2c·W_k + G·W_G contract the frame indices against weights that do not carry the sign. So QY
  is formed after the values have been filled to all 781 words, in chunks of 128 words, exactly as cpfp does.

**Validity (P-R).** A Taylor model (P, r) encloses f on the cell when |f(y) − P(y)| ≤ r at every point y of the cell.
Reversing the sign of every coefficient of P is exact in binary64, and the radius is unchanged, so (±P, r) encloses ±f.
By Claim R, `sgather` therefore returns an enclosure of X[w] at every point of the cell (every point of the cell has
phase 0). Every later operation is the frozen operation, applied to enclosures of the same functions:
- each convolution term, `smask`, the weights, `cpf.recovery` and `cpf.family_bounds` are TMK and Ball operations;
- TMK and Ball arithmetic encloses its result for any enclosing inputs (tmk.py's error model E1 to E4, unchanged).

So every output encloses the same quantity as before. No radius is dropped: radii are carried through `sgather`
unchanged, and every other radius is the engine's own. ∎

### 2.2 (L) Lanes along the cell axis

`cpfp.dense012` takes one rank-2 tensor at a time. For each component F_I with tag q it writes the value (times ρ^|q|),
the five first derivatives and the 25 second derivatives through `che.Chart.der(F, q, r, k₂)`. That function reads
nothing of the chart but `xp1` = 1 + x, and every operation in it is a BJet or TMK operation acting entrywise along the
last (cell) axis.

`cpfq.dense012_lanes` groups the components of all canonical words by (q, k₂) and concatenates their order-2 jets along
the cell axis (L lanes of nc cells). It calls `Chart.der` once per group on a stand-in object whose `xp1` is the chart's,
tiled L times, multiplies by ρ^|q| tiled the same way, and scatters the lanes back.

**Validity (P-L).** Each lane is the same function as before, and each operation is the same entrywise operation.
Two things can differ:
- BJet skips a coefficient pair only when a factor is identically zero on every lane. A pair that is zero on some lanes
  is now multiplied out, and gives exact zeros there.
- The term counts in the rounding bounds can grow.

Adding exact zeros to a floating sum leaves it exact, and a larger term count gives a larger γ_n, so both are covered by
tmk.py's E1 and E4. The output is an enclosure of the same quantities. Measured (§3.1): equal to the frozen per-tensor
result to 2.1 × 10⁻²¹ relative, radii equal to 2.2 × 10⁻¹⁶ relative. ∎

### 2.3 (B) The contractions batched over words

`cov2_w` and `tocov_w` are `Background0.cov2` and `cpfp.tocov` with the word as a free index of the same TK.einsum
calls, in chunks of 64 words. `point_vals_q` forms QY over chunks of 128 words. By E1 the bound holds for any summation
order, so the results are enclosures of the same quantities. ∎

### 2.4 What is not changed

The following run exactly as in cpfmod 58dc59e4:
- the jets (`cpl.jets_rho`, ĝ through prodbg in production);
- the frame and the recovery R90;
- the Gram and vertex bounds (`cpf.family_bounds` over `cpf.word_plan(m)`);
- the order N = max(5, m + 3) and K = 3;
- the batching of cells: every operation acts entrywise along the cell axis, as in cpfmod, so a batch changes what is
  computed together and not what is enclosed. cpfmod2 caps the batch at 1 for m ≥ 1 because `cpf.family_bounds` costs
  more per cell in a batch (§5), which is a cost choice.

The upper ends are therefore the frozen ones up to rounding-level differences in the radii (§3.2).

> **[R-WP-CPF2: (m7) measured on the cells tried, not a consequence of the proof. At an axis cell of tB2's ĝ at m ≤ 3 (t
∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]) the new route is looser than the frozen one by 2.3 × 10⁻⁹ on FD_2,
7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0 (R-WP-CPF2 §2.1, res/symprod_m3.json). Each new upper end is an enclosure
by its own proof (Claims R, P-L, P-B); the differences are measurements]**


## 3. The new route against the frozen one

### 3.1 Word by word (provisional seed 1, both charts)

`scripts/symtest.py 1` (log `logs/symtest1.log`, `res/symtest1.json`, 82 CPU-s, VmHWM 395 MB) takes two cells per chart:
- chart A, centred at (t, σ, x) = (−0.0625, −0.3125, −0.5);
- chart B, centred at (−0.0625, −0.3125, 0.5);
- half-widths 2^-8 and 2^-9.

At m ≤ 1 it compares the frozen route, computing each of the 31 words with k ≤ 2, with the new one (10 canonical words
read through `sgather`). Computed:

| comparison | chart A | chart B |
|---|---|---|
| h, D̂h, D̂²h at all 31 words: largest relative midpoint difference | 4.8 × 10⁻¹⁶ | 3.3 × 10⁻¹⁶ |
| the same: radius ratio new/frozen, largest both ways | 1 + 5.9 × 10⁻⁸, 1 + 1.7 × 10⁻⁸ | 1 + 4.5 × 10⁻⁸, 1 + 2.3 × 10⁻⁸ |
| the same at the 10 canonical words | 6.0 × 10⁻²¹; radii 1 + 6.7 × 10⁻¹⁶ | 6.7 × 10⁻²⁰; radii 1 + 6.7 × 10⁻¹⁶ |
| **control:** the sign put on frame index 2 instead of 3 | **0.49 (caught)** | **1.06 (caught)** |
| lanes (`dense012_lanes`) against `cpfp.dense012`, 9 tensors | 2.1 × 10⁻²¹; radii 1 + 2.2 × 10⁻¹⁶ | 1.6 × 10⁻²¹; radii 1 + 2.2 × 10⁻¹⁶ |
| P, a, B, QY of every word (120 arrays): midpoints | 4.1 × 10⁻¹⁵ | 8.4 × 10⁻¹⁵ |
| the same: radius ratio, largest both ways | 1 + 4.7 × 10⁻⁸, 1 + 1.1 × 10⁻⁸ | 1 + 3.1 × 10⁻⁸, 1 + 2.2 × 10⁻⁸ |
| upper ends of all 10 quantities (m ≤ 1), largest relative difference | 2.3 × 10⁻¹⁵ | 2.6 × 10⁻¹⁵ |

None of these is bitwise equal. A non-canonical word's frozen value is computed along a different path through the
engine (with z and z̄ exchanged), so its rounding differs. The radii differ by up to 6 × 10⁻⁸ relative, in both
directions, which moves an upper end by about 10⁻¹⁵. Both routes enclose the same quantity (§2).

CPU at m ≤ 1, two cells: word inputs 6.08 → 1.22 s (chart A) and 5.51 → 1.11 s (chart B); all word values 6.63 → 1.62 s
and 6.56 → 1.61 s. The derivative loops alone go from 0.53 to 0.08 s.

### 3.2 On the production background, m ≤ 3

The two cells of tB2b's chunk L00/c00100, element (2, 1), on the production ĝ through prodbg. Box (t, σ) =
[−0.1803, 0.1791] × [0.4735, 0.6840], x ∈ [−1, −0.875] and [−0.875, −0.75]. They are compared with WP-CPF's stored
frozen values (sidecar `cpf3`, cpfmod 58dc59e4, m ≤ 3, 155.36 CPU-s per cell) (`scripts/prodtime.py`,
`res/prod_m3_b1.json`; computed):

| | cell 200 (x ∈ [−1, −0.875]) | cell 201 |
|---|---|---|
| F_0_0 new / frozen | 55.05983675992071 / …075 (tighter, 7.8 × 10⁻¹⁶) | 42.36755130328027 / …025 (looser, 4.4 × 10⁻¹⁶) |
| F_1_0 | 946.1733332750579 / …574 (looser, 4.4 × 10⁻¹⁶) | 693.1797178430637 / …643 (tighter, 7.8 × 10⁻¹⁶) |
| F_2_0 | 22659.0870874167 / …705 (tighter) | 17118.36920666134 / …135 (tighter) |
| F_3_0 | 668775.1872052507 (equal) | 539779.1026070935 / …939 (tighter) |
| F_3_p | 8566.423971877904 (equal) | 6531.017864451269 (equal) |
| all 20 quantities | 11 tighter, 6 looser, 3 equal | 14 tighter, 2 looser, 4 equal |

Over the 40 upper ends: 25 tighter, 8 looser, 7 equal. The relative differences lie in [−1.9 × 10⁻¹⁵, +1.6 × 10⁻¹⁵].
The largest looser difference is 1.6 × 10⁻¹⁵ relative, which is rounding. So the new upper ends are the frozen ones to
rounding, and they contain whatever the frozen ones contain up to that amount.

> **[R-WP-CPF2: (m7) measured on the cells tried, not a consequence of the proof. At an axis cell of tB2's ĝ at m ≤ 3 (t
∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]) the new route is looser than the frozen one by 2.3 × 10⁻⁹ on FD_2,
7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0 (R-WP-CPF2 §2.1, res/symprod_m3.json). Each new upper end is an enclosure
by its own proof (Claims R, P-L, P-B); the differences are measurements]**


### 3.3 Containment of the independent float

PROVED by §2 for every point. Checked by `cpfself2.py`'s `contain` test against `ffloat` (WP-CPF's independent float,
provisional seed 1: a different engine and route):
- chart A at m ≤ 1, at the centre and two corners of a 2^-10 cell;
- chart B at m = 0.

Result (computed against FLOAT, `res/self2.json`): every upper end lies above the float at every point, 30 checks on
chart A (10 quantities × 3 points) and 15 on chart B (5 × 3). The control (R-WP-CPF n7: the TMK's own centre values
used as upper ends) falls below the float at a corner for 10 of the 10 quantities on chart A and 3 of the 5 on chart B,
so the test can fail.

On the production background there is no independent float. There the new upper ends equal the frozen ones to
1.9 × 10⁻¹⁵ relative (3.2), and the frozen ones were checked against the float by WP-CPF on the provisional background.

> **[R-WP-CPF2: (m5, m7) "production background": tB2's ĝ through prodbg. "Equal to 1.9 × 10⁻¹⁵": on the two cells of
§3.2; not general (m7)]**


## 4. The split (R-WP-CPF M1)

### 4.1 What it does, and why it is valid

`cpfsplit.py` cuts a leaf B into sub-boxes and returns, per quantity, the largest of the sub-boxes' upper ends. The
module then writes Q_raw = min(U_B, max_j U_j), where U_B is the leaf's own upper end and U_j that of sub-box j.

**Claim S (PROVED; inputs: cpfsplit.edges, sub_boxes and split_max as pinned, and the enclosure of §2 on each sub-box).**
For every point p of the leaf and every quantity Q of §2, Q(p) ≤ max_j U_j. Hence Q(p) ≤ Q_raw.

*Proof.*
1. On each axis that is cut into n parts, let lo and hi be the leaf's ends (binary64 numbers) and e_j = lo + j(hi −
   lo)/n, j = 0..n, computed exactly in rationals. Part j is [down(e_j), up(e_(j+1))], where down rounds to the largest
   binary64 number ≤ e_j and up to the smallest ≥ e_(j+1). Since lo and hi are binary64 numbers, down(e_0) = lo and
   up(e_n) = hi (`edges` asserts both). So each part contains [e_j, e_(j+1)] and lies in [lo, hi], and the union of the
   parts is [lo, hi].
2. The sub-boxes are all products of one part per axis (an axis that is not cut has the single part [lo, hi]). So every
   sub-box lies in B, and every point p of B lies in at least one sub-box B_j.
3. U_j is an upper end of Q over B_j by §2: every point of B_j, every radius and every rounding is included there. The
   quantity is the same function of the point on B_j as on B: the sub-box lies in the same element and on the same side
   of x = 0 as the leaf (a leaf never straddles x = 0, and cell_F asserts it of every box it is given), and the
   background does not depend on the box. So Q(p) ≤ U_j ≤ max_j U_j. A U_j that is not finite is read as +∞, which
   bounds anything.
4. U_B is also an upper end of Q over B, so the smaller of the two still bounds Q(p). ∎

The counts are a choice and play no part in the proof: any (ns, nt, nx) gives a valid upper end. `cover(box, subs)`
re-checks steps 1–2 exactly in rationals for the sub-boxes actually produced. The selftest runs it on 320 random leaves
and counts, including x cuts, and catches both controls: one sub-box left out, and the cut points rounded inward
(`cover`, §5).

> **[R-WP-CPF2: (n3) cpfmod2 never calls cover at run time; the selftest runs it on random leaves. At run time the
module rests on the proof, and edges asserts the two ends (cpfsplit.py l.55)]**


**The rule** (`counts`). On a leaf in the window, the smallest powers of two ns, nt with σ's half-width / ns ≤ 2^−aS and
t's / nt ≤ 2^−aT. When aX is given and one of the leaf's x ends is the axis (x = −1 or x = +1), also the smallest nx
with x's half-width / nx ≤ 2^−aX. Then, while ns·nt·nx > MAXSUB, the largest exponent is lowered by one. The window is
v < VMAX at the leaf's lower σ end, v read from the element's own chart (production: v = m′_j + h′_j σ, prodbg's box j;
provisional: cells.CHART.v_of_s). Interior cells are never split. The split computes m ≤ MS only (MS = 0 is the use
intended here); for m > MS a split leaf keeps its own upper end.

The x cut is restricted to the axis because of what §4.2 measures, and for a structural reason. The engine works in
ρ = √((1 + x)/2) on side A (and the mirror on side B). The leaf [−1, −1 + 2h] spans ρ ∈ [0, √h], which is 0.044 at the
leaf size 2h = 2^−8, against 0.018 for the next leaf and less for every later one. The axis leaf is by far the widest
in the engine's own coordinate.

**Recorded and refused.** The six numbers (aS, aT, MS, MAXSUB, VMAX, aX) are written in every sidecar
(`cpf_split_aS`, `cpf_split_aT`, `cpf_split_m`, `cpf_split_max`, `cpf_split_vmax`, `cpf_split_aX`), with the counts
used per cell (`cpf_ns`, `cpf_nt`, `cpf_nx`). A resume under other values is refused at import, before addq writes
config.json (§5). `cpfcheck2.py` recomputes the counts by the same rule from the store's boxes and refuses a sidecar
whose counts differ.

### 4.2 Measured at v = ½ on the production background (m = 0)

> **[R-WP-CPF2: (m5) on tB2's ĝ through prodbg, not p1A's; the leaves are tB2b's with p1A's level-0 half-widths.
R-WP-CPF2 reproduced every figure of the table below (res/splitrep.json)]**


`scripts/splitmeas.py`, `res/split_m0.json` (390 CPU-s, VmHWM 283 MB). The leaves are tB2b's element (2, 1), whose
level-0 cells have the same half-widths as p1A's element (2, 1) (2^−2.476, 2^−3.248, 2^−4: read from p1A's
levels/L00.npz), each bisected five times along every axis as the refinement does. That is the store's level-5 leaf,
half-widths 2^−7.476 (t), 2^−8.248 (σ), 2^−9 (x). All of them have t ∈ [0.74066, 0.75189] and σ ∈ [−1, −0.99342],
so v ∈ [0.5, 0.5053]. The comparison is the engine's centre values (FLOAT: cell_F with no enclosure) on 2^−30 boxes at
the leaf's 8 corners and centre, x kept 2^−16 inside the axis. The table gives U / max FLOAT − 1 for ℱ_(0,0), in %.
Since the true supremum is at least the largest sample, these figures over-state the true excess δ_in. The budget is
δ_in ≤ 0.199 % (0.200 % at v = ½).

| x leaf | (ns, nt) = (1, 1) | (2, 1) | (4, 1) | (8, 1) | (8, 2) |
|---|---|---|---|---|---|
| [−1, −0.99609] (axis) | 0.237 | 0.217 | 0.241 | 0.262 | 0.266 |
| [−0.75, −0.74609] | 0.157 | 0.055 | 0.023 | 0.012 | 0.011 |
| [−0.5, −0.49609] | 0.452 | 0.142 | 0.053 | 0.023 | 0.024 |
| [−0.05078, −0.04688] | 1.033 | 0.265 | **0.072** | 0.022 | 0.023 |
| [0.99609, 1] (axis) | 0.719 | 0.244 | **0.144** | 0.135 | 0.141 |
| CPU-s per leaf (m = 0), mean of the five | 4.0 | 6.6 | 9.9 | 13.5 | 27.3 |

(computed; FLOAT samples). In every leaf the largest sample is at the corner (t, σ) = (0.75189, −0.99342), the upper
t and σ ends, at the x end nearer the axis or at the leaf's upper x end.

Read off the table:
- **σ is what needs cutting** at this leaf shape. Four parts in σ (half-width 2^−10.25) bring every leaf off the axis to
  0.072 % or less, and the leaf at x = +1 to 0.144 %. Two parts are not enough at x ≈ −0.048 (0.265 %) or at x = +1
  (0.244 %).
- **Cutting t adds nothing** at the level-5 t half-width 2^−7.476: (8, 2) equals (8, 1) to within 0.006 points.
- **At the axis leaf x ∈ [−1, −0.99609] no σ or t cut helps.** The best is 0.217 %, at (2, 1), and finer cuts are
  worse. The module never loses by this, because it keeps the smaller of the leaf's own upper end and the split one,
  but the leaf is not brought under 0.199 %.

**The axis leaf** (`scripts/axisprobe.py`, `res/axisprobe.json`, 105 CPU-s). First, is the sample at fault? At the
corner (t, σ) = (0.75189, −0.99342), the centre value of ℱ_(0,0) at x = −1 + d for d = 2^−30 … 2^−6 is linear in d
near the axis and largest at the axis. It is 0.0869283190 at d = 2^−30, against 0.0869276104 at d = 2^−16, the sample
point: a difference of 8 × 10⁻⁶ relative. So the sampling explains none of the 0.237 %. Second, the leaf cut in x
(computed: the largest sub-box upper end):

| cut (x parts, σ parts) | max U of ℱ_(0,0) | over the axis value 0.0869283190 |
|---|---|---|
| (1, 1), the leaf | 0.0871335993 | 0.236 % |
| (4, 1) | 0.0869933511 | 0.075 % |
| (16, 1) | 0.0869648807 | 0.042 % |
| (4, 4) | 0.0869622817 | 0.039 % |

The true supremum lies between the largest FLOAT value, 0.0869283190, and the smallest upper end, 0.0869622817. So the
leaf's own δ_in lies between 0.197 % and 0.236 %, which does not certify 0.199 %. Four parts in x certify it with
margin: δ_in ≤ 0.075 %. **The x width at the axis is what costs there**, and that is why the module cuts x at the axis
leaves (aX), and nowhere else.

**ℱ_(0,+) at v = ½** is tiny: its largest sample is 7 × 10⁻⁸ to 1.4 × 10⁻⁷ (FLOAT), against ℱ_(0,0) ≈ 0.07–0.15 on
the same leaves. Its upper end is 2 to 3 times that off the axis and about 88 times at the two axis leaves
(6.9 × 10⁻⁶; FLOAT 7.9 × 10⁻⁸ at x = −1). At the axis the σ and t cuts do not move it. Four x parts bring it to
4.9 × 10⁻⁷, and sixteen to 1.4 × 10⁻⁷. Off the axis the t cut is what moves it: (8, 2) takes x ≈ −0.048 from 187 % to
7 %. WP-CPF's budget for ℱ_(0,+) is ε_req ≥ 1,310 % at its nodes (WP-CPF.md §4.1), which is relative to the stub's
input there, not to ℱ_(0,+) itself. Whether 6.9 × 10⁻⁶ at the axis leaf stays under the stub cannot be read from this
pass, which does not compute the stub. In absolute terms it is 8 × 10⁻⁵ of ℱ_(0,0) on the same leaf. The x cut reduces it
by about an order of magnitude but leaves it 3 to 6 times its float (§4.6), so the question stays open (§10). ℱ_(0,−),
ℱ_(0,∥) and ℱ^D_0 are under 0.5 %, 12 % and 7 % at every leaf and cut. Their budgets are at least 31 % (ℱ^D enters only
through the coupling bound, §8.2).

### 4.3 Coarser t (leaves at level 4 in t)

`res/split_m0_t4.json` (75 CPU-s). The same σ and x leaf as §4.2 at x ≈ −0.048 (σ ∈ [−1, −0.99342], x ∈ [−0.05078,
−0.04688]), but with t bisected only four times: t ∈ [0.74066, 0.76312], half-width 2^−6.476, twice the level-5 width.
U / max FLOAT − 1 in % (FLOAT at the 8 corners and the centre; computed against FLOAT):

| (ns, nt) | sub-boxes | ℱ_(0,0) | ℱ_(0,+) | ℱ_(0,−) | ℱ_(0,∥) | ℱ^D_0 | CPU-s |
|---|---|---|---|---|---|---|---|
| (1, 1) | 1 | 1.010 | 1,335 | 0.296 | 5.12 | 1.99 | 4.0 |
| (1, 2) | 2 | 1.034 | 187 | 0.094 | 4.99 | 1.76 | 6.0 |
| (4, 1) | 4 | **0.083** | 1,059 | 0.164 | 0.45 | 0.36 | 9.3 |
| (4, 2) | 8 | **0.072** | 68.5 | 0.012 | 0.33 | 0.12 | 13.0 |
| (8, 2) | 16 | 0.022 | 42.8 | 0.011 | 0.10 | 0.05 | 24.0 |

At this t width too, σ is what ℱ_(0,0) needs: four σ parts give 0.083 % without a t cut, and the t cut adds 0.011 points.
The t cut is what ℱ_(0,+) needs (1,059 % → 69 %), and it is cheap at this shape. The rule's aT = 7.35 gives nt = 2 on
any leaf whose t half-width exceeds 2^−7.35, so this leaf is split (4, 2), 8 sub-boxes, and a level-5 leaf
(2^−7.476 on elements (2, ·), 2^−7.4 on elements (1, ·)) is not cut in t. (1, 2) is worse than (1, 1) for ℱ_(0,0)
(the split maximum over two sub-boxes exceeds the leaf's own upper end); the module keeps the smaller, so this costs
nothing but time.

### 4.4 Away from v = ½: the window

How far above σ = −1 the excess stays over budget decides the window. The same level-5 leaf shape (tB2b's element
(2, 1), t ∈ [0.74066, 0.75189]) at the σ leaves above the first, and at v ≈ 0.68 and 1.0 (`res/split_m0_s*.json`,
`res/split_m0_v07.json`, `res/split_m0_v10.json`; 2 to 3 CPU-min each; computed against FLOAT, 9 points). ℱ_(0,0),
U / max FLOAT − 1 in %, unsplit / split (4, 1):

| σ leaf (index from σ = −1) | v at its lower end | budget | x leaf at −1 (axis) | x ≈ −0.5 | x ≈ −0.048 | x leaf at +1 (axis) |
|---|---|---|---|---|---|---|
| [−1, −0.99342] (0) | 0.5000 | 0.200 | 0.237 / 0.241 | 0.452 / 0.053 | 1.033 / 0.072 | 0.719 / 0.144 |
| [−0.99342, −0.98684] (1) | 0.5053 | 0.200 | 0.183 / 0.175 | 0.209 / 0.025 | 0.521 / 0.037 | 0.401 / 0.096 |
| [−0.98684, −0.98027] (2) | 0.5107 | 0.229 | 0.163 / 0.155 | 0.131 / 0.016 | 0.350 / 0.026 | 0.295 / 0.082 |
| [−0.97369, −0.96711] (4) | 0.5214 | 0.229 | 0.144 / 0.137 | 0.071 / 0.009 | 0.213 / 0.016 | 0.213 / 0.073 |
| [−0.95395, −0.94737] (7) | 0.5374 | 0.229 | 0.129 / 0.124 | 0.039 / 0.005 | 0.135 / 0.011 | 0.169 / 0.072 |
| [−0.90133, −0.89475] (15) | 0.5801 | 0.229 | 0.105 / 0.100 | 0.018 / 0.003 | 0.067 / 0.007 | 0.146 / 0.082 |
| [−0.78292, −0.77634] | 0.6762 | 0.52 | 0.082 / 0.070 | | 0.024 / 0.003 | |
| [−0.38823, −0.38165] | 0.9965 | 1.10 | | | 0.011 / – | |

ℱ_(0,0) itself grows fast away from v = ½: its largest sample is 0.087–0.15 on the first σ leaf, 2.5 at v ≈ 0.68 and
6.2 at v ≈ 1.0, while the enclosure's absolute width changes little. That is why the relative excess is concentrated
in the first few σ leaves. Unsplit, every leaf from index 4 up is under 0.229 %; leaves 0 to 2 are over, and leaf 3
(not measured) lies between 0.350 % and 0.213 %. Split (4, 1), every leaf off the axis is at most 0.144 %, and the axis
leaves at x = −1 are brought down by the x cut (§4.2).

**Chart 2 (v ∈ [1.96, 3.50] on p1A; the band [3, 3.6) has budget 1.30 %).** The production background of element (2, 2)
(its blocks are in the tB2 case the pilot reads), with p1A's own level-0 plan for that element (a copy of
S/wpdp/runs/p1A/levels/L00.npz, read only, in `res/p1A_L00.npz`; level-0 half-widths 2^−2.476, 2^−3.322, 2^−4), bisected
five times: level-5 leaves with half-widths 2^−7.476, 2^−8.322, 2^−9 (`res/split_m0_j2_*.json`, about 2.3 CPU-min each;
computed against FLOAT). ℱ_(0,0), unsplit / (4, 1):

| σ leaf | v at its lower end | x leaf at −1 (axis) | x ≈ −0.048 | x leaf at +1 (axis) |
|---|---|---|---|---|
| [0.66246, 0.66870] | 3.297 | 0.798 / 0.360 | 0.161 / 0.017 | 0.296 / 0.204 |
| [0.89367, 0.89992] (the top of p1A's domain) | 3.495 | 0.175 / 0.146 | 0.015 / 0.004 | 0.186 / 0.140 |

Every value is under the band's 1.30 %, the largest (0.798 %) at the axis. ℱ_(0,−), ℱ_(0,∥) and ℱ^D_0 reach 1.02 %,
1.06 % and 1.02 % at the leaf at x = +1 (v ≈ 3.30), against budgets of at least 31 %. So chart 2 needs no split, and the
window, which is read from the leaf's lower σ end on its own element's chart, never reaches it.

### 4.5 The m ≥ 1 precision at these leaves

The split computes m = 0 only. What a level-5 leaf at v = ½ gives at m ≥ 1 unsplit (computed against FLOAT;
`res/split_m1.json`, 48.6 CPU-s, the 8 corners and centre; `res/split_m3.json`, 69.7 CPU-s, the centre only, which
over-states the excess more, since the supremum is at a corner):

| quantity | x ≈ −0.048, m ≤ 1 (9 points) | axis leaf x ∈ [−1, −0.99609], m ≤ 1 (9 points) | x ≈ −0.048, m ≤ 3 (centre only) |
|---|---|---|---|
| ℱ_(1,0) | 0.037 % | 0.192 % | 1.71 % |
| ℱ_(1,−) | 0.084 % | 0.114 % | 101 % |
| ℱ_(1,∥) | 1.12 % | 0.29 % | 102 % |
| ℱ_(1,+) | 16.8 % | 163 % | 359 % |
| ℱ^D_1 | 0.96 % | 0.19 % | 102 % |
| ℱ_(2,0), ℱ_(2,−), ℱ_(2,∥), ℱ^D_2 | | | 0.93, 0.62, 1.15, 0.76 % |
| ℱ_(2,+) | | | 182 % |
| ℱ_(3,0), ℱ_(3,−), ℱ_(3,∥), ℱ^D_3 | | | 0.69, 0.81, 0.73, 0.79 % |
| ℱ_(3,+) | | | 5.1 % |
| CPU-s per leaf | 4.7 | 4.2 | 39.9 |

(In the last column the m = 0 and m = 1 entries are not comparable with the others: against the centre value alone they
read 102 % for ℱ_(0,0) where the 9-point figure is 1.03 %.) The m ≥ 1 inputs need no tightness: WPE §5.3 measured that
scaling all of them by 3 moves λ_max by less than 0.001 (§8.1). The largest figure here, 163 % for ℱ_(1,+) at the axis
leaf, is under that factor. So the split stays at m = 0 (MS = 0), as the brief asks, and m ≥ 1 keeps the leaf's own
upper end.

### 4.6 Where it applies, and how deep

**Recommended setting: `WPCPF_SPLIT=10.2,7.35,0,16,0.6,11`** (aS, aT, MS, MAXSUB, VMAX, aX), under the new NAME
**cpf2**.

- **Which m.** m = 0 only (MS = 0): §4.5.
- **Where.** Leaves whose lower σ end lies at v < 0.6 on their element's chart: on p1A, σ < −0.8768 in the elements
  (1, 1) and (2, 1), and nowhere in chart 2. Unsplit, the first three σ leaves above v = ½ exceed the budget and the
  fourth is unmeasured; the fifth (v from 0.5214) is at 0.213 %, which is under its band's 0.229 % but over the strict
  0.199 %. 0.6 is the upper end of the 0.229 % band. Above it the largest unsplit excess measured is 0.082 %
  (v ≈ 0.68) against 0.52 %, and in chart 2 it is 0.798 % against 1.30 %. The margin costs little: it adds 15 σ
  leaves (indices 4 to 18) at about 6 CPU-s each.
- **How deep.** σ to half-width at most 2^−10.2, t to at most 2^−7.35, x on the axis leaves to at most 2^−11, at most
  16 sub-boxes. At the store's level-5 leaves (2^−7.476 or 2^−7.4, 2^−8.248, 2^−9) that is (ns, nt, nx) = (4, 1, 1) off
  the axis and (4, 1, 4) at the two axis leaves; a leaf twice as coarse in t gets (4, 2, 1), and t is cut on every leaf
  coarser than 2^−7.35, which is what the brief asks of leaves coarser than about 2^−7.4. aS = 10.2 rather than a round
  number makes the level-5 σ width 2^−8.248 take exactly 4 parts.
- **What it gives at the measured leaves** (computed against FLOAT, which over-states δ_in). At v = ½ with the module's
  own counts: 0.072 % at x ≈ −0.048 and 0.053 % at x ≈ −0.5 under (4, 1, 1); 0.039 % at the axis leaf x ∈ [−1, −0.99609]
  and 0.054 % at x ∈ [0.99609, 1] under (4, 1, 4) (`scripts/axisplus.py`, `res/axisplus.json`, 115.7 CPU-s: cpfsplit's
  counts and split_max with nx, as cpfmod2 calls them, against the float at the corners, the centre and eight points
  approaching the axis). At the higher σ leaves (4, 1) alone gives at most 0.037 % off the axis, and at the axis leaves
  the module's value is at most the leaf's own, 0.183 % or less. So every measured leaf in the window is under 0.199 %,
  and every one outside it is under its band's budget. ℱ_(0,+) is 234–491 % over its float at the axis leaves even
  with the x cut (its float there is about 8 × 10⁻⁸), and ℱ_(0,∥) and ℱ^D_0 are at most 0.32 % and 0.16 %.
- **Cost.** About 1.5 CPU-s per sub-box at m = 0 (§7.1): +5.9 CPU-s on a (4, 1, 1) leaf, about +26 on an axis leaf, +9
  on a (4, 2, 1) leaf; on p1A about 3.3 % of the leaves are in the window if refinement is uniform, so the split adds
  about 0.4 % to the pass (estimated).
- **Coarser leaves in the window** are cut as far as MAXSUB allows. That tightens them (56–76 % at level 0, §6.3) but
  cannot bring a level-0 or level-1 leaf near v = ½ to 0.2 %: the budget there is met at the level-5 leaf shape, and
  whether p1A refines that strip to level 5 is a matter for its refinement, not for this module.

## 5. The module cpfmod2.py

`S/wpcpf2/code/cpfmod2.py`, function `F`, run by the store's `wpd.py addq RUN NAME cpfmod2.py F` under either wpd.py
(1477e3e6 or c0bb1c5a). It writes the same 24 names per m as cpfmod: F_m_{p,m,par,0}, FD_m and FY_m (= F_m_0), each
twice. `Q_raw` is the cell's own outward upper end. `Q = min(Q_raw, Q of the parent)`, the parent's value read from the
parent chunk's sidecar of the same NAME, which must be bound (WPE-K Lemma 3). The bounds are those of cpfq.py (§2) and,
on a split leaf, those of cpfsplit.py (§4).

**Settings** (environment). All but BATCH and MEMCAP are recorded in every sidecar, and a resume under other values is
refused:

| variable | values | meaning |
|---|---|---|
| `WPCPF_RUN`, `WPCPF_NAME` | required | the store and the NAME given to addq |
| `WPCPF_MMAX` | 0..3 (default 3) | the largest m on a leaf |
| `WPCPF_IMAX` | −1..MMAX (default MMAX) | the largest m on an interior cell; above it Q_raw = +∞ |
| `WPCPF_SPLIT` | `none` (default) or `aS,aT,MS,MAXSUB[,VMAX[,aX]]` | the split of §4 on leaves whose lower σ end lies at v < VMAX (default: every leaf), for m ≤ MS; aX (default −1, no x cut) cuts x on the leaves that touch the axis x = ±1 |
| `WPCPF_BATCH` | default 8, capped by CAP = {0: 8, 1: 1, 2: 1, 3: 1} | cells per batch at each m |
| `WPCPF_MEMCAP_MB` | default 2400 | memguard: exit 86 above it |

**Why CAP is {0: 8, 1: 1, 2: 1, 3: 1}.** The frozen `cpf.family_bounds`, which the module still calls at m ≥ 1, costs
more per cell in a batch of two than alone (§1: 33.4 against 13.8 CPU-s per cell at m ≤ 3, 4.09 against 1.38 at m ≤ 2,
computed), so m ≥ 1 is run one cell at a time. At m = 0 batching pays (rec is shared), and 8 is the batch the selftest
and split measurements used. The cap is a cost choice only: batching does not change a bound (§2.4), and the values
at batch 1 and batch 2 agree to 2.1 × 10⁻¹⁵ relative (computed).

**PIN, binding, memguard.** At import cpfmod2 checks the md5 of the 25 files its computation reads (cpfq, cpfsplit, cpf,
cpfp, cpl, memguard, elements, elemfile, phic, prodbg, g0's jets and sources and its two tables, ref's two final3 tables,
and the nine eng/ modules) and refuses if any differs. Each sidecar records NAME, the module's md5, the background, its
chunk's sha256 and the eight settings, and a parent's value is used only from a sidecar that matches in all twelve (the
selftest's `bind` alters each in turn and each is refused). memguard starts at import and exits 86 above
WPCPF_MEMCAP_MB. The refusals are listed under m5 below and tested by `refuse` (§6.1).

`WPCPF_FINE`, cpfmod's setting, is refused, so that a command line written for cpfmod cannot run this module by
mistake.

A cell is **interior** when it is the parent of a cell of the store's level plans as they stand when its chunk is
processed. This is the same rule as wpd.py's `refined_marks`, which `verify` and the `k3at` reader use to pick the
cover's leaves. Every other cell is a leaf. Refinement only adds cells, so a cell classified as interior stays interior.
A leaf may later become interior; it has then been computed in full, which costs time but is not wrong.

**Recorded per cell** besides the 24 × (MMAX + 1) values:
- `cpf_cpu`;
- the eight settings: `cpf_mmax`, `cpf_imax`, `cpf_split_aS`, `cpf_split_aT`, `cpf_split_m`, `cpf_split_max`,
  `cpf_split_vmax`, `cpf_split_aX`. With no split the last six are (0, 0, −1, 1, 0, −1);
- `cpf_mhere`, the m computed here;
- `cpf_interior`, `cpf_level`;
- `cpf_ns`, `cpf_nt`, `cpf_nx`, the split counts used (1, 1, 1 on a cell that is not split);
- `cpf_wpd`, the first 12 hex digits of the md5 of the wpd.py that ran it, as an integer (exact in binary64).

**The findings of R-WP-CPF that this module answers:**
- **n8.** The docstring states what the module does now (IMAX, SPLIT, the leaves), and quotes no stale memory figure.
- **n9.**
  - `_settings_check` reads every complete sidecar of NAME in the store, and refuses unless each is bound to this module,
    this NAME, the background and its chunk's current bytes, and carries the eight settings.
  - `_engine_check` compares the store's code/ record with the files here and with every engine module already loaded
    by wpd.py.
  - It requires the wpd.py that runs the process (`sys.argv[0]` or `__main__`) to be the store's recorded wpd.py, or one
    of 1477e3e6 (WP-D) and c0bb1c5a (WP-L4's patch).
- **m5.** Every refusal that can be decided before addq registers NAME is now decided at import (`_precheck`), on the
  store as it stands:
  - the level plans (a level-0 cell with a parent, a parent outside the plans, in another element or not containing its
    child);
  - every complete chunk (a chunk spanning two elements, boxes that are not cells of its level);
  - every chunk still without a sidecar of NAME: its cells' parent chunks must be complete, so that their sidecars are
    written first in addq's level order;
  - every existing sidecar's binding and settings (n9).

  Left at run time, because they cannot be known at import:
  - memory (memguard, exit 86);
  - a store that changes while addq runs: a chunk or a level written after the import. The same checks are repeated
    when F runs, and they refuse there;
  - a cell whose computation raises: it is halved down to one cell, and a single failing cell is written as +∞.

  wpd.py's addq writes the registration in config.json between the import and the first chunk. That cannot be moved
  without editing wpd.py, which the brief forbids. After a run-time refusal the registration stays, and `verify` reports
  every chunk without the sidecar until a later pass completes it. Nothing is half-written: wpd.py writes each sidecar
  atomically.
- **m6.** The s1x fixture's level-1 plan lacked `nchunk`. On the copy in S/wpcpf2/pilot/s1x it was added (`nchunk = 1`,
  the one chunk the plan names) and the .sha256 renewed. The original is kept as res/s1x_L01_orig.npz. See §6.2 for what
  verify then says.

> **[R-WP-CPF2: (n2) cpfmod2's reader (cpfmod2.py l.171–181) reads 'chunk', not 'nchunk', and cpfmod2 runs on the
original fixture (addq rc 0, cpfcheck2 0). The readers of nchunk are wpd.py's cmd_refine (l.729) and cmd_verify (l.897).
The edit was not needed for the module]**

- **m9.** IMAX (§8).

## 6. Tests

### 6.1 The selftest

`code/cpfself2.py` (ce4889dc), run at module md5 fb70b41c: **21 of 21 pass, and every negative control is caught**
(`logs/self2.log`, `res/self2.json`; 151.7 CPU-s, VmHWM 453 MB; computed). R-WP-CPF's gram2 and vertex2 are kept
unchanged from cpfself 94fc807d. The new claims and their controls:

| test | what it checks | control (must fail, and does) |
|---|---|---|
| symA, symB | the reflection plan (R): 31 words from 10 canonical, against cpfp word by word, both charts: 2.1 × 10⁻¹⁶ and 1.8 × 10⁻¹⁶, intervals overlap | the sign on the wrong frame index: 0.49 and 1.06 |
| lanesA, lanesB | the lanes (L) against cpfp.dense012: midpoints equal, radii within 1.3 × 10⁻²³ | lanes grouped by q alone: 0.30 and 0.56 |
| routeA, routeB | every compact value (P, a, B, QY) against cpfp, and cell_F's upper ends: 1.2 × 10⁻¹⁵ and 2.6 × 10⁻¹⁵ | one canonical word's h scaled by 1 + 10⁻⁶: caught at 7.8 × 10⁻⁷ and 8.2 × 10⁻⁷ |
| containA, containB | the upper ends above ffloat (FLOAT, independent) at the centre and two corners: 30 and 15 checks | the TMK's centre values as upper ends: 10 of 10 and 3 of 5 below the float |
| cover | `cover` on 320 random leaves and counts, x cuts included | one sub-box left out; cut points rounded inward |
| counts | the rule of §4.1 on 300 random leaves (152 at the axis, 73 outside the window) | the same checks on counts called without the window |
| split | the split maximum above ffloat at the centre of every sub-box and the leaf's corners (12 points), σ-t on chart A and σ-x at the axis x = −1 | the smallest over sub-boxes in place of the largest |
| meet | Q = min(Q_raw, Q_parent) is under both, a non-finite Q_raw is +∞, a split leaf meets its parent the same way: 2,000 pairs and 500 split leaves | max in place of min |
| interior | interior iff parent of a cell of the plans | the plans without level 1 |
| pin | every PIN md5 (25 files) | a wrong md5 in PIN refuses |
| refuse | 14 refusals (no env, NAME or RUN mismatch, function not F, engine md5, MMAX out of range, FINE set, SPLIT malformed, aX out of range, the second sidecar under other settings, a wpd.py not on record, a parent chunk not complete, a chunk spanning two elements, ...): each exits 1 before any write | the consistent call loads and leaves config.json as it was |
| bind | a parent sidecar is used only if bound: each of 12 fields altered (NAME, md5, background, chunk, the eight settings) is refused | the bound sidecar is accepted |


> **[R-WP-CPF2: (m3, m2) symA/symB and route check Claim R for words of length ≤ 2 only (cpfself2.py l.76–95, mm = 1); a
wrong sign on one length-3 or length-4 word passes 21 of 21. The fixed cpfself2.py a1efe38b adds t_sym4 (k ≤ 4, flip
controls caught at 0.157 and 0.939) and a refuse case for a runner not named wpd.py: 22 of 22, 263 CPU-s. No test runs
cpfcheck2 (n5)]**

### 6.2 The pilot stores, under both wpd.py

`scripts/pilots.sh` (log per run `logs/pilot_STORE_vV.log`, queue `logs/self_pilots_q.log`) ran addq with cpfmod2
(fb70b41c) on a fresh copy of each pilot store in S/wpcpf2/runs/, then the store's own `wpd.py verify`, then
`cpfcheck2.py` with the same settings. v1 is wpd.py 1477e3e6 (S/wpdp/wpd.py), v4 is c0bb1c5a
(S/rwpl4/code_fix/wpdp/wpd.py). Computed:

| store | wpd | MMAX, IMAX, SPLIT | addq | verify | cpfcheck2 | CPU-s per cell | VmHWM |
|---|---|---|---|---|---|---|---|
| tB2b (2 cells, production) | v1 | 3, 3, `10.2,7.35,0,4,inf,11` | 0 | 0 (0 problems) | 0 | 48.5 | 364 MB |
| s1x (8 + 8 cells) | v1 | 1, 0, `10.2,7.35,0,4,1.7,11` | 0 | **1** (fixture) | 0 | 8.8, 3.9, 10.0 | 404 MB |
| s1 (8 cells) | v1 | 2, 2, none | 0 | 0 | 0 | 8.6, 8.0 | 333 MB |
| s2 (16 cells) | v1 | 2, 2, none | 0 | 0 | 0 | 8.0 | 332 MB |
| tB2 (2 cells, production) | v1 | 2, 2, none | 0 | 0 | 0 | 8.3 | 209 MB |
| tB2b | v4 | 0, 0, none | 0 | 0 | 0 | 3.4 | 121 MB |
| s1x | v4 | 0, −1, `10.2,7.35,0,2` | 0 | **1** (fixture) | 0 | 4.8, 5.0, 4.3 | 403 MB |
| s1 | v4 | 0, 0, none | 0 | 0 | 0 | 2.5, 2.0 | 330 MB |
| s2 | v4 | 0, 0, none | 0 | 0 | 0 | 1.6 | 393 MB |
| tB2 | v4 | 0, 0, none | 0 | 0 | 0 | 3.1 | 121 MB |

(CPU per cell is per chunk; VmHWM is the addq process.) On the tB2b production cells the counts written were
(ns, nt, nx) = (1, 2, 2) on cell 200, which touches the axis, and (2, 2, 1) on cell 201, as the rule gives at
MAXSUB 4. On s1x with IMAX 0 the interior cell 936 carries m = 0 only and +∞ at m = 1 (6 values), which cpfcheck2
accepts because 936 is a parent in the level plans; with IMAX −1 it carries +∞ at every m. cpfcheck2 counted 96 and
48 child-under-parent (isotony) checks on s1x, all satisfied.

**s1x's verify.** It fails under both wpd.py with `KeyError: 'meta is not a file in the archive'`, raised while
loading L01/c00000.npz. That chunk is a stub: it holds only box, elem, id, parent and plev (no meta, no QN values, no
pq). On an untouched copy of the fixture, before any cpf2 sidecar exists (`runs/s1x_untouched_v1`, `_v4`;
`logs/s1x_untouched_v1.log`, `_v4.log`), verify fails the same way under both wpd.py, after reporting level 0 as
"2 complete and consistent". So the failure is the fixture's and not the module's. Level 0 of s1x verifies, and
cpfcheck2 checks every chunk including the stub's sidecar.

> **[R-WP-CPF2: (n1) see the note at l.89: the copy was not untouched]**


**m6.** The s1x level-1 plan had no `nchunk` field, which made the module's level-plan reader raise KeyError 'nchunk'.
On the copy in S/wpcpf2/pilot/s1x the field was added (`nchunk = 1`) and the .sha256 renewed; the original is kept as
res/s1x_L01_orig.npz.

> **[R-WP-CPF2: (n2) see the note at l.617]**


### 6.3 Against the frozen module, cell by cell

`scripts/cmpfrozen.py RUN cpf2 OLD` compares each Q_raw with the frozen sidecar of the same cell (`res/cmp/*.json`;
computed). "Tighter" means new < frozen.

| run vs frozen sidecar | cells | equal | tighter | looser | relative difference |
|---|---|---|---|---|---|
| s1 v1 vs cpf (m ≤ 2) | 8 | 15 | 78 | 51 | [−2.6, +2.2] × 10⁻¹⁵ |
| s2 v1 vs cpf | 16 | 37 | 174 | 77 | [−3.6, +1.8] × 10⁻¹⁵ |
| tB2 v1 vs cpf | 2 | 4 | 23 | 9 | [−1.7, +0.9] × 10⁻¹⁵ |
| s1, s2, tB2, tB2b v4 (m = 0) vs cpf / cpfm0 | 28 | 19 | 80 | 72 | [−1.8, +1.6] × 10⁻¹⁵ |
| tB2b v4 (m = 0) vs cpf3 (m ≤ 3) | 2 | 0 | 12 | 0 | [−5.1, −0.8] × 10⁻¹⁴ |
| s1x v1, unsplit leaves vs cpf | 4 | 9 | 21 | 18 | [−1.3, +1.3] × 10⁻¹⁵ |
| **s1x v1, split leaves vs cpf** | 11 | 0 | 126 | 6 | [−0.764, +8.9 × 10⁻¹⁶] |
| **s1x v4, split leaves (m = 0, (1, 2)) vs cpf** | 15 | 0 | 90 | 0 | [−0.631, −0.0078] |
| **tB2b v1, split leaves vs cpf3** | 2 | 8 | 34 | 6 | [−0.634, +1.6 × 10⁻¹⁵] |

On unsplit cells the new upper ends are the frozen ones to rounding: the largest looser difference anywhere is
2.2 × 10⁻¹⁵ relative. The one block that is uniformly tighter by more than rounding, tB2b at m = 0 against cpf3, is
the frozen route's own spread: frozen cpfmod gives the same cell 55.05983675992075 at m ≤ 3 and 55.05983675991916 at
m = 0 (cpfm0), and the new m = 0 value equals cpfm0's to 1.8 × 10⁻¹⁶.

> **[R-WP-CPF2: (m7) measured on the cells tried, not a consequence of the proof. At an axis cell of tB2's ĝ at m ≤ 3 (t
∈ [0, 0.03125], σ ∈ [−1, −0.96875], x ∈ [0.96875, 1]) the new route is looser than the frozen one by 2.3 × 10⁻⁹ on FD_2,
7.3 × 10⁻¹¹ on FD_3 and 1.4 × 10⁻¹¹ on F_2_0 (R-WP-CPF2 §2.1, res/symprod_m3.json). Each new upper end is an enclosure
by its own proof (Claims R, P-L, P-B); the differences are measurements]**


On split leaves the split lowers every m = 0 upper end and leaves m ≥ 1 at rounding (the 6 looser values are m ≥ 1,
at most 1.6 × 10⁻¹⁵). ℱ_(0,0) falls by 56–76 % on the level-0 cells (half-widths 2^−2.4 and larger, cut 4 ways) and by
8–16 % on s1x's level-1 cells; at m = 0 alone with two σ parts it falls by 4–63 %. Against cpf0 (frozen, FINE 0) the
children's m = 1 values are compared with +∞, so the "−1.00" there means only that cpf0 left them unset.

### 6.4 Containment of the independent float on the pilot runs

`scripts/floatcheck.py` evaluates WP-CPF's independent float (ffloat: a different engine and route, provisional seed 1)
at the centre and the 8 corners of a cell (an axis corner taken 2^−16 inside), for every m the cell computed, and checks
every cpf2 upper end (Q_raw) against every value (computed against FLOAT). ffloat costs about 4.5 CPU-min per cell at
m ≤ 2, so a few cells were taken, the split leaves among them:

| run | cells | m | checks | below the float | smallest U / float |
|---|---|---|---|---|---|
| s1 v1 (no split) | 936, 937 | ≤ 2 | 270 | 0 | 1.614, 1.473 |
| s1x v1, split leaves | 937 (level 0, (ns, nt, nx) = (2, 2, 1)), level-1 ids 0 ((1, 2, 2), at the axis) and 4 ((2, 2, 1)) | ≤ 1 | 270 | 0 | 1.066, 1.028, 1.014 |
| s2 v1 (no split) | 2992 | ≤ 2 | 135 | 0 | 1.994 |

(`res/float_s1x.json`, `res/float_s2.json`; s1 from `logs/float_s1_partial.log`, a run of 8 cells stopped after two
for time, which printed each cell's result as it finished.) Every upper end contains the float. The split leaves are the
tightest: on s1x's level-1 cell 4 the smallest ratio is 1.014. On the production background there is no independent
float; there the new upper ends equal the frozen ones to rounding (§6.3), and the split's containment rests on Claim S
and the selftest's `split` test, which checks it against the float on the provisional background.

> **[R-WP-CPF2: (m5, m7) see the notes at l.45 and l.29]**


## 7. Costs, and where the addq goes on p1A

### 7.1 Per cell (production background, tB2b's and tB2's cells)

All CPU-s per cell, one process, nice 19, one BLAS thread (computed; `res/prod_*.json`, pilot logs):

| m computed | frozen cpfmod 58dc59e4 | cpfmod2, no split | VmHWM (cpfmod2) | with the split (leaf in the window) |
|---|---|---|---|---|
| m = 0 | 3.46 | 3.75 (batch 1 and 2); 3.1–3.4 in the pilots | 111–121 MB | + about 5.9 for (4, 1, 1), + 9 for (4, 2, 1), + about 26 at an axis leaf (16 sub-boxes) |
| m ≤ 2 | 23.28 | 8.22 (batch 1); 8.3 in the pilot | 208 MB | the same additions |
| m ≤ 3 | 155.36 | 45.49 (batch 1); 48.5 in the tB2b pilot with 4 sub-boxes per cell | 365 MB (frozen 890 MB) | the same additions |

The split's addition is the m = 0 cost of its sub-boxes, about 1.5 CPU-s each at batch 8 (split_m0: 2.6, 5.9, 9.5 and
23.3 s for 2, 4, 8 and 16 sub-boxes; axisprobe: 6.7 and 25.6 s for 4 and 16); its memory peak was 283 MB. A leaf
outside the window, and every interior cell, costs nothing extra. On the provisional stores m ≤ 2 costs 8.0–8.6 CPU-s
per cell against the frozen 11.9–19.0 recorded in their sidecars, and m = 0 at batch 8 costs 1.6–2.5.

### 7.2 A pass over p1A (estimated)

N cells at DONE.json, of which k are interior (each refined cell has 8 children, so N = 2,880 + 8k), N_w leaves in the
window. With NAME cpf2, MMAX 3, IMAX 0 and the split:

  cost ≈ (N − k) × 45.5 + k × 3.75 + N_w × 6 (+ 20 more per axis leaf in the window) CPU-s,

against 155.4 × N for frozen cpfmod. The window term is small: at VMAX = 0.6 the window is σ < −0.8768 on the
chart-1 elements, which on p1A's level-0 plan is 19 of the 32 level-5 σ leaves of the 160 level-0 cells (of 2,880) that
touch σ = −1, so N_w is at most about 3.3 % of the leaves (160/2,880 × 19/32) if refinement is uniform, and more only
where p1A refines that strip harder (which is where it is needed).

| N (k) | frozen cpfmod | cpfmod2, IMAX 0 | cpfmod2, IMAX −1 |
|---|---|---|---|
| 2,880 (0) | 447,552 s = 124.3 CPU-h | 131,040 s = 36.4 CPU-h | the same |
| 10,880 (1,000) | 1,690,752 s = 470 CPU-h | 453,290 s = 126 CPU-h | 449,540 s = 125 CPU-h |
| 42,880 (5,000) | 6,663,552 s = 1,851 CPU-h | 1,742,290 s = 484 CPU-h | 1,723,540 s = 479 CPU-h |
| 82,880 (10,000) | 12,879,552 s = 3,578 CPU-h | 3,353,540 s = 932 CPU-h | 3,316,040 s = 921 CPU-h |

(plus the window term). At N = 2,880, if no level-0 cell is refined, every cell is a leaf and the 160 window cells
add about 160 × 26 = 4,160 s (1.2 CPU-h). Those level-0 leaves are too coarse for the split to reach the budget
(σ half-width 2^−3.25 cut 16 ways at most): the split tightens them by 56–76 % (§6.3), not to 0.2 %.

A 32-cell chunk at m ≤ 3 is about 32 × 45.5 = 1,456 CPU-s: 24 minutes on an idle core, 1.6 to 2.7 hours at the 15–25 %
of a core a nice-19 job got under load. R-WP-CPF wrote that a 100-minute pass could never finish a chunk at 4,970 CPU-s;
that no longer holds unless the job gets less than a quarter of a core. The 12-hour pass timeout can stay. Memory: 365 MB
on the pilot background at m ≤ 3; p1A's own background is larger and was not measured (m8, §10), so the first pass's
VmHWM line is still the one to read.

### 7.3 Where it goes, and the order

**The p1A order of R-WP-CPF §2 does not change.** The ℱ addq still goes at step 5, after step 7's worker exit, alone
(no worker, retol, enable or other addq), then cpfcheck, then verify and finish. Two things move:
- The reason for putting it after the L4 install is weaker: the pass is about 3.4 times cheaper (36 rather than 124 CPU-h
  on level 0). If WPE's ℱ inputs are wanted before Λ₄ and C_f, the slot between steps 3 and 4 that R-WP-CPF allowed now
  costs about 1.5 days of one core rather than five. That choice stays the coordinator's.

> **[R-WP-CPF2: (n8) the 36 CPU-h is 2,880 level-0 cells × 45.49 CPU-s measured on tB2's ĝ: estimated. p1A's own
per-cell CPU and memory are unmeasured. Moving the pass earlier delays the L4/CF workers by its wall time: 1.5 days on
an idle core, 6 to 10 days at 15–25 % of one]**

- With IMAX < MMAX the module saves only on cells that are already parents when their chunk is processed (§8.4), so it
  should run after the last refinement pass, as R-WP-CPF already advised for cost. Run earlier it is still correct: every
  cell is then a leaf and computed in full.

cpfmod2 replaces cpfmod 58dc59e4 on p1A if the coordinator confirms it, as S/cpfmod_p1A/README.txt foresees ("If a
revised module (a new NAME and md5) is confirmed before step 5, it replaces this one; record which ran"). Its NAME is
cpf2, so it never meets a cpf sidecar. If cpfmod has already run on p1A under NAME cpf, cpfmod2 can still run beside it
under cpf2; WPE then reads whichever NAME the coordinator names.

The engine check passes on p1A as cpfmod's does: every file the two directories share is byte-identical
(`res/code_now.md5` against S/cpfmod_p1A/code.md5; the only new files are cpfmod2.py, cpfcheck2.py, cpfq.py,
cpfsplit.py, cpfself2.py and pinf2.py), and cpfmod2 accepts both 1477e3e6 and c0bb1c5a.

> **[R-WP-CPF2: (m1) true for 1477e3e6 and c0bb1c5a only. WP-GF's wpd.py 15288c29 and 042da6c7 are refused at import
(cpfmod2.py l.36, l.122–127; nothing is written). Also (m2) a wpd.py copy under another file name is not checked at all,
and cpfcheck2 accepts its cpf_wpd −1. The fixed cpfmod2 c097ac5a accepts all four, identifies the runner whatever its
name, and the fixed cpfcheck2 checks cpf_wpd and gf_md5. (m6) WP-AX's axmod 995444fe accepts only cpfmod 58dc59e4
(axmod.py l.51–56) and reads NAME from WPAX_CPF: it refuses cpf2 until extended]**


### 7.4 The command lines

Under the brief's job conventions, with S, P and RUN as in R-WP-CPF §2. The frozen copy is
`S/wpcpf2/cpfmod2_p1A` (made 2026-12-12 by WP-CPF2 with `scripts/freeze.sh`; keep it for the life of the store; its
code.md5 has md5 000857d8…). If the coordinator prefers it beside S/cpfmod_p1A, `cp -a` it to S/cpfmod2_p1A and set
D there: nothing in it depends on its path.

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
D=$S/wpcpf2/cpfmod2_p1A; F=$D/code
SPLIT=10.2,7.35,0,16,0.6,11

# A. once, any time: check the frozen copy
(cd $F && find . -type f | sort | xargs md5sum) | diff - $D/code.md5 && echo "frozen copy intact"
md5sum $F/cpfmod2.py $F/cpfcheck2.py $F/cpfq.py $F/cpfsplit.py $D/vm.py
#   fb70b41cc9df79489f84a386790cdbc2 0342c86dd3f6612d8043227c2ab2f365 fa8bf462b6c6d4310d7a1d4876071366
#   f6bb0f21fe10b9895be3e0060f365310 fb6bcf6e8931f6a10e40ff4d51bf8527
python3 $F/cpfself2.py quick              # "all_pass": true, about 3 CPU-s (run there 2026-12-12T15:33Z)
#   the full selftest is python3 $F/cpfself2.py, about 150 CPU-s

# B. at R-WP-CPF section 2 step 5 (after R-WP-L4 step 7's worker exit, and after the last refinement pass):
bash $P/run/wpd_run.sh status $RUN             # no worker running; a "DONE:" line
test -f $RUN/DONE.json || exit 1
python3 -c "import numpy as np,glob; print(sum(len(np.load(f)['box']) for f in sorted(glob.glob('$RUN/levels/L??.npz'))))"
#   N, the cells over all levels: the pass costs about 45.5 x (leaves) + 3.75 x (interior cells) CPU-s (section 7.2)
md5sum $P/wpd.py                               # 1477e3e6... or c0bb1c5a...: cpfmod2 accepts both
#   [R-WP-CPF2 (m1): under WP-GF this reads 042da6c7 (15288c29 before the L4 install), which fb70b41c refuses; use the fixed freeze and the command lines of R-WP-CPF2 section 3]
python3 -c "import json;print(sorted(json.load(open('$RUN/config.json')).get('extras',{})))"   # no cpf2 yet
free -m | awk '/^Mem:/ {exit !($7 > 4000)}' || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=$SPLIT WPCPF_MEMCAP_MB=2400 \
  timeout 43200 nice -n 19 python3 $D/vm.py $P/wpd.py addq $RUN cpf2 $F/cpfmod2.py F >> $D/addq.log 2>&1
#   repeat the line until its log ends "extra cpf2: 0 chunks written"; a pass that was killed prints no such line.
#   WPCPF_BATCH is left at its default (8): CAP makes it 1 for every m >= 1 and keeps 8 for the m = 0 sub-boxes.
#   Read the first pass's "[vm] VmHWM" line (m8). Exit 86 is memguard: nothing is half-written; rerun unchanged.
python3 $F/cpfcheck2.py $RUN cpf2 fb70b41cc9df79489f84a386790cdbc2 3 0 $SPLIT     # rc 0, "problems": []
python3 $P/wpd.py verify $RUN                  # "verify: 0 problems"

# C. then R-WP-L4 step 7's finish
bash $P/run/wpd_run.sh finish $RUN
```

Never change NAME, MMAX, IMAX or SPLIT between passes: the module refuses a resume under other settings at import,
before addq registers anything. A leaf whose computation raised is written +∞ at the m concerned; cpfcheck2 reports it
as a problem (it accepts +∞ only on interior cells above IMAX), and that chunk's cpf2 sidecar and its .sha256 must be
removed by hand before a rerun redoes it. The same `addq` line, with the same settings, also serves a later level: a
chunk without a cpf2 sidecar is computed, its parent's being there.

> **[R-WP-CPF2: (n9) on p1A without WP-GF's fix the blend-strip cells fail deterministically; a rerun under the same
wpd.py gives +∞ again, and the remedy is the GF wpd.py. (n6) Step A's find over code/ fails if a run without
PYTHONDONTWRITEBYTECODE left __pycache__ there; the selftest's temporary stores and addq.log are written in D]**


## 8. Coarse levels (R-WP-CPF m9)

### 8.1 What WPE reads at a leaf

WPE §6 (WPE.md l.611–627) reads, per cell of its cover of D^κ and per leaf piece in x, the **upper ends** of `F_m_k`
(m = 0..3, k ∈ {+, −, ∥, 0}: 16 names) or of `FD_m`, `FY_m` (8), through WP-D's provider. The provider encloses the
supremum over the cell times the piece by taking the largest value over the store's cells that meet them. In wpd.py
those are the cover's leaves: `k3at` takes `~marks[lev]`, the cells with no children in any later plan
(`refined_marks`, wpd.py l.641–652, l.853–884), and `verify` sums over the same set.

> **[R-WP-CPF2: (n4) WPE §6 is at WPE.md l.673–719 (md5 98e9ef30; l.629 in 874bdc05), not l.611–627. (m4) "the largest
value over the store's cells that meet them" includes interior cells unless the provider restricts itself to leaves:
that restriction is a requirement on the provider, which is not built]**


These values enter 𝔐̄_ℓ through eq:tl5-hfxi-recursion with nonnegative coefficients (C(j, m + 1) ≥ 1) times
√c Ω̂³ μ^(j − j′). So every one must be finite: a single +∞ makes 𝔐̄_ℓ infinite on that cell and the cell fails. How
large they are matters only at m = 0: WPE §5.3 measured that scaling all m ≥ 1 inputs by 3 moves λ_max by less than
0.001. In short, **at a leaf WPE needs all 16 (or 8) finite, and tight only at m = 0.**

### 8.2 The per-cell minimum with the coupling bound

lem:tl5-hfxi-couplings (c) (87:10098–10103) bounds ℱ_(m,±) ≤ 2^(−1/2) ℱ^D_m, ℱ_(m,∥) ≤ ℱ^D_m and ℱ_(m,0) ≤ ℱ^Y_m, and
the lemma allows "any numbers at least as large". `F_m_k` and the coupling bound are therefore two upper bounds of the
same number on the same cell, and WPE may take their minimum per cell. It buys nothing here, for two reasons:
- **the minimum is `F_m_k` everywhere measured.** WP-CPF's n4 measured `F_m_k` over the coupling bound at 0.115–0.80.
  On the two production cells of §3.2 the ratios are (computed, from res/prod_m3_b1.json):
  - F_0_p/(2^(−1/2) FD_0): 0.206 and 0.174;
  - F_0_m/(2^(−1/2) FD_0): 0.633 and 0.673;
  - F_0_par/FD_0: 0.662 and 0.682;
  - F_3_p/(2^(−1/2) FD_3): 0.395 and 0.389;
  - F_3_par/FD_3: 0.643 and 0.663;
- **it cannot repair a +∞.** FD_m and FY_m come from the same computation as F_m_k (FY_m is F_m_0, and FD_m is the norm
  of the D-column family of the same words). Where the module writes +∞ for an m it did not compute, FD_m and FY_m are
  +∞ too. No other source in the store gives a finite m ≥ 1 bound.

So **a level-0 leaf with +∞ at m ≥ 1 does not serve**, and neither does any leaf. +∞ is acceptable only on cells that
no reader reads: the interior cells.

### 8.3 What an interior cell's value buys a child through the meet

A child's value is min(Q_raw, Q_parent). The parent's value helps only where the parent's enclosure, over a box eight
times larger, is smaller than the child's own. Measured:

- **Production background, near v = ½** (`scripts/meetprod.py`, `res/meetprod_m1.json`, 153.5 CPU-s; computed). A
  chain from the level-0 cell of tB2b's element (2, 1) holding (t, σ, x) = (0.7442, −0.999, −0.048) down to level 4,
  each level's 8 children of the chain cell computed at m ≤ 1 (batch 1), and per child and quantity the ratio of the
  child's own upper end to its parent's. The largest over the 8 children:

  | level of the children | ℱ_(0,0) | ℱ_(0,−) | ℱ_(0,∥) | ℱ^D_0 | ℱ_(0,+) | ℱ_(1,0) | ℱ_(1,−) | ℱ^D_1 |
  |---|---|---|---|---|---|---|---|---|
  | 1 | 0.136 | 0.374 | 0.235 | 0.244 | 0.059 | 0.077 | 0.249 | 0.137 |
  | 2 | 0.528 | 0.849 | 0.636 | 0.649 | 0.090 | 0.323 | 0.904 | 0.549 |
  | 3 | 0.898 | 0.965 | 0.910 | 0.926 | 0.145 | 0.894 | 0.984 | 0.916 |
  | 4 | 0.966 | 0.991 | 0.953 | 0.976 | 0.241 | 0.993 | 0.996 | 0.970 |

  The parent never binds: 0 of 320 comparisons have a ratio above 1. The ratio rises towards 1 with the level, so at
  level 5 a parent may bind somewhere, but by at most the last few per cent, which is the m ≥ 1 margin WPE does not need
  (§8.1). A split child is tighter than its own unsplit upper end, so the meet buys it even less.
- **Provisional, s1x** (`scripts/meetstat.py`, `res/meetstat_s1x.json`; computed): the 8 level-1 children of cell 936
  against their parent in WP-CPF's frozen sidecars. Under `cpf` (m ≤ 2 everywhere) the child's own upper end over the
  parent's is at most 0.663 (median 0.181); the parent binds in 0 of 144 pairs. Under `cpf0` (FINE 0) the children's
  m = 1 values were left +∞ and all 48 m = 1 pairs take the parent's value, which is what FINE did by design and what
  R-WP-CPF found 5 to 112 times too large.

So an interior cell's value buys a child nothing measurable through the meet at any m.

### 8.4 What was built

The meet buys nothing measurable at m ≥ 1, and WPE reads only leaves. So the module takes **WPCPF_IMAX**, the largest m
computed on an interior cell:
- `IMAX = MMAX` is cpfmod's behaviour: every cell in full;
- `IMAX = 0` is the COARSE form, with m = 0 kept on interior cells for the meet;
- `IMAX = −1` is leaves only.

> **[R-WP-CPF2: (m4) "WPE reads only leaves": see the notes at l.66 and l.849]**


Above IMAX an interior cell's Q_raw is +∞, so its Q is its parent's Q, or +∞ on level 0. A child's Q is then its own
Q_raw, which is finite on a leaf. `cpfcheck2.py` accepts +∞ only on a cell flagged interior that is a parent in the
level plans, and only for m > IMAX. It refuses +∞ anywhere on a leaf.

A cell's class is read from the level plans when its chunk is processed, and a cell is interior only if the plans
already give it children. So the module saves the interior cost only for levels that exist when addq runs. On p1A that
means running it after the last refinement pass (§7). Run earlier, every cell is a leaf and is computed in full, which
is valid but costs what cpfmod costs.

**The saving.** Every refined cell has 8 children, so the interior cells are (N − 2,880)/8 of the N cells, at most an
eighth of all cells beyond level 0. The saving is therefore at most about 12 % of the cells.
- Leaves only saves those cells' whole cost. If p1A refines every level-0 cell at least once, the 2,880 level-0 cells
  are all interior, and leaves only saves their 2,880 × 45.5 = 131,000 CPU-s, about 36 CPU-h at m ≤ 3 (§7; it was
  124 CPU-h under cpfmod).
- IMAX = 0 keeps m = 0 there, at 3.75 CPU-s per cell.

**Recommendation: IMAX = 0, the COARSE form.** The meet was never seen to bind (§8.3), so IMAX = −1 would give the same
leaves. IMAX = 0 is kept because it is cheap and leaves every interior cell with a finite m = 0 record: a leaf whose
computation fails is written +∞ by design, and its m = 0 value is then its parent's rather than +∞. The difference is
k × 3.75 CPU-s for k interior cells: 2,880 × 3.75 s ≈ 3.0 CPU-h if every level-0 cell of p1A is refined (estimated),
under 1 % of the pass.

## 9. For WP-AX: the speed-up and the split as functions

I read nothing under S/wpax/. What follows is the interface as it stands in S/wpcpf2/code, and how a module that
encloses per-word tensors of che's words, or any per-cell quantity, would call it. All of it is covered by cpfmod2's PIN
(§5), so a module that imports it from that directory can check the md5s.

**The whole route.** `cpfq.cell_F(bg, boxes, mmax, N=None, batch=8, want_FD=True, timing=None, centres=False,
lanes=True)` → {name: (n,) upper ends} for F_m_{p,m,par,0} and FD_m, m ≤ mmax. It is a drop-in replacement for
`cpfp.cell_F` with the same arguments and outputs, and it splits the boxes by chart side itself. `centres=True` gives the
engine's centre values (FLOAT, no enclosure), which is how §4's samples were taken. Pass `batch=1` for m ≥ 1:
cpf.family_bounds (frozen) costs more per cell when cells are batched (§1), which is why cpfmod2 caps the batch at 1
for m ≥ 1.

**The reflection plan (R), for any tensor indexed by words.**
- `Plan(kmax)` (cached): `WS` (cpfp.WordSet), `can` (canonical word indices), `cpos` (storage row of each word's
  canonical), `sg` (n × 5 signs; d = sg[w]), `crow[k]` and `cst[k]` (the canonical rows of WS.split[k] and their storage
  rows).
- `sgather(X, PL, ids, r)`: X held in canonical storage (ncan, 5, …, 5, nc) with r frame indices, read at any words.
  The result is exact, an enclosure of X[w] (P-R).
- `fill(X, PL, r)`: the same at all words.
- `conv_q(PL, X, Y, spec, x0, y0, scale)` and `conv_seq_q(PL, X, base, spec)`: cpfp's word convolutions computed at
  canonical words only.

The precondition is that X is a natural tensor of the ε-algebra, expressed in the stored frame F̃ at phase 0. Claim R
fails for a quantity that is contracted against something carrying no sign (here the weights of QY). Such a contraction
must be done after `fill`. A module with its own frame must recheck the sign pattern; `scripts/symtest.py` is the
check.

**Lanes (L).** `dense012_lanes(C, V0, Ts, nc)`: cpfp.dense012 for a list of rank-2 `che.Ten` at once. It returns
(h0, h1, h2) of shapes (n, 5, 5, nc), (n, 5, 5, 5, nc) and (n, 5, 5, 5, 5, nc). Rank 2 is asserted. For rank r the
same grouping by (q, k₂) applies with r index arrays in `put`, but that is not written or tested.

**The split (any per-cell enclosure).** `cpfsplit.py` imports numpy and fractions only:
- `counts(boxes, aS, aT, maxsub, win=None, aX=None)` → (ns, nt) per box, or (ns, nt, nx) when aX is given, with nx > 1
  only on boxes that touch the axis (`at_axis(boxes)`: x_lo = −1 or x_hi = 1), and (1, 1[, 1]) where the boolean mask
  `win` is False. While the product exceeds maxsub the largest exponent is lowered, σ before t before x on a tie;
- `vlow(boxes, elems, mode)` → v at each box's lower σ end, by the element's chart (for a window in v);
- `sub_boxes(boxes, ns, nt, nx=None)` → (M, 3, 2) sub-boxes with the owner of each;
- `split_max(fn, boxes, ns, nt, nx=None)` → ({name: (n,)}, M), where fn(sub-boxes) returns {name: (M,) upper ends}. Any
  function of that shape works, for instance `lambda sb: cpfq.cell_F(bg, sb, mmax=0)` or a module's own enclosure;
- `cover(box, subs)` → bool, the exact check.

The axes are (t, σ, x). x is cut only on the leaves at the axis, because there the engine's coordinate ρ = √((1 ± x)/2)
makes the leaf about 2.4 times as wide in ρ as its neighbour (§4); every cut point on every axis is an exact rational
rounded outward, and `cover` checks all three axes exactly. A module for which another x leaf is the wide one would need
its own rule in `counts`; the cut itself (`edges`) is generic.

**How a WP-AX module would take them** (estimated, from the interface alone):
- A module that encloses the same words would replace its per-word loop by `Plan` plus `sgather`, after one run of
  symtest-style checks against its own frozen route.
- A module whose per-cell quantity is too wide on coarse leaves would wrap its enclosure function in `split_max`. It
  would carry (aS, aT, MS, MAXSUB, VMAX, aX) in its sidecars and refuse a resume under other settings, as cpfmod2 does
  (§5).
- The savings carry over only to the parts that are per word. Here those were 259 of the 284 profiled CPU-s of the
  frozen route at m ≤ 3 (§1); after the change the per-word part is 25.8 of 45.5 CPU-s per cell, and the Gram
  bounds (13.8) and the recovery (5.0), which are per cell, are untouched.

## 10. What is left

- **`cpf.family_bounds` is untouched.** It is now 13.8 of the 45.5 CPU-s per cell at m ≤ 3 and is per cell, so (R)
  does not reach it. It also costs more per cell in a batch than alone (33.4 against 13.8 at m ≤ 3, computed), which is
  why CAP is 1 for m ≥ 1; the cause was not looked for. A version that used the reflections inside the Gram bounds, or
  that removed the batch penalty, is the next saving and would need its own proof.
- **The m = 0 cost is the frozen per-cell part.** At m = 0, che.Chart, cpl.P0, cpl.frame and cpf.recovery are 2.7 of
  the 3.75 CPU-s, and they are frozen code. The split's sub-boxes pay this each time (about 1.5 CPU-s per sub-box).
- **Lanes are rank 2 only**, and the Lie recursion itself is not laned. A rank-r version of `dense012_lanes` is
  direct but not written or tested.
- **p1A's background memory (m8) is not measured.** The pilot background peaks at 365 MB at m ≤ 3; the first p1A
  pass's VmHWM line is the measurement.
- **wpd.py registers the NAME before the first chunk.** Every refusal that can be decided at import now is (m5), but one
  raised while a chunk is computed leaves the registration in config.json, and verify then reports the chunks without
  the sidecar until a later pass completes them. Moving the registration needs a wpd.py edit, which the brief forbids.
- **ℱ_(0,+) against the stub's input is not computed.** At the unsplit axis leaf its upper end is 88 times its float
  (6.9 × 10⁻⁶ against 7.9 × 10⁻⁸), and the x cut takes it to 1.4–4.9 × 10⁻⁷; whether either is under the stub's
  ℱ_(0,+) input at the nodes is for whoever holds the stub.
- **The s1x fixture's L01 chunk is a stub** without meta or QN values, so `wpd.py verify` fails on s1x under both wpd.py
  whether or not cpf2 has run (§6.2). A full level-1 chunk would let verify cover the interior/leaf path end to end.
- **The window's lower edge is set from v = ½ only in chart 1.** The measurements cover chart 1 near σ = −1, v = 0.7 and
  v = 1.0, and chart 2 at v = 3.3 and v = 3.5 (§4.4). Other t than the leaf at t ≈ 0.744, and the elements (1, ·) whose
  level-5 t half-width is 2^−7.4, were not measured; the rule's targets are half-widths, so it treats them alike.
- **A code comment is stale.** cpfmod2.py's comment at CAP points to "report sec. 6"; the measurements are in §1, §5 and
  §7.1. Changing it would change the module's md5, so it was left.
- **Reaching the budget near v = ½ needs refinement as well as the split.** A level-0 leaf there cannot be brought to
  0.2 % by any split within MAXSUB 16; the measurements show the split does it at the level-5 leaf shape. Whether p1A's
  refinement reaches level 5 in that strip is p1A's, not this module's.

## 11. Files

Everything is under S/wpcpf2/ (22 MB). Nothing outside it was written, apart from this report. Read only: S/cpfmod_p1A
(the frozen module and its code.md5, compared file by file), S/wpdp/wpd.py and S/rwpl4/code_fix/wpdp/wpd.py (run on
copies only), S/wpdp/runs/p1A/levels/L00.npz (copied to res/p1A_L00.npz), the tB2 case under S/wpd (np.load only;
nothing there changed since 2026-12-11), and the reviews named in the text.

**The module** (code/, and the frozen copy cpfmod2_p1A/code/, byte-identical):

| file | md5 | what it is |
|---|---|---|
| cpfmod2.py | fb70b41cc9df79489f84a386790cdbc2 | the F module (§5) |
| cpfq.py | fa8bf462b6c6d4310d7a1d4876071366 | the fast route: reflections, lanes, batched contractions (§2) |
| cpfsplit.py | f6bb0f21fe10b9895be3e0060f365310 | the split: edges, counts, sub_boxes, split_max, cover (§4) |
| cpfcheck2.py | 0342c86dd3f6612d8043227c2ab2f365 | the check of a cpf2 store (§5, §6) |
| cpfself2.py | ce4889dc2169748d4241d735b49d9f79 | the selftest, 21 tests (§6.1); not pinned |
| pinf2.py | a53eb5d31dbed39693fb4f60dfa3de4f | writes cpfmod2's PIN |
| ../vm.py | fb6bcf6e8931f6a10e40ff4d51bf8527 | the same runner as S/cpfmod_p1A/vm.py |
| cpfmod2_p1A/code.md5 | 000857d89f47b693f469e7f0dee5962c | the record of the frozen copy (74 files) |

**Scripts** (scripts/): symtest.py fe5709dc, prof_m3.py 55f8e95b, prodtime.py 8bbc26bd, splitmeas.py 8147b306,
axisprobe.py bfa693d7, axisplus.py 5da72652, meetprod.py 8d403d7b, meetstat.py 013cef60, cmpfrozen.py 42cab840,
floatcheck.py 6f29ed82, pbg.py 39918f82; pilot.sh 350fc6aa, pilots.sh 7756faa1, queue_meas.sh 1074318f, chain2.sh
de243ccc, chain3.sh 2240fde7, freeze.sh 56ea7478; ../job.sh e428d2d8. followup*.sh were stopped early and replaced by
chain2.sh; their only results are logs/s1x_untouched_v*.log and logs/float_s1_partial.log.

**Results** (res/, each with its log in logs/): prof_m3, symtest1, prod_m{0,2,3}_b{1,2}, self2 (and self2_run1, the run
before the x cut), split_m0, split_m0_t4, split_m0_v07, split_m0_v10, split_m0_s-0.{990,983,970,950,900},
split_m0_j2_{0.6658,0.8998}, split_m1, split_m3, axisprobe, axisplus, meetprod_m1, meetstat_s1x, float_s1x, float_s2,
cmp/*.json (14 comparisons), p1A_L00.npz, code_now.md5. Pilot run copies: runs/STORE_vV_cpf2 (10) and
runs/s1x_untouched_v{1,4}. Pilot fixtures: pilot/ (s1x with the m6 fix; the original level-1 plan in res/).

NOTES.md holds the running notes from which a fresh instance can resume.

## Appendix A. Every pilot cell, new against frozen

From `res/cmp/*.json` (computed; `scripts/cmpfrozen.py`). Per cell: the counts (ns, nt, nx) the split used, how many
of the cell's upper ends are equal to, tighter than or looser than the frozen sidecar's, the range of new/frozen − 1,
and ℱ_(0,0) new against frozen. The v1 runs; the v4 runs (m = 0) are summarised in §6.3. "+∞" counts the values an
interior cell leaves unset above IMAX.

| run vs frozen | chunk | id | (ns, nt, nx) | equal | tighter | looser | +∞ | new/frozen − 1 | ℱ_(0,0) new / frozen |
|---|---|---|---|---|---|---|---|---|---|
| s1 v1 vs cpf | L00/c00234 | 936 | (1, 1, 1) | 0 | 11 | 7 | 0 | -1.6e-15 … 8.9e-16 | 81.7098 / 81.7098 |
| s1 v1 vs cpf | L00/c00234 | 937 | (1, 1, 1) | 1 | 15 | 2 | 0 | -1.9e-15 … 2.2e-16 | 66.9655 / 66.9655 |
| s1 v1 vs cpf | L00/c00234 | 938 | (1, 1, 1) | 0 | 13 | 5 | 0 | -2.6e-15 … 8.9e-16 | 72.7771 / 72.7771 |
| s1 v1 vs cpf | L00/c00234 | 939 | (1, 1, 1) | 2 | 14 | 2 | 0 | -2.6e-15 … 2.2e-16 | 80.4021 / 80.4021 |
| s1 v1 vs cpf | L00/c00494 | 1976 | (1, 1, 1) | 2 | 9 | 7 | 0 | -7.8e-16 … 1.8e-15 | 94104 / 94104 |
| s1 v1 vs cpf | L00/c00494 | 1977 | (1, 1, 1) | 2 | 6 | 10 | 0 | -7.8e-16 … 1.3e-15 | 21014.7 / 21014.7 |
| s1 v1 vs cpf | L00/c00494 | 1978 | (1, 1, 1) | 2 | 6 | 10 | 0 | -8.9e-16 … 2.2e-15 | 13520.6 / 13520.6 |
| s1 v1 vs cpf | L00/c00494 | 1979 | (1, 1, 1) | 6 | 4 | 8 | 0 | -1.7e-15 … 1.6e-15 | 9612.09 / 9612.09 |
| s1x v1 vs cpf | L00/c00234 | 936 | (1, 1, 1) | 0 | 4 | 2 | 6 | -1.6e-15 … 4.4e-16 | 81.7098 / 81.7098 |
| s1x v1 vs cpf | L00/c00234 | 937 | (2, 2, 1) | 0 | 12 | 0 | 0 | -7.1e-01 … -4.4e-16 | 19.6991 / 66.9655 |
| s1x v1 vs cpf | L00/c00234 | 938 | (2, 2, 1) | 0 | 12 | 0 | 0 | -7.4e-01 … -4.4e-16 | 19.1248 / 72.7771 |
| s1x v1 vs cpf | L00/c00234 | 939 | (2, 2, 1) | 0 | 12 | 0 | 0 | -7.6e-01 … -3.3e-16 | 18.9722 / 80.4021 |
| s1x v1 vs cpf | L00/c00494 | 1976 | (1, 1, 1) | 2 | 7 | 3 | 0 | -3.3e-16 … 6.7e-16 | 94104 / 94104 |
| s1x v1 vs cpf | L00/c00494 | 1977 | (1, 1, 1) | 1 | 6 | 5 | 0 | -1.3e-15 … 1.3e-15 | 21014.7 / 21014.7 |
| s1x v1 vs cpf | L00/c00494 | 1978 | (1, 1, 1) | 1 | 5 | 6 | 0 | -8.9e-16 … 1.1e-15 | 13520.6 / 13520.6 |
| s1x v1 vs cpf | L00/c00494 | 1979 | (1, 1, 1) | 5 | 3 | 4 | 0 | -8.9e-16 … 6.7e-16 | 9612.09 / 9612.09 |
| s1x v1 vs cpf | L01/c00000 | 0 | (1, 2, 2) | 0 | 11 | 1 | 0 | -1.6e-01 … 2.2e-16 | 15.0516 / 16.9443 |
| s1x v1 vs cpf | L01/c00000 | 1 | (1, 2, 2) | 0 | 11 | 1 | 0 | -1.6e-01 … 8.9e-16 | 16.9996 / 19.3829 |
| s1x v1 vs cpf | L01/c00000 | 2 | (1, 2, 2) | 0 | 12 | 0 | 0 | -1.6e-01 … -3.3e-16 | 15.2781 / 17.7367 |
| s1x v1 vs cpf | L01/c00000 | 3 | (1, 2, 2) | 0 | 12 | 0 | 0 | -1.6e-01 … -2.2e-16 | 17.2804 / 20.3659 |
| s1x v1 vs cpf | L01/c00000 | 4 | (2, 2, 1) | 0 | 12 | 0 | 0 | -7.7e-02 … -7.8e-16 | 14.2319 / 15.4184 |
| s1x v1 vs cpf | L01/c00000 | 5 | (2, 2, 1) | 0 | 10 | 2 | 0 | -8.3e-02 … 4.4e-16 | 15.9562 / 17.4096 |
| s1x v1 vs cpf | L01/c00000 | 6 | (2, 2, 1) | 0 | 10 | 2 | 0 | -8.8e-02 … 2.2e-16 | 14.3354 / 15.7163 |
| s1x v1 vs cpf | L01/c00000 | 7 | (2, 2, 1) | 0 | 12 | 0 | 0 | -9.8e-02 … -7.8e-16 | 16.0239 / 17.7738 |
| s2 v1 vs cpf | L00/c00187 | 2992 | (1, 1, 1) | 4 | 13 | 1 | 0 | -3.6e-15 … 2.2e-16 | 145.921 / 145.921 |
| s2 v1 vs cpf | L00/c00187 | 2993 | (1, 1, 1) | 0 | 14 | 4 | 0 | -2.1e-15 … 6.7e-16 | 119.349 / 119.349 |
| s2 v1 vs cpf | L00/c00187 | 2994 | (1, 1, 1) | 1 | 12 | 5 | 0 | -1.8e-15 … 1.1e-15 | 104.255 / 104.255 |
| s2 v1 vs cpf | L00/c00187 | 2995 | (1, 1, 1) | 5 | 8 | 5 | 0 | -1.4e-15 … 6.7e-16 | 93.6993 / 93.6993 |
| s2 v1 vs cpf | L00/c00187 | 2996 | (1, 1, 1) | 4 | 11 | 3 | 0 | -1.9e-15 … 8.9e-16 | 85.3021 / 85.3021 |
| s2 v1 vs cpf | L00/c00187 | 2997 | (1, 1, 1) | 2 | 8 | 8 | 0 | -1.0e-15 … 1.3e-15 | 77.8535 / 77.8535 |
| s2 v1 vs cpf | L00/c00187 | 2998 | (1, 1, 1) | 0 | 11 | 7 | 0 | -1.3e-15 … 8.9e-16 | 71.2287 / 71.2287 |
| s2 v1 vs cpf | L00/c00187 | 2999 | (1, 1, 1) | 2 | 10 | 6 | 0 | -1.6e-15 … 6.7e-16 | 82.2151 / 82.2151 |
| s2 v1 vs cpf | L00/c00187 | 3000 | (1, 1, 1) | 3 | 12 | 3 | 0 | -2.7e-15 … 1.8e-15 | 151.503 / 151.503 |
| s2 v1 vs cpf | L00/c00187 | 3001 | (1, 1, 1) | 1 | 12 | 5 | 0 | -2.8e-15 … 4.4e-16 | 125.921 / 125.921 |
| s2 v1 vs cpf | L00/c00187 | 3002 | (1, 1, 1) | 5 | 9 | 4 | 0 | -2.1e-15 … 4.4e-16 | 109.66 / 109.66 |
| s2 v1 vs cpf | L00/c00187 | 3003 | (1, 1, 1) | 2 | 9 | 7 | 0 | -1.6e-15 … 8.9e-16 | 97.2811 / 97.2811 |
| s2 v1 vs cpf | L00/c00187 | 3004 | (1, 1, 1) | 2 | 10 | 6 | 0 | -1.1e-15 … 8.9e-16 | 87.2407 / 87.2407 |
| s2 v1 vs cpf | L00/c00187 | 3005 | (1, 1, 1) | 2 | 12 | 4 | 0 | -1.7e-15 … 4.4e-16 | 80.6163 / 80.6163 |
| s2 v1 vs cpf | L00/c00187 | 3006 | (1, 1, 1) | 2 | 10 | 6 | 0 | -1.1e-15 … 6.7e-16 | 75.5433 / 75.5433 |
| s2 v1 vs cpf | L00/c00187 | 3007 | (1, 1, 1) | 2 | 13 | 3 | 0 | -1.1e-15 … 1.3e-15 | 96.6845 / 96.6845 |
| tB2 v1 vs cpf | L00/c00100 | 200 | (1, 1, 1) | 2 | 11 | 5 | 0 | -1.7e-15 … 8.9e-16 | 55.0598 / 55.0598 |
| tB2 v1 vs cpf | L00/c00100 | 201 | (1, 1, 1) | 2 | 12 | 4 | 0 | -1.3e-15 … 2.2e-16 | 42.3676 / 42.3676 |
| tB2b v1 vs cpf3 | L00/c00100 | 200 | (1, 2, 2) | 4 | 15 | 5 | 0 | -5.6e-01 … 1.6e-15 | 24.4221 / 55.0598 |
| tB2b v1 vs cpf3 | L00/c00100 | 201 | (2, 2, 1) | 4 | 19 | 1 | 0 | -6.3e-01 … 2.2e-16 | 15.4872 / 42.3676 |



> **[R-WP-CPF2: end of the fixed copy. The fixed code's md5s replace §11's for cpfmod2.py, cpfcheck2.py and cpfself2.py
when the coordinator freezes S/rcpf2/code_fix; every other md5 of §11 stands]**