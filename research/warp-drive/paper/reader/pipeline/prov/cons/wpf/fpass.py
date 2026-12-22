"""WP-PROV, consumer F: pass-through of the store's inputs to wpf.py's formulas.  For each traced chart box of an F run
(the account's 'trace'), a second Store over the same directory encloses Lambda_1, Lambda_2 (and the aleph inputs) over
the same chart box, and the values must equal, as binary64, those F handed to varpip.  usage: fpass.py ACCT.json"""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'prov')); sys.path.append(os.path.join(HERE, 'g0'))
import storeprov as SP, sources as S0
A = json.load(open(sys.argv[1]))
St = SP.Store(A['store'], os.environ.get('WPPROV_CASE', '1A'))
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
n = same = 0
for tr in A['trace']:
    b = np.array(tr['box'])
    Q = St.from_chart(ch, b[0, 0], b[0, 1], b[1, 0], b[1, 1], b[2, 0], b[2, 1])
    vals, refs, _ = St.enclose_parts(['let:L1', 'let:L2'], Q)
    for k in ('let:L1', 'let:L2'):
        n += 1; same += (refs[k][0] is None and float(vals[k][0]) == tr['inputs'][k])
print(json.dumps(dict(traced_boxes=len(A['trace']), values=n, same=same, passthrough_all_same=(n == same and n > 0))))
