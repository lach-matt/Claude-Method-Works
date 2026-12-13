All figures are process time (CPU-seconds), measured with `ev/cpu.py` and `ev/cpu2.py` (getrusage of the child) or
`time.process_time`, on this container while production, the reference solve and four other builders held the cores
(load average 8–9). Every job ran at nice 19, single-threaded, one at a time. Peak memory is the child's ru_maxrss and,
for the 2026-12-11 runs, VmHWM polled from /proc every 2 s, with the child killed above 2.5 GB (never triggered).

H itself (`cost.py`, on two validation cases, each swept over r ∈ {10⁻³, 3·10⁻³} and the evaluator's fifteen splits,
7 × 2 × 15 = 210 rows; run of 2026-12-11):

| case | chain alone | chain, A1 at bounds and targets, rule | the same at 128 bits | whole job |
|---|---|---|---|---|
| (1, D_A), c_r = 1 | 0.0008 s/row | 0.0024 s/row | 0.0018 s/row | 1.1 s CPU, 25 MB peak |
| (2, D*), c_r = 1 | 0.0009 s/row | 0.0024 s/row | 0.0018 s/row | 1.1 s CPU, 25 MB peak |

At 128 bits the rule row and both pins are the same as at 320 bits in both cases. The default stays 320; 128 is
enough for these magnitudes but has not been checked against a planted near-tie. The per-row figures of the
2026-12-06 run were 0.0037–0.0041 s/row under heavier load; the work is the same.

The sweep picks, over r × sp with the record's other choices and η₀ held at the record row's value (T5 "given"), row
θ = 0.6875, r = 10⁻³, sp = 0.99 in (1, D_A), the record's rule row, and θ = 0.875, r = 10⁻³, sp = 0.9 in (2, D*),
the split P-APPC2 1361–1362 gives for the rule's optimum. (computed; with T5 "given" η₀ does not follow r, so this is
a consistency check, not a reproduction of the evaluator's sweep.)

The other short jobs: `h_selftest.py` ⟨ST_CPU⟩ s, `validate.py` ⟨VA_CPU⟩ s, `validate_t5.py` ⟨V5_CPU⟩ s, `wnorm.py`
5.3 s (all four cases with sweeps, and the rule-row runs of §4.7); each under 25 MB.

For the proved run:
- **On the candidate rows** (the validation's shape: per case, the seven per-θ rows, each swept over r × sp): 210
  rows, about 0.5 CPU-seconds per case at 320 bits, a few seconds for all four cases. (computed above)
- **On COMB27's whole grid**: 7 θ × 5 s_b × 6 ϑ₂ × 31 𝔵^z × 2 r × 15 sp = 195,300 rows per case at c_r = 1, about
  470 CPU-seconds per case at 320 bits and about half an hour for four cases (estimated from the per-row figure).
  `run_case` would hold about 36 kB a row, some 7 GB (estimated from the 25 MB peak for 2 × 210 rows, less the
  interpreter); `run_blocked` (§2.7) holds a few rows, so the memory is the interpreter's.
- In either shape H is a small part of the run. The constants are the cost: each candidate row needs every upper and
  lower bound of §2.6 at its (μ, θ, s_b, 𝔵^z, ϑ₁, ϑ₂, 𝔰₁), from the other packages.

The instrumented evaluator (§4.6) is not part of the proved run. Measured for the record, one case at a time:

| case | CPU-seconds (user + sys) | peak memory | wall | date |
|---|---|---|---|---|
| (1, D_A) | 212.5 (200.3 + 12.2) | 1,056 MB (ru_maxrss) | 1,133 s | 2026-12-06 |
| (2, D*) | 360.6 (337.6 + 22.9) | 1,846 MB (ru_maxrss) | 1,920 s | 2026-12-06 |
| (1, D*) | 222.5 (219.2 + 3.2) | 1,845 MB (VmHWM and ru_maxrss) | 1,120 s | 2026-12-11 (rerun; the 2026-12-06 run was cut off by the pause) |
| (2, D_A) | ⟨E2DA⟩ | ⟨M2DA⟩ | ⟨W2DA⟩ | 2026-12-11 |
