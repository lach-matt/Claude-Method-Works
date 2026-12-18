# N-S04 — the uses of thm:ii-a1-5-4 (real principal type propagation)

Scope: every use of `[[thm:ii-a1-5-4]]` in the reader's edition, checked for whether the hypotheses hold on the set
the theorem needs. Not examined, by the brief: Ch 18 (27-s08) and Ch 11's prop:i-a-5-2.

Counts: **M 1** (one root cause, at seven use sites), **m 0**, **n 1**.

## 1. What the theorem needs

`thm:ii-a1-5-4` (23-s04:2226–2281). Its proof rests on `prop:ii-a1-5-3` (2074–2222). The two hypotheses are:

- **(A)** For every α ∈ WF′(B) ∩ Char(L), the backward 𝖧-curve from α reaches Ell(E) within time T_0 and stays in Ell(G).
  This is needed on WF′(B) ∩ Char(L) and on the backward segments, which lie in Char(L).
- **(B)** 𝖧𝗌 ≤ 0 on **an open neighbourhood in ᵉ³ᵇS\*M̃** of the union of those segments, up to their first entry
  into Ell(E). The neighbourhood is taken in the whole cosphere bundle, so it contains points off Char(L).

The neighbourhood is essential, for this reason. The commutant of `prop:ii-a1-5-3` has symbol term
Q_ε = 2C_z + 2𝗄_ερ_∞⁻¹𝖧_fρ_∞ + 2(𝖧_f𝗄) log ρ_∞, with 𝖧_f𝗄 = 𝖧_f𝗌 and log ρ_∞ → −∞. So
𝖧_f𝗌 > 0 anywhere on the support of the commutant drives Q_ε to −∞, whether or not the point is on Char(L). The
proof says this itself: the set W is "where 𝖧_f𝗌 ≤ 0 and ρ_∞ < 1", and Q_ε need not be positive off W.

Three further points:

- **Uniformity.** The locally uniform constant needs (B) on the same neighbourhood for every perturbed operator
  (2270–2274).
- **The field is the field of the operator the theorem is applied to.** On Char(L) a positive rescaling ℓ → fℓ
  leaves the sign of 𝖧𝗌 unchanged. Off Char(L) it does not, since H_(fG) = fH_G + G·H_f (c01 C1–C4). So
  neighbourhood monotonicity for P does not give it for W′⁻¹P.
- **The sign on ∂Σ⁻.** There the theorem is used with the forward field −𝖧, so the condition is −𝖧𝗌 ≤ 0.

The same neighbourhood form is carried, consistently, by rem:ii-a1-hypotheses (2283–2295), (O) (2316–2335) and (L4)
(2357–2377). (L4) is the hypothesis set of `prop:ii-a-9-2` and `prop:ii-a-9-9`, which s06's (P1_k) uses. Inside s04
the theorem is cited at 27, 489, 1421, 1563, 2345, 2380 and 2498. Those citations are structural (statement,
induction, index), and they agree with one another.

## 2. Where the orders' sign comes from

Each use takes the sign of 𝖧𝗌 from one of the following. Every one of them gives the sign **on ∂Σ^± only**.

| Source | Text |
|---|---|
| def:ii-c-2-4 (1), 24-s05:834 | ±𝖧𝗌 ≤ 0 on ∂Σ^± |
| prop:ii-c-5-1 (2), 24-s05:1152 | ±𝖧_G𝗌 ≤ 0 on ∂Σ^± over Ω_*, for every g = g_0 + h with ‖h‖ < ε_G |
| proof, sec:ii-c-5-2, 24-s05:1269–1295 | "on ∂Σ⁺"; lemmas ii-c-5-3 to 5-5 (1191–1243) are stated on Σ⁺ |
| slab order, 26-s07:668 | ±𝖧𝗌 ≤ 0 on ∂Σ^± over the region considered, 𝗌 constant near R |
| its extension, 26-s07:672–688 | ±𝖧(ψ_0χ_I) ≥ 0 "on ∂Σ^±" |
| slab order on an r-slab, 26-s07:1255 | ±𝖧𝗌 ≤ 0 on ∂Σ^± over it |
| lem:ii-f-7-3 (b), 28-s09:401–403 and proof 416–426 | non-increasing along the future null-bicharacteristic flow |

The only place that proves monotonicity off Σ is s19's (C3) in lem:iii-i-5-1 (38-s19:540–552). It says "with a margin
off Σ", on W_1 = {|G_3b| < 0.0125|ν|²} and W_2 = {|σ_3b⁻²G_3b| < δ/16}. It covers the χ_ι part for the stationary
G_0 over K⁺ only.

## 3. The uses

| # | Site | Use | Verdict | Grade |
|---|---|---|---|---|
| 1 | 25-s06:1045–1049, (P1) | "provided 𝖧𝗍 ≤ 0 along it"; source prop:ii-c-5-1 (2), "on ∂Σ⁺ for P"; applied to L with the weights of sec:ii-d-1-2 | (B) not established: the sign is on ∂Σ⁺ and for P, not on a neighbourhood and not for the weighted L | M1 |
| 2 | 25-s06:1111–1114, uniformity | needs (B) on the same neighbourhood for every P with ε_P small | as 1 | M1 |
| 3 | 25-s06:1638–1640, (P1_k) | prop:ii-a-9-2 and 9-9, whose (L4) has the neighbourhood form | as 1 | M1 |
| 4 | 26-s07:722, lem:ii-e-3-3 (a) | "at the order 𝗌, with 𝖧𝗌 ≤ 0"; 𝗌 any slab order (668), sign on ∂Σ^± | (B) not established; the printed sign is also wrong on ∂Σ⁻ | M1, n1 |
| 5 | 26-s07:1287, lem:ii-e-5-3 (a) | "with 𝖧𝗌 ≤ 0 along the future field"; 𝗌 a slab order on an r-slab (1255) | (B) not established in the stated generality (see note) | M1 |
| 6 | 28-s09:543–548 | interior {R ≤ 1}, P_+ = N_ι, order 𝗌′ = 𝗌_I; source lem:ii-f-7-3 (b) | (B) not established (see note) | M1 |
| 7 | 28-s09:615–616, lem:ii-f-7-7 (ii) | along the future flow for metrics g_χ⁻¹ + k; source lem:ii-f-7-3 (b) | (B) not established | M1 |
| 8 | 26-s07 lem:ii-e-3-3 (b), lem:ii-e-5-3 (b) | constant orders s_0 < s | 𝖧s = 0 everywhere | sound |
| 9 | 71-explicit-constants:1106, 1130, 1140, 1227 | (D5) lists, and the index increment 2 | index bookkeeping only; no hypothesis is checked there | sound (see route (b)) |
| 10 | 23-s04 internal (§1) | statement, remark, (O), (L4), index | consistent | sound |

**Note on 5.** The r-slabs lie inside the black hole. There the orders of sec:ii-c-5-2 equal s_in, because χ_ι
vanishes for r < (ε_ιδ)⁻¹ and ψ_0(x_I) = 0. For those orders the use is vacuous. But 26-s07:1441–1444 applies the
result to admissible orders that "need not be constant on r⁻¹([m, r^♮])", and thm:ii-e-6-1 (C) does the same. The
definition at 1255 admits orders that are not monotone near Σ.

**Note on 6.** The metric there is exactly ḡ. The site could therefore be closed alone by the χ_ι margins of s19's
(C3) and c02 (F). Site 7 cannot: it needs every metric g_χ⁻¹ + k.

## 4. N-S04-M1 (M) — the orders are monotone on ∂Σ^± only, and thm:ii-a1-5-4 needs a neighbourhood

**What is wrong.** Every use cites a statement that gives the sign of 𝖧𝗌 on the characteristic set only (§2). (B)
asks for it on a neighbourhood in ᵉ³ᵇS\*M̃ of the backward segments. Nothing between the two closes the gap. It is
the same kind of gap as RR12-M1 (s08) and RW12-s01 (s01 prop:i-a-5-2 (d)), and R-W-RR12's "Not examined" section
flagged exactly these sites.

**The gap is real for the definitions as stated (c01, exact).**

- s07's slab order asks only for the sign on ∂Σ^±. Take 𝗌_k = 7 + kρ_K²p, with p = σ⁻²Ḡ_3b near ι⁺.
- 𝖧̄p = −4(1 − ξ̂)p holds identically, so 𝖧̄𝗌_k = 0 on Σ and 𝗌_k is a slab order.
- But at ρ_K = ½, ξ̂ = 1/10, σ = −1, p = −10⁻ʲ, 𝖧̄𝗌_k = 5·10^(−j−1) > 0 for j = 3, 6, 12, 24. It is positive arbitrarily
  near Σ, and Q_ε → −∞ there.
- Controls: k = 0 gives 0, and p > 0 gives the other sign.
- Separately, 𝗌 = ξ/τ has H_G𝗌 ≡ 0 for G = −τ² + ξ², while H_((1+t)G)𝗌 = Gξ/τ² > 0 off Σ. So rescaling, which s06
  does with W′⁻¹P, can destroy neighbourhood monotonicity. Control: a constant f gives 0.

**The conclusions survive for the constructed orders (c02, exact).** The proof at 24-s05:1269–1295 uses Σ only
through bounds on ξ̂ and |η̂|². The derivative identities hold identically off Σ (c02 D1–D4; c01 A1–A5). With P the
normalised symbol and E the perturbation error, the bounds persist:

- **At ℐ⁺**, with |P|, |E| ≤ 1/16:
  - (D5) no ξ̂ ∈ [−½, −1/8), since the maximum of ½ξ̂(2 − ξ̂) there is −17/128;
  - (D6) |η̂|² ≥ 3/32 on ξ̂ ∈ [¼, ½], so 𝖧⁰ξ̂ ≤ −3/16;
  - (D7) |η̂|² ≤ ½ and σ²/|ν|² ≥ 4/7, so ψ = Ψ = 1.
- **On the gluing set U**, for every fibre point of supp χ_ι (E1–E4): |ξ̂_eb| ≤ 2/15, |η̂_eb|² ≤ 64/75 and
  σ_eb²/|ν|² ≥ 225/421. So χ_I = 1 and (U1) holds off Σ. (U2) uses only 𝖧⁰x_I = (ξ̂ − 1)x_I and H_f x_I = 0.
- **At ι⁺**, with |p| < δ/16 (F1): the wrong branch is excluded, ψ = 1, and 𝖧̄f_W ≥ δ/2 on [δ/4, δ/2].
- **Rescaling (D8):** σ⁻¹H_(fG_0)ξ̂ = −2f|η̂|² + P(−x∂_xf + ξ̂ρ∂_ρf), so the sign survives for |P| ≤ 1/(8K) when
  |x∂_xf| + |ρ∂_ρf| ≤ Kf.
- **Controls showing the margin must be thin and is needed:**
  - (D9) at P = 89/200 the point ξ̂ = −3/10, |η̂|² = 1/10 has 𝖧𝗌 > 0;
  - (D8c) at |P| = 1/(4K) the bound is positive;
  - (E5) with |η̂_3b|² = 100δ, |η̂_eb|² = 128/9 > 2;
  - (F2) at |p| = δ the excluded branch is reachable.

**Why M.** s06's global estimate, s07's slab regularity (and through it thm:ii-e-6-1) and s09's forward problem all
need the propagation step. Closing it needs either a new statement and proof in s04, or a strengthened prop:ii-c-5-1
(2) and changes at five or more use sites. Neither is a few sentences.

**REPAIR NEEDED.** There are two routes. Both keep every conclusion.

**Route (b), recommended: give thm:ii-a1-5-4 the second form of the hypothesis, as RW12-s01 gave prop:i-a-5-2 (d).**

1. In (B), add the alternative that 𝖧𝗌 ≤ 0 on Char(L) on a neighbourhood, within Char(L), of the whole backward
   segments.
   - This is not [Hin26c]'s form, which asks for the sign near WF′(B) ∩ Char(L) only. The counterexample of
     rem:ii-a1-hypotheses has 𝖧𝗌 > 0 along the segment, so it violates this form too.
   - The proviso of RW12-s01-1 holds automatically. If dℓ̂ = 0 at a point of Char(L), then 𝖧 = 0 there. The proof
     already shows 𝖧 ≠ 0 along the segments.
2. In the proof of prop:ii-a1-5-3, follow RW12-s01-2:
   - Retract a neighbourhood onto Char(L) and apply Hadamard: 𝖧_f𝗄 = f_− + g̃ℓ̂ with f_− ≤ 0.
   - f_− replaces 𝖧_f𝗄 in Q_ε.
   - The remainder 2ǎ_ε²g̃ℓ̂ log ρ_∞ is the principal symbol of T_ε = ½(Op(q_ε)L + adjoint), with
     q_ε ∈ S^(2𝗄−m+δ).
   - |⟨T_εu, u⟩| ≤ ‖GLu‖_(𝗌−m+1)‖u‖_(𝗌−m+δ). For m ≥ 1 this is absorbed by the lower-order term already carried. All
     uses have m = 2.
3. Carry the same alternative into (O), (L4) and the uniformity clause. For the latter, the sign on Char(L′) for
   each perturbed L′ is what prop:ii-c-5-1 (2) gives for every g in the ball, and g̃ is bounded uniformly. Add one
   sentence to rem:ii-a1-hypotheses.
4. **Cost.** g̃ costs one derivative of the coefficients beyond those in 𝖧𝗌. The index paragraph (d_0 − 2 ≥ M′ + 2)
   and Ch71 (D5)'s increment 2 (71:1227) must be rechecked; probably the increment becomes 3. **I did not confirm
   that Ch71's final bound survives.**
5. **Effect on the uses.** The sign on Char(L) is invariant under the rescalings s06 and s09 use. Sites 4–7 then stand
   as written: site 4 with n1, site 5 with "along the future field". Site 1 needs "along it" read as "on ∂Σ⁺ near
   it". s07's general slab orders and s09's lem:ii-f-7-3 (b) for every k need no change.
6. **Why recommended.** This is the form the house adopted for the same gap twice (W-RR12 route B for s08; RW12-s01
   for s01). It closes every site at once, including the general slab orders and rescaled operators.

**Route (a): keep s04 and strengthen the orders.**

1. State prop:ii-c-5-1 (2) as ±𝖧_G𝗌 ≤ 0 on a fixed neighbourhood {|σ⁻²G_0| < c} of ∂Σ^± over Ω_*. It should hold
   uniformly for g in the ball and for every rescaling by a positive base function f with |x∂_xf| + |ρ∂_ρf| ≤ Kf,
   with c = c(K).
2. Prove it in about 8–10 sentences in the monotonicity paragraph of sec:ii-c-5-2. The identities hold off Σ, and
   Σ enters only through the bounds that c02 carries over with the margins above (s19's (C3) is the template at ι⁺).
3. Then:
   - carry the neighbourhood form in def:ii-c-2-4 (1) and def:ii-c-5-2;
   - s06 (P1): "on a neighbourhood of it";
   - s07: the slab-order definitions (668, 1255) ask for a neighbourhood, and the extension paragraph (672–688)
     proves the margin for P^ext by the same argument;
   - s09: lem:ii-f-7-3 (b) and its proof give the neighbourhood for every k in the ball, and 513, 740, 1170 and 1191
     inherit it.
4. No change to s04 or Ch71. This route needs more edits, and the rescaling and gluing margins have to be carried
   at each site.

## 5. N-S04-n1 (n) — the sign at 26-s07:722

On the characteristic set over M° the proof of lem:ii-e-3-3 (a) uses both ∂Σ⁺ and ∂Σ⁻. On ∂Σ⁻ a slab order has
𝖧𝗌 ≥ 0, so "with 𝖧𝗌 ≤ 0" is wrong there. Line 1287's "along the future field" is right and needs no change.

Patch (patches.json, the resulting line is 116 characters):

- old: `with 𝖧𝗌 ≤ 0) controls ũ there.`
- new: `with ±𝖧𝗌 ≤ 0 on ∂Σ^±) controls ũ there.`

This is the correct wording under route (b). Under route (a), the M1 repair would change "on" to "near".

## 6. Checks

The checks are in `checks/`. They were run with `python3 -I` (Python 3.13.18, sympy 1.14.0, mpmath 1.3.0). They are
exact, and each has negative controls.

- **c01_gap.py — 19 PASS.** (A) the ι⁺ identities; (B) a slab order with 𝖧𝗌 > 0 arbitrarily near Σ; (C)
  rescaling.
- **c02_margins.py — 20 PASS.** (D) ℐ⁺ identities and margins, with rescaling; (E) the gluing set; (F) ι⁺.

Patch check: `chkpatch.py N-S04/patches.json` reports "1 patches, 0 bad". The old string occurs exactly once.

Overlap: I searched every patch file under fullread/ that names 26-s07-energy.md (RR11, RR14 and R2-H's copy of
RR14). Near line 722 there are RR11-m2 (715), RR11-r2-1 (720–721) and RR11-m1 (727). None overlaps n1, whose old
string sits at characters 51486–51516 of the file, on line 722.

## 7. Files read (md5 at read time)

| File | md5 |
|---|---|
| 23-s04-compactified.md | 498bf0726d3a50379d0ffb38d01b3489 |
| 24-s05-dynamics.md | abecb1c6d11d31d3ab4355fc1457ef14 |
| 25-s06-regularity.md | 2583b69b691c637050f806298336d81e |
| 26-s07-energy.md | 2a1fb9ba24ca49141801283b0550ea60 |
| 28-s09-forward.md | 745e5d3b1ba705eb2fbbaf8b89d56265 |
| 38-s19-forward-cone.md | 98731dd841f9f16ad443bba00224aa8c |
| 71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c |

Also read: fullread/RR12/FINDINGS.md, fullread/R-W-RR12/REVIEW.md and the RR11 and RR14 patch files.

## 8. Confidence

- That the cited results do not establish (B) at the seven sites: high, about 90%.
- That the conclusions survive: about 85%. Route (a) is verified exactly for the constructed orders. Route (b) is the
  device the paper already uses in s01.
- The open item is route (b)'s derivative count in Ch71 (D5).
