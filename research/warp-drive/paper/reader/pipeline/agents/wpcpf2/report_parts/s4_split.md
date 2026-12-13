## 4. The split (R-WP-CPF M1)

### 4.1 What it does, and why it is valid

`cpfsplit.py` cuts a leaf B into sub-boxes and returns, per quantity, the largest of the sub-boxes' upper ends. The
module then writes Q_raw = min(U_B, max_j U_j), where U_B is the leaf's own upper end and U_j that of sub-box j.

**Claim S (PROVED; inputs: cpfsplit.edges, sub_boxes and split_max as pinned, and the enclosure of §2 on each sub-box).**
For every point p of the leaf and every quantity Q of §2, Q(p) ≤ max_j U_j. Hence Q(p) ≤ Q_raw.

*Proof.*
1. On each axis that is cut into n parts, let lo and hi be the leaf's ends (binary64 numbers) and e_j = lo + j(hi − lo)/n,
   j = 0..n, computed exactly in rationals. Part j is [down(e_j), up(e_(j+1))], where down rounds to the largest binary64
   number ≤ e_j and up to the smallest ≥ e_(j+1). Since lo and hi are binary64 numbers, down(e_0) = lo and up(e_n) = hi
   (`edges` asserts both). So each part contains [e_j, e_(j+1)] and lies in [lo, hi], and the union of the parts is
   [lo, hi].
2. The sub-boxes are all products of one part per axis (an axis that is not cut has the single part [lo, hi]). So every
   sub-box lies in B, and every point p of B lies in at least one sub-box B_j.
3. U_j is an upper end of Q over B_j by §2: every point of B_j, every radius and every rounding is included there. The
   quantity is the same function of the point on B_j as on B: the sub-box lies in the same element and on the same side
   of x = 0 as the leaf (a leaf never straddles x = 0, and cell_F asserts it of every box it is given), and the background
   does not depend on the box. So Q(p) ≤ U_j ≤ max_j U_j. A U_j that is not finite is read as +∞, which bounds anything.
4. U_B is also an upper end of Q over B, so the smaller of the two still bounds Q(p). ∎

The counts are a choice and play no part in the proof: any (ns, nt, nx) gives a valid upper end. `cover(box, subs)`
re-checks steps 1–2 exactly in rationals for the sub-boxes actually produced. The selftest runs it on 320 random leaves
and counts, including x cuts, and catches both controls: one sub-box left out, and the cut points rounded inward
(`cover`, §5).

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
by about an order of magnitude but leaves it 3 to 6 times its float (§4.6), so the question stays open (§10). ℱ_(0,−), ℱ_(0,∥) and ℱ^D_0 are under 0.5 %, 12 % and 7 % at every leaf and
cut. Their budgets are at least 31 % (ℱ^D enters only through the coupling bound, §8.2).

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

**Chart 2 (v ∈ [1.96, 3.50] on p1A; the band [3, 3.6) has budget 1.30 %).** The production background of element (2, 2) (its blocks are in the tB2 case the pilot reads),
with p1A's own level-0 plan for that element (a copy of S/wpdp/runs/p1A/levels/L00.npz, read only, in `res/p1A_L00.npz`;
level-0 half-widths 2^−2.476, 2^−3.322, 2^−4), bisected five times: level-5 leaves with half-widths 2^−7.476, 2^−8.322,
2^−9 (`res/split_m0_j2_*.json`, about 2.3 CPU-min each; computed against FLOAT). ℱ_(0,0), unsplit / (4, 1):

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
