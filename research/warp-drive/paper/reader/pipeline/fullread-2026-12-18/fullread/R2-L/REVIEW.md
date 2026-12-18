# Second reading, batch L

Written 2026-12-18, 07:24 UTC. The brief is BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc. The paper is P =
research/warp-drive/paper/reader/. Nothing was written in P, and nothing under P/notes, P/proofs, P/pipeline,
STATUS.md or OPEN-WORK.md was read.

## RR17: Ch 23, 32-s13-gauge-potential.md, lines 1–2202. Verdict: CONFIRMED WITH CHANGES

Inputs: the chapter (md5 b45d98ea75680b7a1b484a9bf4fabf87, unchanged since the first reading), the referee's
FINDINGS.md (md5 4fb15d34518efacafd99c1568a79a668) and patches.json (12 patches, md5 66eed13736b5f416c1f3cc9896e06cf4).
The final patch file holds 15 patches. It corrects the first M1 patch, keeps the other eleven referee patches as
they are, and adds three of my own. The file field now holds the bare chapter name.

### Per-finding verdicts

**M1 (ϑ_ℋ = 1 claimed on all of 𝒦; "s > 3/2" at b ≠ b_0). CONFIRMED as M. The repair is MODIFIED: one patch is
corrected and one is added.**

The finding is right. lem:iii-d-5-1 (lines 407–420) computes the horizon matrix from prop:np-10-18 (iii) at b_0
only. With c_v = 0 the matrix is lower triangular with eigenvalues 1, −1 and 0, so ϑ_ℋ = 1 for every γ_(Υ,H) (409,
418). Away from b_0 the lemma gives only "for every δ > 0 there is a neighbourhood" with ϑ_ℋ < 1 + δ in a fixed fibre
inner product (409–410), which is a continuity statement. Yet line 1025 says that 𝒦 satisfies (H1)–(H5) "with
ϑ_ℋ = 1". The following then state s > 3/2 for every b in the neighbourhood:

- prop:iii-d1-4-1 (1244);
- its proof (1316, "hence for all s > 3/2");
- lem:iii-d1-5-1 (1) (1333, with the remark at 1339);
- sec:iii-d2-1 (1373).

thm:i-c-3-1 (22-s03:364, 377) gives the estimates only for s > ½ + ϑ_ℋ, so each of these is stronger than what is
proved. That makes it an M by the rubric, as a statement stronger than what is proved, even though the claim is
probably true (see the alternative below).

The referee also says that "the Kerr analogue says the value moves". That is not evidence: what Kerr shows is that
the γ-dependence enters through c_v ≠ 0, and here c_v = 0. The grade does not rest on it.

The six referee patches are sound, with one exception. Patch 1 replaces "ϑ_ℋ = 1" at 1025 with "ϑ_ℋ < 2" outright.
That drops the exact value at b_0, which two later chapters cite from this section:

- 65-harmonic-structure.md:362, "P̂ satisfies (H1)–(H5) with ϑ_ℋ = 1";
- 66-harmonic-rate.md:692, "ϑ_ℋ = 1".

Both are at 𝗉_0. The corrected patch reads "with ϑ_ℋ < 2, and ϑ_ℋ = 1 at b_0 ([[lem:iii-d-5-1]])". It keeps both
citations true. ϑ_ℋ < 2 holds on a small enough 𝒦 by the lemma's δ-statement with δ < 1.

The referee says no later result needs s close to 3/2, and inside Ch 23 that holds:

- 580–581 (prop:iii-d-6-1) already uses s > 3/2 + δ;
- 1029 fixes s > 5/2;
- the uses at 1453–1466, 1505, 1552, 1573 and 2067–2070 need only the kernel or ⋂_s.

**The repair is incomplete outside the chapter.** Ch 37, 46-s27-nonlinear.md:1733–1736, is clause (AP3) of
def:vi-c-admissible. It says "there is a neighbourhood ℬ(γ_(Υ,H)) of b₀ … such that for every b ∈ ℬ(γ_(Υ,H)) … as a
map 𝒳_0 → 𝒴_0 for every s > 3/2 … this is the conclusion of [[prop:iii-d1-4-1]]". prop:vi-c-adm-exist (1771–1773)
proves (AP3) by quoting prop:iii-d1-4-1. Once prop:iii-d1-4-1 is patched, (AP3) as written is no longer its
conclusion, and that proof breaks. Patch RR17-r2-1 brings (AP3) into line ("for every s > ½ + ϑ_ℋ, ϑ_ℋ the horizon
threshold of (□^Υ_b)^(·)"). The uses of (AP3) need only invertibility at some admissible s, or the kernel, so none
of them needs s near 3/2:

- thm:vi-c-adm-holds (i) (1923–1925);
- prop:iii-f2-3-1;
- rem:iii-f3-2-3;
- prop:iii-f3-4-1.

The remark after lem:iii-d-5-1 (422–423) says that in dimension 4 + 1 the threshold "for this c_(Υ,H) … is exactly 3/2
for every γ_(Υ,H)", with no b_0. Read with the referee's patch 5 ("At b_0 the threshold is 3/2") it now contradicts
the repaired statements. This is my patch RR17-r2-2 (n).

*Alternative repair (optional, not in the patch file; REPAIR NEEDED only if the author prefers to keep "s > 3/2"
on 𝒦). Confidence about 80 %.* Prove ϑ_ℋ = 1 at every b near b_0, with fibre inner products that depend on b. The
sketch:

- (a) The Myers–Perry horizon generator K = ∂_t + Σ Ω_i (rotation in the i-th x-plane) preserves |x|, so
  c_H(K) = 0 for c_(Υ,H) = −½χ(|x|)d|x|.
- (b) At the horizon radial set ζ ∈ N*ℋ = span(K^♭), so the gauge modification there is the rank-one map
  u ↦ 2γ_(Υ,H) ζ g⁻¹(c_H, u), with image span(K^♭).
- (c) K^♭ is an eigen-covector of the unmodified endomorphism with eigenvalue ±κ, because K^a∇_aK_b = κK_b on a
  Killing horizon. The modification therefore adds g⁻¹(c_H, K^♭) = c_H(K) = 0 to that eigenvalue and leaves the
  quotient unchanged.
- (d) The unmodified spectrum relative to β₀ = κ is {1, −1, 0, imaginary}, with 1 simple. So ϑ_ℋ = 1 for an inner
  product adapted to b, which is allowed by (O3) at 20-s01:159 ("with respect to some fibre inner products").

This matches b_0, where the γ-terms of lem:iii-d-5-1's matrix sit only below the diagonal. Step (d) for the full
Myers–Perry family, and the uniformity of the adapted inner products across 𝒦, are not checked here. That is where
the remaining 20 % lies. The weakening patches are the economical repair, and nothing downstream needs more.

**m1 (line 1556, "α″ < 2"). CONFIRMED, grade m, patch correct.** The source has weight α + 1 with α in the gap,
α < ι^Υ_(s1,2) < 9/4 (eq:iii-d-4-2, 216–220). lem:iii-d1-5-1 (1) maps source weight α′ + 2 to solution weight α′ for
α′ in the gap, so the solution lies in H̄_b^(∞,α−1) with α − 1 ∈ (1, 5/4). "Every α″ < 2" would need weights past
ι^Υ_(s1,2) − 1 < 2. A ρ^(ι−1) term does occur generically there, so the sentence is wrong as written. The
conclusion survives: (δ*_(g_b))^(0) of an H̄_b^(∞,α−1) function is O(ρ^α) with α > 2, which is what 1557–1560 use.
The referee's patch says exactly this. It is a gap that one sentence closes, so m.

**n1 (lem:iii-a-1-4 and lem:iii-a-1-5 called scalar). CONFIRMED, patches correct.** sec:iii-a-1-1
(30-s11:1272–1330) sets up (E1)–(E3) for ℂ^(N_E)-valued operators, and lem:iii-a-1-4 (30-s11:1499) and
lem:iii-a-1-5 (1547) are stated for them. Both patches resolve and occur once.

**n2 ("where Kerr has three"). CONFIRMED.** At b = (m, 0) the comparison is with Schwarzschild, whose spatial
isometry group SO(3) has three rotations. Kerr has one.

**n3 (ḡ for the flat metric in prop:np-10-18 (iv)). CONFIRMED.** At 327 and 356 the reference metric is
−dt² + dr² + r²g_𝕊 in the static time, which is η in the chapter's notation (1586). ḡ is the Minkowski model in the
time t̄ = t_* + |x| (77), and 1436 records ḡ − η ∈ |x|⁻²C^∞, so the two differ. Line 112's η uses the time of
eq:iii-b-3-6, but each η is defined where it is used, so the rename is safe. No other text quotes prop:np-10-18 (iv).

### My own findings

- **RR17-r2-1 (completes M1; carries M1's grade).** 46-s27-nonlinear.md:1734–1736. (AP3) of def:vi-c-admissible
  restates prop:iii-d1-4-1 with "s > 3/2" on the whole neighbourhood of b₀. Patched to s > ½ + ϑ_ℋ, which keeps
  prop:vi-c-adm-exist's one-line proof at 1771–1773 valid.
- **RR17-r2-2 (n).** 32-s13:422–423. The remark states the exact threshold 3/2 for every γ_(Υ,H) without "at b_0".
  Patched to "dimension 4 + 1, at b_0, it is the same …".
- **RR17-r2-3 (n).** 32-s13:1559. "((δ*_(g_b))^(0) − (δ*_(g_m))^(0))ω̆′_(b_S) ∈ ρ⁵C^∞" is wrong as written.
  ω̆′_(b_S) has index set (1, 0) ∪ (1 + ℰ_ind), not smooth, and the difference operator lies in ρ⁴Diff_b⁰. The term
  is therefore in 𝒜^((5,0)∪(5+ℰ_ind)). The conclusion O(ρ^(2+ϵ)) is unchanged. Patched accordingly.

**Out-of-unit flag (not graded, for the Ch 25 unit).** 34-s15-linearised.md:876–882, cor:iii-f2-1-2. Near b_0 it
proves ϑ_ℋ < ϑ_L + δ but concludes Fredholm and invertibility "for s > ½ + ϑ_L". This is the same shape of gap for
L_b, and it does not derive from the Ch 23 statements. Line 873 ("the regularity s is chosen accordingly, once")
suggests that a fixed s with margin is what is used, so it is probably harmless. The Ch 25 reader should check it.

### Downstream survey (every later use, every chapter)

I grepped all chapters for the labels prop:iii-d1-4-1, lem:iii-d1-5-1, sec:iii-d2-1, sec:iii-d1-1 and lem:iii-d-5-1,
and for "s > 3/2", "3/2 + ϑ", "ϑ_ℋ = 1" and "threshold". Each hit was read in context.

- Ch 23: listed above. Nothing but the M1 sites states s > 3/2 off b_0.
- Ch 25 (34-s15) lines 74, 1138, 1155, 1196, 1237, 1246, 1283, 1301, 1513, 1522 and 1925 use kernels, ⋂_s or their
  own s > ½ + ϑ_L. This is fine apart from the flag above.
- Ch 37 (46-s27): (AP3) at 1733–1736 needs the patch RR17-r2-1. Its consumers are fine.
- 65-harmonic-structure:362 and 66-harmonic-rate:692 are at 𝗉_0 and cite ϑ_ℋ = 1, which the corrected patch 1
  keeps. 65:456 ("s_c > 3/2 + ϑ_ℋ = 5/2") is at b_0 and fine.
- 70-resolvent-bounds (882, 1691–1698) and 71-explicit-constants (56, 71–85, 1359–1914, 3777–3803) quote no Sobolev
  threshold derived from these statements.
- Front matter, 03-theorems:43 and 07-data use H^s(S³) data norms, which are unrelated. 90-scope and the appendices
  95, 96 and 98 have no Sobolev threshold derived from these results.

### Patch checks

All 15 final patches pass the brief's tests:

- each old text occurs exactly once;
- the longest resulting full line is 116 characters (the test covers the whole edited line, not only the new string);
- no file names, program names or code appear in the text;
- every [[label]] resolves.

The coordinator's checker (S/fullread/chkpatch.py) reports "12 patches, 0 bad" for patches.json and "15 patches,
0 bad" for patches.final.json.

I copied assemble.py, lint.py, OUTLINE.md, STYLE.md and chapters/ to two scratch trees:

- R2-L/tmpP-base, unpatched;
- R2-L/tmpP-final, with all 15 patches applied.

On both, `assemble.py --check` exits 0 ("labels 5511, computations cited 0, problems 0") and `lint.py --chapters`
exits 0 ("62 file(s), 5511 label(s) defined, 0 hit(s)"). Neither was run on P.

### The referee's checks (run and read)

All were run with the brief's job prefix, nice 19, one thread, Python 3.13.18.

- c1_model_indicial.py: ALL OK. It computes the Minkowski model of □^Υ from first principles in Cartesian coordinates
  with sympy and compares the indicial matrices, N_1 and the determinants against the matrices typed from the chapter.
  It can fail, so it is evidence for eq:s13-nsl, lem:s13-dim-four and eq:s13-dets.
- c2_model_states.py: ALL OK. It covers the root facts and expansions of the indicial roots, the closed form of
  ι_(s1,2) = 2 + z/12 + O(z²), and the 3 + 1 comparison. The grid bound is labelled orientation only, correctly.
- c3_tangherlini.py: ALL OK. It checks symbolic Tangherlini identities for the l = 1, 2 operators, the l = 0
  stationary solutions, [□, t_*] near infinity and h_A.
- c4_lambda.py: ALL OK. Exact rational arithmetic for eq:tf-lambda-point. The monotonicity is on a sample grid, which
  is stated.
- c5_patches.py: the patch builder. Its long-line test checks only the new strings, at > 121 on the whole text and
  > 120 on the new string, so it would miss a long line formed by joining with old text. The full-line test above
  covers that.

None of c1–c4 bears on M1 or m1. Those were settled by reading, at the sites cited.

### Tools used

Read, grep and sed on the chapters and the referee files. Python 3.13.18 with sympy for the referee's checks. My own
script R2-L/checks/r2_patches.py builds the final patch list and the scratch trees and runs the full-line, label and
wording checks. Nothing was sent to any network service.

## Cross-unit item: cor:iii-f2-1-2 (Ch 25, 34-s15-linearised.md:875–883). Grade m. Patch file R2-L/xunit-34.json

Added 2026-12-18, 07:33 UTC, at the coordinator's request, because the Ch 25 reader had already finished. The
chapter was unchanged (md5 86555dcd5b63c36b3c3266b8c7e14a3d).

**What is proved.** lem:iii-f2-1-1 (806–817) is a statement at b_0. There, in a suitable fibre inner product, ϑ_ℋ "is
any number above ϑ_L", so at b_0 every s > ½ + ϑ_L is admissible. Near b_0 the lemma gives only continuity: for every
δ > 0 there is a neighbourhood of b_0 on which ϑ_ℋ < ϑ_L + δ in a fixed inner product (816–817).

**What the corollary says.** It says "for b near b_0 … with ϑ_ℋ < ϑ_L + δ", with δ bound nowhere in its statement,
and then "Hence, for s > ½ + ϑ_L …" (875–880). The conclusion is correct when the neighbourhood is allowed to depend
on s: given s, take δ < s − ½ − ϑ_L. Read with one neighbourhood for every s > ½ + ϑ_L, it is stronger than what is
proved, which is the shape of RR17's M1.

**Why m and not M.** Unlike prop:iii-d1-4-1 and (AP3), which say explicitly that there is a neighbourhood such that
the conclusion holds for every s, this corollary never fixes the order. Every use fixes s first and takes b near b_0
afterwards, so no result breaks:

- 34-s15:873, "the regularity s is chosen accordingly, once";
- prop:iii-f2-3-1 (1137–1142), at b_0 itself, where every s > ½ + ϑ_L is proved;
- prop:iii-f2-4-1 (1164–1172), whose neighbourhood ℬ(c_0) is chosen after the parameters, s among them;
- sec:iii-f3-1 (1184, 1194–1197) and prop:iii-f3-4-1 Step 0 (1460), both "for b near b_0";
- 37-s18:54 and 70, "a constant regularity s > ½ + ϑ_L";
- 37-s18:375–378, which applies prop:iii-h-3-2 at s, s + k and s + i. The threshold condition only gets easier as s
  grows, so the neighbourhood for s serves the larger orders as far as the threshold goes;
- 46-s27:1917 and 1939, which use only the bound and the compact parameter set {𝗉};
- 71-explicit-constants:486–487 and def:cs-choices (a) (4674–4701), which fix δ = ¼, take ℬ_* inside the lemma's
  neighbourhood and set s_c = 3 > ½ + 9/4. This is exactly the correct order.

The unbound δ and the unstated order make the corollary wrong as written, and one clause closes the gap, so the
grade is m.

**Agreement with the RR17 M1 repair.** The two operators now carry the same structure: the threshold is exact at b_0,
and near b_0 it is bounded by continuity in a fixed inner product.

- For □^Υ_b: ϑ_ℋ = 1 at b_0, ϑ_ℋ < 2 on 𝒦, and prop:iii-d1-4-1 holds for s > ½ + ϑ_ℋ(b) on a fixed neighbourhood.
- For L_b: ϑ_ℋ is any number above ϑ_L at b_0, ϑ_ℋ < ϑ_L + δ near b_0, and the regularity is fixed before the
  neighbourhood.

Both forms are correct. They differ only in which of the threshold and the neighbourhood is allowed to depend on the
other.

The corollary takes from Ch 23 only "the remaining items concerning the metric alone" (sec:iii-d-2 to sec:iii-d-5).
The horizon threshold of L_b comes from lem:iii-f2-1-1, not from lem:iii-d-5-1, so nothing in the corollary rests
on the □^Υ_b threshold that M1 corrects.

Where Ch 25 inverts (□^Υ_b)^(0) or uses its kernel, it never does so at the L_b regularity s: at 1155, 1233, 1253,
1283, 1301 and 1522 it acts on smooth or conormal sections, through ⋂_s or the kernel. So s > ½ + ϑ_L, which can lie
below 3/2 when x > ½, never has to meet the □^Υ_b threshold.

**Patches (RR17-x1, two entries, in R2-L/xunit-34.json).**

- 875–876: "For b near b_0 and the parameters of … with ϑ_ℋ < ϑ_L + δ, and" becomes "Let δ > 0. For b in a
  neighbourhood of b_0 that depends on δ, and the parameters of …, with ϑ_ℋ < ϑ_L + δ, and".
- 879–880: "Hence, for s > ½ + ϑ_L and admissible orders:" becomes "Hence, for s > ½ + ϑ_L, with δ < s − ½ − ϑ_L, so
  that the neighbourhood depends on s, and admissible orders:".

No other text needs a change.

**Checks.** My script R2-L/checks/xunit34.py checks the two patches. Each old text occurs once. They do not overlap
each other, the 15 patches of RR17/patches.final.json or the four of RR21/patches.json (RR21-n3's span at 815–816 is
the nearest). RR20/patches.json is empty, and neither RR20 nor RR21 has a patches.final.json. The longest resulting
line is 108 characters, and no wrapped line starts with "|". Both labels resolve, and the text names no file or
program. The coordinator's chkpatch.py reports "2 patches, 0 bad".

On scratch copies I ran `assemble.py --check` and `lint.py --chapters`, both exit 0 with 0 problems and 0 hits, on:

- R2-L/tmpP-x34: RR17 final plus these, 17 patches;
- R2-L/tmpP-x34all: also RR21's four, 21 patches.

Neither was run on P.
