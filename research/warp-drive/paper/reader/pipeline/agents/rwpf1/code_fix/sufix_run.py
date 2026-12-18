"""sufix_run.py (WP-F1): run a provider's wpfrun.py main unchanged with s_u taken from a frozen choice file.

usage: sufix_run.py CHOICE.json SHA256 PATH/TO/wpfrun.py [wpfrun args...]

The choice file (sufix.write: canonical JSON, CHOICE.json.sha256 beside it) is loaded only if its sha256 equals SHA256
and the .sha256 file; sufix.install then patches portrun.EntryPi3._scan (returns the choice instead of scanning) and
_u1 (the weight u1 = s_u(p) (...)^1/2, per cell for the continuous form, PORT-B's own code for a constant).  Nothing is
scanned, so u1 is fixed before any constant is evaluated (lem:tl5-hfxi-choices 87:10307).  wpfrun's output records su2
(the nominal value); the spec and its sha256 are printed first, so the run's log carries them.
R-WP-F1: the hook is
removed on exit (also on an exception), the run is checked to have taken the choice, and the output JSON records the
choice and its sha256 (so a drun digest of the output binds the choice).  wpfrun.py only; W-L2 is not hooked."""
import sys, os, json, runpy, importlib.util, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sufix as SX


def main(a):
    if len(a) < 3:
        print(__doc__); return 2
    choice, sha, wpfrun = a[0], a[1], os.path.abspath(a[2])
    side = open(choice + '.sha256').read().split()[0]
    if side != sha:
        print('REFUSED: %s.sha256 says %s, the run names %s' % (choice, side, sha)); return 3
    spec = SX.load(choice, sha)
    # R-WP-F1: only F's wpfrun.py is hooked.  W-L2's wdrun2.py imports wpfrun itself and would be loaded here as
    # 'wpfrun' (a self-import); W-L2 is not hooked by this runner, so its W is at its own s_u and is a check only.
    if os.path.basename(wpfrun) != 'wpfrun.py':
        print('REFUSED: sufix_run hooks wpfrun.py only, not %s' % os.path.basename(wpfrun)); return 4
    d = os.path.dirname(wpfrun)
    sys.path.insert(0, d)
    spec_ = importlib.util.spec_from_file_location('wpfrun', wpfrun)
    WR = importlib.util.module_from_spec(spec_); sys.modules['wpfrun'] = WR
    spec_.loader.exec_module(WR)
    out_dir = getattr(WR, 'OUT', None)
    if not out_dir or not os.path.isabs(out_dir):
        print('REFUSED: the wpfrun module has no absolute OUT (%r)' % (out_dir,)); return 5
    calls = [0]
    with SX.installed(spec, WR.PR):
        scan_p = WR.PR.EntryPi3._scan
        def _scan_counted(self, I, kd_u, e7):
            calls[0] += 1
            return scan_p(self, I, kd_u, e7)
        _scan_counted._sufix = True
        WR.PR.EntryPi3._scan = _scan_counted
        print('SUFIX choice %s sha256 %s: %s' % (os.path.abspath(choice), sha, json.dumps(spec.info())), flush=True)
        sys.argv = [wpfrun] + a[3:]
        WR.main()
    # the run must have taken the choice: the hook was called, and the output records the nominal s_u
    seed, dom = getattr(WR, 'CASE', None) or (int(a[3]), a[4])     # the patched wpfrun sets CASE; the frozen one does not
    oj = os.path.join(out_dir, 'wpfrun_s%d_%s.json' % (seed, dom))
    res = json.load(open(oj))
    if calls[0] < 1 or float(res['su2']) != float(spec.nominal):
        print('FAILED: hook calls %d, output su2 %r, choice nominal %r' % (calls[0], res.get('su2'), spec.nominal)); return 6
    if 'sufix' in res:
        print('FAILED: %s already carries a sufix record' % oj); return 7
    # the output carries the choice (drun hashes it after this process ends, so H's binding covers the choice)
    md5 = lambda f: hashlib.md5(open(f, 'rb').read()).hexdigest()
    res['sufix'] = dict(choice=os.path.abspath(choice), choice_sha256=sha, spec=spec.info(), hook_calls=calls[0],
                        sufix_md5=md5(SX.__file__), sufix_run_md5=md5(os.path.abspath(__file__)))
    tmp = oj + '.tmp'
    json.dump(res, open(tmp, 'w'), indent=1, default=float); os.replace(tmp, oj)
    print('SUFIX done: choice sha256 %s, nominal s_u %r, hook calls %d, recorded in %s' % (sha, spec.nominal, calls[0], oj),
          flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
