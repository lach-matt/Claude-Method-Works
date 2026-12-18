#!/usr/bin/env python3
"""WP-DN1: write code/code.md5 (every file of code/ and the B1 copy) and out/BINDINGS.tsv (every output with its md5,
the md5s of the code that wrote it and of its inputs, as recorded in the output or its log)."""
import glob, hashlib, json, os, pickle

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.dirname(HERE)
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()


def main():
    files = sorted(glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, '*.sh'))) + \
        [os.path.join(TOP, 'b1', 'seed.py')]
    cm = {os.path.relpath(f, TOP): md5(f) for f in files}
    with open(os.path.join(HERE, 'code.md5'), 'w') as fh:
        for k, v in cm.items():
            fh.write('%s  %s\n' % (v, k))
    rows = [('output', 'md5', 'written by (md5)', 'inputs (md5)')]
    for p in sorted(glob.glob(os.path.join(TOP, 'out', 'dev_s*', 'x*.pkl'))):
        d = pickle.load(open(p, 'rb'))
        m = d['meta']
        rows.append((os.path.relpath(p, TOP), md5(p), 'code/dev_n1.py (%s)' % cm['code/dev_n1.py'],
                     'out/ricci_sym.pkl (%s); seed %s x %s N %s h %s K %s nout %s' % (
                         md5(os.path.join(TOP, 'out', 'ricci_sym.pkl')), m['seed'], '%.17g' % float(m['x']), m['N'], m['h'],
                         m['K'], m['nout'])))
    for p in sorted(glob.glob(os.path.join(TOP, 'out', 'b6_*.json'))):
        d = json.load(open(p))
        meta = d.get('meta') or d.get('input', {}).get('meta', {})
        if 'input' in d:
            rows.append((os.path.relpath(p, TOP), md5(p), 'code/assemble.py (%s)' % cm['code/assemble.py'],
                         '%s (%s)' % (os.path.relpath(d['input']['b6'], TOP) if d['input']['b6'].startswith('/')
                                      else d['input']['b6'], d['input']['b6_md5'])))
            continue
        rows.append((os.path.relpath(p, TOP), md5(p), 'code/b6.py (%s at run)' % meta.get('code_md5'),
                     'case %s (%s); %d dev files (md5s in the json)' % (meta.get('case'), meta.get('case_md5'),
                                                                       len(meta.get('dev_files', [])))))
    for p in sorted(glob.glob(os.path.join(TOP, 'out', 'b7_*.json'))):
        d = json.load(open(p))
        meta = d['meta']
        rows.append((os.path.relpath(p, TOP), md5(p), 'code/b7.py (%s at run)' % meta.get('code_md5'),
                     'case %s (%s); out/ricci_full.pkl (%s)' % (meta.get('case'), meta.get('case_md5'),
                                                               md5(os.path.join(TOP, 'out', 'ricci_full.pkl')))))
    for p in sorted(glob.glob(os.path.join(TOP, 'out', 'xi_tan_*.json'))):
        d = json.load(open(p))
        rows.append((os.path.relpath(p, TOP), md5(p), 'code/xi_tan.py (%s at run)' % d['input']['code_md5'],
                     '%s (%s)' % (os.path.relpath(d['input']['b6'], TOP) if d['input']['b6'].startswith('/')
                                  else d['input']['b6'], d['input']['b6_md5'])))
    for nm, by in (('ricci_sym.pkl', 'code/ricci_sym.py (%s)' % cm['code/ricci_sym.py']),
                   ('ricci_full.pkl', 'code/b7.py ricci_funcs (cache; sympy, no inputs)')):
        rows.append(('out/' + nm, md5(os.path.join(TOP, 'out', nm)), by, ''))
    for p in sorted(glob.glob(os.path.join(TOP, 'out', 't*_conv_*.pkl'))):
        rows.append((os.path.relpath(p, TOP), md5(p), 'code/dev_n1.py (convergence test before the production)',
                     'settings in the file name and its .log'))
    for p in sorted(glob.glob(os.path.join(TOP, 'out', '*selftest*.log'))):
        rows.append((os.path.relpath(p, TOP), md5(p), 'selftest log', ''))
    with open(os.path.join(TOP, 'out', 'BINDINGS.tsv'), 'w') as fh:
        for r in rows:
            fh.write('\t'.join(r) + '\n')
    print(len(rows) - 1, 'outputs bound;', len(cm), 'code files')


if __name__ == '__main__':
    main()
