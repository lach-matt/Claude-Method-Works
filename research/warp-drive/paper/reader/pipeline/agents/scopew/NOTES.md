# SCOPE-W notes (started 2026-12-12 23:24 UTC)

## Status read (STATUS.md at c7a641d0, 915 lines)
- Running para now dated 23:25 UTC. p1A: element (1,2) complete 23:23 UTC (G^rho <= 5.59207, 18,242 CPU-s);
  worker 0 on (2,1); level 0 at 49 of 96 chunks; no failed cell since WP-GF fix.
- Level 0 needs ~50,000 CPU-s more (~14 h one worker), three elements 52,500-65,700 CPU-s (now two left:
  (2,1) and (2,2)); finer levels follow; stops at level 5 (DONE.json even with hot cells).
- s1C_r: STATUS says 20 of 30 columns at 10:18 UTC 12-12, 20,083 s per column on two threads; brief says col 22
  at 22:44. ~45 h left.
- Production (1, D_A) complete 00:29 UTC 12-12; case.txt 135.9 MB sha256 51bac7e8; on checkpoint branch cbc0bcb.
  Worst cells: seg0 accepted by deduction (3 cells col 15 at 1.2e-56, 1.8e-57, 2.7e-57 > 1e-57 cell criterion);
  seg1 2.6e-70, seg2 8.4e-69, seg3 3.6e-68, seg4 5.4e-69, seg5 2.8e-69.
- Post-pass order on p1A (STATUS): DONE.json -> coupling addq (cplmod 2d86d7dd) + cplcheck + verify (+opt finish
  for K3 handoff) -> WP-L4 fixed patch install (wpd.py 042da6c7), enable --l4 0 --cf --cf-phic fast, resume two
  workers (39-61 h wall, 43-88 + ~34 CPU-h) -> verify, finish -> cpf2 (cpfmod2 c097ac5a) addq, cpfcheck, verify
  (~36 CPU-h level 0 est.) -> ax (few CPU-s) -> finish.
- WP-PROV: at level 0, E lambda 4.45-4.95 vs 1; F's W +0.393 dec; G's S_F +1.127 dec; K3 over element (1,1)
  level 0 >= 1.386e7 vs case 2,749.6; threshold 21,332.03. Refinement loop estimates: E 1e4-1e6 CPU-h (central
  1e5, not affordable isotropic), F 15-3,000 (central 350), G 30-1e5 (central 3,000).
- "Next, in order" (STATUS 766): ... S5 on production's elements; post-processing of s1C_r and v-strip against
  target; D* pilots; merge of App C; rebuild PAPER.md + PDF.
- Earlier record: "segment 0 of (1, D_A) on the checkpoint branch, whose own certificates decide the strip".
  Layout B v-strip on reference: 2.02e-22 vs target 2.14e-22, no margin; deduced cause x-truncation at M=124.
- Solver 9d0b8ae8: D* references may need a rerun (~28 h on two cores).
- NRAY: recheck N_Ray 40 and 41 on each production grid.

## DECISIONS
- 11-20: print both seeds; seed 2 on D* "its table covers D_A". Later 11-27: no printed tables; rule.
- 11-27: three cases certified: (1,D_A), (1,D*), (2,D*).
- 12-04: targets proved, not sampled. Marker [[pending:computational-appc-targets]] open until rigorous.
- 12-04 cores shared; 12-05 production then cover, s1C_r keeps its share.
- 12-12 weights functions of (u,v).

## Findings (written 2026-12-12 ~23:55 UTC)
- p enters the rule only at z = floor(10^p C + 1/2) (P-APPC2 eq:appc-rule-z, line 801): p can be chosen after a
  production; pilots' p-sizing role is replaceable. Pilots see only u near -10 (PROD-PREP caveat).
- Certificates eq:appc-certificate depend on g-hat and mu only -> S5 can run before the re-pin.
- Data checks eta0 <= eta0#, delta_w <= eps#: WPH s8 items 4-5 assign to WP-I; no tool. eta0, delta_w computed
  from derivatives of G# - g-hat on N (def:tl5-hf4-constants). On N0 g-hat - seed = (v-1/2)^4 * poly (lem:appc-approximant).
- Remote checkpoint branch at cbc0bcb = clone HEAD (git ls-remote, 23:4x UTC): clone's 3.87 GiB loose objects pushed.
- s1C_r ckpt 2.09 GB on disk; DONE write ~4 GB elem/coef (PROD-PREP) vs 4.5 GB free.
- p1A chunks.log: L00 c00049 done 23:32:57; ~700 CPU-s per 32-cell chunk; gphi el_2_1 in progress.
- s1C_r: col 22/30 at ckpt 21:45 UTC; 8 cols x ~20,400 s -> ends ~19:00-21:00 UTC 12-14 (estimated).
- (2,D_A): App C keeps parameters (M=168, p=55) and target sentence; no marker; covered by (2,D*) by restriction.
- D^kappa(D_A) subset D^kappa(D*) at equal tilts 1/100 (def:tl5-wg-domains, tau1 <= -2 implies tau1 <= -11/10).
- Markers: 17 occurrences, 6 kinds; 11 in the text above Placement (line 1354).
- Literature: Johansson 2017, Berz-Makino 1998, Day-Lessard-Mischaikow 2007, Rump 2010 checked by web search
  (OpenAlex/Crossref refused by proxy); others unchecked.
- Report written: /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/SCOPE-W.md, md5 7e0dd534913bfe7fc6c2945d2fa93711, 23:53 UTC
