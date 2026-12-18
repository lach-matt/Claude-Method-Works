# R2-P — second reading, unit RR38 (Ch 48, 70-resolvent-bounds.md), finding RR38-m1

## Verdict

**RR38: CONFIRMED WITH CHANGES.** RR38-m1 stands as an m, and the referee picked the right ν. The final patch keeps
the referee's old string and its repair. It adds one slip in the same sentence, my n RR38-r2-1, and it says "its part
(a)" where the referee wrote "(a)". The patch applies together with RR05-r2-1, and with both in place, lem:rb-absorption
(c) and everything after it in Ch 48 hold.

## Header

- Reviewer: second reader for batch P, scope as in the launch message: RR38-m1, and its compatibility with RR05-r2-1.
- Times: start 2026-12-18 07:22 UTC; review written 07:40 UTC (both from `date -u`).
- Sources read, unchanged at start and at end:
  - P/chapters/70-resolvent-bounds.md, md5 23c461bb66c899dfdae79e4604659ac1: lines 1–35 and 1520–1600.
  - P/chapters/21-s02-spectral-high.md, md5 e45967d8ccbbdebe011df02980dae224:
    - lines 55–75 (sec:i-b-1-3, the family);
    - 140–215 (thm:i-b-1-3);
    - 1025–1045 (prop:i-b-5-3);
    - 1760–1905 (sec:i-b-8: prop:i-b-8-1, eq:i-b-8-chain, eq:i-b-8-absorb, sec:i-b-8-4);
    - the head of sec:i-b-2-3.
  - P/assemble.py and P/lint.py.
- Brief and the referee's files: BRIEF-RR2.md (aa9d85e7); RR38/FINDINGS.md (e54420be); RR38/patches.json (5ba30dfa);
  RR38/checks/*.
- RR05's settled patches: RR05/patches.final.json, md5 2f9cd87a291ad63f95fb8ae1fe46f87a. All twelve entries were read,
  because RR05-m1 and RR05-m2 rewrite prop:i-b-8-1 (b), thm:i-b-1-3 (1) and (3), and sec:i-b-8-4, which RR38-m1 cites.
- Tools:
  - Python 3.13.18, sympy 1.14.0, mpmath 1.3.0;
  - P's own assemble.py --check and lint.py --chapters, run only on temporary copies under R2-P/tmp-*;
  - my scripts in R2-P/checks/: apply_rr38.py (patch applier with checks) and c_r2_nu.py (exact and sampled
    inequalities, with negative controls), each output saved beside it.

## RR38-m1 (m), 70:1552–1554 — CONFIRMED; repair correct, extended (see RR38-r2-1)

**The gap is real.** Part (b) of prop:i-b-8-1 is a family indexed by ν (21:1790: "For ν ≥ ν_1, …"; RR05-m1 makes it
"ν ∈ [ν_1, √3]"). Its constant and threshold come "uniformly for Im z ∈ [ν_1, ν] by compactness" (21:1840), so they
depend on ν, and nothing bounds them uniformly in ν. "The largest of the constants … in its parts (a)–(c)" and "the
least of their thresholds" (70:1552–1554) therefore name a supremum and an infimum over an unbounded family. These can
be infinite and zero, so C, h_c, h_1 and C_0 of eq:rb-high-energy are not determined as written.

**The grade is m.** It is not M, because nothing rests on the value of C_0:
- thm:i-b-1-3 (3) is qualitative ("There is C_0", 21:206);
- the lemma's opening words, "In the proof of thm:i-b-1-3 (3) (sec:i-b-8-4)", point to the ν that proof uses
  (21:1873, "part (1) with ν := 2ν′"), so a reader can recover the intended value.

It is not n either. The lemma exists to make the thresholds explicit, and as written its constant is not defined.

**The chosen ν, max(ν_1, 2ν′), is the right one.**
- sec:i-b-8-4 uses thm (1) with ν := 2ν′, and thm (1) is proved from prop:i-b-8-1 (a) and (b) at that ν (21:1866–1867).
- (b) needs ν ≥ ν_1. When 2ν′ < ν_1, (a) alone covers [0, 2ν′] ⊂ [0, ν_1], and (b) at ν = ν_1 adds only the line
  Im z = ν_1. Including it enlarges C and lowers h_c, which is harmless.
- max(ν_1, 2ν′) is therefore the least ν at which (b) is admissible and (a) ∪ (b) ⊇ z_0 + i[0, 2ν′].

**It is admissible, once RR05's patches are in.**
- RR05-m1 restricts (b) to ν ∈ [ν_1, √3].
- 2ν′ ≤ √3 because RR05-r2-1 takes ν′ ≤ √3/2.
- ν_1 ≤ √3 because z_0 + i[0, ν_1] must lie in the family |z| ∈ [½, 2] of sec:i-b-1-3 (21:57), and 1 + ν_1² ≤ 4.
- So max(ν_1, 2ν′) ∈ [ν_1, √3].
- Without RR05-r2-1, 2ν′ could reach 2 > √3. RR38-m1 therefore depends on RR05-r2-1, RR05-m1 and RR05-m2, and goes in
  with them.

**It covers the case split.**
- First case (Im σ < ν′|σ|): Im z = Im σ/|Re σ| < ν′/(1 − ν′²)^(1/2), which is at most 2ν′ ≤ ν. The inequality is
  exactly ν′ ≤ √3/2.
- Second case: |z| = 1 and Im z ≥ ν′, which is prop:i-b-8-1 (c) with δ = 0.

**Downstream uses.**
- lem:rb-absorption is cited only at 70:25 (the overview) and 70:1570 (the remark); eq:rb-high-energy only at 70:1570.
- grep over all 62 chapters finds no other use. The hit in crosswalk/ is not paper text.
- ν′ occurs in Ch 48 only at 70:1555–1566.
- The remark at 1568–1572 is still true after the patch: h_c is still the threshold of the chain eq:i-b-8-chain, and
  the norm equivalence there does not involve ν.
- Nothing is weakened.

**A small citation slip in FINDINGS.md** (not in the paper). Part (b) is at 21:1790, not 1786–1787, and its proof's
"by compactness" is at 21:1840. The substance is unaffected.

## Compatibility with RR05-r2-1 (70:1555)

**The old strings are disjoint.**
- RR38-m1's old string runs from 70:1553 "[[eq:i-b-8-chain]] …" to 70:1554 "… h_1 as in".
- RR05-r2-1's is on 70:1555: "where ν′ ∈ (0, 1) is the constant of [[thm:i-b-1-3]] (2) used in".
- Each occurs exactly once in P, and again once after the other patch is applied.
- Applying them in either order gives a byte-identical file.
- My overlap detector is a working control: two planted strings, each overlapping one of the two old strings, are
  both caught.
- My final patch does not touch line 1555.

**With both applied, every step of (c) and its proof holds** (70:1552–1566 of the patched copy):
- h_1 ≤ (4C)^(−1/M) ≤ 1, because C ≥ ¼, so C_0 ≥ (1 − ν′²)^(−1/2) ≥ 1.
- First case:
  - |Re σ|² > |σ|²(1 − ν′²) gives h < (1 − ν′²)^(−1/2)|σ|⁻¹ ≤ h_1 ≤ h_c;
  - z lies in z_0 + i[0, 2ν′] ⊆ (a) ∪ (b) at the chosen ν;
  - lem (b) with P_(h,z) = h²P̂(σ) gives the factor 2Ch^(1−δ);
  - h^(1−δ) ≤ (1 − ν′²)^(−(1−δ)/2)|σ|^(−(1−δ)), as 1 − δ ≥ 0.
- Second case: h = |σ|⁻¹ ≤ C_0⁻¹ = h_1(1 − ν′²)^(1/2) < h_1, z = σ/|σ| is in the setting of prop (c), and δ = 0.
- Lem (b): Ch^M ≤ ¼ and CC_K h ≤ ¼ absorb the two terms. Lem (a): the same.
- Under the restriction, (1 − ν′²)^(−(1−δ)/2) ≤ 2 and C_0 ≤ 2h_1⁻¹, so the restriction only improves the constants.
- Nothing else in Ch 48 depends on ν′.

**The referee's answer on the flagged item is confirmed.**

## My findings

### RR38-r2-1 (n) — 70:1554, "C_K the constant of the absorption step [[eq:i-b-8-absorb]] there"

**What is wrong.**
- The proof of thm (3) uses prop:i-b-8-1 at both z_0 = 1 and z_0 = −1 (z_0 = sgn Re σ, 21:1873).
- In the second case it uses the orders of thm (2): 𝗋 constant near R_out and 𝖻 constant (21:203–204, 21:1845–1846,
  21:1878).
- prop:i-b-8-1, however, is proved for one z_0 and one admissible pair (21:1765, "Fix z_0, α_+, s and admissible 𝗋, 𝖻").
- The absorption constant comes from w_(−M𝟏)/w_𝐨 ≤ Ch. The admissible M satisfies
  M ≥ max(1, −s, −min(𝗋 + α_+), 1 − min 𝖻) (21:1833). Both depend on the order.
- So the proof of thm (3) meets up to three absorption constants and three lower bounds for M, while lem (b) takes one
  C_K and one M.
- (c) says "the largest" for C but "the constant" for C_K, and never names M.

The referee's "C_K needs no change … does not depend on ν" is right about ν, but C_K does depend on the order.

**The grade is n.** The intended reading, the largest C_K at one common M, is what any reader supplies, and nothing
breaks.

**A related wording point.** In "ν_1 being that of (a)", the "(a)" can be read as the lemma's own part (a), which has
no ν_1. "Its part (a)" removes that reading.

**Repair.** It is folded into RR38-m1's patch, because the two old strings would overlap. The new text:

```
[[eq:i-b-8-chain]] before absorption in the proof of [[prop:i-b-8-1]], in its parts (a)–(c) (with δ = 0 in (b) and
(c), and in (b) with ν := max(ν_1, 2ν′), ν_1 being that of its part (a)), for z_0 = 1 and z_0 = −1 and the orders
of [[sec:i-b-8-4]], so that they cover every z there, with one M that the absorption step [[eq:i-b-8-absorb]] allows
for all these orders, h_c the least of their thresholds, C_K the largest of the constants of that step, h_1 as in
```

- The lines are 114, 113, 116 and 113 characters.
- The text contains no file name and no code, and every reference resolves.
- The next line, 70:1555 "(b), and C_0 := …", is unchanged and is left to RR05-r2-1.

### Not findings

- **ϵ.** prop:i-b-8-1 opens "Let ϵ > 0" (21:1783), and C and the loss δ of (c) are taken at that ϵ.
  eq:rb-high-energy holds for every ϵ > 0 with that ϵ's constant. Nothing is wrong as written.
- **The two meanings of "(b)" in one sentence.** "h_1 as in (b)" refers to the lemma's own (b), while "δ = 0 in (b)"
  refers to the proposition's (b). The wording predates both patches, h_1 is defined only in the lemma's (b), and it
  sits on line 1555, which is left alone. Not graded.

## The patches

| id | file | old string occurs | new lines ≤ 120 | names/code | refs resolve | verdict |
|---|---|---|---|---|---|---|
| RR38-m1 (referee) | 70-resolvent-bounds.md | once | yes | none | yes | correct; superseded by the extended text |
| RR38-m1 (final, with RR38-r2-1) | 70-resolvent-bounds.md | once | yes (max 116) | none | yes | kept |

Each patch set was applied to a fresh temporary copy of P (assemble.py, lint.py, OUTLINE.md and chapters/), and
assemble.py --check and lint.py --chapters were run on that copy:

| copy | assemble.py --check | lint.py --chapters |
|---|---|---|
| base, no patches | 5511 labels, 0 problems | 0 hits |
| referee's RR38 patches | 5511 labels, 0 problems | 0 hits |
| all of RR05 final, then referee's RR38 | 5511 labels, 0 problems | 0 hits |
| referee's RR38, then all of RR05 final | same file as the row above | — |
| all of RR05 final, then final RR38 | 5511 labels, 0 problems | 0 hits |
| final RR38 alone | 5511 labels, 0 problems | 0 hits |

The log is at R2-P/checks/final_apply_assemble_lint.out.

## The referee's checks

**All seven scripts were re-run** with nice 19 and `python3 -I`, one at a time. Each exits 0, writes nothing to
stderr, and reproduces the referee's .out byte for byte. The counts are:

| script | assertions | time |
|---|---|---|
| c01 | 86 OK | 10 s |
| c02 | 181 OK | 5 s |
| c03 | 31 OK | 88 s |
| c04 | 29 OK | 12 s |
| c05, orientation only | 13 | 32 s |
| c06, orientation only | 3 | 10 s |
| c03b | — | 250 s |

The 343 asserted checks match the referee's count. None of the scripts makes a network call.

**What the checks can and cannot show.**
- ok() prints FAIL when a recomputed value contradicts the printed bound, so c01, c02, c03 and c04 can fail.
- c03b asserts nothing. It prints the rebuilt C and P_l values beside the printed ones. I compared them by eye, and
  they agree: C(−1.5·10⁶) = −375051.77 against −3.7505…·10⁵, and P_2 and P_4 at −1.5·10⁶, −999980, 5/2, 3 and 2 all
  match to the printed digits. As evidence it is a side-by-side print, not a test.
- c03 line 143 checks ½(1·(2 − 1) + κ) = (κ + 1)/2 with ι = 1 substituted by hand. It cannot fail; the claim it
  covers (70:1927) is elementary.
- c05 and c06 are orientation only, as the referee says.
- **None of the referee's scripts tests RR38-m1**, which is a logical finding.

**My check, R2-P/checks/c_r2_nu.py** (output c_r2_nu.out, all PASS):
- Exact:
  - ν′/(1 − ν′²)^(1/2) ≤ 2ν′ on (0, 1) exactly when ν′ ∈ (0, √3/2];
  - |z_0 + iν| ≤ 2 exactly when ν ∈ [0, √3].
- Sampled, on 2000 rational samples: max(ν_1, 2ν′) ∈ [ν_1, √3] when ν′ ≤ √3/2 and ν_1 ≤ √3.
- Sampled, on 20,000 rational σ with |σ| ≥ C_0 and h_1 ∈ (0, 1] (5534 in the first case, 14,430 in the second): each
  σ lands in (a) ∪ (b) at ν, or in (c), with h < h_1.
- Negative controls, all firing:
  - ν′ = 19/20, σ = 1 + 3i is in the first case and has Im z = 3 > 2ν′ = 1.9 > √3;
  - ν := 2ν′ without the max is inadmissible when 2ν′ < ν_1;
  - the same sampler with ν′ ∈ [0.90, 0.99] finds 1932 first-case z that are not covered.
