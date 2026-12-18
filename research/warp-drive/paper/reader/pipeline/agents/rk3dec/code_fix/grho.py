#!/usr/bin/env python3
"""R-K3-DEC: read the four elements' G^rho from a wpd run's store, read only.  usage: python3 -I grho.py RUN
For each element (1,1) (1,2) (2,1) (2,2): store/gphi/el_i_j.npz must exist and its sha256 must equal the first field of
its .sha256; prints grho_up6 from the record's meta and log10(2 grho_up6).  Prints the largest, F, which binds.
Exit 0 only if all four are present and complete; exit 2 if any is missing or incomplete (then wait: never read the
RUN/gphi/*.json checkpoints instead).  Writes nothing."""
import sys, os, json, math, hashlib
sys.dont_write_bytecode = True
import numpy as np
run = sys.argv[1]; bad = 0; F = None
for e in ('1_1', '1_2', '2_1', '2_2'):
    f = os.path.join(run, 'store', 'gphi', 'el_%s.npz' % e)
    if not (os.path.exists(f) and os.path.exists(f + '.sha256')):
        print('el_%s: missing' % e); bad = 1; continue
    h = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if h != open(f + '.sha256').read().split()[0]:
        print('el_%s: incomplete (sha256 differs)' % e); bad = 1; continue
    m = json.loads(str(np.load(f)['meta'])); g = float(m['grho_up6']); lg = math.log10(2 * g)
    print('el_%s: grho_up6 %s  log10(2G) %.4f  written %s' % (e, m['grho_up6'], lg, m.get('written')))
    F = lg if F is None else max(F, lg)
print('F (largest log10(2G) present) = %s' % ('none' if F is None else '%.4f' % F))
print('all four present and complete' if not bad else 'NOT all four: wait for gphi, do not decide')
sys.exit(2 if bad else 0)
