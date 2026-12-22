"""W-DEC: assemble the report from the section drafts and append the file list with md5s."""
import os, hashlib
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(H)
OUT = os.path.join(S, 'reader', 'reports', 'W-DEC.md')
parts = ['draft_s0.md', 'draft_s1.md', 'draft_s23.md', 'draft_s3.md', 'draft_s4.md', 'draft_s5a.md', 'draft_s5b.md',
         'draft_s6.md', 'draft_s7.md']
FILES = [
 ('wdproved.py', 'the proved code with the new switches (old settings = WPF); R-WPF fix in build'),
 ('wdproved_v1.py', 'the first copy, = WPF\'s behaviour (kept)'),
 ('wdrun2.py', 'variant runner: query, nodes, points, ref_steps, final_covq; WD_SEED picks the case'),
 ('wdself2.py', 'selftests with negative controls (zeta_range, zeta_boxes, zeta0_cells, o2_cells, o2_contain, o2_cover, cover)'),
 ('wdzeta.py', 'the zeta interpolants, their cell ranges and the patched cell bounds'),
 ('wdmkz.py', 'writes the zeta files'),
 ('wdingr.py', 'float ingredients at nodes (zeta vertex values)'),
 ('wdo2cov.py', 'per-cover-cell order-2 enclosures (O2)'),
 ('wdnodes.py', 'base build, query and the proved code at the nodes'),
 ('wdnm.py', 'the node model and the decomposition'),
 ('wdev.py', 'the evaluator\'s node values rebuilt from its dump'),
 ('wdz0.py', 'nodal zeroth-order part under u0 rules'),
 ('wdtargets.py', 'targets by WPH\'s relation'),
 ('wdcount.py', 'cover cells near u* per case'),
 ('wpfrun.py', 'WPF\'s runner, my copy with the R-WPF fix'),
 ('wprov.py', 'cases and dump paths'),
 ('runN.sh', 'job wrapper (autogroup, oom, nice 19, one thread, free check, timeout, RUSAGE)'),
 ('chain2A.sh', 'the (2, D_A) chain'),
 ('ev/levelM_wdec.py', 'the evaluator with the dump patch'),
 ('ev/mkpatch_wdec.py', 'the dump patch'),
 ('ev/runW.sh', 'the (1, D_A) evaluator run'),
 ('ev/runW2A.sh', 'the (2, D_A) evaluator run'),
 ('out/o2cov_s1_A_base.npz', 'O2 values on the 9,817 cover cells and the base cover (COVER file)'),
 ('out/zeta0_t1e-06.npz', 'zeta0'),
 ('out/zeta1_ev_lJ.npz', 'zeta1'),
 ('out/wdnm_base.json', 'decomposition, (1, D_A)'),
 ('out/wdnm_s2_base.json', 'decomposition, (2, D_A)'),
 ('out/wdv_def.json', 'WPF\'s setting reproduced'),
 ('out/wdv_q.json', 'deep query'),
 ('out/wdv_o2s1s0r.json', 'O2 + forms on PORT-B\'s build, refined'),
 ('out/wdv_z0cb.json', 'every new choice on the base cover'),
 ('out/wdv_z0cbn1.json', 'the same without zeta1'),
 ('out/wdv_z0cbR.json', 'the lowest W at WPF\'s leaf'),
 ('out/wdv_z0cbrc.json', 'the lowest W at RC7cr\'s leaf'),
 ('out/wdv_defrc.json', 'WPF\'s setting at RC7cr\'s leaf'),
 ('out/wdv_s2_def2.json', '(2, D_A): WPF reproduced, node floor'),
 ('out/wdv_s2_q2deep.json', '(2, D_A): deep query'),
 ('out/wdself2.json', 'selftests'),
 ('out/wdself2_o2_cover_o2_contain.json', 'selftests (O2 cover)'),
 ('out/wdself2_cover.json', 'selftest (COVER)'),
 ('NOTES.md', 'working notes'),
]
def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()
txt = '\n\n'.join(open(os.path.join(H, p)).read().strip('\n') for p in parts)
txt += '\n\n## 8. Files\n\nAll in S/wdec (S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad).\n\n| file | md5 | what |\n|---|---|---|\n'
for f, w in FILES:
    txt += '| %s | %s | %s |\n' % (f, md5(os.path.join(H, f))[:8], w)
txt += '\nLogs: out/wdrun2_b1.log … b6.log, out/wdrun2_s2a.log, out/wdrun2_s2b.log, out/wdnodes_s*.log, out/wdnm_s2.log, out/wdo2cov.log, ev/jw_s*_-2.0.log.\n'
open(OUT, 'w').write(txt)
print(OUT, md5(OUT), len(txt))
