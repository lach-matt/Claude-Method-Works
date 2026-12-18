All figures are process time (CPU-seconds) measured with `ev/cpu.py` (getrusage of the child) or `time.process_time`,
on this container while production held most of the cores; the jobs ran at nice 19.

H itself (`cost.py`, measured on two validation cases, each swept over r ∈ {10⁻³, 3·10⁻³} and the fifteen splits of
the evaluator, 7 × 2 × 15 = 210 rows):

| case | chain alone | chain, A1 at bounds and targets, rule | the same at 128 bits | whole job |
|---|---|---|---|---|
| (1, D_A), c_r = 1 | 0.0012 s/row | 0.0037 s/row | 0.0028 s/row | ⟨C1⟩ s CPU, 25 MB peak |
| (2, D*), c_r = 1 | 0.0019 s/row | 0.0041 s/row | 0.0030 s/row | ⟨C2⟩ s CPU, 25 MB peak |

At 128 bits the rule row and both pins are the same as at 320 bits in both cases. The default stays 320; 128 is
enough for these magnitudes but has not been checked against a planted near-tie.

The sweep picks, over r × sp with the record's other choices and with η₀ held at the record row's value (T5
"given"), row θ = 0.6875, r = 10⁻³, sp = 0.99 in (1, D_A), the record's rule row, and θ = 0.875, r = 10⁻³, sp = 0.9 in
(2, D*), which is the split P-APPC2 1361–1362 gives for the rule's optimum. (computed; with T5 "given" η₀ does not
follow r, so this is a consistency check, not a reproduction of the evaluator's sweep.)

For the proved run:
- **On the candidate rows** (the shape of the validation: per case, the seven per-θ rows, each swept over r × sp):
  210 rows, about 0.8 CPU-seconds per case at 320 bits, and about 3 seconds for all four cases. (computed above)
- **On COMB27's whole grid**: 7 θ × 5 s_b × 6 ϑ₂ × 31 𝔵^z × 2 r × 15 sp = 195,300 rows per case at c_r = 1, about
  720–800 CPU-seconds per case at 320 bits, under an hour for four cases (estimated, from the per-row figures). H holds
  every row's intervals in memory, about 36 kB a row (estimated from the peak of 25 MB for 2 × 210 rows, less the
  interpreter), so a whole grid would need about 7 GB and must be run in blocks; the merge is exact, since the rule is a
  maximum in loop order and the same-floor row needs only, per pin of f, the row of largest ϱ. That merge is not
  written (§6).
- In either shape H is a small part of the run. The constants are the cost: each candidate row needs every upper and
  lower bound of §2.6 at its (μ, θ, s_b, 𝔵^z, ϑ₁, ϑ₂), from the other packages.

The instrumented evaluator (§4.6) is not part of the proved run. Measured for the record: (1, D_A) took ⟨E1⟩.
