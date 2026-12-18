import pickle
from fractions import Fraction as F
rows = pickle.load(open('rows.pkl','rb'))
cs = sorted([r for r in rows if r['kind']=='C'], key=lambda r: r['l'])
ok = all(cs[i+1]['B'] - cs[i]['B'] > 2*10**(22-21) for i in range(len(cs)-1))
print('Im strictly increasing with l by > 2e-21:', ok, 'min Im', float(F(cs[0]['B'],10**22)), 'l range', cs[0]['l'], cs[-1]['l'])
mind = min(cs[i+1]['B'] - cs[i]['B'] for i in range(len(cs)-1))
print('min gap of Im (units 1e-22):', mind)
# real rows per l
from collections import Counter
cnt = Counter((r['l'], r['kind']) for r in rows)
ls = sorted(set(r['l'] for r in rows))
print('l range', ls[0], ls[-1], len(ls))
bad = [l for l in ls if not ((l==0 and cnt[(0,'R')]==1) or (l==1 and cnt[(1,'R')]==2) or (2<=l<=135 and cnt[(l,'R')]==3) or (136<=l<=815 and cnt[(l,'R')]==1 and cnt[(l,'C')]==1) or (816<=l<=999 and cnt[(l,'R')]==1))]
print('rows per l pattern violations:', bad)
