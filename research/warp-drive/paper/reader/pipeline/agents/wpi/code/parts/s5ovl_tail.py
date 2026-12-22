        # ---- end of the verbatim block ----
        res.append(dict(strip=[[str(q) for q in xr], [str(q) for q in vr]], kind=kind, neighbours=[ekey(e) for e in nb],
                        region=kk[0], Lambda=lam_tsx, beta=[''.join(map(str, bb)) for bb in mi.L], Lambda_by_order=byord,
                        Dmax=float(max(BdF[F][0] for F in FN)), Rlo=Rlo, secs=time.time() - t0))
        if verbose:
            print('element (%d,%d) strip %s xi [%.4f, %.4f] v [%.4f, %.4f]: max|dF| %.2e; Lambda by order (t, sigma, x): %s (R >= %.2f, %.0f s)' %
                  (i + 1, j + 1, kind, float(xr[0]), float(xr[1]), float(vr[0]), float(vr[1]), res[-1]['Dmax'],
                   ' '.join('%d: %.2e' % (k, v) for k, v in byord.items()), Rlo, res[-1]['secs']), flush=True)
    out = dict(kind='overlap', element=[i + 1, j + 1], K=K, nsub=list(nsub),
               binding=dict(case.binding([]), blocks=shas),
               strips=res, resources=s5guard.usage(), code=s5own.code_md5s())
    out['code']['s5ovl.py'] = s5own.md5(os.path.abspath(__file__))
    fn = os.path.join(rundir, 'ovl_%d%d.json' % (i + 1, j + 1))
    json.dump(out, open(fn + '.tmp', 'w'), indent=1); os.replace(fn + '.tmp', fn)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['region', 'agg'])
    ap.add_argument('rundir'); ap.add_argument('a', type=int); ap.add_argument('b', type=int, nargs='?')
    ap.add_argument('--K', type=int, default=4); ap.add_argument('--prec', type=int, default=256)
    a = ap.parse_args()
    try:
        if a.cmd == 'region':
            cmd_region(a.rundir, a.a, a.K, a.prec)
        else:
            cmd_agg(a.rundir, a.a - 1, a.b - 1, a.K)
    except s5case.Refused as ex:
        print('REFUSED:', ex, flush=True)
        sys.exit(2)
