"""WP-PROV: the digest of a store, as the provider reads it.

A store run's digest is the sha256 of a canonical listing of every file the provider can read from it: config.json,
levels/Lnn.npz, every chunk and sidecar store/Lnn/c*.npz, and the element records store/gphi/el_*.npz and
store/cf/el_*.npz.  Each file is hashed from its bytes.  A file whose .sha256 is present and agrees enters the listing;
a file with no .sha256, or one that disagrees, is not complete and the provider never serves it (storeprov refuses it as
missing or tampered), so it is left out of the digest and named under 'incomplete'.  Logs, claims, caches, workers and
superseded directories are not read by the provider and are not listed.

Two reads of a store that give the same digest saw the same complete files.  When the store gains a chunk, a refined
level or an element record, the digest changes.  The digest is what a consumer run and an H output set are bound to.

usage: rundigest.py RUN [--out FILE.json] [--list]"""
import sys, os, json, hashlib, re

READ = [re.compile(r'^config\.json$'), re.compile(r'^levels/L\d\d\.npz$'), re.compile(r'^store/L\d\d/c\d{5}(\.[a-z0-9]+)?\.npz$'),
        re.compile(r'^store/(gphi|cf)/el_\d+_\d+\.npz$')]


def _sha(fn):
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def store_digest(run):
    run = os.path.abspath(run)
    files, incomplete = [], []
    for dp in ('', 'levels', 'store'):
        base = os.path.join(run, dp)
        if not os.path.isdir(base):
            continue
        walk = os.walk(base) if dp else [(run, [], os.listdir(run))]
        for d, _, fs in walk:
            for f in fs:
                rel = os.path.relpath(os.path.join(d, f), run)
                if not any(p.match(rel) for p in READ):
                    continue
                full = os.path.join(run, rel)
                h = _sha(full)
                if rel == 'config.json':
                    files.append((rel, h)); continue
                sf = full + '.sha256'
                rec = ((open(sf).read().split() or [''])[0].strip() or None) if os.path.exists(sf) else None   # R-WP-PROV: an empty .sha256 is incomplete, not a crash
                if rec == h:
                    files.append((rel, h))
                else:
                    incomplete.append(dict(path=rel, sha256=h, recorded=rec))
    files.sort()
    canon = '\n'.join('%s %s' % (h, p) for p, h in files) + '\n'
    return dict(schema='WPPROV-DIGEST/1', run=run, digest=hashlib.sha256(canon.encode()).hexdigest(),
                n_files=len(files), incomplete=sorted(incomplete, key=lambda x: x['path']), files=files)


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    d = store_digest(argv[1])
    if '--list' not in argv:
        d.pop('files')
    s = json.dumps(d, indent=1)
    if '--out' in argv:
        open(argv[argv.index('--out') + 1], 'w').write(s + '\n')
    print(s if len(s) < 4000 else s[:4000])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
