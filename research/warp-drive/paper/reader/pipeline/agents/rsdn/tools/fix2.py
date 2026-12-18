import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
R = []
def rep(old, new, n=1):
    R.append((old, new, n))

rep("| **new** | R > 0 (and the fields defined) on the collar", "| existence **met** (compactness, from P-CONT's Step 1); a **value new** | R > 0 (and the fields defined) on the collar")
rep("and no box starts below v = 1/2 (C:67).", "and no box starts below v = 1/2 (C:67); so for ρ up to about 2 × 10⁻⁴ the u-collar at v ≥ 1/2 may already lie in certified boxes (to be checked).")
rep("""Whether χ_i ψ_j are defined below v = 1/2 is to be checked against `def:appc-layouts` (C:47). P-CONT's Step 1 (`proofs/P-CONT.md` lines 106–125) proves R > 0 on D̄ ∪ N⁺, which gives 𝒪̂ ⊃ D̄ ∪ N⁺; the collar needs the same argument carried a distance ρ beyond u = −10 and below v = 1/2 |""",
"""The weights are defined there: Φ is defined on ℝ (`def:appc-pou`, C:71–79), and with c′₁ = 2 and d′ = 3/80 (C:47), ψ₁ = 1 and ψ₂ = 0 for v < 2 − 3/80, and χ₁ = 1 for ξ < c₁ − d; so in the corner below v = 1/2 and left of u = −10, R = R_s + (v − 1/2)⁴ G^R_11, a polynomial certified only on its own box. P-CONT's Step 1 (`proofs/P-CONT.md` lines 106–125) proves that 𝒪 = {u < −1 : R > 0 for every x} is open and contains D̄ ∪ N⁺; as [−10, u_m] × [1/2, v_m] is a compact subset of it, a ρ ∈ (0, 1] with the collar in 𝒪̂ = 𝒪 × S³ exists. What is new is a value, which must exceed η₀ and fixes the tube of `def:tl5-dn-constants` |""")
rep("87:3338–3341", "87:3336–3338", 2)
rep("87:12000–12005", "87:12000–12007", 1)
rep("- 87:12091–12093:", "- 87:12092–12093:")
rep("- 87:5157–5158 (and 87:4750–4752):", "- 87:5157–5158 (and 87:4749–4751):")
rep("""- 87:3433–3434: the collar of width ρ outside B. Neither the theorem nor Appendix C says where it comes from; Appendix
  C's boxes start at the region's edge (C:67).""", """- 87:3433–3434: the collar of width ρ outside B. Its existence follows from P-CONT's Step 1 by compactness (D6), but no
  value is given anywhere, and Appendix C's boxes start at the region's edge (C:67).""")
rep("""- `proofs/P-APPC2.md` does not mention `thm:tl5-dn`, the double-null form, ε_𝔰 or ρ (a search for "tl5-dn" and
  "double-null" finds nothing).""", """- `proofs/P-APPC2.md` does not mention `thm:tl5-dn`, ε_𝔰 or the collar: "tl5-dn" does not occur, and "double-null" occurs
  only at C:125 and C:137, for ĝ's own double-null form (ρ occurs, in other senses).""")
rep("at ĝ's own jets (ε_* → 0);", "at ĝ's own jets (ε_* → 0 in the maxima over 𝒥_k, while the inequality ε ≤ ε_* was not imposed, ε_* being taken as 1; both favour closing);")
rep("""Every evaluated constant is a value at points inside the set over which the definition takes its maximum (or minimum,
for b_min), so the true constants are at least as unfavourable, and the η's are monotone in each of them. So, apart from
the difference between G0's interpolant and the production ĝ and the trapezoid rule along the generators, the true
requirement can only be stricter than the 𝔰_req below. (The grids are consistent: a coarser grid, 12 × 9 × 7 with ρ =
0.05, gave the same requirement for the seed on D_A to within a factor of 1.1 at the best λ.)""",
"""L, Λ₀, Λ₁, M₁, Ĵ, Ĵ⁻ and b_min are values at points inside the set over which the definition takes its maximum (or
minimum, for b_min), so the true constants are at least as unfavourable. L₂, Λ₀′ and Λ₂ are not: `dnconst.py` (lines 311,
313 and 315) takes sums of the absolute entries of the bilinear maps D_Y²F̂, D²𝔑 and ∂_(j²)𝔊, which bound their norms at
the point from above, by at most a factor of 4 for L₂ and 6 for Λ₀′ (the norm is at least the largest column sum). Only
L₂ matters (η₁ is linear in it; the Λ₀′ and Λ₂ terms carry ε without e^(LT)), so the figures below may be too strict by
up to about 0.6 decade. The η's are monotone in each constant. So, apart from that, from the difference between G0's
interpolant and the production ĝ and from the trapezoid rule along the generators, the true requirement can only be
stricter than the 𝔰_req below. (The grids are consistent at the best λ: a coarser grid, 12 × 9 × 7 with ρ = 0.05, gave
the same requirement for the seed on D_A to within a factor of 1.1 there, −11.18 against −11.15; at λ = 1 the two differ
by a factor of about 17, −16.85 against −15.61, through L on the larger tube.)""")
rep("""maximum over the tube at time t; its proof is unchanged.""", """maximum over the tube at time t; its proof changes in two lines (ψ := ∫ Lφ and the factor e^(−∫L) in place of
  ψ := ∫ φ and e^(−L(t−a))).""")
rep("still about 7, 11 and 15 decades short.", "still about 7, 11 and 15 decades short (the last against (2, D*)'s budget).")
rep("for the seed it predicts ∫L ≈ 2.6 on D_A and 4.8 on D*, against 3.1 and 5.4 measured.",
    "for the seed it predicts ∫L ≈ 2.6 on D_A and 4.8 on D* along the generator at v = v_m, and 3.11 and 4.92 at the worst\n  generator (v = 1/2 and v ≈ 2.03), against 3.1 and 5.4 measured.")
rep("""removes ε_𝔰 ≈ 2.7 × 10⁴ from the chain and lowers the R²-sized entries of L₂ and Λ₁. **Not measured.** Its gain
  is at most about 4.4 decades from ε_𝔰 plus what it saves in Λ₁T and L₂T (estimated).""",
"""removes ε_𝔰 ≈ 2.7 × 10⁴ from the chain and lowers the R²-sized entries of L₂ and Λ₁. The length weight changes L as
  well: with q̃ = ℓq, ℓ = R e^(−(P+Q)), the (q, q) entry gains (ln ℓ)′, so ∂_u ln Ω̂² − 2∂_uR/R becomes about
  ∂_u ln Ω̂² − ∂_uR/R along the ingoing generators. **Not measured.** Its gain is about 4.4 decades from ε_𝔰, plus what
  it saves in Λ₁T, L₂T and ∫L^in (estimated).""")
rep("""If it removed all of ∫L^in but the residual of about 0.7 seen on D_A, it would gain
  about 2.3, 5.2 and 6.6 decades for (1, D_A), (2, D*) and (1, D*) (each unit of ∫L counts twice, through η₀ and η₁).
  With the full 4.4 decades of the frame form as well, about 0.7, 1.7 and 3.8 decades would remain, less what the frame
  form saves in Λ₁T and L₂T, perhaps half a decade: so from about nothing to one decade for (1, D_A) and from one to
  four for D* (estimated, an upper bound on the gain). Whether the gap closes is **undecided**; T0 (§3.1) decides it.""",
"""If it removed all of ∫L^in but a residual of about 0.7 (G0's 3.27 on D_A against the
  seed's 2.6 at v = v_m), it would gain about 2.3, 5.2 and 6.6 decades for (1, D_A), (2, D*) and (1, D*) (each unit of ∫L
  counts twice, through η₀ and η₁). With the full 4.4 decades of the frame form as well, about 0.7, 1.7 and 3.8 decades
  would remain, less what the frame form saves in Λ₁T and L₂T, perhaps half a decade. That is a rough estimate, not a
  bound, and it may err either way: the gains of the length weight and of w overlap, and the coupling entries limit w;
  but the residual may be smaller than 0.7, since ∫L(t) dt takes the maximum over the generators and the seed's
  prediction at the worst generator is 3.11 on D_A, equal to the exact seed's measured 3.1, and 4.92 on D* against 5.4
  (R-S-DN, from the closed form of `lem:tl5-seed`). Whether the gap closes is **undecided**; T0 (§3.1) decides it,
  measuring the changes together.""")

for o, n, k in R:
    c = t.count(o)
    if c != k:
        sys.exit('COUNT %d != %d for: %r' % (c, k, o[:90]))
    t = t.replace(o, n)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(R))
