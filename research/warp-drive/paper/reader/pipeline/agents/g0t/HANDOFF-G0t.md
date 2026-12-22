# Handoff for G0t (written by the G0t evaluator mid-run, 19:55; G0r's handoff form)

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Everything is in SP/g0t.
Report to SP/reader/reports/G0t.md, copy in SP/g0t/, in G0s.md's form. Rules: nice 19, at most two jobs (the coordinator,
19:52: B-SOLV post-processes on up to two cores; PIDs 11454 and 22140 are gone), no background command past ~100 min,
kill only by exact PID, no repository edits, nothing under method/, drive/, extracted/, recovered/.

## Built and checked
- `patchT.py` builds `levelT_mid.py` (faceopt records the chosen (t1, t2) per face, FACE_LAST) from g0p/levelL_mid.py
  and `levelT_tail.py` from g0s/levelS_tail.py. `levelT.py` = g0l/levelZ_head.py + levelT_mid.py + levelT_tail.py,
  checked with ast, put in place with mv. `ceq.py` copied.
- Switches: `G0T_FACE` (switch 1: K_rec^r(q) for k_sharp K_rec(q) in l_D, l_J of every C_1(W); weights u_1 and the
  face-weight searches keep the old brackets), `G0T_SPLIT` (switch 2: upsilon per point; L6 grid [1/7, 7], 49 values;
  L4 [7^-3, 7^3], 145 values), `G0T_UFIX`, `G0T_UMODE` (min / cap at L4), and hypothetical `G0T_U1R` (u_1 re-formed),
  `G0T_CP0S` (C_P^0 scaled), `G0T_UWIDE` (upsilon in [7^-3, 7^3] at L6); G0s's `G0S_C1K` (C_1^u term), `G0S_KS`
  (the k-factors at p), `G0S_C1E` (one-word C_1), `G0S_DG=t1,t2,x` (dg18 diagnostics: operative point, kinds via
  e2/e3 tags, profile over upsilon, fdiag face points).
- Runner `runT.sh SEED N U* VARIANT [MU [DG]]` (an optional MU list replaces the grid); scheduler `schedT.sh QUEUE`.
  Main runs use G0s's OMG grid plus 0.85, 0.9, 0.95; chk and face use G0s's grid.
- **Check (computed): chk (FACE=0, UFIX=1, optimum mu) reproduces G0s exactly in all 8 cases** (L6 -28.463 / -26.453
  / -37.143 / -32.942; L4 -21.652 / -20.597 / -28.486 / -25.662).

## Results so far (computed)
- Main `_t`: L6 -28.319 / -26.309 / -37.056 / -32.824 (+0.145 / +0.144 / +0.086 / +0.119); L4 -21.486 / -20.447 /
  -28.378 / -25.543 (+0.166 / +0.150 / +0.108 / +0.120). L4 s1 D_A moved to mu 3e-6 (s_* binds, closing 0.04).
- dg `_tdg` (all 8 complete, dg18 present). L6 operative points: upsilon at the bound 1/7 in D_A (0.296, 0.182 in D*);
  K^u/kK 0.697; entry/its upsilon=1 form 0.749 / 0.752 / 0.850 / 0.809.
- Face (c1T.py): one-word C_1 falls 0.016 / 0.017 / 0.010 / 0.017 at the L6 optimum x; families 0.02-0.09.
- u_1 re-formed (smoke, L6 s1 D_A, mu 1e-5): +0.166 (vs +0.145).
- The container restarted ~19:48: queue DB lost its face/split part; resumed as jobsBC.txt (face, split on 3-mu grids,
  then cap L4 on the full grid). Then jobsE1.txt (u1r, prices c1k c1e cp0 ks at L6) and jobsE2.txt (c1kc1e, wide at
  L6; c1k c1e cp0 ks c1kc1e at L4), each a separate background command.

## Printers
`ruleT.py TAG [N|-] [REFTAG [REFDIR]]`, `sumT.py`, `dgT.py [N] [TAG]`, `c1T.py [TAG]`, `item5T.py TAG`, `mkD.py`.

## Report parts
`G0t_head.md` (@IMPL@ to be replaced by `G0t_impl.md`), then body, prices, item 6, caveats, files.

## Progress at 21:00 (computed)
- Done: jobsBC (face alone L6 +0.020/+0.020/+0.016/+0.027, L4 +0.028/+0.032/+0.022/+0.027; split alone L6 +0.115/
  +0.115/+0.066/+0.078, L4 +0.124/+0.110/+0.084/+0.079; cap L4 worse in every case, so `min` is the L4 figure) and
  jobsE1 (u1r +0.001-0.024 more; L6 prices: C_1^u/2 +0.271/+0.262/+0.289/+0.288, k/2 +0.271/+0.262/+0.294/+0.296,
  C_1/2 +0.006/+0.009/+0.003/+0.004, C_P0/2 0.000).
- Running: jobsE2 (schedE2.out; started 20:57): c1kc1e and wide at L6; c1k c1e cp0 ks c1kc1e at L4.
- Report parts written: G0t_head.md, G0t_impl.md, G0t_body.md (sections 0-3), G0t_item6.md (section 5), G0t_tail.md
  (6, 7). Still to write: G0t_prices.md (section 4) from `prT.py TAG N`, then assemble: head (@IMPL@ <- impl) + body +
  prices + item6 + tail, to SP/reader/reports/G0t.md and a copy here.

## Final (22:15)
- All queues done (BC, E1, E2, F, G, H). The report is assembled: SP/reader/reports/G0t.md, copy SP/g0t/G0t.md.
- L4 one-word-C_1 prices were rerun after G0S_C1E was made to act at level 4 (first runs kept as *.noC1E.json).
