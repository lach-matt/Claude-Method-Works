# R-SCOPE-W notes (resume file)
Started 2026-12-13 00:00 UTC. Brief: S/brief_rscopew.txt. Report S/reader/reports/SCOPE-W.md md5 7e0dd534... (576 lines) confirmed.
Deliver: S/reader/reviews/R-SCOPE-W.md ; fixed copy S/rscopew/SCOPE-W.fixed.md if needed.
Disk at start: 8.8G avail. Mem avail 11 GB.

## Progress
- [ ] read report + notes

## Findings so far (written 2026-12-13 00:13 UTC after a context compaction)
Documents: STATUS now 637f76f6 @932f31a2 (report read f0e86aab @c7a641d0); DECISIONS 60624acf, P-APPC2 a0e95774, ch87 102eaeba unchanged.
- M1 (l.28-30, 451-452, C3 465-469): "whole loss in the level-0 proved inputs" false: 1.127 / 0.393 measured with element (1,1) only
  (10.4% of G asks, 17.6% of F cells; WP-PROV 5.4/7, R-WP-PROV warn full move may be larger). "one for one" contradicted:
  WP-PROV H run (h_conv --dW 0.3934 --dSF 1.1339) moves BOTH pins -0.86 (rho_t -20.47->-21.33, f -20.62->-21.48); eps# 1.36e-16->1.88e-17.
  C3 "1.1-1.4 left" subtracts S_F only, inconsistent with C2 "absorbs S_F and W".
- M2 (missed): K3 / s1 (R-WP-PROV M3): s1 0.93-7.76x smaller (or ~5,040x if DONE incomplete); s1 enters eps# 2nd term, eta0#, rho# 3rd term
  (saturation ~-18.8 likely s1/c_s^rho cap) and W, S_F. Front's absorption ignores it.
- M3 (C10(a), l.347 item 9): N0 data check not "exact": eta0/delta_w compare ghat with G#, whose 4th (5th in b terms) v-jets on N0 are
  development's, differ from seed's (lem:tl5-xt-seed-jets (b)); needs enclosure of transport hierarchy along N0 (Placement 3a).
- M4 (missed): (X),(T) for ghat (thm:tl5-xt (c) via cor:tl5-wg-data-first-stage) for G# to exist with ghat != g_N on N1; ghat a background.
- m: "every r_aleph" -> r in (0, 1-max(theta1,theta2)); front rows change theta, x too.
- m: 0.93/1.16 are C7p gains from same-floor row; RC7cr fixed: 0.89/1.03 from same-floor, +1.58/+1.72 from adopted rule row.
- m: "7 decades" from M=124 reference v-strip read figures (PREFLIGHT 8), estimate; right quantity.
- m: margins use P-RES2 layout-A 2G^rho; p1A proved (1,1) 10.5557 (10^1.32 vs 0.527), (1,2) 5.59207 (10^1.05 vs 0.324), (2,1) >= 62.33 running.
- m: C10(a) half-true: SCOPE-R adopted WP-I row includes eta0 < s1; delta_w in no plan; no marker; C5 "no new definition" -> needs text.
- m: C1: S5 parameters sized to targets; rerun if misses; order |alpha|<=4 vs B-SOLV order 3.
- n: "WPH 8" does not exist -> WPH 2.6 and 6 items 4-5. STATUS md5 changed since.
- Confirmed: marker table (17/6/11); "nothing for E"; certificates depend on ghat, mu only; front mechanism sound.
## Check 3 (s1C_r)
(checks 3-9, written 2026-12-13 00:3x UTC)
- s1C_r: on no proof path (accepted_00.md: certification decides; qd agreement 7.2e-42 is information). col 22/30 at 21:45 12-12, ~20,400 s/col -> ends ~19:00 UTC 12-14. Confirmed.
- C7: p only at eq:appc-rule-z (P-APPC2 l.802; report says 801). m: drops I-RULE's "agreement with qd reference where it covers" segment criterion (not proof-path); p chosen after production -> S5 per candidate p.
- C1: m: S5's N, rho sized to a tail tolerance set against the target (B-SOLV l.16: tail3 <~ 1e-16 for target); lower targets -> rerun. cert3 supports K=4 (B-SOLV l.68-77). OK.
- R > 0: certified inside S5 (lem:appc-analytic (iii): Re R >= r_s - q_R > 0). DROP from M4.
- M4 refined: (X),(T) via thm:tl5-xt (c): eps0 = max_N1 |g_N - ghat|, eps1 = max_N1 |D(g' - ghat)| (development's transverse derivs on N1), K1bar; 2eps0 + 4.996(v*-1/2)e^{K1bar(v*-1/2)} eps1 < kappa_m. Not in STATUS, P-APPC2 or SCOPE-W (grep). P-APPC2 l.306: W = seed's on the cone; N1 data rounded sweeps -> ghat != g_N on N1 -> (c) applies.
- M3 refined: eta0 is for h = g - ghat (lem:tl5-hf-linfty l.4482); report computes ghat - seed. Placement 3a (l.1478-1481) names transport hierarchy along N0.
- Totals: (1,D_A) 650 + D* 1,450-4,000 + D* F,G 700 = 3,750 central; as planned 3,650 + ~2,400 + 150 + ~6,700 = ~13,000. ~9,000 of ~9,250 difference is C3 (incl. extrapolation to D*). Arithmetic consistent.
- M1 numbers: eps# 1.36e-16 -> 1.88e-17 = -0.86 dec. Margins minus 0.86: rule row 0.51 -> -0.35; front 2.09/2.23 -> 1.23/1.37. (Coincides numerically with C3's 1.1-1.4 = 2.36/2.50 - 1.127, but with wrong reasoning: unbracketed margins, wrong loss.)
- Literature: all 4 "checked" confirmed (Berz-Makino RC 4(4) 361-369; Johansson TC 66(8) 1281-1292; DLM SINUM 45(4) 1398-1424; Rump AN 19 287-449). 5 unchecked confirmed (Lohner pp.255-286 Teubner 1987 "Computerarithmetic: Scientific Computation and Programming Languages"; MKC SIAM 2009 doi ok; Trefethen 2013 Thm 8.1 ok; Kato ok; Gomez-Serrano SeMA 76(3) 459-484 doi ok).
- Disk now 8,930 MB avail (00:2x UTC 12-13); mem 12.0 GB avail.
(00:36 UTC 12-13) Review written: S/reader/reviews/R-SCOPE-W.md. Fixed copy S/rscopew/SCOPE-W.fixed.md (49 edits, tools/mkfixed.py). Verdict CONFIRMED WITH THE FIXED COPY. Findings 4M 10m 5n. Hand back next.
