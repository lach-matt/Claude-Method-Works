import sys
src='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC2.md'
dst='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/rappc3/P-APPC2.fixed.md'
t=open(src,encoding='utf-8').read()
R=[]
R.append(("""The boxes are formed from the use intervals. For the ξ-interval [a, b] := [c_(i−1) − d, c_i + d] of the use intervals
U_ij, let m be (a + b)/2 rounded to the nearest multiple of 1/1000, and h the least multiple of 1/1000 with
(9/10)h ≥ max(b − m, m − a); in v let m and h be formed in the same way from [c′_(j−1) − d′, c′_j + d′] with 1/10000,
a tie going to the even multiple. The box is [m − h, m + h], except that the box of each first element in ξ starts at
ξ₀ rounded down to 1/1000, and that of each first element in v at 1/2, the other end being kept. So every other end
lies outward of the end of the use interval by at least one ninth of the use interval's half-width.
""","""The boxes are formed from the use intervals. For the ξ-interval [y₁, y₂] := [c_(i−1) − d, c_i + d] of the use intervals
U_ij, let m be (y₁ + y₂)/2 rounded to the nearest multiple of 1/1000, a tie going to the even multiple, and h the least
multiple of 1/1000 with (9/10)h ≥ max(y₂ − m, m − y₁); in v let m and h be formed in the same way from
[c′_(j−1) − d′, c′_j + d′] with 1/10000. The box is [m − h, m + h], except that the box of each first element in ξ starts
at ξ₀ rounded down to 1/1000, and that of each first element in v at 1/2, the other end being kept. So each remaining
end lies outward of the end of the use interval by at least one ninth of the use interval's half-width.
"""))
R.append(("""The targets are those of the closing conditions of [[thm:tl5-hfpsi4]] at level four with the constants evaluated for the
three cases; for the case (2, D_A) they are 10^(−20.46) and 10^(−20.57). For each element [[sec:appc-spot]] also gives
the parameters of its certificate: the box 𝔅, ρ, N, the coverings of [[lem:appc-analytic]] (i) and (ii), the numbers
r_s, q_R and M, and the numbers B^(ab)_(ij,α).
""","""The targets are those of the closing conditions of [[thm:tl5-hfpsi4]] at level four with the constants evaluated for the
three cases [[pending:computational-appc-targets]]; for the case (2, D_A) they are ϱ_t = 10^(−20.46) and f = 10^(−20.57).
For each element [[sec:appc-spot]] also gives the parameters of its certificate: the box 𝔅, ρ, N, the coverings of
[[lem:appc-analytic]] (i) and (ii), the numbers r_s, q_R and M, and the numbers B^(ab)_(ij,α).
"""))
R.append(("""- [[pending:computational-appc-parameters]]: the parameters of [[sec:appc-parameters]] are provisional. For (1, D_A) the
  quantum is now p = 52 (B-SOLV §12): at p = 52 the certified overlap on the interior ξ-strip is Λ₃ = 1.16 × 10⁻²⁵, and
  element (2,2), the same in both layouts, has the certified order-3 bound B₃ = 1.13 × 10⁻²³ (its own part and the
  overlaps on that strip and the corner) against ϱ_t = 1.5 × 10⁻²², G0v's slightly stricter target (now
  10^(−21.67) = 2.1 × 10⁻²²); its weighted bounds lie about eight decades below f, which does not bind. These overlaps
  were certified in the draft's layout A, whose first boxes reached u < −10 and v < 1/2; there the side-quadrant parts
  of the boxes carried the solution's continuation, whose growth floored the overlap on the v-strip next to (2,1) at
  1.65 × 10⁻¹⁹ for every p ≥ 46 (B-SOLV §7.1, §12). Layout B, which def:appc-layouts states, removes that x-content: at
  the column-17 checkpoint the top x-coefficients of element (1,1) at ξ ≈ −8.0 fall by eight decades at the top degree,
  to the level of element (1,2) (B-SOLV §12). The certificate of the (2,1)/(2,2) strip in layout B is pending on the
  reference run now finishing (B-SOLV §12). The cases (2, D*) and (1, D*) stay provisional: B-SOLV expects p ≈ 55–56 and
  58–59, layout B in both, to be fixed on short pilots with the corrected reference solver (its N₁ data converged to the
""","""- [[pending:computational-appc-parameters]]: the parameters of [[sec:appc-parameters]] are provisional. For (1, D_A) the
  quantum is now p = 52 (B-SOLV §12), sized on the reference solution's tables ((p_ξ, p_v) = (28, 30), M = 124), not on
  the rule's output: on those tables at p = 52 the certified overlap on the interior ξ-strip is Λ₃ = 1.16 × 10⁻²⁵, and
  element (2,2), the same in both layouts, has the certified order-3 bound B₃ = 1.13 × 10⁻²³ (its own part and the
  overlaps on that strip and the corner) against ϱ_t = 1.5 × 10⁻²², G0v's slightly stricter target (now
  10^(−21.67) = 2.1 × 10⁻²²); its weighted bounds, formed at μ = 3 × 10⁻⁶, lie 8.7 decades below G0v's f, and about
  eight below the present f at G0w's μ = 10⁻⁵ (deduced), so f, though the smaller target, does not bind. These overlaps
  were certified in the draft's layout A, whose first boxes reached u < −10 and v < 1/2; there the side-quadrant parts
  of the boxes carried the solution's continuation, to whose growth B-SOLV (§7.1, §12) attributes the floor of the
  overlap on the v-strip next to (2,1), 1.65 × 10⁻¹⁹ for every p ≥ 46. Layout B, which [[def:appc-layouts]] states,
  removes that x-content: at the column-17 checkpoint the top x-coefficients of element (1,1) at ξ ≈ −8.0 fall by eight
  decades at the top degree, to the level of element (1,2) (B-SOLV §12). Each strip and the corner of (2,2) border a
  first element, whose box layout B changes, so all its overlaps are certified again in layout B; that of the
  (2,1)/(2,2) strip is pending on the reference run now finishing (B-SOLV §12). The cases (2, D*), (1, D*) and (2, D_A)
  stay provisional: B-SOLV expects, against G0v's targets, p ≈ 55–56 for (2, D*) and 58–59 for (1, D*), layout B in
  both, to be fixed on short pilots with the corrected reference solver (its N₁ data converged to the
"""))
R.append(("""- The targets (computational-appc-targets, resolved): those of [[sec:appc-outcomes]] are the level-four rule targets of
  [[thm:tl5-hfpsi4]] (chapter 87, sec:tl5-hfpsi, Section 57.36), each the bound divided by ten, as G0w §2 evaluates
  them at the optimum μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵ for (1, D_A), (2, D*), (1, D*) and (2, D_A). f is the
  stricter in all four cases, by 0.08, 0.29, 0.42 and 0.11 decades. Later sharpenings cannot invalidate them: each
  later theorem of the chapter contains the earlier ones, its hypotheses following from theirs, so its targets are no
  stricter and a residual within these meets its closing conditions too. For [[thm:tl5-hfpsi4]] against
  [[thm:tl5-hfj4]] the theorem states it: each constant with index ψ is at most the one with index j it replaces, and
  the hypotheses of [[thm:tl5-hfj4]] imply its own. Nothing on the targets is open; as for every earlier set, the
  evaluation takes each constant as its supremum over the grid points of the evaluation (G0w §6).
""","""- [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of
  [[thm:tl5-hfpsi4]] (chapter 87, sec:tl5-hfpsi, Section 57.36), each the bound divided by ten, as G0w §2 evaluates
  them at the optimum μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵ for (1, D_A), (2, D*), (1, D*) and (2, D_A). f is the
  smaller in all four cases, by 0.08, 0.29, 0.42 and 0.11 decades. Later sharpenings cannot invalidate them: each
  later level-four theorem of the chapter contains the earlier ones, its hypotheses following from theirs, so its
  targets are no stricter and a residual within these meets its closing conditions too. For [[thm:tl5-hfpsi4]] against
  [[thm:tl5-hfj4]] the theorem states it: each constant with index ψ is at most the one with index j it replaces, and
  the hypotheses of [[thm:tl5-hfj4]] imply its own. Which theorem and which figures are settled. What stays open is
  the standing of the evaluation: as for every earlier set, it takes each constant as the program's supremum over its
  grid points (G0w §6), not as a bound over the whole domain, and this note is not appendix text; the coordinator
  decides whether that suffices for the targets of a certificate or the constants are bounded first.
"""))
for o,n in R:
    assert t.count(o)==1,o[:60]
    t=t.replace(o,n)
open(dst,'w',encoding='utf-8').write(t)
print('ok')
