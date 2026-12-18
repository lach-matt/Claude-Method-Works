import pickle
from fractions import Fraction as F
from math import floor
rows = pickle.load(open('rows.pkl','rb'))
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')
def fmt_m(v):
    # 5 significant digits, rounded down
    e = 0
    x = v
    while x >= 10: x /= 10; e += 1
    while x < 1: x *= 10; e -= 1
    mant = floor(v / F(10)**(e-4))
    s = str(mant)
    return s[0] + '.' + s[1:] + '·10' + str(e).translate(SUP)
def dec(N, D):
    s = str(N).rjust(D+1, '0')
    return s[:-D] + '.' + s[-D:]
maxspan = 0
real = sorted([r for r in rows if r['kind']=='R'], key=lambda r: (r['l'], r['N']))
cplx = sorted([r for r in rows if r['kind']=='C'], key=lambda r: r['l'])
out_r = ['| l | j | r | p | q | m |', '|---|---|---|---|---|---|']
j = {}
for r in real:
    j[r['l']] = j.get(r['l'], 0) + 1
    c = r['cands'][0]
    maxspan = max(maxspan, r['nplus'] - r['nminus'])
    out_r.append(f"| {r['l']} | {j[r['l']]} | {dec(r['N'], 21)} | {c[2]} | {c[3]} | {fmt_m(c[0])} |")
out_c = ['| l | a | b | p | q | m |', '|---|---|---|---|---|---|']
for r in cplx:
    c = r['cands'][0]
    maxspan = max(maxspan, r['nplus'] - r['nminus'])
    out_c.append(f"| {r['l']} | {dec(r['A'], 22)} | {dec(r['B'], 22)} | {c[2]} | {c[3]} | {fmt_m(c[0])} |")
open('tab_real.txt','w').write('\n'.join(out_r)+'\n')
open('tab_cplx.txt','w').write('\n'.join(out_c)+'\n')
print('max n+ - n-:', maxspan, 'real rows', len(real), 'complex rows', len(cplx))
print('max line length', max(len(x) for x in out_r+out_c))
# checks of the claims on the printed m
ms = [(c['cands'][0][0], c['l'], c['kind']) for c in rows]
ms.sort(); print('two least', [(float(a),b,c) for a,b,c in ms[:2]])
