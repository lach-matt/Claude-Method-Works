import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
T = '[R-SCOPE-W'
E = []
def r(a, b):
    E.append((a, b))
# header
r("# SCOPE-W: the outstanding work of Appendix C re-evaluated for changes of scope\n",
  "# SCOPE-W: the outstanding work of Appendix C re-evaluated for changes of scope\n\n[R-SCOPE-W] Fixed copy by R-SCOPE-W, 2026-12-13. Every change is marked [R-SCOPE-W]; struck text is shown as ~~text~~. The review is S/reader/reviews/R-SCOPE-W.md. Unmarked text is the report's own.\n")
# section 0
r("on PREFLIGHT's (f, ϱ_t) front. Moving f down by 0.05–0.10 decade raises ϱ_t by 0.9–1.2 decades (FLOAT). The cost\nlands on f, which has about 7 decades of room (FLOAT).",
  "on PREFLIGHT's (f, ϱ_t) front. Moving f down by 0.05–0.10 decade raises ϱ_t by 0.9–1.2 decades (FLOAT) [R-SCOPE-W: from the same-floor row; 0.89–1.03 in RC7cr, and 1.58–1.72 from the adopted rule row]. The cost\nlands on f, which has about 7 decades of room (~~FLOAT~~ [R-SCOPE-W: estimated, from read figures on the M = 124 reference's v-strip, PREFLIGHT §8]).")
r("lem:appc-closing holds for every split s_ℵ ∈ (0, 1) and every r_ℵ (PROVED). The text changes only\n  in the numbers it enters.",
  "lem:appc-closing holds for every split s_ℵ ∈ (0, 1) and every r_ℵ [R-SCOPE-W: ∈ (0, 1 − max(ϑ₁, ϑ₂))] (PROVED). The text changes only\n  in the numbers it enters. [R-SCOPE-W: Whether a given row is admissible, with its θ and x, is H's per-row check of thm:tl5-hfaleph4 (b) and (c), not this lemma.]")
r("- **What it absorbs.** The gain is the size of the whole loss in the level-0 proved inputs: S_F is 1.127 decades above\n  the float and W 0.393 decades above it (computed, WP-PROV).",
  "- **What it absorbs.** ~~The gain is the size of the whole loss in the level-0 proved inputs: S_F is 1.127 decades above\n  the float and W 0.393 decades above it (computed, WP-PROV).~~ [R-SCOPE-W: The record's one H run on partial proved inputs (element (1,1)'s level-0 letters only: 10.4 % of G's asks and 17.6 % of F's cells; FLOAT; WP-PROV l.338–343) moved both pins by −0.86 decade, with S_F 1.127 and W 0.393 above the float. S_F enters through the sum c_S, and W not at all while the closing binds. On R-PREFLIGHT's corrected (2,1) margins that leaves about 1.2–1.4 decades on the front rows and about −0.35 at the adopted rule row (FLOAT, partial). So the front is needed, not merely useful. The full loss is a lower bound until the other three elements are served and K₃ is read. If p1A stops at maxlev with hot leaves, 𝔰₁ falls about 5,040× and the front cannot absorb it (R-WP-PROV M3).]")
r("- **What it saves.** If S5's measured margin at element (2,1) confirms the FLOAT forecast, G's refinement loop",
  "- **What it saves.** If S5's measured margin at element (2,1) confirms the FLOAT forecast [R-SCOPE-W: and the full proved inputs and K₃, read with DONE.json `complete`, leave it standing], G's refinement loop")
r("the element sets, formed with the case's μ (PROVED, from the definition).",
  "the element sets, formed with the case's μ (PROVED, from the definition). [R-SCOPE-W: S5's sizing is not target-independent. Its orders N, its ρ and its tail tolerance are chosen against a target (B-SOLV HANDOFF l.16). So set the tail below the lowest target M2 allows, or accept a rerun.]")
r("day on the post-passes, if wpd.py's claims take more than two workers (not checked).",
  "day on the post-passes, if wpd.py's claims take more than two workers (not checked) [R-SCOPE-W: they do, after a stop and resume; see C12].")
r("**Three obligations are missing from STATUS's list.**\n\n- The data checks η₀ ≤ η₀^♯ and δ_w ≤ ε^♯. WPH §8 assigns them to WP-I, but there is no tool and no cost.",
  "**Three obligations are missing from STATUS's list.** [R-SCOPE-W: Four. (a) is named in STATUS's R-T-87 paragraph, l.488–496, but scheduled nowhere.]\n\n- The data checks η₀ ≤ η₀^♯ and δ_w ≤ ε^♯. WPH §8 [R-SCOPE-W: §2.6 l.355–357 and §6 items 4–5] assigns them to WP-I [R-SCOPE-W: δ_w to the data, η₀ to WP-I], but there is no tool and no cost. [R-SCOPE-W: On N₀ they need the development's v-derivatives of orders 4 to N + 1, fixed by the transport hierarchy, so a validated enclosure is needed there, as on N₁.]")
r("- If the double-null form is claimed, the hypotheses of thm:tl5-dn for each ĝ.\n",
  "- If the double-null form is claimed, the hypotheses of thm:tl5-dn for each ĝ.\n- [R-SCOPE-W: added] The first-stage conditions (X) and (T) for each ĝ (thm:tl5-xt (c): ε₀, ε₁ and K̄₁ on N₁). Without them G^♯ is not wave-gauge data (cor:tl5-wg-data-first-stage), and thm:tl5-hf does not apply.\n")
r("**Disk is a near-term risk that is not in the record.**",
  "**Disk is a near-term risk that is not in the record.** [R-SCOPE-W: Superseded. The clone and a fetch pack were removed, and df showed 8,930 MB free at 00:2x UTC 12-13, enough through (1, D_A). For D*, add the assembly, which needs every element file at once (7.5 GB for (1, D*) at G0k's parameters, I-RULE), and split the execution by resume, not the segments.]")
r("| F and G in D* | central about 700 | not costed in the record |\n",
  "| F and G in D* | central about 700 | not costed in the record |\n\n[R-SCOPE-W] About 9,000 of the roughly 9,250 CPU-h central difference is C3: G's and F's refinement avoided in all three cases. It holds only if C3 does (review M1, M2, m10).\n")
# inventory
r("| estimated 5–30 per case, plus a tool | 1–3 days to build | yes |",
  "| estimated 5–30 per case, plus a tool [R-SCOPE-W: not estimated on N₀ or N₁, since both need a validated transport enclosure (review M3); add (X) and (T) (M4)] | 1–3 days to build | yes |")
# Q2(a)
r("- **Disk.** Its end-of-run write of about 4 GB of .elem/.coef (PROD-PREP, scaled from s1B), against 4.5 GB free\n  (computed).",
  "- **Disk.** Its end-of-run write of about 4 GB of .elem/.coef (PROD-PREP, scaled from s1B), against 4.5 GB free\n  (computed). [R-SCOPE-W: .coef is coef_qd's post-processing product. Free disk is now 8,930 MB.]")
# Q2(b)
r("eq:appc-rule-z, P-APPC2 line 801;", "eq:appc-rule-z, P-APPC2 line 801 [R-SCOPE-W: 802];")
# Q2(e)
r("1292). So 3a reduces to item 9, a producer of those two bounds. It needs no new definition in sec:appc-rule. The\n  reference part would add one.",
  "1292). So 3a reduces to item 9, a producer of those two bounds. It needs no new definition in sec:appc-rule. The\n  reference part would add one. [R-SCOPE-W: But the certified mismatch has to be certified. The development's v-derivatives of orders 4 to N + 1 on N₀ (Placement 3a's own words, P-APPC2 l.1478–1481) differ from the seed's (lem:tl5-xt-seed-jets (b)). That needs a validated enclosure of the transport hierarchy along N₀ and a lemma for it. The appendix carries no marker for the η₀ and δ_w certificates, and one is needed at the merge.]")
# Q3 table row
r("| 9 data checks on N₀ | exact evaluation | ĝ − seed = (v − 1/2)⁴ × polynomial on N₀ (lem:appc-approximant (b)), so transverse derivatives of order 4 at v = 1/2 are exact multiples of the rule's integers; a 2D interval evaluation over (u, x) | applicable and cheap (estimated) | a few lines |",
  "| 9 data checks on N₀ | ~~exact evaluation~~ [R-SCOPE-W: a validated enclosure of the transport hierarchy along N₀ (Lohner; Berz–Makino; or Gronwall on a defect)] | ĝ − seed = (v − 1/2)⁴ × polynomial on N₀ (lem:appc-approximant (b)), so transverse derivatives of order 4 at v = 1/2 are exact multiples of the rule's integers; a 2D interval evaluation over (u, x) [R-SCOPE-W: that is ĝ's side only. η₀ and δ_w are of g − ĝ, and g's orders 4 to N + 1 on N₀ are the development's (lem:tl5-xt-seed-jets (b))] | ~~applicable and cheap (estimated)~~ [R-SCOPE-W: needed; cost not estimated] | ~~a few lines~~ [R-SCOPE-W: a lemma, 0.5–1 page by the N₁ row's estimate] |")
# literature
r("Reliable Computing 4 (1998). doi:10.1023/A:1024467732637. **Checked** (pages unchecked).",
  "Reliable Computing 4(4), 361–369 (1998). doi:10.1023/A:1024467732637. **Checked** [R-SCOPE-W: pages checked].")
r("Ullrich (eds.), Computer Arithmetic, Teubner (1987). **Unchecked.**",
  "Ullrich (eds.), Computer Arithmetic, Teubner (1987). ~~**Unchecked.**~~ [R-SCOPE-W: *Computerarithmetic: Scientific Computation and Programming Languages*, B. G. Teubner, Stuttgart 1987, pp. 255–286. **Checked.**]")
r("doi:10.1137/1.9780898717716. **Unchecked.**",
  "doi:10.1137/1.9780898717716. ~~**Unchecked.**~~ [R-SCOPE-W: **Checked.**]")
r("*Approximation Theory and Approximation Practice.* SIAM (2013). **Unchecked.**",
  "*Approximation Theory and Approximation Practice.* SIAM (2013). ~~**Unchecked.**~~ [R-SCOPE-W: Theorem 8.1 as cited; extended edition SIAM 2019, doi:10.1137/1.9781611975949. **Checked.**]")
r("Springer (1966; 2nd ed. 1976). **Unchecked.**",
  "Springer (1966; 2nd ed. 1976). ~~**Unchecked.**~~ [R-SCOPE-W: doi:10.1007/978-3-662-12678-3 and doi:10.1007/978-3-642-66282-9. **Checked.**]")
r("doi:10.1007/s40324-019-00186-x. **Unchecked.**",
  "doi:10.1007/s40324-019-00186-x. ~~**Unchecked.**~~ [R-SCOPE-W: SeMA J. 76(3); arXiv:1810.00745. **Checked.**]")
r("None of these needs to be cited if the changes below are adopted. The only new mathematics proposed is the N₁ bound\nof item 9, and only if it is needed.",
  "None of these needs to be cited if the changes below are adopted. The only new mathematics proposed is the N₁ bound\nof item 9, and only if it is needed [R-SCOPE-W: and the N₀ bound, which is needed in any case (review M3)].")
# plan
r("   from 4.5 GB to about 8.4 GB.", "   from 4.5 GB to about 8.4 GB. [R-SCOPE-W: Done. 8,930 MB free at 00:2x UTC 12-13.]")
r("3. **Build the data-check producer** (item 9): N₀ exactly; N₁ after deciding what G^♯ is there.",
  "3. **Build the data-check producer** (item 9): N₀ ~~exactly~~ [R-SCOPE-W: by a validated enclosure of the transport hierarchy along N₀]; N₁ after deciding what G^♯ is there. [R-SCOPE-W: Compute (X) and (T) for each ĝ from the same N₁ producer.]")
r("  - Then they go to p1A's post-passes as extra workers, if the claim scheme allows it.",
  "  - Then they go to p1A's post-passes as extra workers, if the claim scheme allows it. [R-SCOPE-W: Claims are atomic and take any number of workers, but adding workers means a stop and resume, and cpl and cpf2 are serial addq passes (C12).]")
r("- **After the post-passes:** K₃ per row, 𝔰₁^Ξ, E, F and G sized to S5's margin (C3), H, then hbind bind and check.",
  "- **After the post-passes:** K₃ per row, 𝔰₁^Ξ, E, F and G sized to S5's margin (C3), H, then hbind bind and check. [R-SCOPE-W: Read K₃ only with DONE.json `complete` and no hot leaf. Its value decides whether C3 stands.]")
r("- With C1–C10: about 1,600–9,200 CPU-h, central about 3,750. At 96 CPU-h a day that is about 17–96 days, central\n  about 39.",
  "- With C1–C10: about 1,600–9,200 CPU-h, central about 3,750. At 96 CPU-h a day that is about 17–96 days, central\n  about 39. [R-SCOPE-W: Conditional on C3 holding in all three cases.]")
# C1
r("- **Risk.** S5's memory (B-SOLV's cert3 reached 11.6 GB) beside p1A's two 1.2–1.5 GB workers. Run it alone on its\n  two cores.",
  "- **Risk.** S5's memory (B-SOLV's cert3 reached 11.6 GB) beside p1A's two 1.2–1.5 GB workers. Run it alone on its\n  two cores. [R-SCOPE-W: Also a rerun, if the targets fall below its tail tolerance (review M1, M2, m6).]")
# C2
r("- **Saving.** In D_A, ϱ_t gains 0.93 decade at f −0.05 and 1.16 at f −0.10 (PREFLIGHT front table, FLOAT).",
  "- **Saving.** In D_A, ϱ_t gains 0.93 decade at f −0.05 and 1.16 at f −0.10 (PREFLIGHT front table, FLOAT) [R-SCOPE-W: from the same-floor row in C7p; 0.89 and 1.03 in RC7cr; from the adopted rule row, 1.58 and 1.72].")
r("  (FLOAT). f keeps about 7 decades (FLOAT).", "  (FLOAT). f keeps about 7 decades (~~FLOAT~~ [R-SCOPE-W: estimated]).")
r("  into ε^♯ and hence into both targets (deduced from eq:appc-budgets). The gain absorbs the level-0 rise of 1.127\n  decades in S_F and 0.393 in W (computed, WP-PROV).",
  "  into ε^♯ and hence into both targets (deduced from eq:appc-budgets). ~~The gain absorbs the level-0 rise of 1.127\n  decades in S_F and 0.393 in W (computed, WP-PROV).~~ [R-SCOPE-W: \"One for one\" is contradicted by WP-PROV's H run: both pins fell 0.86, not 1.13, because S_F enters through the sum c_S. The figures are FLOAT and come from element (1,1) only. On them the (2,1) margin is about −0.35 at the rule row and 1.2–1.4 at the front, so the front is needed. Absorption of the full loss is not established until the other elements are served and K₃ is read (review M1, M2).]")
r("- **Evidence.** Admissibility is PROVED: lem:appc-closing holds for any s_ℵ ∈ (0, 1) and any r_ℵ. The text changes\n  only in its data.",
  "- **Evidence.** Admissibility is PROVED: lem:appc-closing holds for any s_ℵ ∈ (0, 1) and any r_ℵ [R-SCOPE-W: ∈ (0, 1 − max ϑ); each row's θ and x are H's check]. The text changes\n  only in its data.")
r("- **Risk.** The printed targets move further from A-APPC4's pins: f down by up to 0.1 decade plus the proved losses.",
  "- **Risk.** The printed targets move further from A-APPC4's pins: f down by up to 0.1 decade plus the proved losses. [R-SCOPE-W: The margins use P-RES2's layout-A 2𝒢^ρ. p1A's values at (1,1) and (1,2) are 0.80 and 0.72 decade larger, and (2,1)'s is still running. So S5's margin must use p1A's values, and the binding element may change.]")
# C3
r("  about 1.1–1.4 decades (FLOAT). Then:",
  "  about 1.1–1.4 decades (FLOAT) [R-SCOPE-W: On the record's figures, 2.09–2.23 − 0.86 ≈ 1.2–1.4. That is partial (one element of four) and before K₃: a lower bound of the loss, not the whole]. Then:")
r("- **Evidence.** Estimated. It depends on S5's number and on SCOPE-P's route.",
  "- **Evidence.** Estimated. It depends on S5's number and on SCOPE-P's route [R-SCOPE-W: and on the full proved inputs and on K₃ (review M1, M2)].")
# C5
r("- **Evidence.** The text is reader-confirmed (R-A-APPC4 0M). No new mathematics is added.",
  "- **Evidence.** The text is reader-confirmed (R-A-APPC4 0M). No new mathematics is added. [R-SCOPE-W: Add pending markers for the η₀ and δ_w certificates and for (X) and (T), which the appendix does not carry (review M3, M4).]")
# C7
r("  production checks its own defects per cell.",
  "  production checks its own defects per cell. [R-SCOPE-W: It also drops I-RULE's segment criterion of agreement with the quad-double reference where it covers. That is not a proof-path criterion. Choosing p after the production costs one S5 per candidate p.]")
# C8
r("**C8. Reclaim the checkpoint clone's 3.87 GiB of loose objects before s1C_r's end. Plan D*'s disk.**",
  "**C8. Reclaim the checkpoint clone's 3.87 GiB of loose objects before s1C_r's end. Plan D*'s disk.** [R-SCOPE-W: The reclaim is done: 8,930 MB free at 00:2x UTC 12-13.]")
r("  (I-RULE: segmenting does not change the output) and push and delete per piece.",
  "  (I-RULE: segmenting does not change the output) and push and delete per piece. [R-SCOPE-W: Split the execution by resume. Moving segment boundaries changes the parameters, and the equal-M resampling may change the integers. Plan room for assembly too: every element file at once, 7.5 GB for (1, D*) at G0k's parameters (I-RULE), more at today's M.]")
# C10
r("**C10. Add three items to the outstanding list.**", "**C10. Add three items to the outstanding list.** [R-SCOPE-W: Four; (d) is added.]")
r("  N of order at most 4, and 5 in the 𝔟 terms (def:tl5-hf4-constants). WPH §8 items 4–5 leave them to WP-I. Estimated\n  5–30 CPU-h per case plus a tool. On N₀ the computation is exact (ĝ − seed = (v − 1/2)⁴ × polynomial). On N₁ it\n  depends on what G^♯ is.",
  "  N of order at most 4, and 5 in the 𝔟 terms (def:tl5-hf4-constants). WPH §8 [R-SCOPE-W: §2.6 l.355–357 and §6] items 4–5 leave them to WP-I [R-SCOPE-W: δ_w to the data]. Estimated\n  5–30 CPU-h per case plus a tool. ~~On N₀ the computation is exact (ĝ − seed = (v − 1/2)⁴ × polynomial).~~ [R-SCOPE-W: On N₀ it is not exact. η₀ and δ_w are of g − ĝ, and g's v-derivatives of orders 4 to N + 1 on N₀ are the development's, fixed by the transport hierarchy (lem:tl5-xt-seed-jets (b); Placement 3a). A validated enclosure is needed there, as on N₁; cost not estimated.] On N₁ it\n  depends on what G^♯ is.")
r("- (c) **If the double-null form is claimed, thm:tl5-dn's hypotheses for each ĝ.** Not costed.\n",
  "- (c) **If the double-null form is claimed, thm:tl5-dn's hypotheses for each ĝ.** Not costed.\n- (d) [R-SCOPE-W: added] **The first-stage conditions (X) and (T) for each ĝ** (thm:tl5-xt (c): 2ε₀ + 4.996 (v* − 1/2) e^(K̄₁(v* − 1/2)) ε₁ < κ_m, with ε₀ and ε₁ on N₁ from lem:tl5-xt-gauge (c)). Without them G^♯ is not wave-gauge data (cor:tl5-wg-data-first-stage), and thm:tl5-hf does not apply. ε₁ needs the development's first transverse derivatives on N₁, from the same producer as (a). Not costed; likely small.\n")
r("- **Decides.** Coordinator for (a). Author for the scope of (b) and (c).",
  "- **Decides.** Coordinator for (a) [R-SCOPE-W: and (d)]. Author for the scope of (b) and (c).")
# C12
r("- **Evidence.** None yet. It depends on wpd.py's claim scheme and the sidecars' independence, which I did not read.",
  "- **Evidence.** None yet. It depends on wpd.py's claim scheme and the sidecars' independence, which I did not read. [R-SCOPE-W: Read:\n  - claim() is an atomic os.mkdir (wpd.py l.595–599), so any number of workers is safe;\n  - `wpd_run.sh start RUN [NW]` refuses while workers are alive, so adding workers means a stop and resume;\n  - cpl and cpf2 run as addq, one serial process with an unlocked read-modify-write of config.json (R-WP-CPL M3), and the confirmed recipes require each to run alone after DONE;\n  - L4 is claimable after the coupling addq (WP-L4).\n  Concurrency needs staggered registrations and the readers' confirmation.]")
# section 6
r("   the 2.2–2.5 decades are FLOAT.", "   the 2.2–2.5 decades are FLOAT. [R-SCOPE-W: They are also partial: 1.2–1.4 after the one-element proved loss, before K₃.]")
r("3. **What G^♯ is on N₁, and so whether the data check there needs a validated ODE bound** (item 9).",
  "3. **What G^♯ is on N₁, and so whether the data check there needs a validated ODE bound** (item 9). [R-SCOPE-W: On N₀ it does in any case (review M3).]")
r("6. **Whether wpd.py takes more than two workers** for the post-passes (C12, Q2(a)).",
  "6. **Whether wpd.py takes more than two workers** for the post-passes (C12, Q2(a)). [R-SCOPE-W: Answered: yes, after a stop and resume; see C12.]")
r("9. **The five unchecked literature entries, and the page range of Berz–Makino,** in §3.",
  "9. **The five unchecked literature entries, and the page range of Berz–Makino,** in §3. [R-SCOPE-W: Closed: all confirmed.]\n10. [R-SCOPE-W: added] **K₃ from p1A**, read only with DONE.json `complete` and refine.log's last `hot` empty. It decides 𝔰₁, and so whether C2's front absorbs the proved loss and whether C3 saves anything (R-WP-PROV M3).")
bad = 0
for a, b in E:
    c = s.count(a)
    if c != 1:
        print('COUNT', c, repr(a[:70])); bad += 1
        continue
    s = s.replace(a, b)
if bad:
    sys.exit(1)
open(dst, 'w', encoding='utf-8').write(s)
print('edits', len(E), 'markers', s.count(T))
