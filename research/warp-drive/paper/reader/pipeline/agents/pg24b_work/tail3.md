## 9. Crosswalk

New rows for crosswalk/33-s14-constraint-damping.tsv, in its four tab-separated columns, the source pinned as
"paper/reader/proofs/P-G24b.md@PENDING:N", N the line of this file that carries the label. Each row goes after the row of
the label named before it, which keeps the file in chapter order.

| new label | goes after the row of |
|---|---|
| eq:iv5-2-a | eq:iv5-2-1 |
| lem:iv5-2-symbols | eq:iv5-2-a |
| eq:iv5-2-leibniz | lem:iv5-2-symbols |
| eq:iv5-2-iter | prop:iv5-2-1 |
| eq:iv5-2-adj | eq:iv5-2-iter |
| lem:iv5-6-transport | eq:iv5-6-energy |
| eq:iv5-6-transport | lem:iv5-6-transport |
| lem:iv5-6-core | eq:iv5-6-transport |
| eq:iv5-6-core | lem:iv5-6-core |
| eq:iv5-6-core-1 | eq:iv5-6-core |
| eq:iv5-6-core-2 | eq:iv5-6-core-1 |
| eq:iv6-1-3 | eq:iv6-1-2 |
| eq:iv6-1-4 | eq:iv6-1-3 |
| eq:iv6-2-e1 | eq:iv6-2-1 |
| eq:iv6-2-e2 | eq:iv6-2-e1 |
| eq:iv6-2-ap | eq:iv6-2-e2 |

```text
eq:iv5-2-a	G-SWEEP fix P-G24b	commutants of [Hin26a, §5.2.2–5.2.5], common form	a = w^-1 phi_1...phi_m chi_0(X|zeta|); cut-off conventions with smooth (+-chi chi')^(1/2), existence by an explicit formula
lem:iv5-2-symbols	G-SWEEP fix P-G24b	[Hin26a] (5.39)-(5.43), (5.54), (5.57), (5.60), (B.38): the symbol decompositions	Leibniz identity for aH_(-l+j)a -+ Sa^2 of a product commutant; replaces "the b_0, b_R, e and f of [Hin26a]"
eq:iv5-2-leibniz	G-SWEEP fix P-G24b	[Hin26a] (5.39)-(5.43)	the identity and the definition of f
eq:iv5-2-iter	G-SWEEP fix P-G24b	[Hin26a] (5.47)-(5.48)	the estimate before the h^(1/2) iteration; text T41 (variant for the current text; a variant after P-G1 C33-11 is given)
eq:iv5-2-adj	G-SWEEP fix P-G24b	[Hin26a] (5.49)-(5.50)	the adjoint pairing for L_h*, used in prop:iv5-2-1 (2), prop:iv5-5-2 (2), prop:iv5-5-3 (2)
lem:iv5-6-transport	G-SWEEP fix P-G24b	[Hin26a] (5.77), the fundamental theorem of calculus for L_h, as an identity	A = -1/2 l<nabla> + N; integrated identity for 2B(Aw, w) with boundary terms; |N|, |S| = O(r^-2)
eq:iv5-6-transport	G-SWEEP fix P-G24b	[Hin26a] (5.77)	the integrated transport identity
lem:iv5-6-core	G-SWEEP fix P-G24b	[Hin26a] (5.70)-(5.78), the energy argument of Proposition 5.16	energy estimate for h^2 box + 2hA + hY from eq:iv5-6-energy and eq:iv5-6-transport, with good and bad boundary pieces; explicit lambda_*, C_*
eq:iv5-6-core	G-SWEEP fix P-G24b	[Hin26a] (5.74), (5.76), (5.78)	the conclusion of lem:iv5-6-core
eq:iv5-6-core-1	G-SWEEP fix P-G24b	[Hin26a] (5.74)-(5.76)	the energy step
eq:iv5-6-core-2	G-SWEEP fix P-G24b	[Hin26a] (5.77)-(5.78)	the transport step
eq:iv6-1-3	G-SWEEP fix P-G24b	[Hin26a] (B.28)	the dual estimate, displayed
eq:iv6-1-4	G-SWEEP fix P-G24b	[Hin26a] (B.19)-(B.20), p. 89	the estimate with error term in H^(-M,(-M,-M)), by the boundary-face pieces of ch. 20 and the proof of thm:i-c-4-3
eq:iv6-2-e1	G-SWEEP fix P-G24b	[Hin26a] (B.34)	energy estimate near X_0 on M, forward
eq:iv6-2-e2	G-SWEEP fix P-G24b	[Hin26a] (B.35)	energy estimate near X_0 on M, adjoint
eq:iv6-2-ap	G-SWEEP fix P-G24b	[Hin26a] (B.41)	the a priori estimate of thm:iv6-2-1 at Sobolev order 1
```

Notes to append to existing rows, each with "; P-G24b:" before it:

- def:iv5-0-1: "∂_(z^μ) ∈ ρ_sf𝒱_3b by r⁻¹ ∈ ρ_sf C^∞ (T1)"
- lem:iv5-0-2: "(c) proved: classes of ∇, □_g, δ*_g, δ_g (T2)"
- lem:iv5-0-5: "δ_r < 1/5 added (T3)"
- prop:iv5-1-3: "(5.30) and (5.28) displayed (T42, T43)"
- prop:iv5-7-1: "the estimates near Σ^♯ on the extended domain need lem:iv5-0-3 (a), (c), lem:iv5-0-4 and the bounds of the
  proof of prop:iv5-6-1 (T45)"
- sec:iv5-2: "cut-off conventions (cut-offs positive on their support) and lem:iv5-2-symbols inserted (T4)"
- prop:iv5-2-1: "cut-offs defined; b_0, b_R, e from lem:iv5-2-symbols; adjoint pairing eq:iv5-2-adj; (5.47)–(5.48) and the
  iteration written out as eq:iv5-2-iter (T5–T7, T41)"
- prop:iv5-3-1: "cut-offs defined (χ_K now supported in [0, 2δ_r)); symbols from lem:iv5-2-symbols (T8–T10)"
- prop:iv5-4-1: "χ_R a cut-off; b_0, e₁, e₂ explicit (T11–T12)"
- prop:iv5-5-1: "χ₂, χ_K defined; b_0, e_R, e_T explicit (T13–T14)"
- prop:iv5-5-2, prop:iv5-5-3: "adjoint pairing cites eq:iv5-2-adj (T15, T16)"
- cor:iv5-6-energy: "(i) allows k = 3 (T17)"
- prop:iv5-6-1: "second estimate of (1) needs ω supported at Σ^♯ (T19; counterexample in P-G24b §3); proof rewritten from
  lem:iv5-6-core, all four estimates and eq:iv5-6-1, every h ∈ (0, 1] (T20)"
- thm:iv5-7-3: "(b): continuity in τ from eq:iv5-6-core (T21); Cauchy problem via thm:std-bgp-development and
  thm:std-bgp-cauchy (5) (T22)"
- def:iv6-0-2: "admissibility at complex σ only at R_out; admissible at real σ₀; admissible on a set, as in sec:i-a-1-4
  (T23)"
- prop:iv6-1-1: "dual estimate displayed (eq:iv6-1-3), its strong sense with ℓ_1 above the threshold at R_out; shift and
  sink symbol defined; (B.20), (B.29), pp. 89–90 replaced
  by the pieces of ch. 20 and the proof of thm:i-c-4-3 (eq:iv6-1-4); uniformity on sets of admissible orders (T24–T29)"
- thm:iv6-2-1: "(B.34)–(B.35) displayed (eq:iv6-2-e1, eq:iv6-2-e2); (B.36)–(B.37) as eq:iv5-fib on M; (B.38) symbols from
  lem:iv5-2-symbols, with 𝔛 = δ_r⁻¹ and χ_cf supported in [0, 4); (B.39)–(B.40) the forward and backward cone estimates,
  on {τ ≥ T/40} and {τ ≥ (2.75/10)T}; (B.41) displayed (eq:iv6-2-ap) (T30–T38, T44)"
- thm:iv6-3-1: "uniformity clause refers to def:iv6-0-2 (T39)"
- thm:iv6-4-1: "orders admissible on Θ_± and the middle sector (T40)"
