# R-S-DN notes (independent reader of S-DN's double-null parking document)
Brief: S/brief_rsdn.txt. Deliver S/reader/reviews/R-S-DN.md and S/rsdn/DOUBLE-NULL.fixed.md.
Started 2026-12-13 04:42 UTC (date -u).

## Progress
- [ ] md5 checks of inputs
- [x] input md5s all match brief (87 102eaeba, doc 49d366f9 = S/sdn copy, S-DN.md b4d9085a, P-CONT 606cabd5,
      notes/parked/dn MD5SUMS all OK; npz 078cdcab seed1, 793bdecf seed2). notes/parked/dn already tracked in git.
- Work dir S/rsdn/work: copies of dn code (HERE patched to S/rsdn/work, lib path to ./lib), npz in ./g0, stored jsons.
  Run with python3 -I -B (no pycache). Rerun 1A g0 24 17 13 started ~04:51 UTC in background -> runs/r_1A_g0.json.
- solve.py on stored jsons reproduces every figure of the doc's §2.4 table (−16.75/−15.56/−11.47 etc.).

## Findings so far (draft grades)
- m: §2.4 "every evaluated constant is a value inside the set ... true constants at least as unfavourable" is false for
  L2, Lambda0', Lambda2: dnconst sums |entries| of a bilinear / matrix-valued map, an UPPER bound of the norm at the
  point (factor <= ~2.8 for 4x4 bilinear). Only L2 matters (eta1 ~ L2 eta0): <= ~0.45 decade. No conclusion changes.
- exp cap at 700 in dnconst: reported figures come from solve.py (log space, no cap); cap could only affect dnconst's
  choice of best lam, and capped lam are at the e^-80 floor, far below the int-mode best (e^-16..e^-34): no effect.
- D6/collar: def:appc-pou (C:89-100): Phi defined on R, sum chi=sum psi=1 everywhere; below v=2-3/80 only psi1, for
  xi<c1-d only chi1; so below v=1/2 and left of u=-10 R = R_s + (v-1/2)^4 G^R_11 (polynomial, certified only on box).
  Existence of rho follows from P-CONT Step 1 (O open, contains compact D and N+) by compactness; value is new.
  Doc's open question "whether chi_i psi_j defined below v=1/2" is answerable: yes. For rho <= 3/100 upper collars in D.
- region "less 3 eta0^in": exact loss is max(3eta0^in, eta0^out - 0.05) (D_A) / -0.059 (D*). n.
- time-dependent Gronwall: proof needs psi := int L phi, not "unchanged". n.
- small/medium seed grids differ at lam=1 by factor 17 (rho 0.05 vs 1e-3 through L on tube), agree only at best lam. n/m.
- RERUN DONE 04:50:52-04:52:57 UTC: runs/r_1A_g0.json BYTE-IDENTICAL to stored (md5 94a5d4e0); wall 125 s, CPU ~15 s
  (times: child user 13.1 s sys 2.1 s). So "about 130 CPU-s" in A3 is wall time, not CPU (n).
- m: committed notes/parked/dn/dnconst.py and sprof.py hard-code HERE = this session's scratchpad and read HERE/sdn/lib,
  HERE/g0/*.npz: a fresh instance must patch lines 12-13 (HERE, '/lib') and put the npz in HERE/g0. Recipe I used works.
## 04:57 UTC (after a context compaction)
- Further findings: A8 wrong (running pass is S/wpdp/wpd.py 15288c29 + S/wpdp/gf/ gffix 1e5294a6, gphi_gf f8d9d1b1;
  1477e3e6 = S/wpdp/wpd.py.v1, pre-GF); A3/A4 now tracked at notes/parked/dn/ (2268b2ab); sizes wpdn0 6.8M, wpdn1 53M
  (doc 208 KB, 41 MB); checkpoint head cbc0bcb6 OK by ls-remote; A5 should add case.txt (cbc0bcb, sha256 51bac7e8);
  pause_keep lists s1A.cfg; STATUS md5 now ccda1537; 87:12091-12093 -> 12092-12093; hfaleph4 clause ~12006-12007.
- Corollary checked true; monotonicity in eps true; robustness: shortfall robust. Tentative verdict CONFIRMED WITH FIXED COPY.
- Next: remaining line refs by program, then write review + fixed copy, hand back.
## 05:1x UTC
- NEW HEAD 6eaba9e9 (05:02): PRESERVE moved pipeline code into pipeline/ (1,727 files; md5sum -c MD5SUMS passes).
  pipeline/wpd/ has wpd.py 15288c29, wpd.py.v1 1477e3e6, gf/, run/, code/ (prodbg 0cb8e30e, phic, elements, elemfile,
  eng/); prod-cfg/ s1A.cfg 19fcb095; prov/ (prov_p1A); wph/. Still scratch: wpprov2, sdata, rsdata, wpdn0, wpdn1
  (pipeline/README "To stage after hand-back"). => A6, A7, A8, A10 (part) now in repo; m finding (not S-DN's error).
- m: addq on main line's store changes the store digest H is bound to (WP-PROV 8.4: rundigest covers config.json and
  sidecars) -> run the double-null module on a copy.
- m: corollary wording should state rho's collar property and eps_*'s property as hypotheses.
- m: "upper bound on the gain" (2.5) unsupported: length weights change L too; seed's int-L prediction max over v is
  3.11 (v=1/2) for D_A = measured 3.1, D* 4.92 vs 5.4 (computed here, closed form).
- n: P-APPC2 has "double-null" at C:125, C:137 (ghat's own form); eq:tl5-dn-eta is 87:3336-3338; thm:tl5-hf stmt
  4747-4751; L2/Lambda0p/Lambda2 sums of |entries| (dnconst 311, 313, 315): factor <= 4 on L2 (<= 0.6 decade).
- Writing review + fixed copy now.
## 05:15 UTC: DONE
- Coordinator: P-CONT replaced by R-P-CONT's fixed copy c59b09d2 (4685ca64); thm:tl5-beyond unchanged word for word;
  Step 1 now 115-135, rem dn sentence 353-354, ch90 sentence 510, sec5 item 6 line 736, site 2.15 rewrites 87:2010-2013,
  sec 6 per-case merging, rate markers. Added m9; fixed copy citations updated.
- Review S/reader/reviews/R-S-DN.md md5 51850f79; fixed copy S/rsdn/DOUBLE-NULL.fixed.md md5 88386276.
- Verdict CONFIRMED WITH THE FIXED COPY, 0 M, 9 m, 13 n. Hand-back sent.
