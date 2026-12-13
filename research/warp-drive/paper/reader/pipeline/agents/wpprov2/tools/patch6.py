"""WP-PROV2 item 6: an optional store-bound build cache for W-L2's wdrun2.py, so that a long store run can be split into
two jobs (build, then the queries), each under the 100-minute job limit.  Exact, unique replacements on the prov_p1A2
copy; the source md5 is asserted and the original kept beside it as wdrun2.py.<md5[:8]> (the undo).

WD_STORE_CACHE=1 (store runs only): the build is cached under a tag that names the store's digest (prov/rundigest.py,
the same digest drun records), the case, pure or hybrid, WPPROV_EXPECT, the s1 file's id and exact value, the build tag,
and the md5s of the code that forms the build (wpfrun.py, wdproved.py, storeprov.py, adapters.py, wdrun2.py).  A run
reads the cache only when every one of these is the same, so a moved store, another s1 or changed code builds afresh.
WD_PHASE=build stops after the build and writes OUT/wdv_<tag>_build.json (key, cache path and sha256, CPU-s).
Without WD_STORE_CACHE nothing changes: a store run builds afresh and keeps no cache.

usage: patch6.py [--check]"""
import sys, os, hashlib, shutil
P = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/cons'

KEYFN = '''

def _md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def store_cache_key(btag):
    """WP-PROV2 item 6: what a store run's build depends on, and the sha256 of it (the cache's tag)"""
    pdir = os.environ.get('WPPROV_PATH', os.path.join(HERE, '..', '..', 'prov'))
    sys.path.insert(0, pdir)
    import rundigest
    d = rundigest.store_digest(os.environ['WPPROV_STORE'])
    of = dict(store_digest=d['digest'], store_incomplete=len(d['incomplete']), case=os.environ.get('WPPROV_CASE', '1A'),
              pure=os.environ.get('WPPROV_PURE', '0') == '1', expect=os.environ.get('WPPROV_EXPECT', ''),
              s1_id=WR.S1INFO.get('id'), s1=WR.S1INFO.get('s1'), btag=btag,
              code={f: _md5f(os.path.join(dd, f)) for dd, f in ((HERE, 'wpfrun.py'), (HERE, 'wdproved.py'), (HERE, 'wdrun2.py'),
                                                                (pdir, 'storeprov.py'), (pdir, 'adapters.py'))})
    return dict(of=of, key=hashlib.sha256(json.dumps(of, sort_keys=True).encode()).hexdigest())


def main():'''

EDITS = {
    'wl2/wdrun2.py': ('53350fa66a5ebe5fe817e3a662037533', [
        ("import sys, os, time, json, math\n", "import sys, os, time, json, math, hashlib\n"),
        ("\n\ndef main():", KEYFN),
        ("            cache = None\n        built = cache is None or not os.path.exists(cache)\n",
         "            cache = None\n"
         "        skey = None\n"
         "        if os.environ.get('WD_STORE_CACHE') == '1' and os.environ.get('WPPROV_STORE'):   # WP-PROV2 item 6\n"
         "            skey = store_cache_key(btag)\n"
         "            cache = os.path.join(WR.OUT, 'build_s%d_%s_%s__prov_%s.pkl' % (SEED, DOM, btag, skey['key'][:16]))\n"
         "            log('build: store-bound cache %s (%s cached), key of %s' % (os.path.basename(cache), 'already' if os.path.exists(cache) else 'not yet',\n"
         "                json.dumps(skey['of'], sort_keys=True)))\n"
         "        if os.environ.get('WD_PHASE') == 'build' and skey is None:\n"
         "            log('REFUSED WD_PHASE=build needs WD_STORE_CACHE=1 and a store run'); sys.exit(3)\n"
         "        built = cache is None or not os.path.exists(cache)\n"),
        ("        log('built%s and switched: %d cover cells, cpu %.0fs' % (' (new build %s)' % btag if built else '', len(E.cover), cb))\n",
         "        log('built%s and switched: %d cover cells, cpu %.0fs' % (' (new build %s)' % btag if built else '', len(E.cover), cb))\n"
         "        bcache = None if skey is None else dict(path=cache, sha256=hashlib.sha256(open(cache, 'rb').read()).hexdigest(),\n"
         "                                                key=skey['key'], of=skey['of'], built_here=built)\n"
         "        if os.environ.get('WD_PHASE') == 'build':\n"
         "            json.dump(dict(tag=tag, build_cache=bcache, cpu_s=cb, wall_s=time.time() - T0, VmHWM_MB=WR.vmhwm_mb()),\n"
         "                      open(fn.replace('.json', '_build.json'), 'w'), indent=1, default=float)\n"
         "            log('WD_PHASE=build: %s %s (sha256 %s); stopping before the queries' % ('built and cached' if built else 'already cached',\n"
         "                cache, bcache['sha256'][:16]))\n"
         "            continue\n"),
        ("                   s1_used=dict(WR.S1INFO), store=os.environ.get('WPPROV_STORE'),",
         "                   build_cache=bcache, s1_used=dict(WR.S1INFO), store=os.environ.get('WPPROV_STORE'),"),
    ]),
}


def main():
    check = '--check' in sys.argv
    for rel, (md5, eds) in EDITS.items():
        fn = os.path.join(P, rel)
        orig = fn + '.' + md5[:8]
        src = open(orig if os.path.exists(orig) else fn).read()
        assert hashlib.md5(src.encode()).hexdigest() == md5, (rel, 'source md5')
        for a, b in eds:
            assert src.count(a) == 1, (rel, 'not unique', a[:80])
            src = src.replace(a, b)
        if check:
            print(rel, 'would be', hashlib.md5(src.encode()).hexdigest()); continue
        if not os.path.exists(orig):
            shutil.copy2(fn, orig)
        open(fn, 'w').write(src)
        print(rel, md5[:8], '->', hashlib.md5(src.encode()).hexdigest()[:8], '(original kept as %s)' % os.path.basename(orig))


if __name__ == '__main__':
    main()
