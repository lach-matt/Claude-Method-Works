## 5. The pilot: the rule's cell in fixed point against the solver's cell in quad-double (computed)

**What was run** (`fxpilot.cpp`, `fx.h`; one core, `nice -n 19`, on a machine whose load was 5–11 on its 4 cores from the
other agent's runs):
- the corner cell (first column, first row) of the double-double pilot's configuration: seed 2, D_A domain, 30 × 30
  cells, (p_ξ, p_v) = (16, 24), M = 80, 34,425 nodes;
- (a) the solver's own `solve_cell`, built in quad-double, run to its own stall (the floor and tolerance set to 10⁻³⁰⁰);
- (b) the rule's plain Picard sweep in fixed point with B = 320 (and 256 and 64 for the timing). The geometry, the seed
  values, the N₁ data and the spectral constants were taken from the solver and converted exactly into 𝔽: the rule
  computes them itself, and that one-off per-cell cost is not in the timings.

### 5.1 Convergence and the arithmetic's floor

| sweep | 1 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 | 70 | 75 | 80–200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| max\|G^(n+1) − G^n\| / max\|G\| | 9.0e-2 | 4.8e-7 | 1.2e-15 | 6.2e-24 | 1.3e-32 | 1.7e-38 | 3.8e-42 | 7.4e-50 | 1.4e-58 | 1.6e-68 | 5.1e-76 | 1.2e-81 | 8e-85 … 2.6e-83 |

- ≈ 1.6 digits per sweep down to 10⁻³⁷, then ≈ 0.9 digits per sweep. The solver's defect correction shows the same
  two phases: its first inner solve gains 14 digits in 17–18 sweeps; later inner solves gain ≈ 12 digits in 28–35 sweeps
  (computed: three dd cells with `BSOLV_VERBOSE`, `p1.err`).
- **The floor of 320-bit arithmetic** here is ≈ 10⁻⁸³ relative: the rounding of 2^(−320) amplified by 1/ε³ ≈ 8 × 10¹¹ at
  the first Radau node (ε ≈ 1.06 × 10⁻⁴). It is 12–15 decades below every case's need (10⁻⁶⁸ at most). **B = 256 would
  put the floor near 10⁻⁶⁴, too close for the D\* cases; B = 320 is the choice** (deduced from the measured floor).
- **No exact fixed point** is reached in 200 sweeps: from sweep ≈ 80 the update stays between 8 × 10⁻⁸⁵ and 2.6 × 10⁻⁸³
  (relative). The fixed count of §3.7 therefore matters for the last bits, and only for them.

### 5.2 Agreement with the solver

| field | max\|G_rule − G_qd\| | max\|G_qd\| | relative |
|---|---|---|---|
| R | 4.0e-67 | 5.7e-8 | 7.0e-60 |
| m | 1.4e-64 | 2.9e-3 | 4.8e-62 |
| n | 6.6e-65 | 9.0e-3 | 7.3e-63 |
| W | 2.2e-68 | 3.3e-6 | 6.5e-63 |
| s | 8.7e-67 | 1.7e-5 | 5.3e-62 |

After 200 sweeps the rule's cell agrees with the solver's quad-double cell to 1.4 × 10⁻⁶⁴ absolute, ≈ 10⁻⁶² relative.
The quad-double cell stopped at a relative update of 3.3 × 10⁻⁶³ after 8 outer steps and 198 inner double sweeps, in
114 s.

So the rule computes the solver's discrete solution, not merely a nearby one; the difference is the quad-double
solver's own iteration floor.

### 5.3 The cell discretisation error against (p_ξ, p_v) (quad-double, `pconv.cpp`)

The corner cell of the pilot's grid (30 × 30 cells on D_A, M = 80), solved by `solve_cell` in quad-double at four
degrees, each compared with the finest at its own nodes. Each was solved to the quad-double floor: relative updates
3.4e-63, 3.3e-63, 8.6e-64 and 2.7e-63 after 8 outer steps.

| (p_ξ, p_v) | 12/18 | 16/24 | 20/30 | 24/36 |
|---|---|---|---|---|
| max\|ΔG\| against 24/36: R / m / n | 1.5e-31 / 6.6e-33 / 2.1e-32 | 2.5e-42 / 8.3e-42 / 2.5e-41 | 1.3e-52 / 1.9e-51 / 8.9e-51 | (reference) |
| the same, W / s | 2.5e-33 / 9.9e-34 | 3.0e-43 / 9.6e-44 | 1.3e-51 / 7.1e-54 | |
| qd cell time (one core) | 56 s | 100 s | 155 s | 249 s |

- Each step (+4, +6) gains ≈ 10 decades: ≈ 2.4 decades per unit of p_ξ with p_v = 1.5 p_ξ (computed).
- **Extrapolated** (deduced, geometric): 24/36 ≈ 2 × 10⁻⁶⁰, 26/39 ≈ 3 × 10⁻⁶⁵, 28/42 ≈ 5 × 10⁻⁷⁰, 30/45 ≈ 8 × 10⁻⁷⁵
  (absolute in G).
- **The choices of §4** keep a margin of ≥ 3–6 decades over each case's rule accuracy at this cell:
  - (26, 39) for D_A (need 10⁻⁶¹ and 10⁻⁵⁹);
  - (28, 42) for seed 2's D\* (need 10⁻⁶⁵);
  - (30, 45) for seed 1's D\* (need 10⁻⁶⁸).
- This is one cell. The far cells have larger G (amplitudes up to ≈ 2 × 10⁻² against 9 × 10⁻³ here; record,
  `validation/rates_s2A.txt`), and the cells near u\* on D\* are not measured. The margin is meant for that, and the
  authors' low-resolution run (§1) checks it.

### 5.4 Cost per sweep

| arithmetic (one core) | per sweep, M = 80, 34,425 nodes | per node |
|---|---|---|
| 64-bit fixed point | 1.0 s | 29 µs |
| 256-bit fixed point | 5.4 s | 157 µs |
| **320-bit fixed point (the rule)** | **6.9 s** (5.4–10.6 with the load) | **200 µs** |
| M = 160, 320 bits | 16.3 s (68,425 nodes) | 238 µs |
| for comparison: the solver's dd residual (difference arithmetic) | 1.4–1.8 s | 41–52 µs |
| the solver's whole dd cell (4 outer, 78–85 inner double sweeps) | 18.6–20.3 s | |
| the solver's whole qd cell, to its stall (8 outer, 198 inner) | 114 s | |

A 320-bit fixed-point sweep, without difference arithmetic, costs about 4.3 dd residual evaluations and about
0.45 of a quad-double one (the quad-double residual is ≈ 10× dd; record, B-SOLV §6: ≈ 500 µs per node in qd).

**The sweep count does not grow with M (computed, M = 160, same cell, `run_M160.out`, `run2_M160.out`).**

| sweep | 10 | 20 | 25 | 30 | 35 | 40 | 41 | 46 | M160_LAST_SWEEP |
|---|---|---|---|---|---|---|---|---|---|
| M = 80 | 1.2e-15 | 1.3e-32 | 1.7e-38 | 3.8e-42 | 1.9e-45 | 7.4e-50 | 3.6e-50 | 5.5e-55 | |
| M = 160 | 1.2e-15 | 1.3e-32 | 3.7e-40 | 9.8e-49 | 2.2e-57 | 1.7e-65 | 1.5e-67 | 9.8e-72 | M160_LAST_VAL |

- Up to 10⁻³² the two runs agree digit for digit, since the low angular modes dominate.
- At M = 160 there is no slow phase at 10⁻³⁸: the cell is at 10⁻⁶⁷ after 41 sweeps.
- From sweep 42 the largest update sits at the axis node x = −1, in m and n equally. There m drops out of P and Q
  ((1 + x)m = 0), so it is fixed only through the regularity of the system. It decays at ≈ 0.55 digits per sweep, while
  every node away from the axis has reached the arithmetic's floor (the update of m at the middle node is 10⁻⁸⁷ by sweep
  47). M160_GROWTH
- The slow phase at M = 80 sets in near that grid's own angular truncation level (≈ 10⁻³⁰; record, B-SOLV §2(b)) and
  is absent at M = 160. So it appears to be a property of the under-resolved angular grid, not of Picard (deduced,
  not proved).
- So N_P = 64 (D_A) and 80 (D\*) carry a margin of ≈ 30–40 % over the sweeps that reach each case's accuracy at either
  M. Two builds (`fxpilot_q6`, `fxpilot2_q6`) give the same per-sweep figures, as an integer computation must.

---

## 6. The reader's cost

**Model (deduced from §5).**
- Cost per sweep of a cell = nodes × c(M), with nodes = (p_ξ + 1)(p_v + 1)(M + 1) and c(M) = c₀ + c_x (M + 1) per node.
  Fitted to the two pilot points: c(80) ≈ 180 µs (160–200 with the load) and c(160) = 238 µs give c₀ ≈ 121 µs
  and c_x ≈ 0.73 µs per x-node. So c(176) ≈ 250, c(192) ≈ 262 and c(336) ≈ 366 µs per node per sweep.
- The cost of the rule ≈ n_c n_r N_P × that, on one core of this machine.
- The element sampling and the coefficient transforms are a few core-hours per case (deduced: ≈ 10¹⁰ dot-product terms
  per element).

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| nodes per cell (p_ξ + 1)(p_v + 1)(M + 1) | 208,440 | 191,160 | 480,562 | 240,671 |
| one sweep of one cell | 55 s | 48 s | 176 s | 63 s |
| one cell (N_P sweeps) | 58 min | 51 min | 3.9 h | 1.4 h |
| **the rule, one core of this machine** | **≈ 870 core-hours** | **≈ 760** | **≈ 7,000** | **≈ 2,500** |
| with the precision ramp (×1/1.5) | ≈ 580 | ≈ 510 | ≈ 4,700 | ≈ 1,700 |
| … and a per-column M for seed 1's D\* (×0.5, below) | | | ≈ 2,300 | |
| wall time, 32 cores at 1.5× this machine's per-core speed | ≈ 12–18 h | ≈ 11–16 h | ≈ 2–6 days | ≈ 1.5–2 days |
| wall time, this machine (4 cores, if it were free) | ≈ 6–9 days | ≈ 5–8 days | ≈ 24–73 days | ≈ 18–26 days |
| memory (deduced) | ≈ 0.3 GB per cell in flight; ≈ 1 GB per element's node values | | ≈ 0.6 GB per cell; ≈ 2.2 GB per element | ≈ 0.3 GB; ≈ 1.2 GB |

All figures are ± 50 %:
- the per-node cost moved by ± 25 % with the machine's load;
- N_P carries a margin (below);
- the cells near u\* are not measured.

**The authors pay the same cost**: the rule's output exists only once someone has computed it. **On this 4-core machine,
shared with other runs, the D\* cases are not practical.** A 32–64-core workstation or a short cluster allocation is
needed: about a day for each D_A case, 2 days for seed 2's D\*, and up to a week for seed 1's D\*.

**What lowers the cost** (each deduced; none changes the certificate):
- **the precision ramp** (§2.3): ×1/1.5, one sentence of text;
- **a per-column M for seed 1's D\***: only the columns near u\* (ρ_x ≈ 1.6) need M ≈ 336. The others (ρ_x ≥ 2.2–2.4;
  record, S-APP §2.1) need M ≈ 200. Columns of different M pass their edge data by Chebyshev resampling in x (one
  paragraph of text). With about 10 of 60 columns at M = 336 this is ×0.5;
- **fewer sweeps**: at M = 160 the corner cell converged faster than at M = 80 (10⁻⁶⁷ after 41 sweeps, against 7 × 10⁻⁵⁰;
  computed, §5.4). If the production resolution behaves so, N_P = 48 (D_A) and 56 (D\*) suffice: ×0.7–0.75;
- **wider transitions** d, d′. They cost nothing now that there are no pages. Λ_k falls like (2d)^(−(k+2)) at the top
  orders (record, B-SOLV §7.3), so d′ = 1/4 in place of 3/80 lowers the v-strip overlaps at order 3 by ≈ 10⁴. That
  lowers the precision the rule must reach by up to ≈ 2–4 decades, worth ≈ ×0.7. **The rule's cost grows about like the
  4.5th power of the number of decades** (p_ξ, p_v, M and N_P each grow linearly with it), so each decade saved is worth
  ≈ 7 %;
- **targets that loosen** after a further sharpening help in the same proportion.

**Parallelism.** Within a cell every node is independent, and the cells on each anti-diagonal i + j = const are
independent. In exact integer arithmetic the result does not depend on the order or the number of threads. So a
workstation with P cores divides the wall time by about P, up to the anti-diagonal length (30–62 cells).

**The certification** of the rule's output (deduced from B-SOLV's measured cert3 rate, 15–18 min per element at 2.0–2.5M
nodes at 192 bits, linear in the nodes):
- with clean coefficients the majorant's ellipse can be taken near the coefficients' own rates, about (2.5, 2, 1.8),
  instead of the pilot's (2.5, 1.5, 1.35), which the dd noise forced;
- the tails E_α at |α| = 3 then fall below 10⁻⁴¹ at N ≈ (150, 250, 250), about 9 × 10⁶ nodes, ≈ 1–1.5 h per element;
- the overlaps take ≈ 5 min per strip;
- so ≈ 6 core-hours for a 2 × 2 case and ≈ 10–12 for seed 1's D\*. It is small next to the rule.

---

## 7. Reproducibility risks, and how the text removes them

| risk | removed by |
|---|---|
| truncation toward zero in place of floor (C's `/` and `>>` on negative values) | the text says "floor"; a spot value with a negative product |
| a sequence of rounded multiply-adds in place of the exact dot product | the text defines the dot product; a spot value of one D-application |
| the order of operations in the right-hand side | the straight-line program fixes it; any reordering is a different (wrong) implementation, caught by the first-cell spot value |
| elementary functions taken from a library | each is a stated algorithm (§3.2); spot values of π̂, L̂₂, exp, log and sin at fixed arguments |
| node orderings (ascending t and σ, descending x), Radau orientation, element node order | stated in §3.3 and §3.8, and in the block digests |
| which cell owns an element node on a cell boundary, or the box node outside u = −10 | the tie rule of §3.8 |
| data-dependent stopping | none: fixed counts throughout, with early stopping allowed only when a sweep changes nothing |
| overflow in fixed-width integers | the model has no bound; a fixed-width implementation needs an integer part of ≥ 32 bits (computed: the largest value in the pilot is below 2⁶) and the text says so |
| floating point anywhere | none is used |
| threads, platform, compiler | integer arithmetic is exact; the result is independent of them |
| a crash after days | determinism makes any checkpoint resumption exact |
| an implementation that disagrees with the digest | bisect with the intermediate spot values; or certify one's own output, which proves the theorem's existence claim for that output but not the paper's printed numbers B_ij |

The remaining risk is ambiguity in the prose. The cure is the intermediate spot values (§3.9), which pin each stage. A
second, independent implementation by the authors before publication (for example Python with exact integers for one
cell, against the production code) would check the text itself.

---

## 8. Certification of the rule's output, and the quad-double runs

**The certification stays as it is.** prop:appc-element-bound, prop:appc-overlap and the norm interface take the
integers z and p as given. Nothing in them depends on how the integers were obtained. Three adjustments only:
- def:appc-approximant reads "the rule of sec:appc-rule gives, for each element and field, an integer p and integers z"
  in place of "the tables give";
- def:appc-layout's admissibility drops the inner-nine-tenths condition at the two characteristic edges u = −10 and
  v = ½ (layout B). The certificate already uses the endpoint (Markov) values T_n^(l)(1) in eq:appc-ealpha, so no proof
  changes;
- sec:appc-outcomes takes the new targets (ϱ and f per case, the targets f_ij) and the certified numbers B_ij of the
  rule's output.

**The certificate is a theorem about the rule's exact output.** Its numbers are computed from that output, so they apply
to it and to nothing else.

**The quad-double production runs are a reference, not the output.** They cannot become the output:
- their arithmetic is floating point, with a double-precision inner loop using libm's `exp`, built with `-march=native`
  (FMA contraction at the compiler's choice), and a data-dependent stopping (tolerance, floor 10⁻³⁹, stall and growth
  tests);
- none of that is specified in the paper, and specifying it would mean specifying IEEE binary64 operation by operation
  and the compiler's choices;
- their resolution is sized for G0c's old targets: M = 92–100, a floor of 10⁻³⁹ against the rule's 10⁻⁵⁹–10⁻⁶⁸ (record,
  B-SOLV §0, §3);
- they sample layout A and layout B, while the rule needs layout B only.

What they are good for:
- **validating an implementation of the rule.** The rule's output must agree with them on the region to their accuracy
  (≈ 10⁻³⁵–10⁻⁴⁰). The rule's arithmetic, stopping and code differ from theirs, so that is an independent check;
- **choosing the rule's parameters** in the decades that quad-double reaches: rates, cell sizes and the B₃/q ratio of §1,
  measured on their tables.

**What has to be rerun:**
1. the rule itself, for each case to be printed (seed 1 on D_A and seed 2 on D\*, and seed 1 on D\* if decided; seed 2 on
   D_A only if wanted, since seed 2's D\* covers it);
2. the certification (cert3, overlapK, certsum) on the rule's outputs;
3. before that, a low-resolution rule run at p ≈ 40 per case, certified, to measure B₃/q and fix the final parameters (§1).

Whether to continue the quad-double production is the coordinator's call. Its value now is as a reference; the rule
does not need it.

**One open point outside the rule.** P-APPC's placement note 3a leaves to the writer of thm:tl5-hf whether the reference
part carries the solution's v-jets of orders 4 to N + 1 on N₀. If it does, the rule must also define those jets: the
transport hierarchy of jets.cpp, in the same arithmetic. That adds ≈ 1 page and a run along N₀ that is cheap next to
the cells.

---

## 9. Fallback: reductions that keep printed tables (one paragraph)

If tables were ever printed again, these would combine multiplicatively:
- **base 32** (Crockford, unambiguous to the eye) in place of decimal: ×0.75 of the characters on the pilot's p = 30
  tables, falling toward ×0.70 at p ≈ 60; base 64 ×0.67, base 85 ×0.64 (computed, `radix.py`). The line check
  generalises: 97 is prime, larger than 64 entries per line and than 32, and prime to 32 and 31;
- **layout B**: removes the side-quadrant degrees (σ up to 144, x-rate 1.52) in two of the four elements. B-SOLV §7.1
  measures the cause, but the factor is not measured; ×0.7–0.8 is my estimate (deduced);
- **an index-dependent quantum**: smaller where the derivatives amplify more. Not measured; it moves digits rather than
  removing them;
- **removing the jets on N₀⁺**: no gain, since the jets are themselves full functions of (u, x);
- **symmetries**: none unused (record, S-APP §3a, §2.1: no x-parity, and the data break the circle exchange);
- **per-element quanta**: already in the format.

Together ≈ ×0.5, so ≈ 6,000 / 5,000 / 25,000 / 14,000 pages (deduced): still far beyond a paper. This is the case for
the rule.

---

## 10. What changes in the paper

**proofs/P-APPC.md** (the draft Appendix C; nothing is merged yet, and chapters/ contains no reference to Appendix C, to
"Tables of the approximant" or to a final part: computed, `grep -rn`):

| section | change |
|---|---|
| opening paragraph (lines 3–7) | replace "fixes the format in which its coefficients are printed in the part 'Tables of the approximant' after the references" by "defines its coefficients by an exactly specified rule"; replace "A reader who has the printed integers, the formulas … can repeat every step" by: a reader who computes the integers by the rule of sec:appc-rule, in integer arithmetic, and has the formulas of ch:ten-l5 and of this appendix and any arithmetic of intervals with exact rational end points, can repeat every step. **This is the self-containedness statement**: the paper contains the complete definition of the approximant, not its coefficients (author, 2026-11-27) |
| eq:appc-regions, sec:appc-definition, def:appc-layout | kept; the admissibility condition relaxed at u = −10 and v = ½ |
| def:appc-layouts | replaced: layout B (§4 table), with the cell grid, degrees and quantum per case added or moved to the new section |
| def:appc-pou, lem:appc-pou | kept |
| def:appc-approximant, lem:appc-approximant, rem:appc-contact | kept; "the tables give" → "the rule gives" |
| **sec:appc-format** (the format, eq:appc-sums, eq:appc-linecheck, lem:appc-checks, the decay remark) | **replaced** by a new section "The rule" (sec:appc-rule, §3.1–3.8 of this report, ≈ 10–12 pages with the straight-line program) and "The output and its digest" (§3.9: canonical form, SHA-256, eq:appc-sums kept as the exact block checks). **eq:appc-linecheck and lem:appc-checks are dropped**: line checks guard transcription, and nothing is transcribed |
| sec:appc-regular, lem:appc-regular | kept. It is also the source of the right-hand side of the rule; the straight-line program cites it |
| sec:appc-certification and its five subsections | kept unchanged ("printed coefficients" → "the coefficients of the rule" in sec:appc-exact's title and first sentence) |
| sec:appc-outcomes | kept; the targets updated (G0g: ϱ binding), and a column with the digests' reference |
| **sec:appc-specimen** | **replaced** by "Digests and spot values" (§3.9), ≈ 2 pages per case |
| Placement, item 1 | the final part "Tables of the approximant" is dropped. The appendix stays after Appendix B and before the references; no part after the references |
| Placement, item 2 | the four computational items become: the rule's parameters fixed (after the low-resolution certified run), the outputs computed, certified, and digests and spot values entered |
| Placement, item 3a | add: if the reference part carries the jets of orders 4 to N + 1, the rule defines them (§8) |
| Crosswalk rows | drop eq:appc-linecheck and lem:appc-checks; retitle sec:appc-format and sec:appc-specimen; add sec:appc-rule, its displays (the arithmetic model, the elementary functions, the cell problem, the sweep, the output map) and the digest table |

**Elsewhere:**
- **notes/DECISIONS.md** already records the decision (01d42cba). The writer should add the rule's parameters once they
  are fixed. The order of work is unchanged.
- **chapters/01-introduction.md:199 and chapters/96-tables.md:3** say that Appendix B "prints the coefficients of the
  explicit polynomials, approximants and enclosures that the proofs use". That stays true of Appendix B. When Appendix C
  is merged, the introduction's list of appendices needs one added clause, e.g. "Appendix C defines the approximant of
  the continuation argument by an exactly specified rule, with digests of its output, and certifies its residual".
- **solver/README.md and tables.py** describe the printed tables; they are tools, not paper. A rule implementation (and
  a canonical-form writer and digest) would replace tables.py's role.
- **sec:tl5-beyond, rem:tl5-beyond**: P-APPC already notes that they will cite app:approximant once the continuation
  theorem is stated. Unchanged by this decision.

---

## 11. Files (under `scratchpad/srule/`)

| file | what |
|---|---|
| `fx.h` | the arithmetic model: fixed point with L 64-bit limbs, floor rounding, exact dot products, reciprocal, small-integer division, exp |
| `fxtest.cpp`, `fxtest.out` | 200 random cases against Python's exact integers (all agree) |
| `fxpilot.cpp`, `fxpilot_q{2,5,6}` | the rule's cell in fixed point against the solver's quad-double cell |
| `run_q6.out`, `run_q6.err` | the 200-sweep run and the comparison (§5.1, §5.2) |
| `run_M160.out` | the sweep rate and cost at M = 160 (§5.4) |
| `pconv.cpp`, `pconv.out`, `c_*_80.bin`, `c_16_24_160.bin` | the cell discretisation error against (p_ξ, p_v) (§5.3) and the constants it used |
| `p1.cfg`, `p1.err`, `p1_M160.cfg` | the configurations, and three dd cells with the solver's verbose log |
| `jetrad.py` | the Taylor radius in v from the jets on N₀⁺ (§2.2) |
| `radix.py` | the radix factors (§9) |
| `chain.sh`, `chain.log` | the sequence of pilots |
