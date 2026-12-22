"""WP-GF: list (and, with --move, set aside) the written letters chunks of a jets-pass run whose original values the
blending residue spoiled: a chunk qualifies when one of its cells carries a residue weight (gffix.residue_cells) AND
is failed (+inf letters) or hot under the run's rule.  Chunks written under the fix (meta gf_md5) never qualify.
Moving a chunk (cNNNNN.npz and its .sha256, into RUN/superseded_gf/Lnn/) makes it pending again, so the next worker
recomputes it with the fixed blend; nothing is deleted, and RUN/superseded_gf/superseded.tsv records each move.  The
original values are valid enclosures (the residue encloses an exact zero), only loose; a cold residue cell is kept.

  supersede.py RUN [--level 0]            list only (reads)
  supersede.py RUN [--level 0] --move     refuses while a worker of RUN or a `wpd.py work RUN` process is alive,
                                          or while a listed chunk is claimed
The engine is the tree above this directory (TREE/code, as gphi_gf.py); its md5s are checked against config.json.

[R-WP-GF code_fix] --all-residue: every written chunk with a residue cell qualifies (no gf_md5), cold ones too, so that
no letters of the original blend on a residue cell stay in the store (they can be loose by 2.5x in k3 and more in the
letters; the store's letters serve K3, k3^psi and k3^psi(nu) at any constants).  The move copies the chunk and its
checksum into superseded_gf/ and checks the copy's sha256 against the store's, writes the ledger row, and only then
removes the store's files (checksum first): a crash at any point leaves the original whole somewhere."""
import sys, os, json, time, glob, argparse, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.dirname(HERE)
for _p in (TREE, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import numpy as np
import wpd as W
import gffix as GF


def alive_workers(run):
    """as wpd_run.sh's alive(): a pid file names a live worker only if that process is worker.sh with this run; plus
    any process running wpd.py work on this run"""
    out = []
    for f in glob.glob(os.path.join(run, 'workers', 'w*.pid')):
        try:
            pid = int(open(f).read().split()[0])
            cmd = open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
        except (OSError, ValueError, IndexError):
            continue
        if ('worker.sh %s ' % run) in cmd:
            out.append('worker pid %d' % pid)
    for d in glob.glob('/proc/[0-9]*'):
        try:
            cmd = open(d + '/cmdline', 'rb').read().replace(b'\0', b' ').decode(errors='replace')
        except OSError:
            continue
        if 'wpd.py work %s ' % run in cmd + ' ':
            out.append('wpd.py work pid %s' % d[6:])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('run'); ap.add_argument('--level', type=int, default=0); ap.add_argument('--move', action='store_true')
    ap.add_argument('--all-residue', action='store_true', help='[R-WP-GF] every chunk with a residue cell qualifies')
    a = ap.parse_args()
    run = os.path.abspath(a.run); cfg = W.cfg_load(run); lev = a.level
    if cfg.get('mode') != 'prod' or cfg.get('mock'):
        raise SystemExit('not a production run')
    now = W.engine_md5s()
    diff = sorted(k for k in set(now) | set(cfg['engine']) if k != 'wpd.py' and now.get(k) != cfg['engine'].get(k))
    if diff:
        raise SystemExit('engine files differ from config.json: %s' % ', '.join(diff))
    import tmk as TK
    TK.set_order(cfg['K'])
    D = W.domain(cfg)
    if D.digest() != cfg['background']:
        raise SystemExit("background digest differs from the run's")
    cs = cfg['case']
    P = W.load_level(run, lev)
    rows = []
    for c in range(int(P['nchunk'])):
        fn = os.path.join(run, 'store', W.lname(lev), 'c%05d.npz' % c)
        if not W.complete(fn):
            continue
        Z = np.load(fn); m = json.loads(str(Z['meta']))
        if m.get('gf_md5'):
            continue
        el = Z['elem']
        res = np.zeros(len(Z['id']), int)
        for e in sorted(set(map(tuple, el.tolist()))):
            sel = np.nonzero((el[:, 0] == e[0]) & (el[:, 1] == e[1]))[0]
            res[sel] = GF.residue_cells(D.bg(np.array(e)), Z['box'][sel])[0]
        fail = np.zeros(len(res), bool)
        for q in W.QN:
            fail |= ~np.isfinite(Z[q + '_raw'])
        hot = Z['may_' + cs] & np.array([bool(W.is_hot(cfg, cs, float(x))) for x in Z['k3_' + cs]])
        r = res > 0
        if (r & (fail | hot)).any() or (a.all_residue and r.any()):
            rows.append(dict(chunk=c, sha256=open(fn + '.sha256').read().split()[0], cells=len(res), residue=int(r.sum()),
                             failed=int(fail.sum()), hot_residue=int((r & hot).sum()), hot_other=int((~r & hot).sum()),
                             cpu_s=round(float(m['cpu_s']), 1), wpd_md5=m.get('wpd_md5'), written=m.get('written')))
    print('%s level %d: %d written chunks qualify: %s' % (run, lev, len(rows), [r['chunk'] for r in rows]))
    for r in rows:
        print('  c%05d cells %d residue %d failed %d hot-residue %d hot-other %d cpu %.0f s' % (
            r['chunk'], r['cells'], r['residue'], r['failed'], r['hot_residue'], r['hot_other'], r['cpu_s']))
    print('  cells %d, original CPU-s %.0f' % (sum(r['cells'] for r in rows), sum(r['cpu_s'] for r in rows)))
    if not a.move or not rows:
        return
    al = alive_workers(run)
    if al:
        raise SystemExit('refused: %s alive; stop the workers first (touch RUN/STOP and wait, or wpd_run.sh stop)' % ', '.join(al))
    cl = [r['chunk'] for r in rows if os.path.isdir(os.path.join(run, 'claims', W.lname(lev), 'c%05d' % r['chunk']))]
    if cl:
        raise SystemExit('refused: chunks %s are claimed' % cl)
    dst = os.path.join(run, 'superseded_gf', W.lname(lev)); os.makedirs(dst, exist_ok=True)
    led = os.path.join(run, 'superseded_gf', 'superseded.tsv')
    new = not os.path.exists(led)
    with open(led, 'a') as f:
        if new:
            f.write('level\tchunk\tsha256\tcells\tresidue\tfailed\thot_residue\thot_other\tcpu_s\twpd_md5\twritten\tmoved\tby\n')
        for r in rows:
            src = os.path.join(run, 'store', W.lname(lev), 'c%05d.npz' % r['chunk'])
            for suf in ('.sha256', ''):
                if os.path.exists(os.path.join(dst, os.path.basename(src) + suf)):
                    raise SystemExit('%s already holds %s' % (dst, os.path.basename(src) + suf))
            # [R-WP-GF] copy both, check, record, then remove from the store (checksum first): never a moment in which
            # the original exists only as a store file without its checksum
            for suf in ('', '.sha256'):
                tgt = os.path.join(dst, os.path.basename(src) + suf)
                shutil.copy2(src + suf, tgt + '.tmp'); os.replace(tgt + '.tmp', tgt)
            if W.sha256(os.path.join(dst, os.path.basename(src))) != r['sha256']:
                raise SystemExit('the copy of %s does not match its sha256: nothing removed' % os.path.basename(src))
            f.write('%d\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%.1f\t%s\t%s\t%s\tsupersede.py (WP-GF, R-WP-GF code_fix; gffix %s)\n' % (
                lev, r['chunk'], r['sha256'], r['cells'], r['residue'], r['failed'], r['hot_residue'], r['hot_other'], r['cpu_s'],
                r['wpd_md5'], r['written'], time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), W.md5f(GF.__file__)[:8]))
            f.flush(); os.fsync(f.fileno())
            os.remove(src + '.sha256'); os.remove(src)
    print('moved %d chunks to %s (ledger %s); they are pending again' % (len(rows), dst, led))


if __name__ == '__main__':
    main()
