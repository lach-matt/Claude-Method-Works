"""R-PHI-G: build the fixed prodbg.py from PHI-G's a55e57a0 by exact replacements (each must match once)."""
import sys, hashlib
src, dst = sys.argv[1], sys.argv[2]
t = open(src).read()
assert hashlib.md5(t.encode()).hexdigest() == 'a55e57a0ed71e7371b9dddfd8f9998a4'
R = []
# m1: a NaN is no bound -- never let a max drop it (Python's max() keeps the first operand when compared with NaN)
R.append(("""    res = {}
    for k in range(kmax + 1):
        GJ = np.max([np.array(r[str(k)]['GJ']) for r in st['done'].values()], axis=0)
        res[k] = dict(GJ=GJ, Gmax=float(GJ.max()), Garg=int(GJ.argmax()), Gw=max(r[str(k)]['Gw'] for r in st['done'].values()))
    res['Grho'] = max(res[k]['Gmax'] for k in range(kmax + 1))
""", """    if not st['done']:
        raise ValueError('element (%d,%d): no finished batch to report (checkpoint %s)' % (i, j, ckpt))
    res = {}

    def up(x):          # R-PHI-G: a NaN is no bound; take it as +inf so that no max can drop it
        x = np.asarray(x, float)
        return np.where(np.isnan(x), np.inf, x)
    for k in range(kmax + 1):
        GJ = np.max([up(r[str(k)]['GJ']) for r in st['done'].values()], axis=0)
        res[k] = dict(GJ=GJ, Gmax=float(GJ.max()), Garg=int(GJ.argmax()),
                      Gw=float(np.max([up(r[str(k)]['Gw']) for r in st['done'].values()])))
    res['Grho'] = float(np.max([res[k]['Gmax'] for k in range(kmax + 1)]))
    res['finite'] = bool(np.isfinite(res['Grho']))
"""))
# m: the printed G^rho rounded UP (a printed upper bound must stay one); the binding of case.txt to the configuration
R.append(("""    a = ap.parse_args()
    cfg = parse_cfg(a.cfg)
    # the element files and hand-offs in --dir must carry the configuration's parameter digest (header lines only)
    import glob as _glob
    for fn in sorted(_glob.glob(os.path.join(a.dir, 'elem_*.bin')) + _glob.glob(os.path.join(a.dir, 'handoff_*.bin'))):
        with open(fn, 'rb') as f_:
            f_.readline(); hd = f_.readline().split()
        assert hd[0] == b'case' and hd[1].decode() == cfg['digest'], '%s: header digest %s is not the configuration digest %s' % (
            fn, hd[1].decode(), cfg['digest'])
        print('%s: header digest = configuration digest %s' % (os.path.basename(fn), cfg['digest'][:16]))
""", """    a = ap.parse_args()
    cfg = parse_cfg(a.cfg)
    # the element files and hand-offs in --dir must carry the configuration's parameter digest (header lines only),
    # and (R-PHI-G) digests.txt's hand-off digests must be those hand-offs' own: rule assemble wrote them from hand-offs
    # it had checked against the configuration (rule.cpp read_handoff), so this binds case.txt to the configuration
    import glob as _glob
    fns = sorted(_glob.glob(os.path.join(a.dir, 'elem_*.bin')) + _glob.glob(os.path.join(a.dir, 'handoff_*.bin')))
    if not fns:
        sys.exit('%s holds no element file or hand-off: nothing binds case.txt to %s' % (a.dir, a.cfg))
    hod = {}
    for fn in fns:
        with open(fn, 'rb') as f_:
            f_.readline(); hd = f_.readline().split()
        if not (hd[0] == b'case' and hd[1].decode() == cfg['digest']):
            sys.exit('%s: header digest %s is not the configuration digest %s' % (fn, hd[1].decode(), cfg['digest']))
        if os.path.basename(fn).startswith('handoff_'):
            hod[int(hd[3])] = hd[-1].decode()
        print('%s: header digest = configuration digest %s' % (os.path.basename(fn), cfg['digest'][:16]))
    dg_ = parse_digests(os.path.join(a.dir, 'digests.txt'))
    if not dg_['handoff'] or dg_['handoff'] != hod:
        sys.exit('digests.txt names hand-offs %s, --dir holds %s: case.txt is not bound to the configuration'
                 % (dg_['handoff'], hod))
    print('digests.txt: the %d hand-off digests are those of the hand-offs in --dir' % len(hod))
"""))
R.append(("""            print('element (%d,%d)%s: G^rho %s %.6g over %d of %d cells (grid %s, %s chart), %.0f CPU-s; per k (Gmax, Gw): %s' % (
                i, j, '' if r['complete'] else ' PILOT, PARTIAL', '=' if r['complete'] else '>=', r['Grho'], r['ncells_done'],
                r['ncells'], grid, a.chart, r['cpu'], [(k, r[k]['Gmax'], r[k]['Gw']) for k in range(4)]), flush=True)
""", """            tag = (' NO BOUND (a cell gave NaN or inf)' if not r['finite'] else '' if r['complete'] else ' PILOT, PARTIAL')
            val = ('<= %s (rounded up; float %r)' % (up6(r['Grho']), r['Grho']) if r['complete'] else '>= %r' % r['Grho'])
            print('element (%d,%d)%s: G^rho %s over %d of %d cells (grid %s, %s chart), %.0f CPU-s; per k (Gmax, Gw): %s' % (
                i, j, tag, val, r['ncells_done'], r['ncells'], grid, a.chart, r['cpu'], [(k, r[k]['Gmax'], r[k]['Gw']) for k in range(4)]),
                flush=True)
"""))
R.append(("""if __name__ == '__main__':
    import argparse
""", """def up6(x, d=6):
    \"\"\"x rounded UP to d significant digits, as a string (R-PHI-G: a printed upper bound must stay an upper bound)\"\"\"
    if not math.isfinite(x):
        return 'inf'
    from decimal import Decimal, ROUND_CEILING
    q = Decimal(x)                                    # exact
    if q == 0:
        return '0'
    return str(q.quantize(Decimal(1).scaleb(q.adjusted() - (d - 1)), rounding=ROUND_CEILING))


if __name__ == '__main__':
    import argparse
"""))
for old, new in R:
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)
open(dst, 'w').write(t)
print('written', dst, hashlib.md5(t.encode()).hexdigest())
