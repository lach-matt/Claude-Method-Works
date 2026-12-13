# S-DATA notes (working notes, as I go)

Started 2026-12-13 00:38 UTC (date -u). Branch ccr-af9edcf6-9a60sz, HEAD b88429d4.
Brief: S/brief_sdata.txt. Sources read so far: SCOPE-W (fixed copy) C5, C10, Q2(e), Q3 table rows 9, plan 3, §6;
R-SCOPE-W M2, M3, M4.


## 2026-12-13 01:07 UTC — readings and findings so far

Sources read (by grep and ranges only): 87-ten-l5.md 1552–1640, 2177–2240, 2560–3260, 3650–3776, 4414–4640,
4734–4818, 4919–4931, 4984–5010, 9940–10060, 10282–10310, 10484–10540, 12000–12016; P-APPC2.md 1–148, 277–312,
1200–1356, 1470–1500; WPH 115–130; WP-PROV 345–380; B-SOLV 120–132; N-APP1 180–196; R-SCOPE-W 74–156; SCOPE-W
(fixed copy) C5, C10, Q3 row 9, plan 3, §6.

1. η₀ is unweighted at every level (lem:tl5-hf-linfty; lem:tl5-hf4-mixed 4931: "η₀ ≥ max(𝔰, |Ψ_C| (|C| ≤ 4),
   |D̂Ψ_C| (|C| ≤ 3)) on N₀ ∩ Q(t, b)"). Later sharpenings only multiply η₀ by weights ≤ 1. δ_w carries μ^|I|.
2. G^♯ − ĝ vanishes to order 2 on N₀⁺, not 3 (lem:tl5-xt-order (c) with m = 3; cor:tl5-xt-data;
   rem:tl5-xt-background). R-SCOPE-W M3 and the brief say order 3 (g′ and G^♯ conflated).
   At level four 𝔰 = 0 on N₀ (all its entries have order ≤ 2), so η₀ = sup over N₀ ∩ D^κ of the order-3 and
   order-4 quantities only.
3. Route R: since G^♯ solves the reduced equation to all orders on N, L̂h + N(h) = 2R̂ic holds to all orders on N₀
   and N₁. On N₀, with h = O((v−½)³), the restrictions of the T-commuted equations are linear ODEs along u with seed
   coefficients (T is the seed's static Killing field: 1/U′(u) = f(−u)/2 = c(u), checked), commutator terms vanish on
   N₀ (π^T = O((v−½)³), π^K = O((v−½)⁴)), N(h) = O((v−½)⁴). Π := ℒ_T³h|N₀:
   D̂_(ê₃)Π = (3e^(2W)/R)Π − Ω̂² ℒ_T²(2R̂ic). In chart components (b = 0 on N₀, seed connection along ∂_u
   x-independent) the system is diagonal with closed-form integrating factors.
4. Seed check (FLOAT, mpmath 30 digits, sdata/seedgrowth.py, 17 MB): r_s = 10.24756039; R_s(u, ½) = 2.19295 at
   u = −2 and 1.15222 at u = −1.1; (r_s/R)^(3/2) = 10.10 and 26.52; ∂_uR = −2e^(2W) confirmed numerically.
   4.996·3·e^0.33 = 20.85 (thm:tl5-xt (c) at v* = 7/2, K̄₁ ≤ 0.11).
5. lem:tl5-hfxi-data (b) bounds δ_w with |D̂Ψ_I| (order N + 1). On N₀ that is an over-bound: e_i has only the
   tangential derivatives (lem:tl5-hf-densities) and 𝔟 = 0 there (H = 0), so δ_w's N₀ part needs order ≤ 4 in v.
   On N₁, H ≠ 0, so 𝔟 brings order 5, but multiplied by |H|.
6. δ_w on N₁ is dominated by the unweighted words (I = ∅): h|N₁ = (g_N − ĝ) + gauge part from ξ′ (thm:tl5-wg-data:
   G^♯⁻¹ = g_N⁻¹ − (e^(−2W)/2)(ξ′⊗e₄ + e₄⊗ξ′)). ξ′ solves eq:tl5-wg-transport on N₁, source Υ(g′), bounded by ε₁.
   So δ_w ≤ ε^♯ (~1e-17) needs ε₀ and ξ′ to ~1e-18, against ~5e-4 for (X)/(T).
7. Corner: Π(S) = 0 exactly; Φ(S) linear in E₄ = ∂_v⁴(g_N − ĝ)(S) (∂_u∂_v³(g′ − ĝ) = 0 on N₀).
   On N₁ every ∂_u^k h(S) = 0 (h = 0 on N₀).
8. Existing bounds in the record: none of η₀, δ_w, ε₀, ε₁, K̄₁ is enclosed anywhere. B-SOLV computed (FLOAT, 45
   digits, pilot s2A) the carried v-jets of G against the transport hierarchy: orders 4–5 ≤ 1e-25, 6–7 ≤ 2e-21.
   WP-PROV: η₀^♯ = 2.12617e-18 (FLOAT), ε^♯ = 1.3614e-16 (stub) / 1.8818e-17 (p1A set), 𝔰₁ = 8586222425339459/2^66.
   WPH: R₀, r_M0, L_η "are not built" (SCOPE-R T5), so η₀^♯ is the evaluator's model value.
9. η₀ at level four needs R̂ic's derivatives of order 4 on N₀ (the angular Laplacian of Π in Φ's equation), within
   S5's K = 4 certificates but beyond ϱ's |J| ≤ 3.

## 2026-12-13 01:17 UTC — written

LEMMAS.md (D1–D9, draft, not reader-checked) and the report S/reader/reports/S-DATA.md written. Main additions since
the last entry: on N₀ the transport is diagonal in chart components with closed-form factors (D3′), so no Gronwall is
needed there; on N₁ the transverse jets go by a defect Gronwall along the G^♯-null generator (D7); δ_w's N₁ word I = ∅
needs ε₀, |ξ′| ≲ 1e-20 and ε₁ ≲ 1e-21 (estimated), the likely binding item; markers proposed:
computational-appc-data-{1a,2d,1d}, computational-appc-gauge-{1a,2d,1d}, and proof-appc-data if merged unchecked.
