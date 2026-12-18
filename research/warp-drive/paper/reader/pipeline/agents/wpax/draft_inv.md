## 1. Inventory

A cell is a (t, σ, x) box of WP-D's grid times the whole torus T² of phases (WP-CPL §1). None of the quantities below
reads the weights z, z̲: they are built from ĝ, its Christoffel symbols and curvature, the frame, the seven fields Γ and
their first and second covariant derivatives. So WP-Z's seedr does not enter.

| quantity | text (87) | operator, family, norm | jets, order | WPF reads it? | proved elsewhere? |
|---|---|---|---|---|---|
| ℳ′_m, m = 0, 1, 2 | def:tl5-hfxi-terms 10069–10072 | largest over the 5·7^m real words K of length m+1 of Σ_(Z∈Γ) ‖v_Z ↦ 𝔭²_K·ℛ^V v‖, v_Z normed by \|v_Z\| (Euclidean frame norm) | π^Z and its Lie derivatives along K (order m+1 in the fields, 2-jet of ĝ), \|T\|, c^ab_j | through 𝒜^Ξ only | no; bounded here by √7 ℳ_m, ℳ_m enclosed by WP-CPL |
| ℋ′_m, m = 0, 1 (2 not needed) | same | largest over K of ‖L ↦ 𝔭²_K·ℛ^L L‖ = \|π_K^(11)\| | as ℳ′ | through 𝒜^Ξ only | no; ≤ ℋ_m (WP-CPL) |
| ℱ′_m, m = 0, 1, 2 | same | largest over K of ‖(D, Y) ↦ 𝔭²_K·(ℛ^D D + ℛ^Y Y) + 𝔭¹_K·D + 𝔭⁰_K·Y‖, normed by (\|D\|² + \|Y\|²)^(1/2) | 𝔭¹_K, 𝔭⁰_K (Γ′[π], D̂Γ′, D𝓡̂[π]), ℛ^D, ℛ^Y (D̂Z, D̂²Z, 𝒞_(A1), 𝓡̂); order m+3 | through 𝒜^Ξ only | no; ≤ (ℱ^D_m² + ℱ_(m,0)²)^(1/2) (WP-CPF) |
| 𝒜^Ξ_(ij′), i ≤ 3, j′ < i (six) | eq:tl5-hfxi-recursion 10080; lem:tl5-hfxi-couplings (b) | Σ_(\|J\|=j′) ‖𝔄_IJ‖ ≤ 𝒜^Ξ_(ij′); the recursion in ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1); "or any numbers at least as large" (10075) | from the primes | **yes**: α^(N−1,μ,ℵ), 𝔞_𝔄(B), 𝔞_𝔄(𝔚) (WPF §2.2) | no |
| 𝒜^Ξ_(ii), i ≤ 3 | same | = iℳ′_0 | from ℳ′_0 | only for plain α_𝔄 (WPF §2.5) | no |
| ℳ^ℵ | lem:tl5-hfaleph-level 11883–11888 | largest over Z′ ∈ Γ of ‖v ↦ 𝔭²_((Z′))·ℛ^V v‖ on the Euclidean family v = (v_Z) | single-letter words | **yes**: α^ℵ (through a_C^ℵ ≤ \|C\|ℳ^ℵ) and the first term of eq:tl5-hfaleph-family | no; ≤ ℳ_0 (WP-CPL) |
| a_C^ℵ, \|C\| = 1, 2, 3 | 11886–11890 | the norm of ξ ↦ Σ_(\|J\|=\|C\|) 𝔄_CJ ξ_J | 𝔭²_((Z_k)) and D_(Z(C∖k)) | optional: WPF uses \|C\|ℳ^ℵ if absent | no; ≤ \|C\|ℳ^ℵ, ≤ Σ_J‖𝔄_CJ‖ |
| 𝔯₀ | lem:tl5-hf-linfty 4488 | (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖, operator norms on 𝒮_p (4221) | 2-jet of ĝ | **no**: only in k₁^(j,μ), not in the entry at index ℵ | no; 𝔯₀ ≤ √2 𝔯_♯ (87:6627, 8/3 ≤ 2√2), and PORT-B's sup tables carry 𝔯_♯ over a domain |
| max\|D̂Z\|, max\|D̂²Z\| | 4489 (k₁) | — | 2-jet of the fields | **no** (k₁ and k₁^z only) | DZ-FIX, DZ-FIX2 |

WPF reads 7 numbers per cell, ℳ^ℵ and the six 𝒜^Ξ_(ij′) with j′ < i (WPF §2.5). The primes are inputs of 𝒜^Ξ only; they
are written beside it so that a reader can recompute it.

**Build order and what the optional inputs buy.** Built first, because WPF reads them: ℳ^ℵ and the six 𝒜^Ξ_(ij′), with
the primes they need (ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1)) and 𝒜^Ξ_(ii) beside them (free, from the same primes). The
optional ones, measured on W (§4, FLOAT): a_C^ℵ buys at most 0.00057 decades at (1, D_A) (W with a_C^ℵ = 0 everywhere);
𝒜^Ξ_(ii) buys nothing in W (it enters only the plain α); 𝔯₀ and max|D̂Z|, max|D̂²Z| buy nothing in W (k₁ only). None
of the optional ones is built as an enclosure; §9 says what would build them.
