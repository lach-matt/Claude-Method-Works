from chain3 import *
import math
def up6(x, sig=6):
    x = F(x); e = math.floor(math.log10(float(x)))
    while x >= 10**(e+1): e += 1
    while x < F(10)**e: e -= 1
    k = math.floor(x*F(10)**(sig-1-e)) + 1
    return F(k)*F(10)**(e-(sig-1))
for name, eK, eP in [('a only', F(999,10**16), F(9995,10**17)), ('a+b', F("1.4589e-10"), F("1.459e-10"))]:
    r = chain(eK, eP, 3683190611)
    De = up6(r['F1'])
    r = chain(eK, eP, 3683190611, De=De)
    print('==', name, 'cond(T11<T12):', r['cond'], ' Ts=T11?', r['Ts'] == r['T11'])
    for k in ('Llt','Lgt','Rb','Ni','kmax','dphi','Clev','Ibase','X12','Rbase','T11','T12','Cst','De','Dacc','Dps','DNM','Db','NNM','K','R3'):
        v = r[k]
        print('  %-6s %s  (%.6e)' % (k, v if isinstance(v, int) else '', float(v)))
    print('  1/db0 frac', float(1/r['db0'] - r['Llt']), ' (1+eK)/db0 - Llt', float((1+eK)/r['db0'] - r['Llt']))
