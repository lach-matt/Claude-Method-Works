"""R-WP-Z: every file under the fixed code tree that cpl.py opens or imports while it computes couplings and bulk on a
side-A and a side-B cell (both cases of seed 1 and of seed 2), against cplmod.py's PIN."""
import sys, os, re, ast, hashlib
CODE = sys.argv[1]
sys.path.insert(0, CODE)
seen = set()
def hook(ev, args):
    if ev == 'open' and isinstance(args[0], str):
        p = os.path.abspath(args[0])
        if p.startswith(CODE + os.sep): seen.add(os.path.relpath(p, CODE))
sys.addaudithook(hook)
import numpy as np
import cpl, tmk as TK, cells as CL
TK.set_order(3)
for seed, cases in ((1, ['1A', '1S']), (2, ['2A', '2S'])):
    bg = CL.Background(seed)
    for c in ([-0.30, 0.23, -0.5], [-0.30, 0.23, 0.5]):
        bx = np.array([[[ci - 2.0 ** -12, ci + 2.0 ** -12] for ci in c]])
        cpl.cell_quantities(bg, bx, cases, N=4, mmax=0, want=('M', 'B'))
for m in list(sys.modules.values()):
    f = getattr(m, '__file__', None)
    if f and os.path.abspath(f).startswith(CODE + os.sep): seen.add(os.path.relpath(os.path.abspath(f), CODE))
s = open(os.path.join(CODE, 'cplmod.py')).read()
PIN = ast.literal_eval(re.search(r'PIN = (\{[^\n]*\})', s).group(1))
print('opened/imported under CODE (%d):' % len(seen), sorted(seen))
print('PIN (%d):' % len(PIN), sorted(PIN))
print('read but not pinned:', sorted(seen - set(PIN)))
print('pinned but not read:', sorted(set(PIN) - seen))
print('PIN md5 hold:', all(hashlib.md5(open(os.path.join(CODE, r), 'rb').read()).hexdigest() == m for r, m in PIN.items()))
