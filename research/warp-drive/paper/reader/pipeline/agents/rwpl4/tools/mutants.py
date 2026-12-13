"""R-WP-L4: one-line mutants of the patched wpd.py / letters6.py, each run through `wpd.py selftest` in its own copy."""
import os, shutil, subprocess, sys, re
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = S + '/rwpl4/ptest/wpdp'
MUT = [
    ('safe4_one', 'l4/letters6.py', 'SAFE4 = 1 + 4e-12', 'SAFE4 = 1.0'),
    ('safe4_below', 'l4/letters6.py', 'SAFE4 = 1 + 4e-12', 'SAFE4 = 1 - 1e-12'),
    ('l4_no_parent_min', 'wpd.py', "        arr[q] = np.minimum(raw[q], par[q])", "        arr[q] = raw[q]"),
    ('l4_L4_is_L4x', 'wpd.py', "    arr['L4'] = np.maximum(Z['L3'], arr['L4x'])", "    arr['L4'] = arr['L4x']"),
    ('l4_raw_parent_when_computed', 'wpd.py', "        arr[q] = np.minimum(raw[q], par[q])", "        arr[q] = np.minimum(raw[q], par[q]) * 0.999"),
    ('mu_up_no_round', 'wpd.py', "        f = float(np.nextafter(f, np.inf))", "        pass"),
    ('check_cf_no_mu', 'wpd.py', "    if m['mu_decimal'] != cfg['cf']['mu'] or Fraction(m['mu']) < Fraction(cfg['cf']['mu']):", "    if False:"),
    ('check_l4_no_parent', 'wpd.py', "            if not np.all(E[q][msk] <= pv[q][pi]):", "            if False:"),
    ('gate_always', 'wpd.py', "    return (cfg.get(kind) or {}).get('when', 'done') == 'idle' or bool(ldone)", "    return True"),
    ('next_l4_no_parent_wait', 'wpd.py', "                if lev > 0 and not l4_parents_ready(run, P, P['chunk'] == c, cache):", "                if False:"),
    ('cf_nan_kept', 'wpd.py', "        arr['Gw_%d' % k] = np.array(gw if np.isfinite(gw) else np.inf)", "        arr['Gw_%d' % k] = np.array(gw)"),
    ('real_level_no_inf', 'l4/letters6.py', "    out[bad] = np.inf", "    pass"),
    ('check_l4_no_L4max', 'wpd.py', "    if not np.array_equal(E['L4'], np.maximum(Z['L3'], E['L4x'])):", "    if False:"),
]
only = sys.argv[1:]
for name, f, old, new in MUT:
    if only and name not in only:
        continue
    d = os.path.join(S, 'rwpl4', 'mut', name)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(SRC, d, ignore=shutil.ignore_patterns('wpdst_*', '__pycache__'))
    p = os.path.join(d, f); t = open(p).read()
    assert t.count(old) == 1, (name, t.count(old))
    open(p, 'w').write(t.replace(old, new))
    r = subprocess.run([sys.executable, os.path.join(d, 'wpd.py'), 'selftest'], capture_output=True, text=True, timeout=900)
    out = r.stdout + r.stderr
    fails = [l.strip() for l in out.splitlines() if l.strip().startswith('FAIL')]
    last = [l for l in out.splitlines() if l.strip()][-1:] 
    tb = 'Traceback' in out
    print('%-28s rc %d  FAIL %d  %s  %s' % (name, r.returncode, len(fails), 'TRACEBACK' if tb else '', (fails[0][:110] if fails else last[0][:110] if last else '')), flush=True)
    shutil.rmtree(d, ignore_errors=True)
