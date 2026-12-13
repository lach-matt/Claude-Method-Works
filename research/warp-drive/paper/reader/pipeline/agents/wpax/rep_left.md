## 9. What is left

1. **The inputs' own status.** Every `ax` value is PROVED given cplmod's `M_m`, `H_m` (2d86d7dd, WP-Z's fix, confirmed by
   R-WP-Z) and cpfmod's `FD_m`, `FY_m` (58dc59e4, WP-CPF, under R-WP-CPF's review now). If that review changes cpfmod,
   its new md5 goes into `_accepted()` (one line; axmod's md5 changes with it) and the selftest and axtest are rerun;
   nothing else changes, because `ax` reuses none of WP-CPF's code.
2. **The stub is not an upper bound** (§3.2), and that finding belongs to WPF and WP-Z more than to this package: the
   stub's ℳ^ℵ is 1.31 times too small at (2, D_A)'s W cell, and its ℱ′_1, ℱ′_2 are 2.6–128 times too small at v = ½ and
   at some random nodes. W moves by +0.0061 decades at (2, D_A) when the W cell's true ratios are applied everywhere, and
   not at all when 128 is applied on the v = ½ row (§4). Any W quoted on the stub carries that.
3. **Route B** (every word enclosed over the torus) is not built. It would buy at most the factors of §2.1 (2.4 on the
   off-diagonal 𝒜^Ξ, 1.18 on ℳ^ℵ, at points) at roughly WP-CPF's cost again. §4 says whether W needs it.
4. **a_C^ℵ directly.** WPF forms a_C^ℵ ≤ |C|ℳ^ℵ; enclosing a_C^ℵ itself is not built. It would buy at most 0.00057 decades of W at (1, D_A): W with
   a_C^ℵ set to 0 everywhere, a floor for any enclosure, is 0.000573 decades below W with |C|ℳ^ℵ (§4). Not worth building.
5. **𝔯₀, max|D̂Z|, max|D̂²Z|** enter k₁^(j,μ) (and max|D̂Z|, max|D̂²Z| also k₁^z) only, not W (§1, WPF §2.5), and
   are not built. The float gives 𝔯₀ at points (`axfloat.py`). Since 𝔯₀ = (8/3)‖𝓡̂‖ + 2^(1/2)‖𝒞_(·1)‖ (87:4488) and
   𝔯_♯ = 2‖𝓡̂‖ + ‖𝒞_(·1)‖ (87:6627), and 8/3 < 2·2^(1/2), 𝔯₀ ≤ 2^(1/2)𝔯_♯ term by term (PROVED, two lines), so any
   upper end of 𝔯_♯ gives one of 𝔯₀. PORT-B's sup tables carry 𝔯_♯ over a whole domain (seed 1's order-2 table,
   [21.28, 297.93], PORT-B item 6, a run that stopped before done); per cell, neither is built here. The float's ratio
   𝔯₀/𝔯_♯ is 1.361–1.365 at the 16 nodes.
6. **The enclosures over WPF's whole query domain.** The validation here samples 28 cells (§3.3); the width W needs is
   measured on uniform and per-entry multiples of the stub at the W cells (§4). The real test is W on the store's own `ax`
   values over the whole domain, which needs the long run's `cpl` and `cpf` on every cell, after the long run. A reader of
   W can then replace the stub's three inputs by `Maleph`, `A_i_j′` and |C|·`Maleph` through WPF's provider interface.
7. **wpd verify on s1xf** stops on the fixture's hand-made level-1 plan (`KeyError: 'nchunk'`); a fixture with a refined
   level made by the store itself would let verify cover the refinement path too.
