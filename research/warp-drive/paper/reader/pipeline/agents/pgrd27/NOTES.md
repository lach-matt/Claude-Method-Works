# P-GRD27 notes (writer of the twenty-seventh sharpening; chapter 87; Section 57.43)

HEAD e7165d65; chapter 87: 11,713 lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa.
Index chosen: aleph (labels tl5-hfaleph-*); occurs nowhere in chapter 87.

## Evaluator
- levelM.py = levelL_4adf4f75.py (SCOPE-L) + P10x (round 26 diagnostic) + switches P27_S4, P27_S2 (default off).
  md5 53d00325efce7d3bb77567ba9079dedd; generator mkM.py (asserted replacements).
- Lemma A = SCOPE-L's SL_SCH=2 SL_K1L2=1 (unchanged).
- runM.sh / chainM.sh: timeout, nice 19, single thread, autogroup/oom prefix; runs.done logs pid/rc/peak RSS.
- prM.py: printer against p26/ records (_LA at N = 4, _LU at N = 6).

## Run plan
1. chain 1 (21:22:17, pid 3176): s1 D_A: _LA (switch-off), _M4 (S4), _M2 (S4+S2), _MA (S4+S2+A), _LLA (A only).
2. s2 D_A; 3. D* s1/s2; 4. L6 with A (_LUA); 5. L6 switch-off (_LU s1 D_A).

## Notes for the report
- ell_z l0 under K1L2 is inconsistent with the old ALM, but diagnostic only (PON); recorded, not changed.
- DZ-FIX inputs NOT used (coordinator: measure with present inputs).

## Results so far (L4 s1 D_A, mu 1e-5; base round 26 _LA -20.1442; present inputs)
- _LA (switch-off) -20.1442, reproduces round 26 (5,136 leaves; only new diagnostic keys differ).
- _M4 (S4') -20.0845 (+0.0597): s_* binds, closing 0.010; KD max ratio -0.246; S_F 14.309 -> 14.166 (moved optimum x 0.14->0.2).
- _M2 (S4'+S2) -20.0453 (+0.0989): closing binds, s_* 0.027; KD max -0.394; S_F 14.116, S_M 14.009.
- _MA (all) -20.0439 (+0.1003): closing binds, s_* 0.044; k_rec leads 0.049 over C_P0; S_F 14.116, S_M 14.006.
- _LLA (A only) -20.1241 (+0.0201) = SCOPE-L's -20.1241; family ratios med -0.20/-0.22/-0.20 (log10).
- Model (SCOPE-L): +0.068 (S2+S4'), +0.079 with A. Measured +0.0989 / +0.1003.
- kinds medians n=4: B 1.01 R(o) 22.64 V 15.26 O(delta) 11.55 Z 1.69; D 1283; csm 1337; identity err 6.1e-13.

## Section
- sec2.md (307 lines) merged in tree/ and checked: lint 0, assemble --check 0, in-memory [] 0.
- tail_src.md -> wrap.py -> tail.md; item 3 and 4 to fill after the runs.
- chain 2 (s2 D_A: _M4 _M2 _MA _LLA) launched 22:07 waiting on chain 1; started 22:13.

## L4 s2 D_A (mu 3e-5; base -19.0710)
- _M4 -18.9196 (+0.1514) closing binds, s_* 0.017; KD max -0.258; S_F 13.316 -> 13.097.
- _M2 -18.7332 (+0.3378) closing binds, s_* 0.062; KD max -0.717; S_F 12.778, S_M 12.775; x 0.12 -> 0.3.
- _MA -18.7321 (+0.3389) closing binds, s_* 0.065; k_rec leads 0.175 over C_P0; rho -18.7205 (f stricter by 0.012).
- _LLA -19.0671 (+0.0039) = SCOPE-L's -19.0671. family ratios med -0.107/-0.116/-0.106.
- kinds n=4 medians: B 1.015 o 22.81 v 9.163 delta 17.37 z 2.589; D 1284; csm 1339.
- chain 3a (s1 D*: _MA, _LLA) launched 22:56 (pid 12660).

## L4 s1 D* (mu 1e-6; base -27.0235)
- _MA -27.0011 (+0.0224) = _LLA -27.0011 (+0.0224) = SCOPE-L's. s_* binds; closing 0.621 away with the count (0.205 with A alone).
  S_F 20.488 -> 19.962 (count) / 20.465 (A); k_rec leads 0.285 over C_1; k_rec 20.401 -> 20.379, C_1 20.104 -> 20.093.
  KD max -0.705, med -0.081. kinds: B 1.011 o 22.97 v 73.89 delta 12.27 z 1.79; D 1283 csm 1399. Peak 1,844 MB.
- chain 3b (s2 D*: _MA, _LLA) launched 23:32 (pid 15407).

## L4 s2 D* (mu 3e-6; base -23.9093)
- _MA -23.8999 (+0.0094) = _LLA -23.8999 = SCOPE-L's. s_* binds; closing 0.944 (count) / 0.353 (A alone); rho -23.897, f stricter by 0.003.
  optimum moved x 0.8 -> 0.45, th 0.8125 -> 0.875, split 0.95 -> 0.9. k_rec leads 0.338 over C_1. S_F 17.333 -> 16.627 (count) / 17.308.
  KD max -1.027 med -0.165. kinds: B 1.013 o 22.97 v 47.87 delta 15.35 z 2.235; D 1284; csm 1379.
- chain 4a (L6: _LU s1 D_A switch-off, _LUA s1 D_A, _LUA s2 D_A) launched 00:11 (pid 17974).

## L6 D_A (chain 4a, 00:11-00:40; base round 26 _LU)
- _LU s1 D_A switch-off -26.4984 = round 26; leafcmp: 4,151 leaves, only the new diagnostic keys (sla, sl) differ.
- _LUA s1 D_A -26.4744 (+0.0240); s2 D_A -24.3757 (+0.0060). SCOPE-L: model +0.024/+0.006; measured +0.0236/+0.0057 on its
  base without SK_ULO (-26.4755/-24.3807).
- s_* binds; closing 2.849/2.173 (r26 2.853/2.174). M^(2) 20.323->20.299, 17.752->17.746, leads by 0.114/0.236 over C_P0
  (r26 0.138/0.242). C1 20.065->20.048, 17.484->17.481. S_F 17.126->17.106, 15.696->15.690. Optimum unchanged.
- rho -24.8138/-23.4721. fam med: B -0.202/-0.106; W7 -0.219/-0.114; W49 -0.226/-0.117; W343 -0.229/-0.118; max 1.
- chain 4b (L6 D*: _LUA s1, s2) launched 00:40 (pid 20502); waiter b7xwwihsq.
- Correction: exact L6 D_A gains (from unrounded figures) +0.0239 / +0.0061 (-26.474433 / -24.375688).

## L6 D* (chain 4b, 00:40-01:05; base round 26 _LU)
- _LUA s1 D* -35.6306 (+0.0392), s2 D* -30.9344 (+0.0162) = SCOPE-L's measured -35.6306 / -30.9344 (U adds nothing at D*).
- s_* binds; closing 5.253/4.517 (r26 5.259/4.518). M^(2) 27.501->27.462, 23.571->23.555; leads C1 by 0.286/0.351
  (r26 0.308/0.359). C1 27.193->27.176, 23.212->23.204; C_P0 unchanged. S_F 23.361->23.329, 19.421->19.405. Optimum unchanged.
- fam med: B -0.478/-0.331; W7 -0.538/-0.364; W49 -0.565/-0.378; W343 -0.578/-0.385; max 1. Peak 1,843-1,844 MB.
- All runs done 01:05; no job of mine running.

## Final (01:2x)
- item3/item4 filled (L6, next, switch-off); build.py: P-GRD27.md 687 lines md5 c5a14de2f6426e55b40033115a933071;
  Placement 309, Comparison 382, Crosswalk 671; section lines 1-307 = sec2.md (ee081114).
- tree2 (fresh git archive of e7165d65, merged): lint 62 files 5,511 labels 0 hits; assemble --check 0 problems; in-memory [] 0;
  merged chapter 12,022 lines md5 60f400d7; section max 120 raw and resolved; pointer 117/100; paper max 121; no forbidden starts.
- Copied once to proofs/P-GRD27.md (md5 c5a14de2...). Nothing committed.
