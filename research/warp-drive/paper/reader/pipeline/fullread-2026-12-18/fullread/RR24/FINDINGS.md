# RR24 findings: Chapter 28, the augmented low-energy resolvent and 2-admissibility

## Header

- **Unit:** RR24, Ch 28.
- **File read in full:** `37-s18-augmented.md`, md5 `f803ece3e930a233b26f05f94c64394e`, lines 1–1169 (1168 lines,
  89879 bytes).
- **Start:** Fri Dec 18 06:35:36 UTC 2026. **End:** Fri Dec 18 07:00:51 UTC 2026 (`date -u`; the session was
  compacted part way, and the clock readings are given as printed).
- **Cited material consulted, only at the cited labels:**

| File | md5 | What was read |
|---|---|---|
| `34-s15-linearised.md` | `86555dcd5b63c36b3c3266b8c7e14a3d` | prop:iii-f-4-1; prop:iii-f1-2-3; prop:iii-f1-3-3; cor:iii-f2-1-2; lem:iii-f2-1-3; prop:iii-f2-4-1; sec:iii-f2-5; lem:iii-f3-1-1; prop:iii-f3-2-2; eq:iii-f3-4-1; prop:iii-f3-4-1; cor:iii-f3-4-2; sec:iii-f4-1, iii-f4-2; lem:iii-f4-2-2; lem:iii-f4-3-1 (l. 1736 ff.) |
| `22-s03-spectral-low.md` | `2314990bf513d377f8209b171aa14935` | sec:i-c-4-3 and thm:i-c-4-3 (l. 557–596); def:i-c-5-1; cor:i-c-5-2 (l. 669–715); sec:i-c-6, def:i-c-6-1, lem:i-c-6-2 (l. 874–911); thm:i-c-6-4 (l. 1061 ff.); its proof, sec:i-c-6-4 to sec:i-c-6-6; lem:i-c-6-5; eq:i-c-6-11; cor:i-c-6-6; rem:i-c-6-7; thm:i-c-7-1 |
| `29-s10-nash-moser.md` | `d032171d882683f9e46c0377c0d1adf0` | sec:ii-g1-4-3; lem:ii-g1-4-6 (l. 1187–1215); prop:ii-g1-4-7 |
| `23-s04-compactified.md` | `498bf0726d3a50379d0ffb38d01b3489` | sec:ii-a-5-1; lem:ii-a-5-1; lem:ii-a-5-2; lem:ii-a-5-3 |
| `21-s02-spectral-high.md` | `e45967d8ccbbdebe011df02980dae224` | (H7) and (Γ.4), eq:i-b-1-4 (l. 134–158); sec:i-b-1-4; thm:i-b-1-3 (3), (5) |
| `24-s05-dynamics.md` | `abecb1c6d11d31d3ab4355fc1457ef14` | def:ii-c-2-1; def:ii-c-2-4; lem:ii-c-2-6; def:ii-c-2-7 |
| `20-s01-spectral-bounded.md` | `37499aa40d743710c92a3076922886c2` | sec:i-a-1-1; def:i-a-admissible; rem:i-a-1-1; lem:i-a-7-1; thm:i-a-7-2 |
| `31-s12-mp-dynamics.md` | `5a67db4fd8c2b450b4c1dfbc55b0b9ca` | def:s12-radii |
| `38-s19-forward-cone.md` | `98731dd841f9f16ad443bba00224aa8c` | the statements of cor:iii-h2-1-2 and thm:iii-h2-2-1 only |
| `98-references.md` | `41ba2c4769ed902240c1cd372849abb1` | the entries [Hin26], [Hin26c], [Hin26d], [AHW24] |
| `../STYLE.md` | `991a0b238a9ae05b937fe81a2a2d67a4` | in full |

- **Every cross-reference** of the unit (147, listed in `checks/refs.txt`) resolves to a defined label.
- **Checked by computation.** All scripts are in `checks/`, run with `python3` (3.13.18), sympy 1.14.0 and
  mpmath 1.3.0, and each ends with "ALL OK".
  - `c1_zero_frequency.py` checks lem:iii-h-2-3 and lem:iii-h-2-2 (a):
    - the noncommutative expansion of L_b(c(t h + h̆)), in sympy;
    - the cut-off integrals ∫(tχ_+)″ = 1, ∫χ_+′ = 1 and ∫χ_+″ = 0, and κ(r) = κ_0r − κ_1 and κ′(r) = κ′_0r² − κ′_1,
      identically in r ≥ 1, exactly in sympy;
    - a toy model end to end with mpmath at 30 digits: f̂(0) = L_2h + L_1h̆ + L_0w_S and L_1ġ + L_0w_ḃ at r = 1/3 and
      at r = 3/2.
  - `c2_spectral_side.py` checks lem:iii-h-2-5, lem:iii-h-5-2 (a), rem:iii-h-5-3, eq:iii-h1-5-4 and cor:iii-h-4-3:
    - the Fourier identities, with Φ(0) = 1 exact;
    - in a toy model with mpmath, for Im σ > 0: ℱ(χ_K) = iσ⁻¹Ψ, ℱ(t_*χ_K) = ∂_σ(σ⁻¹Ψ), Ψ = Φ(σr), and
      ℱ(L_b(χ_K h^(≤1))) = L̂_b(σ)ĥ^aug(σ);
    - the leading term diag(iI, −I) of B̂D.
  - `c3_rows_and_pairings.py` checks rem:s18-rows and prop:iii-h-3-2, exactly in sympy:
    - the kernel of the pairing matrix [[I, τ], [τ^T, I]] has dimension dim 𝒮_1 in 4 + 1 and in 3 + 1, also for a
      generic rational isometry;
    - the 11 × 11 block triangular determinant is 972π²²m¹⁰ = 3π²(3π²m/2)⁴(2π²m)⁶.
  - `c4_weights_integrals.py` checks the weight bookkeeping of eq:iii-h-1-1 and rem:iii-h-2-6 over α + 2 ∈ (0, 1), with
    ϵ_0 = δ = ¼(1 − (α + 2)). It also checks:
    - the embedding thresholds;
    - the integrals of lem:iii-h-2-4 (b), (c) and (d);
    - the exponent bookkeeping of the Hardy step of lem:iii-h1-6-2, with a numerical test of its constant
      1/((2a + 1)(2ℓ − 2a − 2)) at ℓ = 1 and ℓ = 2, in mpmath;
    - the thresholds of lem:iii-h1-1-2 and of sec:s18-remarks (b).
  - `c5_geometry.py` checks:
    - the support claims of eq:iii-h-1-2 and lem:iii-h-2-2, on an exact rational grid;
    - the support geometry of lem:iii-h1-6-2, r > r_0/3 and t > r/8, proved symbolically in two cases;
    - the kernel range of lem:iii-h1-6-1 (RR24-n1).

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 0 |
| n | 1 |

## Findings

### RR24-n1 (n): the kernel range in lem:iii-h1-6-1 holds only for ν_1 small

- **Where:** `37-s18-augmented.md:1035–1036`.
- **Text:** "All of these are translation-invariant, with kernel range at most 4d′(1 + ν_1)ν_1⟨x⟩ ≤ ν_0⟨x⟩ for ν_1 small
  (compositions add ranges, with ⟨x′⟩ ≤ (1 + ν_1)⟨x⟩ on them)."
- **What is wrong.** The longest composition among A, Q_0, R_1, Q, R and Q′ is RQ in Q′ = Q + RQ, which has
  2d′ + 2(d′ − 1) + 1 = 4d′ − 1 factors Op(·). Each factor has range ν_1 times ⟨·⟩ at its own output point, and that
  point drifts by the factor (1 + ν_1) at each step. The argument in the parenthesis therefore gives
  Σ_(i<n) ν_1(1 + ν_1)^i⟨x⟩ = ((1 + ν_1)^n − 1)⟨x⟩ with n = 4d′ − 1. The factor (1 + ν_1) enters to the power n, not
  once. The printed bound 4d′(1 + ν_1)ν_1⟨x⟩ is smaller than this for some ν_1:
  - at d′ = 2 and ν_1 = 1/10 it is 0.880⟨x⟩, against 0.949⟨x⟩;
  - at d′ = 3 and ν_1 = 1/20 it is 0.630⟨x⟩, against 0.710⟨x⟩.

  It holds only once ν_1 is small depending on d′: the leading terms are 4d′ν_1 against (4d′ − 1)ν_1.
- **Effect.** Since the sentence asks for ν_1 small anyway, the conclusion, range ≤ ν_0⟨x⟩, is unaffected. A reader
  who checks the arithmetic is misled.
- **Evidence:** `checks/c5_geometry.py`, part (3).
- **Repair (local, in patches.json):** "kernel range at most 4d′(1 + ν_1)ν_1⟨x⟩ ≤ ν_0⟨x⟩" →
  "kernel range below ((1 + ν_1)^(4d′) − 1)⟨x⟩ ≤ ν_0⟨x⟩". The patched line is 119 characters.

## Hardest steps checked and found right

1. **thm:iii-h-4-1 (1), extending thm:i-c-6-4 to columns that depend on σ.** Checked:
   - the new Step 1 identity, with the two extra terms (1 − χ_zf)F_i(0) and χ_zf(F_i(σ) − F_i(0)), bounded by
     eq:iii-h-4-4 with (A1) and by (A3);
   - eq:iii-h-4-3 from eq:i-c-6-1;
   - the Step 2 column term Cς^η|c| through eq:iii-h-4-3 and (A2) with η′ = η ≤ ϵ_0;
   - the final absorption.
2. **thm:iii-h-4-1 (2)–(3).** Checked:
   - index 0 from finite rank, since the columns lie in 𝒴_σ by (A2);
   - the Schur-complement formula for 𝒫(σ)⁻¹;
   - Ξ(σ) invertible, via the kernel element (−RΣc_iF_i, c);
   - C^j regularity from (A4) with M ≥ ϵ + α_+ + 1, s′ ≥ s + ϵ − 1 and Banach–Steinhaus.
3. **prop:iii-h-3-2.** Checked:
   - w ∈ 𝒜¹ ⊂ H̄_b^(∞,α), as α < −1, so u + w ∈ 𝒳_0 and no integration by parts is needed;
   - the triangular pairing system, against lem:iii-f4-3-1, with determinant 972π²²m¹⁰;
   - B(b) invertible;
   - the compactness argument for the uniform bound.

   The counterexample of rem:s18-rows to [Hin26, (10.6b)] alone is correct: the kernel of the pairing matrix is
   {(−τS, S)}, of dimension dim 𝒮_1 ≤ dim 𝔟.
4. **lem:iii-h-2-3.** The κ_2-term (κ_2L_1h = L_0(−κ_2h̆) by L_1h + L_0h̆ = 0) and κ, κ′ affine, resp. quadratic, in r for
   r ≥ 1. Exact and toy checks.
5. **lem:iii-h-2-4 and lem:iii-h-2-5.** Checked:
   - f̂_∞ = r⁻³G(σr, x) and (ζ∂_ζ)^jG = ∫e^(iζs)(−∂_s s)^jF;
   - the weights ρ_scfρ_tf = ⟨x⟩⁻¹, square integrability iff β_tf < 3, and l < −1 against eq:ii-g1-4-5a;
   - the Hölder bound ς^(1−a);
   - Ψ = Φ(σr) with Φ(0) = 1;
   - the transforms of the cut-off states, numerically in a toy model.
6. **lem:iii-h1-1-2 (c) on Σ_0 ∩ ℝ.** The orders there are admissible only at σ_0 = ±1, while thm:i-c-4-3 (1) and
   cor:i-c-5-2 (b) are stated for 𝗋_± admissible on J_±.
   - On the real axis θ ∈ {0, π}, so only N_tf(±1) and the operator at real σ enter. Admissibility at ±1 suffices, and
     the chapter says so.
   - (A2) for these orders follows from lem:ii-g1-4-6, as they are constant near R_out, the zero section over sctf.
7. **lem:iii-h1-3-1.** Checked:
   - the exponent bookkeeping |σ|^(2(j_1−1+(j′+1)δ+j_4)) ≤ |σ|^(2(j_1+j_4)), using (k + 1)δ ≤ 1 from
     δ_Γ(0) < 1/(2(k + 1)) and continuity;
   - the index ranges j_1 + j_3 + j_4 ≤ k;
   - the uniform equivalence of the three norms on c/2 ≤ |σ| ≤ C_0, where ρ_scf⟨x⟩ and hρ⟨x⟩ lie in [½, 2/c].
8. **lem:iii-h1-5-1.** Checked:
   - −σ²ĥ^aug = (Ψ − σ∂_σΨ)h − iσΨh̆;
   - the ζ-forms;
   - β′ = α_sf + 1 < 0 and β″ = α_sf + 2 < 1 via eq:ii-g1-4-5a with l + 4 = β_tf < q.
9. **lem:iii-h1-6-2.** Checked:
   - the Hardy inequality, with a ∈ (−½, ℓ − 1), the cancellation to t′⁰ and a numerical test of the constant;
   - the cut-off step;
   - the extension across {r = r_0};
   - the support geometry for general 𝗌: r ≥ 6r_0/17 > r_0/3 and t ≥ (1 + r)/8 > r/8 for
     ν_0 ≤ min(1/16, r_0/8), in both cases r_0 ≤ ½ and r_0 > ½.
10. **sec:iii-h1-7.** Checked:
    - the weights through steps (i)–(vi): (iv) order 𝗌 − 1, β = α_sf + 2, ℓ = 1; (v) β = α_sf + 1, ℓ = 2;
    - that the conclusion is def:ii-c-2-7, relaxed with margin 1;
    - that δ_Γ(0) < 1/(2(k + 1)) < 1 forces γ_− < 0, so ℬ_k gives trapping admissibility;
    - the 3 + 1 comparison −3/2 − ϵ and sf-loss δ > α_sf + 3/2.

Lines not reached: none.
