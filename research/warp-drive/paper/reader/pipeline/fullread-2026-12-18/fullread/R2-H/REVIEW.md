# Second reading, batch H: RR14 and RR27

Started Fri Dec 18 06:52:57 UTC 2026; written Fri Dec 18 07:13:18 UTC 2026. Brief: BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc.

| Unit | Verdict |
| --- | --- |
| RR14 (Ch 20, 29-s10-nash-moser.md) | CONFIRMED WITH CHANGES |
| RR27 (Ch 32, 40-s21-parameters.md) | CONFIRMED WITH CHANGES |

Chapter files read, with their md5s (all unchanged at the end):

- 29-s10-nash-moser.md d032171d882683f9e46c0377c0d1adf0
- 40-s21-parameters.md 5d16c47e351684da58bfcbf1174e9a54
- 24-s05-dynamics.md abecb1c6d11d31d3ab4355fc1457ef14
- 26-s07-energy.md 2a1fb9ba24ca49141801283b0550ea60
- 28-s09-forward.md 745e5d3b1ba705eb2fbbaf8b89d56265
- 38a-s25a-base-points.md cf10b6ae231cd44af94c7582ce366055
- 44-s25-base-points.md dee0fdc336d336e6be2de3e7542d56b8
- 41-s22-kerr-face.md 2b7a7be9fae684d7c26199b8c7fbeebf
- 46-s27-nonlinear.md 35edc8bbf16111bb0d3603cd38e71582
- 21-s02-spectral-high.md e45967d8ccbbdebe011df02980dae224

These were read in part, at the sites named below.

---

## RR14: CONFIRMED WITH CHANGES

patches.final.json holds both of the referee's patches unchanged and adds four of my own (RR14-r2-1a, -1b, -1c and
RR14-r2-2).

### Per-finding verdicts

**RR14-m1 (m): CONFIRMED, grade m right, patch kept as it is.**

- At 29-s10:245–246 and 253, Remark ii-g-3-2 cites [[lem:ii-c-3-2]] (b) for C′t_* ≤ t^♭ ≤ t_* on {1/2 ≤ t_* < 7/8}.
  It needs this to get t < −c_1 on {t_* < 7/8}, and again to get t_* ≤ (5/4)/C′.
- What the cited statement covers:
  - [[lem:ii-c-3-2]] (24-s05:945–1028) states (b) on Ω° only, where Ω = cl_M{t_* ≥ 1, r ≥ r_0}.
  - Its proof of (b) ends with C′(t_* + R̃) ≤ C′(t_* + r′₀ + r) ≤ t_* "where r ≤ Ct_*/2 and r′₀ ≤ C/2". That step needs
    r′₀ ≤ C t_*/2, which follows from r′₀ ≤ C/2 only when t_* ≥ 1.
  - [[lem:ii-e-1-2]] (iv) (26-s07:166–188) extends t^♭ to {r ≥ r^♯, t_* ≥ 1/2} with C ≥ 4(r′_0+1). It restates (a)
    and (c) there, but not (b).
  - So the citation reaches outside its statement.
- Why the grade is m and not M: the bound is true on the extended region. With C ≥ 4(r′_0+1), r′_0 < C/4 ≤ C t_*/2 for
  t_* ≥ 1/2. The lower bound holds for every t_* > 0, and C′ ≤ F ≤ 1 does not depend on t_*. No result breaks.
- The patch:
  - It is correct and self-contained. It states the bound on M′ ∩ {t_* ≥ 1/2} and gives the reason in one clause.
  - Its old text occurs once, and its new lines are at most 120 characters.
  - The line-253 citation then reads correctly, since the bound is established on the region just above.
- Completeness: the patch is complete for this chapter but not for the paper. The same unsupported citation stands at
  three other sites, and one of them is inside [[lem:ii-e-1-2]]'s own proof. See RR14-r2-1 and RR14-r2-2 below.

**RR14-n1 (n): CONFIRMED, patch kept as it is.**

- At 29-s10:1117 the proposition takes "C_0 as in [[thm:i-b-1-3]] (3)", and its proof uses |σ| ≥ 1 at line 1146.
- [[thm:i-b-1-3]] (3) (21-s02) only gives some C_0. Its proof takes C_0 large, and enlarging C_0 keeps invertibility.
- [[cor:ii-g1-4-5]] already states C_0 ≥ 1 in the same words the patch uses, and 43-s24:279 uses C_0 consistently.
- The patch changes nothing else. It rewraps three lines, all at most 120 characters.

### My own findings

**RR14-r2-1 (m): [[lem:ii-e-1-2]] (iv) is missing the bound that its own proof and later chapters use on {t_* ≥ 1/2}.**

- Where the bound is used outside the region of [[lem:ii-c-3-2]] (b):
  - 26-s07:198, the collar step of [[lem:ii-e-1-2]]'s proof: "Near the face {t^♭ = 1}, which lies in {t_* ≥ 1} by
    [[lem:ii-c-3-2]] (b)". This uses the upper bound on the extended region, in the very proof that builds it.
  - 28-s09:855: Ω_* := cl_M{t^♭ ≥ 1} ⊂ Ω, citing (b) alone (see RR14-r2-2).
  - 28-s09:1232 asserts C′t_* ≤ t^♭ ≤ t_* on N_κ ⊂ {t_* > 1/2}. It cites (iv), which does not state it.
  - 46-s27:51 (sec:iii-k-0) states "C_♭ t_* ≤ t^♭_* ≤ t_* there ([[lem:ii-c-3-2]] (b))" on {t_* ≥ ½}. 48-s29:760 and
    62-interior:106 rely on this through sec:iii-k-0.
- All of these are true by the argument in RR14-m1, so no result breaks. The fault is a missing statement: the grade
  is m.
- The repair is at the root, in three patches to 26-s07:
  - RR14-r2-1a adds "with C′t_* ≤ t^♭ ≤ t_* there" to the statement of (iv).
  - RR14-r2-1b adds one sentence to (iv)'s proof: the proof of (b) applies, since its step needs only r′_0 ≤ C t_*/2,
    and r′_0 < C/4 ≤ C t_*/2 for t_* ≥ 1/2.
  - RR14-r2-1c changes the collar citation at 26-s07:198 to "as t^♭ ≤ t_*", which is now established a few lines
    above in the same proof.
- After this repair, 28-s09:1232 is supported as written, because it cites (iv).
- Nothing weakens. The statement gains a conclusion and no hypothesis changes. I searched every use of
  [[lem:ii-e-1-2]] and of [[lem:ii-c-3-2]] (b), and every "t^♭ ≤ t_*", over all chapters.
- No overlap with other units' patches: RR11's final patches touch 26-s07 at lines 534–1391, not 166–198.

**RR14-r2-2 (n): 28-s09:855 cites only [[lem:ii-c-3-2]] (b) for a bound used on the extended region.**

- RR14-r2-2 adds "and [[lem:ii-e-1-2]] (iv)" to the citation and rewraps the two lines.
- No overlap with RR13's final patches, which touch 28-s09 at lines 152–670.

**Recommendation only, no patch: 46-s27:51.**

- After RR14-r2-1, this citation should read "([[lem:ii-c-3-2]] (b), [[lem:ii-e-1-2]] (iv))".
- (iv) is already cited in the sentence before it, so the reader is not left without support. This is at most an n.
- I left it out of the patch file because 46-s27 belongs to RR32, whose referee was still at work. Whoever merges
  RR32 should add it.
- The constant there, C_g ≥ max(4(r′_0+1), 32, 16R₁) (46-s27:37, 873), meets (iv)'s hypothesis C ≥ 4(r′_0+1).

**Nothing further was found in the twenty lines around 29-s10:245–253 or 1117–1146.**

- I checked t < −c_1 on {t_* < 7/8}: t^♭ ≤ t_* < 7/8 gives t = t^♭ − 1 < −1/8.
- I checked the (T1)–(T3) windows, ρ_I = t_*/(t_* + r) from [[eq:ii-f1-1-1]] (28-s09:858), and the |σ|-power step at
  line 1146.

### Checks run

- The referee's c01–c07 were run with python3 (3.13), at nice 19, under the brief's job prefix. All seven print ALL
  PASS and exit 0.
  - c02 is the m1 evidence. It tests the printed chain C′(t_* + r′₀ + C t_*/2) ≤ t_* on a grid and can fail: it does
    fail, for C just above 2(r′₀+1) and t_* < 1, and it holds for C ≥ 4(r′₀+1). So it tests what the finding says.
  - c06 tests only the exponent inequality of line 1146, with a control that fails at δ = 2. It is not evidence for
    |σ| ≥ 1 itself, and the referee says so. For n1 the evidence is the reading, which I repeated.
- My own check, R2-H/checks/c_r2_tflat.py (md5 08875520adb14e46d9ae0407b76a8e0e), uses python3 with exact Fractions
  and the standard library only. It exits 0.
  - T1 tests C′t_* ≤ t^♭ ≤ t_* on {1/2 ≤ t_* < 1, r ≤ Ct_*/2} for C ∈ {4, 5, 8}·(r′_0+1), seven values of r′_0 and
    ℓ ∈ {1/2, 1/4, 1/10}, with the worst-case envelope of R̃. It ran 153,468 cases, and none failed.
  - T2 tests that the two gluing regions cover {t_* ≥ 1/2} when C ≥ 4(r′_0+1).
  - Control C1: with C just above 2(r′_0+1), the regions leave a gap at t_* = 1/2. All 3 of 3 cases show it, so T2
    can fail.
  - Control C2: the upper bound fails at t_* = 1/100, so T1 can fail.
- Patch checks: ../chkpatch.py reports, for each of the 6 entries, that the old text occurs once and no new line is
  longer than 120 characters. Each label reference was resolved against the {#…} definitions. No new line names a
  file or program or contains code; the lint no-code rule agrees.
- On temporary copies under R2-H/tmp/, I ran assemble.py --check and lint.py --chapters, copied from P.
  - The copies were: the base, the referee's patches.json, the final set, and the final sets of both units together.
  - Every copy gives "labels 5511, computations cited 0, problems 0" and "62 file(s), 5511 label(s) defined, 0
    hit(s)", identical to the base.

---

## RR27: CONFIRMED WITH CHANGES

The finding stands. The referee's replacement text is modified, and the final file holds one entry, RR27-m1.

### Per-finding verdict

**RR27-m1 (m): finding CONFIRMED and grade m right; patch MODIFIED.**

- 40-s21:84–86 says the results "of [[sec:iii-i15-1]] cited here" are proved from this chapter.
- That section is wrong:
  - sec:iii-i15-1 (38a, printed 30.1) holds [[lem:iii-i15-1-1]], [[lem:s25a-ball]] and [[rem:iii-i15-1-2]].
  - The whole of Ch 30 (38a) cites nothing later than [[ch:s19]], apart from its own labels.
  - The forward-cited results proved from Ch 32 are [[lem:s25-p6]], [[eq:iii-i15-1-1]] and [[lem:iii-i15-1-2]]. They
    are in sec:s25-rows (44:71–137, printed 36.1).
- No result breaks, so the grade is m.
- Why I modified the referee's new text:
  - It drops "from that section". It then says the at-b proofs "use only (P3) and (P5) of [[lem:iii-i15-1-1]] … and the
    choice of [[lem:s25-p6]]", which as written is false: they use much else from earlier chapters and from this one.
  - It keeps the claim that the sec:s25-rows results are proved "from this chapter's statements at b₀" and the listed
    at-b statements. That list is incomplete (RR27-r2-n1).
- The final text says:
  - which three things of sec:s25-rows the chapter uses, and how each is obtained;
  - that the listed at-b proofs use, of [[ch:s25a]] and [[ch:s25]], only that choice and (P3) and (P5) of
    [[lem:iii-i15-1-1]];
  - that [[ch:s25a]] proves (P3) and (P5) from nothing after [[ch:s19]].
- Its six lines are 102, 109, 116, 120, 115 and 9 characters. The first line follows "written at b. " on line 84.

### Re-test of the non-circularity claim: it HOLDS

I traced every forward citation from Ch 32 into Ch 30 and Ch 36. R2-H/checks/deps*.py list them, and I read each hit.

- **[[lem:s25-p6]]** is cited at 40-s21:72, 86, 269, 444, 888 and 1536, and only for its choice: rows at b, corrections
  at b₀. Its conclusion is never used in Ch 32. [[lem:s21-motions-at-b]] (900–957) proves its own E^ν bound and only
  identifies it with [[eq:iii-i15-1-1]].
- **[[eq:iii-i15-1-1]]** is cited at 82, 915 and 1585 as an identification. The identity is proved in Ch 32 as
  [[lem:iii-i9-2-6]] (e) (1548–1716), from (P3), [[lem:iii-i9-2-2]] at b, [[lem:iii-i7-1-3]] (a) and (c), and the
  (a)-part of [[lem:iii-i9-2-5]].
- **[[lem:iii-i15-1-2]]** is cited at 66 and 1544, and only for [[lem:iii-i9-2-2]] (f) at b (line 1545). Its proof
  (44:120–137) uses:
  - [[lem:iii-i10-2-2]] at b₀, which uses (f) at b₀ and not at b (41-s22:300–345);
  - the proof of [[cor:iii-i10-2-3]], from [[lem:iii-i10-2-2]] and (e);
  - (P3);
  - [[lem:iii-i9-2-2]] (e) at b.
  
  None of these depends on (f) at b, so there is no loop.
- **The at-b proofs named in the sentence**: [[lem:iii-i7-1-3]] (a) (205–256), [[lem:iii-i9-2-2]] (a)–(e)
  (1438–1500) and [[lem:iii-i9-2-6]] (e). Of Ch 30 and Ch 36 they use only (P3), (P5) and the choice.
  - The (P1) and (P4) uses in Ch 32 are in [[lem:iii-i7-1-3]] (b) and [[lem:iii-i7-2-5]] (b)–(c), parts the sentence
    does not name.
  - Those uses are harmless anyway, since Ch 30 proves (P1)–(P5) without Ch 32.
- **Other forward citations** are not results proved from Ch 32:
  - [[thm:iii-i15-3-1]] at 83 points back to [[prop:iii-i2-5-1-b]] in Ch 30;
  - [[def:iii-i10-1-1]] and [[def:iii-i10-1-3]] are definitions;
  - the rest are chapter references.

### My own finding

**RR27-r2-n1 (n): the sentence's account of how the sec:s25-rows results are proved is incomplete.**

- [[lem:iii-i15-1-2]] also rests on [[lem:iii-i10-2-2]] and [[cor:iii-i10-2-3]] of Ch 33 at b₀.
- The E^ν part of [[lem:s25-p6]] rests on [[lem:iii-i-3-6]] (Ch 29), [[def:iii-i13-1-2]] and [[lem:iii-i13-1-3]] (a)
  (Ch 33), and [[lem:iii-i14-2-1]] (Ch 34).
- None of this affects circularity, because Ch 32 uses only the choice of [[lem:s25-p6]]. The fix is folded into the
  modified RR27-m1 text, which says "proved by perturbation from statements at b₀".

**Nothing further was found in the twenty lines around 40-s21:84–86.** The line-83 pointer, [[thm:iii-i15-3-1]] →
[[prop:iii-i2-5-1-b]], resolves, and [[ch:s20]] is written at b, as stated.

### Checks run

- The referee's checks were run under the brief's job prefix, with python3 and bash.
  - arith.py: 20,000 cases, 0 failures, exit 0. It tests arithmetic elsewhere in the chapter, not m1.
  - checkrefs.sh: 200 references, 0 unresolved.
  - sectionref.sh lists which labels each of the two sections cites. It asserts nothing and cannot fail, so it is a
    listing, not a test. The listing is accurate: I repeated it with deps.py and by reading.
- My own checks:
  - R2-H/checks/deps.py (md5 ce11c0eda7957c1039bd8272678a2c9b) parses result blocks and lists Ch 32's forward
    citations, with what each target cites in Ch 32 and later.
  - deps2.py (1b0318baf1098ac387eaa03d8b55bcdd) lists the Ch 30+ references and the (P1)–(P6) mentions in given blocks.
  - deps3.py (f14b0a1914d7a5b47a99c544d4f17b95) computes the transitive closure inside Ch 32, over 57 blocks. It works
    at block level, so I read every hit.
  - A one-off scan confirmed that 38a cites nothing defined after 38-s19 except its own labels.
- Patch checks:
  - chkpatch.py: the old text occurs once, and no new line is longer than 120 characters.
  - Every label in the new text resolves: sec:s25-rows, lem:s25-p6, eq:iii-i15-1-1, lem:iii-i9-2-6, lem:iii-i15-1-2,
    lem:iii-i9-2-2, lem:iii-i7-1-3, ch:s25a, ch:s25, lem:iii-i15-1-1 and ch:s19.
  - On temporary copies, with only RR27 applied and with both units applied, assemble.py --check reports 0 problems
    and lint.py --chapters reports 0 hits, identical to the base.

---

## Tools

- python3 3.13: the stdlib, fractions and textwrap.
- bash: md5sum, grep, sed and diff.
- The paper's own assemble.py --check and lint.py --chapters, on copies under R2-H/tmp/ only, never in P.
- My work files:
  - R2-H/work/mkfinal.py (c38aaab0e8403e1661ff5b09fb5f1b16) writes both final patch files.
  - R2-H/work/apply.py (c49b3d18c640721eef16230d31faaade) applies a patch set to a copy, and refuses unless each old
    text occurs exactly once.
- No subagents, no network, and nothing was written in the repository.
