"""WP-AX: the precision runs side by side (log10 W against WP-Z's base, FLOAT)"""
import json, glob, os
BASE = {('1', 'A'): 11.928497971431, ('2', 'A'): 10.711045680119, ('1', 'S'): 18.624868613529, ('2', 'S'): 15.343142100600}
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
for f in sorted(glob.glob(D + '/wpfrun_s*.json')):
    r = json.load(open(f)); n = os.path.basename(f)[7:-5]
    s, dom = n.split('_')[0][1:], n.split('_')[1]
    w = r['wpax']; b = BASE[(s, dom)]
    print('%-22s KM %-5s KA %-5s AC %-3s VWIN %-9s KAJ %-50s log10W %.12f  d %+.6f  cpu %.0f  VmHWM %.0f  at_W %s' % (
        n, w.get('KM'), w.get('KA'), w.get('AC'), w.get('VWIN', '-'), w.get('KAJ', ''), r['log10W']['entry_txtPi1L2'], r['log10W']['entry_txtPi1L2'] - b, r['cpu_s'], r['VmHWM_MB'],
        {k: round(v, 6) for k, v in r['at_W'].items()}))
