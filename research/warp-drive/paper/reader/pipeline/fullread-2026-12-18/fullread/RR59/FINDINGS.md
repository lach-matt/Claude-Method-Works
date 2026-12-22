# RR59 — referee findings

**Unit.** RR59, Chapter 57 (the index refinements d, l, c, f, k, n, r of the existence theorem near the
background at 10 l5): sections `sec:tl5-hfd` (line 7296) to the end of `rem:tl5-hfr-what` (line 8807).

**Files.**

| file | md5 | lines read |
|---|---|---|
| chapters/87-ten-l5.md | 102eaeba528380ac7603eeddbef2c08b | 7296–8807 in full, in order (7296–8056 twice); for cited statements only: 2123–2160 (lem:tl5-wg-norms), 3548ff (lem:tl5-continuation), 3988ff (lem:tl5-hf-fields), 4216–4260 (lem:tl5-hf-recovery, def:tl5-hf-coupling), 4341ff (lem:tl5-hf-sobolev, eq:tl5-hf-cs-r), 5204ff (def:tl5-hfg-graded), 5622ff (def:tl5-hfs-bounds), 5822ff (def:tl5-hfs-constants), 6483ff (def:tl5-hfw-constants), 6624ff (lem:tl5-hfz-rec), 6860–7100 (def:tl5-hfp-constants, lem:tl5-hfp-abs, -words, -c1, -rec, -low, thm:tl5-hfp), and the hft/hfq/hfu/hfv/hfz statements the unit cites |
| chapters/95-standard-results.md | 8060f7c5ec3f4d858cfd4281fd01d3e2 | cited standard results only |
| chapters/96-tables.md | 9aeb0804a5326c45e0c79189df629544 | constants rows only |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | house style |

Nothing under notes/, proofs/, pipeline/, STATUS.md or OPEN-WORK.md was read or run. Nothing in the
repository was changed.

**Times (date -u).** Start Fri Dec 18 07:17:19 UTC 2026. End Fri Dec 18 07:41:33 UTC 2026.

**Checked by computation** (Python 3.13.18; sympy 1.14.0 exact, mpmath 1.3.0 at 40–50 digits; numpy
2.5.3 / scipy 1.18.1 for orientation only). Scripts in `checks/`, each runnable as `python3 <name>`:

- `check_hfr_algebra.py` — sympy + mpmath, **25 PASS / 0 fail**. The split factors of
  `sec:tl5-hfr`: the identity for 𝔨_♯², 𝔨_♯² − 4𝔨_tr² − 1 = 2𝔥(𝔥+√2)/(1−𝔥)², 𝔨_T(1) = 𝔨_R(1) = 𝔨_♯;
  the AM–GM step and (S + √2𝔥√X)² ≤ (1 + 𝔥/√2)S² + 2𝔥(𝔥+√2)X; 2√3√(X_T X_R) ≤ 3υX_T + X_R/υ; the
  collection to 𝔨_T²X_T + 𝔨_R²X_R; the closed form of K_rec^r against the infimum over υ (300 random
  samples, relative error 6·10⁻⁵¹) and K_rec^r ≤ 𝔨_♯K_rec; `rem:tl5-hfr-what` at 𝔥 = 0
  (K² = A + 2B + (A² − AB + 4B²)^(1/2), = 5K_rec² at A = B, the three comparison identities, limit 2,
  stated ranges); `lem:tl5-hfr-low` (𝔨_T² + 6𝔨_R² = 7𝔨_♯² + (3υ + 6/υ − 9)𝔨_tr², max of 3υ + 6/υ on
  [1/7, 7] is 297/7 ≤ 45, 𝔨_R² ≤ 𝔨_♯² + 6𝔨_tr², 𝔨_T² ≤ 𝔨_♯² + 18𝔨_tr², scan over 𝔥 ∈ [0,1));
  `rem:tl5-hfk-what` ratio ranges 1/7 and 6/7; `lem:tl5-hfn-low` M^(0) = 8 and (2𝔐)^(1/2) ≥ 4.
- `check_hfr_rec_adversarial.py` — numpy/scipy Nelder–Mead, orientation only: maximises the ratio of
  the two sides of the pointwise bound of `lem:tl5-hfr-rec`(b) (w = 0) over random frame components
  and symmetric H with |H| ≤ 𝔥. **Largest ratio found 0.9039 < 1.**
- `check_hfd_leaf_counts.py` — mpmath 40 digits, **45 PASS / 0 fail**. `lem:tl5-hfd-leaf`:
  𝔖_j(𝔶) ≤ 𝔖_0(𝔶) for j = 1..6 at five weights 𝔶 including extreme ones, with the series tail bounded
  elementarily; 𝔖_0 against the C_(E,0)² formula (C_(E,0)(1,2)² = 1/12); e_j(r) for r ≤ 5 with
  Σ e_j(2j+1) = 5^r and e_0 ≥ 1; 𝔖_0 ≤ C_(E,r)² ≤ 5^r𝔖_0. `sec:tl5-hfd` counts at Λ = 0
  (𝔠^D = 80·2^n, 𝔠^(2♮) + 1 = 81·2^n, the ϱ part + 1 = 2^n, 49·1280, 𝔠^(D,7)_4 = 80(2 + 8√7) =
  1853.2808…) and on 25 random sets Λ: 𝔠^D ≤ 𝔠^(2♮), 𝔠^(D,7) ≤ 7^(n/2)𝔠^D, 0 ≤ 𝔠^ϱ ≤ 𝔠^♮ − 𝔠^D.
- `check_hfc_hfe_misc.py` — sympy, **16 PASS / 0 fail**. `lem:tl5-hfc-cont`: both roots, ordering
  A ≤ Y₋ < 2A < 1/(2B) ≤ Y₊, q(2A) = A(4AB − 1), the smaller root nondecreasing in A and B, the bound
  a𝔜 + b ≤ (𝔜/Y_c)(aY_c + b); `rem:tl5-hfc-what` series Y₋ = A + A²B + 2A³B² + ⋯; `rem:tl5-hfe-what`
  least value and ratio; 2r² = 8/18, 1/81, 𝔤₁ = 5/4, 𝔨_♯(0) = √5.
- `refs.txt` — the 142 distinct cross-references cited in the unit; each resolves to exactly one
  `{#label}` in chapters/*.md.

**Counts.** M 0 · m 0 · n 0.

## Findings

None. `patches.json` is `[]`.

Considered and not reported, as meaning-neutral: the last claims "Y_k ≤ Y_f" (and the like) name a
root that is defined only under the older closing condition, which the sentence already presupposes;
"𝔨_T(υ)² ≥ 𝔨_♯² − 3𝔨_tr²" is stated as ≥ where it is strict for υ < 1, which is harmless.

## Hardest steps checked and found right

1. `lem:tl5-hfr-rec`(b): the bound of the extra terms G after the trace is recovered through the
   1-direction, its collection into 𝔨_T(υ)²X_T + 𝔨_R(υ)²X_R, and the closed form of K_rec^r as the
   infimum over υ (exact algebra; adversarial search found no violation).
2. `lem:tl5-hfd-leaf`: Frobenius reciprocity and Schur to the leaf constant, the grouping at fixed d,
   (2j₁+1)(2j₂+1) ≤ (2κ+1)², and 𝔖_j ≤ 𝔖_0 (numerics at 40 digits), with the optimality remark.
3. `lem:tl5-hfk-fam`: the three kinds of terms, the factor K taken out of the integrals only where the
   weights allow, 𝔞_𝔄^k ≤ K𝔞_𝔄 and C₁^k ≤ KC₁^(Γ,l); `def:tl5-hfk-constants` against the p-index
   definitions term by term.
4. `lem:tl5-hfn-low`: the weights μ^((|B|+4)/2), the ϱ/η₀ coefficients bounded by k₁(2𝔐)^(1/2) using
   (2𝔐)^(1/2) ≥ 4, 𝔨_Γ ≤ √7K_rec, 𝔷₁ + 𝔷₂ ≤ √2K_rec𝔷′, and 𝔐_n ≤ k₁𝔐_p (Cauchy–Schwarz with 𝔐_p in
   index-f form).
5. `lem:tl5-hff-zero`: the second way of counting, by classes of word length |B|+2, |B|+1, |B|,
   |B|−1, the counts 6 and 7, and the h word carrying 𝔶₀^h.
6. `lem:tl5-hfc-cont` and `thm:tl5-hfc`: the threshold argument with the smaller root, the choice of
   𝔜 and the three conditions (i)–(iii); `lem:tl5-hfc-h` uses `lem:tl5-wg-norms`(a) within its
   hypothesis |h| ≤ 1/2.
7. `lem:tl5-hfr-low`: the 16𝔨_♯² and 8𝔨_♯² bounds via the maximum of 3υ + 6/υ on [1/7, 7].
8. `thm:tl5-hfr4`, `thm:tl5-hfr`: the comparisons at υ ≡ 1 reduce each r-constant to the k- or
   n-constant it replaces, so every "≤ replaced" in the last claims holds.

Every line of the unit, 7296–8807, was reached.
