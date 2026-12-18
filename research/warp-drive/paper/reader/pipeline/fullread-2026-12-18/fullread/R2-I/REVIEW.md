# Second reading, batch I: units RR02 and RR25

Written 2026-12-18 07:15 UTC. Chapters as read, md5 before and after (unchanged; nothing in P/ was written):
07-data.md 9180c9f3…b391, 08-horizon-mass.md 9699c1e5…0474, 09-past-construction.md bace2395…08ca,
38-s19-forward-cone.md 98731dd8…aa8c, 38a-s25a-base-points.md cf10b6ae…6055. These match the referees' own.

## RR02 (Chapters 7, 8, 9): CONFIRMED WITH CHANGES

patches.final.json differs from patches.json: the m2 patch is replaced by a corrected one, and three patches of mine
are added (RR02-r2-1, -r2-2, -r2-3). Twelve patches in all.

### Per finding

**RR02-m1 (lem:linear-evolution covers integer s only), m: CONFIRMED.** The proof commutes s angular Killing
derivatives (07:386) and Galerkin-tests with |I′| = 0, …, s − 1 (07:420); nothing interpolates, so the lemma as proved
holds for integer s. The statement at 07:352 and the use at 07:453 say only s > 3/2 + 4. Grade m is right: every use
works at an integer index, so no result breaks. Every use of the lemma in every chapter was checked for a non-integer
index:
- Ch 7: 187, 233, 243, 248, 446–479 (Kato–Majda with s_1 and s = s_1 + 2, now integer by the patch), 524.
- 80-two-dusts.md:1166; 82-vlasov.md:656–657, 772, 803 ("M_s finite for every s"), 1421;
  84-equality-layer.md:634–635 ("the s of prop:exact-correction"), 649–655, 708;
  85-equality-edge.md:257–258, 273, 283, 835. All take the index of prop:exact-correction or an arbitrary large
  one, which may be taken integer. No use needs a fractional index.
- 03-theorems.md:43 ("solved in H^s(S³) with s > 3/2 + 4") stays true, since an integer s in that range exists.
The two patches are correct, occur once, and change nothing else. They leave one gap, which I add as RR02-r2-1.

**RR02-m2 (Ch 9 stage-difference sizes, 09:381–382), m: MODIFIED.** The finding is right as far as it goes. The
f-line t^(−3/2) f ≤ C ∫ t^(−3/2)(e + …) with e of size t_n⁻¹ gives f of size C t/t_n, not C (t/t_n)^(3/2). But the
same sentence also misstates e and z, and the referee's patch keeps them. The difference's p has data of size
C t_n⁻¹ and the p-line transports t^(1/2) p, so p is of size C t^(−1/2) t_n^(−1/2), as printed. p feeds z through
t^(−3/2) p, and ∫_t^(t_n) s^(−3/2) · s^(−1/2) t_n^(−1/2) ds = t_n^(−1/2)(t⁻¹ − t_n⁻¹), so z is at least of size
C t_n^(−1/2) t⁻¹, which is larger than C t_n⁻¹ for t < √t_n; z feeds e through t^(−3/2) z, and e feeds f. Exact
bookkeeping (checks/m2_closure.py) shows the self-consistent sizes are
e, z ≲ C (t_n⁻¹ + t_n^(−1/2) t⁻¹), f ≲ C (t/t_n + t_n^(−1/2)), p ≲ C t^(−1/2) t_n^(−1/2),
and that every line of eq:stage-estimates closes on them; the sizes as printed, and the referee's, fail to close (the
check reports which term is undominated). All four still tend to zero on every bounded part of P as n → ∞, so the
conclusion stands and the grade stays m. The uniqueness argument at 09:383–385 does not use the sizes and is
unaffected. The corrected patch replaces lines 381–382 whole (115, 113 and 33 characters):
"[[eq:stage-estimates]] without forcing keeps p of size C t^(−1/2) t_n^(−1/2), z, fed by p, and e, fed by z, of size /
C (t_n⁻¹ + t_n^(−1/2) t⁻¹), and f, transported with γ = −3/2 and fed by e, of size C (t/t_n + t_n^(−1/2)); so the /
difference tends to zero on every".

**RR02-m3 (φ_m solves (b) of lem:stage-system, not decay calculus (d), 09:298–299), m: CONFIRMED.** For φ_m the
equation is ℓ φ_m = ½(m_m(ℓ,ℓ) + q_m): no 3/(2r) term, so c = 0 rather than c ∈ E_(3/2), and the forcing is in L_2,
q = 2 < 5/2, outside (d)'s hypothesis. The proof at 09:388 integrates in ℓ directly, which is (b). For χ and ĝ_(m+1)
(d) is the right citation, and "vanish there", read in L²(A_P(τ)), is the selection (d) makes. Patch kept as is.

**RR02-n1 (Einstein tensor G renamed Ein in Ch 7): CONFIRMED.** The Einstein tensor G := Gt(Ric) appears at 07:64
(twice), 72, 131 and 179, and the four patches cover every one; no patched line still writes G for it. The ansatz G at
07:11, 12, 15, 19, 76, 99 and 511–521 is untouched, and the generic ⟨P_L G, f⟩ at 07:418 is a dummy and rightly left.
No other chapter writes G(n, ·); eq:data-constraint-gauge is cited at 07:83, 179, 513 and 82:1473 without the letter.
Ein is already the Einstein tensor at 83:86 (in 63:1700 it is the trace-reversal operator, a separate local use).

**RR02-n2: CONFIRMED.** The patch is correct and changes nothing else.

**Batch B's flag, 08-horizon-mass.md:7: an overclaim, n, patched as RR02-r2-2.** The line says the expansion "has
exactly one zero on each column, close to √μ". prop:one-zero (03-theorems.md:80–90) gives at most one zero on every
column, and exactly one only on the columns with √μ(v) ≤ v − τ0 − δ1 (and, at μ0 = √72 l5², also μ(v) ≥ μ0 + δ2),
that is, on columns that pass √μ by a fixed margin. A column ending within δ1 of √μ may have none. Grade n: it is a
chapter-introduction summary that cites the proposition, which states the margin, and nothing is derived from the
summary; this matches batch B's grading of the same overclaim in the abstract (RR01-r2-1), and the wording follows
theirs.

### Own findings

- **RR02-r2-1, n (completes m1), 07:362.** The tame form is stated "at an index s″ > s"; its proof is the same
  Galerkin argument, so s″ must be an integer too. Patch: "at an integer index s″ > s", reflowing 362–363 (115 and
  108 characters; words otherwise identical).
- **RR02-r2-2, n, 08:7–8.** As above: "has at most one zero on each column, and exactly one, close to √μ, on each
  column that crosses √μ by a fixed margin ([[prop:one-zero]]), …", three lines of 115, 101 and 69 characters.
- **RR02-r2-3, n, 09:376.** "f ≤ (2/3) C sup t e" drops the forcing term of the f-line: t^(−3/2) f ≤ C ∫ s^(−3) ds
  contributes (C/2) t^(−1/2) to f. Patch: "f ≤ C (sup t e + 1)", same length. "A_f := C′ A_e" still closes, since A_e
  may be taken ≥ 1 (the forcing gives A_e ≥ C anyway); I left that clause as it is.

No M. The local look in the twenty lines around 07:352, 07:453, 09:298 and 09:381, and in lem:stage-system (b),
lem:decay-calculus (d), lem:past-transport and prop:one-zero, found nothing further.

## RR25 (Chapters 29 and 30): CONFIRMED

patches.final.json equals patches.json (5 patches).

**RR25-m1 (cor:iii-h2-5-1 stated on the open B_*, used on the closure), m: CONFIRMED.** The proof uses b only through
b ∈ B̄_1 (38:1171, "no condition on b beyond b ∈ B̄_1 enters") and (B5), which is imposed for b ∈ B̄_* (38:758); so the
corollary holds on B̄_*, and widening the statement to B̄_* is correct. Every use checked lies in B̄_*: 38:18, 611;
38a:47–49 ((P1) for b ∈ ℬ̄_*), 167–169; 39-s20-boost.md:81; 43-s24-tame.md:163–172, 358; 44-s25-base-points.md:663–668;
71-explicit-constants.md:457, 1241, 1248, 1293–1301 ("at every b ∈ B̄_*", "ℬ̄_* ⊂ B̄_*"), 1891, 4776, 5210, 5268. The
widening weakens nothing. Grade m is right: the closed-ball uses are covered by a proof that already gives them. The
patch uses the chapter's own code points for B̄_* (four occurrences).

**RR25-n1: CONFIRMED.** γ_+ can be negative (D_= has zero eigenvalues and the O(η) term has no sign), so the
interpolation weight needs the max(γ_+ + ε, 0) the patch gives.

**RR25-n2: CONFIRMED.** With ε > 1 and β_K < 0, ε′ = 1 gives an integer γ, and with ε′ > 1 and n = 1 even gives γ < 0,
which also breaks "As γ > 0". min(ε, 1, 1 − β_K) repairs both and keeps γ ≥ β_K.

**RR25-n3: CONFIRMED.** At 38:1766–1769 the transform is ℱ and v := ∂_(t_*) u_sing; F is undefined there.

**Own findings: none.** Local look around 38:1131–1186, 38a:47–49 and 38a:165–206, and in thm:iii-i-5-3,
cor:iii-i-5-2, thm:iii-h2-4-1, (B2) and (B5).

## Checks run

All with python3 3.13.18, nice 19, the brief's job prefix; outputs in R2-I/checks/.
- RR02's ch7_checks.py (19 ok, PASS), ch9_checks.py (47 ok, PASS), radial_commutator.py (PASS, control detected),
  first_mean_forcing_steps.py (PASS, control mismatches), first_mean_forcing.py 2 (PASS) with its nogauge and onepol
  controls (both FAIL, as they should). The f-line test in ch9_checks (152–175) tests the right thing and can fail.
  But FINDINGS claims the corrected f was fed back into e, z and p, and no script does that; the scripts also never
  feed p into z, which is where the referee's sizes fail.
- RR25's constants.py and grading.py: ALL OK. Some lines cannot fail: the inverse-metric line only prints,
  `1 + 4*3//2 == 7` is plain arithmetic, and the W values are printed without an assertion. grading.py compares with
  the printed table and has no negative control. None of RR25's findings needs a computation, so this costs nothing.
- Mine: m2_feedback.py (first pass; FAIL at the z-line, which is the modification above) and m2_closure.py (exact
  power bookkeeping with sympy and fractions: PASS; the printed and the referee's sizes, run as controls, fail).
- r2i_patchcheck.py (occurrence once, labels resolve, lint's forbidden patterns, changed-line lengths ≤ 120, then
  assemble.py --check and lint.py --chapters on a patched temporary copy beside an unpatched one): referees' RR02 (9)
  and RR25 (5) patches, and both final files (RR02 12, RR25 5), ALL OK; assemble --check exit 0, "labels 5511,
  computations cited 0, problems 0", and lint --chapters exit 0, "62 file(s), 5511 label(s) defined, 0 hit(s)",
  identical patched and unpatched.

## Tools used

Bash (grep, sed, python3, md5sum), Read, Write. No service was sent any text; no subagent; nothing written outside
S/fullread/R2-I/ and the two patches.final.json files. During the last patch check the proxy reported nine refused
connections to an outside host; neither assemble.py, lint.py nor my scripts open a connection (lint.py only matches
URLs with a regex), so they came from another process in the container, and all were refused.
