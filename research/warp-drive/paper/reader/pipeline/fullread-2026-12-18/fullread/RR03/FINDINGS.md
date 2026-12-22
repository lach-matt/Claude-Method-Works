# RR03 — referee findings, Chapter 10 (the Bondi chart and the mass law)

Unit: RR03, Ch 10, chapters/10-bondi.md lines 1–840 (the file has 839 lines; text ends at 838).
Started: Fri Dec 18 06:03:27 UTC 2026. Ended: Fri Dec 18 06:31 UTC 2026 (second session; this unit was begun by an
earlier referee on 2026-12-13 and stopped before finishing; its scripts c1, c2 were read and re-run here, its c3 was
not run and has been moved out of checks/ to prior-unrun/).
Repository HEAD at reading: c30274f11b66a64d31b47e12ee15abf3e5c37491. Brief: BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.

## Files read (md5 at start; line numbers refer to these versions)

| file | md5 | lines read |
|---|---|---|
| P/chapters/10-bondi.md | 30eeac06680f659e5f9073a71ebaacf2 | 1–839 in full, in order |
| P/STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | 1–77 |
| P/chapters/02-setting.md | 4329a7b16263b6ee023f64bba4456002 | 90–110, 165–200, 280–300, 418–545 (cited statements only) |
| P/chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 | 85–105, 175–275 |
| P/chapters/09-past-construction.md | bace2395ab6545174b91995757a508ca | 18–120, 170–200, 229–330, 404–470, 551–600, 675–760 |
| P/chapters/08-horizon-mass.md | 9699c1e5e14efa85b371c64f30630474 | ~20–35 (eq:waves-hopf) |
| P/chapters/98-references.md | 41ba2c4769ed902240c1cd372849abb1 | 98, 191–192 (TTS09 entry) |
| P/PAPER.md | c20dcebef59a146fb1bcb7bf357dbc70 | grep only |

Cited literature: Tanabe, Tanahashi, Shiromizu, arXiv:0909.0426v2 (TTS09), full text read by identifier.
Not read, as the brief requires: P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md, P/pipeline/, any earlier reading.

## What was checked by computation, and with what

All with sympy 1.14.0 under Python 3.13.18, exact (symbolic or exact rationals); scripts in checks/, each runnable
as is (`python3 <script>`), output beside it.

- c1_bondi_exact.py → c1.out (EXIT 0): the stated inverse of [[eq:bondi-form]]; every symbol of eq:bondi-gamma-r;
  det g = −e^(4β) r⁶ cos²ϑ sin²ϑ; eq:bondi-ric-rr and eq:bondi-ric-rth as exact identities for general β, W, U, P1, P2.
- c2_bondi_beta0_linU.py → c2.out (EXIT 0): eq:bondi-gamma-0 (all symbols, none missing or extra) and eq:bondi-ric-0
  (R_vr, R_vv with Δ_P, all six R_AB) exactly at β = U = 0; det γ_P; the Vaidya check R_vr = 0, R_vv = 3μ'/(2r³);
  eq:bondi-gamma-u and eq:bondi-ric-u (the parts linear in U) exactly.
- c4_hierarchy_series.py → c4.out (EXIT 0): an independent check of [[prop:hierarchy-scri]] with the full nonlinear
  Ricci tensor of the Bondi form, in exact truncated Laurent-series arithmetic in ς = r^(−1/2) with tracked precision
  (no silent truncation), every coefficient general from ς¹ (β, U, W − 1) and ς³ (P1, P2). Confirms (0) β_1 = β_2 =
  u_1 = u_2 = 0; (i) β_3 = … = β_5 = 0, β_6 = −¼(p² + pq + q²); (ii) u_3 = u_4 = 0 and u_5, u_6 exactly as stated, and
  the displayed ς⁵, ς⁶ coefficients of R_(rϑ) (lines 695–696); (iii) w_1 = w_2 = 0, w_3 + (2/3) div u_5 = 0; (iv) R_AB
  at ς¹ vanishes and at ς² equals (−∂_v(a1 + a2), cos²ϑ ∂_v a1, sin²ϑ ∂_v a2), off-diagonal zero; (v) R_vv at ς⁵ is an
  identity after (iii), the displayed R_vv (lines 729–730) is exact at ς⁵ and ς⁶, and its ς⁶ coefficient is
  [[eq:bondi-law-div]] with M = −w_4.
- c5_remarks.py → c5.out (EXIT 0): [[rem:bondi-after-shell]] (the decomposition of cos⁴ϑ D_c² + sin⁴ϑ D_s², the
  identity for O_1, the D_c D_s identity) and [[rem:bondi-solver]] (p is C³ at both ends, the fourth-derivative jump
  8π⁴/27, ∫ p'² = 5π²/24, ∫_0^π sin⁶ cos² = 5π/16 − 35π/128, (2/9) ∫ p'² = 5π²/108, the 0.05 % claim). It also
  prints the digits behind RR03-n2.

By hand (not by program): every other step of the chapter, listed under "Hardest steps" below.

## Counts by grade

M: 0. m: 1. n: 2.

## Findings

### RR03-m1 (m) — the expansion of W in [[prop:bondi-chart]] does not follow from the stated remainders of ρ

Where: 10-bondi.md:354–355 ([[eq:bondi-shifts]]), 365–367 (statement), 451–452 (proof (ii)), 487 (proof (iii)),
495–496 (proof (iv)); used at 518 ([[rem:bondi-j8]]), 758 (proof of [[thm:bondi-law]], "with J = 8") and in the
statement of [[thm:bondi-law]], 03-theorems.md:226.

Quoted: line 354–355 "ν = Σ_{k=4}^{J−2} ς^k ν_k + E_((J−1)/2), / ρ = Σ_{k=4}^{J−2} ς^k ρ_k + E_((J−1)/2)";
line 365–367 "The functions β, W, U, P1, P2 have expansions in ς_B := r_B^(−1/2) … to order ς_B^(J−2), with remainders
o(ς_B^(J−2))"; line 495 "The expansion to order ς_B^(J−2) with remainders o(ς_B^(J−2)) follows".

What is wrong. W = e^(2β) g^{r_B r_B} with g^{r_B r_B} = g_λ⁻¹(dr_B, dr_B) and dr_B = (∂_r r_B) dr + r ∂_v ρ dv +
r ∂_ϑ ρ dϑ. The cross term 2 (∂_r r_B)(r ∂_v ρ) g_λ^{rv}, with g_λ^{rv} = 1 + E_2, enters W at full strength. With the
stated remainder E_((J−1)/2) = O(ς^(J−1)) of ρ, r ∂_v ρ is known only to order ς^(J−4) with remainder O(ς^(J−3)) (the
factor r = ς^(−2) costs two orders; ∂_v keeps the class). So the proof as written gives W only to order ς_B^(J−4); at
J = 8, W − 1 to ς_B⁴ with remainder O(ς_B⁵), not to ς_B⁶ as the proposition, [[rem:bondi-j8]], the hypothesis of
[[prop:hierarchy-scri]] and the statement of [[thm:bondi-law]] ("W − 1 expanded … to order r_B^(−3)") assert. β, U, P1,
P2 are not affected: in β the dv-part of dr_B meets g_λ⁻¹(dv_B, dv) = O(ς⁴), in U it meets g_λ⁻¹(dv, dϑ_B) = O(ς⁶), and
P1, P2 do not involve ∂_v ρ.

Why it is m and not M. The statement is true, and the gap closes in two sentences: the remainders of ν and ρ are in
fact E_((J+1)/2), two orders better than stated. (a) ν: the forcing of 2ℓν in proof (ii) is −2ε(dϑ) − 2g_λ⁻¹(dů, dϑ)
− …, with ε(dϑ) = −r⁻¹ u(e_ϑ, ℓ) + (terms quadratic in u) and g_λ⁻¹(dů, dϑ) = r^(−2) ∂_ϑ ů + E_4; since u is expanded
to ς^J with remainder E_((J+1)/2) ([[eq:bondi-expansion]]) and ů to ς^(J−2) with remainder E_((J−1)/2), both terms
are known to ς^(J+2) with remainder E_((J+3)/2), and integrating ℓ from r = ∞ gives ν to ς^J with remainder
E_((J+1)/2). (b) ρ: the areal condition is algebraic in ρ; det q involves g_λ at the point (u, to ς^J), ∂_ϑ ν and
cos²ϑ = cos²ϑ_B(…ν…) (to ς^J by (a)), and ů only through the ∂_v-component of X (multiplied by g_(vϑ)/r² = O(ς⁶) or by
∂_ϑ ů g_vv/r² = O(ς⁶)), through ∂_ϑ ů ∂_v ν (multiplied by O(ς⁴)) and through the argument shifts of the ς³
coefficients (multiplied by O(ς³)); so ρ is known to ς^J with remainder E_((J+1)/2), r ∂_v ρ to ς^(J−2) with remainder
O(ς^(J−1)), and W to ς_B^(J−2). Independently, nothing downstream is lost even without the repair: the proof of
[[prop:hierarchy-scri]] uses W only through w_1, …, w_4 with a remainder O(ς⁵) that gains under ∂_r (checked in its
steps (iii)–(v) and in c4, where the R_vv coefficient at ς⁶ involves w_4 only). But the stated order of W in
[[prop:bondi-chart]] and [[thm:bondi-law]] is not proved as written.

Evidence: the order count above (r ∂_v of an E_((J−1)/2) function is E_((J−3)/2); no other term of g^{r_B r_B} can
cancel it, since B := r ∂_v ρ appears linearly through 2AB g^{rv} with A = 1 + O(ς⁴), and otherwise only as B² g^{vv}
and 2BC g^{vϑ}, both of higher order). With J = 8 the ς_B⁵ and ς_B⁶ coefficients of W need ∂_v ρ_7 and ∂_v ρ_8, which
[[eq:bondi-shifts]] does not provide.

Repair (local; patches.json, five entries with id RR03-m1). Old → new:

1. line 354: "ν = Σ_{k=4}^{J−2} ς^k ν_k + E_((J−1)/2)," → "ν = Σ_{k=4}^{J} ς^k ν_k + E_((J+1)/2),"
2. line 355: "ρ = Σ_{k=4}^{J−2} ς^k ρ_k + E_((J−1)/2)," → "ρ = Σ_{k=4}^{J} ς^k ρ_k + E_((J+1)/2)," (tag realigned)
3. lines 451–452, after "g_λ⁻¹(dů, dϑ) = r^(−2) ∂_ϑ ů + E_4 is in E_3.": insert "Both are expanded to order ς^(J+2)
   with remainders in E_((J+3)/2), since u is expanded to order ς^J and ů to order ς^(J−2)." and replace "So ν
   expands as in [[eq:bondi-shifts]], the ς^(k+2) coefficient" by "So ν expands as in [[eq:bondi-shifts]], to order
   ς^J with remainder E_((J+1)/2), the ς^(k+2) coefficient" (lines reflowed).
4. line 487: "The remainder of ρ is algebraic in those of (i)–(ii) and of u." → "The remainder of ρ is algebraic in
   those of ν and u, which are in E_((J+1)/2), and in that of ů multiplied by O(ς³); so ρ expands to order ς^J with
   remainder E_((J+1)/2)."
5. line 495–496: "… o(ς_B^(J−2)) follows, and the r_B-gains" → "… o(ς_B^(J−2)) follows; for W it uses the expansion of
   ρ to order ς^J, since g^{r_B r_B} contains the dv-part r ∂_v ρ of dr_B paired with g_λ^{rv} = 1 + E_2. The
   r_B-gains".

The statement (lines 365–367), [[rem:bondi-j8]], line 758 and 03-theorems.md:226 then stand unchanged. (An
alternative repair, if the author prefers not to touch eq:bondi-shifts: take J = 10 at lines 518 and 758, which gives W
to ς_B⁶ from the stated remainders, and state W's order as ς_B^(J−4) at line 367.) Confidence: high.

### RR03-n1 (n) — the case m = 1 is stated one half-order short of what the lemma gives

Where: 10-bondi.md:303. Quoted: "The case m = 1 needs no hypothesis: ℓu_4 is in E_3, hence".

What is wrong. At q = 3, [[lem:bondi-half-order]] with m = 1 (whose (H_1) is the j = 0 condition, given) yields ℓu_4 in
E_(q−1/2+1) = E_(7/2), which is also what the paragraph's own conclusion "ℓ^m u_4 in E_(5/2+m)" says at m = 1, and what
the induction needs at m = 2 (j = 1). E_3 is true but inconsistent with the paragraph's conclusion and can make the
reader look for where E_(7/2) at j = 1 comes from. The use made of the sentence (ℓ(g_λ − g0) in E_(5/2)) needs only E_3,
so no conclusion changes.

Repair: "ℓu_4 is in E_3, hence" → "ℓu_4 is in E_(7/2), hence" (patches.json, RR03-n1). Confidence: high.

### RR03-n2 (n) — 5π²/108 printed with an ellipsis after a rounded digit

Where: 10-bondi.md:826 and 831. Quoted: "5π²/108 = 0.45693…, since" and "against 5π²/108 = 0.45693…, within".

What is wrong. 5π²/108 = 0.456926129…; "0.45693…" reads as truncated digits, which would be 0.45692…. The comparison
("within 0.05 % at λ = 0.0125": 0.4568 is 0.028 % off, 0.4569 is 0.006 % off) is unaffected. Evidence: c5.out.

Repair: "0.45693…" → "0.456926…" at both sites (patches.json, two entries RR03-n2). Confidence: high.

## Hardest steps checked and found right

- [[prop:hierarchy-scri]] (0)–(v), every coefficient, with the full nonlinear Ricci tensor (c4), including β_6, u_5,
  u_6, w_3 = −(2/3) div u_5, the traceless R_AB at ς², and the law at ς⁶; and the text's own weight bookkeeping via
  [[lem:bondi-orders]] (structure coefficients, weights, the frozen-metric computation in (c) giving
  R_σσ = −Σ (dQ_i/dσ)², with Σ Q_i = 0).
- The exact Christoffel and Ricci identities eq:bondi-gamma-r, eq:bondi-ric-rr, eq:bondi-ric-rth, eq:bondi-gamma-0,
  eq:bondi-ric-0, eq:bondi-gamma-u, eq:bondi-ric-u (c1, c2).
- [[lem:bondi-equation-u]] and [[lem:every-order-fixed]]: the decomposition of S(u), the classes of F_1, the two-scale
  chain rule, the Gronwall integral 2C(1 + λ) from t = λ^(−2), ⌊(|γ| + 2)/2⌋ ≤ max(4, |γ| − 3), the derivative count
  k − 5 matching the convergence of the past construction.
- [[lem:bondi-half-order]]: Y_q's factor 2/(2q − 5) from [[lem:decay-calculus]] (c); energy from τ1 → −∞ with
  t^(2−q)/(q − 2); the transport along L₊ = 2∂_v + (1 − μ/r²)ℓ derived from the wave operator in (v, r); the commutators
  [∂_v, L₊] = −(μ'/r²)ℓ, [ℓ, L₊] = (2μ/r³)ℓ.
- [[prop:bondi-hierarchy]]: q = (J + 3)/2 at stage J, the leading forcing at J = 3, the ℓ-gain induction.
- [[prop:bondi-chart]]: the Volterra system for the generators, monotonicity of v + h_P, the Jacobi-field nullness
  argument, the eikonal coefficients ů_2 = −C_4/2, ů_3 = −C_5/3, ů_4 = −C_6/4 + C_4 ∂_v C_4/8, ν_4 = −E_4/2 − ∂_ϑ C_4/4,
  det q and ρ_4 = (F_4 + G_4 + H_4)/6 − (1/3) div ν_4, e^(2P_i) and e^(−2β) to the orders shown, W − 1 = O(ς²), U = O(ς⁴);
  [[rem:bondi-j8]] (β_2 = β_3 = 0 forcing C_4 = C_5 = 0).
- The proof of [[thm:bondi-law]]: the null normals, θ⁺ = 3W/(2r) + div U, θ⁻ = −3/r, the Hawking-mass expansion with
  w_3 + (2/3) div u_5 = 0 killing the r_B term, and the flux integral via [[lem:flux-density]] (a)–(c).
- [[rem:bondi-tts]] against the text of TTS09: every quotation, equation number and page; the dictionary C1 = −2(P1 + P2),
  C2 = 2P1, C3 = 2P2, B = 2β, V/r² = W, U^θ = −U under u = −v, θ = π/2 − ϑ; B1 = −½(p² + pq + q²) = 2β_6, V1 = w_3, and
  (28) becoming −(4/3)(…).
- [[rem:bondi-after-shell]] and [[rem:bondi-solver]] (c5).

Lines not reached: none.
