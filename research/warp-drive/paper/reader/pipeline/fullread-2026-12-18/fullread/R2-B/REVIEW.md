# Second reading, batch B: RR34 and RR01

Written 2026-12-18, 06:21 UTC, by the second reader of batch B. All line numbers refer to P/chapters as it stood
at the time of reading. Each chapter's md5 matches the one the referees read, among them 60-settling-proof
b3b16d7f, 61-after-shell 6b91dd76, 62-interior ea14d88b, 09-past-construction bace2395 and 85-equality-edge
8e28ca86.

- **RR34: CONFIRMED WITH CHANGES.** The referee's five patches are kept unchanged and one own patch (two hunks) is
  added.
- **RR01: CONFIRMED WITH CHANGES.** The referee's ten patches are kept unchanged and two own patches are added.

There is no M finding in either unit, and no finding is refuted.

---

## RR34 (Ch 41: 60-settling-proof, 61-after-shell, 62-interior)

### Per-finding verdicts

**RR34m1 (m), the matrix's columns should be its rows: CONFIRMED, and the grade and the repair are right.**

61-after-shell:56 identifies S³ with SU(2) through "the columns of the matrix" and then treats the diagonal U(1)
action as a right action with a left-invariant generator.

- **Columns reading.** The pairs become the matrix [[z1, z2], [−z̄2, z̄1]]. Right multiplication by
  diag(e^{it}, e^{−it}) then sends (z1, z2) to (e^{it}z1, e^{−it}z2), which is the anti-diagonal action. The
  diagonal action is left multiplication, and its generator M⁻¹(iτ3)M is not constant in the left-invariant frame.
- **Rows reading.** The first column is (z1, z2). The diagonal action is a right action, and its generator iτ3 is
  constant, which is what the step uses.

I checked both readings by complex arithmetic at random points (own check 1), and the referee's c1 agrees. The
proposition, its identities and the conclusion B ≡ 0 are unchanged, so the grade is m. The one-word patch "rows"
is correct.

**RR34m2 (m), C_1 is independent of a only if r_χ ≥ 1: CONFIRMED, and the grade and the repair are right.**

At 61:241–248 the tail integral is bounded by C²Ξ²·2π²·r_χ^{2(ℓ0−a)}/(2(a−ℓ0)), and 61:173 claims a constant
independent of a. That holds only for r_χ ≥ 1, and nothing in the text forces it:

- r_χ is taken ≥ max(R₃, 4R_i);
- R₃ comes from lem:iii-b-3-7 (30:839);
- R_gl and R_i come from prop:vii-2-2 and cor:vii-2-3 (47:739, 47:817);
- none of these carries a lower bound.

Own check 2 computes (a−ℓ0) times the integral at r_χ = 1/2. For a = 4, 6, 10, 20 and 40 it is 1, 16, 4.1e3,
4.29e9 and 4.72e21. It stays at most 1/2 for r_χ ≥ 1, and with ⟨r⟩ in place of r the integral is at most
1/(2ℓ0) + 1/(2(a−ℓ0)).

The repair takes r_χ ≥ max(R₃, 4R_i, 1) and adds "As r_χ ≥ 1, the right side is at most C²Ξ²π²/(a − ℓ0)". It is
correct, since 2π²/(2(a−ℓ0)) = π²/(a−ℓ0).

Every other use of r_χ only asks it to be large, so raising it to at least 1 costs nothing:

- def:after-shell-statement (R ≥ 2r_χ);
- prop:after-shell-outside (r_2 = 2r_χ, R_ob ≥ 4r_2);
- lem:after-shell-charges (R_λ ≥ max(r_χ, R_F, 1), 61:532);
- prop:after-shell-gluing (data on {r > max(R_F, r_χ)});
- cor:after-shell-glued-norm (61:642–643).

The uses of C_1 at 61:14, 239, 254, 669 and 685 keep their form. The statement holds after the repair, so the
grade is m.

**RR34n1 (n), r_q(V) is r_q(v_end): CONFIRMED.**

sec:domain defines r_q as a function of v (02:241), and 02:98 makes μ constant from v_end on. So r_q(V) =
r_q(v_end) = q_end, which is what 61:104 and 61:121–122 need. The patch is correct and changes nothing else.
80-two-dusts writes r_q(μ) under its own convention, which is a separate chapter and is not touched.

### Own finding

**RR34-r2-1 (n): λ_1 in Ch 41 names three thresholds, so one sentence refers to itself.**

In 60-settling-proof, λ_1 names three things:

- the threshold of thm:settling-precise (60:69–70, 248–253, 299);
- the threshold of lem:vii-1-1 (60:174);
- the threshold of the energy bound in that lemma's proof (60:183–184).

So 60:248, "Take λ_1 > 0 so small that [[lem:vii-1-1]] and [[cor:vii-2-3]] apply for λ ≤ λ_1", defines λ_1 in
terms of itself. 62:144–145 already calls lem:vii-1-1's threshold λ_J "to keep it apart from the threshold λ1 of
[[thm:settling]]".

The patch renames the lemma's threshold, and the one in its proof, to λ_J. The lemma's threshold is the
energy-bound threshold, so the proof's use matches. 62:145 then names a symbol that exists, and 60:248 becomes a
genuine condition on the settling threshold. The two hunks are in patches.final.json.

### Local look

Within 20 lines of 61:56, 61:104–122, 61:173 and 61:241–248, and in the statements cited there, I found nothing
else wrong:

- prop:after-shell-outside, lem:after-shell-charges, prop:after-shell-gluing and cor:after-shell-glued-norm;
- def:s11-b-analysis (30:1124), whose b-density weights agree with def:after-shell-norm;
- thm:settling (ii) at 03:302, which is stated without symmetry, so no G-invariance is needed there.

### Checks run

- **Referee's checks, all rerun.** They all pass: c1 in 4 s, c2 in 2 s, c3 in 0.8 s, c4 in 1.8 s, c5 in 1.8 s.
- **c1** tests what it claims, and its part (a) could fail, because it asserts that the columns reading gives
  e^{−it}z2.
- **c3** reproduces ϰ(5/2,7/2) = 7.65459651e-4 and ϰ(7/2,7/2) = 1.73688454e-3. These feed a numerical remark that
  no proof uses.
- **c4** includes some assertions that are true by construction (for example Fr(1,320)**2 == e), so part of it
  cannot fail. It is not load-bearing.
- **c5** checks the Ricci formula for a generic 2×2 h, and could fail.
- **m2 and n1** carry no script, since their evidence is elementary. Own checks 1 and 2 cover m1 and m2.
- **Patches.** Each old text occurs once, no new line is over 120 characters, the new text holds no file name,
  program name or code, and every [[...]] reference resolves.
- **Application.** The patches were applied to temporary copies of P: the referee's 5 and the final 7 separately,
  and together with RR01's final 12. Each time, assemble.py --check reported labels 5511 and problems 0, and
  lint.py --chapters reported 62 files and 0 hits. The unpatched copy gives the same.
- **Tools.** Python 3.13.18, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0, and the paper's own assemble.py
  (with --check only) and lint.py. The own checks are in R2-B/checks/ (applycheck, r2b_checks, make_final).

---

## RR01 (thm:main and the front: 00-front, 03-theorems)

### Per-finding verdicts

**RR01-m1 (m), item 6 of thm:main claims a zero on every column that reaches across √μ: CONFIRMED.**

03-theorems:35–37 states "exactly one within C λ of √μ(v) on the columns that reach across it". prop:one-zero
(03:80–87) proves existence only on columns with √μ(v) ≤ v − τ0 − δ1, and its proof (08:255–280) sets δ1 := δ. On
a column whose top lies less than about C′λ above √μ, the zero can lie beyond the top. So the item is false as
written.

Read strictly, a false headline claim is M. Item 6 cites prop:one-zero, though, which carries the exact
condition, and nothing downstream uses more than that proposition gives, so m is the fair grade.

The uses all go through prop:one-zero, and the repair, which adds the δ1 condition, weakens none of them:

- 03:153, 03:175 and 03:193;
- prop:past-items (09:630), whose part (a) is "the conclusions of prop:one-zero hold";
- 84:234, the equality case, handled separately.

84:218 shows that existence also holds on columns reaching past √μ + C_hλ, so a repair stated in that form would
also be possible. The referee's repair is the conservative one: it matches the cited proposition word for word.

**RR01-n1 (n), λ1 = min(1, δ0)/10 clashes with the settling threshold λ1: CONFIRMED.**

eq:lambda-one (05:17) defines λ1 := min(1, δ0)/10, and it is used at:

- 05:70, 86 and 88;
- 06:23;
- 09:72–73 and 100;
- 85:2099 and 2125.

The settling threshold is also written λ1, at 01:149 and 151, 03:290–291 and 369–370, and in 61, 62, 63, 71 and
90. 03:42 already calls the first constant λ_Ω.

All nine patches are correct. Each old text occurs once. The arithmetic is unchanged (λ/(b−a) ≤ 1/20 and
6λ ≤ 3/5), and 05:17 keeps its column alignment.

Own check 4 confirms the rename is complete:

- the 35 "λ1" left in the combined copy all lie in the settling chapters (01, 03, 61, 62, 63, 71, 90);
- eq:lambda-one is defined once;
- λ_Ω appears 5, 1, 3 and 2 times in 05, 06, 09 and 85.

Out-of-unit sites:

- the patches touch 09 (RR02's unit) and 85 (RR53's);
- no other unit's patch touches the same text.

**Conflict with PUB-FRONT m4.** The publication audit's m4 (S/pubaudit/PUB-FRONT.md, fixed copy
S/pubaudit/front/03-theorems.md:42–44) adds the parenthetical "(written λ1 in [[eq:lambda-one]], and not the
threshold λ1 of [[thm:settling]]; …)". That text becomes false once RR01-n1 is applied, so only one of the two can
go in. I recommend RR01-n1 and dropping m4's parenthetical.

RR01-m1 and the own patch RR01-r2-1 both apply to PUB-FRONT's fixed copies as well:

- the fixed 03 leaves 35–37 alone;
- the fixed 00 leaves the abstract sentence whole, and the old text occurs there once.

### Own findings

**RR01-r2-1 (n): the abstract makes the same overclaim as item 6.**

00-front:21–22 says the expansion "has one zero on each column crossing the horizon, converging to it at O(λ)". It
needs the same margin as item 6. The patch reads: "has one zero on each column that crosses the horizon by a fixed
margin, converging to the horizon at O(λ)". "It" becomes "the horizon" so that it cannot be read as the margin.

The patch spreads the sentence over three lines so that no line exceeds 120 characters. The result is
lint-clean.

**RR01-r2-2 (n), outside the unit (Ch 52, 82-vlasov:1438, RR46's unit): the text uses a λ1 no one defines there.**

"for λ ≤ λ1 the terms λ[h] change them by at most half" uses a threshold that the chapter does not define. It
needs λ small against the bounds of [h], so it is neither eq:lambda-one nor the settling threshold. After RR01-n1
it would read as the settling threshold. The patch says "for λ small enough", and RR46 should look at it.

**Noted without a patch (outside the unit, RR02's).** 08-horizon-mass:7 says the expansion "has exactly one zero
on each column, close to √μ ([[prop:one-zero]])". This is the same overclaim with no margin at all, and it is left
to RR02.

### Local look

I read 03:15–110, items 1–7 of thm:main, and the following:

- prop:boundary-spacelike;
- rem:envelope-regularity (8π⁴/27);
- δ0 = q0 − a;
- prop:one-zero and its proof (08:255–280).

Nothing else is wrong in those lines.

### Checks run

- **Referee's checks, all rerun.** All eight report ALL OK: c0 0.1 s, c1 70 s, c2 7 s, c3 0.1 s, c4 114 s, c5 7 s,
  c6 3.4 s, c7 3.4 s. The outputs (R2-B/out_c*.txt) are identical to the referee's .out files, apart from one
  extra exit line in c1's.
- **c0** is a genuine reference check.
- **c1** uses an orbit metric with g_ty = g_xy = 0, so it is a partial test. The identity is tensorial, so this
  does not weaken the conclusion.
- **c3** hard-codes D_NM, so it checks only the arithmetic built on it. It prints s0 without asserting it, and it
  evaluates the bracket by mpmath quadrature at 50 digits.
- **c2 and c4–c7** are exact symbolic computations with generic functions, and could fail.
- **Network.** During one run the proxy logged a refused connection to arxiv.org. No referee script contains
  http, urllib, requests or socket, so the connection did not come from these checks.
- **Patches.** Each old text occurs once, no new line is over 120 characters, no new text holds a name or code,
  and every reference resolves.
- **Application.** The referee's 10, the final 12, and the combined set of 19 were each applied to temporary
  copies. Each time, assemble.py --check reported problems 0 and lint.py --chapters reported 0 hits.
- **Own check 4** (the λ1 sweep) passes on the combined copy. Its negative controls fail as they should: on the
  RR34-only copy λ1 is still in 05, and on the copy with only the referee's RR01 patches it is still at 82:1438.
- **Tools.** The same as for RR34.

---

## Files

- S/fullread/RR34/patches.final.json has 7 entries: RR34m1, RR34m2 ×2, RR34n1 ×2, and RR34-r2-1 ×2.
- S/fullread/RR01/patches.final.json has 12 entries: RR01-m1, RR01-n1 ×9, RR01-r2-1 and RR01-r2-2.
- S/fullread/R2-B/combined.final.json holds both lists, 19 entries, and applies cleanly as one set.
- No REPAIR NEEDED item; every repair fits in a patch.
