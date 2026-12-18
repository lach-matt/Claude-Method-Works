"""WP-E2: `e2.py work` with a wall-clock deadline, so a job stops between chunks instead of being killed inside one.
  e2dl.py DEADLINE_S work RUN TIER [the options of e2.py work]
Before each chunk it would compute, the job stops (exit 0, the chunks written so far kept) if the wall time left before
DEADLINE_S seconds after its start is less than 1.5 times the longest chunk so far in this job (the first chunk always
runs).  Nothing in the computation changes: e2.py is imported unchanged and only its `complete` test is wrapped, so this
file is not part of the engine digest (e2.code_md5s), just as status is not.  Use a DEADLINE_S below job.sh's timeout."""
import os, sys, time
sys.dont_write_bytecode = True
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e2

DL = float(sys.argv[1])
_complete = e2.complete
_st = {'start': None, 'longest': 0.0}


def complete(fn):
    r = _complete(fn)
    base = os.path.basename(fn)
    if r or not (base.startswith('c') and base.endswith('.npz') and os.sep + 'out' + os.sep in fn):
        return r
    now = time.time()                       # about to compute chunk `fn`
    if _st['start'] is not None:
        _st['longest'] = max(_st['longest'], now - _st['start'])
        left = DL - (now - T0)
        if left < 1.5 * _st['longest']:
            print('e2dl: %.0f s left of %.0f, longest chunk %.0f s: stopped before %s' % (left, DL, _st['longest'], base),
                  flush=True)
            sys.exit(0)
    _st['start'] = now
    return r


if __name__ == '__main__':
    e2.complete = complete
    e2.main(sys.argv[2:])
