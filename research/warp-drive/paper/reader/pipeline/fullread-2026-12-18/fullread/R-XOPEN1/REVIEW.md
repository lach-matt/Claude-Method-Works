# R-XOPEN1: second reading of X-OPEN Item 1 (the order of constants in step (ii) of thm:iv3-2-1)

Reader: independent; text built with `sh $S/merge/run_trial22.sh $S/fullread/R-XOPEN1/base` (80 lists, 460 applied,
0 conflicts, 2 skipped ids, no new line over 120). Line numbers below are those of that built text.
Inputs checked against the brief: `xopen-item1.json` md5 05f4d393ad353ec55e46f568a6395acb, X-OPEN `REPORT.md` md5
bfe7fef991e5b6037b0f38e1270a949c.

## Verdict in one paragraph

The circularity is real as the text stood: grade **m**, as X-OPEN graded it (the sentence at 46:288 alone, **n**).
XOPEN-1..4 repair it correctly and completely. Step 3 of the proof of thm:iv2-2-4, run once with Chapter 37's own
constant (named c_ext), gives exactly the two bounds that (ii) re-cites, on sets that cover (ii)'s region including the
band c_♮/4 < ρ′_I, ρ_I ≤ c_ext/4. No constant fixed before r_1 now depends on c_♮. The new range of c is the range the
old text meant. Every later use of thm:iv3-2-1, lem:iv3-1-1 and the Chapter 38 constants stands unchanged. **I make no
change to XOPEN-1..4; there is no `patches.final.json`.** Five notes of grade n follow (section 4); none needs a patch.

## 1. Is the circularity real?

The order in which the constants are fixed, as the built text has it:

1. Chapter 37, 45:121–126: R₀ is fixed once, so that every "r₀ large" statement of that chapter holds for r₀ ≥ R₀,
   among them lem:iv2-2-3. Each bound depends on "the constant c of lem:iv2-2-1". The first step of the proof of
   lem:iv2-2-3 applies prop:iv-4-1 on Ω′ = Ω⁺₁ ∩ {ρ_I > c/4} with δ = c/8, and prop:iv-4-1 needs Ω′ ⊂ {ρ ≤ ρ₁(δ)},
   so it needs r₀ ≥ 1/ρ₁(c/8). R₀ therefore depends on c (that is, on c_ext).
2. Chapter 38, 46:275–281: r_ext ≥ R_0, r_1 := 2r_ext ≥ R_6; then ν, R_ν; R_8 ≥ max(2r_1, 8, 5R₁); T″.
3. 46:288–292: c ≤ min(c_ext, 1/R_9) with R_9 ≥ max(R_5, 4R₁, 4C″); then the cover 𝒮, 𝔒 (lem:s27-cover).
4. 46:657–658: R_K := max r on 𝔒 (𝔒 reaches |x| up to about (T″ + r_1)/c, so R_K ≥ r_1); c_♮ ≤ min(c/4, 4/(R_K + 2)),
   small for prop:iv1-2-2. Hence c_♮ < 4/r_1: c_♮ is fixed after r_1 and is smaller than 4/r_1.

The old (ii) ran "the first step of lem:iv2-2-3 ... unchanged" on Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} ∩ {ρ′_I > c_♮/4}. Read at
the threshold c_♮/4, prop:iv-4-1 with δ of the order of c_♮ needs r_1 ≥ 1/ρ₁(c_♮/C), a bound fixed after r_1: circular.
Read at c_ext (the only reading R₀ licenses), it covers only {ρ_I > c_ext/4}, and the band
{c_♮/4 < ρ′_I} ∩ {ρ_I ≤ c_ext/4} receives no H^(k+4,a₀)_b bound from (ii) as written. So the gap is real. It is not
fatal: the bound on the band is already produced elsewhere in the same proof (Step 3 near ℐ⁺) and only had to be
re-cited, which is why m and not M. The old sentence at 46:288 ("nothing chosen before it depends on" c, read as the
constant of lem:iv2-2-1) was false as written, since R_0 and r_ext depend on lem:iv2-2-1's c; alone it would be n.
I agree with X-OPEN's grades.

A second route exists and would also have avoided the circularity: the "Every c < c_♯" gluing that Chapter 37 already
uses (45:456ff, and for prop:iv1-2-2), which covers {x_I > c_k/2} by prop:iv-4-1 where ρ is small and by the standard
estimate on the compact rest, with no condition on r. X-OPEN's re-citation is shorter and needs no new argument; I
prefer it.

## 2. The repair

**XOPEN-1 (46:288–292).** Names c_ext as the constant of lem:iv2-2-1 with which R_0 was fixed, says R_0 and r_ext
depend on it, and that the Chapter 37 steps on Ω_(ext,r_1) are taken with it; then c ∈ (0, min(c_ext, 1/R_9)]. Correct.
"Nothing chosen before depends on this c" is now true: c enters lem:s27-cover and sec:iv3-1 (through c_♮ ≤ c/4 and
R_K), both after. lem:iv2-1-1 is stated for every c ∈ (0, ½] and r₀ ≥ R₀ (45:878); see note N2 for why its (a) needs no
c-dependent radius.

**XOPEN-2 (46:707–708).** Steps on Ω_(ext,r_1) ∩ {t_IVP ≥ 0} "taken with c_ext as their c (r_1 ≥ R_0)". Correct:
r_1 = 2r_ext ≥ 2R_0, so every "r₀ large" statement of Chapter 37 holds at r₀ = r_1 with c = c_ext.

**XOPEN-3 (46:635).** "Let c_♮ ∈ (0, c/4] and r_ext large" becomes "(r_ext as above)". Harmless and correct: nothing in
lem:iv3-1-1 uses largeness of r_ext. (c) uses r ≥ R_9 ≥ 4C″; (b) uses c_♮ small and r_c ≥ 1/c_♮ ≥ 4/c ≥ 4R_9;
(a) uses |x| ≥ 1/c_♮ on {ρ′_I = c_♮} ∩ 𝒟 (N2).

**XOPEN-4 (46:732–740), the two points.**

(a) *ρ′_I and ρ_I in one chart, translated in t.* ρ_I = (2 − x¹)/|x| and ρ′_I = (T″ − x¹)/|x| (46:284), so
ρ′_I − ρ_I = (T″ − 2)/|x|, and with ρ₀ρ_I = 1/|x| this is (T″ − 2)ρ₀ρ_I. T″ − 2 ≥ (T̂ + 3)/C_♭ > 0 (46:281). On
Ω_(ext,r_1), x¹ ≤ C″ − r_1 (proof of lem:iv2-1-1 (b)), so ρ₀ = 1/(2 − x¹) ≤ 1/(r_1 + 2 − C″) is bounded. Hence
ρ_I = ρ′_I/(1 + (T″ − 2)ρ₀) ≥ ρ′_I/C with C independent of c_♮, and ρ′_I > c_♮/4 gives ρ_I > c_♮/C. Correct.

(b) *Edge-b and b agree where x_I is bounded below.* 𝒱_(e,b) is spanned by X₀, X_I, x_IΘ and 𝒱_b by X₀, X_I, Θ
(45:172–178); where x_I = ρ_I^(1/2) ≥ (c_♮/C)^(1/2), Θ = x_I⁻¹ · x_IΘ with x_I⁻¹ smooth and bounded with all b-derivatives,
so Diff¹_(e,b) · Diff^(k+3)_b = Diff^(k+4)_b there and H^((1;k+3))_(e,b;b) = H^(k+4)_b with equivalent norms; the two
weights (a₀, 2γ₀) at ℐ⁺ differ there by a power of ρ_I bounded above and below. The constants depend on c_♮, as the
text says. Correct.

*Step 3 gives exactly what is re-cited.* Step 3 of the proof of thm:iv2-2-4 sets α_I := γ₀ and m = k + 3 and runs
lem:iv2-2-3; its *The estimate* bullet bounds u₁ in H^(k+4,a₀)_b(Ω′), Ω′ = Ω⁺₁ ∩ {ρ_I > c/4} (first step of
lem:iv2-2-3, u₁ = u there), and u₂ := u − χ_c u₁ = u − χ̂_c(ρ_I)u in H^((1;k+3),(a₀,2γ₀))_(e,b;b)(Ω_c), with right side
C(N_(k+4) + |h|_(k+6)N_5). Ω⁺₁ = Ω⁺ ∩ {τ′ ≥ 1/16} (45:1077) is Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} at r₀ = r_1, and
Ω_c = Ω⁺ ∩ {ρ_I < c} (45:902) lies in Ω⁺₁ as the chapter uses it. Taken at c = c_ext, these are exactly the two sets
and bounds that (ii) names.

*The band is covered.* (ii)'s region is Ω_(ext,r_1) ∩ {τ′ ≥ 1/16} ∩ {ρ′_I > c_♮/4} ⊂ {ρ_I > c_♮/C}. Cover it by
{ρ_I > c_ext/4} (first bound) and {c_♮/C < ρ_I < c_ext} ⊂ Ω_(c_ext) (second bound). On ρ_I ≤ c_ext/4, χ̂_(c_ext) = 0,
so u₂ = u on the band; on the overlap {c_ext/4 < ρ_I < c_ext} both bounds hold. Integer-order b-Sobolev norms on a
union are bounded by the sum over an open cover, so u ∈ H^(k+4,a₀)_b on (ii)'s region with right side
C(N_(k+4) + |h|_(k+6)N_5), C depending on c_♮. The k-independent low-order terms enter as in *The estimate* of
thm:iv2-2-4. Covered.

*Nothing depends on c_♮ before it is fixed.* The new (ii) uses only Step 3 at c_ext (fixed with R_0, before r_ext),
the identity (a) (T″ fixed before c), and (b) (a constant depending on c_♮, allowed, since C in thm:iv3-2-1 already
depends on c_♮ through prop:iv1-2-2 on Ω^♮_(c_♮)). The closing sentence of (ii), that the first step of lem:iv2-2-3
is not taken with c_♮ in place of c and why, is accurate and keeps the reader from re-introducing the loop.

*The rest of the proof still reads.* (iii) (46:770–774) takes "(ii): on Ω_(ext,r_1) by its first part", which is the
bound just established; the derivative count (d = 4: data at k + 4, Step 3 at m = k + 3) is unchanged, so the
statement's H^(k+d) and the tame term |h|_(k+6)N_5 stand. Q and its compactness (46:721–747) do not involve the change.

**c_ext used consistently.** Explicit in 46:288–292, 708 and 733–735. Elsewhere Chapter 37 is cited for the forward
problem on Ω_(ext,r_1) with no c written, which is Chapter 37's own c, that is c_ext: 46:856–857 (uniqueness in
thm:iv3-2-2), 48:184–189, 65:876–879. Each is correct as it stands (N1). No passage takes Chapter 38's lowered c into a
Chapter 37 step: Chapter 38's c appears only in lem:s27-cover, sec:iv3-1, c_♮ ≤ c/4 and 48:61, each about the cover.

**The new range of c is compatible with every later use.** The range keeps c ≤ ½ and c ≤ 1/R_9; c ≤ c_ext only
restricts it, and the old text's "Fix c as in lem:iv2-2-1 ... decreasing c" already meant it. No use needs c bounded
below: lem:s27-cover (c) uses ρ′_I ≥ c on 𝔒 and |x| ≤ (T″ + r_1 + 2 − C″)/c, a bound on a compact set fixed after c;
lem:iv3-1-1 (b) uses c ≤ 1/R_9; c_♮ ≤ c/4; 48:61 takes "the same ... c" as a definition of the cover. Compatible.

**House rules.** New lines at most 117 code points (lint reads 121 as the limit; apply_all reports none over 120);
no wrapped line of XOPEN-1..4 begins with a forbidden character or with a number and a full stop (first characters
"[", "Ω", "d", "s", "S", "e", "ρ", "c", "p"); no file or program names, no process words; labels and notation kept.

## 3. Every use of thm:iv3-2-1 and lem:iv3-1-1, with a verdict

| Site | Use | Verdict |
|---|---|---|
| 46:369, 382 | sec:s27-local: the compact set Q of the proof is of the first kind | stands; Q is untouched by the repair |
| 46:659–669 | c_♮, Ω^♮_(c_♮), Σ_in, Σ_fin through lem:iv3-1-1 (a), (c) | stands; XOPEN-3 removes only an unused condition |
| 46:695–804 | thm:iv3-2-1 and its proof (XOPEN-2, XOPEN-4) | repaired; checked in section 2 |
| 46:744, 746, 772 | proof of thm:iv3-2-1 citing lem:iv3-1-1 (Q, curves) | stands |
| 46:806, 830 | thm:iv3-2-2 cites thm:iv3-2-1 for the linear step | stands; statement-only use |
| 46:843–857 | uniqueness through thm:iv3-2-1's clause and lem:iv2-2-2/2-3 forward parts | stands; c_ext implicit (N1) |
| 46:867, 870 | cor:iv3-2-3 | stands; statement-only use |
| 46:1222–1230 | smooth dependence on (S, S⁰): thm:iv3-2-1 for ḣ, and "for L̄ with the same proof" | stands; the repaired (ii) runs Step 3 of thm:iv2-2-4 for L̄ at c_ext, as the uniqueness of thm:iv2-2-4 and thm:iv3-2-2 already runs Chapter 37 for the averaged operator; constants depend on L̄ only through the same uniform bounds |
| 48:13 | Chapter 39 overview | stands |
| 48:61 | "the same r_1, R_8, R_9, c, T″ and ρ′_I" | stands; c is Chapter 38's lowered c, which the cover needs |
| 48:184–189 | forward part via thm:iv3-2-1 at h = 0; agreement with the exterior solution | stands; c_ext implicit (N1) |
| 48:209, 219, 437, 466 | statement-only uses of the estimate | stand |
| 65:856, 880, 882 | prop:gd-r4-2 steps 4–5: Steps 1–3 of thm:iv2-2-4 at □, then thm:iv3-2-1 at □ with c_1 for c_♮ | stand; under XOPEN-4, step 5's (ii) draws on step 4's Step 3 output at Chapter 37's c, which step 4 supplies; "every condition on c_♮ ... an upper bound" stays true, as the repair adds none (N3) |
| 71:5468, 5492–5499, 5564, 5652 | spaces on 𝒟⁺ and Ω_(ext,r_ext) | stand; r_ext unchanged, only its dependence named |
| 71:5538, 5606 | eq:iv2-2-3 of thm:iv3-2-1 at h = 0 and at order n | stand; the derivative count is unchanged |
| 00-front.md, 03-theorems.md, 90-scope.md | no citation of thm:iv3-2-1, lem:iv3-1-1, c_♮, r_ext or c_ext | nothing to check |

## 4. Findings and grades

- **F1 (m, agreed with X-OPEN; repaired by XOPEN-1..4).** Step (ii) of the proof of thm:iv3-2-1 fixed a radius after
  a constant it depended on, and left the band c_♮/4 < ρ′_I, ρ_I ≤ c/4 without its H^(k+4) bound as written.
- **F2 (n, agreed; repaired by XOPEN-1).** 46:288's "nothing chosen before depends on" c was false for lem:iv2-2-1's c.
- **N1 (n, no change needed).** Where Chapter 37's lemmas are cited on Ω_(ext,r_1) without a c (46:856, 48:188,
  65:876–879), the c is Chapter 37's own, c_ext, as XOPEN-1 now states for every such step ("the steps ... taken below
  on Ω_(ext,r_1) are taken with it"). A reader could add "(with c_ext)" at each for emphasis; not needed.
- **N2 (n, pre-existing, no change needed).** 45:123 lists lem:iv2-1-1 (a) among the statements whose radius depends on
  c, and its proof says "for |x| large". The bound is in fact uniform in c: on Ω⁺, x¹ ≤ C″ − r₀, so on {ρ_I = c} ∩ Ω⁺,
  |x| ≥ (r₀ + 2 − C″)/c, and the O(|x|⁻²) correction is at most Cc²/r₀² against the margin c(2 − c). The same holds
  in the translated chart at c_♮ (|x| ≥ 1/c_♮ on {ρ′_I = c_♮} ∩ 𝒟). So XOPEN-1's appeal to lem:iv2-1-1 "for every
  c ∈ (0, ½] and r₀ ≥ R_0" is sound.
- **N3 (n, pre-existing, outside the unit).** prop:gd-r4-2 step 4 runs lem:iv2-2-3 at □ near ℐ⁺ "by 2", where 2's
  absorption is "for c small"; that this c can be Chapter 37's c rests on the every-c gluing of prop:iv1-2-2. Not
  touched by XOPEN-1..4, and consistent with them.
- **N4 (n, editorial).** The letter c is reused locally as a level or a small constant at 46:1128–1166, 1261, 1490 and
  elsewhere; with c_ext and c both named at 46:288 a reader may pause there. Pre-existing; no patch proposed.
- **N5 (n).** thm:iv3-2-1's "C depending on k, α_0, ℓ^♭_I, the parameters and the bound on h" now also depends on c_♮
  through (ii); it already did through prop:iv1-2-2 on Ω^♮_(c_♮), and c_♮ is one of the construction's parameters.

No finding needs a new argument; nothing is graded REPAIR NEEDED.

## 5. Checks run

All under `$S/fullread/R-XOPEN1/`; nothing written in the repository; `$S/merge/check.sh` not used.

1. `sh $S/merge/run_trial22.sh $S/fullread/R-XOPEN1/base`: 80 lists, 460 applied, 0 conflicts, 2 skipped ids; new
   lines over 120: none.
2. `checks/run_checks.sh` (rebuilds `base`, copies it to `checks/tree-base/chapters` beside copies of assemble.py,
   lint.py, STYLE.md, OUTLINE.md from the edition, and runs both): `python3 assemble.py --check` gives "labels 5511,
   computations cited 0, problems 0"; `python3 lint.py --chapters` gives "62 file(s), 5511 label(s) defined, 0 hit(s)".
   Output in `checks/run_checks.log`.
3. `checks/uses.txt`: every citation of thm:iv3-2-1 and lem:iv3-1-1 by file and line; counts in 00-front, 03-theorems,
   90-scope (0, 0, 0); uses of c_ext, c_♮, r_ext, R_9 outside Chapter 38; code-point length and first character of
   every line XOPEN-1..4 write (maxima 114, 117, 61, 116).
4. md5 of `xopen-item1.json` and X-OPEN's `REPORT.md` against the brief: both match.
5. By reading: the order of constants (section 1); the identity and bound of point (a); the edge-b/b comparison of
   point (b); that Step 3's *The estimate* bullet yields the two re-cited bounds on Ω⁺₁ ∩ {ρ_I > c/4} and Ω_c; the
   cover of (ii)'s region; lem:iv2-1-1 (a)'s uniformity in c (N2); every use in section 3.

## 6. Confidence

High that the circularity was real and that XOPEN-1..4 close it without a new gap (the identity and the edge-b/b
comparison are elementary, and Step 3's output is printed in thm:iv2-2-4's own estimate). Fairly high (not complete)
on the later uses: I read each citing passage and its constants, but checked Chapters 65 and 71 only at the sites
that cite thm:iv3-2-1, lem:iv3-1-1 or the Chapter 38 constants, not their whole arguments.
