p="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rsdata/S-DATA.fixed.md"
t=open(p,encoding='utf-8').read()
def rep(old,new):
    global t
    n=t.count(old)
    assert n==1,(n,old[:80])
    t=t.replace(old,new)

# 5 intro
rep("""The appendix's vocabulary has only computational-appc-* markers (C: grep), and the chapters carry none. Proposed, in the
same style.""","""The appendix's vocabulary has only computational-appc-* markers (C: grep), and the chapters carry none. Proposed, in the
same style. [R-S-DATA: true of the current text (17 occurrences, six names). The appendix did carry non-computational
markers before APPC-PEND's edits, [[pending:lem-tl5-cip-axis]], [[pending:lem-tl5-f3-residual]] and others (APPC-PEND
§1), which is the precedent for item 4. The per-case markers [[pending:computational-appc-1a]], -2d, -1d already exist
and could carry the new columns of item 3 in place of new names (the author's choice).]""")

# 5 item 2
rep("""   > [[thm:tl5-xt]] (c), with the numbers ε₀, ε₁ and K̄₁ of each case ⟨to be entered⟩""","""   > [[thm:tl5-xt]] (c), [R-S-DATA] with u⁺ ∈ (u*, min(u₀, −1)), so that N⁺ lies in the domain of ĝ, and with the numbers ε₀, ε₁ and K̄₁ of each case ⟨to be entered⟩""")
rep("""   > The difference G^♯ − ĝ vanishes on N₀⁺ to order 2, not 3 ([[cor:tl5-xt-data]]), so η₀ is formed from its
   > derivatives of orders 3 and 4 there.""","""   > The difference G^♯ − ĝ vanishes on N₀⁺ to order 2, not 3 ([[cor:tl5-xt-data]]), so η₀ is formed from its
   > derivatives of orders 3 and 4 there. [R-S-DATA, optional: "; its derivatives of order 3 are fixed by the sums
   > 𝒢^R and 𝒢^s of the first row at v = 1/2 ([[lem:appc-data]])".]""")

# 5 item 4
rep("""   [[pending:proof-appc-data]], a new kind of marker the merger must admit or replace.""","""   ~~[[pending:proof-appc-data]], a new kind of marker the merger must admit or replace.~~ [R-S-DATA]
   [[pending:lem-appc-data]], in the form of the earlier non-computational markers (APPC-PEND §1); the merger admits it
   or replaces it.""")

# 5 item 6
rep("""6. Placement 3a, wording. Replace "hypothesis (a) of [[thm:tl5-hf]] on N₀ is either weakened to a certified mismatch or
   met by a reference part" with:

   > hypothesis (a) of [[thm:tl5-hf]], η₀ < 𝔰₁ with η₀ formed from G^♯ − ĝ on N₀, is met by a certified bound of that
   > difference ([[lem:appc-data]]), with or without a reference part

   Hypothesis (a) as stated already is the certified mismatch.""","""6. Placement 3a, wording. ~~Replace "hypothesis (a) of [[thm:tl5-hf]] on N₀ is either weakened to a certified mismatch or
   met by a reference part" with:~~

   ~~> hypothesis (a) of [[thm:tl5-hf]], η₀ < 𝔰₁ with η₀ formed from G^♯ − ĝ on N₀, is met by a certified bound of that~~
   ~~> difference ([[lem:appc-data]]), with or without a reference part~~

   [R-S-DATA] The replacement above leaves the next words, "carrying the solution's v-derivatives … In the second case
   the rule must also define those derivatives", with no second case to refer to (C:1479–1483). Replace the whole of
   "hypothesis (a) of [[thm:tl5-hf]] on N₀ is either weakened … that adds one definition to sec:appc-rule." with:

   > hypothesis (a) of [[thm:tl5-hf]] (of [[thm:tl5-hfaleph4]] at level four), η₀ < 𝔰₁ with η₀ formed from G^♯ − ĝ
   > on N₀, is met by a certified bound of that difference ([[lem:appc-data]]), with or without a reference part
   > carrying the solution's v-derivatives of orders 4 to N + 1 on N₀. If a reference part is used, the rule must also
   > define those derivatives, by the transport hierarchy along N₀ in the same arithmetic; that adds one definition to
   > sec:appc-rule.

   Hypothesis (a) as stated already is the certified mismatch.""")

# 6 items
rep("""1. **Order 2, not 3** (§1.2). η₀'s order-3 term is nonzero, so the certificate starts at the third transverse derivative.
   This affects SCOPE-W (fixed copy) and R-SCOPE-W M3 alike.""","""1. **Order 2, not 3** (§1.2). η₀'s order-3 term is nonzero, so the certificate starts at the third transverse derivative.
   This affects SCOPE-W (fixed copy) and R-SCOPE-W M3 alike. [R-S-DATA: nonzero in general; it is fixed by 𝒢^R and
   𝒢^s alone and vanishes if and only if they do (LEMMAS.fixed D1).]""")
rep("""2. **R̂ic to order 4 on N₀** enters η₀, through the angular Laplacian of Π in Φ₄'s equation. That is beyond ϱ (|J| ≤ 3) and
   beyond B^ϱ_ij (order ≤ 3), inside B^(ab) with K = 4. lem:tl5-hfxi-residual (d) is stated for order ≤ N − 1.""","""2. **R̂ic to order 4 on N₀** enters η₀, through the angular Laplacian of Π in Φ₄'s equation. That is beyond ϱ (|J| ≤ 3) and
   beyond B^ϱ_ij (order ≤ 3), inside B^(ab) with K = 4. ~~lem:tl5-hfxi-residual (d) is stated for order ≤ N − 1.~~
   [R-S-DATA: stronger than stated: inside B^(ab) the order-4 bounds are guaranteed only to μ^(−2)f_ij, ten decades
   too coarse for η₀, so the input must come from LEMMAS.fixed D3″. The conversion at order 4 is
   lem:tl5-hfxi-residual (a), which already covers it.]""")
rep("""5. **The corner jet E₄** (the rule's value at v = 1/2, which no Radau node holds) enters η₀ through Φ₄(S).""","""5. **The corner jet E₄** (the rule's value at v = 1/2, which no Radau node holds) enters η₀ through Φ₄(S). [R-S-DATA:
   so does S₃(S): Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²S₃(S).]""")
rep("""6. **η₀^♯'s own coefficients are not built** (R₀, r_M0, L_η; WPH l.135–136). The threshold is a model value whatever K₃
   turns out to be.""","""6. **η₀^♯'s own coefficients are not built** (R₀, r_M0, L_η; WPH l.135–136). The threshold is a model value whatever K₃
   turns out to be. [R-S-DATA: their producers are WP-G and WP-F (WPH l.336–341), not WP-I.]""")
rep("""7. **lem:tl5-hfxi-data (b) over-bounds on N₀.** Using def:tl5-hf-constants directly there needs no order-5 jets.""","""7. **lem:tl5-hfxi-data (b) over-bounds on N₀.** Using def:tl5-hf-constants directly there needs no ~~order-5 jets~~
   [R-S-DATA] transverse jets of order 5. It does need tangential derivatives of order 5 of R̂ic (∂_x³S₃) and ∂_xS₄ in
   𝒥₄ (§1.4), which LEMMAS.fixed D3″ supplies.""")
rep("""9. **K₁ ≤ 0.1038 is proved only for ĝ = g_N on N₁.** Appendix C must evaluate K̄₁ for its own ĝ (§1.5).""","""9. **K₁ ≤ 0.1038 is proved only for ĝ = g_N on N₁.** Appendix C must evaluate K̄₁ for its own ĝ (§1.5).
10. [R-S-DATA] **N⁺ ⊂ 𝒪̂.** thm:tl5-xt (c) is applied on N⁺ = N₀⁺ ∪ N₁, and ĝ is defined only for u < −1; so
    u⁺ ∈ (u*, min(u₀, −1)), which binds for D* (u* = −1.1).
11. [R-S-DATA] **The norms of η_H.** ε₀ and ξ₁ are k̂-quantities; δ_w is a k-norm, which costs c(−10)⁻¹ ≈ 2.02 on the
    ε₀ term (LEMMAS.fixed D6).
12. [R-S-DATA] **The k = 1 transverse equation on N₁ is quadratic in Ξ₁** and needs the continuity argument (7.3)
    (LEMMAS.fixed D7).""")

# 7 table rows
rep("""| B2 | Corner: E₄ and 𝔐(E₄) per case (cone data at v = 1/2 against the left-edge polynomial extrapolated to the endpoint). | (3.3) against D1's computation; that the R- and W-components of E₄ come only from the rule's side (D_R = O((v − 1/2)⁸), G^W = 0) |""","""| B2 | Corner: E₄ and 𝔐(E₄) per case (cone data at v = 1/2 against the left-edge polynomial extrapolated to the endpoint). [R-S-DATA: and Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²S₃(S), with S₃(S) from B3′.] | (3.3) against D1's computation; that the R- and W-components of E₄ come only from the rule's side (D_R = O((v − 1/2)⁸), G^W = 0); [R-S-DATA] the corner formula of LEMMAS.fixed D3 (c) and its check Ψ_TTTT(S) = 𝔐(E₄) − 4cΩ̂²S₃(S) |""")
rep("""| B3 | Edge bounds on N₀: tier 1 from the case's cell certificates (|α| ≤ 4) on the first row, converted to |ℒ^J R̂ic| for J ∈ {TT, TTT, KTT, KKTT, KTTT}; tier 2 only if B5 fails. | lem:tl5-hfxi-residual (d) at order 4; that the cells cover [−10, u*] × {1/2} |""","""| ~~B3~~ [R-S-DATA] B3′ | ~~Edge bounds on N₀: tier 1 from the case's cell certificates (|α| ≤ 4) on the first row, converted to |ℒ^J R̂ic| for J ∈ {TT, TTT, KTT, KKTT, KTTT}; tier 2 only if B5 fails.~~ [R-S-DATA] The sources on N₀ by LEMMAS.fixed D3″: (S₃)_vv = −144𝒢^R/R_s, (S₃)_vx = 3R_s²e^(−2W_s)𝒢^s, and S₄, with their x-derivatives to order 3 (S₃) and 1 (S₄), by interval evaluation on [−10, u*] × [−1, 1] from the first-row integers; now, without p1A. | ~~lem:tl5-hfxi-residual (d) at order 4; that the cells cover [−10, u*] × {1/2}~~ [R-S-DATA] the symbol identity of D3″ and its constants against sec:appc-rule's normalisation; that every order-4 and order-5 input of (4.1) and of 𝒥₄ comes from here; that the elements met cover [−10, u*] |""")
rep("""| B5 | η₀ by (4.1) with (3.5), and δ_w's N₀ part by D5, per case. | D4's list of words and their multiplicities; the sup over u ≤ u* |""","""| B5 | η₀ by (4.1) with (3.5), and δ_w's N₀ part by D5, per case. | D4's list of words and their multiplicities; the sup over u ≤ u*; [R-S-DATA] the initial value of (3.5) with the S₃(S) term, and the ∆̸Π source in Φ₄ |""")
rep("""| B6 | ε₀, ε₁ and K̄₁ per case, and (9.1). | thm:tl5-xt (c)'s hypotheses, including ε₀ ≤ 1/4 |""","""| B6 | ε₀, ε₁ and K̄₁ per case, and (9.1). [R-S-DATA: against κ_m = 1/100; does not wait for K₃.] | thm:tl5-xt (c)'s hypotheses, including ε₀ ≤ 1/4; [R-S-DATA] that K̄₁ is evaluated with ĝ's fields, and u⁺ < −1 |""")
rep("""| B7 | N₁ hierarchy Ξ₁…Ξ₄ (Ξ₅ crude) by the defect method, with left-edge residual jets of order ≤ 4 and ĝ's jets of order ≤ 6 on the left edges. | D7's structure (∂_uH^(uu) the only extra Ξ_k coefficient); the defect enclosure; zero initial values on S |""","""| B7 | N₁ hierarchy Ξ₁…Ξ₄ (Ξ₅ crude) by the defect method, with left-edge residual jets of order ≤ 4 and ĝ's jets of order ≤ 6 on the left edges. [R-S-DATA: Ξ₁ by the continuity argument (7.3), with a computed X₁; left-edge residual jets by tier 1 (waits for p1A on (1, D_A)) or by direct evaluation on u = −10.] | D7's structure ~~(∂_uH^(uu) the only extra Ξ_k coefficient)~~ [R-S-DATA] (the quadratic terms 𝔮₁(Ξ₁)Ξ₁ at k = 1, the coefficients linear in Ξ₁ at k ≥ 2, the tangential derivatives of h in 𝔞₁); the defect enclosure; zero initial values on S; η_H in k-norms |""")
rep("""| B9 | On the pilot only, before any case: route R's Π and Φ₄ against B-SOLV's FLOAT jets through D1 (route D at order 3), as an independent check. | agreement to FLOAT level |""","""| B9 | On the pilot only, before any case: route R's Π and Φ₄ against B-SOLV's FLOAT jets through D1 (route D at order 3), as an independent check. [R-S-DATA: and D1's ∂_v³h against D3 (a) with (3.6): two derivations of the same Π.] | agreement to FLOAT level |""")
rep("""B1, B2, B4, B7 and B9 can be built now. B3 for (1, D_A) waits for p1A. B5, B6 and B8 compare against thresholds, which
wait for K₃ and WP-I.""","""~~B1, B2, B4, B7 and B9 can be built now. B3 for (1, D_A) waits for p1A. B5, B6 and B8 compare against thresholds, which
wait for K₃ and WP-I.~~

[R-S-DATA] Order: B1, B3′, B2, B5 (the computation; its comparison waits), B9, B4, B6, B7, B8, B10. B1, B3′, B2, B4, B5's
computation, B6 (with its comparison) and B9 can be built now. B7 waits for p1A only for (1, D_A)'s left-edge cells, and
only if tier 1 is used there. B5's and B8's comparisons wait for K₃ (through 𝔰₁) and for R₀, r_M0 (WP-G) and s_η0
(WP-F), held against one hbind set.""")

# 8
rep("""3. Whether tier 1 is fine enough on N₀ for (1, D_A): marginal at the ϱ_t level (§3.4).""","""3. ~~Whether tier 1 is fine enough on N₀ for (1, D_A): marginal at the ϱ_t level (§3.4).~~ [R-S-DATA: settled: tier 1 is
   not fine enough on N₀ (§3.1); LEMMAS.fixed D3″ replaces it there. What stays open is whether p1A's store keeps the
   left-column cell bounds at |α| ≤ 4 in usable form, for N₁.]""")
rep("""4. The thresholds: K₃ (p1A), and R₀, r_M0, L_η (WP-I). For the D* cases I found no η₀^♯ or ε^♯.""","""4. The thresholds: K₃ (p1A), and R₀, r_M0, L_η (~~WP-I~~ [R-S-DATA] WP-G and WP-F). For the D* cases I found no η₀^♯ or ε^♯.""")
rep("""   the order-4 form of lem:tl5-hfxi-residual (d), and the quasilinear structure used in D7.""","""   ~~the order-4 form of lem:tl5-hfxi-residual (d)~~ [R-S-DATA: not needed, (a) covers it], and the quasilinear
   structure used in D7. [R-S-DATA: and the new D3″, D6's norms and D7's (7.3), LEMMAS.fixed §11 items 9–12.]""")

# files
rep("""- Computation: S/sdata/seedgrowth.py (FLOAT check of R_s along N₀ and of the growth factor).""","""- Computation: S/sdata/seedgrowth.py (FLOAT check of R_s along N₀ and of the growth factor).
- [R-S-DATA] Fixed copies: S/rsdata/S-DATA.fixed.md (this file) and S/rsdata/LEMMAS.fixed.md; the symbol check
  S/rsdata/symbol_check.py with its output symbol_check.out; the review S/reader/reviews/R-S-DATA.md.""")

open(p,'w',encoding='utf-8').write(t)
print("ok part3")
