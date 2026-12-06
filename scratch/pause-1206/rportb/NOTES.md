# R-PORT-B notes
- start 2026-12-06. Repo PORT-B.md (b02ac09a, 497 lines) is rewrap of S/reader/reports/PORT-B.md (29dc0210, 453 lines)?

== resumed after context compaction (2026-12-06) ==
Draft findings so far (to go in review):
 M1 Lambda2 "Proved" labels (PORT-B.md 106-109, 158-167): Sigma^Pi, s_Pi, C1^Pi, C1^G, k_rec, entry use FLOAT stub providers
    (xpsi=0.12, s1, xpsiq, alphaA, varpi) -> relabel "letter-free parts proved; FLOAT through stubs".
 m  SH_KEEP conditions incomplete (265-266): add SH_ROT=1, SD_K1=1, SK_THC=0, LON on, SH_JNT not w/o SH_ROT.
 m  L0 called evaluator-text difference/"upper form" (270-272, 342-346, 488-489): it is an admissible form choice, errs neither side.
 m/n L2 "wrong port" too strong (124-127,156); _scan scans s_u for L2 with old kdir.
 m  kappa0 steps proved from defs; appendix should record derivation; node comparison can't test step 2.
 n  aleph neg-control labels (205): c^(o) vs c^(delta); 8000/16000 counts.
 n  Sigma^Pi upsilon-family covered by affinity, unstated.
 n  kdirL docstring item (4) empty.
 sign-flip (b): confirmed. C1 ratio = sqrt((c+k')^2/(2(c^2+k'^2))) conditional on stubs.
supbb.py read: cover = FC.grid_boxes filtered by dom.flags 'may' (cells that may meet D^kappa); lower bounds only at points 'sure' in D^kappa.
- 07:3x copied portb *.py/json/npz + o2 into S/rportb/code (read-only originals untouched); symlinks rportb/g0, rportb/g0c -> S/g0, S/g0c.
- chk_cover.py (work/): all 8 table/domain pairs: up finite, no NaN, lo<=up, 0 of ~19k random 'sure' D^kappa points uncovered.
  D* (S) cover ~ whole chart (vol 7.89-8.00 of 8); D_A t in [-1,-0.0234]. cells_sure_inside 76-86%: tables cover D^kappa + boundary overhang.
- item 6: s1 o2 = 4 levels, 2240 cells (2432 computed), done False (budget 2600 hit: 2432+512>2600), hot 1744; level-0 U=inf for all 7 names
  (failed cell enclosures, <=64, refined away at level 1). s2 o2 (qO2b.log, --hot 64 = default) same shape: 4 levels, 2288 cells, done False,
  no inf at level 0; A2 accepted it ("stopped on the cell budget, so the gaps are cell size"; PROVED enclosures). s1 gaps wider: Rcal U/L-1 16.0 vs 4.8,
  rsharp 13.0 vs 4.2, C1 8.5 vs 2.8. s1 o2 table IS used by portrun 1A and 1S (tab sup_s1_S_o2.npz) -> coarse but sound.
  Table.upper returns +inf where no table cell meets the query: sound. lf3:146 NaN is lower side (sqrt(A*L) of lower ends); final npz no NaN.
- 07:32 selftests rerun (st/selftests.log): kdirL, cs3, pi2kap (pi2+kap0), aleph (N=4000, 5 cases) all exit 0, identical numbers to report.
  kdirL report "Selftest" lists 400-point check + 2 point neg controls: those are in run(), not selftest() (n). cs3 docstring (3) stale (n).
  aleph: neg_kinds first control is c^(o) keeping c^(beta) (k=3,4: 8000 of 8000), second beta1beta1 (k=1..4: 16000 of 16000); report row says c^(delta), 8000 of 16000 (n).
  aleph (7) monotonicity tests the counts in the letters, not K^aleph (report line 199 says K^aleph) (n).
- item-4 nodes: "point" = pipeline's own thin enclosure (E.node_terms), not the evaluator's float; "text float" = progx.way3 with evaluator float
  fields (Kmax2, KPAR, c, KG) but u0, Ddg, k0, dK2, DT taken from the point enclosures. Report should say so (m: brief asked evaluator float).
- Sigma^Pi upsilon family: at A2's choice ups = u0(p) (equaliser), k_Gam^u = sqrt7 K_rec^r and a_A^u = K_rec^r a_A(Gamma) exactly,
  so the ups-family brackets = Gamma's (entry_pi2 docstring). Covered exactly, not "by affinity" (correct my earlier note). n: unstated.
- kappa0 3-step proof written (div T: 5-term trace C-S; frak d: C-S rows/cols (general A,B gives = 4|omega|); |omega(V)| = |(D_V T)^perp|/|T|).
- 07:4x rerun job (rerun/): kdirL 1A, 2S, pi2kap 1A, portrun 1A.
- 07:4x reruns kdirL 1A, 2S and pi2kap 1A reproduce PORT-B's JSONs exactly (0 differing fields besides time). portrun 1A running.
- item-1 "What it moves" table: ratio cols = EntryPi cover (portrun log 'cover Lambda2'), sup col = order-1 tables (kdirL JSON) -> n.
- frak d = 4 max|omega| EXACTLY over (not nec. symmetric) unit 2-tensors: A_{i0}=omega-hat_i, B_00=1. So step 2 is an equality.
- Observation: evaluator applies SD_RRF = max|dg^1|/|dg| to C_(1,rho) everywhere under SD_DIR=1 (levelM 293,1376,1689), no Sigma^Pi condition.
- fixed copy started: S/rportb/PORT-B.fixed.md from repo copy b02ac09a.
- sign-flip proof: for any |beta| <= a := |T|^-2 k~ and t in (0,1): v'Fv <= (A0 + a/t)x^2 + (a(1+t) + b')y^2, and
  a(1+t)+b' = t*a(1+1/t) + (1-t)*b'/(1-t) <= max(A0 + a/t, B0 + b/(1-t)) (a <= A0 since k~ <= k_gam; b' = k_l^L <= k_l = b);
  min over t -> lambda <= k_dir; B0 <= k_dir. Sign-blind; covers the text's (1 - k'/c) too. Report's one-line reason is not a proof (n).

## 07:50 portrun 1A rerun done
- rerun/portrun_s1_A.json vs code/portrun_s1_A.json: only total_s and nodes/time_s differ. Reproduced.
- Review written: S/reader/reviews/R-PORT-B.md. Next: edit PORT-B.fixed.md, md5s, handback.

## 08:00 deliverables done
- Review: S/reader/reviews/R-PORT-B.md md5 2b038caceafef926d0c393817cac2a25 (417 lines)
- Fixed copy: S/rportb/PORT-B.fixed.md md5 c3095745d954145389f45367edf9657f (621 lines, 33 [R-PORT-B] marks)
- Verified before writing: seed-1 o2 levels 1024/1400/1816/2240, computed 2432, hot 1744, L0 U=inf all seven;
  seed 2 done False 2288 cells, gaps Rcal 4.84 rsharp 4.15 C1 2.76; seed 1 gaps 15.98 / 13.0 / 8.53.
- Verdict: CONFIRMED WITH THE FIXED COPY. Repo git status clean.
