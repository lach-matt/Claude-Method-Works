# R2-W — second reading, batch W

| unit | chapter | verdict |
|---|---|---|
| RR35 | Ch 44, 63-own-data.md | **CONFIRMED WITH CHANGES** |

Every finding of RR35 stands at its grade. patches.final.json keeps n1 and n2 as they are. It keeps m1's site, with the
repair reworded. It adds one patch that completes m1 (RR35-r2-1) and one new n (RR35-r2-2).

Times (date -u): start Fri Dec 18 07:32:32 UTC 2026; review finished Fri Dec 18 08:05 UTC 2026.

---

## RR35 — Ch 44, 63-own-data.md

**Files read (md5).**

| file | md5 | what |
|---|---|---|
| fullread/BRIEF-RR2.md | aa9d85e75675496d48db9b5e0c1b4ddc | all |
| fullread/RR35/FINDINGS.md | 48f8de7010d58ca1333774ecb7cd2777 | all |
| fullread/RR35/patches.json | 87d2ed15a822b041c1959140890312ea | all |
| fullread/RR35/checks/*.py | — | all six read; five run (see Checks) |
| pubaudit/front-c/63-own-data.md (the copy the merge patches) | 0f41e26007a50bf0d9975f81eef768b3 | 1–80, 108–219, 330–410, 1020–1100, 1400–1850, 1975–2034 |
| P/chapters/63-own-data.md (repository) | 2bd560af0194b8699f05a6fc017404a6 | diffed against front-c: they differ only at lines 18 and 22 |
| P/chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 | 45–60 (the only other citation of rem:own-tail-bump) |
| P/lint.py, P/assemble.py | 1700b950…, d959d1a0… | the headers, the line-length rule and the wrapped-line rule |

Line numbers below are those of the front-c copy. Before line 1817 they equal the repository's, since the two files
differ only inside lines 18 and 22.

### RR35-m1 (m), 1670–1671 — CONFIRMED; grade m right; repair correct but reworded and completed

**The error.** k_J := ⌊(J − 7)/2⌋ (line 1553), and J ≥ 2k1 + 7 (lines 1028, 1551). At J = 2k1 + 7 and J = 2k1 + 8,
k_J = k1, so "k1 − 2 ≤ k_J − 3" is false. At J = 2k1 + 9, k_J = k1 + 1 and it holds.

I recounted the derivative orders of eq:own-pointwise (lines 1443–1444):
- ∂Γ^β h_R with |β| ≤ k1 − 3, and ∂∂Γ^β h_R with |β| ≤ k1 − 4, have order k1 − 2;
- Γ^β h_R with |β| ≤ k1 − 3 has order k1 − 3.

Convergence is in C^(k_J−3) (lines 1553, 1664–1667). So for these two values of J, the top-order bounds do not pass to
g^(J) as written.

**Claim (i) — CONFIRMED.**
- Line 1663 gives a C^(k_J−2) bound on 𝔇, uniform in T. It comes from the analogues of eq:own-pointwise at order k_J
  for |β| ≤ k_J − 3 (lines 1659–1661) and the expression of ∂_i through Z, ∂_t and Ω_ij (line 1661). Each term then has
  order at most k_J − 2.
- The bounds of order k_J − 2 therefore hold almost everywhere in the limit. The derivatives of order k_J − 2 of the
  g_T are bounded uniformly in T, so they converge weak-* in L^∞_loc to the a.e. derivatives of the limit. The set
  {F : |F(x)| ≤ B(x) a.e.} is convex and weak-* closed whenever B is continuous, and the right sides of
  eq:own-pointwise are continuous.
- So the bounds hold a.e., for any norm on the components.

**Claim (ii) — CONFIRMED.** Of eq:own-pointwise, the proof of lem:own-two-continuations uses only the bounds with
|β| = 0:
- |∂∂H| at line 1759;
- |∂h_R| at line 1766;
- |H| ≤ 1/50 at line 1770;
- the decay of ξ at spatial infinity at line 1772;
- the first-order coefficients |∂g| at line 1760, and the kernels at line 1791.

All are of order ≤ 2 ≤ k_J − 3, so they hold everywhere. I also checked the other consumers of the limits:
- prop:own-vacuum (ii) uses eq:own-pointwise only for the g_T, which are smooth.
- prop:own-vacuum (iii) needs only C² convergence (line 1734).
- prop:own-uniqueness (line 1831) and the proof of thm:own-data (1) (line 2006) use the final, smooth g.
- The only consumer of eq:own-pointwise for g^(J) at J ∈ {2k1 + 7, 2k1 + 8} is lem:cutoff-independence (lines
  1811–1817), through lem:own-two-continuations.

**Claim (iii) — CONFIRMED.** The final g equals g^(J′) for every J′. At J′ ≥ 2k1 + 9, k1 − 2 ≤ k_J′ − 3, so the bounds
hold everywhere for g. This is the statement of thm:own-continuation (line 1556). There is no circularity: independence
needs only (ii).

**Grade.** m is right. No statement fails. lem:cutoff-independence's description of g^(J) ("satisfying eq:own-pointwise
with ε_B", line 1813) is true only a.e. at the top order, but its conclusion stands by (ii).

**The repair — correct, with two changes.**

(1) *Wording of the new text at 1670–1671.*
- "the parts with |β| = 0, all that [[lem:own-two-continuations]] uses of g" is too broad. That lemma also uses g's
  energies (line 1809: "of g the bounds [[eq:own-pointwise]] and its energies"). It now reads "the bounds with |β| = 0,
  the only ones that [[lem:own-two-continuations]] uses".
- "those of order at most k_J − 3 converge, and those of order k_J − 2 … satisfy it" mixed derivatives with bounds. It
  now speaks of the bounds on those derivatives.
- The mathematics is the referee's.

(2) *Completion: RR35-r2-1, at line 1817.* lem:own-two-continuations states the full eq:own-pointwise as a hypothesis
(line 1742). The proof of lem:cutoff-independence asserts that g^(J) "satisfies the hypotheses … as k_J − 3 ≥ 5", and
that reason concerns only C⁵. A reader who checks that lemma alone does not meet Step 5's parenthesis, so the
qualification is added at that point. This is one sentence.

**The alternative.** The referee's alternative, J ≥ 2k1 + 9 wherever 2k1 + 7 is written, also works: the truncation's J
is bounded above nowhere. The J := d_1 + 10 at lines 1994 and 2017 is a different J, in part (2) of the proof of
thm:own-data. It would touch ten sites (1028, 1506, 1551, 1560, 1622, 1673, 1677, 1710, 1811, 1815). I did not adopt
it; the local repair is sound.

### RR35-n1 (n), 395 — CONFIRMED; patch kept as is

B_3 = −1 (line 367), and B_4 = 2 + max(0, 1) = 3, while B_3 + 3 = 2. For J ≥ 4, B_J + 1 = 3J − 8 ≥ J − 2, which is
equivalent to J ≥ 3. So B_(J+1) = B_J + 3 and B_J = 3J − 9 for J ≥ 4.

eq:own-poly is stated for J ≥ 4 (line 354), and the G_k orders do not use the false equality. The grade n is defensible.
The false step is the base step of a recursion whose conclusion is right in the stated range.

The patch states exactly this and changes nothing else. Its G_(J+1) sentence is unchanged apart from the reflow.

### RR35-n2 (n), 195 — CONFIRMED; nothing uses the range as a bound over all ω; patch kept as is

**Independent check.** env(2 + u) = cos⁴(πu/3), so e^(−2iω) ê(ω) = ∫_(−3/2)^(3/2) cos⁴(πu/3) cos(ωu) du. I derived a
closed form by hand:

    sin(3ω/2) [3/(4ω) − ω/(ω² − b) + ω/(4(ω² − 4b))],     b = 4π²/9.

It agrees with direct quadrature to 4 × 10⁻³⁴ at ω = 3, 10, 37, 160, 320.

| quantity | value |
|---|---|
| \|ê\|ω⁵ at ω = 10, 20, 40, 80, 160, 320 | 47.614, 60.311, 17.839, 33.630, 54.622, 35.567 |
| over the integers 10–320 | minimum 0.255 (ω = 111), maximum 60.438 (ω = 22) |
| integers outside [17, 61] | 58 of 311 |
| sign changes of e^(−2iω)ê in [10, 320] | 148 |

These match the referee's figures. The expansion gives |ê(ω)|ω⁵ = (16π⁴/27)|sin(3ω/2)|(1 + O(ω⁻²)), and
16π⁴/27 = 57.724, checked at ω = 10³ and 10⁴. So |ê|ω⁵ is bounded and does not tend to 0, with infimum 0. The
remark's conclusion, "a_1 of order λ⁶ rather than O(λ^∞)", is true in the limsup sense over all ω.

**Downstream uses.** rem:own-tail-bump is cited only at 03-theorems.md:53 (rem:envelope-regularity). That citation
concerns the sin⁴ envelope's regularity, C³ and not C⁴, and not the range. The remark itself says no proof uses the
values. The grade stays n.

The patch, "lies between 17 and 61 at ω = 10, 20, 40, …, 320", is correct. Its reflow changes nothing else.

### Own findings

**RR35-r2-1 — completes m1**, at line 1817; no separate grade. See m1, change (2). The new text:

> *Proof.* Let a_0 ∈ (0, ½). g := g^(J) satisfies the hypotheses of [[lem:own-two-continuations]] on g, as k_J − 3 ≥ 5;
> when k_J = k1, the bounds of [[eq:own-pointwise]] on derivatives of order k_J − 2 hold only almost everywhere (Step 5
> of the proof of [[thm:own-continuation]]), but the proof of that lemma uses only the bounds with |β| = 0 of
> [[eq:own-pointwise]], which hold everywhere.

The first version ended with a line starting "|β| = 0". The paper's lint ("wrapped line starts with a Markdown marker")
and the coordinator's trial merge flagged it. It is rewrapped as above, and lint passes (see Patches).

**RR35-r2-2 (n), 1653–1656: ϑ depends on T̃.** Line 1653 defines ϑ(T) := C(𝔈(T̃) + 𝔉_(k1)(T̃, T) + (∫ κ_Σ)²). That
expression depends on the earlier start T̃. ϑ is then used as a function of one variable:
- "uniformly in T̃ < T" at line 1656;
- ϑ(max(T_n, T̃_n)) at line 1665;
- E_σ[Γ^α h_R^(J)] ≤ C ϑ(σ) at line 1671.

The bounds the text gives next yield a majorant free of T̃. They are:
- the cap C(λ, J)|T̃|^(2a−6) ≤ C(λ, J)|T|^(2a−6), as |T̃| > |T| and 2a − 6 < 0;
- the flux C(λ)|T|^(2a−7) ≤ C(λ)|T|^(2a−6), as |T| ≥ 1 (T ≤ T_0 ≤ −1, def:cutoff-truncation);
- the residual (C λ |T|^(a−3))².

So ϑ(T) := C(λ, J)|T|^(2a−6) works, and the patch sets it so. Nothing that uses ϑ changes. This is a notational slip,
not a gap: n.

**Also looked at and found right.** Within twenty lines of 1670 and in the statements m1 cites:
- Step 4's J ≥ 2k + 7 for k ≤ k_J;
- k_J − 3 ≥ 5 (k_J ≥ k1 ≥ 8);
- the ∂_i identity of line 1661;
- the Cauchy estimate on 𝔇 at line 1665 (factor |T″| from integrating over t̃);
- 𝔈_k ≤ C_k(λ, J) for k ≤ k_J by lower semicontinuity (weak limits; not affected by m1);
- "Taking J := max(2k1 + 7, 2k + 7)" at line 1677;
- lem:own-two-continuations' kernel exponents (min(3, a + ½), 2 + 2a_0, 3/2 + a_0, all > 1);
- lem:cutoff-independence's hypotheses on g′ (lines 1818–1823);
- prop:own-uniqueness.

### Patches

For every entry of patches.final.json (md5 9fa567badf1f84b7775b1fc64e1d23c8):
- the old text occurs exactly once in the front-c copy, and also exactly once in the repository copy;
- every new line is at most 118 code points (the paper's own lint allows 121);
- no new line trips any of the paper's FORBIDDEN patterns, which I read from lint.py's source and applied to the new
  text;
- no new wrapped line starts with +, *, >, #, =, |, - or "N.";
- every [[…]] label resolves to a {#…} definition in the chapters.

| id | old in front-c / repo | max new line | labels |
|---|---|---|---|
| RR35-m1 | 1 / 1 | 116 | eq:own-pointwise, lem:own-two-continuations |
| RR35-n1 | 1 / 1 | 118 | — |
| RR35-n2 | 1 / 1 | 117 | — |
| RR35-r2-1 | 1 / 1 | 117 | lem:own-two-continuations, eq:own-pointwise, thm:own-continuation |
| RR35-r2-2 | 1 / 1 | 116 | lem:own-n-data |

None touches lines 18 or 22, the publication audit's corrections. Applied in order to front-c, the patches give 6 hunks
(−10/+18 lines), and the result has md5 1ae056d3be84ca1ca806fb31b809dfe8. A copy is in
R2-W/checks-RR35/63-own-data.patched.md.

**assemble.py --check and lint.py --chapters**, run on temporary copies of P (chapters/, assemble.py, lint.py,
OUTLINE.md, STYLE.md), never on P:

| copy | assemble --check | lint --chapters |
|---|---|---|
| front-c, unpatched (baseline) | 5511 labels, 0 problems | 0 hits |
| front-c + the referee's patches.json | 5511 labels, 0 problems | 0 hits |
| front-c + patches.final.json, first version | 0 problems | 1 hit (line 1825, wrapped "\|β\|"); rewrapped |
| front-c + patches.final.json, final | 5511 labels, 0 problems | 0 hits |

### Checks

**Run, and what each tests.**
- **tail_bump.py — tests n2.** It evaluates |ê|ω⁵ over the integers and a 0.1 grid, so it would catch a false range.
  Its closed form is checked against quadrature (9 × 10⁻²⁷). Its bump-envelope part reproduces the remark's other
  figures: 0.296855 to 3.37548 × 10⁻⁸; the ratio 3.09 × 10⁻⁴ < 4⁻⁵; zeros 3.33103, 5.92565, 8.39923, 10.8119, with
  spacings 2.60, 2.47, 2.41.
  - The zero search finds sign changes on a 0.1 grid, so two zeros closer than 0.1 could hide. With spacings near 2.5
    this is not a practical concern, but it is not a proof of "first zeros".
  - My independent sin4_closed.py (hand-derived closed form; quadrature cross-check) agrees to every printed digit.
- **orders.py (3) — tests n1.** It iterates the text's recursion from B_3 = −1. It would catch a wrong closed form or a
  wrong base, and it does catch the false "B_4 = B_3 + 3". It tests the recursion's arithmetic, not its derivation,
  which the finding does not claim.
  - Parts (1), (2) and (4) back the "checked and found right" list: K* first entry maximal; the interpolation identity;
    the k_P counts. All passed.
- **m1 has no script.** Its evidence is the floor computation, which I redid by hand above. None is needed.
- **margins.py.** All lem:own-margins constants hold as stated: 0.023154 ≤ 0.0232, 0.451961 ≤ 0.4520,
  −0.485539 < −0.485, 0.586022 ≤ 0.59. These are exact or 50-digit checks.
- **hyper_bounds.py.** Max ratio 0.7165 ≤ 1. Derivative factors settle at 1, 0.4998, 0.1665, 0.04154 (→ 1, ½, ⅙,
  1/24). Gauss's second summation agrees to 10⁻¹⁴⁶.
  - Its docstring says 40 digits, but it runs at 150 (FINDINGS says 150). This is cosmetic.
  - The energy bound is checked on a y-grid, which is numerical support and not a proof. That is all FINDINGS claims.
- **wave_ops.py.** Exit 0 (07:57:34 to 08:04:35).
  - eq:own-box-p holds for l ≤ 4 and four values of p, and the self-similar bracket for l ≤ 4 and three values of p.
    Each is checked at one generic sample point, which is strong evidence and not a symbolic proof.
  - The ₂F₁ coefficient ratio equals eq:cutoff-weight-recursion exactly (sympy).
  - The flat recursion's (q − 1)(q − 3) holds.
  - ₂F₁ solves the bracket equation on [0, 3/2], with residual 1.1 × 10⁻³⁶.
  - None of this concerns a finding; it backs FINDINGS' "checked and found right".

**Tools.** Python 3.13.18, mpmath 1.3.0, sympy 1.14.0. The paper's assemble.py and lint.py were run with python3 -I in
the temporary copies. Every job ran at nice 19, single-threaded, under ulimit -v 2500000, one at a time.

**My scripts** (in R2-W/checks-RR35/):
- sin4_closed.py — n2, independent;
- build_final.py — builds and validates patches.final.json, with a negative control for the line-start marker check;
  it also prepares the temporary copies.
- Outputs: hyper_bounds.out, wave_ops.out.

