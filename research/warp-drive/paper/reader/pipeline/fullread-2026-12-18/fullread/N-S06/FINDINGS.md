# N-S06: Chapter 16, Step 6, and the region below t_* = 1

**Verdict: the gap is real. Grade m.** A repair is written: 11 patches, 10 in Chapter 16 and 1 consistency line in
Chapter 19. No theorem statement changes, and Chapter 49's count stands. The repair is not "REPAIR NEEDED": it uses
the extension lemma the paper already has (lem:ii-e-1-2), as Chapter 17 does, and each site needs only a few
sentences. Confidence: about 90 % that the point is real, about 85 % that the repair is complete and correct.

The base was built with `sh $S/merge/run.sh $N/base`: 78 lists, 446 applied, 0 conflicts. Chapter 16's md5 in the
base is 0bd0f43b…, the same as before `xopen-rename.json` was added to run.sh. The line numbers below are those of the
base.

## 1. What prop:ii-d-3-6 needs, and where, at t_(*,−) = ½

In the base, Step 6 of sec:ii-d-5 (line 1101) and Step 6 of sec:ii-d1-7 (line 1689) both apply prop:ii-d-3-6 with
t_(*,−) := ½. The proposition (lines 519–565) and its proof use the following.

* **Kernels.** By (2), the kernels lie in K × K, where K is a compact neighbourhood of cl(ℐ⁺ ∩ {t_* ≥ 0}). Near ℐ⁺
  this reaches t_* ∈ [0, 1).
* **The commutant.** ψ_− = η_t((t^♭ − t_(*,−) + ⅜)/λ) with λ ≤ ⅛ is non-zero for
  t^♭ > t_(*,−) − ⅜ − λ/2 ≥ 1/16. So supp Ψ, near R = ∂R_(ℐ⁺,out), covers ℐ⁺ ∩ {1/16 ≤ t_* < 1} (over ℐ⁺,
  t^♭ = t_*).
* **The operator.** The pattern of sec:ii-d-2 (eq:ii-d-3-1, lem:ii-d-2-1 to lem:ii-d-2-3) needs the conjugated L″,
  built from P, as an operator on the kernels' support. It also needs the symbol identity on supp ǎ. But P is in
  Diff²(Ω°; E) (def:ii-c-3-3), and Ω = {t_* ≥ 1}. Near ℐ⁺, below t_* = 1, no P is given. The repaired (P2) at line
  1052 says so itself: "near ℐ⁺ also Ω, where P is not given".
* **The extension.** P^ext (lem:ii-e-1-2) exists only on {r ≥ r^♯} ∩ {t_* ≥ ½}. Its subprincipal margin
  Re_(h_I) p_1 ≥ p̄_1 − 2δ′ holds only for t_* ∈ [1 − η_0, 1], by its (iii), with η_0 small and unspecified, ≤ ½.
* **The threshold.** Q_ε ≥ 12δ′ at R (line 539) uses an h_I with Re_(h_I) p_1 ≥ p̄_1 − δ′ on cl(ℐ⁺ ∩ Ω) only
  (lines 532–535). It also uses eq:ii-b-7-4, lem:ii-c-4-1 and lem:ii-d-3-4, all stated near ℐ⁺ ∩ Ω. On
  R ∩ {1/16 ≤ t_* < 1} there is no p_1 to bound, and for t_* < ½ not even P^ext.

So at t_(*,−) = ½ the step applies the proposition where its operator and its threshold are not given. With
t_(*,−) − ½ > 1 instead, everything would lie in Ω. But then B is elliptic only on R ∩ {t^♭ ≥ t_(*,−)} with
t_(*,−) > 3/2, and the e_− term lies on R at t^♭ ≈ t_(*,−) − ⅜ > 1, where u need not vanish. Step 1 explicitly leaves
R to Step 6, so nothing else controls that term. The step therefore needs t_(*,−) near 1, and the proposition must
reach slightly below t_* = 1. This is the gap.

## 2. Does u = 0 on {t^♭ < 1} save the step by itself?

No, not as written. The a priori term e_− must sit where u = 0, that is at t^♭ < 1, because it lies on R and only
this estimate controls R. supp Ψ runs in time from the e_− transition up to ι⁺, so it must straddle {t^♭ = 1} near R.

On the part straddling, at t^♭ ∈ (1 − η, 1], the proof needs two things:

* an operator, to form [L″, Ǎ];
* the threshold Q_ε > 0 on supp Ψ, so that −Ψ²Q_ε = −b*b.

u = 0 removes the need for the operator only on pieces at a positive distance below t^♭ = 1. There, a symbol term can
be quantised with a kernel in {t^♭ < 1}² and dropped against u. The text does not make that split. Even with it, an
operator with the margin is still needed on a collar below t_* = 1, which is exactly lem:ii-e-1-2 (iii).

So u = 0 makes the repair cheap, but it does not make the original text correct. As written, the proof of
prop:ii-d-3-6 at t_(*,−) = ½ invokes L″ and p_1 on ℐ⁺ ∩ {1/16 ≤ t_* < 1}.

## 3. Grade

**m.** The conclusion of Step 6, and hence thm:ii-d-1-2 and thm:ii-d1-1-1, is true, and it can be recovered with tools
the paper already has. The same device is used in Chapter 17, in lem:ii-e-3-3 (a) at T_0 = 1. It is more than an n,
because the step applies a proposition outside the domain of the operator it is about, and it uses a threshold where
no margin is given. It is not an M: no statement changes and no new idea is needed.

## 4. The repair: patches.json (ids N-S06-1 to N-S06-11)

The route is the one the brief suggests. A gap scale ω_0 ∈ (0, 1] is added to prop:ii-d-3-6, which scales the gaps
½, ⅜, ¼, ⅛ (of λ) to ω_0/2, 3ω_0/8, ω_0/4, ω_0/8; ω_0 = 1 is the old statement. One condition is added:

> t_(*,−) − ω_0/2 > 1 − η_0, with η_0 ∈ (0, ½] such that lem:ii-e-1-2 (iii) holds for the proof's h_I, and P read as
> P^ext below t_* = 1.

Both Step 6s then take t_(*,−) := 1 and ω_0 := η_0/2. The patches, all in 25-s06-regularity.md except N-S06-11:

| Patch | Site | Change |
|---|---|---|
| N-S06-1 | statement of prop:ii-d-3-6 | Adds ω_0, the condition, and one sentence on why they differ from [Hin26c, Proposition 7.9]. |
| N-S06-2 | proof, first paragraph | (a) Below t_* = 1 the operator is P^ext. By lem:ii-e-1-2 (iii) it has the normal form eq:ii-e-1-1, which at bounded times is lem:ii-c-3-4's (proof of lem:ii-e-1-1). By its (ii), P^ext − P_0 is bounded by P − P_0. So eq:ii-b-7-4, lem:ii-c-4-1 and lem:ii-d-3-4 hold for P^ext there. (b) h_I is the h_I of eq:ii-e-1-2 for this δ′, so Re_(h_I) p_1 ≥ p̄_1 − 2δ′ on [1 − η_0, 1]. (c) Q_ε ≥ 4(p̄_1 − 2δ′ − ½ − α_I) = 8δ′ =: 2c at R over {t_* ≥ 1 − η_0}, and ≥ 12δ′ over Ω. (d) supp Ψ ⊂ {t^♭ ≥ t_(*,−) − 7ω_0/16}, which is inside {t_* > 1 − η_0}, and K ⊂ {t_* > 1 − η_0}, as (2) allows. |
| N-S06-3, N-S06-4 | proof, second paragraph | The same text with the gaps scaled. Adds that below t_* = 1 the sign of 𝖧t^♭ is not used; the e_− term is already handled "whatever its sign", with C_t. |
| N-S06-5 | paragraph after the proof | "In both uses below, t_(*,−) = 1 and ω_0 = η_0/2". The commutant lies in {t^♭ ≥ 1 − 7η_0/32}: over Ω_* above 1, and in the collar below. The e_−-set lies in {t^♭ ≤ 1 − 3η_0/16}. Its part of E is quantised with kernel within η_0/32 of the diagonal in t_*; the change is of order −∞ and is absorbed by ‖χ̃u‖. With K close to ℐ⁺ at these times (\|t^♭ − t_*\| < η_0/32), the kernel lies in {t_* < 1 − η_0/8}² ⊂ {t^♭ < 1}², where u = 0. This also makes precise what Chapter 17 (lem:ii-e-3-3 (b), line 764) cites as "as is done for E after prop:ii-d-3-6". |
| N-S06-6 | Step 6 of sec:ii-d-5 | t_(*,−) := 1, ω_0 := η_0/2. The orders are continued below t_* = 1 as in (P2); P^ext u = Pu (P2). B is elliptic on R ∩ {t^♭ ≥ 1}, all of R over Ω_*. A point of E over (ℐ⁺)° lies in {t_* < 1}, where u = 0, or its curve reaches {t_* = 1}. V_(I,out) is a neighbourhood of R ∩ {t^♭ ≥ 1}. |
| N-S06-7 | remark on (4) in the b-regular inductions (lines 1286–1291) | "t_(*,−) is arbitrary there" is false now. It becomes: t_(*,−) may be lowered by less than the room the condition leaves, 3η_0/4 in Step 6 of sec:ii-d1-7, with kδ′ below that room. |
| N-S06-8 | proof of prop:ii-d1-3-2 | lem:ii-d1-3-1 holds for P^ext below t_* = 1. The proof of its (b) uses only lem:ii-c-3-4's normal form with (d_0; k) coefficients, which P^ext has at t_* ∈ [½, 1] by lem:ii-e-1-2 (ii) and (iii), as in lem:ii-e-4-2. |
| N-S06-9 | Step 6 of sec:ii-d1-7 | The same choices. (4) gives WF′(E) ∩ R ⊂ {t^♭ ≤ 1 − η_0/8}, where u = 0. V_(I,out) is a neighbourhood of R ∩ {t^♭ ≥ 1}. |
| N-S06-10 | sec:s06-remarks (1) | "t_(*,−) − ¼" becomes "t_(*,−) − ω_0/4" (n), with the lines rewrapped. |
| N-S06-11 | 28-s09-forward.md, proof of lem:ii-f1-2-1 (b) | The prop:ii-d-3-6 clause now also records "≥ 8δ′_I with 2δ′_I below t_* = 1, where it uses P^ext" (n). |

### Hypotheses, constants and the order of choices

**Admissibility of the new choice.** With t_(*,−) = 1 and ω_0 = η_0/2: ω_0 ∈ (0, ¼] ⊂ (0, 1], and
t_(*,−) − ω_0/2 = 1 − η_0/4 > 1 − η_0. The supports then satisfy, for λ ≤ ω_0/8:

| Set | Lies in | Why it is enough |
|---|---|---|
| supp Ψ | t^♭ ≥ 1 − 7η_0/32 | inside the margin [1 − η_0, 1] and inside {t_* > ½} |
| set of φ_E | t^♭ ≥ 1 − 15η_0/64 | above t_(*,−) − ω_0/2, so (1) holds |
| that set, where it meets R | t^♭ ≤ 1 − 3η_0/16 − λ/8 | below 1 − η_0/8, so (4) holds and Γ is missed |
| e_− kernel | {t_* < 1 − η_0/8}² | inside {t^♭ < 1}² |

**Constants chosen after it.** λ, 𝔐_Σ, 𝔐_R, 𝔐, U_0 ⊂ U, and c = 4δ′ (it was 6δ′) are all chosen inside the proof,
after ω_0. η_0 depends only on P, α_I and h_I, which are fixed before Step 6. V_(I,out) comes from Step 6, and the
Conclusion's 𝒱_out is chosen inside it, as before. Step 1 holds for every 𝒱_out, with C depending on it. In the
b-regular inductions, δ′ is chosen after k with kδ′ < 3η_0/4. No new dependency loop arises.

**Circularity.** lem:ii-e-1-2, eq:ii-e-1-1/lem:ii-e-1-1 and eq:ii-e-1-2 use no result of Chapter 16. Seeley's operator
(lem:ii-e-1-3 (b)) uses lem:ii-a-7-1, lem:ii-a-7-3 and lem:ii-c-3-2. sec:ii-e-1-3 cites the proof of prop:ii-d-3-6 only
as the model of the same construction. C-NS04 had already checked (P2)'s forward reference in the same way.

**Uniformity in P.** The new margin is that of P^ext, and P^ext − P_0 is controlled by P − P_0 (lem:ii-e-1-2 (ii)).
How the constants depend on the data at ℐ⁺ is settled by Chapter 19, lem:ii-f1-2-1. Its (a) already states the margin
for P^ext on [1 − η_0, 1], with h_S and δ_S. With (h_S, δ_S) the repaired proof runs verbatim, at 12δ_S on the collar
too. N-S06-11 records the 8δ′_I case in that lemma's list.

**Notation.** η_0 is the collar width of lem:ii-e-1-2, as in Chapters 17 and 19. Chapter 16 also uses η_0 as a local
constant inside the proof of prop:ii-d-4-2 (lines 699–707). The scopes do not meet, but an editor may want to rename
one of them. ω_0 is new to Chapter 16 and is used as in Chapter 17's prop:ii-e-3-2.

## 5. Every later use, with a verdict

| Use | Verdict |
|---|---|
| sec:ii-d-5, Step 6 and Conclusion ("𝒱_out inside V_(I,out)"; points over supp χ ⊂ {t^♭ > 2}) | Holds as repaired. V_(I,out) ⊃ R over Ω_*. |
| sec:ii-d-5, Uniformity paragraph (lists prop:ii-d-3-6) | Holds, by lem:ii-e-1-2 (ii) for P^ext and Chapter 19 lem:ii-f1-2-1 for the margins. No text change. |
| sec:ii-d1-7, Step 6 and Conclusion; (R_k); remark lines 1286–1291 | Hold as repaired (N-S06-7, -8, -9). |
| Ch16 line 311, pattern (6) ("the part of R named there") | Unaffected. |
| rem:ii-d-3-7, first-order perturbations | Unaffected. The thresholds are read at R, and the margin argument is the same. |
| lem:ii-d1-2-5, systems ("with the fibre inner product h used there") | Unaffected. The coupling has the same p_1; for P^ext, (C) is supplied by N-S06-8. |
| sec:s06-remarks (1) | Updated (N-S06-10). The rest is true as printed. |
| Ch17 line 20, line 566 and line 838 ("the paragraph after prop:ii-d-3-6", on 𝖧t^♭ = t_*ξ̂ < 0) | That text is kept verbatim. Unaffected. |
| Ch17 line 127 (h_I "as in … the proof of prop:ii-d-3-6"), line 529, line 587 (χ̃), line 609 (η_t), line 621, line 626, line 656 | Unaffected. η_t, χ̃, the threshold computation and the localisers are unchanged. |
| Ch17 line 764 ("as is done for E after prop:ii-d-3-6") | Better supported: the repaired paragraph now does exactly that, quantising within η_0/32 of the diagonal in t_*. |
| Ch19 (vi), line 631, and line 635: P^ε_+ at R_(ℐ⁺,out), u = 0 on {t_* < τ_0⁻¹}, τ_0 small | ω_0 = 1 is allowed. t_(*,−) sits near τ_0⁻¹ ≥ 2, so the condition t_(*,−) − ½ > 1 − η_0 holds trivially. Unaffected by this repair. Whether P^ε_+ is defined on its kernels' region is outside this brief and was not examined. |
| Ch19 lem:ii-f1-2-1 (b), line 1009 | Updated (N-S06-11, n). Its conclusion holds, because (a) already covers P^ext on [1 − η_0, 1]. |
| Ch19 line 1856 (ψ_− of the proof, functions of t^♭ with bounded derivatives) | Unaffected. In the collar t^♭ is given by the same formula (lem:ii-e-1-2 (iv)). |
| 38-s19-forward-cone.md line 1035, citing prop:ii-d-3-5 to prop:ii-d-3-6 as tools | Unaffected. |
| Ch49 (71), (R) at line 1146 | prop:ii-d-3-6 stays at constant (s, s_0) with increment 1. P^ext's coefficients are in the same C^((d_0;k)) class by Seeley (lem:ii-e-1-2 (ii)). |
| Ch49 (71), (G) at line 1157 | The orders (−10, −13) at ∂R_(ℐ⁺,out) are unchanged, with increment 0. |
| Ch49 (71), (I) and (Tm) | The commuted systems for P^ext have Q_ij of the same class (N-S06-8). |
| Ch49 (71), the count | No new site and no new increment. lem:ii-e-1-2 is an explicit extension, like the Seeley extensions Ch49 lists as non-sites, and (Sl) already uses P^ext. D_0 ≤ 𝔐(100) + 4 = 20,104 and d = 20,180 stand. |

The time-localised route (Chapter 17's prop:ii-e-3-2 on R_[1−, 2], with prop:ii-d-3-6 at t_(*,−) = 2) was considered
and not taken. It would move Step 6 into (Sl) with increment 2 and add a site to Ch49's (G), which is a larger change
for the same result.

## 6. Checks (checks/, all under N-S06; `sh checks/run_check.sh`, overall PASS)

1. **Apply to a copy of the base** (`apply_patches.py`). Result: 11 applied, 0 conflicts, 0 house-rule hits. Every new
   line is at most 120 characters. No wrapped line begins with | = - + * > or "N.". No file or program names appear.
   The one line over 120 characters inside a patch is the unchanged display line of eq:ii-d-3-9, which is 121
   characters in the base too.
2. **Through the merge's own apply_all.py**, with run.sh's lists and patches.json as the last --extra. Result: 79
   lists, 457 applied, 0 conflicts, and "new lines >120: []". The result is identical, file for file, to (1).
3. **assemble.py --check and lint.py --chapters** in N-S06/tree, which holds copies of assemble.py, lint.py, STYLE.md
   and OUTLINE.md beside chapters/:
   * the patched tree reports "labels 5511, computations cited 0, problems 0" and "62 file(s), 5511 label(s), 0 hit(s)";
   * the unpatched base, in N-S06/tree-base, gives the same.
4. **Negative controls.** Each control must fail, and each does:

   | Control | What it does | Result |
   |---|---|---|
   | NC1 | re-applies the patches to the patched text | 11 of 11 conflict, rc 11 |
   | NC2 | breaks [[prop:ii-d-3-6]] in the new Step 6 | lint 1 hit, assemble 1 problem, rc 1 each |
   | NC3 | gives the rule checker a 121-character line, wrapped lines starting "- " and "3. ", and a file name | all 4 caught, rc 4 |

5. **Residue check.** None of these remains in the patched Chapter 16: "t_(*,−) := ½", "t_(*,−) ≤ ½", "⅜",
   "t_(*,−) − ½", "t_(*,−) − ¼", "{t^♭ ≥ ½}", "{t^♭ ≤ ½}", "λ ∈ (0, ⅛]". All of them occur in the base, so the check
   is not vacuous.
6. **gaps.py, the arithmetic of section 4**, in exact rationals:
   * The general claims hold at 13,464 grid points and the use claims at 192 points, with 0 failures.
   * Three negative controls fail as they must. The text as printed (t_(*,−) = ½, ω_0 = 1) has its commutant reach
     t^♭ = 1/16. The unscaled choice (t_(*,−) = 1, ω_0 = 1) reaches 9/16. The choice inside Ω (t_(*,−) = 2) has B
     miss R ∩ {1 ≤ t^♭ < 2}, and its e_− set lies at t^♭ ∈ [49/32, 103/64], where u need not vanish. The first two fail
     for every η_0 ≤ ½.
7. **The repository's reader tree** has 0 changed paths (git status).

## 7. Files

* `N-S06/patches.json`, built by `checks/make_patches.py`, which cuts each old text from the base by line range and
  asserts its ends.
* `N-S06/checks/`: make_patches.py, apply_patches.py, gaps.py, run_check.sh, their logs (apply.log, merge.log,
  tree*.out, nc*.log/out, gaps.out, run_check.log), and base-vs-patched.diff.
* md5s are in `checks/MD5SUMS`. The patched chapters are `work/25-s06-regularity.md` (a2a954fb…) and
  `work/28-s09-forward.md` (4c9b1c59…).
* base/, work/, merged/, tree/, tree-base/, nc1/ and nc2/ are regenerated scratch: `run.sh` builds the first, and
  `run_check.sh` the rest.
