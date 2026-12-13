"""WP-L4: the C_f inputs (G^Phi_(k), k <= 4, at the case mu) through WP-D's production code path, against FLOATS.
PHI-G's test (c) (S/phig/t_c.py, read) at the case mu: phic.gphi_cells (WP-D's copy, md5 22124672, through prodbg's
dispatcher, WP-D's copy 0cb8e30e) on thin cells of element (1, 1) of tB2 at PHI-G's point P1 and its x-nodes
{-0.25, -0.1875, -0.125}, with p taken as gres takes it (phic.p_tables_x), mu = the binary64 number at or above 1e-5,
kmax = 4, one cell per call (memory), against gres5's FLOAT records of the same point that PHI-G's run left in
S/phig/gres_P1/out (read): variant v5 (the text's form, NPH = 4 phases) for k <= 3, v4 for k = 4 (v5 has no k = 4;
PHI-C compared k = 4 with v4 too).  The enclosure must be >= the float.
Negative controls (separate jobs): --mutant drop_q5 (phic's own mutant: the W5 term dropped) and --mu 1e-7 (the right
code at a wrong, smaller mu) must each fall below a float at some k; --xi picks x-nodes (indices into XS) to save time.
--phic fast: the same test with R-PHI-F's phic (PHI-F's case-mu path, l4/phic_fast.py, md5 1871c3b7) in place of WP-D's.
usage: vcf.py OUT.json [P1|P2] [--mutant M] [--mu DEC] [--xi 0,1,2] [--phic adopted|fast]"""
import sys, os, time, json, glob
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(S, 'wpd2')                      # S is wpl4/; SP the scratchpad, which holds wpd/ and phig/
SP = os.path.dirname(S)
for p in (os.path.join(W, 'code', 'eng'), os.path.join(W, 'code')):
    sys.path.insert(0, p)
import numpy as np
import threading


def _watchdog(limit_mb=2400):
    """the brief's memory rule: leave (code 3) before the resident set passes 2.4 GB"""
    def run():
        while True:
            for ln in open('/proc/self/status'):
                if ln.startswith('VmRSS:') and int(ln.split()[1]) // 1024 > limit_mb:
                    sys.stderr.write('RSS over %d MB: abandoned\n' % limit_mb); sys.stderr.flush(); os._exit(3)
            time.sleep(1.0)
    threading.Thread(target=run, daemon=True).start()


_watchdog()
from fractions import Fraction as Fr


def mu_up(dec):
    """the least binary64 number >= the decimal dec"""
    f = float(dec)
    if Fr(f) < Fr(dec):
        f = float(np.nextafter(f, np.inf))
    assert Fr(f) >= Fr(dec)
    return f


def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('which', nargs='?', default='P1')
    ap.add_argument('--mutant', default=None); ap.add_argument('--mu', default='1e-5'); ap.add_argument('--xi', default='0,1,2')
    ap.add_argument('--phic', default='adopted', choices=['adopted', 'fast'])
    a = ap.parse_args(); out_fn, which = a.out, a.which
    if a.phic == 'fast':                # R-PHI-F's phic (1871c3b7) as the module 'phic', before prodbg imports it
        import importlib.util, hashlib
        pf = os.path.join(S, 'wpd4', 'l4', 'phic_fast.py')
        assert hashlib.md5(open(pf, 'rb').read()).hexdigest() == '1871c3b74fdd4bd7de196cbdbe73f8f2'
        spec = importlib.util.spec_from_file_location('phic', pf); m = importlib.util.module_from_spec(spec)
        sys.modules['phic'] = m; spec.loader.exec_module(m)
    import prodbg as PB
    if a.phic == 'fast':
        assert PB.PH.__file__ == pf
    from prodbg import PH, TK
    TK.set_order(3)
    RB = os.path.join(SP, 'wpd', 'ref')
    run_tmp = os.path.join(S, 'tmp_vcf'); os.makedirs(run_tmp, exist_ok=True)
    case = PB.Case(os.path.join(RB, 'tB2', 'case.txt'), os.path.join(RB, 'tB2.cfg'), '1A', digests=os.path.join(RB, 'tB2', 'digests.txt'),
                   npz=os.path.join(run_tmp, 'case_cache.npz'), store=os.path.join(run_tmp, 'blocks'))
    g24 = 2.0 ** -24
    XS = (-0.25, -0.1875, -0.125)
    L = PB.LAYOUTS['1A']; c1, d = float(L['c'][0]), float(L['d'])
    E11 = case.el[(1, 1)]
    pts = {'P1': (1, 1, float(E11['m'] - Fr(45, 100) * E11['h']), 1.0), 'P2': (2, 1, c1 + 0.3 * d, 1.0)}
    i, j, xi, v = pts[which]
    E = case.el[(i, j)]
    t_el = round((xi - float(E['m'])) / float(E['h']) / g24) * g24
    s_el = round((v - float(E['mv'])) / float(E['hv']) / g24) * g24
    mu = mu_up(a.mu)
    # gres5's floats (PHI-G's run, read)
    recs = [rr for f in sorted(glob.glob(os.path.join(SP, 'phig', 'gres_' + which, 'out', '*.npz')))
            for rr in np.load(f, allow_pickle=True)['res']]
    fl = [rr for rr in recs if tuple(rr['el']) == (i - 1, j - 1) and rr['mu'] == 1e-5]
    assert len(fl) == 1
    fl = fl[0]
    bg = case.bg(i, j)
    xi_sel = [int(q) for q in a.xi.split(',')]
    rec = dict(point=which, element=[i, j], t_el=t_el, s_el=s_el, x=XS, xi=xi_sel, mu=mu, mu_decimal=a.mu, mutant=a.mutant, kmax=4,
               phic=a.phic, phic_file=PH.__file__,
               cells=[], float_mu='1e-5', float_x='sup over all three x-nodes')
    T0 = time.process_time()
    pt = PH.p_tables_x(bg, t_el, s_el, XS, 4)
    G = {k: dict(Gmax=0.0, Gw=0.0) for k in range(5)}
    for ix, x in enumerate(XS):
        if ix not in xi_sel:
            continue
        c0 = time.process_time()
        cells = np.array([[[t_el - g24, t_el + g24], [s_el - g24, s_el + g24], [x - g24, x + g24]]])
        res, tm = PH.gphi_cells(bg, cells, bg.h_down, bg.hv_down, mu, 4, 0, K=3, mutant=a.mutant,
                                ptab={k_: v_[:, None] for k_, v_ in pt.items()}, method='tm', nb=4)
        cpu = time.process_time() - c0
        row = dict(x=x, cpu=cpu, Gmax=[float(res[k]['Gmax'].max()) for k in range(5)], Gw=[float(res[k]['Gw'].max()) for k in range(5)])
        rec['cells'].append(row)
        for k in range(5):
            G[k]['Gmax'] = max(G[k]['Gmax'], row['Gmax'][k]); G[k]['Gw'] = max(G[k]['Gw'], row['Gw'][k])
        print('x %g: %.1f CPU-s, Gw %s' % (x, cpu, row['Gw']), flush=True)
    rows = []; ok = True
    for k in range(5):
        var = 'v5' if k <= 3 else 'v4'
        fm, fw = float(fl[var + '_Gmax'][k][0]), float(fl[var + '_Gw'][k][0])
        good = G[k]['Gmax'] >= fm and G[k]['Gw'] >= fw
        ok &= good
        rows.append(dict(k=k, float_variant=var, Gmax=G[k]['Gmax'], float_Gmax=fm, ratio_Gmax=G[k]['Gmax'] / fm, Gw=G[k]['Gw'],
                         float_Gw=fw, ratio_Gw=G[k]['Gw'] / fw, contains=good))
        print('  k %d (%s): Gmax %.6g / %.6g = %.4f   Gw %.6g / %.6g = %.4f   %s' % (k, var, G[k]['Gmax'], fm, G[k]['Gmax'] / fm,
              G[k]['Gw'], fw, G[k]['Gw'] / fw, 'contains' if good else 'DOES NOT CONTAIN'))
    rec['rows'] = rows; rec['contains_all'] = ok
    rec['role'] = 'test' if (a.mutant is None and a.mu == '1e-5') else 'negative control (must not contain)'
    rec['cpu_total'] = time.process_time() - T0
    for ln in open('/proc/self/status'):
        if ln.startswith('VmHWM:'):
            rec['vmhwm_mb'] = int(ln.split()[1]) // 1024
    json.dump(rec, open(out_fn, 'w'), indent=1)
    if rec['role'] == 'test':
        print('TEST (c) at the case mu:', 'PASS' if ok else 'FAIL', 'cpu %.1f vmhwm %s' % (rec['cpu_total'], rec.get('vmhwm_mb')))
    else:
        print('NEGATIVE CONTROL (mutant %s, mu %s):' % (a.mutant, a.mu), 'REJECTED (good)' if not ok else 'NOT REJECTED (bad)',
              'cpu %.1f vmhwm %s' % (rec['cpu_total'], rec.get('vmhwm_mb')))


if __name__ == '__main__':
    main()
