"""WPF: section 7 of the report, every md5 measured now; NOTES.md last."""
import hashlib, os
def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()[:8]
rows = [
 ('code', 'wpf.py', 'F3–F9 and G6, interval formulas'),
 ('code', 'wprov.py', 'NodeStub, grid_provider (FLOAT stubs)'),
 ('code', 'validate.py', 'leaf-by-leaf comparison'),
 ('code', 'selftest.py', 'T1–T7'),
 ('code', 'bnbw.py', 'W by branch and bound'),
 ('code', 'wpfrun.py', 'EntryAleph over PORT-B, ChartStub, node stage (WPF_NODES), least query levels (WPF_QMIN)'),
 ('code', 'wpfrun_v1.py', 'the version that ran (1, D_A) (no node stage, three levels)'),
 ('code', 'wpfnodes.py', 'the node stage alone (used at (1, D_A))'),
 ('code', 'prov4.py', 'the tables of §4.1a–4.4a'),
 ('code', 'summarize.py', 'record against COMB27\'s, leaf by leaf'),
 ('code', 'mk4.py', 'the tables of §4.1–4.4'),
 ('code', 'slabg.py', 'copy of R-SLAB-G code'),
 ('code', 'provider.py', 'copy of R-SLAB-G code'),
 ('code', 'phi.py', 'copy of R-SLAB-G code'),
 ('code', 'ball.py', 'copy of R-SLAB-G code'),
 ('code', 'ev/levelM_wpf.py', 'evaluator dump copy (levelM_sg2 + mkpatch_wpf)'),
 ('code', 'ev/mkpatch_wpf.py', 'the dump patch'),
 ('code', 'ev/ceq.py', 'the evaluator\'s ceq.py (identical to S/comb27/ceq.py)'),
 ('code', 'ev/chainW1.sh', 'dump job script ((1, D_A))'),
 ('code', 'ev/chainW2.sh', 'dump job script (the other three; RUSAGE line)'),
 ('code', 'out/run_case.sh', 'per-case job script ((1, D_A))'),
 ('code', 'out/run_case2.sh', 'per-case job script (a, w, n steps)'),
 ('code', 'out/memwatch.sh', 'VmHWM log and 2,400 MB guard'),
 ('code', 'rep/build_report.py', 'rebuilds this report from the staged pieces in rep/'),
 ('code', 'rep/mkfiles.py', 'this table'),
 ('code', 'pb/portrun.py', 'PORT-B copy (all 60 .py in pb/ identical to S/portb)'),
 ('code', 'pb/entry_pi2.py', 'PORT-B copy'),
 ('code', 'pb/face.py', 'PORT-B copy'),
]
CASES = [('1', 'A', '-2.0', '(1, D_A)'), ('2', 'A', '-2.0', '(2, D_A)'), ('1', 'S', '-1.1', '(1, D*)'), ('2', 'S', '-1.1', '(2, D*)')]
for s, d, u, lab in CASES:
    rows.append((lab, 'ev/levelV_s%s_4_%s_vq_dDK_WPF.json' % (s, u), 'record of the dump run'))
    for f in sorted(os.listdir('ev')):
        if (f.startswith('wpfdump_s%s_%s_' % (s, u)) or f.startswith('sgdump2_s%s_%s_' % (s, u))) and f.endswith('.npz'):
            rows.append((lab, 'ev/' + f, 'dump'))
    rows.append((lab, 'out/val_s%s_%s.json' % (s, d), 'validate'))
    rows.append((lab, 'out/selftest_s%s_%s.json' % (s, d), 'selftest T1–T7'))
    for m in ('tau_tol0.0001_L18', 'tau_tol0.001_L14', 'uv_tol0.001_L14'):
        rows.append((lab, 'out/bnbw_s%s_%s_%s_argmin.json' % (s, d, m), 'bnbw'))
    if (s, d) == ('1', 'S'):
        rows.append((lab, 'out/q3_wpfrun_s1_S.json', 'wpfrun, three query levels'))
        rows.append((lab, 'out/wpfrun_s1_S.json', 'wpfrun, six query levels'))
        rows.append((lab, 'out/q3_prov4_s1_S.md', 'prov4, three levels'))
        rows.append((lab, 'out/prov4_s1_S.md', 'prov4, six levels'))
    else:
        rows.append((lab, 'out/wpfrun_s%s_%s.json' % (s, d), 'wpfrun' + (', six query levels' if d == 'S' else '')))
        if (s, d) == ('1', 'A'):
            rows.append((lab, 'out/wpfnodes_s1_A.json', 'wpfnodes'))
        rows.append((lab, 'out/prov4_s%s_%s.md' % (s, d), 'prov4'))
    rows.append((lab, 'out/sec4_s%s_%s.md' % (s, d), 'mk4'))
rows.append(('notes', 'NOTES.md', 'working notes (md5 taken last; not edited after)'))
print('## 7. Files (all in `S/wpf/`; md5 measured at assembly, 2026-12-11)\n')
print('Every md5 below was measured when this report was assembled; `NOTES.md` was measured last and has not been edited since.')
print('The interim report\'s table (its §7 and §7.1) is superseded by this one.\n')
print('| group | file | md5 | what |')
print('|---|---|---|---|')
for g, p, w in rows:
    assert os.path.exists(p), p
    print('| %s | `%s` | %s | %s |' % (g, p, md5(p), w))
