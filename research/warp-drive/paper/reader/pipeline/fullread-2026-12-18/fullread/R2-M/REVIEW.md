# Second reading, batch M: unit RR26 (Ch 31, 39-s20-boost.md)

## Verdict: RR26 — CONFIRMED WITH CHANGES

The final patch file differs from the referee's in two places:
- the new text of the last M1 patch is changed;
- one patch of my own is added (RR26-r2-1).

The referee's other twenty patches are kept as they are. Nothing is refuted.

Grades:
- M1 is CONFIRMED as an M.
- m1 is MODIFIED: its grade goes up to M by the brief's own rule, though it has no effect downstream.
- n1, n2 and n3 are CONFIRMED.

| | |
|---|---|
| Reader | second reader, batch M |
| Started | 2026-12-18 07:03:56 UTC |
| Finished | 2026-12-18 07:22:07 UTC |
| Brief | BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc |
| Referee's files | RR26/FINDINGS.md (md5 0321a7cbcdb414518d470a0069665c83), RR26/patches.json (md5 dd78662fe97ba5273ead9830341ae72d, 21 patches) |
| Final patches | RR26/patches.final.json (md5 691dc22aff6c269144fba958577edca4, 22 patches) |

Chapter files as read, with their md5s:

| File | md5 | Notes |
|---|---|---|
| 39-s20-boost.md | 88a5dd79d57c49dc11cd5a6132b57029 | 1471 lines; the same file the referee read |
| 36-s17-null-infinity.md | d0a0f00b2ac0277e80e68380d2ab373f | |
| 40-s21-parameters.md | 5d16c47e351684da58bfcbf1174e9a54 | |
| 41-s22-kerr-face.md | 2b7a7be9fae684d7c26199b8c7fbeebf | |
| 42-s23-augmentation.md | 3ac97a4542307532b4415abe32871913 | |
| 43-s24-tame.md | 89da882f77c317bd97fe1f7729d92d19 | |
| 71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | |
| 38-s19-forward-cone.md | 98731dd841f9f16ad443bba00224aa8c | |
| 35-s16-iota-plus.md | bfd248965b938c68023768592a952d6c | |
| 29-s10-nash-moser.md | d032171d882683f9e46c0377c0d1adf0 | |

The two tools, as run on the copies: assemble.py has md5 d959d1a073431fc9b5940f4cbf7f9e2e and lint.py has md5 1700b9502f4b0f0e7f5dd566d8f43c71.

All line numbers below are in P/chapters/, as the files stood before any patch.

## 1. RR26-M1 — CONFIRMED, grade M

### The finding

Two pieces of text disagree:
- The statement of prop:iii-i6-2-1 (39:1268–1270) takes α_K ∈ (2, min(a_K, 2 + ε_ind, 5/2)), "with ε_ind that of [[prop:iii-g4-5-1]]".
- prop:iii-g4-5-1 (36:1634–1639) puts its remainder in H^(∞,ℓ_scf+1,α+ε_Υ−ε,…), a gain at tf of ε_Υ, not ε_ind. Its proof (36:1709–1711) takes that gain from lem:iii-g4-4-3.

The chapter says the two constants are different at 36:1103–1108. At 36:1106, ε_Υ ∈ (0, ½) is the gain at tf; ε_ind (34:451–457, eq:iii-f1-2-2) is the indicial gap of L̂_b(0).

### Why the proof falls short

Steps 3.2–3.4 (39:1347–1370) write the gain as ε_ind at every tf weight:
- 2 + ε_ind − 2ε for f̂_4 and F_4^±;
- α + 2 = ε_ind − 2ε for prop:iii-h-3-2;
- β_tf := ε_ind − 2ε for lem:iii-i2-4-2.

What the cited proposition gives is ε_Υ. So what the steps prove is:
- Step 3.3 needs α + 2 ∈ (0, 1) (eq:iii-h-1-1). With the gain ε_Υ, that is ε_Υ − 2ε > 0.
- Step 3.4 needs β_tf − β_zf ∈ (0, 1), which is ε_Υ − 2ε − (α_K − 2) > 0.

That is α_K − 2 < ε_Υ − 2ε, not α_K − 2 < ε_ind.

### Is it a real gap at the paper's own constants?

Yes. Ch 49 makes ε_ind ≥ ε_Υ (71:6366–6367: "ε_ind := min(1, ε_ind(h)) ≥ ε_Υ, so ε_g = ε_Υ"), and at the computational point ε_ind is far larger:
- ε_Υ = 1.4619·10⁻¹⁰;
- ε_ind = δ_50 > 1.9301·10⁻⁸;
- δ_50/ε_Υ > 132.77.

So the statement asserts the extraction on a range about 133 times wider than its proof reaches.

### Does the text already handle it?

Only downstream:
- Ch 32 calls the proposition only with α_K < 2 + ε_g (def:s21-eps-g, 40:151–159; uses at 40:47, 161, 960, 1043–1046 and 1064).
- Ch 49 sets ε_g = ε_Υ.

That keeps the paper's main line sound, but the proposition as stated remains unproved on [2 + ε_Υ, 2 + ε_ind). The brief says "An M that the text itself already handles elsewhere is less". That rule would apply only if the statement itself were covered somewhere, and it is not. I keep the grade M.

The same is true of the comparison with [Hin26], checked by identifier only:
- Prop 9.35, (9.87) of arXiv:2606.28253v2 gains ε_ind at tf. The Kerr case there has the larger gain, which explains the slip.
- Prop 11.34 there takes ε_K < ε_ind.

### The repair

Nine patches replace ε_ind by ε_Υ in the statement and in the tf weights of Steps 3.2–3.4, at 1269, 1347, 1349, 1360, 1361, 1364, 1368, 1369 and 1370. I checked the patched proof step by step:

1. prop:iii-h-3-2 applies at α + 2 = ε_Υ − 2ε ∈ (0, 1) for ε < ½ε_Υ.
2. lem:iii-i2-4-2 applies with β_tf = ε_Υ − 2ε and β_zf = α_K − 2. The difference lies in (0, 1) exactly when α_K − 2 < ε_Υ − 2ε.
3. lem:iii-i3-1-2 (a) gives f̂_5 the tf weight 2 + ε_Υ − 2ε.
4. The window −ε_ind < w < ℓ^max_K at 1343 is an indicial window. It correctly stays ε_ind, and the patched weights still satisfy it.
5. Since ε_Υ < ½, the cap 5/2 becomes redundant but harmless.

Nothing else in the proof used ε_ind as a gain. After the final patches, ε_ind remains in the chapter only at 199 (a description of [Hin26]), 1280 (Hin26's ε_K < ε_ind), 1343 (the window) and the new sentence at the end of the proof. All four are correct uses of the indicial constant.

### Does the repair weaken a statement that later text relies on?

No. I searched every chapter for prop:iii-i6-2-1. Every use that states a range takes α_K < 2 + ε_g ≤ 2 + ε_Υ:
- 40-s21: 47, 161, 960 (lem:iii-i8-3-1, α_0 < 2 + ε_g), 1043–1046 (τ_0 := 2 + ε_g − 2ε, a lower bound for 2 + ε_Υ − 2ε, ε < ½ε_g), 1064 ("the case α_K < 2 + ε_g").
- 41-s22: 110–116, 237, 790, 798, 803–813, 1618.
- 71 (Ch 49): 1321–1324, 1358, 1433–1438; 4882, 4962–4969 and 5067 (weights and costs, no range).

The plain citations with no range (43-s24:96, 372; 44-s25:498; 35-s16:1416) are unaffected. There is no table of constants that carries the proposition's range: no Markdown table row in any chapter names it, and 96-tables.md has no ε constant.

At the computational point, Ch 49 gives ε_K < ε_+ < μ(h) ≤ μ_G < ε_Υ ≤ ε_ind (71:6367). So the rates the paper uses (α_K ∈ (2, 2 + ε_K)) lie inside the corrected range.

### The last M1 patch, changed

The referee's tenth patch replaces "The range α_K − 2 < ε_ind is that of [Hin26]." (39:1471) with a sentence that ends "whence its range α_K − 2 < ε_ind". That ending is wrong in two ways:
- [Hin26]'s range is α_K − 2 < ε_K with ε_K < ε_ind (Prop 11.34). Line 1280 of this chapter says the same: "α_K ∈ (2, 2 + ε_K) with ε_K < ε_ind".
- So [Hin26]'s range is not ε_ind, and the closing clause would contradict line 1280.

My replacement keeps the referee's point and drops the clause:

> The range α_K − 2 < ε_Υ is set by
> the gain ε_Υ at tf of [[prop:iii-g4-5-1]]; the gain of [Hin26, Proposition 9.35] is ε_ind.

The patches keep id RR26-M1.

## 2. RR26-m1 — MODIFIED, grade raised from m to M (no effect downstream)

### The finding

lem:iii-i6-1-3 (39:1227–1244) concludes that the first component lies in H^(∞,(3/2−ε,1−ε,0))_b, with zf weight 0. The proof's last line says "zf-weight 0 and the tf-weight 2 − ε".

The component carries the profile w_e = χ_zf v₀, with v₀ independent of σ and nonzero. These spaces are L²-based with the density |dσ/σ|. By lem:iii-i3-1-1 (a) (39:170–188, γ_zf < j with j = 0), such a profile has zf weight γ for every γ < 0, but not γ = 0. So the zf weight is −ε, as the referee says.

### Why the grade goes up

The referee grades this m, saying the 1 − 2ε summand absorbs it. That is not right for the lemma itself. Weight spaces are nested, so adding a summand of better weight cannot put w_e into zf weight 0.

The lemma's stated conclusion is therefore false as written. By the brief's rule ("An m that in fact breaks a result is an M"), the grade is M.

### Why nothing downstream breaks

Every use already allows the ε:
- 39:1387–1396: the use in eq:iii-i6-2-9 needs zf weight > α_K − 2. −ε does not exceed it, but the piece enters through U_r at weight 1 − 2ε, and the referee's fourth patch writes exactly that.
- 40:1076 already writes "at least α_i − 1 − ε".
- 71:4966 gives a weight with no zf claim.

My constants check confirms the comparison: every piece of eq:iii-i6-2-9 has tf and zf weight at least 1 − 2ε > α_K − 2, with the zf weight −ε as well as with 0.

### The patches

All four are kept: 1233, 1244, 1394 and 1396. They are correct and complete. The 1396 patch removes an inclusion that is now the identity.

## 3. RR26-n1 — CONFIRMED

The constant c := (2C_f)⁻¹ at 39:151 collides with the c of "Throughout, c ≤ 1/(8√5)" at 39:167. The four patches rename it c_f at 151, 153 (twice) and 156.

I checked that this changes nothing else:
- c_f appears nowhere else in Ch 31.
- Elsewhere in the paper it appears only in 65-harmonic-structure.md, with a local meaning that does not reach this chapter.
- No later line of Ch 31 uses the renamed constant.

All four patches are kept.

## 4. RR26-n2 — CONFIRMED

The parenthesis at 39:1069–1074 says that "if at a rotating b an a_v1 term is present", its v1 tower bottoms out at the stated bound.

By thm:iii-g2-4-2 (35:1694–1721) with 𝒲(w) (36:1183), the v1 root −1 lies outside 𝒲 for ℓ_K < 1 at every b. So no a_v1 term occurs, and the indicative mood claims a case that does not arise.

The referee's two patches turn it into a counterfactual: "Were an a_v1 term present … would be … would hold … as well". That changes no claim. Both are kept.

## 5. RR26-n3 — CONFIRMED

The hypotheses listed at 39:397–402 for prop:iii-i1-2-1 (38:1237–1244) omit ℓ_I ∉ 3/2 + σ_Υ. That hypothesis is part of eq:iii-i2-5-1 (38:1683), which the line already cites.

The patch adds it before the citation and breaks the line. The new lines are at most 120 characters. Kept.

## 6. My own findings

### RR26-r2-1 — n, in this unit, patched

At 39:1280 the text says "The cap 5/2 here is used only in Steps 1–2, through c_K < λ_♯ + 1". But Step 3.5 at 39:1406 also uses the cap: "α_K − 2 < 1/2 < 1 − 2ε".

After M1 the cap is implied by α_K < 2 + ε_Υ, since ε_Υ < ½. So no result is affected, but the sentence is wrong as written.

Patch: "used only in Steps 1–2" becomes "used in Steps 1–2". The new line is 108 characters.

### Cross-unit, m, in Ch 34 and Ch 35 (unit RR29) — reported, not patched

The same slip, ε_ind written for the gain at tf, occurs where the rounds of the augmentation and tame chapters raise the tf weight:
- 42-s23:366: τ_i(ε) = 1 + η_2 + iε_ind − (2 + i)ε
- 42-s23:917: τ_i(ε) = 1 + ε_+ + iε_ind − (5 + i)ε
- 43-s24:97: "(the margin ε_ind − ε)"
- 43-s24:257: "each raises the order by at least ε_ind − ε"
- 43-s24:390: "steps rising by ε_ind"
- 43-s24:818: "tf-weights ≥ 1 + ε_+ + ε_ind − ε"

Each round is a call of prop:iii-g4-5-1 or prop:iii-g4-4-4, which gain ε_Υ. Two other places write the increment correctly as ε_g − ε:
- the Kerr-face chapter, 41:812 and 1618–1619;
- Ch 49, 71:1321–1324, where τ_(i+1) = τ_i + ε_g − ε and ε_g = min(ε_Υ, ε_ind).

The proofs only need some fixed positive increment, and ε_g − ε serves, so no result breaks. The grade is m.

Suggested replacements, for the readers of RR29 to judge:

| Site | Replace | With |
|---|---|---|
| 42-s23:366 | "iε_ind" | "iε_g" |
| 42-s23:917 | "iε_ind" | "iε_g" |
| 43-s24:97 | "ε_ind − ε" | "ε_g − ε" |
| 43-s24:257 | "ε_ind − ε" | "ε_g − ε" |
| 43-s24:390 | "rising by ε_ind" | "rising by ε_g − ε" |
| 43-s24:818 | "1 + ε_+ + ε_ind − ε" | "1 + ε_+ + ε_g − ε" |

They are left out of this unit's patch file, which covers Ch 31 alone. The windows at 42-s23:552 and 43-s24:799, 814–815 and 842 use ε_ind as the indicial gap, correctly, and must not change.

RR29's FINDINGS restates the τ_i formula without flagging this.

### n, outside the unit — reported, not patched

The ε bounds listed at 71:2483–2488 omit the bound prop:iii-i6-2-1 now requires, ε < ½ε_Υ (< ¼). Any listed bound already below it would cover it. This is a gap in a list, not an error.

### Cosmetic note on two M1 patches

The equation lines at 1347 and 1364 carry their {#eq:} labels right-aligned to column 121, as 48 of the 50 labelled equation lines do. The patches shorten those lines by two characters, so the labels move left by two columns.

I left this as it is, because the brief caps new lines at 120 characters. lint.py does not flag it.

## 7. Checks run, and the tools

All jobs ran with the brief's prefix, at nice 19, with single-threaded BLAS and PYTHONDONTWRITEBYTECODE=1, one at a time, with python3 -I.

### The referee's checks (RR26/checks/), all exit 0, all OK

| Check (md5) | What it does | Can it fail? |
|---|---|---|
| weights_extraction.py (7ba14fbe2c70856f2f38fd04e3c84596) | Bookkeeping of the step weights, with the gain read off by hand | Only through its numerical instance at α_K = 2 + 10⁻⁸, which fails with the printed gain and passes with the corrected one. That part is real evidence; the rest restates the patch. |
| zf_weight_and_fourier.py (0381df8d1dc1fcc4429c8eb8733a25be), part A | The L² divergence of a σ-independent profile at γ = 0, j = 0 | Yes. It is a direct, failable test of m1. |
| zf_weight_and_fourier.py, part B | A 30-digit check of an inverse Fourier transform | Orientation only. |
| zf_weight_and_fourier.py, part C | — | Correct. |
| algebra_checks.py (baa599507a782b8490bdb5e3fad65501) | Identity checks | Partly trivial (the Neumann bound, √5); it cannot fail on the questions at issue. |
| build_patches.py (4c234ea9f1af15a46b6ecb932cf1c7a3) | Checks uniqueness, overlap and length ≤ 120, and screens with a short forbidden-word list of its own | Its word list is not lint.py's list. My patch check below runs the house list. |

### My checks (R2-M/checks/)

**r2m_constants.py** (md5 f90917b5d147137823e5756c7b3fa015) uses exact fractions. It exits 0, and every test PASSes.

The constants:
- ε_Υ = 1.4619·10⁻¹⁰ < d_M/2 < 1.46214·10⁻¹⁰;
- 132·1.46214·10⁻¹⁰ < 1.9301·10⁻⁸ < δ_50;
- 5/171 − 7/240 = 1/13680, with z/13680 inside the bracket of d_M;
- δ_50/ε_Υ > 132.77;
- ε_Υ < ½, so the cap 5/2 is implied.

The simulation of Steps 3.2–3.4 as a function of the gain:
- At α_K − 2 = 2.193·10⁻¹⁰, 10⁻⁹, 10⁻⁸ and 1.922·10⁻⁸, all in [ε_Υ, ε_ind), the printed gain ε_ind closes the steps. The proved gain ε_Υ does not: Step 3.4 gets β_tf − β_zf < 0.
- At fractions 10⁻⁶, 0.5, 0.9 and 0.999 of ε_Υ, the proved gain closes them.

The negative controls behave:
- gain 0 never closes Step 3.3;
- the endpoint α_K − 2 = ε_Υ fails.

eq:iii-i6-2-9 holds with zf weight −ε and with 0.

**r2m_patches.py** (md5 e41e93be9d976246322bd930af66bcbc) checks both patch files. It loads lint.py by path for its forbidden-pattern list and its label patterns.

Both the referee's 21 patches and the final 22 pass every per-patch test:
- each old text occurs exactly once, both in the file as read and in the text patched so far;
- no two old texts overlap;
- every line a patch touches has at most 120 characters;
- no forbidden pattern appears in any new text unless it was already in the old text;
- every [[…]] in new text resolves to a label defined in the chapters or exported by OUTLINE.md.

It then copied chapters/, assemble.py, lint.py and OUTLINE.md into three directories under R2-M/tmp/: base, patched-ref and patched-final. It ran `assemble.py --check` and `lint.py --chapters` in each. P itself was never touched, and plain assemble.py was never run.

| Copy | assemble.py --check | lint.py --chapters |
|---|---|---|
| base | exit 0: labels 5511, problems 0 | exit 0: 62 files, 5511 labels, 0 hits |
| patched-ref | exit 0: labels 5511, problems 0 | exit 0: 62 files, 5511 labels, 0 hits |
| patched-final | exit 0: labels 5511, problems 0 | exit 0: 62 files, 5511 labels, 0 hits |

Neither patched copy adds or removes a single hit against base.

### Literature

[Hin26] Propositions 9.35, 11.34 and 11.51 (Step 1.6) were read through the alphaXiv PDF-query tool, by arXiv identifier only. arxiv.org itself is refused by the proxy. No text of the paper, and nothing naming its author or this repository, was sent to any service.

## 8. Contents of RR26/patches.final.json (22 patches, {id, file, old, new}, all in chapters/39-s20-boost.md)

| Id | Count | Status | Lines |
|---|---|---|---|
| RR26-M1 | 10 | Nine as the referee wrote them; the tenth (39:1471) with the new text given in §1 | 1269, 1347, 1349, 1360, 1361, 1364, 1368, 1369, 1370, 1471 |
| RR26-m1 | 4 | As the referee wrote them | 1233, 1244, 1394, 1396 |
| RR26-n1 | 4 | As the referee wrote them | 151, 153 (twice), 156 |
| RR26-n2 | 2 | As the referee wrote them | 1072–1074 |
| RR26-n3 | 1 | As the referee wrote it | 401 |
| RR26-r2-1 | 1 | My own | 1280 |

No REPAIR NEEDED items.
