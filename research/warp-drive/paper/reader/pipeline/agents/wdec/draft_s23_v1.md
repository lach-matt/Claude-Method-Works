## 2. The node part, decomposed

### 2.1 Method

`wdnm.py` takes every evaluator node provably inside D^κ (12,150 of the 13,320 grid nodes; WP-F's 1,000 are a subset)
and forms W there in the text's normalisation, W_nodes := max over those nodes of μ⁻² e^(φ/2) E, E = (1 − 𝔵^ψ_q)⁻¹
max(𝔤₁C_S^h, C_S^f, C₁, 𝔨_rec), φ the text's weight at the node. The two ends are exact and checked:

- the PORT-B end is PORT-B's own `terms2` at each node taken as a degenerate chart box (`wdnodes.py`); it is the proved
  code evaluated at a point, so no cell width enters. Its maximum is 11.683421 at node (23, 24, 14), and `wdrun2.py`'s
  independent node pass gives the same number at the same node.
- the evaluator end is its own node arrays. `wdev.py` rebuilds x_CSfm, x_CShm, w_C1W1 and w_C1W7 from its dumped choices
  and integrands to 2·10⁻¹⁶; two negative controls (a wrong ρ, L = 0) fail by 0.055 and 0.57 decades.

Between the two ends each choice is a switch in a model of the face constants at the nodes. The model was validated in
both directions before any switch was read (all at the 12,150 nodes):

- the text's zeroth-order algebra (cs3, ways 1–3) with the evaluator's ingredients reproduces the evaluator's integrand
  at every t and L₀ to 5·10⁻¹⁶; with PORT-B's ingredients at rule C it reproduces PORT-B's I_f³ and I_h³ to 1.2·10⁻¹³;
- PORT-B's first-order integrand at its own 𝔲₁ reproduces its brackets to 3·10⁻¹⁵, and the evaluator's first-order
  integrand rebuilt from its components reproduces its own to 3·10⁻¹⁶;
- PORT-B's table value at a node's piece reproduces its C_S^f to 4·10⁻¹³, and 𝔨_rec at both ends to 6·10⁻¹⁶.

### 2.2 The whole rise, from the record to the proved W (decades, signed)

| step | W after | shift | attributed to |
|---|---|---|---|
| the record, lsupW (max over all 13,320 nodes) | 11.297089 | | |
| its maximum node (23, 36, 12) lies outside D^κ (τ₁ = −1.9947 > u* = −2); max over the 12,150 inside nodes | 11.187914 | −0.109176 | the record (not new: WP-F §4.1) |
| the text's φ(τ₁, τ₂) in place of the evaluator's φ(u, v) | 11.278345 | +0.090431 | the text (WP-F §4.1: +0.0626 on the stub) |
| PORT-B's choices and letter-free parts in place of the evaluator's, nodal faces | 11.636509 | +0.358164 | §2.3 |
| PORT-B's face tables over its cover cells in place of nodal faces | 11.683421 | +0.046912 | PORT-B's cover (cell part, read at nodes) |
| the query's cells in place of points | 11.928498 | +0.245077 | the cell part (§4) |
| **total** | | **+0.631409** | |

The +0.358164 splits, in the order switched (evaluator ← PORT-B), into first order +0.358037 and zeroth order +0.000127:
𝔲₁ +0.033695, the first-order letter-free parts +0.104688, the evaluator's 𝔲₁ in place of the optimum −0.000080, the
first-order family +0.217010, K −0.001910, the z coefficients +0.004630, 𝔤₁ 0; the zeroth-order switches together
+0.000127. At every stage of the chain 𝔨_rec leads at the W node.

### 2.3 One choice at a time, from PORT-B's nodal base (11.636509)

Signed shift when the one choice is switched from PORT-B's setting to the evaluator's; quantities as median over the
inside nodes [min, max], W as the max over them. All FLOAT (point models at nodes, anchored as above).

| choice: PORT-B → evaluator | C_S^f | C_S^h | C₁ | 𝔨_rec | W |
|---|---|---|---|---|---|
| 𝔲₀: rule C → the pointwise optimum | +0.095 [−0.092, +0.136] | −0.072 [−0.099, 0] | 0 | 0 | 0.0000 |
| 𝔲₀: rule C → the evaluator's own (G0r) | +0.126 [−0.083, +0.182] | −0.044 [−0.083, +0.023] | 0 | 0 | 0.0000 |
| 𝔶₀^h: t = 0.01 → 10⁻⁶ (integrand and ρ(t)) | 0 | −0.140 [−0.211, +0.024] | 0 | 0 | 0.0000 |
| zeroth-order face forms: PORT-B's per piece → the evaluator's (form, L₀) per face | −0.096 [−0.287, +0.014] | −0.064 [−0.226, +0.018] | 0 | 0 | −0.0001 |
| zeroth-order letter-free parts | 0 | 0 [0, +0.015] | 0 | 0 | 0.0000 |
| 𝔲₁: s_u rule → the pointwise optimum | 0 | 0 | −0.008 [−0.052, 0] | −0.005 [−0.045, 0] | −0.0337 |
| 𝔲₁: s_u rule → the evaluator's u1n | 0 | 0 | −0.004 [−0.052, +0.045] | 0 [−0.045, +0.044] | +0.0362 |
| first-order letter-free parts (𝔷′, 𝔯_♯ from the coarse table → the evaluator's) | 0 | 0 | −0.013 [−0.144, −0.003] | −0.016 [−0.140, −0.003] | −0.1404 |
| first-order family: PORT-B's (the zeroth-order forms, ℓ_γ = 0) → the evaluator's (its forms, L per face) | 0 | 0 | −0.129 [−0.466, +0.002] | −0.127 [−0.468, +0.002] | −0.1470 |
| — its forms only (L = 0) | | | −0.092 | −0.092 | −0.1042 |
| — its L only (PORT-B's forms) | | | 0 [−0.270, 0] | 0 [−0.272, 0] | −0.0687 |
| — the best of PORT-B's 169 forms per face (L = 0) | | | 0 [−0.132, +0.045] | | 0.0000 |
| 𝔥 and K: K_rec^r at 𝔥 = 2·10⁻⁴ → the evaluator's K(υ) at HMAX | | | | +0.006 [0, +0.011] | +0.0056 |
| z coefficients (𝔷₁, 𝔷₂, 𝔯_♯ in 𝔨_rec) → the evaluator's | | | | −0.012 [−0.018, 0] | −0.0046 |
| 𝔤₁: 1.0006 → G1X = 1.02 | | +0.0084 on 𝔤₁C_S^h | | | 0.0000 |
