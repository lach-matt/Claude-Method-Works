## 4. Validation against the evaluator (S_F, S_M), case by case

### 4.1 The inputs

The evaluator is S/comb27/levelM_dz.py (md5 38c26247), and it is read only. A copy of it, `ev/levelM_sg.py`, makes one
change: it writes every array the leaves are formed from to `ev/sgdump_*.npz`. It writes them at the record optimum of
COMB27's XSC table under the rule `1|-`, on the full grids of runC.sh, so the pair set, and with it the rates, is the
record's.

The four runs reproduce the record's json **on every key** (`ev/levelV_*_SG.json` against
`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). A first attempt restricted to the optimum's (θ, s_b, …) did not reproduce
them: at (2, D_A) its lSF was 13.6132 against 13.6226, because the rates depend on the pair set. Those dumps are kept
in `ev/restricted/` and are not used.

The stub (`GridFloatProvider`) is fed the dumped point arrays on the evaluator's own (u, v, x) grid:
(nu, nv, nx) = (24, 37, 15) in D_A and (48, 37, 15) in D*. It is also fed the couplings. C_(E,3) and C_(E,4) are read
off the evaluator's FQ/F4 ratios, which spread by at most 1.6·10⁻¹⁶. The rates are the evaluator's a_o and a_i on its
nodes, as `PLRate`s.

Load checks: every face maximum the evaluator forms (Ω̂, 𝔨₂, 𝔪, 𝔵₃, 𝔵₄, 𝔩₂) is recomputed from the stub arrays to
within 7·10⁻¹⁶ relative, and φ to within 1.8·10⁻¹⁵.

### 4.2 What is compared

Each leaf is given in log10. The columns are differences between successive readings, so every difference in the
chain is named by the column that measures it, together with its sign.

| column | what it is | what the difference measures |
|---|---|---|
| E | the record's leaf (XSC json: SFoi, SMab) | |
| E′ − E | the leaf recomputed here from the dumped arrays by the evaluator's own formula (trapezoid over its u-rows) | the reading of the dump; 0 in every case |
| Et − E′ | the text's factors (§1.3) on the evaluator's rows: face maxima per u-row, and per row the option of least value with ∘ winning ties | **(i) the factor forms** (S_M only) |
| Tuv − Et | the text's face Σ₁(t, v*), sampled finely (t on the refined grid of §4.6, 200 to 300 points on each slanted face, stub interpolated) with the evaluator's weight φ(u, v), integrated to u* | **(ii) the face and the quadrature**: slanted face against grid column, fine t against 24 or 48 rows, and the strip up to u* |
| Ttau − Tuv | the same with the text's weight φ = Φ_o(τ₁) + Φ_i(τ₂) | **(iii) the argument of φ** (S_F only; S_M's w_t has φ(t, v*) = Φ_o(t) + Φ_i(v*) in both readings) |
| B(K) − Ttau | the slab bound with K slabs in each of τ₁ and τ₂ | **(iv) the slab slack**, which must be ≥ 0 (Ttau is a quadrature, so ≥ 0 holds up to its own error) |
| B − E | the slab bound at the largest K against the record | the side the bound errs on |

The T columns are quadratures of the stub, not bounds. They estimate the text's τ-integral of the stub, so that the
slab sum can be held against it. B is the outward-rounded slab sum, labelled FLOAT because the stub is.
