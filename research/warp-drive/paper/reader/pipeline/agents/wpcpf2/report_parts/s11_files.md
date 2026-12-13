## 11. Files

Everything is under S/wpcpf2/ (22 MB). Nothing outside it was written, apart from this report. Read only: S/cpfmod_p1A
(the frozen module and its code.md5, compared file by file), S/wpdp/wpd.py and S/rwpl4/code_fix/wpdp/wpd.py (run on
copies only), S/wpdp/runs/p1A/levels/L00.npz (copied to res/p1A_L00.npz), the tB2 case under S/wpd (np.load only;
nothing there changed since 2026-12-11), and the reviews named in the text.

**The module** (code/, and the frozen copy cpfmod2_p1A/code/, byte-identical):

| file | md5 | what it is |
|---|---|---|
| cpfmod2.py | fb70b41cc9df79489f84a386790cdbc2 | the F module (§5) |
| cpfq.py | fa8bf462b6c6d4310d7a1d4876071366 | the fast route: reflections, lanes, batched contractions (§2) |
| cpfsplit.py | f6bb0f21fe10b9895be3e0060f365310 | the split: edges, counts, sub_boxes, split_max, cover (§4) |
| cpfcheck2.py | 0342c86dd3f6612d8043227c2ab2f365 | the check of a cpf2 store (§5, §6) |
| cpfself2.py | ce4889dc2169748d4241d735b49d9f79 | the selftest, 21 tests (§6.1); not pinned |
| pinf2.py | a53eb5d31dbed39693fb4f60dfa3de4f | writes cpfmod2's PIN |
| ../vm.py | fb6bcf6e8931f6a10e40ff4d51bf8527 | the same runner as S/cpfmod_p1A/vm.py |
| cpfmod2_p1A/code.md5 | 000857d89f47b693f469e7f0dee5962c | the record of the frozen copy (74 files) |

**Scripts** (scripts/): symtest.py fe5709dc, prof_m3.py 55f8e95b, prodtime.py 8bbc26bd, splitmeas.py 8147b306,
axisprobe.py bfa693d7, axisplus.py 5da72652, meetprod.py 8d403d7b, meetstat.py 013cef60, cmpfrozen.py 42cab840,
floatcheck.py 6f29ed82, pbg.py 39918f82; pilot.sh 350fc6aa, pilots.sh 7756faa1, queue_meas.sh 1074318f, chain2.sh
de243ccc, chain3.sh 2240fde7, freeze.sh 56ea7478; ../job.sh e428d2d8. followup*.sh were stopped early and replaced by
chain2.sh; their only results are logs/s1x_untouched_v*.log and logs/float_s1_partial.log.

**Results** (res/, each with its log in logs/): prof_m3, symtest1, prod_m{0,2,3}_b{1,2}, self2 (and self2_run1, the run
before the x cut), split_m0, split_m0_t4, split_m0_v07, split_m0_v10, split_m0_s-0.{990,983,970,950,900},
split_m0_j2_{0.6658,0.8998}, split_m1, split_m3, axisprobe, axisplus, meetprod_m1, meetstat_s1x, float_s1x, float_s2,
cmp/*.json (14 comparisons), p1A_L00.npz, code_now.md5. Pilot run copies: runs/STORE_vV_cpf2 (10) and
runs/s1x_untouched_v{1,4}. Pilot fixtures: pilot/ (s1x with the m6 fix; the original level-1 plan in res/).

NOTES.md holds the running notes from which a fresh instance can resume.
