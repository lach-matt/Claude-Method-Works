
**What the leaf table shows.** Every row reproduces the evaluator to rounding, with two exceptions, and each is
attributed:

1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below the evaluator by 3.5·10⁻⁴ and 0.8–3.2·10⁻⁴ (relative).** This is the
   **evaluator's** doing.
   - The evaluator forms 𝔵^Π as 𝔵^ψ + HMAX, with HMAX = 7.5·10⁻⁴ its uniform h ≥ 𝔰₁^v.
   - The text forms it as 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), and validate passes it the same HMAX for 𝔰₁.
   - The evaluator's form is the larger, so its value is a valid upper bound. The ratio is constant in 𝔩_D^Π, as it
     should be: there 𝔵^Π is a factor.
2. **α^ℵ against the evaluator's alk array: 8·10⁻¹⁰, and 13,263 nodes outside the interval.** This is also the
   **evaluator's**, and it is not a formula difference.
   - The evaluator does not store α^ℵ. alk_ev is recovered from its K1M by subtracting the other terms, and the
     subtraction cancels.
   - Formula against the evaluator's own row-0 formula, the ratio is exactly 1 at every node.
   - Through k₁^p, where nothing is subtracted, the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the records to float precision with the stub.**
- 𝔨_rec^r equals the evaluator's r18_obj and x_krec to 9·10⁻¹⁶.
- The entry equals x_CP to 10⁻¹⁵.
- The largest node value of ln(μ⁻²e^(φ/2)E) is the evaluator's w_LSUP to the last bit (difference 0.0); log10 W at the
  nodes is 12.686358250103074.
- The record's lsupW = 11.29708947026811 is (w_LSUP + ln qm_)/ln 10 with qm_ = 0.04080667, the ν⁻² terms of 6314 that are
  not part of W.

**The text's W against the record** (the branch and bound of `bnbw.py`, same stub):
- **log10 W ∈ [12.736248, 12.736291]** over D^κ in the text's weight φ(τ₁, τ₂). That is **+0.0499 decades above** the
  record's node maximum.
- The sup sits at the vertex (u, v) = (−2.02799, 3.29916), on the boundary τ₁ = u*.
- **Attribution, all to the text** (the record is the evaluator's reading, and the text's quantity is the larger):

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.0626 | `bnbw` tau U − `bnbw` uv U |
  | the record's nodes outside D^κ against the continuous uv supremum over D^κ | −0.0127 | `bnbw` uv U − the record's node max |

  - The record's maximum over all nodes (12.686358) exceeds its maximum over the nodes inside D^κ (12.577182) by 0.109 decades.
  - The continuous supremum over D^κ in the evaluator's weight (12.673704) lies 0.0965 decades above the inside nodes.
  - The two together give the −0.0127.
- **Signed and sized:** text − record = +0.0499 = +0.0626 − 0.0127, to 10⁻⁴ (the slack).

**What changes with the proved letter-free parts.** This was not measured.
- `wpfrun.py` was running at the hand-back. It replaces the stub's face constants, K_rec^r, 𝔷′, 𝔯_♯, ∂_γ, 𝔨_dir^Λ, C_(E,0)
  and the cover by PORT-B's proved values, and it uses the leaf's 𝔰₁ = 1.164·10⁻⁴ in place of HMAX.
- Its first try failed after the cover was built (221.6 s CPU): PORT-B's `_bo_lo` reads ϖ′ as a scalar. That is fixed by
  an override that reads ϖ′ per cover cell (`wpfrun.EntryAleph._bo_lo`).
- PORT-B's own (1, D_A) run, with (1 − 𝔵^Π_q)⁻¹ and its stand-ins, is in PORT-B.md and is not repeated here.

**υ.** At the nodes, the least 𝔨_rec^r over UGR is reached at υ with median 0.0332 (range 0.0204–0.103). 21 of the 145
grid values of υ are the argmin somewhere, and `bnbw.py` uses those 21 (§2.3, §1.7).

**Lead.** C_P⁰ leads at 69.5 % of the nodes and 𝔨_rec at 30.5 %; C₁ never leads. At W, 𝔨_rec leads (0.0341 against C_P⁰
0.0268 and C₁ 0.0205).

**G6.**
- 𝔞_o and 𝔞_i reproduce the evaluator's e_ao and e_ai to 2·10⁻¹⁵, with no node outside.
- 𝔣₂^o and 𝔣₂^i of 6394–6399 lie below 𝔣₂ everywhere.
- They are 2.2–15.9 (𝔣₂^o) and 4.4–7.1 (𝔣₂^i) times the evaluator's arrays. Those arrays are after the n rule
  (lem:tl5-hfj-conv, G0V_NW = 0.5), which is WP-G's 𝔣₂^(o,j), 𝔣₂^(i,j), so the ratio is not a discrepancy.

### 4.2 (2, D_A), (1, D*), (2, D*): not run

The evaluator dumps for these cases were not made before the hand-back. Without a dump there is nothing to validate, and
no number is reported. The commands are in §6, item 10. On this machine at load 9 they are expected to take one to
one and a half hours wall each (estimated from (1, D_A)). D* is the slower.

## 5. Costs (CPU seconds; 4 cores shared with two long runs, load 8.6–9)

| step | (1, D_A) | notes |
|---|---|---|
| evaluator dump (`ev/chainW1.sh`) | not recorded | wall 19:46–20:20 (about 33 min). The evaluator's own stage walls are 129 + 199 + 121 + 48 s. `ev/chainW2.sh` adds a RUSAGE line for the other cases |
| validate.py | 1.5 (1.6 with start-up) | 13,320 nodes, all leaves, 171 MB |
| selftest.py T1–T7 | 27.0 | wall 149 s, 199 MB |
| bnbw tau, tol 10⁻⁴ | 1.10 loop, 2.61 total | 1,097 cells (846 at level 0, 1,208 before clipping), 9 levels, slack **9.9·10⁻⁵** decades, 192 MB |
| bnbw tau, tol 10⁻³ | 1.22 loop, 2.73 total | 1,030 cells, slack 9.0·10⁻⁴ |
| bnbw uv, tol 10⁻³ | 1.44 loop, 2.90 total | 1,269 cells, slack 9.8·10⁻⁴ |
| wpfrun (proved letter-free parts) | ≥ 221.6 for the cover | 24,921 cover cells, 412 MB at the failed first try. The full run was not finished |

**Slack.** The branch-and-bound slack log10(U/L) falls by level as follows:

| level | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| slack (decades) | 0.060 | 0.033 | 0.022 | 0.0096 | 0.0065 | 0.0042 | 0.0021 | 8.8·10⁻⁴ | 3.3·10⁻⁴ | 9.9·10⁻⁵ |

A tolerance of 10⁻⁴ costs 251 extra cells over the initial 846.

