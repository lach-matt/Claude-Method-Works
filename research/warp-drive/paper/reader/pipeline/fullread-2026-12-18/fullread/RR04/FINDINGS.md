# RR04 — referee report

Unit: RR04, printed Chapter 11, `chapters/20-s01-spectral-bounded.md`, lines 1–1719 (1718 newline-terminated lines
plus an unterminated last line), 140064 bytes. Read in full, in order, twice.

Brief: `fullread/BRIEF-RR.md`, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c (verified).

Start: Fri Dec 18 06:03:26 UTC 2026. End: Fri Dec 18 06:38 UTC 2026 (`date -u`). This continues a referee who began
on 2026-12-13 and was stopped by a pause. I read and re-ran the three scripts that referee left (c01–c03), and I
checked every result in them myself. The findings below are mine.

## Files read

All paths are under P = `research/warp-drive/paper/reader/`.

| file | md5 | lines read |
|---|---|---|
| chapters/20-s01-spectral-bounded.md | 37499aa40d743710c92a3076922886c2 | 1–1719, in full, twice |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | in full |
| chapters/21-s02-spectral-high.md | e45967d8ccbbdebe011df02980dae224 | 150–509 and sec:i-b-8-4, the proof of thm:i-b-1-3 (3) |
| chapters/95-standard-results.md | 8060f7c5ec3f4d858cfd4281fd01d3e2 | 825–880 (thm:std-melrose-sc) |
| chapters/22-s03-spectral-low.md | (label use only) | 552–566 (use of lem:i-a-7-1) |
| chapters/98-references.md | (entries only) | 86–92 ([Hin26c]) and 150 ([Mel94]) |
| chapters/47-s28-gluing.md | ff27c9de2bd6cbd8c60186085f543b21 | label resolution only |

I also used targeted greps across `chapters/`, for labels and for the uses of lem:i-a-3-1 and lem:i-a-7-1. Every
[[label]] in the unit resolves (`refs.txt`).

I did not read P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md or any earlier reading of this chapter. I did not use
any program under P/pipeline/.

## Computational checks

All checks ran with Python 3.13.18 and sympy 1.14.0, in exact arithmetic (symbolic, or exact rationals). Every script
in `checks/` runs as it stands and ends with all checks OK.

- `c01_spectral_family_adjoints.py`, inherited and re-run. It checks:
  - the Minkowski T = 2iρ(ρ∂_ρ − 3/2);
  - ρ⁻²Δ = (ρD_ρ)² + Δ_S + 2ρ∂_ρ;
  - the adjoints with respect to ρ⁻⁵dρ;
  - A^(∗h) = A + 2iρ²H′/H;
  - S′ = −conj(S) − ρH′/H, which is the evidence for n1.
- `c02_hamilton_boundary.py`, inherited and re-run. It checks:
  - H_p in (x, y, τ, μ);
  - eq 4-4;
  - eq 4-5, with 𝖧q = 4σ₀|η|²;
  - the logistic flow of Lemma 4-5;
  - eq 4-11;
  - the bound in Lemma 7-1.
- `c03_identities.py`, inherited and re-run. It checks:
  - eq 3-6;
  - the Lyapunov equation and the Jordan scaling;
  - the commutator of Lemma 4-8;
  - the threshold arithmetic, including Remark 4-8-sign;
  - the dilations of Lemma 6-1.
- `c04_commutant_symbols.py`, new; it takes about 70 s. It models the Hamilton field as d/dt along a curve with
  prescribed derivatives.
  - Proposition 4-2, direct and adjoint: the symbol identities, the Q and Q^♭ bounds, and z_εb_ε = ǎ_ε.
  - Proposition 4-6:
    - 𝖧g = 0 and 𝖧q = 4σ₀|η|²;
    - the commutant identity for ε₀ = ±1, and Q at R_in;
    - the adjoint bracket;
    - K's symbol 4|σ₀| at R_in;
    - 20,000 exact rational samples of the cut-off inequalities.
  - Proposition 4-9:
    - 𝖧̃g̃ = 0 and 𝖧̃q = −4|η|²;
    - the identity, Q at R_out and the adjoint bracket;
    - the threshold equivalence;
    - 20,000 samples of the cut-off inequalities.
  - Proposition 5-2: 𝖧_f(ǎ²) with a variable order, the decomposition −b² − b_e² + e², and Q₀ ≥ C_z.
  - Lemma 4-1: 𝖧y = 2β₀y, the formula for 𝖧q̃, and absorption with C′ = C + C²/(2c₁).
  - Random rational Hermitian matrices:
    - Im_h(σT);
    - Im_h(−2iρS) = −ρ(S + S^(∗h));
    - the Θ-conjugation;
    - W^(∗h)W = W^†W + H⁻¹[W^†, H]W.
  - The difference-quotient identities of Theorem 7-2 (6).
- `c04n_negative_controls.py`, new. It shows that c04 is not vacuous. In the R_in cut-off term the coefficient 8
  holds and 4 or 16 fail. r′_ε = r′ + κθ fails, and 𝖧q = 2σ₀|η|² fails.
- `c05_energy_kernel.py`, new; it takes about 35 s.
  - On a curved 1+1 Lorentzian metric with complex u = a + ib:
    - div T = −Re(□u ∂ū);
    - div(T(W,·)^♯) = −Re(□u Wū) + ½T^(ij)(L_W g)_(ij);
    - ^(wX)K = w ^(X)K + T(∇w, X).
  - T(e₀, e₀) = ½Σ|e_αu|².
  - ∫_a^s e^(γr)dr ≤ e^(γs)/γ.
  - The weighted Poincaré inequality on exact examples, forward and backward.
  - Lemma 7-4: the integrability exponent r < a − 2, and the H^(0,r) ↔ μ_b identity.
  - The leading-term ODE with a 2×2 Jordan block: τ^J is polynomial in log τ of degree at most N − 1,
    ∫₀¹τ^(−1/2)(1 − log τ)²dτ = 26, and the borderline integral.
  - The arithmetic of Lemma 7-1.

The cited work [Hin26c] (arXiv:2606.28008v1) was consulted by its identifier alone, through a PDF question service.
No text of the chapter was sent. The following claims of the unit about it were confirmed against the printed pages.

- Line 102: (9.30) gives τ₁ = −H_G t_*.
- Line 602: (9.25).
- Line 784: (9.31) and p. 166 give eq 4-5.
- Line 916: (9.49) gives the sum of squares.
- Line 944: p. 169 prints "[V^α, 2iσρ²∂_ρ] = 0 unless α = (k, 0, …, 0)". The commutator is in fact nonzero whenever
  α₁ ≥ 1, as the unit says.
- Line 949: (9.45) prints −2ikσρ, while its own proof computes +2ikσρ(ρ∂_ρ)^k.
- Lines 961–965: Step 2 on p. 171 drops the term as having the good sign.
- Line 1061: Remark 9.14 and (9.53).
- Lines 1400–1401: in the proof of Theorem 9.5 (5), ρ^(1+S)u₀ and C_b^(∞,1+S̄−ε) at n = 3.
- Line 1712: p. 165 omits regularisation and quantisation.
- Line 1713: (9.50) pairs with u.
- Line 1716, item (d): p. 167 prints 𝖧q = 2|η|²(ξ + 2Re σ) − 2(ξ + Re σ)|η|², which equals 2Re σ|η|². The correct
  value is 4Re σ|η|², as c02 and c04 confirm.
- Line 1718, item (e): the proof of Theorem 9.5 cites [Hin25a, Corollary 9.38].

Not confirmed, because the pages were not seen: (5.2), (5.17), Lemma 5.12, the printed forms of (9.18)–(9.21) and
(9.16a)–(9.16c), Remark 9.6, Theorem 9.16 (3), (3.42), p. 106 and (4.28). The pages that were seen agree with the
unit's use of (9.16a), (9.16c), (9.18) and (9.54). None of these remarks carries a result of the unit.

## Counts

| grade | count |
|---|---|
| M | 0 |
| m | 0 |
| n | 2 |

## Findings

### RR04-n1 (n)

- Location: 20-s01-spectral-bounded.md:134.
- Text: "(d) P̂(σ)^(∗h) satisfies (H1)–(H4) as well, with τ₁, S and Q replaced by τ₁, −S^(∗h) and a suitable Q′".
- What is wrong: the h-adjoint of the leading term is not of the stated form. When h depends on ρ, write H for the
  matrix of h. Then T^(∗h) = 2iρ(ρ∂_ρ − 3/2 − S′) − iQ′ with S′ = −S^(∗h) − ρH⁻¹∂_ρH. The extra term is
  2iρ·ρH⁻¹∂_ρH, which lies in ρ²C^∞ and not in ρ³Diff¹_b, so it cannot be put into Q′. It can be put only into S′,
  which equals −S^(∗h) at ρ = 0 and not elsewhere.
- Why no result changes: the unit uses only S′ at ∂X. That is S̄ for the adjoint, and p̃ at R_out. The next sentence
  of the remark already says that only the principal symbol and the imaginary part enter.
- Evidence: `checks/c01_spectral_family_adjoints.py`, part (c), checks S′ = −conj(S) − ρH′/H in the scalar model, and
  its h-adjoint form.
- Repair (patches.json): "with τ₁, S and Q replaced by τ₁, an S′ equal to −S^(∗h) at ∂X and a suitable Q′". The
  paragraph is reflowed and every line is at most 114 characters.

### RR04-n2 (n)

- Location: 20-s01-spectral-bounded.md:472.
- Text: "J_ε lies in Ψ^(2𝐬−𝐦), and R_ε in Ψ^(2𝐬−𝟏)."
- What is wrong: the proof's bounds that are uniform in ε, Step 2 (d) and (e), need J_ε and R_ε bounded in these
  classes. Line 480 presumes it: "C depends only on … bounds for the families in their classes". As written, the
  hypothesis asks only for membership, which gives no uniform constant.
- Why no result changes: every application of the lemma states, or has, "bounded in".
- Evidence: the reading of Steps 2 (d) and (e) of the proof of lem:i-a-3-1 against line 480, and of each later use of
  that lemma.
- Repair (patches.json): "J_ε is bounded in Ψ^(2𝐬−𝐦), and R_ε in Ψ^(2𝐬−𝟏)." The line becomes 116 characters.

## Hardest steps checked and found right

- The commutant identities and thresholds at the horizon (Lemma 4-1, Proposition 4-2), at R_in (Proposition 4-6,
  including K = −ε₀Re_h T and the coefficient 8 in the cut-off term) and at R_out (Proposition 4-9). These were checked
  symbolically, with negative controls.
- Lemma 3-1, the regularised commutator. The limits are taken through Schwartz approximants. The pairing needs
  2κ ≤ 1, and with κ ≤ ¼ the a priori term of Lemma 3-2 at 𝐬_j − ½𝟏 is dominated by the one at 𝐬_(j−1).
- Lemma 4-8 and Remark 4-8-sign. The diagonal term is +2iα₁σρ, and it is removed through the equation, so the R_out
  threshold 𝗋 < −½ + S̄ for u^(k) is unchanged. The unit's correction of [Hin26c, (9.45)] and of p. 169 is right.
- Proposition 6-3, the energy estimate near the artificial boundary: the Stokes signs, the deformation tensor of
  e^(±γr)X, the T(X, X) bound, the weighted Poincaré inequality and the absorption, in both directions. Also
  Proposition 6-4 (uniqueness, existence by Hahn–Banach, regularity, and s < 0 by duality).
- Theorem 7-2 (1)–(3).
  - The pieces A–F, and absorption with τ = min(s_c − s₀, δ_in/2).
  - The cokernel by Green's formula, and independence of the orders.
  - Index constancy through the bordered operator over the connected parameter set.
  - The rem:i-a-index-zero claim that it is not circular, confirmed against thm:i-b-1-3 (3) in chapter 12.
- Theorem 7-2 (5): Lemma 7-4 (r < a − 2) and the leading-term ODE with a nilpotent part, giving τ^J polynomial in
  log τ of degree at most N − 1.
- Theorem 7-2 (6): continuity and differentiability of the inverse, holomorphy by the Lipschitz and Cauchy argument,
  and the count of eq 7-6.

Remarks not raised as findings:

- In Lemma 7-1 the neighbourhoods on which the regions are constant near R_in are uniform only on compact subsets of
  J, not up to ∂J. Every user in chapters 12, 22, 27, 29, 33, 34, 35, 37, 39 and 71 applies it locally or on compact
  sets. For example, chapter 22 takes σ₀ ∈ [7/8, 1].
- The N′ at line 345 need not be an integer, which is harmless.

All lines of the unit were reached.
