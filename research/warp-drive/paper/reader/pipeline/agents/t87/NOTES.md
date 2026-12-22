# T-87 notes
- 2026-12-12 18:42 UTC start. HEAD ea00afcd. Draft target S/reader/proofs/T-87.md.
- Read WRITER-BRIEF, STYLE, DECISIONS. STATUS 1-140.

- 192 post-11-21 files listed in t87/postfiles.txt; keyword hits in hits1.txt, hits2.txt.
- Reading order: WPP, WPE, WPH, WPF, W-DEC, W-L2, WP-AX, WP-Z, WP-CPL, CPF, CPF2, WP-D, L4, GF, PHI-*, RIG-*, PREFLIGHT, PORT-B, SLAB-G (+P-SLABTXT merged), A-APPC3/4, APPC-PEND, I-RULE, SCOPE-*, DZ-FIX*, P-RIG0/XITH/RES2.
## Items (running)
1. WPP/R-WPP m2: kB in K', K^aleph = max(z,g1). Text 11966-11972 def:tl5-hfaleph-constants. kB literal = max(z,2) (5770); def:tl5-hfv-constants 6433 replaces only in K,K_rho,K_0. Proof of thm:tl5-hfaleph4 last claims (12041-2) needs kB C_P' <= K -> needs kB<=max(z,g1); also P' <= K'... CHANGE: sentence after 𝔎′ def; proof: g1>=1, lem:tl5-hfc-h |H|<=g1|h| where s<=s_flat (7760). g1<=5/4 (s_flat<=1/8).
2. WPP/R-WPP n1: q by q^Xi clause end of (a) lem:tl5-hfxi-couplings 10087-10088; proof 10144-10146. CHANGE.
3. WPP P3 triples reading -> NONE (proof states bounds explicitly 12010-12015).
4. g1 = 1+2s_flat: text only def 5623, 7762; ALREADY. App C Placement 1357 lists s_b per case (placement not text).
5. WPH F3 budget split: App C 1231-1234 text. Read WPH §1.3.
5. WPH F3 (WPH.md:782, R-WPH:121): App C 1228-1232 "one tenth of the bound that its closing needs" undefined w/o split. CHANGE: state chain (C3),(T5),(C4) (WPH.md 210-232) + proof closing at targets (strict) -> covers F5 (WPH.md:784). Data per case (r, s) only in Placement 1352-1360 -> flag.
6. WPH F1, F2, F4, N3 -> NONE (evaluator/review/SCOPE-R). N1 (names) covered by 5. N2 eps_M base form rho^2 (4994) vs rho*eta0 at index s: NONE (text right).
7. WPE/R-WPE m1: rem:tl5-hf-weight (3970-3975) admits untilted reading for prop:tl5-hf-linear only; hyp (b) uses hat rates w/ two theta. Proved eval uses tau-reading (text's). -> ALREADY (remark scoped to eq:tl5-hf-linear) ; no extension (would be new claim; author's).
8. WPE kappa=kappa'=1/100: text free (2110). App C 1218 "tilted domain" never fixes tilts; App C uses kappa for contact order 4 (113). CHANGE: state tilts 1/100 in App C w/o symbol kappa.
9. WPE Q: remark 3888-3892 can't shorten test (a_i not monotone): NONE (remark correct, conditional). lem:tl5-hfxi-rates no margin: NONE.
10. R-WPE n3: text says nothing about choice among pairs (theta1,theta2): hyp (b) is about pair used. NONE (theorem stated for given pair).
- 19:12 UTC (after context restart). HEAD a7770652 now; ch87 and P-APPC2 md5 unchanged (134adfed, 443c510e).
11. SLAB-G item 5 (uM per slab) ALREADY 10303-10306; item 6 ALREADY 6020-6031, 10324. P-SLABTXT: CHANGE App C sentence (options + uM constant on finitely many t-intervals).
12. R-A-APPC3 n-2 tie rule: CHANGE parenthesis in App C after "whatever its Y'". m-4 NONE (moot).
13. W-L2 levers (a) ALREADY 9132-9133; (d) ALREADY 9508-9510. W-DEC NONE.
14. WP-AX r0<=sqrt2 r#: NONE. P-AX5 M^aleph<=M0 ALREADY 11885.
15. WP-Z/WP-CPL f2 NONE (author 2026-12-12). WPF item5 NONE; WPF others NONE; R-WPF n7 NONE.
16. WPP (b),(c) ALREADY 9966-9969. PORT-B NONE. PHI-* ALREADY. RIG-* ALREADY/NONE. S-RIG 1.3 ALREADY. P-RIG0 ALREADY. I-RULE, R-P-APPC2 m-2/m-9, S-RULE ALREADY.
17. Data of cases (kappa=1/100, mu) CHANGE in App C sec:appc-outcomes; other data with targets [[pending:computational-appc-targets]].
Next: re-read exact lines, write draft.
- 19:25 UTC: decided edits E1a,E1b (couplings (a)+proof), E2 (def aleph kB), E3 (App C targets split), E4 (lem:appc-closing new), E5 (App C choice paragraph: tie, slabs, data). Writing draft.

## 2026-12-12 19:34 UTC — final
- §3 merge notes corrected: E5 adds 13, total shift 66, sec:appc-spot 1257 -> 1323.
- Width re-check over all 11 fenced blocks: max 120 characters (characters, python3 -I).
- Labels re-checked: 28 cited, all defined once in chapters/ + P-APPC2 except the three new
  (eq:appc-split, eq:appc-budgets, lem:appc-closing), each defined once in the new text and nowhere else.
- Forbidden-word scan of new text clean.
- Base md5s unchanged (ch87 134adfed…, P-APPC2 443c510e…).
- Draft reader/proofs/T-87.md, 353 lines, md5 61a59c8b14113a22fa2a445fea53eb02. Handing back.
