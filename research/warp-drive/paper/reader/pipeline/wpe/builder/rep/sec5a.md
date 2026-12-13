## 5. Validation against the evaluator, case by case (FLOAT throughout; computed)

### 5.1 The baselines

Each case was run once through `ev/levelM_wpe.py` at COMB27's fixed choices with the dump on (`WPE_DUMP=1`, no other change).
The runs reproduce the records the R1 differences are taken against:

| case | grid (u × v × x) | nodes in D^κ | pair (ϑ₁, ϑ₂) | log₁₀ f | log₁₀ ϱ | CPU-s | peak RSS |
|---|---|---|---|---|---|---|---|
| (1, D_A) | 24 × 37 × 15, u ≤ −2.0228 | 811 of 888 (810 exact) | (0.005613, 0.03) | −19.61018 | −19.46025 | 188.7 | 1,056 MB |
| (2, D_A) | 24 × 37 × 15, u ≤ −2.0228 | 811 of 888 (810 exact) | (0.001871, 0.01) | −18.51722 | −18.39618 | 172.9 | 1,056 MB |
| (1, D*) | 48 × 37 × 15, u ≤ −1.1 | 1,450 of 1,776 (1,449 exact) | (0.004297, 0.1) | −26.68258 | −26.51394 | 208.2 | 1,845 MB |
| (2, D*) | 48 × 37 × 15, u ≤ −1.1 | 1,450 of 1,776 (1,449 exact) | (0.001289, 0.03) | −23.67693 | −23.67402 | 206.3 | 1,846 MB |

(1, D_A) and (1, D*) equal SCOPE-R's k3run C0 records to every printed digit (read: `S/scoper/k3run/levelV_s1_*_C0.json`).
All four lie 0.007–0.016 decades above COMB27's XSC records (−19.61750, −18.52882, −26.69710, −23.69334, read), because the
fixed-choice option list changes the program's HMAX; that is a difference of run set-up, not of the rates, and every R1
difference below is taken against these B0 runs on the same code path. At (2, D*) the fixed-choice run's ϱ − f is 0.003
decades, not COMB27's 0.039. The node counts are margins.py's, which admits τ ≤ bound + 10⁻¹²; in exact arithmetic one
corner node, (−10, 7/2) in binary64, falls outside D^κ in every case (§5.4).

### 5.2 The node margins (step 3)

λ is λ_max(D^(−1/2) 𝔅_N D^(−1/2)) at a node, maximised over the 15 x-nodes; the rates are the hat rates (1 − ϑ₁)a_o,
(1 − ϑ₂)a_i; λ ≤ 1 is admissibility at that node, and 1.01·λ_max − 1 is the rise of the rates that restores a 1 % margin.

| reading | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| M0: evaluator's rates, read at (u, v), no tilt (the evaluator's own constraint) | 0.99455 | 0.99389 | 0.99559 | 0.99344 |
| **M1: evaluator's rates read as the text reads them (τ, tilt, D^κ)** | **1.06674** | **1.11005** | 0.99916 | **1.11163** |
| nodes failing M1 | 35 of 811 | 32 of 811 | 0 of 1,450 | 43 of 1,450 |
| where M1 is largest (u, v) | (−2.379, 3.061) | (−2.0228, 2.634) | (−1.322, 2.750) | (−1.368, 2.634) |
| rise of the evaluator's rates for a 1 % margin | 7.7 % | 12.1 % | 0.9 % | 12.3 % |
| M1n: the same without the tilt | 1.08689 | 1.12935 | 1.02006 | 1.13510 |
| M2: RIG-S1's τ-LP (`rigio.lp_rates_tilt`, no tilt in the LP), read with the tilt | 0.98534 | 0.98328 | 0.98604 | 0.97606 |
| M2n: the same read without the tilt | 0.99874 | 0.99679 | 0.99891 | 0.99940 |
| **M3: the τ-LP with the tilt in its constraints (R1)** | **0.99878** | **0.99540** | **0.99635** | **0.99909** |
| where M3 is largest (u, v) | (−9.309, 0.551) | (−8.947, 3.477) | (−1.162, 2.388) | (−9.309, 0.500) |
| **rise of the R1 rates for a 1 % margin at the nodes** | **0.9 %** | **0.5 %** | **0.6 %** | **0.9 %** |

Against SCOPE-R's figures (RIG-S1: λ_max 0.9995 at (1, D_A) and 0.998 at (1, D*) for G0w's τ-LP): those were G0w's rates on
G0w's data, so they are a different set of rates on a different 𝔅_N; the comparable readings here are M2n (the same LP
construction, read the same way) at 0.99874 and 0.99891, and M3 (the LP the text's condition actually asks for) at 0.99878
and 0.99635. RIG-S1's "11.7 % at (1, D_A)" for G0w's node rates read at τ is the analogue of M1 here (7.7 %).

What the table says, plainly:
- **At the nodes, the text's condition passes only once the rates are re-solved on τ with the tilt.** Then it passes in all
  four cases with 0.1–0.5 % of slack. That is what an LP that binds by construction leaves: the slack comes from the
  21-ray inner polygon, not from any margin asked for. The smallest margin sits at the left edge, u ≈ −9.3, except at
  (1, D*), where it sits near u*.
- **The evaluator's own rates fail the text's reading in three cases out of four**, and the failure sits where the evaluator
  never looks: at (2, D_A) on its last u node, and in all three failing cases at u near the right end and v above 2.6.
  There τ₂ = v + (u + 10)/100 reads a_i up to 0.08 beyond the node, on the stretch where a_i falls: it peaks at
  v ≈ 1.87–2.0 and falls steeply on 2.5 ≤ v ≤ 3, to a fifth or less of its peak at v*.
- a_o is nondecreasing in every case, but a_i is not: its worst step falls by 23, 33, 28 and 41 %. So the remark after
  def:tl5-hf-rates (87:3888–3892), which would let rates checked at κ = 0 stand at κ > 0, does not apply to a_i.
