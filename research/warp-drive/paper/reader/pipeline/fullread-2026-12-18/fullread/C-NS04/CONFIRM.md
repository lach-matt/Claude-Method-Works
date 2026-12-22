# C-NS04: confirmation of the final repair set for N-S04-M1

Confirming reader, the last step of writer (W-NS04), reader (R-W-NS04), fix and confirm. The finding is in Chapter 14
(23-s04-compactified), with sites in Chapters 16 (25-s06), 17 (26-s07), 19 (28-s09) and 49 (71-explicit-constants).

Inputs checked against the brief: R-W-NS04/REVIEW.md md5 239d8e5c4cfa1c60e59bab7c3fd0da89 and
R-W-NS04/patches.final.json md5 167e31968006e2d0925aa2bd956cb2d1. Both match.

The merged text was built with `sh $S/merge/run_trial18.sh $S/fullread/C-NS04/base`. That script gained
`rr32-note.json` (46-s27-nonlinear.md only) while this pass was running, so I rebuilt the base with the current script.
The result: 78 lists, 398 applied, 0 conflicts, 2 skipped ids, no new line over 120. Every line number below is
in that merged text (base/, or work/ where the amended set moves lines).

## Verdicts

| Item | Verdict | Grade of what was found | Confidence |
|---|---|---|---|
| R-W-NS04-1 (proof of prop:ii-a-9-9, s04) | **CONFIRMED** | none | 95 % |
| R-W-NS04-2 (sec:ii-d-5 (P2), s06) | **CONFIRMED** | two n notes, no patch | 90 % |
| R-W-NS04-3 (slab orders on r-slabs, s07) | **CONFIRMED WITH CHANGES** | C-NS04-2 (n) | 90 % |
| The set of 20 | **CONFIRMED WITH CHANGES** | C-NS04-1 (n), C-NS04-2 (n); no M, no REPAIR NEEDED | 90 % |

The changed set is `patches.final.json` beside this file: 21 patches, in this order:
- W-NS04-1..17, R-W-NS04-1 and R-W-NS04-2 verbatim;
- **C-NS04-1** added after R-W-NS04-1;
- **R-W-NS04-3**, its id kept and its `new` amended.

It replaces R-W-NS04's set.

## 1. The three additions

### R-W-NS04-1 (s04:2832–2834): CONFIRMED

The text: "U ⊂ Ell(G) a neighbourhood of T with 𝖧𝗌 ≤ 0 on U, or, in the second form, at the points of Char(L) in U. Apply
(O) to U …".

- **Mathematics.** Under the second form of (B), U := 𝒩 ∩ Ell(G) has the property stated. (O) at s04:2410–2427
  already carries "or at the points of Char(L) in U", so the hypothesis (O) receives is exactly what U supplies.
- **The systems L^((k)).** The proof applies (O) to the systems L^((k)). Their principal symbol is ℓ Id, so Char and
  𝖧 are those of L, and the second form transfers unchanged.
- **Reading.** "in the second form" refers to (B) of the theorem, as at the other sites. The sentence parses and
  reads correctly in its paragraph.

### R-W-NS04-2 (s06:1052–1057): CONFIRMED

**Mathematics.**
- **P is not given there.** P ∈ Diff²(Ω°; E) (def:ii-c-3-3, s05:1036–1038), and Ω_* ⊂ Ω ⊂ M ⊂ {r ≥ r_0}. Away from
  ℐ⁺, {t_*^♭ = 1} lies in Ω°. Near ℐ⁺, t^♭ tends to t_*, so a neighbourhood of a segment crossing {t_*^♭ = 1}
  leaves Ω. The added "near ℐ⁺ also Ω, where P is not given" is right.
- **P^ext u = Pu.** P^ext is a differential operator on {r ≥ r^♯, t_* ≥ 1/2} with P^ext = P on Ω (lem:ii-e-1-2 (i),
  s07:155ff.), and u is supported in Ω_* ⊂ Ω, so P^ext u = Pu.
- **t^♭ decreases backward.** dt^♭ is past timelike on Ω⁻_*, and the collar {1 − η_0 ≤ t^♭ ≤ 1} lies in
  {t_* > 1/2}, which is P^ext's domain (lem:ii-e-1-2 (iv)). So t^♭ decreases along the backward flow on ∂Σ⁺, and
  the segment neighbourhoods stay where P^ext is defined.
- **The orders.** Chapter 16's orders are "admissible … produced by prop:ii-c-5-1" (thm:ii-d-1-2), so eq:ii-c-5-3 is
  indeed "their own formula", and 𝗌 + 1 has the same form. *The order on the extension region* (s07:676–690) gives the
  sign of (P1) for the continued orders on {t_* ≥ 1/2} outside Ω_*.

**Non-circularity (the brief's test): confirmed.** Nothing Chapter 17 proves about P^ext rests on a Chapter 16 result
that uses (P2).
- lem:ii-e-1-2 uses:
  - lem:ii-c-3-2 and def:ii-c-3-3;
  - Seeley's extension E_0 (proof of lem:ii-e-1-3 (b));
  - sec:ii-e-1-5, (H6) and [Hin26c].
- The inner product in eq:ii-e-1-2 is built "as in lem:ii-c-2-5 (and the proof of prop:ii-d-3-6)". That is a
  construction, used only for (iii). prop:ii-d-3-6 is in sec:ii-d-3 and does not use (P2).
- The extension paragraph uses prop:ii-c-5-1 (2), eq:ii-c-5-3, sec:ii-c-5-2, lem:ii-c-5-3, lem:ii-c-5-4 and
  lem:ii-e-1-2 (ii). Its mentions of lem:ii-e-3-3, prop:ii-e-3-4, prop:ii-e-4-3, prop:ii-e-4-4 and thm:ii-e-6-1 only
  say where the extension is used.
- Within Chapter 16, (P2) is used only in sec:ii-d-5 and in the b-regular proof, where "(P2), (P3) are unchanged"
  carries it.

**Reading.** The added text is four sentences inside the (P2) item, which then runs into "(P3) *Dynamics.*" It reads
correctly. "its (iv)" refers to lem:ii-e-1-2, the nearest lemma named.

**n notes (no patch):**
- **The decrease at ℐ⁺ itself.** (iv) gives the decrease of t^♭ in the collar. At ℐ⁺ it follows from the normal form
  (iii) and the first row of the dynamics table rather than from (iv) alone. A reader who checks is not misled.
- **Decreasing ε_ι.** The sentence relies on the extension paragraph's "after decreasing ε_ι". That is legitimate,
  since any smaller ε_ι serves in sec:ii-c-5-2's construction (C_ιδ = 1/4, so (C_ιε_ιδ)⁻¹ = 4/ε_ι).

### R-W-NS04-3 (s07:1260–1263): CONFIRMED WITH CHANGES (C-NS04-2, n)

**The first sentence** ("… on ∂Σ^± over it and near its initial faces, across which the backward curves of
lem:ii-e-5-3 leave it") is correct.
- The backward curves of lem:ii-e-5-3 leave the r-slab across {r = b} or {t^♭ = T_0}. These are the initial faces
  named at s07:1171–1172 (r = b and t^♭ = T_0). lem:ii-e-5-2 gives 𝖧r ≤ −c on ∂Σ⁺.
- The sign is needed on a neighbourhood of those faces, because the propagation boxes reach past them.

**Vacuity for the orders the paper constructs: confirmed**, under the paper's own small-ε_I (large-R₂) convention.
- In eq:ii-c-5-3 (s05:1257) the χ_ι term is supported in {r > 1/(ε_ιδ)}, and 1/(ε_ιδ) > r_h + 1 > r^♮ + δ_♮
  (s05:1252).
- ψ₀(x_I) = 0 where x_I ≥ ε_I, that is for r ≤ t_*ε_I⁻². On an r-slab that holds once ε_I² ≤ 1/(2(r^♮ + δ_♮)),
  which ε_I⁻² ≥ R₂ with R₂ "large" provides (s05:507, 981, 1201). The extension paragraph uses the same convention
  ("s_in … over {r^♯ ≤ r ≤ r_0}").
- So the constructed orders are the constant s_in on and near every r-slab, and the clause costs them nothing. It is
  needed for general slab orders: the comparison remark (s07:1451–1453) and thm:ii-e-6-1 (C).

**The second sentence, C-NS04-2 (n): it misses part of the r-slabs.** As printed it reads "… slab orders on the
r-slabs inside Ω_*, by prop:ii-c-5-1 (2), and below {t^♭ = 1} by *The order on the extension region* in
sec:ii-e-3-2".
- An r-slab is {t^♭ ≥ T_0, a ≤ r ≤ b} with r^♯ ≤ a (s07:1167–1169), and r^♯ < r_0.
- Its part {t^♭ ≥ 1, r^♯ ≤ r < r_0} is outside M, hence outside Ω_*, and it is not below {t^♭ = 1}. Neither source
  is cited for it.
- That part is used:
  - prop:ii-e-5-4, Step 1 of (ii), takes Ω^♯ := Ω^K_([a−δ_1,b]) (s07:1331);
  - thm:ii-e-6-1 (C) takes Ω^K_([r_0,r^♮]) (s07:1498), and its induction takes Ω″ := Ω^K_([a−δ_1,b]) (s07:1412);
  - (K) of lem:s07-extension allows r^♯ < c (s07:994).
- The extension paragraph covers all of "{t_* ≥ 1/2} outside Ω_*", including that part (s07:686–687: "… over
  {r^♯ ≤ r ≤ r_0} …"). Every r-slab and the neighbourhood of its faces lies in {t_* ≥ 1/2}, since
  t_* ≥ t^♭ ≥ 1 − η_0 ≥ 1/2.

So the repair is in the citation, not the mathematics. The amended `new` keeps the first sentence unchanged. Printed,
it reads:

```
A **slab order on an r-slab** is 𝗌 ∈ C^∞(^(e3b)S*M) with ±𝖧𝗌 ≤ 0 on ∂Σ^± over it and near its initial
faces, across which the backward curves of [[lem:ii-e-5-3]] leave it. Admissible order functions are slab orders on
the r-slabs, by [[prop:ii-c-5-1]] (2) over Ω_* and by *The order on the extension region* in [[sec:ii-e-3-2]] over
{t_* ≥ 1/2} outside Ω_*; so are constants.
```

It also removes a misreading of "the r-slabs inside Ω_*" as "those r-slabs that lie inside Ω_*". No r-slab with
T_0 < 1 does.

## 2. Every site of the 20 patches, re-read as printed

All twenty apply once at their turn. The trip points the brief lists were checked at each site.

**Chapter 14, W-NS04-1..9 and R-W-NS04-1: no trip points except C-NS04-1.**
- *The second form* (s04:2241–2302) re-derives correctly:
  - 𝖧 = ρ_∞⁻¹H_(ℓ_∞) − mℓ_∞ρ_∞⁻²H_(ρ_∞) is ρ_∞^(m−1)H_ℓ;
  - the coefficient bound gives |dℓ_∞| ≥ c_ℓ;
  - the retraction exp(−sℓ_∞𝖵) moves at speed ≤ Cη_ℓ/c_ℓ < d_ℓ;
  - Hadamard's lemma gives F = f_− + g̃ℓ_∞ with f_− ≤ 0 on K_3;
  - the extra term 2ǎ_ε²g̃ℓ_∞ log ρ_∞⁻¹ enters with the right sign, and μℓ_∞ = ρℓ;
  - υ, q_ε and Υ_ε have the orders −1 + δ, 2𝗌 − m + δ and 2𝗌 + δ;
  - the modified (iii) of lem:ii-a1-4-1 holds, and the perturbation clause with c_ℓ/2 and η_ℓ/2 holds.
- **Symbols.** ℓ_∞, 𝖵, υ, Υ_ε, g̃, f_−, K_3, c_ℓ, η_ℓ, d_ℓ, C_ρ, 𝒩, ψ_ℓ and q_ε occur only in the second-form
  paragraphs and in *The index* of thm:ii-a1-5-4. No symbol is used before it is defined, and none clashes within the
  chapter.
- **n, no patch:**
  - F also names a face in lem:ii-a1-5-1's proof (s04:2060–2062), and F″, F_c appear at s04:2722, both in other proofs.
  - δ is both the box size and the loss in the second-form paragraph. The positivity paragraph already tells the two
    apart.
  - f_− sits beside the subscripts of 𝖧_f and ℓ_f.
- The perturbation clauses of the theorem, (L4) and prop:ii-a1-5-3 are either form-neutral or state the second form
  correctly.

**C-NS04-1 (n), new, created by W-NS04-2.**
- **The problem.** thm:ii-a1-5-4's proof (s04:2352–2353) points to "the same δ, δ_1 and M and the same shrinkings in
  lem:ii-a1-4-2 (the last paragraph of the proof of prop:ii-a1-5-3)". In the unpatched text that last paragraph was
  "The uniformity: …" (repository s04:2209–2223).
- W-NS04-2 appends the second-form paragraphs after it. The pointer now lands on the second form's closing paragraph.
- Under the first form of (B) that is the wrong paragraph. It is a reference to the wrong form, one of the brief's
  trip points.
- **The fix.** Point to both paragraphs:

```
… the same shrinkings in [[lem:ii-a1-4-2]] (the paragraph on the
uniformity in the proof of [[prop:ii-a1-5-3]], and under the second form of (B) the last paragraph of that proof). By
[[lem:ii-a1-5-1]] (c) that curve stays close to γ_(α_i), and the sets on which its b_0^((j)) are elliptic contain fixed
neighbourhoods of γ_(α_i)([0, t′_(α_i)]); a B_(α_i) microsupported in these serves
```

- **Why the second-form paragraph is right.** It carries the second form's perturbation clause ("the same W, ζ, C_z
  and localisers serve"), which is what the L′ argument needs under the second form. No other place in the paper
  points to "the last paragraph" of prop:ii-a1-5-3 (grep over all chapters).

**Chapter 16, W-NS04-10..12 and R-W-NS04-2: correct.**
- (P1) and (P1_k) state the second form where it is used.
- "the paragraph on the commutator" (s06:212) is unchanged.
- In the b-regular proof, "The flow is that of P, unchanged" still holds.

**Chapter 17, W-NS04-13 and R-W-NS04-3: correct**, with C-NS04-2 applied.
- **n, no patch: a wording difference.** lem:ii-e-3-3 (a) (from N-S04-n1, s07:722–727) says "with ±𝖧𝗌 ≤ 0 on
  ∂Σ^±" without "the second form of its (B)", while lem:ii-e-5-3 (a) includes it. Both are right, since ±𝖧𝗌 ≤ 0 on
  ∂Σ^± is a statement on Char. The house rule bars a patch here, because the text overlaps N-S04-n1's new text.

**Chapter 49, W-NS04-14..17: correct.** See section 3.

## 3. Later uses

**Chapter 16** (thm:ii-d-1-2, sec:ii-d-5 Steps 1–6, (P1_k)): hold under the second form.

**Chapter 17** (lem:ii-e-3-3 (a), lem:ii-e-5-3 (a), prop:ii-e-5-4, thm:ii-e-6-1 (C)): hold, with C-NS04-2.

**Chapter 19** (28-s09):
- s09:404 and 413–420, lem:ii-f-7-3 (b): "non-increasing along the future null-bicharacteristic flow". It is stated on
  Char, which is the second form exactly.
- s09:546–548: the interior upgrade for P_+ cites lem:ii-f-7-3 (b). It holds under the second form.
- s09:612–619: (ii) for P^ε_+, where lem:ii-f-7-3 (b) applies to each P^ε_+. The uniformity in ε comes from the
  perturbation clause (c_ℓ/2, η_ℓ/2).
- No patch is needed.

**Chapter 49** (71):
- The (D5) list (71:1106–1121) adds υ (−1 + δ), q_ε (2𝗌_j − m + δ) and q_εℓ (2𝗌_j + δ), and the Sobolev order
  𝗌_j − 1 + δ.
- The proof (71:1131–1132) reads "with its paragraph on the second form".
- The increment of (D5) stays 2 (71:1230–1233). g̃ has d_0 − 2 derivatives, as the commutant symbols, and f_− has
  d_0 − 1. This agrees with *The index* of thm:ii-a1-5-4 (s04:2366–2368 in work/).
- The count stands: D_0 ≤ 𝔐(100) + 4 = 20,104, and **d = 20,104 + 49 + 10 + 11 + 1 + 5 = 20,180** (71:1240–1242).
- Neither C-NS04 change touches Chapter 49.

## 4. Outside the set: route to a separate reader (tentative m, about 70 %)

This is pre-existing and not created by N-S04. Chapter 16 Step 6 (s06:1101) applies prop:ii-d-3-6 with
t_(*,−) := ½. That proposition's kernels lie near cl(ℐ⁺ ∩ {t_* ≥ 0}) (its (2)), and its commutant reaches down to
t_*^♭ ≈ t_(*,−) − ⅜ − λ/2. Its threshold uses an h_I with Re_(h_I) p_1 ≥ p̄_1 − δ′, built only near cl(ℐ⁺ ∩ Ω)
(s06:532–533).

Near ℐ⁺ at t_* < 1 that region leaves Ω, where P is not given:
- P^ext exists only for t_* ≥ 1/2;
- its p_1 margin is given only for t^♭ ∈ [1 − η_0, 1] (lem:ii-e-1-2 (iii)).

R-W-NS04-2's "where P is not given" makes this more visible. Chapter 17 handles the analogous point with the
time-localised prop:ii-e-3-2 and P^ext (lem:ii-e-3-3 (a)). A likely route is to take t_(*,−) near 1, with the gaps
½, ⅜, ¼ scaled to η_0, so that the commutant stays in P^ext's collar; u vanishes on {t^♭ < 1} in any case.

RR10 did not flag this. No patch is offered here: it is outside N-S04, and a repair needs an argument of more than a
few sentences.

Two further pre-existing n notes, no patch:
- **The χ_ι term outside Ω_*.** The extension paragraph's claim that this term misses Ω ∖ Ω_* is argued only for
  {t_* ≤ 1} and {r ≤ r_0}. The sign there follows anyway, since prop:ii-c-5-1's proof works over Ω.
- **A layout point.** s04:2351 is a short source line "integral curve of", made by another unit's patch earlier in the
  merge. The renderer reflows source lines.

## 5. Checks run (all under C-NS04/checks/)

- **build_set.py.** Builds the set from R-W-NS04's. For each of the 21 patches it checks that `old` occurs exactly once
  in the repository chapter, that no new line exceeds 120 code points (measured with the surrounding line), and that
  no wrapped line begins with a forbidden mark. **Result: 21 OK, 0 BAD.** Max lengths: C-NS04-1 119, R-W-NS04-3 115.
  The log is build_set.log.
- **run_check.sh.** Applies the whole merge in run_trial18.sh's order, with C-NS04/patches.final.json in place of
  R-W-NS04's, into C-NS04/work. It then copies assemble.py, lint.py, STYLE.md and OUTLINE.md into C-NS04/tree and
  runs the paper's own tools there. $S/merge/check.sh is not used.
  - **Merge.** 78 lists, 399 applied, **0 conflicts**, 2 skipped ids, no new line over 120. All 21 show APPLIED,
    so each `old` occurs once at its turn.
  - **`assemble.py --check`.** "labels 5511, computations cited 0, problems 0", **rc 0**.
  - **`lint.py --chapters`.** "62 file(s), 5511 label(s) defined, 0 hit(s)", **rc 0**.
  - The logs are run_check.log, apply.log and lint.out.
- **base-vs-final.diff.** `diff -r base work` shows exactly the two intended changes, at s04:2352–2355 and
  s07:1262–1263, and nothing else.
- **No file names, program names or code** appear in the new chapter text. No label is renumbered, and the notation is
  kept.
- `git status` on the repository's reader tree is clean. method/, drive/, extracted/ and recovered/ were not read.

## 6. Files (md5)

| File | md5 |
|---|---|
| patches.final.json | f3854ff5fa60a8e1be289ce7e30e37d3 |
| checks/build_set.py | 744bb8ff0edca737536912b272a68fdb |
| checks/build_set.log | 1bfac6952825bbb5d12377a384ade389 |
| checks/run_check.sh | def3ca918e41e57669c9031bcf8ea9bf |
| checks/run_check.log | 669adc1aa08ebb6cd5e3145ecaf85778 |
| checks/apply.log | 2c8f26990bef9394cd7a3f07d10dc258 |
| checks/lint.out | 52565df6f0d4e469652578317f65f2d5 |
| checks/merge.log | ef146888ba1dbf3c65987b31d8b340de |
| checks/base-vs-final.diff | 4d602883ae1c6b40a1ddd88cf98745c1 |
| work/23-s04-compactified.md | 0f1257ee802ed5d18dd1607e1fa6c1b4 |
| work/25-s06-regularity.md | 0bd0f43b4d0a1f5058fea2fa1befda29 |
| work/26-s07-energy.md | 3cb6493d16ff5a566371a4adbff08c56 |
| work/71-explicit-constants.md | c1f31664348304387574a23a6fb3e67d |

base/, work/ and tree/ are generated trees, rebuilt by the two scripts.
