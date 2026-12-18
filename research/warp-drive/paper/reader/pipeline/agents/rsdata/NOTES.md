# R-S-DATA notes (resume file)
Started 2026-12-13 01:18 UTC. Brief: S/brief_rsdata.txt. Deliver S/reader/reviews/R-S-DATA.md.
md5 checks: S-DATA.md 981e1cf5... OK (422 lines); LEMMAS.md 14992fde... OK (339 lines).
Repo HEAD 2d5557d5; ch87 12093 lines md5 102eaeba528380ac7603eeddbef2c08b; P-APPC2 1605 lines md5 a0e95774...;
neither changed since b88429d4.
## Progress (updated 2026-12-13 01:33 UTC, after a context compaction)
- [x] read S-DATA.md, LEMMAS.md, NOTES.md, seedgrowth.py
- [x] ch87 ranges: 2108-3262, 3640-3776, 4140-4240, 4414-4640, 4805-4818, 4919-4950, 4984-5012, 10282-10320
- [x] P-APPC2 1-148, 1196-1320
- [x] order-2 contact decision (below)
- [x] D1-D9 checks mostly done (below); still: lem:tl5-hfxi-residual (d) at 87:10176ff
- [ ] mu weight lines 4629, 4993-4994, 5000, 5439, 6934, 4931 grep-confirm
- [ ] WPH, R-WPH, WP-PROV, R-WP-PROV, B-SOLV, SCOPE-W, R-SCOPE-W
- [ ] APPC-PEND, R-APPCPEND, P-APPC2 Placement 3a
- [ ] nine obligations, costs, tier 1 vs 2
- [ ] fixed copies, review, handback
## Order-2 contact
S-DATA right: paper proves order 2 only (xt-order (c) m=3; cor:tl5-xt-data). R-SCOPE-W M3 "order 3" unproved.
Mechanism refined: dv^3 Upsilon(g') on N0 = only E_uA and trace gamma^AB E_AB, E = dv^4(g'-ghat);
E_uv (W) cancels; E_vv,E_vA vanish; trace-free part (P,Q) does not enter. Same combination drives
S3 = L_T^2(2Ric)|N0: S3_vv = -gamma^AB D_AB, S3_vA = g^uv D_uA, D = dv^4(ghat - g_s).
Development: dv^4 R' = dv^4 R_s and dv^4 b' = 0 on N0+ (dv^3 of xt-rho (a); delta dv^4 b = 0 by xt-seed-jets (b) proof).
So J4 != 0 iff G^R(.,1/2,.) or G^s(.,1/2,.) nonzero on N0 cap D. Exact solution: both 0. Rounded rule: generically not.
D1 "only if G carries development's 4th derivs exactly" overbroad -> m (fix: only G^R, G^s at v=1/2 matter).
S3_vv = -144 Sum chi psi G^R / R_s at v=1/2 (my derivation; double-check: gamma^AB D_AB = 6*24*Sum../R).
## Findings (draft)
M1 LEMMAS D3(c) l.130,158-162: Phi4(S) = dv(L_T^3 h)(S) = dv^4 h(S) + 3c du dv^3 h(S); du dv^3 h(S) = du Pi(S)
   = -Omega^2 S3(S) != 0. Fix: Phi4(S) = M(E4) - 3c(-10) Omega_s^2(S) S3(S). Same in (3.5), report 3.1.
M2 D6 l.231-241 (+report 1.4, (6.1)): eps0, xi1 are khat-norm; delta_w needs k-norm. lem:tl5-hf-khat: factor c^-1~2.02
   on eps0 term; xi' term invariant. Fix eta_H := 2 c(-10)^-1 eps0 + sqrt2 e^-2W Omega xi1 (or eps0 in k norm).
M3 D7 l.255-274: k=1 eqn quadratic in Xi1 (Q(h) has (du h)(du h)); (7.2) circular. Fix: bootstrap/continuity.
   Also |beta| <= |H|/(|g^uv|-|H|) mixes chart comps and norms (m).
m  D5 l.225 + report 1.4: "needs no derivative of h of order 5" false: e_i[Psi_I], |I|=4, needs tangential 5th
   derivs; grad Psi_TTTT needs dx Phi4 -> dx^3 S3 = Ric order 5 on N0; outside tier-1 K=4. Weight mu^4: no bound changes.
m  D1 l.64-67 + report 1.2 only-if overstatement.
n  ∆̸ notation; [K,T]=O((v-1/2)^4) only because T contains bhat; (F1) Killing for seed only.
Checks passed: D1 (1.1), J4 eqn; D2 (2.1); F3 Christoffels; a=3e^2W/R; D3(a), D3' F factors; C_TT=C_TTT=0;
L_T^2 N(h), L_T^3 N(h) vanish on N0; T0 (3.2); D3(c) transport eqn (not init); C convention 87:3715; D4 words;
N0 cap D^kappa=[-10,u*]; s=0 on N0 level 4; frame (0.1); D bound <=4|omega||A|^2; (3.3); M(E4)=dv^4h(S); D5 mult 4;
D9 4.996*3*e^0.33 = 20.848; xi1 ~ 6.9 eps1; int dmu dv ~ 1e5.
mu weights: eta0 unweighted (lem:tl5-hf-linfty, def:tl5-hf-constants) -- agrees with S-DATA.
def:tl5-hf4-constants (87:4984-5012): "eta0 and these fluxes are computed from derivatives of G#-ghat on N of order
at most 4, and of order 5 in the terms b, which vanish where H does." -> paper itself already says order 5 for b.
## Update 2026-12-13 ~01:55 UTC
- [x] symbol_check.py run (exact sympy + mpmath FLOAT; out in symbol_check.out; VmHWM 77 MB): S3 = 2 dv^2 Ric(ghat)|N0 has only
  vv = -gamma^AB D_AB, vA = g^uv D_uA (and uv = g^uv D_uu = 0 for ghat); W part and trace-free part drop. Seeds reproduced.
- B-SOLV 120-130: order-4 jets of R, W, s vanish in the hierarchy (~1e-31 unquantized); worst 5e-28 is m, which does not
  drive Pi/J4. So D1/report 1.2 cite the wrong component. Order 3 achievable exactly by constraining G^R, G^s = 0 at v=1/2.
- Tier 1: sound logically (sup over closed U_ij >= edge; lem:tl5-hfxi-residual (a) with mu=1, k0=4 already converts order 4;
  (d) not needed -> report/D11 item 7 "(d) at order 4" is a mislabel, m). Not adequate for eta0: KKTT (d_x^2 S3, order 4)
  enters eta0 unweighted, certificates guarantee only mu^2 B_4 <= f_ij -> B_4 <= 10^-10.6 (1,D_A), ~10 decades too big.
  Fix: on N0 evaluate S3, S4 and angular derivatives exactly from rule integers (lem:appc-approximant (c)); no p1A wait.
  On N1 tier 1 matches delta_w's weights; adequate there (estimated).
- D5 needs d_x^3 S3 (Ric order 5) for grad Psi4 in J4; B3 J-list misses it (M, small consequence).
- Thresholds: eta0^# = min(s1/2,(r/2)/(R0+r_M0), s1/(4 s_eta0)); binding (r/2)/(R0+r_M0) (WP-PROV 557, R-WPH 98-99).
  WPH 2.6: R0, r_M0 from WP-G, s_eta0 from WP-F (state F); R-WP-PROV 323: r_M0, s_eta0 no producer, R0 on FLOAT inputs.
  S-DATA says "WP-I's R0, r_M0, L_eta" -> misattribution (m).
- B6 ((9.1) vs kappa_m=1/100) does not wait for K3 (m).
- D9/report: N+ in O-hat needs u+ in (u*, min(u0,-1)) since ghat defined for u<-1 (xi<0) (m).
- Markers: precedent [[pending:lem-...]] (APPC-PEND 1.1-1.3) -> use [[pending:lem-appc-data]], not "proof-" kind (n).
  Placement 3a: next sentence "In the second case..." dangles after S-DATA's rewording (n); cite thm:tl5-hfaleph4 at level 4 (n).
- 87:4931 is blank; lem:tl5-hf4-mixed heading 4932, eta0 hypothesis 4934-4935 (n).
- repo copies notes/reports/S-DATA*.md identical modulo whitespace (checked).
- Omega^2 = e^{2W} confirmed (87:2852 g_N(e3,e4) = -2e^{2W}); report 3.4's "assumption the reader checks" holds.
- Next: write LEMMAS.fixed.md, S-DATA.fixed.md (marked [R-S-DATA]), review, md5, handback.

## 02:05 UTC (date -u 01:59:56 before this block)
- LEMMAS.fixed.md finished (§11 items 7 fixed, 9-12 added, D3(a) quasilinear wording). 35 [R-S-DATA] marks, 488 lines.
- S-DATA.fixed.md edited by rsdata/edit_report{1,2,3}.py (all asserts passed). 65 marks, 527 lines.
- Repo HEAD now b321fff6 (others committed); ch87 and P-APPC2 md5 unchanged.
- Placement 3a text is C:1479-1483. WPH repo copy notes/reports/WPH.md producers l.336-341; R-WP-PROV l.323.
- Next: write S/reader/reviews/R-S-DATA.md, md5 the three, hand back.

## DONE 02:07 UTC (date -u 02:06:51)
- Review written: S/reader/reviews/R-S-DATA.md, 450 lines, md5 2a28421735e2a9f54043bbcecf891073.
- S/rsdata/S-DATA.fixed.md 527 lines md5 97e6f1e5939d3e39c4f7741d12e064cb (65 marks).
- S/rsdata/LEMMAS.fixed.md 488 lines md5 a1316e57998692623775c7dc1093b86e (35 marks).
- Verdicts: both CONFIRMED WITH THE FIXED COPY. 6 M, 6 m, 7 n. Hand-back sent next.
