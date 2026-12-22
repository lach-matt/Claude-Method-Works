## 2. Machinery and interfaces

### 2.1 Arithmetic (`wpf.py` over `slabg.IV`)

Every quantity is an interval [lo, hi] of binary64 numbers. Each +, ×, /, √ and square is followed by one step outward
(nextafter), so an interval contains the real value whenever its arguments contain theirs. Constants that are not exact
binary64 numbers (√2, √3, √7, 6/5, 8/3, 4/3, √(43n), √(r/2), √(Lm′)) are formed as correctly rounded floats widened by
one step each way. (1 − x)⁻¹ is formed as 1/[1 − x.hi, 1 − x.lo] with outward rounding. Powers ν′^(p/2) use products and
one √, never `**`.

**Monotonicity.** Every formula of §1 except K_rec^r's closed form is a composition of +, ×, /, √, max and min of
nonnegative quantities, nondecreasing in each letter, coupling and per-case number; the denominators (1 − 𝔰₁), (1 − 𝔵^ψ),
(1 − 𝔵^ψ_q) are nondecreasing in the subtracted quantity. So a provider needs to deliver **upper bounds only** for every
input except \|T\| and λ_M, which enter K_rec and K_rec^r through their inverses (lower bounds suffice there, 8479), and the
upper end of each output is an upper bound of the text's quantity. `selftest.py` T2 checks the monotonicity numerically.
K_rec^r's closed form is evaluated as an interval expression, which is an enclosure for any argument intervals; T3 checks
it against an independent bisection of inf_υ K_♯^υ.

### 2.2 Providers: the one interface every letter and coupling passes through

`wpf.py` never sees where an argument comes from; three providers feed it.

1. **`wprov.NodeStub` (FLOAT stub at the nodes).** It reads every letter, coupling and letter-free field of the formulas
   from the evaluator's own arrays at its nodes, as written by `ev/levelM_wpf.py` at the record optimum. Each is a
   degenerate interval widened one step each way. It is used by `validate.py` for the leaf-by-leaf comparison.
   The stub's readings of the text's letters:
   - Λ_k := Lk[k];
   - 𝒜^Ξ_(ij′) := al[i][j′];
   - a_C^ℵ := al[\|C\|][\|C\|]/√7, a_∅^ℵ := 0;
   - ℳ^ℵ := max_(i≥1) al[i][i]/(i√7);
   - 𝔵^ψ := x·R22 and 𝔵^ψ_q := 1 − 1/fx (= x·R22T3);
   - 𝔰₁ := HMAX in the validation, or the leaf's 𝔰₁ (k_s1) in the proved run.

   These are FLOAT readings: the record's evaluator is the source, never a bound.
2. **`wprov.grid_provider` (FLOAT stub on cells).** This is SLAB-G's `GridFloatProvider` over the evaluator's (u, v) grid,
   with the x nodes as the leaf. Per cell it returns the multilinear interpolant's range of each node array, so it
   interpolates the evaluator's own arrays. It is used by `bnbw.py`. Outside the evaluator's grid the interpolant is
   clamped to the last node. That happens in D_A, where the grid stops at u = −2.0228 short of u* = −2; it covers 25 cells
   at (1, D_A).
3. **`wpfrun.ChartStub` (FLOAT stub on PORT-B's chart cells).** Per chart cell (t, σ, x box) it returns the max (upper)
   and min (lower) of a node array over the evaluator's grid block that contains the cell. It maps through PORT-B's chart
   `sources.Chart(−10, −1.1, 0.5, 3.5)`, u = −1 + a·sinh(x_a + (t+1)h) and v linear in σ, and through `progx.egrid`'s
   Gauss x nodes. It is wrapped as PORT-B's `entry_pi2.Provider(name, 'FLOAT', source, cells=f)` with f(boxes) →
   (up, lo), so the proved letters replace it without any change to the machinery. A check at 200 node boxes, one node
   each, returns the node values exactly (logged in every run).

**The interface a proved provider must meet** is PORT-B's `Provider`:
- `up(boxes)` / `lo(boxes)` per chart cell, or `scalar=(lo, up)` for a per-case number;
- a label (PROVED, FLOAT, RECONSTRUCTED) that travels to the output.

SLAB-G's `provider.py` interface (`cell(name, C, ids)`, `scalar(name)`) serves the (u, v) cells of `bnbw.py`; a Ball
provider (RIG-FAST) plugs into either.

### 2.3 W by branch and bound (`bnbw.py`)

This is the method of RIG-S3's bnbW.py, rebuilt on SLAB-G's exact geometry:
- **Cells.** `slabg.grid_cells` cells on the evaluator's (u, v) grid, extended to u* and v* and clipped exactly to D^κ
  (Fractions).
- **Upper bound per cell.**
  - The entry's interval upper end, from the provider's cell enclosures, maximised over the x leaf.
  - Times e^(φ⁺/2) and the outward-rounded μ⁻². φ⁺ is the exact supremum of φ over the cell: `phi.Weight.sup` on the
    cell's (τ₁, τ₂) range in mode τ (the text's φ = Φ_o(τ₁) + Φ_i(τ₂)), or the evaluator's Φ_o(u) + Φ_i(v) in mode uv.
  - The rates are the evaluator's piecewise-linear node rates (FLOAT; WP-E's later).
- **Lower bound L.** The largest value at exact points:
  - the grid nodes inside D^κ;
  - every vertex of the clipped polygons of all cells, initial and new.

  Each is evaluated with the exact φ (rounded down) and the lower end of the entry.
- **Split.** A cell whose upper bound exceeds L(1 + tol) is split in four at its (u, v) midpoints.
- **Stopping.** The loop stops on tolerance, levels, cell count, a CPU budget, or when no cell can be split. **U, the
  largest upper bound over the current leaves, is returned under every one of these rules.** The leaves always cover
  D^κ, so U bounds the supremum of the stub's function whatever stopped the loop (§3, T7).
- **υ.** 𝔨_rec is the least over the υ of the evaluator's grid that are its argmin at some node (21 of 145 at (1, D_A)).
  Any υ gives a valid 𝔨_rec^r, so the least over a subset bounds the least over the grid from above, and it equals it at
  every node. `usub=all` takes all 145.

### 2.4 The run with the proved letter-free parts (`wpfrun.py`)

`EntryAleph` subclasses PORT-B's `portrun.EntryPi3` (copied unaltered into `pb/`, fd285353, over `entry_pi2.py`
c598e160).

Everything letter-free is PORT-B's and unchanged (PROVED for the stated choices):
- the cover, the face tables, C_S^(f,Ω) and C_S^(h,Ω) (cs3's third way);
- ∂_γ, ∂_γ^1, 𝔨_dir and 𝔨_dir^Λ, 𝔨_𝒳, K_rec^r, \|D̂∂_γ\|, 𝔨₂′, 𝔨₂^j, R⁻³;
- 𝔷′, 𝔯_♯, 𝔷₁^υ, 𝔷₂^υ at the equaliser υ₀(p);
- the 𝔲₁ rule, 𝔥 = 2·10⁻⁴ (≥ every leaf's 𝔰₁, asserted), 𝔶₀^h, rule C, Z₀ = 6.7.

WPF's changes:
- The four letter or coupling quantities PORT-B carried as stand-ins become cell providers in their ℵ forms:
  - α_𝔄^(N−1,μ,ℵ) (11891);
  - 𝔞_𝔄(B) at \|B\| = 1 with r = 43 (11912, 11914);
  - 𝔞_𝔄(Γ) as a family 𝔚 of n = 7 words of length 1 (r = 301, m′ = 19);
  - ϖ′ (6523).

  PORT-B's `ells` formed 𝔞_𝔄 as (43n/2)^(1/2)α_𝔄 inline (the bound of 6952). The subclass passes the ℵ family instead,
  both on the cover and on the query cells.
- 𝔰₁ is the leaf's (COMB27's 𝔰₁ column), not PORT-B's stand-in.
- The entry is formed both ways: `entry_txt*` with the text's (1 − 𝔵^ψ_q)⁻¹, and PORT-B's `entry_*` with (1 − 𝔵^Π_q)⁻¹.
- W is taken by PORT-B's query: an 8³ start grid on the chart, the infinite cells and the top 16 finite cells bisected,
  at least 3 levels; every leaf is an upper bound over its cell.

The weight is the evaluator's rates in mode τ, as in `bnbw.py`.

### 2.5 What WP-D must hand over

Per **cell of D^κ**, PORT-B's chart cells (t, σ, x), or any cover a provider can map onto them; **upper bounds** only,
since every formula is nondecreasing in them (§2.1):

| name | shape per cell | text | used in |
|---|---|---|---|
| ℳ^ℵ | 1 number | 11884–11886 (any number at least the largest norm; ≤ ℳ′₀) | a_C^ℵ ≤ \|C\|ℳ^ℵ; the families (11912) |
| a_C^ℵ by length | 3 numbers: max_(\|C\|=i) a_C^ℵ, i = 1, 2, 3 (N − 1 = 3) | 11886–11888 | α^ℵ (11891). Optional: if absent, iℳ^ℵ is used (11897, 11901) |
| 𝒜^Ξ_(ij′) | 6 numbers: i = 1, 2, 3, j′ < i | lem:tl5-hfxi-couplings (b), 11899–11901 | α^ℵ, α^(<) |
| 𝒜^Ξ_(ii) | 3 numbers (i = 1, 2, 3), only if the plain α^(j,ν′) (5644) is wanted beside α^ℵ | 5644 | the comparison α^ℵ ≤ α (11897–11898) |
| Λ₁, Λ₂ | 2 numbers | 5794, 6523 | ϖ₁, ϖ′ |
| K_rec, or lower bounds of \|T\| and λ_M | 1 or 2 numbers | 4219, 8479 | k₁^D, K_rec^r. PORT-B already proves K_rec^r letter-free |
| max_Z\|D̂Z\|, max_Z\|D̂²Z\| | 2 numbers | 5645, 6661 | k₁^(j,μ), k₁^z only. k₁^p and k₁^r use PORT-B's 𝔷′ |
| 𝔯₀ | 1 number | 5645 | k₁^(j,μ) only |

WPF forms α^ℵ itself:
- at ν′ ∈ {μ, ν = μ^θ}, for j = 0…3 (k₁ at every level);
- at j = 2 for the 𝔙 families;
- the three families 𝔞_𝔄(B) (\|B\| = 1), 𝔞_𝔄(𝔚) (n = 7, b = 1) and 𝔞_𝔄(𝔙) (j = 2, n = 49) from ℳ^ℵ and 𝒜^Ξ.

So WP-D's couplings are **10 numbers per cell, or 13 with the optional a_C^ℵ**: ℳ^ℵ, a_C^ℵ (×3), 𝒜^Ξ_(ij′) (×6). With
the letters Λ₁ and Λ₂ that makes 12 or 15.

**Per case, not per cell:**
- 𝔰₁ (the leaf's), 𝔵^ψ and 𝔵^ψ_q (9510, formed with 𝔰₁, 9826), ν = μ^θ.
- These come from the closing's choice (COMB27, WP-H), not from WP-D. 𝔵^ψ needs k₃, which is WP-D's through K₃ (SCOPE-R
  row D).

**Not WPF's inputs, for the record:**
- 𝔎^ℵ, 𝔣₂^(o,j) and 𝔣₂^(i,j) enter 𝔞_o and 𝔞_i (G6) as arguments from WP-G.
- C_(E,0), the face tables and every letter-free quantity are PORT-B's.
