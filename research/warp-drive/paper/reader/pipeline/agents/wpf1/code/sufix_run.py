"""sufix_run.py (WP-F1): run a provider's wpfrun.py main unchanged with s_u taken from a frozen choice file.

usage: sufix_run.py CHOICE.json SHA256 PATH/TO/wpfrun.py [wpfrun args...]

The choice file (sufix.write: canonical JSON, CHOICE.json.sha256 beside it) is loaded only if its sha256 equals SHA256
and the .sha256 file; sufix.install then patches portrun.EntryPi3._scan (returns the choice instead of scanning) and
_u1 (the weight u1 = s_u(p) (...)^1/2, per cell for the continuous form, PORT-B's own code for a constant).  Nothing is
scanned, so u1 is fixed before any constant is evaluated (lem:tl5-hfxi-choices 87:10307).  wpfrun's output records su2
(the nominal value); the spec and its sha256 are printed first, so the run's log carries them."""
import sys, os, json, runpy, importlib.util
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
    d = os.path.dirname(wpfrun)
    sys.path.insert(0, d)
    spec_ = importlib.util.spec_from_file_location('wpfrun', wpfrun)
    WR = importlib.util.module_from_spec(spec_); sys.modules['wpfrun'] = WR
    spec_.loader.exec_module(WR)
    SX.install(spec, WR.PR)
    print('SUFIX choice %s sha256 %s: %s' % (os.path.abspath(choice), sha, json.dumps(spec.info())), flush=True)
    sys.argv = [wpfrun] + a[3:]
    WR.main()
    print('SUFIX done: choice sha256 %s, nominal s_u %r' % (sha, spec.nominal), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
