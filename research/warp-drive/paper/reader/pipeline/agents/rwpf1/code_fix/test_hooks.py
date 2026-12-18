"""test_hooks.py (R-WP-F1): the s_u hook without a provider.  A fake PORT-B module and a fake wpfrun.py stand in for the
real ones; checks install/uninstall restore, the foreign-patch and subclass refusals, the context manager on an
exception, and sufix_run end to end (choice taken, recorded in the output, refusals).  Writes only under a temporary
directory inside HTEST (default: this directory's ../out/tmp_hooks), removed at the end."""
import os, sys, json, types, subprocess, tempfile, shutil, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sufix as SX

FAKEPR = '''
class EntryPi3:
    def _u1(self, I, kd, su): return ("orig_u1", su)
    def _scan(self, I, kd_u, e7): return 0.5
'''
FAKEWR = '''
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fakepr as PR
OUT = os.environ["WPF_OUT"]
def main():
    seed, dom = int(sys.argv[1]), sys.argv[2]
    su2 = PR.EntryPi3()._scan(None, None, None)
    os.makedirs(OUT, exist_ok=True)
    json.dump(dict(case=[seed, dom], su2=su2), open(os.path.join(OUT, "wpfrun_s%d_%s.json" % (seed, dom)), "w"), default=float)
'''

def main():
    base = os.environ.get('HTEST') or os.path.join(HERE, '..', 'out', 'tmp_hooks')
    os.makedirs(base, exist_ok=True)
    T = tempfile.mkdtemp(dir=base); out = {}
    try:
        open(os.path.join(T, 'fakepr.py'), 'w').write(FAKEPR); open(os.path.join(T, 'wpfrun.py'), 'w').write(FAKEWR)
        sys.path.insert(0, T); PR = importlib.import_module('fakepr')
        o_u1, o_scan = PR.EntryPi3._u1, PR.EntryPi3._scan
        spec = SX.from_dict(dict(form='const', value=0.125))
        sv = SX.install(spec, PR)
        out['installed'] = PR.EntryPi3()._scan(None, None, None) == 0.125 and PR.EntryPi3._u1 is not o_u1
        SX.uninstall(PR); out['restored'] = PR.EntryPi3._u1 is o_u1 and PR.EntryPi3._scan is o_scan
        # a foreign patch after a first install is refused
        PR.EntryPi3._scan = lambda self, I, kd_u, e7: 9.0
        try: SX.install(spec, PR); out['foreign_refused'] = False
        except RuntimeError: out['foreign_refused'] = True
        PR.EntryPi3._scan = o_scan
        # the context manager restores on an exception
        try:
            with SX.installed(spec, PR): raise KeyError('x')
        except KeyError: pass
        out['cm_restored'] = PR.EntryPi3._u1 is o_u1 and PR.EntryPi3._scan is o_scan
        # a subclass that overrides a hook point is refused
        class Sub(PR.EntryPi3):
            def _scan(self, I, kd_u, e7): return 7.0
        try: SX.install(spec, PR); out['subclass_refused'] = False
        except RuntimeError: out['subclass_refused'] = True
        del Sub
        import gc; gc.collect()
        # a module never installed on, whose method was replaced by another tool before us: refused
        PR2 = types.ModuleType('fakepr2'); exec(FAKEPR, PR2.__dict__)
        PR2.EntryPi3._scan = (lambda self, I, kd_u, e7: 3.0)
        PR2.EntryPi3._scan.__module__ = 'othertool'
        try: SX.install(spec, PR2); out['first_foreign_refused'] = False
        except RuntimeError: out['first_foreign_refused'] = True
        # sufix_run end to end on the fake wpfrun
        ch = os.path.join(T, 'su_choice.json'); sha = SX.write(dict(form='const', value=0.125), ch)
        env = dict(os.environ, WPF_OUT=os.path.join(T, 'F'), PYTHONDONTWRITEBYTECODE='1')
        run = lambda *a: subprocess.run([sys.executable, os.path.join(HERE, 'sufix_run.py')] + list(a), env=env,
                                        capture_output=True, text=True)
        r = run(ch, sha, os.path.join(T, 'wpfrun.py'), '1', 'A')
        res = json.load(open(os.path.join(T, 'F', 'wpfrun_s1_A.json')))
        out['run_rc'] = r.returncode
        out['run_took_choice'] = r.returncode == 0 and res['su2'] == 0.125 and res['sufix']['choice_sha256'] == sha
        r2 = run(ch, '0' * 64, os.path.join(T, 'wpfrun.py'), '1', 'A'); out['bad_sha_refused'] = r2.returncode == 3
        shutil.copy(os.path.join(T, 'wpfrun.py'), os.path.join(T, 'wdrun2.py'))
        r3 = run(ch, sha, os.path.join(T, 'wdrun2.py'), '1', 'A'); out['wdrun2_refused'] = r3.returncode == 4
        try: SX.write(dict(form='const', value=0.25), ch); out['write_existing_refused'] = False
        except ValueError: out['write_existing_refused'] = True
        try: SX.write(dict(form='const', value=0.25), '/dev/null'); out['write_devnull_refused'] = False
        except ValueError: out['write_devnull_refused'] = True
        out['pass'] = all(v for k, v in out.items() if k != 'run_rc')
    finally:
        shutil.rmtree(T)
    print(json.dumps(out, indent=1))
    return 0 if out.get('pass') else 1


if __name__ == '__main__':
    sys.exit(main())
