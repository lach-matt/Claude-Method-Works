# R-S-DATA: review of S-DATA (the data checks on N₀ and N₁ and the wave-gauge conditions (X), (T)) and its draft lemmas D1–D9

S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Written 2026-12-13
between 02:03 and 02:20 UTC (clock read with `date -u` at 02:03:41); the reading and checks ran from 01:18.
Resume notes are in S/rsdata/NOTES.md. No repository file was edited and nothing was committed; no git fetch was run.
Nothing under S/wpdp/ or S/bsolv/s1C_r was read, run, written or signalled, and no other agent's process was touched.
One job was run (below), under the job rules.

**Documents reviewed.**
- S/reader/reports/S-DATA.md, 422 lines, md5 981e1cf5a78ad22dd02b8b8470dde6ce ("report"; line numbers "R l.").
- S/sdata/LEMMAS.md, 339 lines, md5 14992fde6e99eb1132a69aa355e2a876 ("lemmas"; line numbers "L l.").
- S/sdata/NOTES.md (51 lines, 47f302a1) and S/sdata/seedgrowth.py (19 lines, 616b39e0), read.
- The repository copies notes/reports/S-DATA.md (424 lines, 16047600) and notes/reports/S-DATA-LEMMAS.md (345 lines,
  ea0c0863) were compared with the scratch copies: identical apart from whitespace.

**Sources and their md5s (first eight hex digits).** Repository HEAD 2d5557d5 at the start and b321fff6 at the end
(other agents' commits); chapters/87-ten-l5.md 102eaeba (12,093 lines) and proofs/P-APPC2.md a0e95774 (1,605 lines),
both unchanged since b88429d4, the report's base. Chapter 87 and P-APPC2 were read by grep and ranges only. In
S/reader/: WP-PROV 337d70e0, R-WP-PROV 40d91d82, WPH 0f1e74c1, R-WPH 53b45dee, SCOPE-W 7e0dd534, R-SCOPE-W 141ffd5e,
B-SOLV 657160a9, APPC-PEND f1f4e6e4, R-APPCPEND 662432ec. The report cites WPH by the line numbers of the repository
copy notes/reports/WPH.md (7057fa30), and so does this review; WP-PROV and R-WP-PROV likewise by
notes/reports/WP-PROV.md (7c3d6d25) and notes/reviews/R-WP-PROV.md (2aec9e53). R-WPH is cited by the S/reader/ copy.

**Fixed copies.** S/rsdata/S-DATA.fixed.md (527 lines, 65 changes marked [R-S-DATA]) and S/rsdata/LEMMAS.fixed.md (488
lines, 35 changes marked [R-S-DATA], among them a new Lemma D3″). Struck text is kept as ~~…~~. Their md5s are in the
Files section.

**Labels** are the report's: PROVED, PROVED (draft), computed, FLOAT, estimated.

## Verdicts

**Report: CONFIRMED WITH THE FIXED COPY.**
**Lemmas D1–D9: CONFIRMED WITH THE FIXED COPY.**

The report's main finding is right: the paper proves that G^♯ − ĝ vanishes on N₀⁺ to order 2, not 3, and R-SCOPE-W M3's
"order 3" is unproved. Route R is the right route, its closed form on N₀ checks, the μ weights are read correctly, and
the thresholds and their dependence on 𝔰₁ are stated correctly. Six steps fail as written, and each is repaired in the
fixed copies. Two of the repairs change the plan.

First, tier 1 cannot certify η₀ on N₀ (M5). An order-4 derivative of the residual enters η₀ unweighted, and a cell
certificate of order 4 is guaranteed only to μ^(−2)f_ij, about ten decades too coarse. The repair is better than tier
2. On N₀ the residual's jets are explicit linear expressions in the rule's integers with the seed's coefficients (new
Lemma D3″, its symbol identity machine-checked). They are evaluated directly, need no p1A store, and are of the size
of the rule's errors in two exactly-zero quantities.

Second, the order-3 term is fixed by two integer sums alone, 𝒢^R and 𝒢^s (M1). So the contact is order 3 if and only if
they vanish. The rule could impose that by a linear constraint on the first-row integers; whether to do so is the
author's choice.

The other four M findings are:
- a wrong corner value (M2);
- a mix of the two norms in η_H, which doubles the ε₀ demand (M3);
- a circular Gronwall at k = 1 on N₁ (M4);
- a missing order-5 tangential input on N₀ (M6).

Each has a stated repair, so none needs a decision before the builders start.

## The order-2 contact (task 1)

**S-DATA is right, and R-SCOPE-W M3 is wrong on two counts.**

1. **Order.** g′ and ĝ agree with the seed to order 3 on N₀⁺. That is lem:tl5-xt-seed-jets (a) and lem:appc-approximant
   (b), checked at 87:2852–2900 and C:119ff. lem:tl5-xt-order (c) with m = 3 then gives G^♯ − ĝ = O((v − 1/2)³) and no
   more. The paper says so in cor:tl5-xt-data (87:3206) and in rem:tl5-xt-background. M3's "h vanishes to order 3 on N₀"
   is unproved.

2. **What certifies it.** M3's "what remains are the v-derivatives of orders 4 to N + 1 … those of g on N₀ are the
   development's" does not hold for h:
   - g = G^♯ to all orders on N, and G^♯ − g′ is nonzero from order 3, through the gauge.
   - No hierarchy of the development is needed to certify h on N₀. Route R, the reduced equation restricted to N₀, does
     it with the seed's coefficients.

**Refinement (M1, found in this review).** The third derivative is ∂_v³h = −(dv ⊗ g′(J₄, ·) + sym) (D1 (1.1), checked).
J₄ is driven by
    ∂_v³Υ = −½g^(uv)(γ^(AB)E_AB)∂_u + g^(uv)γ^(AB)E_uB∂_A,
so only the trace of E_AB and E_uA enter. On N₀ ∩ D^κ these are
    γ^(AB)E_AB = −144𝒢^R/R_s,  E_ux = 6R_s²𝒢^s,
with 𝒢^F := (Σ_ij χ_iψ_jG^F_ij)|_(v=1/2). The reasons:
- the development's ∂_v⁴R and ∂_v⁴b equal the seed's (lem:tl5-xt-seed-jets, with δ∂_v⁴b = 0 and R − r flat to order 7
  at S);
- ∂_v³ of lem:tl5-xt-rho (a) gives ∂_u(R²δ₄) = 0 with δ₄(S) = 0;
- det γ = R⁶f(x), so P and Q drop out of the trace;
- ĝ_ux = −¼R²e^(−2(P+Q))s.

So h vanishes to order 3 on N₀ ∩ D^κ **if and only if 𝒢^R = 𝒢^s = 0** there.
- The report's evidence for "not zero" (R l.62–63; L l.66–67) is B-SOLV's 5·10⁻²⁸, which is the m component, and m does
  not enter.
- B-SOLV has the R and s components at about 10⁻³¹ on the pilot (B-SOLV l.123–124, FLOAT).

For rounded integers 𝒢^R and 𝒢^s are not zero in general, so the order is exactly 2 in general and the report's
conclusion stands.

**What follows for η₀ and δ_w.**
- η₀ at level four is formed from the derivatives of h of orders 3 and 4 on N₀ ∩ D^κ = [−10, u*] × {1/2} × S³.
- Its order-3 term is explicit and exactly computable. By D3″ it is S₃ = (S₃)_vv dv² + 2(S₃)_vx dv dx, integrated along
  the generators, and so of the size of the rule's errors in 𝒢^R, 𝒢^s.
- 𝔰 = 0 on N₀.
- δ_w's N₀ part carries μ³ and μ⁴ and is negligible beside η₀'s demand (estimated, confirmed).
- If the rule imposes 𝒢^R = 𝒢^s = 0, η₀'s order-3 term vanishes identically, and B-SOLV's ~10⁻³¹ suggests the order-4
  term is of the same size (FLOAT).
- Placement 3a's reference-part branch is not needed for η₀ either way.

## Findings

Grades as the brief defines them. Sites are file and line of the original documents. Every repair is made in the
fixed copies, marked [R-S-DATA].

### M (a step that fails, a lemma false or unproved as written, a false figure, a missed obligation)

**M1. D1's "only if" is false, and the evidence cited is the wrong component.**
- Sites: L l.64–67 ("h vanishes to order 3 on N₀⁺ only if G carries the development's fourth v-derivatives exactly … B-SOLV:
  agreement to ≤ 5·10⁻²⁸"); R l.59–63 (§1.2); R §0 l.20–24; R §6 item 1 l.367–368.
- What is wrong:
  - The order-3 condition is 𝒢^R = 𝒢^s = 0, which is much weaker than "G carries the development's fourth v-derivatives
    exactly".
  - The 5·10⁻²⁸ is the m component, which does not enter J₄.
- Fix: LEMMAS.fixed D1 adds (1.2) and (1.3), the "if and only if" and its four-step proof, and corrects the B-SOLV
  attribution. The report's §1.2, §0 and §6 item 1 follow. The conclusion "order exactly 2 in general" is kept.

**M2. D3 (c)'s corner value is wrong.**
- Sites: L l.130 ("Φ₄ = 𝔐(E₄) on S"); proof L l.158–162; (3.5) L l.172; R §3.1 l.218–220.
- What is wrong: Φ₄ = D̂_(ê₄)ℒ_T³h, and at S, Φ₄(S) = ∂_v⁴h(S) + 3c∂_u∂_v³h(S). The second term is not zero: by D3 (a)
  with Π(S) = 0, ∂_uΠ(S) = −Ω̂²S₃(S).
- Fix: Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²(S)S₃(S), in D3 (c) and in the initial term of (3.5) (the ∂_x^j also act on
  S₃(−10, x)). A consistency check is added, Ψ_TTTT(S) = 𝔐(E₄) − 4cΩ̂²S₃(S). The report's §1.3, §3.1, §3.4 (corner budget),
  §6 item 5 and B2 follow.

**M3. D6 mixes the k̂- and k-norms; η_H is too small by a factor up to c(−10)⁻¹ ≈ 2.02.**
- Sites: L l.231–241, 243; R §1.4 l.116–117; R §0 "The risk".
- What is wrong:
  - ε₀ bounds g_N⁻¹ − ĝ⁻¹ in the k̂-norm of the wave-gauge section (lem:tl5-xt-gauge (c), 87:2028–2040), while δ_w and H
    use the k-norm of the HF section.
  - lem:tl5-hf-khat (87:3700) gives |A|_k ≤ c^(−r/2)|A|_k̂, a factor c⁻¹ for the rank-2 inverse metric.
  - The ξ′-term is unchanged, since |ê₄|_k = √(2c)Ω̂ and |ξ′|_k ≤ c^(−1/2)ξ₁.
  - "The left side of (T) on N₁ is η_H" (L l.243) is also wrong: (T) is a condition on k̂-quantities.
- Fix: η_H := 2ε₀/c(−10) + √2e^(−2W)Ω̂ξ₁, with the proof note and the (T) sentence rewritten. The ε₀ demand for δ_w
  sharpens from ≲ 10⁻²⁰ to ≲ 5·10⁻²¹ (estimated).

**M4. D7's k = 1 estimate is circular.**
- Sites: L l.251–274, (7.2) L l.260.
- What is wrong:
  - The k = 1 equation is not linear in Ξ₁. N(h) = H^(αβ)D̂_αD̂_βh + Q(h) (lem:tl5-hf-quasilinear, 87:4538–4575), and Q's
    quadratic terms give 𝔮₁(Ξ₁)Ξ₁.
  - (7.2)'s coefficient 𝔄₁ therefore depends on the bound it is proving.
  - For k ≥ 2 the claim that ∂_uH^(uu) is "the only coefficient of Ξ_k other than the transport term" is also not right
    (m5).
- Fix: a continuity argument, LEMMAS.fixed (7.3), with its proof. If |𝔮₁(A)| ≤ q₁|A| and
  ∫ exp(∫(𝔄₁ + q₁X₁))𝔅₁ < X₁, then |Ξ₁| < X₁ on N₁, by openness from Ξ₁ = 0 on S. The defect form is treated the same
  way, and 𝔄_k for k ≥ 2 is formed with X₁.

**M5. Tier 1 cannot certify η₀ on N₀; §3.4's budget omits two terms.**
- Sites: R §3.1 l.240–246; §3.4 l.271–279; §4 table l.302–303 and "Waits" l.319–320; §7 B3 l.390; §8 item 3 l.408; L
  D4 "Inputs".
- What is wrong:
  - Tier 1 is logically sound, since a cell supremum bounds its edge.
  - But ∂_x²S₃ (order 4, through ∆̸Π in Φ₄'s source) enters η₀ with no μ weight.
  - The certificates bound B^Ξ_ij = max μ^(|α|/2)B^(ab)_(ij,α) ≤ f_ij (C:1253), so at |α| = 4 they are guaranteed only to
    μ^(−2)f_ij, about 10^(−10.6) on (1, D_A). That is ten decades above η₀^♯ ≈ 2.1·10⁻¹⁸.
  - §3.4 judges tier 1 "marginal" against ϱ_t (an order-≤ 3 size) and omits both the ∆̸Π source and the corner term of
    M2.
- Fix: new **Lemma D3″**, the sources on N₀ from the rule's integers.
  - (S₃)_vv = −144𝒢^R/R_s and (S₃)_vx = 3R_s²e^(−2W_s)𝒢^s are the only nonzero components.
  - S₄ and all derivatives along N₀ are likewise linear in the rule's integers with the seed's coefficients.
  - All of them are enclosed by direct interval evaluation on [−10, u*] × [−1, 1], with no certificate. That costs about
    1 CPU-h or less per case (estimated), now, without p1A.
  - The proof is by the second-order symbol of Ric′ at ξ = dv, null on N₀. The pointwise algebra is machine-checked
    exactly (S/rsdata/symbol_check.py, all components).
  - On N₁ tier 1 remains adequate for δ_w, because each word carries at least the weight μ^(|α|/2) with which the
    certificates bound the derivatives it uses.

  The report's §0, §3.1, §3.3, §3.4, §4, §7 (B3 → B3′) and §8 item 3 follow, and LEMMAS.fixed D4's "Inputs" names D3″.

**M6. δ_w's N₀ part needs an order-5 tangential input that no certificate or lemma supplies.**
- Sites: L l.225 (D5 remark, "needs no derivative of h of order 5"); R §1.4 l.108–112; R §6 item 7 l.379–380; R §7
  B3's J-list.
- What is wrong:
  - 𝒥₄ contains |∇̸Ψ₄|² for the words TTTT and KTTT.
  - ∇̸Φ₄ needs ∂_x𝔐(E₄), ∂_xS₃(S), ∂_xS₄ and ∂_x∆̸Π, hence ∂_x³S₃. That is a derivative of R̂ic of order 5 on N₀ (two T,
    three angular), beyond K = 4 and outside D4's list.
  - No bound changes, because the weight is μ⁴. But the input is missing from the list of what must be enclosed.
- Fix: the remark now says "no transverse derivative of order 5"; the order-5 tangential inputs are named; D3″ supplies
  them.

### m (a gap or mislabel that changes no bound)

**m1.** The order-4 conversion is lem:tl5-hfxi-residual (a), not a new "(d) at order 4".
- Sites: R l.245–246, §6 item 2 l.370, B3, §8 item 6 l.413; L §11 item 7.
- Part (a) (87:10176ff) is stated for any |J| = k ≤ k₀ and with μ = 1, k₀ = 4 converts order 4. Part (d) only packages
  ϱ. No new statement is needed.
- Fixed in both copies.

**m2.** The producers of η₀^♯'s coefficients are WP-G (R₀, r_M0) and WP-F (s_η0 = L_η/4), not "WP-I".
- Sites: R l.41–42, l.160–161, l.322, l.400, l.410.
- WPH l.336–341. R₀ exists on FLOAT inputs; r_M0 and s_η0 have no producer yet (R-WP-PROV l.323).
- Fixed.

**m3.** B6 does not wait for K₃.
- Sites: R §7 last line l.399–400; R §4.
- (9.1) is against κ_m = 1/100, exact, and depends on no target. B6 can be finished as soon as B4 is.
- Fixed.

**m4.** N⁺ ⊂ 𝒪̂ needs u⁺ < −1. This obligation was missed.
- Sites: L D9 l.302–306; R §1.5; R §5 item 2.
- thm:tl5-xt (c) is applied on N⁺ = N₀⁺ ∪ N₁, and the approximant's fields are defined only on {ξ < 0} = {u < −1}
  (C:23, C:119–122).
- So u⁺ ∈ (u*, min(u₀, −1)); since u₀ ≈ −0.7698, this is (u*, −1). It binds for D* (u* = −1.1).
- Fixed.

**m5.** D7's structural claims are loose.
- Sites: L l.251–258, §11 item 6.
- "Only one Ξ_k coefficient": Q's quadratic terms give, for k ≥ 2, Ξ_k linearly with a coefficient linear in Ξ₁.
- 𝔞₁ needs the tangential derivatives of h on N₁.
- The bound |β| ≤ |H|/(|ĝ^(uv)| − |H|) mixes chart components with the k-norm.
- No bound changes once M4's repair is in. Fixed by notes.

**m6.** "(thm:tl5-xt (c), PROVED)" is attached to "K̄₁ ≤ 0.11", which is a hypothesis to be computed (B6).
- Site: R §0 l.33–34.
- lem:tl5-xt-k1 gives 0.1038 only for ĝ = g_N, as the report itself says at §1.5.
- Fixed.

### n (wording)

**n1.** Line reference: 87:4931 is blank.
- Sites: R l.73, l.197; L l.44.
- lem:tl5-hf4-mixed is headed at 87:4932, and its η₀ hypothesis is at 4934–4935. Fixed.

**n2.** (F7) cites the wrong part.
- Site: L l.54.
- The bound on Y₁ is lem:tl5-xt-gauge (c), not (b). Fixed, with a note on the norms.

**n3.** D3 (a)'s proof is loose.
- Site: L l.141.
- "each O((v − 1/2)), with total vanishing order ≥ 4" does not follow as written. It follows from quasilinearity: at most
  one factor carries two derivatives. Fixed.

**n4.** Marker kind.
- Site: R §5 item 4 l.347–348.
- Use [[pending:lem-appc-data]], in the form of the earlier non-computational markers [[pending:lem-tl5-cip-axis]] and
  [[pending:lem-tl5-f3-residual]] (APPC-PEND §1), rather than a new "proof-" kind.
- The report's statement that the current appendix has only computational-appc-* markers is true: 17 occurrences under
  six names. Fixed.

**n5.** The Placement 3a rewording leaves the next sentence dangling.
- Site: R §5 item 6 l.357–363.
- After the proposed replacement, "carrying the solution's v-derivatives … In the second case the rule must also
  define…" (C:1479–1483) has no second case to refer to.
- Also cite thm:tl5-hfaleph4 (a) at level four.
- Fixed: the whole sentence and the next are replaced; "In the second case" becomes "If a reference part is used".

**n6.** Optional: reuse the per-case markers.
- Site: R §5 item 3.
- The existing per-case markers [[pending:computational-appc-1a]], -2d, -1d could carry the new outcome columns in place
  of the six new names. Noted, for the author.

**n7.** Optional chapter wording.
- Site: def:tl5-hf4-constants (87:5003) and 87:5146.
- "computed from the derivatives of G^♯ − ĝ on N of order at most 4" is right for η₀. For δ_w's fluxes it is right only
  if derivatives along N of the restricted quantities are allowed, since e_i[Ψ_I] with |I| = 4 differentiates Ψ_I
  tangentially.
- Not a gap; a wording the author may sharpen.

## The μ weights (task 3)

**Confirmed.** η₀ carries no μ weight:
- lem:tl5-hf-linfty and lem:tl5-hf4-mixed define it unweighted;
- def:tl5-hf4-constants takes it at (u*, v*);
- every later use carries it unweighted: 87:4629 and 5000 (C_(∞,0)η₀), 87:4993–4994 ((2ϱ + η₀), μ²ϱ(ϱ + η₀)), and
  thm:tl5-hfaleph4 (a);
- where a weight sits beside η₀ it is dropped as ≤ 1 (87:5439, 87:6934). All lines were checked.

δ_w carries μ^|I|. The report is right not to propose a weighted η₀. This is the fact that makes M5 decisive: an
unweighted order-4 input cannot be served by certificates sized for μ-weighted words.

## Thresholds and demands (task 4)

**Confirmed, with m2.**
- η₀^♯ = min(𝔰₁/2, r_ℵ/(2c_𝔯^η), 𝔰₁/(4c_𝔰^η)) is eq:appc-budgets (C:1247). In WPH's terms it is
  min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/L_η) (WPH T5).
- The binding term is (r/2)/(R₀ + r_M0) (WP-PROV l.557; R-WPH l.98–99).
- The value 2.12617012606779915559·10⁻¹⁸ is the same at the stub set and the p1A set (WP-PROV §5.5, l.369).
- ε^♯ = 1.3613954854780234·10⁻¹⁶ (stub) and 1.8818109096275802·10⁻¹⁷ (p1A set); both FLOAT, as labelled.
- 𝔰₁ = 8586222425339459/2⁶⁶ ≈ 1.1636·10⁻⁴ and the formula of lem:tl5-hfxi-thresholds (b) (87:9962ff) check.

The demands follow from these:
- δ_w ≤ ε^♯ on N₁: pointwise |h| ≲ ε^♯/300 ≈ 6·10⁻²⁰, since ∫_N₁ dμ dv ≈ 10⁵ (checked).
- With M3: ε₀ ≲ 5·10⁻²¹ and ε₁ ≲ 10⁻²¹ (ξ₁ ≈ 6.9ε₁, checked).
- (X), (T): 2ε₀ + 20.85ε₁ < 1/100, so ε₁ < 4.8·10⁻⁴ (computed: 4.996·3·e^0.33 = 20.84783).
- On N₀, η₀ ≤ 2.1·10⁻¹⁸ against sources of the size of 𝒢^R, 𝒢^s (about 10⁻³¹ on the pilot, FLOAT). The margin is many
  decades (estimated), on the exact route only.

The binding term of η₀^♯ does not involve 𝔰₁. η₀^♯ moves with K₃ only if 𝔰₁/L_η falls below it, which cannot be judged
until WP-F builds s_η0. For the D* cases neither the report nor this review found η₀^♯ or ε^♯ in the record.

## Costs, now and after K₃; tier 1 or tier 2 (task 5)

**Tier 1 is sound but too coarse on N₀ (M5), so tier 2 is needed there, and D3″ makes it cheap.**

| step | cost per case (estimated) | when |
|---|---|---|
| N₀ sources by D3″ (S₃, S₄; x-derivatives to 3 and 1) | ≲ 1 CPU-h, small memory | now, no p1A |
| N₀ quadrature, η₀ and δ_w's N₀ part | ≤ 0.1 CPU-h | now |
| corner (E₄ and S₃(S)) | < 0.01 CPU-h | now |
| N₁ development side | 1–5 CPU-h, shared by (1, D_A) and (1, D*) | now |
| ε₀, ε₁, K̄₁, (9.1) | < 0.1 CPU-h | now, after the N₁ development side |
| N₁ ĝ side and Ξ₁…Ξ₄ (defect method, with (7.3)) | 5–25 CPU-h | now, except that tier-1 left-edge jets for (1, D_A) wait for p1A; direct evaluation on u = −10 avoids the wait |
| comparisons η₀ ≤ η₀^♯, δ_w ≤ ε^♯ | negligible | after K₃ (through 𝔰₁) and after WP-G's R₀, r_M0 and WP-F's s_η0 |

- The report's total of about 6–30 CPU-h per case stands, dominated by N₁. The "tier 2, a few CPU-h" row is replaced
  by D3″'s ≲ 1 CPU-h.
- After K₃ nothing needs recomputing. η₀ and δ_w depend on the case's approximant and μ, not on 𝔰₁, so only the two
  comparisons remain.
- The exception is a re-pin. If a fall in 𝔰₁ forces a new rule or approximant for a case (SCOPE-W's re-pin), every step
  of that case is redone (estimated).

## Markers and the Placement 3a rewording (task 6)

**Confirmed, with n4–n6.**
- The gap the markers close is real. P-APPC2 names η₀ and δ_w only in lem:appc-closing (C:1292) and at C:1252, with no
  producer and no marker.
- It never mentions (X), (T), tl5-xt or wg-data: the two grep hits for "(X)"/"(T)" are G′(X) at C:1058 and C:1065.
- The proposed markers are in the appendix's style.
- Item 2 needs the u⁺ clause (m4), item 4 the lem-* form (n4), and item 6 the whole-sentence replacement (n5).

The fixed text of Placement 3a reads:

> hypothesis (a) of [[thm:tl5-hf]] (of [[thm:tl5-hfaleph4]] at level four), η₀ < 𝔰₁ with η₀ formed from G^♯ − ĝ on
> N₀, is met by a certified bound of that difference ([[lem:appc-data]]), with or without a reference part carrying the
> solution's v-derivatives of orders 4 to N + 1 on N₀. If a reference part is used, the rule must also define those
> derivatives, by the transport hierarchy along N₀ in the same arithmetic; that adds one definition to sec:appc-rule.

"Orders 4 to N + 1" is right as stated, of the development (rem:tl5-xt-background: ĝ − g′ to order N + 1 gives h to
order N).

## The nine further obligations (task 7)

| # | report's item | verdict |
|---|---|---|
| 1 | order 2, not 3 | real; refined to "iff 𝒢^R = 𝒢^s = 0" (M1) |
| 2 | R̂ic to order 4 on N₀ | real and stronger than stated: the certificates cannot serve it (M5); the conversion is (a), not (d) (m1) |
| 3 | ξ′ at about 10⁻²⁰ | real (estimated); the ε₀ side is sharper by c(−10)⁻¹ (M3) |
| 4 | transverse jets on N₁ to order 4 (5 in 𝔟) | real; the chapter already states the order 5 in 𝔟 (87:5003, 5173), and neither earlier report priced them |
| 5 | the corner E₄ | real but incomplete: S₃(S) enters too (M2) |
| 6 | η₀^♯'s coefficients not built | real; producers misattributed (m2) |
| 7 | hfxi-data (b) over-bounds on N₀ | real, but "no order-5 jets" is wrong for tangential order 5 (M6) |
| 8 | Placement 3a stale | real; the proposed rewording needs n5 |
| 9 | K₁ for ĝ | real |

**Missed by the report:**
- N⁺ ⊂ 𝒪̂, u⁺ < −1 (m4);
- the k̂/k norms of η_H (M3);
- the quadratic k = 1 equation on N₁ (M4);
- the order-5 tangential inputs on N₀ (M6);
- that tier 1 is unusable on N₀ for η₀ (M5);
- that B6 waits for nothing (m3; a scheduling point).

The fixed report lists the first three as §6 items 10–12. The others are folded into items 2 and 7 and into §7.

## Gaps in the paper's merged text

**Chapter 87: no gap found.** No statement of chapter 87 that the report or lemmas use fails. The following were read
and found to hold as used:
- lem:tl5-xt-order (c), cor:tl5-xt-data, rem:tl5-xt-background, lem:tl5-xt-seed-jets, lem:tl5-xt-rho and
  lem:tl5-xt-gauge (a)–(c);
- lem:tl5-xt-k1, thm:tl5-xt, lem:tl5-hf-khat, lem:tl5-hf-quasilinear and lem:tl5-hf4-mixed;
- def:tl5-hf4-constants and lem:tl5-hfxi-residual (a)–(d).

Two wording notes:
- rem:tl5-xt-background's last sentence is true as a statement about the xt-order route. It could add that the order
  can be raised by two integer conditions (optional).
- def:tl5-hf4-constants's "order at most 4 on N" (n7).

**P-APPC2: one gap, already known.** lem:appc-closing's data hypotheses δ_w ≤ ε^♯ and η₀ ≤ η₀^♯ have no producer and no
marker, and the appendix never establishes (X) and (T) (R-SCOPE-W M4, confirmed). The fixed report's §5 markers and
lem:appc-data are the repair. Placement 3a's text (C:1479–1483) is stale (n5).

## Lemma readiness

**Ready for the paper, with the fixed copy's wording:**
- D2;
- D3 (a) and (b);
- D3′, with the corrected initial value;
- D4, with D3″ named as the source of its order-4 inputs;
- D8;
- D9, with the u⁺ clause.

**Ready as fixed, each needing its reader's check of the repair:**
- D1: (1.2), (1.3) and the iff;
- D3 (c): the corner;
- D3″: new; its reader checks the symbol identity, the constants −144/R_s and 3R_s²e^(−2W_s) against sec:appc-rule's
  normalisation, and that every order-4 and order-5 input of (4.1) and of 𝒥₄ comes from it;
- D5: the order-5 tangential inputs;
- D6: the norms;
- D7: (7.3), and the structure of the coefficients.

**Not ready:** §10 (level six) is a sketch. It is needed only if Placement 3a's N ≥ 6 branch is taken.

LEMMAS.fixed §11 lists the reader checks, now twelve.

## The builders' tasks, in order

| # | task | what its reader must check |
|---|---|---|
| B1 | Seed-coefficient module on N₀ in interval arithmetic: R_s, e^(2W_s), Ω̂_s, λ, F_μν of (3.4), the frame (0.1), 𝔗₀'s coefficients, 𝓡̂, ‖D̂T‖. Selftest: r_s = 10.2475603902, R_s(−2) = 2.192951479, (r_s/R_s)^(3/2) = 10.101531 at u = −2 and 26.523449 at u = −1.1, c = 0.375 and 0.08677686 (computed here, mpmath). | (F3) against chapter 87's seed form; D3′'s diagonal form |
| B3′ | The N₀ sources by D3″: (S₃)_vv, (S₃)_vx and S₄, with x-derivatives to order 3 (S₃) and 1 (S₄), by interval evaluation from the first-row integers. Now; no p1A. | the symbol identity and constants; coverage of [−10, u*] × [−1, 1]; that no input of (4.1) or 𝒥₄ is taken from the cells |
| B2 | Corner: E₄, 𝔐(E₄), and Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²S₃(S). | (3.3) against D1; D3 (c) as fixed; the check Ψ_TTTT(S) = 𝔐(E₄) − 4cΩ̂²S₃(S) |
| B5 | η₀ by (4.1) with (3.5), and δ_w's N₀ part by D5. The computation is done now; the comparison waits for η₀^♯. | D4's words and multiplicities; the sup over u ≤ u*; the ∆̸Π source and the corner term; the order-5 inputs of 𝒥₄ |
| B9 | Pilot cross-check: D1's ∂_v³h against D3 (a) with (3.6), and route R's Π, Φ₄ against B-SOLV's FLOAT jets (jets_s2A). The 𝒢^R, 𝒢^s on the pilot should match B-SOLV's ~10⁻³¹ for R and s. | agreement to FLOAT level; the two derivations of Π agree |
| B4 | N₁ development side per seed: D_R, ρ, ∂_uγ′, ∂_uW′, Υ(g′), ξ′ and its tangential derivatives. | the equations against the cited lemmas; x-coverage |
| B6 | ε₀, ε₁, K̄₁ for ĝ, and (9.1), against κ_m = 1/100. Now, after B4. | thm:tl5-xt (c)'s hypotheses, ε₀ ≤ 1/4, K̄₁ with ĝ's fields, u⁺ < −1 |
| B7 | Ξ₁…Ξ₄ (Ξ₅ crude) by the defect method, Ξ₁ by (7.3) with a computed X₁; left-edge residual jets by tier 1 (waits for p1A for (1, D_A)) or by direct evaluation on u = −10. | D7 as fixed (the quadratic terms, the coefficients linear in Ξ₁, 𝔞₁'s tangential derivatives); the defect enclosure; zero values on S; η_H in k-norms |
| B8 | δ_w's N₁ part by (8.1), the total δ_w, and the comparisons against one hbind set. Waits for K₃ and for R₀, r_M0 (WP-G) and s_η0 (WP-F). | one set, one 𝔰₁; the weights μ^|I|; z and z̲ as Appendix C fixes them |
| B10 | Level six, only if Placement 3a's N ≥ 6 branch is taken. | LEMMAS §10, to be drafted first |

## Checks done that confirm the report or lemmas

**Read and found right (chapter 87 and P-APPC2 by range):**
- D1 (1.1); D2; (F1)–(F3), with a = 3e^(2W_s)/R_s;
- D3 (a), (b) and the transport in (c);
- D3′'s factors F_μν, and the commutator bookkeeping for the words TT, TTT, KTT, KTTT;
- the N(h) terms; 𝔗₀ (3.2); the 𝒞 convention; (3.3);
- N₀ ∩ D^κ = [−10, u*]; 𝔰 = 0 on N₀; the frame (0.1); the 𝔇 bound;
- D4's list of words and (4.1)'s entries;
- D5's integrand = e_i, multiplicity 4, and the sixteen words;
- D8's (8.1) against e_o (87:3640–3776) and lem:tl5-hf-quasilinear (b);
- ξ₁ ≈ 6.9ε₁ and ∫_N₁ dμ dv ≈ 10⁵;
- Ω̂² = e^(2W) from ĝ(ê₃, ê₄) = −2e^(2W) (87:2852), so §3.4's assumption holds;
- T = ∂_v + c(u)∂_u with c(u) = f(−u)/2: c(−10) = 0.495, c(−2) = 3/8, c(−1.1) = 21/242.

**Line citations:** 2745, 3105, 3057, 3206, 2218, 2684, 2659, 4607, 3700, 4629, 4993–4994, 5000, 5439, 6934, 12000,
C:1204, C:1229, C:1248, C:1253, C:1258–1261, C:1288, C:1393. All are right except 87:4931 (n1).

**Computed (S/rsdata/symbol_check.py, sympy exact plus mpmath):**
- On a constant double-null metric with a general symmetric Z, 2∂_v²Ric(g + (v − 1/2)⁴Z) at v = 1/2 gives:
  - S₃[u,v] = −24Z_uu/Ω²;
  - S₃[v,v] = −24 Σ Z_AA/a_A;
  - S₃[v,A] = −24Z_uA/Ω²;
  - all others 0, as D3″'s symbol formula predicts.
- The seed numbers of B1's selftest, and 4.996·3·e^0.33 = 20.84783.
- Run: free memory 10.8 GB before the job, peak VmHWM 77 MB, exit 0, nice 19, one thread.

## Files

- Review: S/reader/reviews/R-S-DATA.md (this file).
- Fixed report: S/rsdata/S-DATA.fixed.md.
- Fixed lemmas: S/rsdata/LEMMAS.fixed.md.
- Symbol check: S/rsdata/symbol_check.py (0a27904b) and its output S/rsdata/symbol_check.out (1e6ee2f9).
- Edit scripts that produced the report's fixed copy: S/rsdata/edit_report1.py, edit_report2.py, edit_report3.py.
- Notes: S/rsdata/NOTES.md.

The md5s of the review and the two fixed copies are given in the hand-back and in S/rsdata/NOTES.md.
