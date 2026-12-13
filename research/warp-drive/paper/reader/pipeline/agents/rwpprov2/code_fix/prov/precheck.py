"""WP-PROV2 (R-WP-PROV m6, M3): how did the run finish?  The run plan's step 1a, read only, before step 1.

Checks (every one read from the run's own files; nothing is written, no claim taken):
  done      DONE.json exists, parses, says complete: true and hot: 0 (wpd's cmd_refine writes complete = (nhot == 0);
            a DONE at maxlev with hot leaves says complete: false: the run stopped short, and the owner retols)
  log       refine.log's last line parses and is DONE.json without its 'complete' key (the record of the same REFINE);
            a later REFINE line (a new level written since DONE) or a missing log is NOT READY
  claims    no claim held (a directory under claims/<kind>/ that holds a file: a worker at work)
  stop      no STOP file (reported, not refused: the owner's)
  levels    the levels present (levels/Lnn.npz with a matching .sha256) and DONE's level is the last of them
  installs  the registered extras (config 'extras') include --need NAMES (default cpl,cpf2,ax) and L4 is enabled
            ('l4' in config) unless --no-l4.  Registered, not complete: cmd_addq registers an extra before it walks the
            levels, so the provider's check (step 1) is what shows every sidecar is there
  procs     R-WP-PROV2: no process names RUN in its command line (a worker.sh, a wpd.py next/work/refine/addq/retol,
            a wpd_run.sh): read from /proc, nothing signalled.  An addq takes no claim, so the claims test cannot see one
Two moments use it (R-WP-PROV2): K3-DEC section 7 step 1, before any install, as  precheck.py RUN --need '' --no-l4;
and after the post-passes, before the provider's step 1, with the defaults.
Exit 0 READY, 1 NOT READY (each reason printed), 2 usage.
usage: precheck.py RUN [--need cpl,cpf2,ax] [--no-l4] [--json OUT]  |  precheck.py selftest"""
import sys, os, json, glob, hashlib


def _sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def held_claims(run):
    """wpd.claim makes RUN/claims/NAME with a pid file; NAME is KIND/ITEM (Lnn/cNNNNN, l4_Lnn/cNNNNN, gphi/el_I_J,
    cf/el_I_J) or refine_Lnn at top level.  A held claim is such a directory that holds a file."""
    out = []
    cands = glob.glob(os.path.join(run, 'claims', '*', '*')) + glob.glob(os.path.join(run, 'claims', 'refine_*'))
    for d in sorted(cands):
        if os.path.isdir(d) and any(os.path.isfile(os.path.join(d, f)) for f in os.listdir(d)):
            out.append(os.path.relpath(d, run))
    return out


def run_procs(run):
    """processes (other than this one and its parents) one of whose arguments is RUN, its realpath, or a path under it"""
    out, me = [], os.getpid()
    skip = {me, os.getppid()}
    names = {os.path.abspath(run).rstrip('/'), os.path.realpath(run).rstrip('/')}
    for cf in glob.glob('/proc/[0-9]*/cmdline'):
        pid = int(cf.split('/')[2])
        if pid in skip:
            continue
        try:
            args = [a.decode('utf-8', 'replace') for a in open(cf, 'rb').read().split(b'\0') if a]
        except OSError:
            continue
        if any(a.rstrip('/') in names or any(a.startswith(n + '/') for n in names) for a in args):
            out.append('%d %s' % (pid, ' '.join(os.path.basename(a) if i < 2 else a for i, a in enumerate(args))[:160]))
    return out


def precheck(run, need=('cpl', 'cpf2', 'ax'), l4=True):
    run = os.path.abspath(run)
    why, info = [], {}
    fn = os.path.join(run, 'DONE.json')
    done = None
    if not os.path.exists(fn):
        why.append('no DONE.json: the run has not finished (workers may still be at work)')
    else:
        try:
            done = json.load(open(fn))
        except ValueError as e:
            why.append('DONE.json does not parse: %s' % e)
    if done is not None:
        info['done'] = done
        if done.get('complete') is not True:
            why.append('DONE.json says complete: %s (hot %s at level %s): the run stopped at maxlev short of the tolerance; '
                       'before the post-passes (K3-DEC section 7 steps 1 and 4) the owner runs wpd.py retol RUN thr '
                       '--maxlev N and the workers go on; once an addq has begun nothing is retolled: stop and ask the owner'
                       % (done.get('complete'), done.get('hot'), done.get('level')))
        if done.get('hot') != 0:
            why.append('DONE.json says hot: %s' % done.get('hot'))
    lg = os.path.join(run, 'refine.log')
    last = None
    if not os.path.exists(lg):
        why.append('no refine.log')
    else:
        lines = [x for x in open(lg).read().split('\n') if x.strip()]
        if not lines:
            why.append('refine.log is empty')
        else:
            try:
                last = json.loads(lines[-1])
            except ValueError as e:
                why.append('refine.log\'s last line does not parse: %s' % e)
            info['refine_log_last'] = last; info['refine_log_lines'] = len(lines)
    if done is not None and last is not None:
        d2 = {k: v for k, v in done.items() if k != 'complete'}
        if d2 != last:
            why.append('refine.log\'s last line is not DONE.json\'s REFINE (a later REFINE ran since DONE was written, or DONE '
                       'was replaced): last line %s' % json.dumps(last)[:200])
    hc = held_claims(run)
    info['claims_held'] = hc
    if hc:
        why.append('claims held (a worker at work): %s' % ', '.join(hc[:8]))
    info['stop_file'] = os.path.exists(os.path.join(run, 'STOP'))
    pr = run_procs(run)
    info['procs'] = pr
    if pr:
        why.append('a process names this run (a worker, an addq or another wpd command at work): %s' % '; '.join(pr[:4]))
    levs = []
    for p in sorted(glob.glob(os.path.join(run, 'levels', 'L[0-9][0-9].npz'))):
        rec = open(p + '.sha256').read().split() if os.path.exists(p + '.sha256') else []
        if not rec or rec[0] != _sha(p):
            why.append('level plan %s does not match its .sha256' % os.path.basename(p))
        levs.append(int(os.path.basename(p)[1:3]))
    info['levels'] = levs
    if done is not None and levs and done.get('level') != max(levs):
        why.append('DONE.json is for level %s but level %d is present' % (done.get('level'), max(levs)))
    try:
        cfg = json.load(open(os.path.join(run, 'config.json')))
    except (OSError, ValueError) as e:
        cfg = {}; why.append('config.json unreadable: %s' % e)
    ex = sorted((cfg.get('extras') or {}).keys())
    info['extras'] = ex; info['l4'] = cfg.get('l4')
    miss = [x for x in need if x not in ex]
    if miss:
        why.append('installs not registered: %s (registered: %s)' % (', '.join(miss), ', '.join(ex) or 'none'))
    if l4 and not cfg.get('l4'):
        why.append('L4 not enabled')
    return (not why), why, info


def selftest():
    """synthetic runs in a temporary directory: one READY, then each damage alone must give NOT READY with its reason"""
    import tempfile, shutil
    ok_all = []
    def chk(name, cond):
        ok_all.append(bool(cond)); print('  %-4s %s' % ('ok' if cond else 'FAIL', name))
    base = tempfile.mkdtemp(prefix='precheck_')
    try:
        def make(d, lev=0):
            os.makedirs(os.path.join(d, 'levels')); os.makedirs(os.path.join(d, 'claims', 'L00'))
            for l in range(lev + 1):
                p = os.path.join(d, 'levels', 'L%02d.npz' % l); open(p, 'wb').write(b'plan %d' % l)
                open(p + '.sha256', 'w').write(_sha(p) + '  L%02d.npz\n' % l)
            json.dump(dict(extras={'cpl': {}, 'cpf2': {}, 'ax': {}}, l4={'levels': [0]}), open(os.path.join(d, 'config.json'), 'w'))
            rec = {"level": lev, "leaves": 1, "hot": 0, "tol": "thr", "cases": {"1A": {"k3_upper": 1.0, "hot": 0, "cells": 1}},
                   "time": "2026-12-12T00:00:00Z"}
            open(os.path.join(d, 'refine.log'), 'w').write(json.dumps(rec) + '\n')
            json.dump(dict(rec, complete=True), open(os.path.join(d, 'DONE.json'), 'w'), indent=1)
            return d
        def run(tag, damage=None, **kw):
            d = make(os.path.join(base, tag), kw.pop('lev', 0))
            if damage: damage(d)
            return precheck(d, **kw)
        r = run('good'); chk('a complete run is READY', r[0] and not r[1])
        def incomplete(d):
            x = json.load(open(os.path.join(d, 'DONE.json'))); x['complete'] = False; x['hot'] = 3
            json.dump(x, open(os.path.join(d, 'DONE.json'), 'w'))
        r = run('incomplete', incomplete); chk('complete: false refused', not r[0] and any('complete: False' in w for w in r[1]))
        r = run('nodone', lambda d: os.remove(os.path.join(d, 'DONE.json'))); chk('no DONE.json refused', not r[0] and any('no DONE' in w for w in r[1]))
        def later(d):
            open(os.path.join(d, 'refine.log'), 'a').write(json.dumps({"level": 1, "leaves": 8, "hot": 8, "tol": "thr", "cases": {}, "time": "x"}) + '\n')
        r = run('later', later); chk('a later REFINE line refused', not r[0] and any('last line' in w for w in r[1]))
        r = run('nolog', lambda d: os.remove(os.path.join(d, 'refine.log'))); chk('no refine.log refused', not r[0] and any('no refine.log' in w for w in r[1]))
        def held(d):
            os.makedirs(os.path.join(d, 'claims', 'L00', 'c00003')); open(os.path.join(d, 'claims', 'L00', 'c00003', 'pid'), 'w').write('1 x\n')
        r = run('held', held); chk('a held chunk claim refused', not r[0] and any('claims held' in w for w in r[1]))
        def heldr(d):
            os.makedirs(os.path.join(d, 'claims', 'refine_L00')); open(os.path.join(d, 'claims', 'refine_L00', 'pid'), 'w').write('1 x\n')
        r = run('heldr', heldr); chk('a held refine claim refused', not r[0] and any('refine_L00' in w for w in r[1]))
        r = run('emptyclaim', lambda d: os.makedirs(os.path.join(d, 'claims', 'L00', 'c00004'))); chk('an empty claim directory is not held', r[0])
        def newlev(d):
            p = os.path.join(d, 'levels', 'L01.npz'); open(p, 'wb').write(b'plan 1'); open(p + '.sha256', 'w').write(_sha(p) + '  L01.npz\n')
        r = run('newlev', newlev); chk('a level past DONE refused', not r[0] and any('level 1 is present' in w for w in r[1]))
        r = run('badsha', lambda d: open(os.path.join(d, 'levels', 'L00.npz'), 'ab').write(b'x')); chk('a plan off its .sha256 refused', not r[0] and any('does not match' in w for w in r[1]))
        def noext(d):
            c = json.load(open(os.path.join(d, 'config.json'))); del c['extras']['cpf2']; json.dump(c, open(os.path.join(d, 'config.json'), 'w'))
        r = run('noext', noext); chk('a missing install refused', not r[0] and any('cpf2' in w for w in r[1]))
        def nol4(d):
            c = json.load(open(os.path.join(d, 'config.json'))); del c['l4']; json.dump(c, open(os.path.join(d, 'config.json'), 'w'))
        r = run('nol4', nol4); chk('L4 off refused', not r[0] and any('L4' in w for w in r[1]))
        r = run('nol4ok', nol4, l4=False); chk('L4 off accepted with --no-l4', r[0])
        r = run('stop', lambda d: open(os.path.join(d, 'STOP'), 'w').close()); chk('STOP reported, not refused', r[0] and r[2]['stop_file'])
        r = run('lev1', lev=1); chk('a complete level-1 run is READY', r[0])
        r = run('noneed', noext, need=(), l4=False); chk('K3-DEC step 1 form (--need \'\' --no-l4): no install asked', r[0])
        import subprocess, time
        d = make(os.path.join(base, 'proc'))
        sp = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)', d])       # stands in for an addq
        try:
            time.sleep(0.3)
            r = precheck(d); chk('a process naming the run refused (an addq takes no claim)', not r[0] and any('names this run' in w for w in r[1]))
        finally:
            sp.kill(); sp.wait()
        r = precheck(d); chk('the same run READY once the process has gone', r[0])
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print('precheck selftest: %d/%d' % (sum(ok_all), len(ok_all)))
    return 0 if all(ok_all) else 1


def main(argv):
    if len(argv) >= 2 and argv[1] == 'selftest':
        return selftest()
    if len(argv) < 2 or argv[1].startswith('-'):
        print(__doc__); return 2
    need = ('cpl', 'cpf2', 'ax')
    if '--need' in argv:
        need = tuple(x for x in argv[argv.index('--need') + 1].split(',') if x)
    ok, why, info = precheck(argv[1], need, '--no-l4' not in argv)
    if '--json' in argv:
        json.dump(dict(ready=ok, why=why, info=info), open(argv[argv.index('--json') + 1], 'w'), indent=1, default=str)
    print('READY' if ok else 'NOT READY')
    for w in why:
        print('  - ' + w)
    print('  levels %s, extras %s, l4 %s, claims held %d, STOP %s' % (info.get('levels'), info.get('extras'),
          'on' if info.get('l4') else 'off', len(info.get('claims_held', [])), info.get('stop_file')))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
