"""R-SLAB-G: the review's file table (path under S/rslabg/, md5, what) for the files the review relies on."""
import hashlib, os, json, sys
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/'
L = [
 ('code_fix/integrals.py', 'integrals.py with the fixes of M2 (276–277, 502, 504) and m7 (`Lines`)'),
 ('code_fix/integrals_pre_lines.py', 'the same with the M2 fixes only'),
 ('code_fix/test_round.py', 'M2: the three sites against exact rationals, 200,000 inputs each'),
 ('code_fix/test_round.log', 'its log'),
 ('code_fix/selftest_sm.py', 'M2: the S_M selftest (t_SM_options) on the fixed code'),
 ('code_fix/selftest_sm.log', 'its log: 3 PASS'),
 ('code_fix/selftest_snorm.py', 'm7: t_Snorm and the one-ulp-column regression check, on a given code directory'),
 ('code_fix/selftest_snorm.log', 'on the fixed code: 18 PASS'),
 ('code_fix/selftest_snorm_orig.log', 'the regression check on SLAB-G\'s integrals.py: fails as it should'),
 ('code_fix/vr3d_fix_s1A.log', 'm7: the S-norm depth study at (1, D_A), K = 800, on the fixed code'),
 ('code/selftest_rslabg.log', '§5: selftest.py re-run whole, 51 PASS'),
 ('code/val_s1A_K50.log', '§6: validate.py at (1, D_A), K = 50'),
 ('code/validate_r2.py', '§7: validate_r.py with MODES and SLABS (equal-mass slabs)'),
 ('code/validate_r3.py', '§7: the same with ONLY (S-norms, 𝔯_w alone) and DEPTHS'),
 ('code/vr3d_s1_-2.0.log', 'm7: the depth study on SLAB-G\'s code (bound rising with depth)'),
 ('code/lines_dbg_s1A.log', 'm7: the overlapping rows at depth 1'),
 ('code/snorm_strip_s1A.log', '§6: the strip [−2.0228, −2] added to the evaluator\'s S-norm'),
 ('calc/lines_dbg.py', 'm7 diagnostic'),
 ('calc/snorm_strip.py', '§6 strip diagnostic'),
 ('calc/pinfinal.py', 'M1: the moves of the needs of f and ϱ'),
 ('calc/cmprec.py', 'dump json against the XSC record'),
 ('calc/v6_table.py', '§6 table'),
 ('calc/valr_table.py', '§7 tables'),
 ('ev/chainE_r1.sh', 'the dump chain (SLAB-G\'s chainE.sh, per-job timeout raised)'),
 ('ev/levelV_s1_4_-2.0_vq_dDK_SG2.json', '(1, D_A) dump run\'s record: equals XSC on every key'),
 ('ev/levelV_s1_4_-1.1_vq_dDK_SG2.json', '(1, D*) dump run\'s record: equals XSC on every key'),
]
extra = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
print('| file (under S/rslabg/) | md5 | what |'); print('|---|---|---|')
for p, w in L + [tuple(x) for x in extra]:
    fp = R + p
    m = hashlib.md5(open(fp, 'rb').read()).hexdigest()[:8] if os.path.exists(fp) else 'MISSING'
    print('| %s | %s | %s |' % (p, m, w))
