import pickle
from fractions import Fraction as F
from math import floor
# bounds of lem:is-offsets (b)
d0lo = F('1.333332740741267489126658250e-6'); d0hi = F('1.333332740741267489126658252e-6')
d1lo = F('3.333330462964850822194855e-7');    d1hi = F('3.333330462964850822194865e-7')
e0lo = F('5.55555327160248712250e-13');        e0hi = F('5.55555327160248716252e-13')
assert e0lo <= d0lo - 4*d1hi and d0hi - 4*d1lo <= e0hi
certs = pickle.load(open('certs.pkl','rb'))
def fl(x): return floor(x)
def analyse(ylo, yhi):
    """all excesses below min over candidates; returns list of (lowerbound, upperbound, p, q, n) and p=0 candidate"""
    np_lo, np_hi = fl(ylo/d1hi), fl(yhi/d1lo)
    nm_lo, nm_hi = fl(4*ylo/d0hi), fl(4*yhi/d0lo)
    if np_lo != np_hi or nm_lo != nm_hi: return None
    nplus, nminus = np_lo, nm_lo
    cands = []
    first_lo = (nplus+1)*d1lo - yhi; first_hi = (nplus+1)*d1hi - ylo
    cands.append((first_lo, first_hi, 0, nplus+1, nplus+1))
    for n in range(nminus+1, nplus+1):
        th_lo = ylo - n*d1hi; th_hi = yhi - n*d1lo
        a, b = fl(th_lo/e0hi), fl(th_hi/e0lo)
        if a != b: return ('pfail', n)
        p = a + 1
        if 4*p <= n:
            q = n - 4*p
            lo = p*d0lo + q*d1lo - yhi; hi = p*d0hi + q*d1hi - ylo
            cands.append((lo, hi, p, q, n))
    return nplus, nminus, cands
rows = []
fails = 0
for c in certs:
    ylo, yhi = 3 - c['hi'], 3 - c['lo']
    res = analyse(ylo, yhi)
    if res is None or res[0] == 'pfail':
        fails += 1; print('FAIL', c['l'], c['kind'], res); continue
    nplus, nminus, cands = res
    cands.sort()
    c.update(nplus=nplus, nminus=nminus, cands=cands)
    rows.append(c)
print('rows', len(rows), 'fails', fails)
# minima
allc = []
for c in rows:
    mult = 2 if c['kind']=='C' else 1
    for cd in c['cands']:
        allc.append((cd[0], cd[1], c['l'], c['kind'], cd[2], cd[3], mult))
allc.sort()
for x in allc[:8]:
    print(float(x[0]), float(x[1]), x[2:])
# check: in each row, is the least candidate's upper bound below the others' lower bounds?
amb = [c['l'] for c in rows if len(c['cands'])>1 and c['cands'][0][1] >= c['cands'][1][0]]
print('ambiguous min rows:', amb)
from collections import Counter
print('number of candidates per row:', Counter(len(c['cands']) for c in rows))
print('rows with p=0 candidate minimal:', [c['l'] for c in rows if c['cands'][0][2]==0])
# count elements in (3, 3+t]
for t in [F('1.6416e-14'), F('4.2e-13')]:
    print('elements with excess <=', float(t), ':', sum(x[6] for x in allc if x[1] <= t), 'possible', sum(x[6] for x in allc if x[0] <= t))
pickle.dump(rows, open('rows.pkl','wb'))
