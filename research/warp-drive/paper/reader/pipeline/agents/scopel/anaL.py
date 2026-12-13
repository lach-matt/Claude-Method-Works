"""SCOPE-L: read levelL records. usage: anaL.py FILE [FILE ...]  (prints the rule's best, then P13 if present)"""
import json, sys, math
def rule(d):
    k = list(d.keys())[0]; r = d[k]['rule']['1|-']
    tl = r[28] if len(r) > 28 else None
    rf = r[29] if len(r) > 29 else {}
    return k, r, tl, rf
for f in sys.argv[1:]:
    d = json.load(open(f)); k, r, tl, rf = rule(d)
    print('== %s' % f.split('/')[-1])
    print('  fig %.4f  [12] %+.4f  th %g t1 %.6g t2 %g r %g sb %g mu %g split %g x %g  S_F %.4f S_M %s  qm %.3f  SFoi %s  SMab %s lsupW %s' % (
        r[0], r[12], r[5], r[6], r[7], r[8], r[9], r[10], r[11], r[22], r[23], ('%.4f' % r[24]) if r[24] is not None else None, r[26],
        rf.get('SFoi'), rf.get('SMab'), rf.get('lsupW')))
    if tl: print('  [28] lin %.3f nonlin %.3f KKlead %s' % tuple(tl))
    row = d[k]
    if 'sla' in row:
        for N_, v_ in row['sla'].items():
            for kk, vv in v_.items():
                print('  SLA N%s %s %s' % (N_, kk, {a: round(b, 4) for a, b in vv.items()}))
    for key, v in row.get('sl_dg', {}).items():
        print('  P13 %s' % key)
        V = v['V']; b = V['base']
        for nm, x in V.items():
            if isinstance(x, list):
                print('    %-12s o %8.4f i %8.4f tot %8.4f   d %+7.4f %+7.4f %+7.4f' % (nm, x[0], x[1], x[2], x[0] - b[0], x[1] - b[1], x[2] - b[2]))
            else:
                print('    %-12s %s' % (nm, x))
        print('    pat %s' % json.dumps(v['pat']))
        print('    lsupW %.4f lent_sup %s' % (v['lsupW'], ['%.4f' % z for z in v['lent_sup']]))
        for pn, p in v['pts'].items():
            q = {a: (round(c, 4) if isinstance(c, float) else ([round(e, 4) for e in c] if isinstance(c, list) and c and isinstance(c[0], float) else c)) for a, c in p.items() if a != 'al_rows'}
            print('    %-9s %s' % (pn, q))
            if 'al_rows' in p:
                print('              al_rows %s' % [[float('%.3g' % e) for e in rr] for rr in p['al_rows']])
    for e in row.get('sl_dg_err', []):
        print('  ERR', e)
