# R-RWM2 — independent reading of route 1′ for thm:loc-t5 (Chapter 53, statement kept)

Reader: R-RWM2. Text read: the merge of `merge/run_trial20.sh` built into `R-RWM2/base/` (78 lists, 398 applied,
0 conflicts), whose `83-localised-data.md` carries route 1′ (R-W-RW49M2's ten patches, last). Route 2's text
(`R-W-RW49M2/base/83-localised-data.md`) was used only to compare. Nothing was written outside `R-RWM2/`.
Line numbers below are those of the final text, `checks/work-set/83-localised-data.md`.

## Verdict

**CONFIRMED WITH CHANGES.** Route 1′ closes RW49-m2 with the statement of thm:loc-t5 unchanged: every constant the
proofs of (a)–(d) choose depends only on k, u_1, v_1, δ_1, the background, the ů_A and the 𝒦_A′, and the numbers that
depend on how deep 𝒦_A lies in 𝒦_A′ (η, δ_3, 𝒦_A^0, 𝒦_A″, 𝒦_A^+) enter only lem:loc-t5-uniqueness, which assumes no
smallness. The three hard points hold (below). I found one gap the route opens, of a few words, and close it:

* **(c) applied the lemma with U_2 := U.** The lemma assumes Θ_2^A = div_(g_2) P_2^A wherever the phase of A of U_2
  is defined, and uses it on a neighbourhood of the curves of P_1^A from 𝒦_A^+ (the closure rows of 𝒜^♮ hold for a
  state with null phases only when its Θ is the expansion; the lemma's κ_A is built over 𝒦_A^+). lem:loc-t5-constraints
  gives Θ_A = div_g P_A for U only where its κ_A = 1, on the curves from its 𝒦_A″ ⊃ 𝒦_A′, with no collar. The curves of
  P_1^A from 𝒦_A^+ lie there only for ε, ε_2 small against dist(𝒦_A^+, ∂𝒦_A′), the depth route 1′ removes. Under route
  2 this was harmless (δ_𝒦 allowed it); under route 1′ it is not. **Fix:** U_2 is the U′ of the proof of
  lem:loc-t5-constraints, U with each Θ_A replaced by div_g P_A on 𝒯_A^♯. It has U's metric, phases and densities
  (so it solves eq:class-system, which has no Θ), has Θ_A = div_g P_A wherever its phase is defined, and agrees with U
  to all orders on N near 𝒦_A^♯ ⊃ 𝒦_A^+, where Θ_A − div_g P_A vanishes to all orders (the proof's first paragraph, by
  lem:loc-t5-past). The conclusion is read back to U. Grade **m**.

Two further findings predate both routes. One is closed in the set, because route 1′'s new conclusion of the lemma
makes the repair a sentence. The other is offered separately (it does not depend on the route):

* **(d)** derived "the further densities of U vanish on [0, u′] × [0, v′] × S³" from the curves from 𝒦_A "keeping"
  v ≥ v_K or u ≥ u_K. u and v are the background's coordinates, null for g_e, not for g: along a g-null P_A, dv(P_A)
  can be negative by O(ε) where P̊_A is near the ingoing direction. The step would need ε small against v_K − v′,
  against the theorem's ε_0. Route 1′'s lemma now concludes "the density of A of U_2 vanishes on R′ ∖ 𝒯_A", which is
  R′ when 𝒦_A″ = ∅. So (d) needs only the hypothesis, that the further densities vanish on the past faces of R′,
  where they equal the data. **Fix in the set** (RRWM2-d), with U_2 as in (c). Grade **m** (pre-existing).
* **lem:loc-t5-constraints** states "q_A ≥ 0 on Q1 for every family". Its proof is "a curve that reaches Q1 starts on
  N ∩ Q1 … u and v not decreasing along it", the same unjustified step in the coordinates before Ψ. Theorem (a) needs
  the claim in Ψ's coordinates, where it is exact: du_in(P_A) = −g(P_in, P_A) ≥ 0 and du_out(P_A) ≥ 0, with u_in = v
  and u_out = u on N. That is the form of lem:loc-axis-propagation and the argument RWM2-a already uses. **Optional
  fix, not in the set:** `optional-nonneg.json` (two patches) states it where u_in ≤ v_1 and u_out ≤ u_1. It applies
  after either route's set. Grade **m** (pre-existing; the theorem's claim is true; only the lemma's form and proof
  are off).

The merge should take **route 1′ with this reader's set** (`patches.final.json`, 11 patches, which replaces
R-W-RW49M2's). Route 2 is not needed. It remains correct as a fallback, but it would still need the (d) finding
closed another way, because its lemma does not conclude the vanishing.

## The set

R-W-RW49M2's ten patches, same ids and order, with two new texts changed and one patch added last.

| id | change |
|---|---|
| RWM2-c | "U_2 := U" → "U_2 the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯ (the U′ of the proof of [[lem:loc-t5-constraints]])"; a sentence added after 𝒦_A^+: U_2 has U's metric, phases and densities, so it solves [[eq:class-system]]; it has Θ_A = div_g P_A wherever its phase is defined, which that proof gives for U only where its κ_A = 1; and it agrees with U to all orders on N near 𝒦_A^♯ ⊃ 𝒦_A^+. "So U = U_1 on R′" → "So U_2 = U_1 on R′, with the densities, U having the metric, phases and densities of U_2". |
| RWM2-lem-boot | Wording (n): "as 𝒦_A^0 lies in the interior of 𝒦_A″ relative to the faces" → "as the compact set 𝒦_A^0 lies in the interior of 𝒦_A″ relative to the faces, where P_1^A crosses them" (what the openness uses). Its old now runs to the end of its last line, so that the refill can place the line's remainder. That remainder is unchanged. |
| RRWM2-d (new) | (d): the densities sentence → "The further densities of U vanish on the past faces of R′ := [0, u′] × [0, v′] × S³, as the data do there"; "U_2 := U" → "U_2 the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯, as in (c)"; conclusion adds "the further densities of U vanishing on R′". |

Against route 1′'s text the only file that differs is the chapter at 3959–3964, 4022–4041 and 4046–4049
(`checks/routeprime-vs-set.diff`).

## Hard point 1: the backward curve stays in 𝒦_(s_*)

Holds. 𝒦_(s_*) = T_N ∩ {τ^N ≤ s_*} is bounded in the quarter-plane by {ũ = 0}, {ṽ = 0} and {τ^N = s_*}. At its points
g_2 = g_1 (with all derivatives; the further components on supp κ_A ∩ 𝒦_(s_*)). So P_2^A, future null for g_2, is
future null for g_1 there, and dτ^N(P_2^A) > 0, τ^N being a time function for g_1. Take the backward curve from
w ∈ 𝒦_(s_*) and the infimum of the parameters to which it stays in 𝒦_(s_*). At that point τ^N has decreased, so the
curve cannot leave through {τ^N = s_*}. It leaves only through the past faces.

The rate is bounded below because the curve lies in supp q, a compact set on which the phase of U_2 is defined (by
hypothesis), so |P_2^A| is bounded below there. The curve reaches the faces at finite parameter. q is transported
homogeneously (P_2^A(q) + Θ_2^A q = 0, the conservation law, Θ_2^A = div P_2^A on supp q), so q(y) ≠ 0 at the face
point y, and y ∈ 𝒦_A^0 by the new hypothesis on U_2's density.

The two curves agree from y to w by an open–closed argument. Where they agree, the point is in 𝒯_A^0, which has a
neighbourhood in 𝒯_A ⊂ {κ_A = 1}. There P_2^A = P_1^A at points of 𝒦_(s_*), so the curve of P_2^A is, near that
point, an integral curve of P_1^A, and ODE uniqueness carries the agreement on. Hence w ∈ 𝒯_A^0.

## Hard point 2: closedness and openness of the neighbourhood of 𝒯_A^0

Holds. 𝒯_A^0 is compact: it is the flow-out of the compact 𝒦_A^0 under P_1^A, which crosses the faces there. It can
be reparametrised by ũ + ṽ (increasing at a rate bounded below on R′) and runs until it leaves R′, so it is the image
of a compact set.

Openness comes from 𝒦_A^0 ⊂ int 𝒦_A″ (relative to the faces) and the crossing of P_1^A on 𝒦_A″. At corner points,
(F-b) gives the crossing of both faces. For x on a curve from y ∈ 𝒦_A^0, the backward curves of P_1^A from points
near x leave the faces near y, so in 𝒦_A″, and those points lie in 𝒯_A. Compactness gives a uniform neighbourhood,
on which κ_A = 1. The wording now names compactness and the crossing (RWM2-lem-boot).

The slab 𝒟 ⊂ 𝒩_θ: g_2 is within Cθ^(k+1) of g_1 there, so τ^N is a time function for g_2 too, and
dτ^N(P_2^A) ≥ c > 0 uniformly in θ. From w ∈ 𝒟 the backward curve reaches {τ^N ≤ s_*} or the faces within a
parameter Cθ′. If it reaches the faces, it does so at a point of 𝒦_A^0, by the hypothesis, as q ≠ 0 along it. So w
lies within Cθ′ of 𝒯_A^0 and, for θ small, in its neighbourhood in 𝒯_A.

The end step uses that 𝒯_A is closed (it is compact), to pass from ⋃_N T_N to R′. The set of s in the definition of
s_* is closed, as stated.

## Hard point 3: what ε and ε_2 must be small against in (c)

Holds, and complete once the U_2 change is made. The list:

* steps (1)–(2) of lem:loc-axis-unique (g″, Φ): k, u_1, v_1, δ_1 and the background;
* U_1's family A crossing the faces on 𝒦_A′ with a margin, from the background's margin by (F-b): 𝒦_A′, ů_A,
  background;
* U_1's caps within δ_3 lying within Cδ_3 of their points (sections near the axes are graphs with bounded slope):
  ů_A, background;
* U's phase domain, the curves of P_A from 𝒦_A^♯, containing a neighbourhood of the curves of P_1^A from 𝒦_A^+:
  C(ε + ε_2) < η_2/2, so η_2 only;
* U_2's Θ: none, after the change. Without it the list would need the depth of 𝒦_A^+ in 𝒦_A′.

η and δ_3 are chosen after ε, ε_2 (Cδ_3 + η < depth of 𝒦_A in 𝒦_A′, the caps of U_1) and feed only the lemma.

## The applications of lem:loc-t5-uniqueness

It is cited only at (c) (4021, 4034) and (d) (4047). It is cited nowhere else in the chapters.

**(c)**, hypothesis by hypothesis.

* Ĝ′ := Ĝ, U_1 the state of g̃, U_2 as changed: smooth G-invariant states on a neighbourhood of R′ in the gauge D = 0
  relative to Ĝ.
* Null phases: U_2's p_A = −du_A, null on 𝒯_A^♯ (the proof of lem:loc-t5-constraints, *The phases*).
* Θ_i^A = div P_i^A where the phases are defined: by the change for U_2, and by construction for U_1.
* Coordinates and R′ = Φ(Q1′): as before.
* 𝒦_A″ compact G-invariant in the faces, with U_1 crossing on it, away from the corner–axis circles, cap-closed at δ_3:
  shown in (c). Cap-closed because a point of a cap lies on the same section.
* 𝒦_A^+ ⊂ int 𝒦_A′, with U_1 crossing on it: the margin argument.
* Phases on a neighbourhood of the curves of P_1^A from 𝒦_A^+: U_1 from 𝒯_A^g, U from 𝒯_A^♯ by η_2.
* U_1's density off 𝒯_A: it is carried by the curves from 𝒦_A′ and vanishes on 𝒦_A′ ∖ 𝒦_A, so it is nonzero only on
  curves from 𝒦_A^0 ⊂ 𝒦_A″.
* U_2's density on the faces: it equals the data, so it vanishes off 𝒦_A ∩ R′ = 𝒦_A^0. 𝒦_A^0 is compact in int 𝒦_A″
  (the η-neighbourhood).
* U_2's phase near its support: supp q_A ⊂ 𝒯_A(constraints) ⊂ int 𝒯_A^♯.
* Face agreement: fields and adapted densities on N ∩ Φ(Q1′); further families on 𝒦_A^+ by lem:loc-t5-jets (b), with
  U_2 = U to all orders there.

**(d)**, 𝒦_A″ = ∅, so 𝒦_A^0 = 𝒦_A^+ = 𝒯_A = ∅ and κ_A ≡ 0.

* U_1 := Ů carries family A as (p̊_A, div P̊_A, 0), so its density vanishes on R′ ∖ ∅.
* U_2's density vanishes on the past faces, where u < u_K and v < v_K and it equals the data. RRWM2-d now says so,
  instead of the unjustified sentence.
* Phase near its support: as in (c).
* Agreement on the faces: "all derivatives across N … are the background's".
* The lemma's conclusion gives U_2 = Ů on R′ and zero further densities there. Its bootstrap reaches 𝒦_A^0 = ∅, a
  contradiction, so q = 0. That is the claim of (d), with Ψ = id by lem:loc-axis-gauge.

## Existence, ℓ_A, jets, constraints, proof of (a)

* **ℓ_A := min(δ_1, η_2/2)** (jets (a), 3409). The extended supports lie within ℓ_A of points of the original ones
  along generators, so within η_2/2 of 𝒦_A′ and in int 𝒦_A^♯. They inherit (F-a) and (F-b) from 𝒦_A^♯, and keep
  v ≥ v_1 ≥ 2δ_1 away from S_c. ℓ_A ≤ δ_1 keeps the far-cut sentence of sec:loc-t5-system. β_A and the extension
  constant C depend on δ_1, η_2 (so on 𝒦_A′, ů_A and the background), as the jets proof says. Correct.
* **B_A, ξ_A** are built from the extended 𝒦_A. B_A meets S_c only in the original 𝒦_A, so the choice of η_A holds.
  Correct (n: B_A is defined before jets (a) extends 𝒦_A; read with the extension, as the setting's sentence on further
  sources says).
* **lem:loc-t5-constraints, the sets** (RWM2-sets). 𝒦_A″ is built from 𝒦_A′ ∪ 𝒦_A and the 2δ_2-caps. An extended point
  has the ρ_i of its foot in 𝒦_A′, so its cap lies in 𝒦_A^♯'s 3δ_2-cap clause, with a neighbourhood. The only
  smallness is ε against δ_2, η_2. The weights, the densities paragraph (curves from 𝒦_A ⊂ 𝒦_A″ lie in 𝒯_A) and
  Δ_A = 0 on {κ_A = 1} ⊃ 𝒯_A are unchanged. Correct.
* **Proof of (a)** (RWM2-a). q_A vanishes in Q1 × S³ off the curves from 𝒦_A′. It is carried by the curves from 𝒦_A,
  and an extended point outside 𝒦_A′ has v > v_1 or u > u_1, so u_in > v_1 or u_out > u_1 all along its curve. This
  is exact for g-causal curves. The phases are carried by Ψ, the data are induced, and q_A = 0 off 𝒯_A^g holds.
  Correct. The nonnegativity it cites from lem:loc-t5-constraints is the optional finding above.

## Constants chosen in the proofs of (a)–(d)

None depends on the depth of 𝒦_A in 𝒦_A′ except the last group of rows, which enters only the lemma.

| constant(s) | chosen in | depends on |
|---|---|---|
| δ_c, β, s*, M, τ_init, κ, 𝒰^♯, δ_e = δ_c/8, τ_0′, χ, θ, 𝒰_1–𝒰_3, ρ_-, δ, 𝔅 ⊂ 𝔅′, ρ, r_0 | sec:loc-axis-reduced, sec:loc-t5 setting | k, u_1, v_1, δ_1, background |
| 𝒲, ε_t (for 𝒦′ := 𝒦_A^♯) | lem:loc-t5-tubes | background, ů_A, 𝒦_A^♯ |
| δ_2, η_2, 𝒦_A^♯, 𝒯̊_A | *Carrying a family* | 𝒦_A′, ů_A, background |
| η_A ∈ (0, δ_e] | *Carrying a family* | 𝒦_A′, ů_A, background (stated) |
| ℓ_A = min(δ_1, η_2/2), β_A, C of the extension | lem:loc-t5-jets (a) and proof | δ_1, η_2, hence 𝒦_A′, ů_A, background (stated) |
| B_A, ξ_A, ζ_A | *Carrying a family*, formal state | the above (a uniform choice, implicit: n) |
| r_A, v_A, u_A, ψ_A, K, δ_*, ε_1, r_L, m_* | lem:loc-t5-times | background, ů_A, supp ξ_A; Ĝ_A's C¹ bounds uniform for ε ≤ ε_0 |
| M, c, δ′, ρ′, C_L, δ_♮ ((i)–(iv)), ψ_♮, 𝒰^♭ | sec:loc-t5-system | the above |
| m = 2m_* + 2, ρ, C_X, C_5, ε_0 | forcing, residual, existence lemmas | k and the above |
| 𝒦_A″, κ̄_A (χ_2, k, Γ, κ̃), κ_A | lem:loc-t5-constraints | 𝒦_A′, 𝒦_A, δ_2, η_2; smallness ε vs δ_2, η_2 only |
| Ψ and its smallness (Ψ(𝒯) ⊃ Q1 × S³) | proof of (a), lem:loc-axis-gauge | k, u_1, v_1, δ_1, background |
| C of (b) | lem:loc-t5-existence | the above |
| δ_2 of step (1), g″, Φ, ε_2 | proof of (c), lem:loc-axis-unique (1)–(2) | k, u_1, v_1, δ_1, background |
| smallness of ε, ε_2 for U_1's crossing on 𝒦_A′ and its caps | proof of (c) | 𝒦_A′, ů_A, background |
| smallness of ε, ε_2 for U's phase domain | proof of (c) | η_2 |
| U_2 (Θ replaced) | proof of (c), (d) | none (after the change) |
| η, δ_3, 𝒦_A^0, 𝒦_A″, 𝒦_A^+ | proof of (c) | depth of 𝒦_A in 𝒦_A′, data; **enter only the lemma** |
| N, δ_*(N), r_L(N), δ_♮(N), θ, θ′, c_A, L_A, d_A | inside lem:loc-t5-uniqueness | U_1, U_2 (no smallness assumed) |
| u′, v′, 𝒦_A″ = ∅ | proof of (d) | free; no smallness |

So ε_0, C and ε_2 depend only on k, u_1, v_1, δ_1, the background, the ů_A and the 𝒦_A′, as the theorem states. The
setting's dependence sentence (3313–3315) is accurate.

## Every use of a changed label or passage, with verdict

| use | verdict |
|---|---|
| sec:loc-t5 setting, dependence sentence (3313–3315) | correct under route 1′ |
| *Carrying a family*, 𝒦_A′ as in the theorem (W-RW49M2-2) | correct |
| lem:loc-t5-jets (a), ℓ_A (RWM2-jets-a, -proof); cited at 3313, 3329, 3580, 3652, 3745, 3814, 4002, 4020, 4044, 4071, 4078 | correct; the (b) citations are unaffected |
| far cuts ∩ (W-RW49M2-5) | correct |
| lem:loc-t5-constraints (RWM2-sets); cited at 3859, 3904, 3908, 3949, 4004–4040, 4087 | correct; the lemma's own κ_A and U′ are those the uniqueness lemma's "as in the proof of" points at |
| lem:loc-t5-uniqueness hypothesis, bootstrap, end (RWM2-lem-hyp, -boot, -end) | correct (hard points 1–2) |
| thm:loc-t5 proof (a) (RWM2-a) | correct |
| thm:loc-t5 proof (c) (RWM2-c) | correct with the U_2 change |
| thm:loc-t5 proof (d) | correct with RRWM2-d |
| prop:loc-t5-cut (4054–4089) | correct: 𝒦_A′ is a neighbourhood of supp q_A ∖ int N_0, the same for every χ_c; ℓ_A depends only on it, δ_1, the background and ů_A; route 2's δ_𝒦 sentence is rightly absent |
| rem:loc-t5-scope (4091–) | unaffected |
| thm:loc-t5 cited at 745, 3275, 3290 (overviews), 3378, 4052, 4055, 4076, 4091 | unaffected; the statement is unchanged |
| 81-class-system: sec:loc-t5 (1124), lem:loc-t5-dichotomy (2590) | unaffected |
| 90-scope (187–198), qualitative | unaffected |

## Grades

| # | finding | grade | where | status |
|---|---|---|---|---|
| 1 | (c) applies the lemma to U, whose Θ_A is the expansion only where κ_A = 1 | m | route 1′ | fixed (RWM2-c) |
| 2 | (d)'s densities sentence rests on u, v not decreasing along g-null curves | m | pre-existing, both routes | fixed (RRWM2-d), using route 1′'s conclusion |
| 3 | constraints lemma: "q_A ≥ 0 on Q1" proved by u, v not decreasing | m | pre-existing, both routes | optional list `optional-nonneg.json` |
| 4 | bootstrap: compactness of 𝒦_A^0 and the crossing used for the neighbourhood of 𝒯_A^0, unnamed | n | route 1′ | fixed (RWM2-lem-boot) |
| 5 | (c) concludes the phases on all of 𝒯_A^g although the lemma gives them on its 𝒯_A ("carried along": same metric, same initial covectors on the crossing set) | n | pre-existing | recorded |
| 6 | δ_2 names three numbers (carrying paragraph, lemma hypothesis, lem:loc-axis-unique step (1)); (c)'s δ_3 helps | n | pre-existing | recorded |
| 7 | lem:loc-t5-constraints states u_A "on a neighbourhood of 𝒯_A"; (c) uses its proof's 𝒯_A^♯ | n | pre-existing | recorded |
| 8 | B_A is defined before jets (a) extends 𝒦_A | n | route 1′ ordering | recorded |
| 9 | the 𝒯_A of the constraints lemma and of the uniqueness lemma share a symbol in (c) | n | pre-existing | recorded |
| 10 | lem:loc-t5-tubes says "future causal" and argues with du, dv ≥ 0; applied to g's P_A. In substance it needs only that curves do not leave F through N, the edges being characteristic. Not part of this repair | n (not assessed in full) | pre-existing | for a later reader |

None needs a new argument longer than a few sentences. **No REPAIR NEEDED.**

## Checks run (all under `R-RWM2/checks/`)

* `run_base0.sh`: run_trial20's lists without the last, giving the input of the set (`base0/`). 77 lists, 388
  applied, 0 conflicts.
* `make_set.py`: builds `../patches.final.json` from R-W-RW49M2's set and `../optional-nonneg.json` by exact
  replacements and a greedy refill at 120. It asserts each old occurs once at its turn and starts a line.
* `check_set.py` (adapted from R-W-RW49M2's checker):
  * patches.final.json: 11 patches, 0 problems, all five negative controls caught;
  * patches.final.json + optional-nonneg.json: 13, 0;
  * route 2's set + optional-nonneg.json: 12, 0.
* `apply_and_check.sh MODE`: run_trial20's lists with this set last, then `assemble.py --check` and
  `lint.py --chapters` in a tree of its own (merge/check.sh not used).

  | mode | lists | applied | conflicts | new lines >120 | assemble problems (rc) | lint hits (rc) |
  |---|---|---|---|---|---|---|
  | set | 78 | 399 | 0 | none | 0 (0) | 0 (0) |
  | set+nonneg | 79 | 401 | 0 | none | 0 (0) | 0 (0) |
  | set+xopen (xopen-rename after) | 79 | 456 | 0 | none | 0 (0) | 0 (0) |
  | runsh (merge/run.sh as it stands, C-NS04, set before xopen-rename) | 79 | 457 | 0 | none | 0 (0) | 0 (0) |

  Outputs: `apply_and_check-*.out`, `apply-*.log`. The resulting chapter is `set-83-localised-data.md`; the diff against
  route 1′'s text is `routeprime-vs-set.diff`. The work and tree directories were removed after the runs, and the
  script regenerates them.

## Confidence

About 85 % that route 1′ with this set is correct and complete at the paper's level of detail for RW49-m2. Before
the U_2 change, I would have put (c) at about 60 %, since it either needed depth-dependent smallness or failed a
hypothesis of the lemma. The residual risk is in what was not re-derived: the lemma's energy argument itself, read
as before, and finding 10. Route 2 remains a correct fallback for RW49-m2, but it does not fix finding 2.
