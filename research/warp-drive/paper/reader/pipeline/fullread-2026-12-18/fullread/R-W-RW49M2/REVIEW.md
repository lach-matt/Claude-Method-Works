# R-W-RW49M2: review of W-RW49M2's repair of thm:loc-t5 (Chapter 53, sec:loc-t5), with R-W-RR49's changes

Reader: R-W-RW49M2. Text read as the merge prints it: `sh merge/run_trial16.sh .../R-W-RW49M2/base` (77 lists, 393
applied, 0 conflicts; base/83-localised-data.md md5 530e4667…, the writer's patched md5), and the same chain without
W-RW49M2's list (`checks/run_base0.sh` → base0, 384 applied, 83 md5 ee89cc4b…, the writer's base). Section
sec:loc-t5 (base lines 3280–4081) read in full, with lem:loc-cone-borel and lem:loc-axis-gauge where they are used.
Inputs verified by md5: W-RW49M2/REPAIR.md 48c4210e, W-RW49M2/patches.json 23d69903, R-W-RR49/REVIEW.md 39f8af2b,
R-W-RR49/patches.final.json 03b8f129.

## Verdicts in one place

| item | verdict | grade |
|---|---|---|
| (a) RW49-m2 | **Real.** The counterexample's logic is sound; it shows the proof's constants are not uniform in 𝒦_A′, not that the theorem is false. | m |
| (b) F2 | **Real for the present proof of (c)** — but **not** a reason to change the statement. The statement can be kept: route 1′ below (lem:loc-t5-uniqueness takes U_2's density on the faces only and proves the rest by a bootstrap in its continuity argument). | m (its repair is a new argument of about eight sentences: REPAIR NEEDED in size, written here) |
| (c) route 2 | **Correct as written**, step by step (hypothesis, ℓ_A and the δ_𝒦/2 margin, the jets proof, the proof of (c), prop:loc-t5-cut). | — |
| (c) F3 and its fix (-2, -6) | **Real; fix correct**, and it is needed by route 1′ too. | m |
| (c) ∪ → ∩ (-5) | **Correct.** | n |
| (d) uses | Every use checked (table below); nothing outside Chapter 53 moves; no summary needs a word under either route. | — |
| (e) W-RR49-2 with RW49-n1 | **Confirmed** against Steps 1–3 of lem:loc-cone-borel. | — |
| (e) RW49-m1 | **Confirmed**, also with F3's larger 𝒦_A^♯ (and with route 1′'s extended supports). | — |

**Deliverable.** `patches.final.json` (10 patches) is route 1′: it keeps W-RW49M2-2 and -5 verbatim, folds -6 into
a wider patch, drops -1, -3, -4, -7, -8, -9, -10 (route 2's δ_𝒦), and adds the patches below; **thm:loc-t5's
statement is unchanged** (no δ_𝒦, dependence clause as printed). R-W-RR49's set is confirmed unchanged, so no
`rw49.final.json`. Because route 1′ carries a new argument that has had one reading (mine), the merge may prefer
to have it read once more; **if not, W-RW49M2/patches.json (route 2) is correct as it stands and can be merged
instead** — both sets build with 0 conflicts and pass assemble and lint (checks below).

## (a) RW49-m2

RR49-r2-2 asks the extended supports to lie in the interior of 𝒦_A′. β_A is one function of v − v_1 for every angle,
and the Borel extension at an angle ω where the support reaches v = v_1 is nonzero on [v_1, v_1 + ℓ) (generically
up to the end of supp β_A). So ℓ_A must be below the depth of 𝒦_A in 𝒦_A′ beyond v_1 at every such angle — a
quantity of 𝒦_A, not of 𝒦_A′. At an angle where q(v_1) = a ≠ 0 the extended function goes from a to 0 over a
length ≤ ℓ_A, so by the mean value theorem its C¹ size is ≥ a/ℓ_A. With a fixed bump of value a ~ ε at the centre
and a second bump of C^m size ≤ ε (ε t^m b((ϑ − 2t)/t)) reaching the angle t of a roof-shaped 𝒦_A′, the depth at
that angle is t, so ℓ_A < t and the extended data have size ≥ (a/ε)/t · ε: no C depending on 𝒦_A′ alone (the
dependence clause of thm:loc-t5) bounds them. The logic is right, including the reduction from "β_A" to "the
extended function": the MVT is applied along one generator, where the jets at v_1 are those of the datum.
What it shows: the printed proof does not deliver the printed dependence clause. It does not show the theorem false —
route 1′ proves it as printed. Grade m (an M on the strictest reading of "the constants depend only on …", since
ε_0 itself inherits the dependence through the smallness of the extended data).

## (b) F2, and route 1′ (the statement kept)

**F2 is real for the present proof.** In (c) the second solution U_1 (the state of g̃) carries family A only near
the curves from 𝒦_A′, so 𝒦_A″ and 𝒦_A^+ must lie in 𝒦_A′; the lemma's hypothesis "the densities of A of both vanish
on R′ ∖ 𝒯_A" then needs U's density, carried by U's own field P_A from 𝒦_A, to stay in the tube of U_1's field from
𝒦_A″, which costs C(ε + ε_2) < η ≤ the depth. (U_1's own density needs no smallness: it is carried by P_1^A from 𝒦_A′
and the data vanish on 𝒦_A′ ∖ 𝒦_A.) Nothing else in (c) needs smallness against the depth: the phase of U is
defined on the curves from 𝒦_A^♯, which after F3 contains the η_2-collar of 𝒦_A′, so "for ε and ε_2 small" there is
against η_2, a number of 𝒦_A′; and the choice of η and the cap width enters only the lemma, which assumes no
smallness.

**So the depth enters only through U_2's density, and that can be moved inside the lemma.** In the continuity
argument U_2 = U_1 is known on 𝒦_(s_*) (family A on supp κ_A). Change the hypothesis on U_2's density to: it vanishes
on the past faces off a compact 𝒦_A^0 in the relative interior of 𝒦_A″, and U_2's phase is defined near its support.
Then: (i) at w ∈ 𝒦_(s_*) with q(w) ≠ 0, q ≠ 0 along the P_2^A curve (homogeneous transport P_2^A(q) + Θ_2^A q = 0),
so P_2^A is future null for g_2 = g_1 there; τ^N, a time function for g_1, decreases backwards at a rate bounded below
(compactness of supp q ∩ 𝒦_(s_*)), so the backward curve stays in 𝒦_(s_*) until the past faces, at y with q(y) ≠ 0,
hence y ∈ 𝒦_A^0. The P_1^A curve from y runs in 𝒯_A^0 (curves from 𝒦_A^0), which lies with a neighbourhood in R′ in
𝒯_A ⊂ {κ_A = 1}; there P_2^A = P_1^A on 𝒦_(s_*), so by uniqueness of integral curves (an open-closed argument
along the curve) the two curves agree from y to w, and w ∈ 𝒯_A^0. (ii) On the slab 𝒟, g_2 is within Cθ^(k+1) of g_1
(the Taylor bound already in the proof), so the backward curve from w reaches {τ^N = s_*} or the faces after a
parameter ≤ Cθ′, at a point of 𝒯_A^0 by (i); w lies within Cθ′ of the compact 𝒯_A^0, hence in 𝒯_A for θ small. This
is exactly what the energy step uses ("the densities of both vanish off 𝒯_A, where κ_A = 1"). At s_* = 1, (i) gives
q = 0 on T_N ∖ 𝒯_A, hence on R′ ∖ 𝒯_A (𝒯_A closed): a new conclusion of the lemma, which (c) needs to equate the
densities. No smallness of U_2 − U_1 enters; the constants C here depend on U_1 and U_2, as the lemma's others do.
(d) applies the lemma with 𝒦_A″ = ∅: its new hypothesis is "U's density vanishes on the past faces", which holds
(the data vanish there); (d)'s sentence proving that the densities vanish on the whole square is now redundant but
harmless (n, no patch).

In (c): 𝒦_A^0 := 𝒦_A ∩ R′; 𝒦_A″ := η-neighbourhood of 𝒦_A^0 in the faces plus U_1's caps of width δ_3 (a fresh
symbol: the global δ_2, fixed from 𝒦_A′, must not be shrunk with the depth); η and δ_3 may depend on the depth and
enter only the lemma. ε and ε_2 are small only for: U_1 crossing on 𝒦_A′ (margin of the background by (F-b)), cap
diameters ≤ Cδ_3, and U's phase domain (margin η_2). All depend on 𝒦_A′, the ů_A and the background.

For existence: ℓ_A := min(δ_1, η_2/2), η_2 of the F3-enlarged 𝒦_A^♯. The extended supports lie within η_2/2 of 𝒦_A′
along generators, so in the interior of 𝒦_A^♯ and inherit (F-a), (F-b) from it; they need not lie in 𝒦_A′. Two
consequences are patched: lem:loc-t5-constraints' 𝒦_A″ is built from 𝒦_A′ ∪ 𝒦_A (its densities step needs the curves
from 𝒦_A in 𝒯_A, and its weight step needs q_A supported where κ_A = 1); its "with a neighbourhood in 𝒦_A^♯" holds
because a point of the extension has the angle, hence ρ_i, of its foot in 𝒦_A′, so 𝒦_A^♯'s cap clause catches its
cap. And the proof of (a) needs q_A = 0 off 𝒯_A^g in Q1 × S³: a curve from a point of 𝒦_A ∖ 𝒦_A′ starts at v > v_1
(or u > u_1) and keeps u_in > v_1 (u_out > u_1), as du_in(P_A) = −g(P_in, P_A) ≥ 0, and Ψ = (u_out, u_in, ω′).
prop:loc-t5-cut needs nothing: ℓ_A depends on 𝒦_A′, which is the same for every χ_c.

The patches of route 1′ (`patches.final.json`, in file order; lines are those of the route-1 build):

| id | where | what |
|---|---|---|
| W-RW49M2-2 | Carrying, 3379 | F3, verbatim |
| RWM2-jets-a | jets (a), 3409 | ℓ_A := min(δ_1, η_2/2); extended supports in int 𝒦_A^♯, need not lie in 𝒦_A′ |
| RWM2-jets-proof | jets proof, 3431 | the margin along the generator; β_A and C fixed by δ_1, 𝒦_A′, ů_A, background |
| W-RW49M2-5 | system, 3567 | ∪ → ∩, verbatim |
| RWM2-sets | constraints, 3743 | 𝒦_A″ from 𝒦_A′ ∪ 𝒦_A (absorbs W-RW49M2-6) |
| RWM2-lem-hyp | lem:loc-t5-uniqueness statement, 3878 | U_1's density off 𝒯_A; U_2's on the faces off 𝒦_A^0; new conclusion |
| RWM2-lem-boot | its proof, 3953 | the bootstrap (i)–(ii) |
| RWM2-lem-end | its last sentence, 3966 | q_2 = 0 on R′ ∖ 𝒯_A |
| RWM2-a | proof of (a), 4009 | q_A = 0 off 𝒯_A^g in Q1 × S³ |
| RWM2-c | proof of (c), 4021 | 𝒦_A^0, 𝒦_A″ with η, δ_3; which smallness depends on what |

Each old string occurs once at its turn after every list run_trial16.sh applies before this one; all new lines ≤ 120;
no wrapped line starts with a forbidden character; no file or program name; every cited label exists.

## (c) Route 2, step by step — confirmed

- **Hypothesis (-7).** Always satisfiable (𝒦_A compact in the interior of 𝒦_A′, positive distance to N ∖ 𝒦_A′).
- **ℓ_A = min(δ_1, δ_𝒦/2) and the margin (-3, -4).** A point of N ∖ 𝒦_A′ is at distance > δ_𝒦 from 𝒦_A; an
  extended point within ℓ_A ≤ δ_𝒦/2 of 𝒦_A is therefore at distance > δ_𝒦/2 from N ∖ 𝒦_A′, so interior. The halving
  is needed (ℓ = δ_𝒦 can reach the boundary in a box of height δ_𝒦). (F-a), (F-b) pass to subsets of 𝒦_A′.
- **Proof of (c) (-9).** A cap within δ_2 of an axis through a point within δ_2 of it lies within Cδ_2 of the point
  (G-invariant phase, ∂_ω V = O(ρ)), so 𝒦_A″ lies within η + Cδ_2 of 𝒦_A and inside 𝒦_A′ once η + Cδ_2 < δ_𝒦/2;
  the smallness of ε, ε_2 then depends on δ_𝒦. Correct. (Here "δ_2" is the reused symbol; harmless in route 2.)
- **prop:loc-t5-cut (-10).** supp(χ_c q_A) ⊂ supp q_A ∖ int N_0, so one δ_𝒦 chosen for that set serves every χ_c;
  decreasing δ_𝒦 keeps the hypothesis for the families outside 𝒢. Correct.
- **Dependence (-1, -8).** Consistent with the above.
- **F3 (-2, -6).** Real: away from the axes the old 𝒦_A^♯ is 𝒦_A′, and κ̄_A = 1 on 𝒦_A″ ⊃ 𝒦_A′ with support in the
  interior of 𝒦_A^♯ is impossible at a boundary point of 𝒦_A′. The fix (η_2-collar) is compact, G-invariant, (F-a)
  for η_2 below the distance of 𝒦_A′ from the corner circles, (F-b) as the points of N in the crossing set of their
  edge form an open set containing 𝒦_A′. Every use of 𝒦_A^♯ (ξ_A, 𝒯̊_A, the tubes lemma with 𝒦′ := 𝒦_A^♯, η_A, B_A,
  RW49-m1, existence, constraints, the weight) survives the enlargement; it also supplies the phase-domain margin
  that (c) uses under both routes.
- **∪ → ∩ (-5).** On N the union is everything; the intersection is the set meant. Correct.

## (d) Every use

| use | site (route-1 build) | verdict |
|---|---|---|
| thm:loc-t5 | 83:745 chapter summary; 83:3275, 3290 section intro | qualitative; accurate under both routes |
| thm:loc-t5 | 83:3315 setting ("the sets 𝒦_A′ of …") | route 1′: unchanged and accurate; route 2 adds δ_𝒦 (-1) |
| thm:loc-t5 | 83:3378 Carrying ("𝒦_A′ be as in …") | fine |
| thm:loc-t5 | 83:4047 (N_f = 2 is thm:loc-axis) | fine |
| thm:loc-t5 | 83:4050, 4071 prop:loc-t5-cut | route 1′: no change needed; route 2: -10 correct |
| thm:loc-t5 | 83:4086 rem:loc-t5-scope | lists exclusions, size, regularity; nothing on constants; accurate |
| lem:loc-t5-jets | 83:3313 setting; 3329 (F-c); 3580 system; 3652 residual; 3814 prop:loc-t5-grazing (a); 4001 proof (a); 4019 proof (c); 4039 (d); 4066, 4073 prop cut | (b) unchanged; (a) used for "data extend", fine |
| lem:loc-t5-jets (a) | 83:3745 constraints (route 1′ new) | fine |
| lem:loc-t5-constraints | 83:3859 energy; 3904, 3908, 3949 uniqueness proof (weights, arcs); 4003–4013 proof (a); 4031, 4035 proof (c); 4082 prop cut | fine; its statement unchanged (𝒦_A′ ⊂ 𝒦_A″ ⊂ 𝒦_A^♯ still true) |
| lem:loc-t5-uniqueness | 83:4020–4035 proof (c); 4043 (d) | both satisfy the new hypotheses (see (b)) |
| ℓ_A | 83:3409, 3410, 3431, 3432 jets; 3567–3568 far cuts | fine (ℓ_A ≤ δ_1 keeps the far-cut sentence); other chapters' ℓ_A (30, 31, 33, 34, 46, 47, 61, 71, 82) are unrelated symbols |
| β_A | 83:3408, 3431, 3433 | fine (83:5287 "e^β_A" is a tensor index, unrelated) |
| 𝒦_A^♯ | 83:3379–3392 Carrying; 3409–3433 jets; 3481 RW49-m1; 3685, 3696 existence; 3736–3766 constraints; 3906 lemma ("𝒦_A^+ in place of 𝒦_A^♯"); 4031 proof (c) | fine with the collar |
| δ_𝒦 | route 2 only (route-2 build 83:3315; 3409–3431 jets; 3958–3959 theorem; 3970 dependence; 4009–4010 proof (c); 4050–4051 prop cut) | route 1′ has none |
| 81-class-system | 81:1124 rem:class-kato-memory (cites sec:loc-t5 for the integrated hypotheses); 81:2590 rem:class-scope (lem:loc-t5-dichotomy) | unaffected by either route |
| 03-theorems | 376–396: names thm:loc-axis, cor:loc-axis-cones, thm:civp-axes; no thm:loc-t5 | accurate; no word needed |
| 90-scope | 190–240: names thm:class-stability (195), thm:loc-axis, thm:civp-axes; no thm:loc-t5 | accurate; no word needed |

## (e) R-W-RR49's changes, as printed

- **W-RR49-2 with RW49-n1 (base 3462–3466).** Read off lem:loc-cone-borel: f_1 = Σ χ(u/ε_j) u^j ã_j(v)/j! holds
  a_j(v) (jets at (0, v)) for v ≥ 0 and the Borel sum of the corner jets for v < 0, only for |u| < 2ε_B; the second sum
  holds b_k(u) (jets at (u, 0)) and, through ∂_v^k f_1(u, 0), corner jets, only for |v| < 2ε_B and u ≥ 0 (d_k = 0 for
  u < 0). So "the jets at (0, v, ω) if |u| < 2η_A and v ≥ 0, at (u, 0, ω) if |v| < 2η_A and u ≥ 0, and at (0, 0, ω) if
  |u|, |v| < 2η_A" is right, and without "v ≥ 0"/"u ≥ 0" it would name points off N. **Confirmed.**
- **RW49-m1 (base 3477–3479).** The points of 𝒯̊_A ∪ B_A with u ≤ 0 are those of 𝒦_A^♯ ∩ N_o ∩ 𝒰^♯ and of B_A over
  points of 𝒦_A or of the corner circle's segments; on axis i (F-a) for 𝒦_A^♯ keeps them at v ≥ d − η_2 > 0, d the
  distance of 𝒦_A′ from the corner circle, for η_2 < d — which "for δ_2 and η_2 small … satisfies (F-a)" provides. So
  r_A, v_A exist by compactness. Holds with F3's collar and with route 1′'s extended supports (inside 𝒦_A^♯).
  **Confirmed.**

## Further notes (n, no patch)

- n1: "distance" on N is not specified (F3's collar, the jets margin, route 2's δ_𝒦). Every argument needs only that a
  point at v-distance s along a generator is within s, true for any product distance in (u, v, ω).
- n2: δ_2 names three numbers (Carrying; lem:loc-t5-uniqueness's cap width; old (c)). Route 1′ uses δ_3 in (c); the
  lemma's own δ_2 is a bound variable.
- n3: (c) asserts the phases agree on 𝒯_A^g, the lemma gives them on 𝒯_A ⊂ 𝒯_A^g; on the rest both phases solve the
  eikonal of the same metric from the same face values (linear in the transverse derivative on the face), so they
  agree along the characteristics — "carried along" covers it. Same in both routes, pre-existing.
- n4: (d)'s sentence that the further densities vanish on the square is, under route 1′, implied by the lemma.
- n5: ξ_A's choice uniform in 𝒦_A′ is implicit (pre-existing; noted by R-W-RR49).

## Checks run (all in `checks/`)

| script | what | result |
|---|---|---|
| `run_base0.sh` | the merge chain without W-RW49M2's list (the input of the final set) | 76 lists, 384 applied, 0 conflicts |
| `make_patches.py` | builds `../patches.final.json` against base0; each old once at its turn | 10 patches, 0 not unique |
| `check_patches.py LIST --selftest` | old once at its turn and once in the input; lines ≤ 120; forbidden wrapped-line starts; file/program names; labels | route 1′: 0 problems; route 2: 0 problems; 5/5 negative controls caught |
| `apply_and_check.sh route1` | all lists in run_trial16 order with `patches.final.json` last; assemble.py --check and lint.py --chapters in an own tree | 77 lists, 394 applied, 0 conflicts, no new line > 120; assemble problems 0 (rc 0); lint 0 hits (rc 0) |
| `apply_and_check.sh route2` | the same with W-RW49M2/patches.json | 394 applied, 0 conflicts; assemble 0; lint 0; 83 md5 = base's |
| `check_models.py` | exact rational models A–G with controls: RW49-m2 (data ≤ ε, ℓ < depth, slope ≥ 1/ℓ on three cut-off shapes, size ∝ 1/t; route 1′ fixed); route 1′ margin; F3 and route 1′ weight; the bootstrap in a transport toy (wild a₂ off the established region, old condition fails, bootstrap holds; controls: slab too long, face support outside 𝒦″); ∪/∩; W-RR49-2 + RW49-n1 against the Borel steps; RW49-m1 with the collar | 24/24 PASS, every control behaving as stated |
| W-RW49M2's `check_dependence.py` (re-run, output only) | the writer's own checks | 25 PASS, 0 FAIL |

`route1-vs-base0.diff` and `route1-vs-route2.diff` show the chapter text each set prints; only
83-localised-data.md differs between the two builds. The toy in D illustrates the bootstrap's logic; it is not a
proof of the lemma.

## Confidence

- (a) RW49-m2 real, logic right: about 95 %.
- (b) F2 real for the present proof: about 90 %. Route 1′ correct (the statement kept): about 80 % — the bootstrap
  is standard ODE/transport reasoning inside the lemma's own continuity argument, but it is new and has had one
  reading; the points to look at hardest are (i)'s "stays in 𝒦_(s_*)" and the closedness/openness of 𝒯_A^0's
  neighbourhood, and (c)'s list of what ε, ε_2 must be small against.
- (c) Route 2 correct as written: about 90 %; F3 and its fix: about 95 %; ∪ → ∩: about 99 %.
- (d) uses: about 95 %. (e) W-RR49-2 with RW49-n1 and RW49-m1: about 90 %.
