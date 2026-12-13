import sympy as sp, pickle
i, k, h, e, v = sp.symbols('iota kappa h e v')
P, Pv = pickle.load(open('P.pkl','rb'))
K, s = sp.symbols('K s')
Q = sp.Poly(sp.expand(Pv.subs(i, K + s).subs(k, K**2)), K)
cs = {d[0]: c for d, c in Q.terms()}
for d in sorted(cs, reverse=True):
    c = sp.expand(cs[d])
    # group by powers of h and e
    pc = sp.Poly(c, h, e)
    print('c%d:' % d)
    for (a,b), co in sorted(pc.terms()):
        print('   h^%d e^%d :' % (a,b), sp.factor(co))
# check sign version
Q2 = sp.expand(Pv.subs(i, -K + s).subs(k, K**2))
chk = sp.expand(Q2 - sum(cs[d]*(-K)**d for d in cs))
print('minus check', chk)
