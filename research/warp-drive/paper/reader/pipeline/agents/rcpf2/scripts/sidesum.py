"""summary of every sidecar NAME of a store: per chunk the cells, interior flags, mhere, counts, cpu, and F_0_0 / F_0_0_raw"""
import sys, glob, json, numpy as np
run, name = sys.argv[1], sys.argv[2]
for f in sorted(glob.glob(run + '/store/L??/c?????.%s.npz' % name)):
    E = np.load(f); m = json.loads(str(E['meta']))
    g = lambda k: E[k].astype(int).tolist() if k in E.files else None
    print(f.split('/store/')[1], 'n', len(E['id']), 'cpu/cell %.1f' % float(np.mean(E['cpf_cpu'])), 'interior', g('cpf_interior'),
          'mhere', g('cpf_mhere'), 'nsntnx', list(zip(g('cpf_ns') or [], g('cpf_nt') or [], g('cpf_nx') or [])),
          'wpd', str(E['cpf_wpd'][0]) if 'cpf_wpd' in E.files else None)
    print('   F_0_0', ['%.6g' % v for v in E['F_0_0']], 'raw', ['%.6g' % v for v in E['F_0_0_raw']],
          'F_1_0', ['%.4g' % v for v in E['F_1_0']] if 'F_1_0' in E.files else '-', 'meta keys', sorted(m))
