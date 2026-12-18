# R2-K: second reading of RR22

Brief: BRIEF-RR2.md (md5 aa9d85e7). Batch K, unit RR22 alone (Ch 26, 35-s16-iota-plus.md, the whole file).
Started Fri Dec 18 06:56 UTC 2026; written Fri Dec 18 07:10 UTC 2026.

## Verdict

| Unit | Verdict | Findings |
|---|---|---|
| RR22 | **CONFIRMED WITH CHANGES** | m1 CONFIRMED (m), repair correct and complete, one patch reworded; n1 CONFIRMED (n), patch corrected; n2 CONFIRMED (n); n3 CONFIRMED (n); n4 CONFIRMED (n) |

- My own findings: none graded M or m; one n (RR22-r2-n1, below).
- What changed in the patch set:
  - **RR22-n1.** The referee's new text names the new lower bound v_1. The backward half of the same proof, two lines
    above (35:260), already uses v_1 for the limit of v. The bound is renamed v′.
  - **RR22-m1d.** The opening sentence "Only Σ over {v > −½} matters, …" now reads "Its sign is needed only near Σ over
    {v > −½}, …". This says what is restricted, namely the sign of H_pΦ. The lines are reflowed, and the rest of the
    text is word for word the referee's; the script asserts this.
  - **RR22-r2-1 (new).** This is the patch for my n.
- No patch was refuted, so patches.final.json has the referee's eight patches (six as they were, two corrected) and
  one of mine.

## Files

The chapter is unchanged since the referee read it: its md5 is the one recorded in RR22/FINDINGS.md.

| File | md5 | Read |
|---|---|---|
| chapters/35-s16-iota-plus.md | bfd248965b938c68023768592a952d6c | 1–400, 596–940, 1177–1350, 1508–1612; every line that cites lem:iii-g-4-2 |
| chapters/27-s08-iota-normal.md | b3c0e02799f923bc7b0e28991131d57c | 159–240 (eq:ii-f-1-13, eq:ii-f-1-14, eq:ii-f-1-17, the cone field) |
| chapters/46-s27-nonlinear.md | 35edc8bbf16111bb0d3603cd38e71582 | 1915–1935 (its citation of sec:iii-g-4-1 and lem:iii-g-4-5) |
| RR22/FINDINGS.md, patches.json | e7105917…, 74ce0363… | in full |
| RR22/checks/symbols.py, table.py, make_patches.py | 335490b4…, ce7fb77e…, 610b0ead… | in full; the first two were run |
| assemble.py, lint.py, OUTLINE.md, STYLE.md | d959d1a0…, 1700b950…, 7d1f28b4…, 991a0b23… | the tools read, then run only on temporary copies; STYLE's line rule |

**Tools.**
- Python 3.13.18 with sympy 1.14.0, used for exact and symbolic work, and the stdlib.
- One sampled sweep in floats, for orientation only; it is evidence for nothing.
- The paper's own assemble.py --check and lint.py --chapters, run only on copies under R2-K/tmpP/.
- Every job ran with the brief's prefix, at nice 19, with the thread variables set to 1, one at a time.
- None of my scripts opens a network connection.
  - While the patch job ran, the proxy reported one refused connection to arxiv.org.
  - It did not come from my jobs: neither my scripts nor the paper's two tools open sockets.

---

## RR22-m1 (m), 35:750–751, 767, 776, 784–792 (lem:iii-g-4-2): CONFIRMED

**The finding is right.** The statement asserts that 𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)) is compact. Here Σ is taken
over sf = ℝ_v × 𝕊³ (35:88, 35:750), and 𝒞 is not compact. My own computation (R2-K/checks/rr22_r2_checks.py) shows
this in three ways.

**Σ_− near v = −2.**
- Put v = −2 + ε and fix L.
- The root of lem:iii-g-4-1 (c) is t = 1/ε + L²/2 + O(ε), and ξ̃ = −2 − L²ε + O(ε²).
- So f_1(ξ̃) = 1 there, and t is unbounded.

**The incoming ray η = 0, ξ = −1/(v + 2).**
- It lies in Σ with ξ̃ = −2 for every v ≠ −2.
- Over v < −2 it lies in Σ_+.
- In general a·b = −|η|² on Σ and b − a = 2ξ. So a ≤ 0 ≤ b on Σ_+ at every v. Since ξ̃ = −(v + 2)a and ξ̃ + 2 = −vb,
  the points of Σ_+ over v < −2 have ξ̃ ∈ [−2, 0].
- So the proof's "a ≤ 0, so ξ̃ ≥ 0" (35:767) needs v ≥ −2.

**The reading of the calculus does not rescue it.**
- At 35:213 the calculus acts on the annulus {−3/2 < v < 5}.
- On that annulus 𝒞 is still not compact: the incoming ray over (−3/2, −1) lies in Σ_− with ξ̃ = −2 and
  |η| = 0, and it runs into the open end at v = −3/2.
- So the finding holds whichever space "over sf" names.

**The cited facts fail below v = −1 as well.**
- lem:iii-g-4-1 (c) covers only {−1 − δ_1 ≤ v ≤ 0} (35:647–653).
- lem:iii-g-4-1 (b) gives monotonicity of ξ̃ only over {v > −1} (35:644).
- At v = −3/2, L = 1 on Σ_−, H_pξ̃ = 2(v + 1)|η|² = −1 < 0. My script asserts this. The referee's script prints this
  line without an assert, so that line of theirs cannot fail.

**The repair is correct.** I read the patched lemma whole, in the temporary copy.

*Compactness of the restricted 𝒞, over {−½ ≤ v ≤ 0}.*
- Σ_+ has ξ̃ = −(v + 2)a ≥ 0 there, since a ≤ 0 and v + 2 > 0, so it lies outside supp f_1.
- On Σ_−, (1 − w²)t² ≥ 0 gives 2wt ≤ 1 + L², so t ≤ (1 + L²)/(2w) ≤ 1 + L² with w = v + 1 ≥ ½.
- This is an explicit form of the bound the proof takes from lem:iii-g-4-1 (c); the script asserts it at sample
  points.

*Compactness over the other ranges.*
- Over (0, 1] the proof's identity |η|² = t² − (1 − t − c)² = (1 − c)(2t − 1 + c) holds, and the bound follows.
- Over [1, 4), t ≤ 1/v. The cone region is compact by ch:s08 (27:188–190).
- So 𝒞 ∩ {v ≥ −½} is closed and bounded in the partially compactified phase space.

*A sampled sweep, for orientation only.*
- Take δ′ = 0.1 and L ≤ 2. The sup of t over Σ ∩ {ξ̃ ≤ −δ′} is 39.3 over [−½, 4), under the proof's explicit bound
  of 60.5. Over (−2, −½) it is about 10⁶.

*Monotonicity.*
- On 𝒞′ ∩ {v ≥ −½}, H_pξ̃ = 2(v + 1)|η|² ≥ |η|² > 0, since η ≠ 0 there.
- The two neighbourhood arguments of the patched text are right as written. (1) The second term vanishes off the closed
  set supp dψ ∩ supp(f_1f_2), which misses Σ ∩ {v ≥ −½}. (2) The first term is ≤ 0 off the compact set
  (supp ψ ∩ supp f_1′ ∩ supp f_2 ∩ {v ≥ −½}) ∖ O′, which misses Σ.
- Together they give H_pΦ ≤ 0 on a neighbourhood of Σ ∩ {v > −½}.
- That set contains every place where the factor-g paragraph uses H_pΦ ≤ 0: Σ_− over (−¼, −⅛), and Σ over v ≥ −⅛.

*No conclusion of the lemma changes.*
- Over {v ≤ −¼}, 𝖻 ≡ b_in, so H_p𝖻 = 0 there.
- The union of {v < −¼} with the neighbourhood above is a neighbourhood of all of Σ.
- So "on a neighbourhood of Σ, it is non-increasing in the directions of propagation" (35:759–762) still holds as
  printed. So do the claims about the values of 𝖻: b_in on {v ≤ −¼}, b_out near fibre infinity over {v ≥ −⅛} and near
  R_(cf,out), and b_in near R_(cf,1,in).
- R_(cf,1,in) is at v = ∞ with ξ̃ = −2 and |η|² = 0, so it lies in the restricted 𝒞, and ψ = 1 near it.
- Patch m1c's added clause "over {v < −½}, 𝖻 = b_in" repeats the paragraph's first sentence. It is harmless, and it
  covers Σ_+ over v < −½.

**The repair is complete: every use still has what it needs.**
- The statement changes only in its hypothesis on ψ, which now asks less: ψ = 1 near a smaller set. The conclusions
  are verbatim. So no user can lose anything.
- lem:iii-g-4-2 is cited only in Ch 26: 35:40, 803, 819, 852, 862, 866, 878, 886, 905 and 922.
- Each of these uses only printed conclusions:
  - 𝖻 = b_out near fibre infinity (lem:iii-g-4-3);
  - the thresholds, the constancy and the monotonicity near the cone saddles, and the restriction to F_K
    (lem:iii-g-4-5);
  - 𝖻 = b_in on {v < −¼} (prop:iii-g-4-6 (1));
  - monotonicity near Σ (prop:iii-g-4-6 (2), (6));
  - 𝖻 − 2δ_♭ of the same form (Step 2);
  - −𝖻 − 1 constant on {v ≤ −¼} (Step 3).
- No other chapter cites lem:iii-g-4-2, eq:iii-g-4-2 or the set 𝒞.
- The later chapters cite thm:iii-g-5-1: 36:764, 36:830, 46:1902, and 71:4021–4526. They also cite lem:iii-g-4-5 and
  sec:iii-g-4-1, for tf-admissibility (46:1926). None of these depends on ψ.

**Grade: m, not M.**
- A strict reading could say M: no ψ as printed exists, so "𝖻 as in lem:iii-g-4-2" in prop:iii-g-4-6, and through it
  the index argument of thm:iii-g-5-1, would rest on an empty choice.
- I grade it m for three reasons:
  - What fails is an auxiliary clause about a set that enters 𝖻 only through (1 − g)Φ.
  - The lemma's own g already makes that set irrelevant over {v ≤ −¼}.
  - The repair is a restriction that needs no new argument. Every conclusion of the lemma and of its users stands
    verbatim.
- This is the rubric's "gap that one or two sentences close".

**Patches.**
- m1a, m1b and m1c are kept as they are.
- m1d is kept with its opening sentence reworded, as described above.

---

## RR22-n1 (n), 35:262: CONFIRMED, patch corrected

- On Σ_0, 𝖧v = 2v(v + 2) → 0 as v ↓ −2. So the printed uniform bound on {v ≤ v_0} is false.
- The bound holds on [v′, v_0] for each v′ > −2, which is all that is used. My script asserts both facts.
- **The referee's patch reuses v_1.** The backward argument at 35:260 already uses v_1 ("if its limit were v_1 < 0").
- **Final patch:** "𝖧v ≤ −c(v′, v_0) < 0 on {v′ ≤ v ≤ v_0} for −2 < v′ < v_0 < 0, so v reaches every value in
  (−2, v_0). ∎"

## RR22-n2 (n), 35:1273–1274: CONFIRMED

- h(ν) and the joint holomorphy of (a)–(b) need a disc that misses 𝒫. With r bounded only by the distance to
  3/2 + σ_S + ℕ_0, the disc |ν − ν_0| < r/2 may meet 𝒫.
- Λ_0 is defined at 35:1246, before its use. Replacing the set by Λ_0 keeps the two other uses of r right:
  - the only singularity inside the circle is ζ = ν;
  - ν − 1 ∉ 3/2 + σ_S + ℕ_0.
- No conclusion changes. The patch is right.

## RR22-n3 (n), 35:1547–1548 against 35:1559–1560: CONFIRMED

- At 1547–1551 and at 1587, "degree" is the power of ρ: "homogeneous of degree μ − i", "of degree −1", "degree 1 − k".
- At 1559, "degree" is the dilation weight, under which ρ^(μ−i) has degree i − μ and L̄ has degree −2 (35:4).
- Under the first reading, t_*^(k−i)h̆^i would have degree k + μ − 2i; under the second it has degree k − μ, as
  printed. My script checks both.
- The referee's patch states the convention where the second reading is used.
- "Acting on coefficients" is meaningful there: h̆^i is a tensor in the frame dt_*, dx^j, whose own scaling is not
  counted.
- The patch is right, and it changes nothing else.

## RR22-n4 (n), 35:709: CONFIRMED

- On Σ_− over v > 0, the lower root is the same expression as the root of (c). As v ↓ 0 it tends to (1 + L²)/2, at
  distance L²/2 from 1/(v + 2). So for L > 0, the case of (ii), it is not "near t = 1/(v + 2)". My script asserts the
  limit and the distance.
- The argument is unaffected: H_pv = 2 > 0 on that branch at v = 0.
- The patch is right. The reflowed lines are within 120 characters.

---

## My own finding

### RR22-r2-n1 (n), 35:794 (lem:iii-g-4-2, proof, the face F_K)

**Text:** "At R = 0, |η|² = 0, and on a neighbourhood of Σ ∩ F_K, ψ = 1, so 𝖻 = b_out + (b_in − b_out)f_1(ξ_cħ)."

**What is wrong.**
- ψ is only required to equal 1 near 𝒞.
- Σ ∩ F_K contains points outside 𝒞: those with ξ_cħ ∉ supp f_1 ⊂ (−∞, −δ′], R_(cf,out) (ξ_cħ = 0) among them.
- So "ψ = 1 on a neighbourhood of Σ ∩ F_K" does not follow from the hypotheses, whether or not 𝒞 is restricted.

**Why the conclusion still holds.**
- Near those points f_1(ξ̃) = 0, an open condition.
- Near R = 0 at bounded η_cħ, f_2 = 1.
- So Φ = f_1(ξ̃) on a neighbourhood of Σ ∩ F_K, and the displayed formula for 𝖻 follows. No conclusion changes.

**Repair (RR22-r2-1).**
- Old: "…on a neighbourhood of Σ ∩ F_K, ψ = 1, so"
- New: "…on a neighbourhood of Σ ∩ F_K, Φ = f_1(ξ̃), as ψ = 1 near the points of 𝒞 and f_1(ξ̃) = 0 near the others;
  so"

### What I looked at and found right

I looked in the twenty lines around the m1 site (35:726–818) and in the statements it cites:
- lem:iii-g-4-1 (b): the formula H_pξ̃ = 2(v + 1)(|η|² − p), and ξ̃ ∈ {−2, 0} on η = 0, at v = 0 and at v = −2 as
  well.
- lem:iii-g-4-1 (c):
  - Σ_+ lies over v < 0 at every v;
  - H_pv ≤ −2 on Σ_+ over (−1, 0), and in fact over (−2, 0);
  - Σ_− has exactly one positive root over [−1 − δ_1, 1), with H_pv > 0;
  - Σ_− lies in 1/(v + 2) ≤ t ≤ 1/v over v > 0.
- lem:iii-g-4-1 (d), the exit through v → 0 along the upper branch.
- lem:iii-g-4-1 (e):
  - G_(ι,1) = v²p against eq:ii-f-1-13 at z = 1;
  - 𝖧ξ̃ against eq:ii-f-3-12;
  - the bound 𝖧ξ̃ ≥ 2δ′²/(1 + 2R).
- The proof's "Values" paragraph.
- The use of eq:ii-f-1-17 for the thresholds b_in and b_out.
- lem:iii-g-4-3, the sink and source signs and the threshold 𝒯 = 4(2 + Re_𝔥S̄ − Re ϰ − s).

I found nothing else at m or above.

---

## Patches

**Every patch in patches.final.json passes these checks.**
- Its old text occurs exactly once in the file, and once again at its turn when the set is applied in order.
- No new or changed line exceeds 120 characters. The file's longest line, 121 characters, is an unchanged equation
  line, which STYLE allows.
- No pattern of lint.py's forbidden list appears in a new line: no file or program names, no code.
- Every [[label]] in the new text resolves: 4 references, all defined.

The coordinator's checker reports 9 patches, 0 bad.

**Patch sets run on temporary copies under R2-K/tmpP/.** Each copy holds the chapters, assemble.py, lint.py,
OUTLINE.md and STYLE.md.

| Copy | assemble.py --check | lint.py --chapters |
|---|---|---|
| unpatched baseline | exit 0, labels 5511, problems 0 | exit 0, 62 files, 5511 labels, 0 hits |
| referee's patches.json as it stands | exit 0, problems 0 | exit 0, 0 hits |
| patches.final.json | exit 0, labels 5511, problems 0 | exit 0, 62 files, 5511 labels, 0 hits |

The diff of the final set touches 24 lines of the chapter and writes 28.

## The referee's checks

**RR22/checks/symbols.py** (sympy) runs clean in 7 s.
- It tests what the findings say. These assertions would fail on the errors they claim to find:
  - t → ∞ with ξ̃ → −2 on Σ_−;
  - the ray in Σ with ξ̃ = −2, and ξ > 0 at v = −3;
  - the limit (1 + L²)/2;
  - 2v(v + 2) → 0.
- One exception: the line "on Σ over {v < −1}, H_p ξ~ = 2(v+1)|eta|^2 < 0" is an ok() with no assert, so it cannot
  fail. My script asserts it at v = −3/2, L = 1.
- Its other identities hold, and I spot-read them: the symbol, the adjoint coefficient, the threshold 𝒯, the towers and
  the turning-point value.

**RR22/checks/table.py** (exact rationals) runs clean.
- It checks arithmetic between the referee's own transcription of def:iii-g2-table-1-1 and stated ranges.
- It would catch an arithmetic inconsistency but not a mistranscription.
- It bears on no finding.

**RR22/checks/make_patches.py** checks occurrences and line lengths, as the coordinator's checker does. Both agree.

## My checks

All are in R2-K/checks/.

- **rr22_r2_checks.py**, output in rr22_r2_checks.out (sympy, exact; one float sweep, labelled as orientation only).
  Every claim is an assert:
  - m1: the non-compactness, in the three forms above;
  - the repair: compactness and monotonicity on {v ≥ −½};
  - n1, n3, n4.
- **rr22_final_patches.py**, output in rr22_final_patches.out.
  - It builds RR22/patches.final.json and asserts that m1d's words differ from the referee's only in the first
    sentence.
  - It checks every patch and applies the set to a temporary copy.
  - It runs assemble.py --check and lint.py --chapters on the patched copy and on an unpatched baseline copy.
  - lint_copy_for_regexes.py is a copy of lint.py, made so that its patterns could be loaded without importing anything
    from the repository.
- **rr22_referee_set_apply.py**, output in rr22_referee_set_apply.out: the same two tools on a copy with the referee's
  patches.json applied as it stands.
