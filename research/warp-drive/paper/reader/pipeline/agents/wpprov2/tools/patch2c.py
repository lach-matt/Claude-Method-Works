"""WP-PROV2: step 2c's consumer changes (F, W-L2's final W, G) as exact, unique replacements on the prov_p1A2 copies.
Each source md5 is asserted; the original is kept beside it as FILE.<md5[:8]> (the undo).  usage: patch2c.py [--check]"""
import sys, os, hashlib, shutil
P = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpprov2/prov_p1A2/cons'

S1HELPER = '''

S1INFO = {}
CASE = None                                                         # (seed, dom), set by the runner before aleph_providers


def s1_of_run(st, name):
    """WP-PROV2 step 2c: the run's one s1.  From the file named by WPPROV_S1 (prov/s1file.py: its .sha256, id, the value's
    four forms and its H run checked), else the dump's k_s1 (refused in a pure store run).  The value is printed exactly
    and recorded in S1INFO; an s1 above the dump's HMAX (whose letters then do not cover it) is refused (exit 3)."""
    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(HERE, '..', '..', 'prov')))
    import s1file
    pure = bool(os.environ.get('WPPROV_STORE')) and os.environ.get('WPPROV_PURE', '0') == '1'
    try:
        s1, info = s1file.for_consumer(name, CASE, st.scal('k_s1'), hmax=st.scal('w_HMAX'), pure=pure)
    except s1file.S1Refused as e:
        print('REFUSED %s' % e, flush=True); sys.exit(3)
    S1INFO.clear(); S1INFO.update(info)
    return s1


def aleph_providers(st, cs):'''

EDITS = {
    'wpf/wpfrun.py': ('708dc04bc8179787e89485162629f7c5', [
        ("OUT = os.path.join(HERE, 'out')",
         "OUT = os.environ.get('WPF_OUT') or os.path.join(HERE, 'out')     # WP-PROV2: a pass's own directory (never overwrite)"),
        ("\n\ndef aleph_providers(st, cs):", S1HELPER),
        ("xq = 1.0 - 1.0 / st.scal('x_fx'); s1 = st.scal('k_s1')",
         "xq = 1.0 - 1.0 / st.scal('x_fx'); s1 = s1_of_run(st, 'F')"),
        ("""        s1=EP2.Provider('s1', 'FLOAT', "the evaluator's s1 at the record leaf (k_s1; its letters use HMAX >= s1)", scalar=(s1, s1)),""",
         """        s1=EP2.Provider('s1', 'FLOAT', "s1 %s from %s (the evaluator's letters use HMAX >= s1)" % (S1INFO['s1'], S1INFO['path'] or 'the dump (k_s1)'), scalar=(s1, s1)),"""),
        ("    SEED, DOM = int(sys.argv[1]), sys.argv[2]\n    T0 = time.time(); C0 = time.process_time()",
         "    global CASE\n    SEED, DOM = int(sys.argv[1]), sys.argv[2]\n    CASE = (SEED, DOM)\n    T0 = time.time(); C0 = time.process_time()"),
        ("xpsiq=prov['xpsiq'].up(), stub_map_ok=map_ok,",
         "xpsiq=prov['xpsiq'].up(), stub_map_ok=map_ok, s1_exact=S1INFO['s1'], s1_hex=S1INFO['s1_hex'], s1_used=dict(S1INFO),"),
    ]),
    'wl2/wpfrun.py': ('37f736d7362a2b415301961acc6ee113', [
        ("OUT = os.path.join(HERE, 'out')",
         "OUT = os.environ.get('WPF_OUT') or os.path.join(HERE, 'out')     # WP-PROV2: a pass's own directory (never overwrite)"),
        ("\n\ndef aleph_providers(st, cs):", S1HELPER),
        ("xq = 1.0 - 1.0 / st.scal('x_fx'); s1 = st.scal('k_s1')",
         "xq = 1.0 - 1.0 / st.scal('x_fx'); s1 = s1_of_run(st, 'W-L2')"),
        ("""        s1=EP2.Provider('s1', 'FLOAT', "the evaluator's s1 at the record leaf (k_s1; its letters use HMAX >= s1)", scalar=(s1, s1)),""",
         """        s1=EP2.Provider('s1', 'FLOAT', "s1 %s from %s (the evaluator's letters use HMAX >= s1)" % (S1INFO['s1'], S1INFO['path'] or 'the dump (k_s1)'), scalar=(s1, s1)),"""),
    ]),
    'wl2/wdproved.py': ('2d0d9f3e7982597d787f7cb2126f72d7', [
        ("    s1 = st.scal('k_s1') if L['s1'] is None else L['s1']\n",
         "    s1 = st.scal('k_s1') if L['s1'] is None else L['s1']\n"
         "    if WR.S1INFO.get('path'):                       # WP-PROV2 step 2c: an s1 file overrides every leaf's s1, said so\n"
         "        log('leaf %s: its own s1 %r replaced by the s1 file\\'s %s (%s)' % (leaf, s1, WR.S1INFO['s1'], WR.S1INFO['s1_repr']))\n"
         "        s1 = float(WR.S1INFO['s1_repr'])\n"),
    ]),
    'wl2/wdrun2.py': ('4cd247735c55bb13778f2757bcf37028', [
        ("    SEED, DOM = int(os.environ.get('WD_SEED', '1')), 'A'\n    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])",
         "    SEED, DOM = int(os.environ.get('WD_SEED', '1')), 'A'\n    WR.CASE = (SEED, DOM)\n    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])"),
        ("        cache = os.path.join(WR.OUT, 'build_s%d_%s_%s.pkl' % (SEED, DOM, btag))\n",
         "        cache = os.path.join(WR.OUT, 'build_s%d_%s_%s.pkl' % (SEED, DOM, btag))\n"
         "        # WP-PROV2: the cached build holds cover values formed with the stub's letters and the dump's s1, and its tag\n"
         "        # names neither: a store run, an s1 other than the dump's, or WD_NOCACHE=1 builds afresh and keeps no cache\n"
         "        nocache = (os.environ.get('WD_NOCACHE') == '1' or bool(os.environ.get('WPPROV_STORE'))\n"
         "                   or not WR.S1INFO.get('equal_to_dump', True))\n"
         "        if nocache:\n"
         "            log('build: fresh, no cache (%s)' % ('store run' if os.environ.get('WPPROV_STORE') else\n"
         "                'WD_NOCACHE' if os.environ.get('WD_NOCACHE') == '1' else 's1 not the dump\\'s'))\n"
         "            cache = None\n"),
        ("        built = not os.path.exists(cache)\n",
         "        built = cache is None or not os.path.exists(cache)\n"),
        ("                   cell_part=(q['log10W'] - nres['log10W_nodes']) if nres and 'log10W_nodes' in nres else None, ref=refs, points=pres, deep=dq, final_covq=fq)",
         "                   cell_part=(q['log10W'] - nres['log10W_nodes']) if nres and 'log10W_nodes' in nres else None, ref=refs, points=pres, deep=dq, final_covq=fq,\n"
         "                   s1_used=dict(WR.S1INFO), store=os.environ.get('WPPROV_STORE'), store_pure=os.environ.get('WPPROV_PURE', '0') == '1',\n"
         "                   store_account=(json.loads(json.dumps(dict(served=WR.WPPROV['letters'].served, fell_back=WR.WPPROV['letters'].fell,\n"
         "                                                             refusals=WR.WPPROV['letters'].refusals), default=str)) if 'letters' in WR.WPPROV else None))"),
    ]),
    'wpp/wpp_e2e.py': ('2255cebf9f4827847ec143d04f19229d', [
        ("def run(wfn, sfn, Ks=(50, 200), mode='E', do_rw=True):\n    Dw = WV.load(wfn); Ds = V.load(sfn)\n    cs = WV.case_of(wfn); c = WV.CASES[cs]\n",
         "def s1_check(Dw, Ds, cs):\n"
         "    \"\"\"WP-PROV2 step 2c: G forms nothing with s1 itself; s1 enters only through SLAB-G's dump (and the evaluator's).  With\n"
         "    an s1 file (WPPROV_S1) every dump's k_s1 must equal the file's s1 exactly, else G is refused (exit 3): it needs\n"
         "    SLAB-G's dump at that s1.  Without one, the dump's k_s1 is used and said so (refused in a pure store run).\"\"\"\n"
         "    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'prov')))\n"
         "    import s1file\n"
         "    ks = [('sgdump', float(Ds['k_s1']))] + ([('wppdump', float(Dw['k_s1']))] if 'k_s1' in Dw else [])\n"
         "    pure = bool(os.environ.get('WPPROV_STORE')) and os.environ.get('WPPROV_PURE', '0') == '1'\n"
         "    try:\n"
         "        s1, info = s1file.for_consumer('G', (cs[0], {'-2.0': 'A', '-1.1': 'S'}[cs[1]]), ks[0][1], pure=pure)\n"
         "    except s1file.S1Refused as e:\n"
         "        print('REFUSED %s' % e, flush=True); sys.exit(3)\n"
         "    bad = [(n, k) for n, k in ks if Fr(k) != Fr(s1)]\n"
         "    if bad:\n"
         "        print('REFUSED G needs SLAB-G\\'s dump at s1 %s (%r): %s' % (info['s1'], s1, ', '.join('the %s has k_s1 %r' % b for b in bad)), flush=True)\n"
         "        sys.exit(3)\n"
         "    info['dumps_k_s1'] = dict((n, repr(k)) for n, k in ks)\n"
         "    return info\n\n\n"
         "def run(wfn, sfn, Ks=(50, 200), mode='E', do_rw=True):\n    Dw = WV.load(wfn); Ds = V.load(sfn)\n    cs = WV.case_of(wfn); c = WV.CASES[cs]\n"
         "    s1info = s1_check(Dw, Ds, cs)\n"),
        ("    out = dict(case=c['name'], wppdump=wfn, sgdump=sfn, mode=mode, grid=list(st['sh']), steps=[])",
         "    out = dict(case=c['name'], wppdump=wfn, sgdump=sfn, mode=mode, grid=list(st['sh']), steps=[], s1_used=s1info,\n"
         "               store=os.environ.get('WPPROV_STORE'), store_pure=os.environ.get('WPPROV_PURE', '0') == '1')"),
        ("    print(json.dumps(o, indent=1, default=str))",
         "    print(json.dumps(o, indent=1, default=str))\n"
         "    if os.environ.get('WPP_OUT'):                          # WP-PROV2 (m5): G's result as a file, which drun hashes\n"
         "        tmp = os.environ['WPP_OUT'] + '.tmp'\n"
         "        json.dump(o, open(tmp, 'w'), indent=1, default=str); os.replace(tmp, os.environ['WPP_OUT'])"),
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
