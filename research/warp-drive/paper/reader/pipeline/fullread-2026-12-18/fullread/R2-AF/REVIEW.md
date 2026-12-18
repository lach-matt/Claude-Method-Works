# Second reader, batch AF: unit N-S04

Written 2026-12-18, finished at about 08:40 UTC (date -u gave 08:38:45 just before writing). Brief: BRIEF-RR2.md, md5
aa9d85e7. Inputs, all checked against the md5s in the launch message before reading: N-S04/FINDINGS.md 80124b38,
N-S04/patches.json 7049e9be, N-S04/checks/c01_gap.py and c02_margins.py. Chapters read, at these md5s: 23-s04 498bf072,
24-s05 abecb1c6, 25-s06 2583b69b, 26-s07 2a1fb9ba, 28-s09 745e5d3b, 38-s19 98731dd8, 71-explicit-constants d20a4a1c,
20-s01 37499aa4. I also read R-W-RR12/REVIEW.md and R-W-RR12/patches.final.json for the device of RW12-s01, but I did
not review the Ch 18 or Ch 11 repair itself.

## Verdict: CONFIRMED WITH CHANGES

- **N-S04-M1 (M): CONFIRMED at grade M. REPAIR NEEDED, left open.** The referee wrote no patch for it, and W-NS04 is
  drafting the repair. I recommend route (b). Below I add six items the repair must cover, and I correct one order in
  the referee's sketch.
- **N-S04-n1 (n): CONFIRMED.** The patch is kept unchanged, so N-S04/patches.final.json is byte-identical to
  patches.json (md5 7049e9be74f1aaa357f8d1dfa0ad5aa5).
- **The changes** are to the referee's text, not to the patch:
  - two slips, at FINDINGS.md:88 and :131;
  - the additions to the route (b) sketch;
  - one tentative observation of my own, at grade n with no patch.
- **The Ch 49 open item is resolved.** Under route (b) the (D5) increment stays 2, and d = 20,180 is unchanged in any
  case.

## N-S04-M1: hypothesis (B) of thm:ii-a1-5-4 is cited at a weaker form than it states

**CONFIRMED, grade M.**

### 1. Is (B) needed on a neighbourhood? Yes, as the proof is written.

- **The theorem asks for a neighbourhood.** Hypothesis (B) (s04:2236) asks for 𝖧𝗌 ≤ 0 "on a neighbourhood in ᵉ³ᵇS*M̃"
  of the backward segments.
- **The proof uses the neighbourhood, and does not handle points where the sign fails.** prop:ii-a1-5-3 places the
  flow box "in the set where 𝖧_f𝗌 ≤ 0" (s04:2141).
  - The box is {|y| ≤ δ_1}, a full ball in the cosphere bundle. It is not a subset of Char(L), so it contains points off
    Char(L).
  - The commutant ǎ_ε = χ_∞ρ_∞^(−𝗄)φ_ε e^(−C_z z)χ_sχ_eψ_y is supported on that box. Its symbol Q_ε contains the term
    2(𝖧_f𝗄) log ρ_∞, which goes to −∞ at fibre infinity wherever 𝖧_f𝗄 > 0. No choice of C_z compensates.
  - The proof says "off W, Q_ε need not be positive" (2165) and deals with that only through the ζ cut-off at the ends
    of the box. Points in the middle of the box where the sign fails are not handled.
  - The uniformity paragraph again needs 𝖧′_f𝗌 ≤ 0 "on the same neighbourhood" (2213).
- **c01 B5 shows the divergence** (Q_ε → −∞ where 𝖧𝗌 > 0).
- **This is a gap in the citation and the proof, not in the mathematics.** Off Char(L) the operator is elliptic, so the
  bad term can be written as a multiple of ℓ and absorbed. That is route (b), which is the standard proof of real
  principal type propagation. The conclusion is very likely true, but the paper does not prove it in the form its
  users cite.

### 2. Does any source already supply the neighbourhood sign? No.

Every source I read gives the sign only on ∂Σ^± (or on Σ):

- **s05:**
  - def:ii-c-2-4 (1), at 834, gives ±𝖧𝗌 ≤ 0 on ∂Σ^±.
  - prop:ii-c-5-1 (2), at 1152, gives ±𝖧_G𝗌 ≤ 0 on ∂Σ^± over Ω_*, for g in the ball.
  - Lemmas ii-c-5-3 to ii-c-5-5 are stated on Σ.
  - The construction (1247–1320) works "on ∂Σ⁺". It uses 𝖧^(eb) and 𝖧^(3b), which are positive multiples of 𝖧_G only
    on Σ⁺ (1210–1212).
- **s07:** the slab orders (668, 1255) are defined by "±𝖧𝗌 ≤ 0 on ∂Σ^±", and the extension paragraph (672–688) extends
  only in the t-slab collar.
- **s09:** lem:ii-f-7-3 (b) (401–403) and its proof (416–426) work on ∂Σ^±, using dilation invariance on {R ≤ 1}.
- **s19:** the only proof of monotonicity off Σ is lem:iii-i-5-1 (C3) (s19:540–552, and 753 for nearby b). It gives a
  margin off Σ on W_1 ∩ W_2. But it lies in a later chapter, covers only the χ_ι part for the stationary G_0 over K⁺,
  and none of the seven sites cites it.
- **s02:** rem:i-b-relation (s02:229) asks for neighbourhood monotonicity of s02's own orders, not of these.

### 3. The counterexample, by my own route (R2-AF/checks/c03_own_route.py, 28 PASS)

- **A. The 3b identities, derived independently.** I derived them from the canonical Hamilton equations of
  G = −2τρ + ρ² + Q/r², with σ_3b = rτ, ξ_3b = rρ and Ḡ_3b = r²G, not from the paper's 3b formula.
  - A1–A4 give 𝖧̄ξ̂, 𝖧̄ρ_K, 𝖧̄ϱ and 𝖧̄f_T as printed.
  - A5–A6 give 𝖧̄p = −4(1 − ξ̂)p for p = σ⁻²Ḡ_3b, and the same for |η̂|². Both hold identically.
  - These agree with c01's A1–A5.
- **B. The mechanism in general.** For any G and any h, H_G(Gh) = G·H_G h. So 𝗌_k = s_0 + kGh satisfies
  𝖧𝗌_k = 𝖧s_0 on Σ, and 𝖧𝗌_k = 𝖧s_0 + kG𝖧h off Σ.
  - Such an order is a slab order in the sense of s07:668.
  - It is monotone on no neighbourhood of a point where 𝖧h ≠ 0.
  - At an interior point, (t, r) = (3, 50), 𝖧𝗌_k takes both signs at distances 10⁻³, 10⁻⁶ and 10⁻¹² from Σ.
  - Controls: with h constant along the flow, or with k = 0, the value is 0.
  - c01's order 7 + kρ_K²p is the case Gh = r²G·ρ_K²/σ², so the referee's counterexample is one instance of this.
- **A slip in the referee's text.** FINDINGS.md:88 prints 𝖧̄𝗌_k = 5·10^(−j−1). c01 itself prints 1/20000 at j = 3,
  that is 5·10^(−j−2). The sign, and the conclusion, are unaffected.

### 4. Positive rescaling can destroy monotonicity off Char. CONFIRMED.

- **The fields differ by a factor.** The e3b symbol of s06's L = W⁻¹P is G_e3b = t_*rG (s06:66). s05's proof uses the
  3b field of G_3b = r²G. So G_e3b = ρ_K⁻¹G_3b (c03 C0).
- **My own example.** F = Q/τ² is invariant under H_{G_3b} (C1), so it is monotone on every neighbourhood.
  - But H_{G_e3b}F = 2G_3bQ/(rτ³) (C2).
  - At the test point this is +4.4·10⁻⁵ on one side of Σ and −4.4·10⁻⁵ on the other, at distance 10⁻⁶ (C3).
  - On Σ, H_{G_e3b}F = 0 (C4).
- **The general reason.** H_{fG} = fH_G + G·H_f, so monotonicity on Σ survives a positive rescaling and monotonicity
  on a neighbourhood does not.
- **Consequence.** This matters for every L′ = W′⁻¹P of s06:68–75. Even s05's own proof field and the field of s06's L
  disagree off Σ. c01's C1–C4 make the same point with a different example.

### 5. The c02 claim (the constructed orders are monotone on a uniform neighbourhood): supported, not proved

I ran c02 and got 20 PASS. The controls D8c, D9, E5 and F2 do fail when their condition is broken, so the check can
fail. What each part shows:

- **E (the gluing set, off Σ):** exact arithmetic.
- **D (near ℐ⁺) and F (near ι⁺):** these rest on an assumed symbolic bound for the perturbation |E|, and F1 samples a
  grid.
- **What c02 does not check:**
  - rescaling at ι⁺;
  - general slab orders (s07);
  - s09's 𝗌′ and 𝗌_I under every metric g_χ⁻¹ + k_ε.

So c02 shows that route (a) is plausible for s05's constructed orders. It does not show that route (a) closes the
seven sites.

### 6. Grade

M is right. The theorem carries the propagation step at seven sites in four chapters of the forward problem. Each site
cites a hypothesis weaker than the one the theorem states, and the proof does use the stronger one. The conclusion is
very likely true (point 1), so this is not C. The repair is more than a phrase, so it is not m.

### 7. Which route is sound and cheaper: route (b), with confidence high on soundness and medium-high on cost

**Route (a)** strengthens prop:ii-c-5-1 (2) to monotonicity on a neighbourhood and edits the sites. It costs more:

- s07 states its lemmas for every slab order, and point 3 shows the class as defined admits orders that fail. So s07's
  definitions (668, 1255) would have to change, not only prop:ii-c-5-1.
- def:ii-c-2-4 (1) is used widely: eleven times in s18, and in s19, s08, s10 and Ch 65.
- Point 4 means each site would need a margin that survives its own rescaling W′ and the perturbation in the ball.
- s09's orders would need the margin for every metric g_χ⁻¹ + k_ε (site s09:615).

**Route (b)** adds a second form of (B): ±𝖧𝗌 ≤ 0 on ∂Σ^± (on Char(L)) near the segments. It proves that form by the
Hadamard device of RW12-s01-2:

- write 𝖧_f𝗄 = f_− + g̃ℓ̂, with f_− = (𝖧_f𝗄)∘π ≤ 0;
- the term g̃ℓ̂ is the principal symbol of T_ε = ½(Op(q_ε)L + L*Op(q_ε)*), and it is absorbed through ‖GLu‖.

The definitions are untouched, and every site keeps its present source with a change of wording. It is also the
standard proof. Items the writer must cover:

1. **lem:ii-a1-4-1 (iii).** This is an operator inequality for every w ∈ H^(K′), applied in Step 2 at w_t = T_tv
   (s04:1872–1965). It must allow the extra term Re⟨T_εw, w⟩, with the t → 0 limit taken as in Step 1. The
   alternative is to state the device inside prop:ii-a1-5-3, as RW12-s01-2 does. R-W-RR12 flagged the same risk.
2. **The perturbation clause** (s04:2246, proof 2252–2281). A perturbed curve need not be characteristic for L′.
   Where the box misses Char(L′), take f_− = 0 and g̃ = 𝖧_f𝗄/ℓ̂, since ℓ̂ is elliptic there. c03 D1 is the control for
   this: c01's order satisfies the second form with f_− = 0.
3. **The order of q_ε.** It is 2𝗌 − m + δ, that is 2𝗄 − 1 + δ. It is not 2𝗄 − m + δ, as FINDINGS.md:131 has.
   - The product is μ = ρ_∞^(−(m−1)) times ǎ² (order 2𝗄) times ρ_∞^m (from ℓ̂ = ρ_∞^m ℓ).
   - Then T_ε has order 2𝗌 + δ, and |⟨T_εv, v⟩| ≤ C‖Lv‖_(𝗌−m+1)‖v‖_(𝗌−1+δ).
   - This needs no condition on m (c03 E1–E4; the control E2 shows the two orders agree only at m = 1).
4. **The Hadamard step needs dℓ̂ ≠ 0 on Char(L) over the box**, including at the boundary faces, where 𝖧 is tangent
   to them. In the interior this follows from 𝖧 ≠ 0. At the faces it should be stated and checked.
5. **The wording at the sites**, with the future field ± on ∂Σ^±:
   - s06 (P1), 1047: "provided 𝖧𝗍 ≤ 0 along it" becomes "on ∂Σ⁺ near it". (P1_k), at 1641, has the same words and
     needs the same change.
   - s07, 722: this is n1.
   - s07, 1287.
   - s09, 543 and 615.
6. **The other places that restate (B).** (O) (s04:2316–2335), (L4) (2357–2377), the uniformity paragraph (2213) and
   rem:ii-a1-hypotheses (2283–2295) need the second form. prop:ii-a-9-2 takes "the hypotheses for L" (2433–2498), so
   (P1_k) follows once the theorem has the second form.

### 8. The Ch 49 open item: does (D5) survive route (b)?

**Yes. The increment stays 2.**

- **Regularity of the new symbol.** g̃ comes from the Hadamard division of 𝖧_f𝗄, which has d_0 − 1 derivatives
  (lem:ii-a1-5-1 (b)), by ℓ̂, which has d_0. So g̃ has d_0 − 2 derivatives, the same as the commutant symbols already
  counted at Ch 49:1227–1228. The condition d_0 − 2 ≥ M′ + 2 is unchanged.
- **Even a larger increment changes nothing.** If a reader counted 3 or 4, D_0 ≤ 𝔐(100) + 4 = 20,104 still holds,
  because "increments do not add along a chain" and the maximum, 4, is attained at (Γ) (1230–1233). So
  d = 20,180 (1235–1237) is unchanged.
- **The new orders fit Ch 49's box** at its largest site, (2, 𝗌 + 1, 13) with s⁺ = 12, s⁻ = −9, τ = 25, σ_* = 34
  (1209), checked in exact arithmetic (c03 F0–F5):
  - q_ε has orders in [−70, 22 + δ];
  - T_ε has orders in [−68, 24 + δ];
  - both lie inside [−71, 71];
  - the new Sobolev orders −11, 35, −35 and 11 + δ lie inside [−51, 38];
  - the products need at most five or six quantizations.
- **Two n-level edits under route (b).** The (D5) list (1106–1115) should name q_ε and T_ε, and the increment sentence
  (1227) should name g̃.

## N-S04-n1: s07:722, "with 𝖧𝗌 ≤ 0"

**CONFIRMED.** On ∂Σ⁻ the future field is −𝖧, and slab orders have −𝖧𝗌 ≤ 0 there (s07:668; def:ii-c-2-4 (1),
s05:834). So the unsigned "𝖧𝗌 ≤ 0" is wrong on ∂Σ⁻.

The patch, "with ±𝖧𝗌 ≤ 0 on ∂Σ^±", passes every check:

- the old text occurs once;
- the new line is 116 characters;
- it contains no file or program names;
- it introduces no labels;
- on a copy of P, assemble.py --check reports 5511 labels and 0 problems, and lint.py --chapters reports 0 hits;
- the negative control applies it a second time and finds 0 occurrences.

Under route (b) the wording is right as it stands. Under route (a) it would read "near ∂Σ^±".

**No overlap with RR11 or RR14.** Applied in sequence on one copy (RR11 final, then RR14 final, then this one), all 14
patches applied, and assemble and lint were clean. The nearest are RR11-r2-1 at 720–721, which changes
"{r > r_0 − δ}" to "U_2", and RR11-m1 at 727. Both are disjoint from 722. **Kept unchanged.**

## The uses the referee calls sound

- **s07 lem:ii-e-3-3 (b) (744–746) and lem:ii-e-5-3 (b): CONFIRMED.** They use constant orders, so 𝖧𝗌 = 0 everywhere
  and (B) holds on any neighbourhood.
- **Ch 49 lines 1106, 1130, 1140 and 1227: CONFIRMED.**
  - These are bookkeeping of indices and orders, and they make no claim about the sign.
  - Line 1140 says s09 applies the theorem only to smooth operators, which is consistent with the sites.
  - Under route (b) there are the two n-level additions of point 8.
- **s04's own citations (27, 489, 1421, 1563, 2345, 2380, 2498): CONFIRMED structural.** They cite the theorem's
  statement or its proof structure, not a sign at a site.

## My own findings

- **N-S04-r2-a (n, tentative, no patch): near the initial faces, the segments run past where the sign is stated.**
  - s06: at {t^♭ = 1}, the backward segments can enter Ω ∖ Ω_* (Ω = cl{t − r ≥ 1}, s04:66; Ω_* = cl{t^♭ ≥ 1} ⊂ Ω,
    s05:1034). prop:ii-c-5-1 (2) states the sign only over Ω_*.
  - s07: the r-slab order is defined by the sign "over it" (1255), and its extension paragraph (672–688) treats only
    the t-slab collar.
  - The proof of prop:ii-c-5-1 in fact gives the sign over Ω_I ∪ Ω_ι, which is all of Ω. So the likely repair is
    wording: "over Ω" in (2), or "near" the region at the sites.
  - I flag this to W-NS04 rather than grade it firmly. I did not settle whether every segment at the sites stays in Ω.
- **Notes on individual sites**, which matter only under route (a):
  - s07:1287 is vacuous for the constructed orders. r^♮ < r_h, so the r-slabs lie inside the black hole, where those
    orders equal s_in (1441–1444). It is open for a general slab order.
  - s09:543 can be closed by margins like those of s19 (C3).
  - s09:615 needs every metric g_χ⁻¹ + k_ε.
- **The two slips in the referee's text** (FINDINGS.md:88, :131). Both are described above, and neither changes a
  verdict.

## Overlap notes for W-NS04

I scanned the patch files under fullread/ and pubaudit/ for patches at or near the site spans (R2-AF/checks/overlap.py).
pubaudit/front/work/literal.json is not a patch set, so I skipped it.

| Chapter | Patches at or near the sites |
|---|---|
| s04 | RR08-n3 (2198–2199, the index sentence), RR08-m2 (2249–2250, the α ∈ Ell(E) case), RR08-r2-1 (2267–2268, which splits α_i ∈ Char(L) ∩ Ell(E)); all three lie inside prop:ii-a1-5-3 and thm:ii-a1-5-4 |
| s07 | RR11-m2 (715), RR11-r2-1 (720–721), N-S04-n1 (722), RR11-m1 (727) |
| s09 | RR13-m4 (552), RR13-m5 (600–601) |
| s06 | none found at 1045–1049, 1111–1114 or 1638–1645 |
| Ch 49 | none found at 1106–1145 or 1223–1237 |

When I looked, W-NS04/ held only checks/ and no patch file.

## Checks run

Every job used the brief's prefix, nice 19, single-threaded maths libraries and no bytecode.

- **c01_gap.py** (python3 3.13.18, -I): 19 PASS. It tests what it claims:
  - B is the gap, with the controls B6 and B7;
  - C is the rescaling.
- **c02_margins.py**: 20 PASS. Its reach is limited as described in point 5.
- **R2-AF/checks/c03_own_route.py** (mine, sympy 1.14.0, exact arithmetic; md5 36a059e4848a025ecb19bdf1bfc34c95):
  28 PASS. Controls: B4, B5, E2 and F5.
  - A: the 3b identities from canonical equations;
  - B: the general gap;
  - C: rescaling;
  - D: route (b) covers c01's order;
  - E: the order of q_ε;
  - F: the Ch 49 box.
- **R2-AF/checks/apply_n1.py** (md5 c8590ebd9d28864b6b547b639cb50123, python3.11):
  - N-S04-n1 alone: count 1, maximum line length 116, negative control 0; assemble --check 0 problems, lint
    --chapters 0 hits.
  - RR11 final, RR14 final and N-S04-n1 together: all 14 applied and both tools were clean.
  - Each run used a temporary copy under R2-AF, which was removed afterwards.
- **R2-AF/checks/overlap.py** (md5 0c1adc51600f09b64769b2202e22e568): the overlap scan in the table above.

## Tools used

Bash (grep, sed, md5sum, date), Read and Write. python3 3.13.18 with sympy 1.14.0 for the checks, and python3.11 for
assemble.py and lint.py on copies only. I spawned no subagents, used no network and wrote nothing in the repository.

## Files

- R2-AF/REVIEW.md (this file).
- N-S04/patches.final.json: N-S04-n1 unchanged, md5 7049e9be74f1aaa357f8d1dfa0ad5aa5.
