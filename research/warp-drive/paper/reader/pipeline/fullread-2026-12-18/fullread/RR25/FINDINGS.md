# RR25 findings

Unit: RR25 (Ch 29 and Ch 30 of the reader's edition).

Files (P = research/warp-drive/paper/reader/):

| file | md5 | lines read |
|---|---|---|
| P/chapters/38-s19-forward-cone.md | 98731dd841f9f16ad443bba00224aa8c | 1–1813 (the whole file; UNITS.tsv range 1–1814) |
| P/chapters/38a-s25a-base-points.md | cf10b6ae231cd44af94c7582ce366055 | 1–206 (the whole file; UNITS.tsv range 1–207) |

Start: Fri Dec 18 06:37:31 UTC 2026. End: Fri Dec 18 06:52:31 UTC 2026 (date -u; the reading itself ran in an
earlier context of the same session, which the start time records).

Checked by computation:

- checks/grading.py (sympy, exact): the null frame of Step 2 of the strong-trapping proposition (e_2 null,
  g⁻¹(e_0, e_2) = −1, for generic Lorentzian data); g = −2e_0e_2 + T; the whole table J, Φ on the monomials of S²T*;
  that J lowers wt by 2 and E^C_(e_μ)∘J shifts wt by wt(e_μ) − 2; the D_= scalars 0, 0, 0, −2(1 − e_C)γ_C c_2, 0,
  −2γ_C c_2, −4γ_C c_2; ΩT = 0 for skew Ω; the W values 0, 2, 4, 5, 5, 6, 8. All agree with the text.
- checks/constants.py (sympy and exact rationals): (B2) (m₀r⁻² ≥ 256/225, −31/225, c = 31/450, g⁻¹(dt, dr) = 1 − f,
  g⁻¹(dt, dt) = f − 2); the η_♭ inequalities (3K_♭ + 1)η_♭/2 < ϵ_G and ϵ_G/2 + η_♭/2 < ϵ_G under
  η_♭ ≤ ϵ_G/(4K_♭ + 2); the weight translation α_I = β_I − 2, α_+ = β_+ − 5/2 against b_I = α_I + 2,
  b_+ = α_+ + 5/2; the Moser product constant (1 + C_k)^(r−1); the Neumann bounds 2 and 3; the count 11 = 7 + 4.
- By hand (exact arithmetic on paper), every weight and index-set step listed under "Hardest steps" below.

Counts: M 0, m 1, n 3.

## Findings

### RR25-m1 (m) — the forward corollary is stated on the open B_* and applied on its closure

38-s19-forward-cone.md:1152, "[[thm:iii-i-5-3]] holds for every b ∈ B_* in place of b₀." and
38-s19-forward-cone.md:1166, "(b, S, h), with b_j, b ∈ B_*, S_j, S, h_j, h as in the statement".

What is wrong. The corollary is stated, and its continuity clause proved, for b in the open set B_*. It is applied on
the closed ball: 38a-s25a-base-points.md:47–49, "(P1) [[thm:iii-i-5-3]] holds at b, with continuity in (b, S, h)
([[cor:iii-h2-5-1]])" for "b ∈ ℬ̄_*", where ℬ_* is B_* (38a:21–22; the lemma is stated "For b ∈ ℬ̄_*", 38a:47), and [[prop:iii-i2-5-1-b]] (38a:167–169) in the same way; elsewhere in the
paper (Ch on explicit constants, its lines 1248 and 1299) the corollary is quoted "at every b ∈ B̄_*". At a boundary
point of B_* the cited statement does not cover the use.

Evidence that the gap closes. The proof uses b only through b ∈ B̄_1 (thm:iii-h2-4-1, thm:iii-h2-2-1 are stated and
proved on B̄_1, 38:755) and through (B5), which is imposed "for b ∈ B̄_*" (38:758); B̄_* ⊂ B_1 (38:756). So the proof
runs verbatim on B̄_*, and the stated scope only has to be widened to match.

Repair (local, in patches.json): "for every b ∈ B_* in place of b₀" → "for every b ∈ B̄_* in place of b₀", and
"with b_j, b ∈ B_*, S_j" → "with b_j, b ∈ B̄_*, S_j".

### RR25-n1 (n) — the first inequality of the δ_Γ bound fails when γ_+ + ε < 0

38-s19-forward-cone.md:933, "δ_Γ(−ε) ≤ (γ_+ + ε)/(γ_+ − γ_−) ≤ (2Q/ν_min)(Cη/(2β_Γ) + ε),".

What is wrong. By [[eq:i-b-1-4]], δ_Γ(−ε) = min(1, max((γ_+ + ε)/(γ_+ − γ_−), 0)). γ_+ can be negative (f(0) =
sup λ_max(p_1^Γ) ≤ Cη may be < 0), and then for small ε the middle term is negative while δ_Γ(−ε) = 0, so the first
"≤" is false. The outer bound still holds (δ_Γ = 0 there), and the corollary is unaffected.

Repair (patches.json): "(γ_+ + ε)/(γ_+ − γ_−)" → "max(γ_+ + ε, 0)/(γ_+ − γ_−)" in that display; both inequalities then
hold, since 0 ≤ max(γ_+ + ε, 0) ≤ Cη/(2β_Γ) + ε and γ_+ − γ_− ≥ ν_min/(2Q).

### RR25-n2 (n) — the range of ε′ in the moment lemma does not exclude an integer ε′

38-s19-forward-cone.md:1548, "γ := β_ι − β_I − ε′ with 0 < ε′ < min(ε, 1 − β_K) if it is (then it is at least 1); so
γ ∉ ℕ".

What is wrong. β_K ∈ (−1, 1) allows 1 − β_K ∈ (1, 2); with ε > 1 the stated range allows ε′ = 1, and then γ =
β_ι − β_I − 1 is an integer (0 when β_ι − β_I = 1), contrary to "so γ ∉ ℕ". The lemma is for every ε > 0 and only small
ε matters, so nothing downstream changes.

Repair (patches.json): "min(ε, 1 − β_K)" → "min(ε, 1, 1 − β_K)". Then ε′ ∈ (0, 1) gives γ ∉ ℕ, γ ≥ β_ι − β_I − ε and,
as β_ι − β_I ≥ 1, γ > β_ι − β_I − 1 + β_K ≥ β_K.

### RR25-n3 (n) — "F(v)" is not the notation of the proof cited

38a-s25a-base-points.md:203, "The holomorphy of F(v), with at most a pole at 0, is [[sec:iii-h1-5]] at b".

What is wrong. The proof of [[prop:iii-i2-5-1]] writes the Fourier transform ℱ and applies the holomorphy to ℱv with
v := ∂_(t_*)u_sing (38:1766–1769); F is not defined, and v is local to that proof.

Repair (patches.json, reflowing two lines): "F(v)" → "ℱ(∂_(t_*)u_sing)".

## Hardest steps checked and found right

- The grading of the strong-trapping proposition (Steps 2–4): the frame, J and Φ on every monomial, the weight
  bookkeeping W = 2wt + s and the sign c_2 < 0 (by computation, checks/grading.py); the η^j scaling of Step 4.
- The δ_Γ corollary: γ_+ ≤ Cη/(2β_Γ), the Lipschitz bound γ_+ − γ_− ≥ ν_min/(2Q) (apart from RR25-n1).
- The ℐ⁺ frame change and slot orders of the null-infinity lemmas (det 2 + O(ρ²); the orders 1 + 4γ, 3, 2 + 4γ, 5,
  4, 3 against ‖x_I²ρ_+²h‖), the vector-field identities and the remainder in ρ²Diff²_b via the orders
  g_b^00 ∈ ρ², Q_b ∈ ρ³, R_b ∈ ρ⁴.
- The weights of the forward theorem against [[cor:ii-f1-1-2]] and the condition α_+ + 2 = β_+ − ½ ∈ (0, 1).
- The product inequalities of the perturbation proposition against [[lem:iii-c-2-1]], including the case analysis of
  m_+.
- The inverse-metric lemma (the expansion of VĜ, the bounds 2 and 3) and the Moser product lemma (by computation).
- The eigenvalue and coupling bookkeeping of the expansion at ℐ⁺: z_1 − 3/2 − 2γ = −(1 + e)γ,
  (X_+ − X_I)ρ^(z_1)u = ρ^(z_1)(X_+ − z_1)u, and the citations of [[lem:iii-c-3-2]] (a) and (c).
- The moment lemma (choice of γ, weights of F′, F_1, F_2) and the almost linear iteration of [[prop:iii-i2-5-1]]:
  γ_+ − α̃_K ∈ (0, 1), γ_+ < α̃_K + 1 − ε, the hypotheses of the first and second integrations, the zf-weight α̃_K − 1
  in [[eq:iii-i2-5-7]], and the uses of [[prop:ii-g1-3-3]], [[prop:ii-g1-3-5]], [[cor:ii-g1-4-2]] and
  [[cor:ii-g1-4-5]] with their stated weight conditions.
- (B2): the constants 31/225 and 31/450 and the time-orientation argument; the η_♭ chain of the forward theorem near
  b₀ (by computation).
- Ch 30: the ball lemma (mean value theorem, Neumann series, injectivity, the non-increase of C_B on shrinking), the
  rotation state at b (S_V = 0 by parity under x ↦ −x), and the transfer list (P1)–(P6) against the statements cited.
