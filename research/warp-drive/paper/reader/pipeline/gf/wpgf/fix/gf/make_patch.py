"""WP-GF: apply the fix's hooks to a wpd.py (v1, md5 1477e3e6, or WP-L4's c0bb1c5a); each anchor must occur exactly once.
usage: make_patch.py SRC_WPD OUT_WPD GFFIX GPHI_GF
The hooks: gf_install() puts gf/gffix.py's cell_jets in every production job of the process (letters chunks, the l4 job,
the C_f job, an addq extra), pinned by md5 so that wpd.py's own md5 (recorded as wpd_md5 in each chunk) names the fix; the chunk and
C_f records carry gf_md5; cmd_gphi of a production run is gf/gphi_gf.py's run_element (the fixed blend, its own
checkpoint seeded from the original's residue-free batches, halving and splitting); cmd_cf wraps phic.gphi_cells in
gphi_gf.Robust.  Nothing else changes."""
import sys, hashlib


def md5f(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def main():
    src, out, gffix, gphigf = sys.argv[1:5]
    s = open(src).read()
    m_fix, m_drv = md5f(gffix), md5f(gphigf)
    reps = []
    anchor = "TIMING = []          # per letters call: cells, CPU-s, wall-s of the jets and of the whole call\n"
    reps.append((anchor, anchor + '''
# WP-GF: production's g-hat with the partition-of-unity weights taken exactly zero where they are identically zero on a
# cell (gf/gffix.py), and G^Phi elements completed by gf/gphi_gf.py.  Both pinned here by md5, so this file's md5 (each
# chunk's wpd_md5) names them; each record carries gf_md5.  Report: reader/reports/WP-GF.md.
GF_DIR = os.path.join(HERE, 'gf')
GF_MD5 = {'gffix.py': '%s', 'gphi_gf.py': '%s'}
GF_STATE = {}


def gf_load(name):
    fn = os.path.join(GF_DIR, name)
    got = md5f(fn)                   # a production job never runs without the fix: a missing file is an error
    if got != GF_MD5[name]:
        raise SystemExit('gf/%%s has md5 %%s; wpd.py pins %%s' %% (name, got, GF_MD5[name]))
    if GF_DIR not in sys.path:
        sys.path.insert(0, GF_DIR)
    return __import__(name[:-3])


def gf_install(cfg):
    """the fixed cell_jets in this process (production runs; not mock); returns gffix's md5 for the record"""
    if cfg.get('mock') or cfg.get('mode') != 'prod':
        return None
    GF = gf_load('gffix.py')
    GF.install('all')
    GF_STATE['md5'] = GF_MD5['gffix.py']
    return GF_STATE['md5']
''' % (m_fix, m_drv)))
    # cmd_work: install after the order is set; the record names the fix
    reps.append(("        TK.set_order(cfg['K'])\n    D = domain(cfg)\n    P = load_level(run, lev)\n",
                 "        TK.set_order(cfg['K'])\n    gf_install(cfg)                                     # WP-GF\n"
                 "    D = domain(cfg)\n    P = load_level(run, lev)\n"))
    reps.append(("                wpd_md5=eng_now.get('wpd.py'))\n",
                 "                wpd_md5=eng_now.get('wpd.py'), gf_md5=GF_STATE.get('md5'))\n"))
    # cmd_gphi (not the pilot): the fixed element
    a_g = ("    out = os.path.join(run, 'store', 'gphi', 'el_%d_%d.npz' % (i, j))\n    if complete(out):\n"
           "        print('gphi element (%d,%d) already complete' % (i, j)); return\n    watchdog(MEMLIM, 'gphi (%d,%d)' % (i, j))\n")
    reps.append((a_g, a_g + "    if cfg.get('mode') == 'prod' and not cfg.get('mock'):         # WP-GF\n"
                       "        gf_install(cfg); gf_load('gphi_gf.py').run_element(run, i, j); return\n"))
    # cmd_addq: an extra's FUNC computes g-hat's jets through bg.cell_jets (cplmod: cpl.py -> cells3.cell_jets_tmk_shared
    # -> prodbg's dispatcher), so the fixed blend is installed there too, after domain() has imported prodbg
    reps.append(("    D = domain(cfg); n = 0; c0 = time.process_time()\n",
                 "    D = domain(cfg); n = 0; c0 = time.process_time()\n    gf_install(cfg)                                     # WP-GF\n"))
    reps.append(("module_md5=md5, background=cfg['background'],", "module_md5=md5, gf_md5=GF_STATE.get('md5'), background=cfg['background'],"))
    if 'def cmd_l4(' in s:
        reps.append(("        TK.set_order(cfg['K'])\n        D = domain(cfg)\n        if D.digest() != cfg['background']:\n"
                     "            sys.exit('background digest %s differs from the run\\'s %s' % (D.digest(), cfg['background']))\n"
                     "        assert np.all(el == el[0]), 'a chunk spans two elements'\n",
                     "        TK.set_order(cfg['K'])\n        gf_install(cfg)                                 # WP-GF\n"
                     "        D = domain(cfg)\n        if D.digest() != cfg['background']:\n"
                     "            sys.exit('background digest %s differs from the run\\'s %s' % (D.digest(), cfg['background']))\n"
                     "        assert np.all(el == el[0]), 'a chunk spans two elements'\n"))
        reps.append(("                written=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), msgs=msgs, timing=TIMING)\n"
                     "    arr['meta'] = np.array(json.dumps(meta))\n    atomic_savez(out, **arr)\n    line = '%s l4 ",
                     "                written=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), msgs=msgs, timing=TIMING,\n"
                     "                gf_md5=GF_STATE.get('md5'))\n"
                     "    arr['meta'] = np.array(json.dumps(meta))\n    atomic_savez(out, **arr)\n    line = '%s l4 "))
    if 'def cmd_cf(' in s:
        reps.append(("        gep = PB.gphi_element_prod; up6 = PB.up6\n",
                     "        gep = PB.gphi_element_prod; up6 = PB.up6\n"
                     "        gf_install(cfg); PB.PH.gphi_cells = gf_load('gphi_gf.py').Robust(PB.PH.gphi_cells, 2)   # WP-GF\n"))
        reps.append(("                background=cfg['background'], engine=engine_md5s(), cpu_s_total=r['cpu'], cpu_s_session=time.process_time() - c0,\n",
                     "                background=cfg['background'], engine=engine_md5s(), gf_md5=GF_STATE.get('md5'), cpu_s_total=r['cpu'],\n"
                     "                cpu_s_session=time.process_time() - c0,\n"))
    for old, new in reps:
        n = s.count(old)
        if n != 1:
            raise SystemExit('anchor occurs %d times: %r' % (n, old[:120]))
        s = s.replace(old, new)
    open(out, 'w').write(s)
    print('%s -> %s: %d hooks; gffix %s, gphi_gf %s; out md5 %s' % (src, out, len(reps), m_fix, m_drv, md5f(out)))


if __name__ == '__main__':
    main()
