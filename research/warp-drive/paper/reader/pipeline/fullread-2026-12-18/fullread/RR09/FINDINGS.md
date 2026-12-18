# RR09 — Chapter 15, `24-s05-dynamics.md`

## Header

- **Unit:** RR09, Ch 15, `chapters/24-s05-dynamics.md`, lines 1–1747 in UNITS.tsv. The file has 1746 lines, the last
  ending in a newline, so lines 1–1746 were read, in full and in order.
- **Brief:** `BRIEF-RR.md`, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- **Started:** Fri Dec 18 06:03:25 UTC 2026 (no partial work found: `RR09/` did not exist).
  **Ended:** Fri Dec 18 06:23:35 UTC 2026 (`date -u`). The session's context was compacted once
  during the reading. Wall-clock figures are as `date -u` reported them.
- **Files read** (md5 at start; line numbers refer to these versions):

| file | md5 | lines read |
|---|---|---|
| chapters/24-s05-dynamics.md | abecb1c6d11d31d3ab4355fc1457ef14 | 1–1746 (all) |
| chapters/23-s04-compactified.md | 498bf0726d3a50379d0ffb38d01b3489 | 35–284 (sec:ii-a-1, sec:ii-a-2, lem:ii-a-2-5, def:ii-a-2-8, eq:ii-a-2-1/2, lem:ii-a-2-10), 1060–1095 (def:ii-a-8-1, lem:ii-a-8-2) |
| chapters/20-s01-spectral-bounded.md | 37499aa40d743710c92a3076922886c2 | 32–185 ((H1)–(H5), eq:i-a-1-5, ϑ_in, p_in), 630–680 (lem:i-a-4-1), 775–830 (eq:i-a-4-5/6/7, lem:i-a-4-5, prop:i-a-4-6) |
| chapters/21-s02-spectral-high.md | e45967d8ccbbdebe011df02980dae224 | 38–212 ((H6)–(H8), (Γ.1)–(Γ.4), lem:i-b-1-1), 632–660 (lem:i-b-4-1) |
| chapters/98-references.md | 41ba2c4769ed902240c1cd372849abb1 | entries [Hin26c], [Hin21], [Hin23c], [HPS77] |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | all |
| chapters/22-s03-spectral-low.md | 2314990bf513d377f8209b171aa14935 | labels located by grep only (def:i-c-5-1, cor:i-c-5-2), not read |

- **Cited literature:** [Hin26c] = arXiv:2606.28008v1. Its full text was obtained by its arXiv identifier alone (arxiv.org
  itself is refused by the proxy here; the alphaXiv service was given only the identifier URL). From it I read
  Lemma 4.6 and its proof, (2.27), (4.13)–(4.14), (4.18), (4.67), Definition 3.19, Definition 5.11, Definition 5.15 with
  the paragraph after it, and (6.5). This was to check the chapter's list of misprints in [Hin26c] (lines 1708–1723).
- **Not read** (as the brief requires): P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md, any earlier reading of this
  chapter, P/pipeline/. Nothing in the repository was edited.
- **Checked by computation** (all scripts in `RR09/checks/`, both exit 0):
  - `c01_minkowski_3b_eb.py` (sympy). This script checks:
    - the 3b Minkowski Hamilton field and the rescaled field of eq:ii-b-3-4 (all seven identities), and ρ_∞²Ḡ_3b;
    - the eb symbol eq:ii-b-7-1, and the 3b↔eb coordinate relations of lem:ii-b-7-3 (σ_eb = −σ_3b(u + ξ̂_3b),
      ξ_eb = −2ξ_3b, η_eb = x_Iη_3b);
    - G_eb = G⁰ + ¼x_I²ξ², eq:ii-b-7-4 (H⁰σ_eb = 0 and the four identities), and H_(x_I) = −x_I∂_(ξ_eb);
    - the Tangherlini components of Remark (K1)(a);
    - the logistic and u-solutions of lem:ii-b-3-2 (ii)–(iii) and the eb solutions of lem:ii-b-7-2;
    - the radial form of □_ḡ in eq:ii-c-1-3.
  - `c02_literature_and_constants.py` (sympy, exact rationals). This script checks:
    - each misprint claim about [Hin26c]:
      - the angular term g_(𝕊³)/(2x_I²) of ḡ against Minkowski;
      - the cone {ξ_3b = 2σ_3b} as the characteristic set of 2r∂_(t_*) − r∂_r = r(∂_t − ∂_r);
      - the factor −4 in (4.18);
      - the sign g⁻¹(ζ, dt) > 0 on Σ⁺;
      - the weights lowered by 2 under x_I⁻²ρ₊⁻²;
    - every numerical constant of lem:ii-c-5-3, lem:ii-c-5-4 and lem:ii-c-5-5.
  - Every other step was checked by hand. Those steps are listed under "Hardest steps checked" below.

## Counts by grade

| grade | count |
|---|---|
| M | 0 |
| m | 0 |
| n | 1 |

## Findings

### RR09-n1 (n) — `24-s05-dynamics.md:1486–1487`, proof of lem:ii-c1-2-1 (G3)

Quoted: "Here R_i (and −D_wΦ_b at i = 1) is a sum of products of derivatives of order ≤ i of β and of order ≤ i − 1
of 𝒮_Φβ, and of derivatives of order ≤ i of Φ".

**What is wrong.** R_i contains derivatives of β of order at most i − 1, not i. Differentiating β((Φ_y, Φ_a)(w, 𝒮_Φβ(w)))
i times by Faà di Bruno gives exactly one term with D^iβ. That term is D^iβ[(D_w(Φ_y, Φ_a) + ∂_b(Φ_y, Φ_a)D𝒮_Φβ)^(⊗i)],
which the display already writes out as the leading term.

**Why it matters.** As printed, the bound on R_i would involve ‖D^iβ‖_∞ = M_iϵρ(t). Then the constant in
[[eq:ii-c1-2-5]] could not be C(T, M₀, …, M_(i−1)), and the inductive choice of M_i in the proof of thm:ii-c1-1-1 would
become circular. With "≤ i − 1" the stated constant is the right one. The proof is correct; only this sentence
understates what it shows.

**Repair** (patches.json, RR09-n1): "of derivatives of order ≤ i of β and of order ≤ i − 1 of 𝒮_Φβ" →
"of derivatives of order ≤ i − 1 of β and of order ≤ i − 1 of 𝒮_Φβ". After the change line 1487 is 115 characters long.

## Checked and found right (the hardest steps)

1. **lem:ii-b-1-1 weights.**
   - g − ḡ ∈ C^∞(S² ᵉ³ᵇT*) near ℐ⁺ follows from lem:ii-a-2-5 (x_I²dr² in ρ₀⁻²x_I⁻²ρ₊⁻² C^∞(S² ᵉᵇT*)).
   - r = ρ₊⁻¹x_I⁻² near ℐ⁺ ∩ ι⁺.
   - ᵉ³ᵇT = ᵉᵇT away from K⁺ (def:ii-a-2-8).
   - The inverse weight is ρ₀⁴x_I⁴ρ₊⁴.
   - "dr² = x_I⁻² · x_I² dr²" is the factorisation through the spanning element x_I²dr², not a tautology.
2. **sec:ii-b-3 and lem:ii-b-3-2 / lem:ii-b-3-3.**
   - The rescaled 3b field eq:ii-b-3-4 and the radial sets with their conic extensions.
   - The convexity computations: 𝖧²ρ₊ < 0 at critical points, and 𝖧²ρ_K > 0, including the case η̂ = 0.
   - The ω-limit argument and the explicit logistic solutions.
3. **lem:ii-b-4-2 and eq:ii-b-4-1.**
   - The signs via H_G t_* = −τ₁ − 2σg₀₀.
   - The constant C_F ≥ 2(C₁ + 1)/c_β.
   - The use of (H3), with β = inf(∓β₀⁻¹ρ_∞τ₁) > 0, and of lem:i-a-4-1, which gives 𝖧q̃ ≥ c′q̃ on a neighbourhood
     in S*X̃° and not only on Σ₀.
4. **prop:ii-b-6-1.**
   - All three cases σ > 0, σ = 0 and σ < 0.
   - In the σ < 0 case, q₋₁ ≤ −2β_Γ on Γ₋₁ follows from (Γ.4) with z₀ = −1.
   - (H8)(a) is applied to a curve in Σ⁺₋₁ ⊂ Σ₋₁, which is within its hypotheses.
5. **sec:ii-b-7.**
   - The sign of σ_eb, with |g(V, V) − ḡ(V, V)| ≤ ½(t_*² + 2t_*r).
   - lem:ii-b-7-2 and the asymptotics of lem:ii-b-7-3.
   - The order table of prop:ii-b-8-1 and prop:ii-b-8-2.
6. **sec:ii-c-1.**
   - lem:ii-c-1-3: ω^μΓ̄_κμν = 0 from the symmetry of T; ḡ⁻¹(dt_*, dx^i) = −ω^i; the difference terms in ρ³ and ρ⁴.
   - lem:ii-c-1-4, including eq:ii-c-1-4 and the weights of the Q and g₀₀ terms.
7. **sec:ii-c-2.**
   - The density change ½f⁻¹H_G f.
   - lem:ii-c-2-5: the Jordan-form inner product and ΛNΛ⁻¹ = δN.
   - lem:ii-c-2-6: (ρ∂_ρ)* = −ρ∂_ρ + 4 for ρ⁻⁵dρ, hence c = 3/2, the ±(S + S*) term and p_in = −2a, which gives
     ϑ^(3b)_in = ϑ_in as eq:i-a-1-5 defines it (sup max spec(p_in − (S + S^(∗h))), 20-s01 line 166).
   - The indicial roots 0 and 2 (−ℓ and ℓ + 2 in general) and the weight conversion ρ^αL²(|dx|) = ρ^(α+2)L²(μ_b).
8. **lem:ii-c-3-2, the time function, every inequality.**
   - The A, B and −2AB bounds, |h(V, V)| and c_V.
   - The F₁/F₂ gluing (C′ ≥ 1/(4C), F₁/F₂ ≥ 3/2 at 2/C) and the smooth minimum with e^(−κ/2)min ≤ F ≤ min.
   - C′(1 + C/2) ≤ ½ ⟺ C^ℓ ≤ 2 + C.
   - Ω ⊂ {r ≥ r₀}, since M is the closure of {r ≥ r₀} (sec:ii-a-1).
9. **sec:ii-c-5, the order function.**
   - All constants (c02), and 𝖧̄f_T = 2ϱ⁻¹ exactly.
   - The support condition ϱ < (5/16)ϵ_ιδ.
   - The bound u + ξ̂_3b ≥ ϵ_I²/8, which gives |ξ̂| ≤ ¼.
   - The gluing sign, the values at the radial sets and the threshold inequalities for s_in and s_out.
10. **thm:ii-c1-1-1, persistence of the stable and unstable hypersurfaces.**
    - (T1)–(T5) and the Duhamel bound C_*C_εe^(ετ).
    - The one-step lemma (G1)–(G3), apart from n1.
    - The forward and backward induction constants, including e^(−νT)(1 + T)^ℓ ≤ ¼.
    - The C^(k−1) limit and the consistency for all times.
11. **lem:ii-c1-3-1 to prop:ii-c1-3-4.**
    - ν = ν_min/(4 sup q₁) leaves a margin of a factor 2.
    - eq:ii-c1-3-2 with Ŵp₁ = −2p₁∂_(t_*)p₁, and z·∂_zG₁ = 2G₁ + q₁.
    - k = d₀ − 1 ≥ 2 and T_♭ = 2/C′ ≥ 2.
12. **Remarks on [Hin26c] (lines 1690–1746), checked against the cited paper's own text.**

    | claim in the chapter | what [Hin26c] prints, and the check |
    |---|---|
    | Lemma 4.6 (2) should say "strictly decreasing" | It says "increasing". At a critical point 𝖧²ρ₊ < 0, so ρ₊ decreases. |
    | The conic extension is {ξ_3b = 2σ_3b} | It prints −2σ_3b. Its own (4.14) has ξ̂_3b = ξ_3b/σ_3b. |
    | The field is 2r∂_(t_*) − r∂_r = r(∂_t − ∂_r) | It prints r∂_(t_*) − 2r∂_r, whose characteristic set is ξ_3b = σ_3b/2. |
    | (4.18) should have −4 | It has −2. |
    | The angular term of ḡ is g/(2x_I²) | (2.27) has g/x_I², which gives 2r²g_(𝕊³). (4.67) has coefficient 1. |
    | Def 5.15: the factor lowers the weights by 2 | It states +2. Def 3.19's weight is x_I^(2α_I)ρ₊^(α₊)ρ_K^(α_K). |
    | p. 107 should read x_I²ρ₊²(g + h) | It prints x_I⁻²ρ₊⁻²(g + h), which is not a non-degenerate section. |
    | Def 5.11 (1) should say "non-increasing" | "non-decreasing" contradicts its own ±H_G𝗌 ≤ 0, since +H_G is future on Σ⁺ by its Lemma 4.6 (2). |
    | (6.5): Σ⁺ should be g⁻¹(ζ, dt^♭_*) > 0 | It prints ≤ 0. On Σ⁺ (σ_3b < 0), g⁻¹(ζ, dt) = −σ_3b/r > 0. |

    Every claim holds.

No line of the unit was left unread.
