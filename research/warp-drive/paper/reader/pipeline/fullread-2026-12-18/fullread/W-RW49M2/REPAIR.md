# W-RW49M2 — repair of RW49-m2 (Chapter 53, `83-localised-data.md`, sec:loc-t5)

Writer's report. Base: `sh $S/merge/run.sh $S/fullread/W-RW49M2/base` (log `base-run.log`: 75 lists, 366 applied,
0 conflicts, 2 skipped ids); `base/83-localised-data.md` md5 `ee89cc4b373ea61e84fabbf316589935`, every base file's md5
in `base.md5`. Line numbers below are base lines. Nothing was written in the repository.

## 1. Verdict: the gap is real

RR49-r2-2 (merged) makes lem:loc-t5-jets (a) read: β_A goes from 1 to 0 within a length ℓ_A "so small that (F-a) and
(F-b) hold for the extended data with the extended supports, which lie in the interior of 𝒦_A′ … their sizes are then at
most Cε in C^(m_0)" (base 3406–3409; proof 3428–3429). β_A is one function of v (of u on N_i) for every angle, so ℓ_A
must be smaller than the depth of 𝒦_A ∩ {v = v_1} in 𝒦_A′ along the generators, at the angle where it is least. The
extended density falls from q_A(v_1, ϑ) to 0 over a length at most ℓ_A, so by the mean value theorem its C^1 size is at
least max_ϑ q_A(v_1, ϑ)/ℓ_A. Hence C, and through the jets bounds of (b) and the whole construction ε_0 and C of
thm:loc-t5, depend on how deep 𝒦_A lies in 𝒦_A′, while thm:loc-t5 (3964–3965) lets ε_0, C, ε_2 depend only on k, u_1,
v_1, δ_1, the background, the ů_A and the 𝒦_A′.

Counterexample (checks Part 1, exact): fix 𝒦_A′ (a roof of depth min(ϑ, 1 − ϑ) beyond v_1) and take data of C^m size at
most ε made of a fixed bump at ϑ = 1/2 and a bump of amplitude ε t^m whose support reaches the angle t. The interior
clause admits ℓ_A = t/2 and refuses ℓ_A = t, so ℓ_A < t; the extended fixed bump then has C^1 size at least (15/8)a/t
(a its value at v_1), which doubles each time t halves. No C depending on 𝒦_A′ alone exists. Every datum of the family
has 𝒦_A in the interior of the same 𝒦_A′; on the chapter's edges the same family can be placed inside the crossing set,
away from the corner sphere and the axes, with U_A := ů_A, so that (F-a)–(F-c) hold for each member. The theorem as
stated is therefore not proved by its proof.

Grade: **m** as RW49-m2 says (the consumer prop:loc-t5-cut takes 𝒦_A′ and the depth fixed independently of χ_c, and
nothing downstream needs uniformity in the depth), **M** on a strict reading of the dependence clause.

## 2. Two further findings met on the way

**F2 (pre-existing, same kind, m): thm:loc-t5 (c) needs the depth too, whatever is done about ℓ_A.** The proof of (c)
(3993–4006) takes 𝒦_A″ := the η-neighbourhood of 𝒦_A with caps, "so small that this set lies in the interior of 𝒦_A′",
and 𝒦_A^+ ⊃ 𝒦_A″ in the interior of 𝒦_A′; the latter is forced, since the second solution's phase is known to equal U_A
only on 𝒦_A′ (definition of a class solution with the further families, 3959–3965). It then needs "both densities vanish
off 𝒯_A, being carried by curves from 𝒦_A, which lie in 𝒯_A for ε and ε_2 small": the first solution's density lies on
curves of its own field P_A from 𝒦_A, 𝒯_A is the union of the curves of the second solution's field P_1^A from 𝒦_A″, the
two fields differ by C(ε + ε_2), so the curves stay in 𝒯_A only if C(ε + ε_2)T ≲ η, and η is below the depth. So ε_2,
the size of the uniqueness class, and ε_0 there depend on the depth (checks Part 2: an η exists exactly when 2κT < d).
Exchanging the roles of the two solutions does not help, U_1 being the state of g̃ in the second solution's double-null
coordinates. The sentence (base 4006) is in the repository text before any patch (its line 3978) and no patch list touches it.
This is why route 1 cannot keep the statement: choosing ℓ_A from 𝒦_A′ alone repairs (a) and (b), but (c) would still
need the depth.

**F3 (pre-existing, m): 𝒦_A^♯ must contain a neighbourhood of 𝒦_A′.** The *Carrying* paragraph (3379–3382) defines
𝒦_A^♯ as 𝒦_A′ together with caps near the axes, so away from the axes 𝒦_A^♯ = 𝒦_A′. lem:loc-t5-constraints states
𝒦_A′ ⊂ 𝒦_A″ ⊂ 𝒦_A^♯, its proof (3740–3741) asserts "𝒦_A″ lies, with a neighbourhood, in 𝒦_A^♯", and *The weights*
(3752–3759) asks for κ̄_A equal to 1 on 𝒦_A″ and supported in the interior of 𝒦_A^♯; away from the axes that asks for a
function equal to 1 on 𝒦_A′ and supported in its interior, which does not exist (a boundary point of 𝒦_A′ is a
witness; checks Part 3). "p_A = −du_A on 𝒯_A^♯, a neighbourhood of 𝒯_A" (3751–3752) rests on the same inclusion. The fix
is to put in 𝒦_A^♯ the points of N at distance at most η_2 from 𝒦_A′: η_2 is already fixed there, the set stays compact
and G-invariant, and it satisfies (F-a) and (F-b) for η_2 small depending only on 𝒦_A′ (the set of points of N that
lie in the crossing set of every edge they lie on is open in N and contains the compact 𝒦_A′; the corner circles are at
positive distance from it). No grep of `$S/fullread` finds it reported before.

**n: ∪ for ∩ (3562–3563).** "the supports of the data in {u ≤ u_1 + ℓ_A} ∪ {v ≤ v_1 + ℓ_A}" is true of every point of
N (u = 0 on N_o, v = 0 on N_i); the intersection is meant, and is what keeps B_A and the supports at positive distance
from the far cuts (checks Part 4). Present in the repository text (its line 3535).

## 3. Route: route 2 (widen the dependence by one number), with r2-2 kept

The brief prefers the route that keeps thm:loc-t5's statement if it holds. It does not hold for route 1: F2 makes (c)
depend on the depth in any case. Route 1 for (a), (b) plus a widening for (c) only (the hybrid) would split the
quantifiers of one theorem (ε_0 and C from 𝒦_A′, ε_2 from 𝒦_A′ and the depth) and needs more text: an extension set
E_A in the *Carrying* paragraph, 𝒦_A^♯ and the constraints' 𝒦_A″ rebuilt from E_A, a clause in the proof of (a) that
curves from the part of E_A beyond v_1 and u_1 do not enter Q1 × S³ (the class solution's 𝒯_A^g is built from 𝒦_A′),
and (c) restricted to the faces. Route 2 states one number for the whole theorem, keeps r2-2's interior clause, and
needs no new set.

The number: **δ_𝒦 > 0 such that, for every A, 𝒦_A′ contains the points of N at distance at most δ_𝒦 from 𝒦_A.** It
exists because 𝒦_A is compact and 𝒦_A′ is a neighbourhood of it. It is named δ_𝒦 because d_A is taken (3917–3926) and
the symbol occurs nowhere in the edition.

### The argument in full

1. *Choice of ℓ_A.* ℓ_A := min(δ_1, δ_𝒦/2). The Borel extension of q_A has its support, at each v ≥ v_1, in the angles
   of supp q_A ∩ {v = v_1} (the proof's own sentence), and β_A vanishes beyond ℓ_A, so every point of the extended
   support lies within ℓ_A ≤ δ_𝒦/2 of a point of 𝒦_A.
2. *Margin.* A point z of N ∖ 𝒦_A′ is at distance more than δ_𝒦 from 𝒦_A, hence, by the triangle inequality, more than
   δ_𝒦/2 from each point of the extended support. So the extended support is at distance at least δ_𝒦/2 from N ∖ 𝒦_A′
   and lies in the interior of 𝒦_A′ (checks Part 1, route-2 lines, and Part 5; in a box of height δ_𝒦 the choice
   ℓ_A = δ_𝒦 reaches the boundary, so the halving is needed for a margin).
3. *(F-a), (F-b).* Both are conditions on a set alone (distance from the circles S_c ∩ axis i; crossing at every point,
   the crossing sets being defined from ů_A), so they pass to subsets; the extended support lies in 𝒦_A′, which
   satisfies them. The old appeal to "ℓ_A small" and openness is no longer needed.
4. *Size.* β_A is now one fixed function of δ_1 and δ_𝒦, so the extended data are of size at most Cε in C^(m_0) with C
   depending on δ_1, δ_𝒦 and the rest of the setting; the setting's dependence list (3313–3315) now names δ_𝒦, and with
   it everything fixed in terms of it (η_2, δ_2, η_A, ξ_A, ψ_A, t_A, δ_♮), as the setting already says of 𝒦_A′.
5. *(c).* 𝒦_A″ of the proof of (c) is the η-neighbourhood of the (extended, G-invariant) 𝒦_A with caps of the A-sections
   through its points within δ_2 of the axes; a cap through x lies within Cδ_2 of the G-orbit of x, which lies in 𝒦_A.
   So 𝒦_A″ lies within η + Cδ_2 of 𝒦_A, and η + Cδ_2 < δ_𝒦/2 puts it in the interior of 𝒦_A′ by step 2. The conditions
   "for U_1 … with a margin for the background" hold with a margin fixed by 𝒦_A′. So η and δ_2, and with them the
   smallness of ε and ε_2 that F2 needs, are fixed by δ_𝒦, the 𝒦_A′, the ů_A and the background.
6. *prop:loc-t5-cut.* Its proof (4041–4042) takes 𝒦_A′, for A ∈ 𝒢, a neighbourhood of supp q_A ∖ int N_0, the same for
   every χ_c. That set is compact (supp q_A compact, int N_0 open) and contains supp(χ_c q_A), as χ_c vanishes near N_0.
   Taking δ_𝒦 so small that 𝒦_A′ contains the points within δ_𝒦 of supp q_A ∖ int N_0 makes the theorem's hypothesis
   hold for every χ_c with one δ_𝒦, so the constants are uniform in χ_c, which is what (a) and (b) of the proposition
   use. For A ∉ 𝒢 the data are those of the theorem, so δ_𝒦 is only decreased.
7. *F3.* As in §2; the proof of lem:loc-t5-constraints then says why the inclusion holds.
8. *n.* ∪ → ∩.

### Patches (`patches.json`, all in `83-localised-data.md`, applied in order)

| id | base lines | what |
|---|---|---|
| W-RW49M2-1 | 3314–3315 | setting: "the sets 𝒦_A′ and the number δ_𝒦 of thm:loc-t5" in the dependence list |
| W-RW49M2-2 | 3379–3382 | F3: 𝒦_A^♯ contains the points of N within η_2 of 𝒦_A′; why it keeps (F-a), (F-b) |
| W-RW49M2-3 | 3406–3409 | jets (a): ℓ_A := min(δ_1, δ_𝒦/2); supports at distance ≥ δ_𝒦/2 from N ∖ 𝒦_A′, interior |
| W-RW49M2-4 | 3428–3429 | jets proof: the margin by the triangle inequality; (F-a), (F-b) from 𝒦_A′ |
| W-RW49M2-5 | 3562 | n: ∪ → ∩ (independent; can be dropped without affecting the others) |
| W-RW49M2-6 | 3740–3741 | F3 at its use: "which contains the points of N within η_2 of 𝒦_A′" |
| W-RW49M2-7 | 3953–3954 | thm:loc-t5 hypotheses: "fix δ_𝒦 > 0 such that, for every A, 𝒦_A′ contains …" |
| W-RW49M2-8 | 3965 | thm:loc-t5 dependence: "the ů_A, the 𝒦_A′ and δ_𝒦" |
| W-RW49M2-9 | 4003 | proof of (c): η, δ_2 and the smallness of ε, ε_2 there fixed by δ_𝒦, 𝒦_A′, ů_A, background |
| W-RW49M2-10 | 4041–4042 | prop:loc-t5-cut proof: one δ_𝒦 for every χ_c |

W-RW49M2-2 and -6 (F3) and -5 (n) are separable from the RW49-m2 repair (-1, -3, -4, -7, -8, -9, -10). -3 and -4 replace
RR49-r2-2's wording and need RR49's merged list; on the repository chapter they refuse (negative control), as does -1,
whose list entry for 𝒦_A′ also comes from a merged list.

No patch touches lines 3255–3272: RR45-r2-1 occupies base 3269–3272 and the nearest patch starts at 3314 (checked by
the apply script against the RR45-r2-1 text of `C-X/patches.final.json`).

## 4. Every later use, with a verdict

thm:loc-t5 is cited at 745 (summary of the chapter's results), 3275 and 3290 (introduction to the section): qualitative,
unaffected. 3315: the setting, patched (-1). 3378: the *Carrying* paragraph points to the theorem for 𝒦_A′, unchanged
and correct. 4018 "For N_f = 2 … thm:loc-t5 is thm:loc-axis": with no further family the hypothesis on δ_𝒦 is empty,
so it still holds. 4021 and 4042, prop:loc-t5-cut: patched (-10); its statement ("For ε small, depending also on N_0,
N_c, λ and a bound for the C^(m_1) norms of the cut-offs") already leaves implicit the dependence on the 𝒦_A′ it chooses
from supp q_A; δ_𝒦 is chosen with them, so nothing new is hidden. 4057, rem:loc-t5-scope: qualitative, unaffected.
Outside the chapter: 81-class-system 1124 (rem:class-kato-memory names sec:loc-t5) and 2586 (lem:loc-t5-dichotomy):
unaffected; no other chapter cites thm:loc-t5.

lem:loc-t5-jets is cited at 3313 (setting: the further sources), 3329 ((F-c), part (b)), 3575 and 3647 (the system),
3807 and 3997 and 4010 (part (b)): unaffected, (b) holds on compact subsets of the crossing set and for extended data of
size Cε, as before. 3982 (proof of the theorem: "of size at most Cε in C^(m_0)"): C now depends on δ_𝒦, which the
theorem now allows. 4037 (prop:loc-t5-cut, "the constraints of lem:loc-t5-jets (a) change only on the generators …"):
unaffected. 4044 (prop:loc-t5-cut (b), part (b)): unaffected. W-RW49M2-9 adds one citation of part (a).

ℓ_A: 3407, 3428–3429 (patched), 3562–3563 (patched for n; ℓ_A ≤ δ_1 still gives the far-cut margin). β_A: 3406 only.
δ_𝒦: only in the patched lines.

𝒦_A^♯ (enlarged by -2): 3379, 3383 (𝒯̊_A from it), 3389–3390 (ξ_A = 1 near 𝒯̊_A ∪ B_A, its support meeting N only in
the crossing sets and avoiding 𝒲 of lem:loc-t5-tubes for 𝒦′ := 𝒦_A^♯: needs (F-a), (F-b) and compactness of 𝒦_A^♯,
which the enlarged set has, and 𝒯̊_A ∩ N = 𝒦_A^♯ ∩ 𝒰^♯ holds as before), 3476 ((F-a) for 𝒦_A^♯: holds), 3680 and 3691
(curves from 𝒦_A^♯ ⊃ 𝒦_A′ stay where ξ_A = 1: holds, ξ_A being built from the enlarged 𝒯̊_A), 3731 (𝒦_A″ ⊂ 𝒦_A^♯: now
true), 3734 and 3743 (u_A = û_A near 𝒦_A^♯; N ∩ {ζ_A = 1} ⊃ 𝒦_A^♯ on N ∩ 𝒰^♭, where it is used: ζ_A is 1 near
supp ξ_A ∩ N by (iv) of the choice of δ_♮, and supp ξ_A ∩ N contains 𝒦_A^♯ ∩ 𝒰^♯), 3741 (patched -6), 3746, 3751
(𝒯_A^♯ a neighbourhood of 𝒯_A: now true), 3753–3759 (κ̄_A: now exists), 3897 (lem:loc-t5-uniqueness uses 𝒦_A^+ in place
of 𝒦_A^♯: unaffected). η_A (3383–3385) "depends only on 𝒦_A′, ů_A and the background": unchanged. thm:loc-t5 (d) puts
𝒦_A″ := ∅: unaffected.

## 5. Does thm:loc-t5's statement change?

Yes, by one hypothesis and one name in its dependence clause: "fix δ_𝒦 > 0 such that, for every A, 𝒦_A′ contains the
points of N at distance at most δ_𝒦 from 𝒦_A", and "ε_0, C, ε_2 > 0, depending only on k, u_1, v_1, δ_1, the
background, the ů_A, the 𝒦_A′ and δ_𝒦". The conclusions (a)–(d) are unchanged. F2 shows that a statement without the
depth is not reached by the proof's uniqueness argument, so the change is the honest one rather than a convenience.

## 6. Checks (`checks/`, outputs beside them)

- `make_patches.py base patches.json` → `make_patches.out`: each old string cut from the base occurs exactly once,
  new lines ≤ 120 characters, no wrapped line starts with |, =, -, +, *, > or "N.", no file, program or code word; the
  patches do not overlap. 10 patches, 0 bad.
- `apply_patches.py --selftest` → `apply_selftest.out`: 9 cases (absent, doubled, 121 characters, wrapped "- ", wrapped
  "3.", a file name, a no-code word, a 120-character line, a good one); exactly the 7 bad ones refused.
- `apply_patches.py base patches.json patched` → `apply_patches.out`: RR45-r2-1 at base 3269–3272, no patch within 8
  lines; all 10 applied; `sh $S/merge/check.sh patched`: assemble "labels 5511, computations cited 0, problems 0",
  rc 0; lint "62 file(s), 5511 label(s) defined, 0 hit(s)". ALL APPLIED AND CLEAN. Patched chapter md5
  `530e466708335c4f805064df57ffa3cf` (in `patched/`).
- `apply_patches.py --negative base patches.json negctl` → `apply_negative.out`: a second application refuses all 10;
  on the repository's chapter (md5 `68354adc351ffbe441295f0a5c702c6d`, no merged lists) -1, -3, -4 refuse.
- `check_dependence.py` → `check_dependence.out`: exact rational arithmetic, 25 of 25 pass, with controls that fail
  where they should (ℓ = t refused; box of height δ_𝒦 refuses ℓ = δ_𝒦; 2κT = d fails; the old 𝒦^♯ admits no κ̄; the
  point (0, v_1 + 2δ_1) separates ∪ from ∩). These are models of the inequalities used, not of the chapter's spaces.

`$S/merge/check.sh` rebuilds the shared `$S/merge/tree`; a concurrent run by another worker could interleave, so the
check was repeated after the last change and gave the same result.

## 7. Confidence

High (about 90 %) that RW49-m2 is real and that route 2 repairs it; high that F3 is real (the κ̄_A requirement is
contradictory as written away from the axes) and that the n-patch is right. About 80 % on F2 being unavoidable within
the present proof of (c) (I did not find another argument that keeps ε_2 free of the depth, and the definition of a
class solution fixes the second phase only on 𝒦_A′). About 80 % on the wording of -9 and -10 being the best placement;
the mathematics in them is short. Grades: RW49-m2 m (M strictly); F2 m; F3 m; ∪/∩ n.
