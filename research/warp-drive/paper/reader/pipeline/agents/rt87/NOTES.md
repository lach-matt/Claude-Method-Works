# R-T-87 notes (independent reader of T-87)
started 2026-12-12 19:35 UTC. HEAD a7770652, branch ccr-af9edcf6-9a60sz.
Draft S/reader/proofs/T-87.md md5 61a59c8b14113a22fa2a445fea53eb02 (to verify).
- md5s verified (draft, ch87, P-APPC2) 19:36. Read briefs, STYLE, DECISIONS, draft in full.
- Next: ch87 sites: couplings 10070-10150; aleph-constants 11950-12030; kinds 11794-11890; appc 1195-1290, 1289-1380
- 19:55 Checked so far:
  * E1a list complete vs grep of 𝔮_(jj') in ch87 (4615,5452,5829,5830,6307,7413(+ϱ,0),7633-7637,11970). counts ≥0 ok.
    k3 uses ‖𝔔_CJ‖ not 𝔮 -> 𝔵 not 𝔮-dependent. Clause's general "products" idiom = text's own (12020, 10500).
  * E2 needed & correct: kinds lemma f2(H)=𝔨_B via (∗) |H|≤2|h|; lem:tl5-hfc-h gives |H|≤𝔤₁|h| under 𝔰≤𝔰_♭; setting 𝔰≤𝔰₀^♮≤𝔰_♭.
    old reading max(𝔷,2) breaks 12012 (𝔨_B C_(P,ϱ)≤𝔎_ϱ) and 12023. Note: (d) comparison w/ hfd-words fine since 𝔤₁≤5/4<2.
  * E3 chain matches WPH (C3)(T5)(C4) term by term (K_c=4K_a/η). E4 arithmetic checked: 11/20, 1/10, 31/40 ok.
  * Candidate finding: E4 last para says (b) not shown but no pointer (lem:tl5-hfxi-rates / -data). m.
  * Candidate finding: E5 "finitely many intervals that cover" -> choice not single-valued at overlaps; need disjoint. m.
  * item 15 cite line: WPH claim at 235, draft says 226-228. n.
  * tilts/μ checked vs def:tl5-wg-domains 2110 and Placement 1354. ok.

## after restart (see date below)
- repo copy proofs/T-87.md (ab4c1d6e, commit 4cd3c472) equals scratch draft modulo whitespace: only lines 123-129 and 333-341 re-wrapped (justification paragraphs). HEAD 4cd3c472; ch87 and P-APPC2 unchanged (md5 verified).
- next: mechanics (line lengths, shifts, labels), completeness scan, then fixed copy + review.
Sat Dec 12 19:49:01 UTC 2026
- mechanics done: old text verbatim at all 5 sites; new labels unique; cited labels exist; widths <=120; shifts +4,+7,+4 / +19,+13,+34 recomputed OK.
- ch87 crosswalk records proof-source lines, not chapter lines: the draft's "Ch87's own crosswalk shifts" is wrong (n).
- table cites: item 15 WPH 235 (not 226-228); E3 note WPH chain at 163-166 (not 210-218); item 31 def:tl5-hf-identity does not exist (def:tl5-hf-current 3753); item 39 starts 6019.
- completeness: unlisted recent notes (APPC-PEND, P-RES2, P-XITH, SCOPE-*, RIG-COND/FAST, PROD-PREP) give nothing new; R-A-APPC4 n-4 (theta vs Theta_Omega), n-5 (s1 not printed) missing from table, covered by E5 -> n.
- E2: proof (d) also uses kB(P') <= kB(P) (P has max(z,2)); holds as g1<=5/4 -> n.
- E4: insertion after 1253 splits the paragraph ending at 1255; move to after 1255 (n).
- item 15 decided: text needs no monotonicity of targets; rho# nondecreasing in c_r^eta, c_s^eta (and not monotone in s1); H with upper ends sound by lem:appc-closing if one consistent set (targets + eta0# + eps# from one run).
- writer's NOTES read (consistent, nothing new).
- next: fixed copy via script S/rt87/fix.py, then review.
Sat Dec 12 20:00:55 UTC 2026
- fixed copy S/rt87/T-87.fixed.md written by S/rt87/fix.py from the draft; md5 b9f5be7a70014c0890d853581dde054e, 365 lines.
  E5 rewrap: 22 lines (+12); App C after 1255 +65, sec:appc-spot -> 1322; ch87 +4/+11/+16. Checked by S/rt87/apply.py
  (applied to scratch copies ch87.applied.md, appc.applied.md); lint: ch87 82 hits = original; App C only cross-file/pending hits added.
  Lint caught "|H|" at line start in my first E2 rewrap (table marker) -> rewrapped.
- next: review at S/reader/reviews/R-T-87.md, then hand back.
- 20:10 UTC: review written S/reader/reviews/R-T-87.md md5 47b4fcd54ff339ef9113052d64150ee8; fixed copy md5 78c0dd25e0635976bc2b157ef592d1a4 (after citation fix 9963-9964). Verdict CONFIRMED WITH THE FIXED COPY; 0 M, 3 m, 7 n. Handing back.
