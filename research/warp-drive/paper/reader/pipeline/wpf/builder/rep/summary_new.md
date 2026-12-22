3. **Selftests (§3), all passing in all four cases.** T1–T5 check enclosure, monotonicity, K_rec^r against bisection, α^ℵ ≤ α
   and closed values, each with a negative control.
   - T6: ten planted transcription errors, every one caught in every case. The smallest moves the node ratio by 9.3·10⁻⁷
     decades (at (1, D*)), against a tolerance of about 10⁻¹⁵.
   - T7: the branch and bound's U stays at or above the best lower bound under stops by levels, cells, a CPU budget of
     0 s and a loose tolerance. Its control (φ at a cell's lowest corner) is rejected in every case, most narrowly at
     (2, D_A) (U/L* = 0.996).
4. **Validation (§4), all four cases.** §4.5 sets them side by side.
   - **Every F3–F9 and G6 leaf reproduces the evaluator** at every node (13,320 in D_A, 26,640 in D*) to 5·10⁻¹⁵ relative
     or better, except where the difference is attributed below.
   - The two differences are both the evaluator's, and both are valid:
     - (a) its 𝔵^Π is 𝔵^ψ + HMAX, so 𝔩_D^Π is 1.4·10⁻⁴ to 5.0·10⁻⁴ above the text's (in each case the measured value is
       HMAX·𝔵^ψ/(𝔵^ψ + HMAX)), and 𝔩_J^(∂′) by up to 3.6·10⁻⁴;
     - (b) its α^ℵ array is derived by subtraction and carries a cancellation of 8·10⁻¹⁰ to 1.8·10⁻⁷. Formula against
       formula, the ratio is exactly 1.
   - **𝔨_rec and the node maximum of W reproduce the record to float precision in every case** (difference in ln W 0, or
     3.6·10⁻¹⁵ at (2, D_A)). Each dump run's record equals COMB27's in all 18 lsupW leaves.
   - Each record's lsupW is that node maximum plus log10 qm_, where qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1) (0.023 to 0.054) is the
     leaf factor the evaluator applies after forming its face constants at 𝔶 = (1, 1). It is part of W. Recomputed with the
     evaluator's own `ceq.py`, it matches the dump to every digit in all four cases.
   - **The text's W against the record** (stub, branch and bound, slack below 10⁻⁴ decades): +0.0499, +0.0670, −0.0602 and
     +0.0036 decades at (1, D_A), (2, D_A), (1, D*), (2, D*). Each is split, to the slack, into three measured terms:
     - the text's φ(τ₁, τ₂) against the evaluator's φ(u, v): +0.063, +0.065, +0.779, +0.359 (the text's);
     - the continuous supremum over D^κ against the record's nodes inside it: +0.097, +0.002, +0.027, +0.086 (the text's);
     - the record's nodes outside D^κ: −0.109, 0, −0.866, −0.441 (the evaluator's; valid for the record, not the text's set).
     In D* the small total is the difference of two large terms.
   - **With PORT-B's proved letter-free parts** (letters still FLOAT), W rises in every case: by +0.58, +0.80, +0.70 and
     +0.86 decades over the stub's text W (the third at six query levels; +0.77 at three). At 1,000 nodes per case every
     letter-free quantity rises and none falls (the entry by +0.12 to +0.91 decades). Neither side is in error: PORT-B encloses over cells at its own choices, the evaluator
     evaluates at points at its own. The rise was not decomposed. In D* PORT-B's query does not converge in six levels (last
     fall 0.018 and 0.025 decades), so those two values are upper bounds whose distance to the supremum is unknown.
5. **Costs (§5).** The work is cheap once the dump exists:
   - the evaluator dumps: 123–234 s CPU, 11–23 min wall at load 9, peak RSS 1.0–1.9 GB ((1, D_A): not recorded, about
     33 min wall);
   - validate 0.9–1.9 s; selftest with T7 17–37 s; branch and bound 1.4–3.6 s per run for a slack of 10⁻⁴ to 10⁻³ decades
     on 960–1,800 cells;
   - the run with the proved letter-free parts 116–256 s CPU, 11–24 min wall, 0.4–0.6 GB, almost all of it PORT-B's cover.
   - Every job stayed below 2.5 GB; the largest was the D* dump at 1,934 MB.
6. **Left (§6).**
   - The proved letters and couplings (WP-D), the per-case 𝔰₁, 𝔵^ψ and 𝔵^ψ_q (WP-H), the rates (WP-E), and 𝔎^ℵ with
     𝔣₂^(o,j) (WP-G).
   - A tolerance-stopped branch and bound on PORT-B's chart cells with the proved entry; in D* PORT-B's query does not
     converge.
   - A decomposition of the proved-parts rise by choice (face forms, 𝔶₀^h, the 𝔲₀ rule, cell size).
   - The stub route's υ, which is not the continuous υ of 8675.
   - The D_A band the evaluator's grid does not reach; at (2, D_A) the stub's supremum lies in it.
   - k₁^(j,μ) and k₁^z have no evaluator counterpart; ϰ₀ is not dumped.
