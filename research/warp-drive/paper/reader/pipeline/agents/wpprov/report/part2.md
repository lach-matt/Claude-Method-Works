## 4. Connections to E, F, G and H

Each consumer is a copy in `S/wpprov/cons/`, changed only where its existing input interface is built. The switch is an
environment variable or an option; with it unset the consumer's code path is the original's, line for line.

| consumer | interface used | the switch | what the store supplies | names |
|---|---|---|---|---|
| E: WPE's rate test (R-WPE's fixed `ratetest.py`, read in place) | SLAB-G's provider interface (`cell`, `corners`, `scalar`, `rates`, `names`, `labels`) | `e_run.py --prov stub` (default) or `--prov store` with `WPPROV_STORE`, `WPPROV_CASE`, `WPPROV_EXPECT`; `--pure` | `adapters.SlabStore` over the store's 16 x pieces | `adapters.wpe_map`: B_k_l → `cpl:B_k_l_1A`; M_m_k (k = 0, 1, 2 = +, −, ∥) → `cpl:M_m_p/m/par`; F_m_k (k = 0..3 = +, −, ∥, 0) → `cpf:F_m_p/m/par/0`; H_m → `cpl:H_m`; sqcO3; Eo_k, Ei_k (lower); Eo_1 = Ei_0 = 0 |
| F: WPF's W (`wpfrun.py` e7192353 → 708dc04b) | `wpfrun.aleph_providers`, which builds four `EP2.Provider`s (α_A^ℵ, a_A^ℵ(1), a_A^ℵ(7), ϖ′) per PORT-B chart cell | `WPPROV_STORE` set or not (`WPPROV_PURE=1` to refuse; `WPPROV_ACCT` for the account) | `adapters.ChartLetters`: per chart cell, the store's ℳ^ℵ, the six 𝒜^Ξ_(ij′), Λ₁, Λ₂, then WPF's own `alpha_aleph_M`, `family_aleph`, `varpip` | the letter groups are served separately: ϖ′ needs Λ₁, Λ₂; the three aleph letters need ℳ^ℵ and all six 𝒜^Ξ |
| W-L2's final W | the same hook in W-L2's copy of `wpfrun.py` (62249a23 → 37f736d7); W-L2's runner calls `WR.aleph_providers` | the same variables | the same | the same |
| G: WPP under SLAB-G's S_F (`wpp_e2e.py` 11b6d9d4 → 2255cebf) | the base provider under `WPPProvider` (SLAB-G's interface) | `WPPROV_STORE` set or not (`WPPROV_PURE`, `WPPROV_TRACE`, `WPPROV_COMPARE`) | `adapters.SlabStore` | `adapters.wpp_map`: Lk1–3 → `let:L1–L3`, Lk4 → `l4:L4`, LR0–3 → `let:LR0–LR3`, LR4 → `l4:LR4`, H0–H3 → `cpl:H_0–H_3` (WPP's H are the couplings ℋ_m, not the letters H′_k) |
| H: R-WPH's `h.py` f9c4165b, unchanged | the WPH/1 case file, each value `{"value", "label"}` | `h_conv.py CASE OUT` with `--store RUN`; without it the case file is copied unchanged | K₃ per row by `k3_sup` at the row's (μ, θ, s_flat); 𝒢^ρ per element from the gphi records; W and S_F as F's and G's outputs (`--W`, `--SF`, or the decades the store moved them, `--dW`, `--dSF`) | a served value is written as the exact decimal of its binary64 end, labelled PROVED; anything refused keeps the case file's value and label |

How a hybrid run mixes store and stub. With a stub behind it, `SlabStore` serves each (cell, x piece) the store can
serve and takes the stub's value for every other one; `ChartLetters` does the same per chart cell and letter group.
Every stub value read this way is moved two binary64 steps outward and counted, and the run is labelled FLOAT. In
pure mode the first refusal propagates to the consumer. Because the store's values are over x intervals, the stub is
re-read over the same intervals (its piecewise-linear interpolant in x, min and max over each interval), not at its own
x nodes; §5.3 shows what that alone does to E.

What changed in each consumer, beside the switch:
- `e_run.py` (new; 965de621) runs R-WPE's fixed rate test exactly as R-WPE's `r2cmp.py` does, with the provider chosen
  by `--prov`. In pure mode it gives the rate test the stub's rates as FLOAT (the rates are no store quantity), and it
  reports a refusal instead of a traceback.
- `wpfrun.py`: the hook function and two lines that call it (the diff against e7192353 is exactly that).
- `wpp_e2e.py`: `base_provider` returns the store-backed base when `WPPROV_STORE` is set, and each step adds the
  account and the pass-through check.
- `h_conv.py` (new; 0707b3a1) writes the case file, with the store's digest taken before and after the read in a
  `provider` block (§8.4); `h.py` is run unchanged from R-WPH's directory. `hbind.py` (new; 318d04ce) binds H's output
  to that digest and one 𝔰₁, and checks certificates against one bound set (§8.4).
- W-L2: my copy of W-L2's code (`S/wpprov/cons/wl2/`) carries R-W-L2's fixed `wdrun2.py` (4cd24773) and `wdself4.py`
  (6cabefb4) beside the patched `wpfrun.py`. It was not run here (§9).
