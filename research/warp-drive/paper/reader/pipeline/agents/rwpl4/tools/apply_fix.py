"""R-WP-L4: the four fixes to WP-L4's patched wpd.py (0f8a467e), as exact replacements; each old string occurs once."""
import sys
fn = sys.argv[1]
t = open(fn).read()
E = []
# fix 1: verify counts pending Lambda_4 records and unwritten C_f elements as problems once DONE.json exists
E.append(("    l4ok = l4pend = 0; l4cache = {}\n",
          "    l4ok = l4pend = 0; l4cache = {}; wmiss = 0          # R-WP-L4: WP-L4 records not yet written\n"))
E.append(("            print('cf element (%d,%d): not written' % (i, j)); continue\n",
          "            print('cf element (%d,%d): not written' % (i, j)); wmiss += 1; continue\n"))
E.append(("    done = os.path.exists(os.path.join(run, 'DONE.json'))\n    if missing:\n",
          "    done = os.path.exists(os.path.join(run, 'DONE.json'))\n"
          "    wmiss += l4pend\n"
          "    if wmiss:                         # R-WP-L4: as G^rho elements are, once the letters are DONE\n"
          "        print('%d Lambda_4 records or C_f elements not written' % wmiss)\n"
          "        if done:\n"
          "            print('  DONE.json is present and Lambda_4 or C_f is enabled, so they are problems (finish packs nothing '\n"
          "                  'until the L4 and CF jobs are done)'); bad += wmiss\n"
          "    if missing:\n"))
# fix 2: mu held to the case mu of k3b.CASES (k3b.py is in the engine set config.json pins)
E.append(("    if m.get('phic', 'adopted') != cfg['cf'].get('phic', 'adopted'):\n",
          "    if cfg.get('case') and Fraction(m['mu']) < Fraction(case_mu(cfg)):     # R-WP-L4: against the case, not the run's own field\n"
          "        return 'mu %r is below the case mu %s of k3b.CASES' % (m['mu'], case_mu(cfg))\n"
          "    if m.get('phic', 'adopted') != cfg['cf'].get('phic', 'adopted'):\n"))
E.append(("        cfg['cf'] = dict(mu=a.cf_mu or case_mu(cfg), kmax=4,",
          "        from fractions import Fraction\n"
          "        if a.cf_mu and Fraction(a.cf_mu) < Fraction(case_mu(cfg)):           # R-WP-L4: G^Phi at a smaller mu is no bound\n"
          "            raise SystemExit('--cf-mu %s is below the case mu %s of k3b.CASES' % (a.cf_mu, case_mu(cfg)))\n"
          "        cfg['cf'] = dict(mu=a.cf_mu or case_mu(cfg), kmax=4,"))
E.append(("    for (i, j) in cf_elements(cfg):\n        fn = os.path.join(run, 'store', 'cf', 'el_%d_%d.npz' % (i, j))\n        if not os.path.exists(fn):\n",
          "    if cf_elements(cfg) and cfg['cf']['mu'] != case_mu(cfg):\n"
          "        print('cf: the run\\'s mu %s is not the case mu %s of k3b.CASES (an override; a record below the case mu fails)' % (\n"
          "            cfg['cf']['mu'], case_mu(cfg)))\n"
          "    for (i, j) in cf_elements(cfg):\n        fn = os.path.join(run, 'store', 'cf', 'el_%d_%d.npz' % (i, j))\n        if not os.path.exists(fn):\n"))
# fix 3: letters6.py's md5 recorded at enable, held by the l4 job and by verify
E.append(("        cfg['l4'] = dict(levels=lv, batch=int(a.l4_batch), N=6, words='only4', mock=bool(getattr(a, 'l4_mock', False)),\n",
          "        cfg['l4'] = dict(levels=lv, batch=int(a.l4_batch), N=6, words='only4', mock=bool(getattr(a, 'l4_mock', False)),\n"
          "                         letters6_md5=md5f(os.path.join(L4DIR, 'letters6.py')),       # R-WP-L4: held by l4 and verify\n"))
E.append(("    elif comp:\n        eng_now = engine_md5s()             # as R-WP-D's work: the letters' engine, wpd.py itself excepted\n",
          "    elif comp:\n"
          "        l6 = md5f(os.path.join(L4DIR, 'letters6.py'))\n"
          "        if L4.get('letters6_md5') and l6 != L4['letters6_md5']:                   # R-WP-L4\n"
          "            sys.exit('l4/letters6.py has md5 %s, enable recorded %s' % (l6, L4['letters6_md5']))\n"
          "        eng_now = engine_md5s()             # as R-WP-D's work: the letters' engine, wpd.py itself excepted\n"))
E.append(("    if not np.array_equal(E['L4'], np.maximum(Z['L3'], E['L4x'])):\n",
          "    if cfg['l4'].get('letters6_md5') and m['computed'] and m.get('letters6_md5') != cfg['l4']['letters6_md5']:   # R-WP-L4\n"
          "        return 'computed by letters6 %s, the run names %s' % (m.get('letters6_md5'), cfg['l4']['letters6_md5'])\n"
          "    if not np.array_equal(E['L4'], np.maximum(Z['L3'], E['L4x'])):\n"))
# fix 4: a CF job refuses the switches that change phic's or prodbg's numbers, and the record names the environment it ran in
E.append(("        if cf.get('phic') == 'fast':\n            load_phic_fast(cf['phic_md5'], s2batch=cf.get('s2batch'))\n",
          "        envs = sorted(k for k in os.environ if k.startswith('PHIC_') or k.startswith('PRODBG_'))   # R-WP-L4\n"
          "        if envs:\n"
          "            raise SystemExit('the environment sets %s, which change phic\\'s or prodbg\\'s numbers: unset them for a CF job' % envs)\n"
          "        if cf.get('phic') == 'fast':\n            load_phic_fast(cf['phic_md5'], s2batch=cf.get('s2batch'))\n"))
# selftest: one check per fix, each with its negative control
E.append(("        nb5 == 0 and nb4 > 0 and 'computed False' in o4)\n",
          "        nb5 == 0 and nb4 > 0 and 'computed False' in o4)\n"
          "    # R-WP-L4 fix 1: a pending record is a problem once DONE.json exists (finish then packs nothing); fix 3: letters6's md5\n"
          "    c4 = cfg_load(run); c4['l4']['levels'] = [0]; atomic_write_bytes(os.path.join(run, 'config.json'), json.dumps(c4).encode())\n"
          "    keep = open(f1, 'rb').read(); keep_s = open(f1 + '.sha256', 'rb').read(); os.remove(f1); os.remove(f1 + '.sha256')\n"
          "    nb6, o6 = quiet(cmd_verify, A(run=run))\n"
          "    dj = os.path.join(run, 'DONE.json'); kd = open(dj, 'rb').read(); os.remove(dj)\n"
          "    nb7, o7 = quiet(cmd_verify, A(run=run))\n"
          "    atomic_write_bytes(dj, kd); open(f1, 'wb').write(keep); open(f1 + '.sha256', 'wb').write(keep_s)\n"
          "    nb8, o8 = quiet(cmd_verify, A(run=run))\n"
          "    chk('R-WP-L4: with DONE.json present a pending Lambda_4 record is a problem for verify (%d); negative controls: without '\n"
          "        'DONE.json it is not (%d), and with every record written verify passes (%d)' % (nb6, nb7, nb8),\n"
          "        nb6 > 0 and 'not written' in o6 and nb7 == 0 and nb8 == 0)\n"
          "    f0 = l4_name(run, 0, 0); E0d = dict(np.load(f0)); m0 = json.loads(str(E0d['meta']))\n"
          "    E0b = dict(E0d); E0b['meta'] = np.array(json.dumps(dict(m0, letters6_md5='0' * 32))); atomic_savez(f0, **E0b)\n"
          "    nb9, o9 = quiet(cmd_verify, A(run=run))\n"
          "    atomic_savez(f0, **E0d)\n"
          "    chk('R-WP-L4: enable records letters6.py\\'s md5 (%s) and verify holds each computed record to it; negative control: a '\n"
          "        'record naming another md5 fails' % cfg_load(run)['l4'].get('letters6_md5'),\n"
          "        cfg_load(run)['l4'].get('letters6_md5') == md5f(os.path.join(L4DIR, 'letters6.py')) and nb9 > 0 and 'letters6' in o9\n"
          "        and quiet(cmd_verify, A(run=run))[0] == 0)\n"))
E.append(("        'not at or above' in s1 and 'kmax' in s2)\n",
          "        'not at or above' in s1 and 'kmax' in s2)\n"
          "    # R-WP-L4 fix 2: mu against the case mu of k3b.CASES, not only against the run's own field\n"
          "    from types import SimpleNamespace as _SN\n"
          "    fmu = os.path.join(run5, 'store', 'cf', 'mu_test.npz')\n"
          "    for dec in ('1e-7', '1e-5'):\n"
          "        Zm = dict(Zc); Zm['meta'] = np.array(json.dumps(dict(mc, mu=mu_up(dec), mu_decimal=dec))); atomic_savez(fmu, **Zm)\n"
          "        if dec == '1e-7':\n"
          "            s5 = check_cf(dict(cfg5, cf=dict(cfg5['cf'], mu=dec)), fmu)\n"
          "        else:\n"
          "            s6 = check_cf(dict(cfg5, cf=dict(cfg5['cf'], mu=dec)), fmu)\n"
          "    os.remove(fmu); os.remove(fmu + '.sha256')\n"
          "    try:\n"
          "        apply_enable(dict(cfg5, cf=None), _SN(l4='', cf=True, cf_mu='1e-7', cf_batch=2, cf_slice=8, cf_grid='', cf_phic='adopted'))\n"
          "        r7 = False\n"
          "    except SystemExit:\n"
          "        r7 = True\n"
          "    chk('R-WP-L4: a C_f record at mu 1e-7 in a 1S run whose cf mu was overridden to 1e-7 fails check_cf (%s), and enable '\n"
          "        'refuses that override; negative control: a record at 1e-5, above the case mu (a bound, looser), passes' % s5,\n"
          "        'below the case mu' in s5 and r7 and s6 == '')\n"))
for old, new in E:
    n = t.count(old)
    assert n == 1, (n, old[:80])
    t = t.replace(old, new)
open(fn, 'w').write(t)
print('applied %d replacements' % len(E))
