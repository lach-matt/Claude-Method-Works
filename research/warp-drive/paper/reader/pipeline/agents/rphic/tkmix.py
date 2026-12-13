"""does a TMK built at order 4 fail loudly under order-3 tables? (the jets path's missing K guard)"""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code', 'eng'))
import tmk as TK
for n in (4, 5, 400, 4000):
    TK.set_order(4)
    a = TK.TMK(np.random.rand(TK.kc(), n) * 1e-3 + np.eye(TK.kc(), 1).repeat(n, 1), np.zeros(n))
    b = TK.TMK(np.random.rand(TK.kc(), n) * 1e-3 + np.eye(TK.kc(), 1).repeat(n, 1), np.zeros(n))
    TK.set_order(3)
    for nm, f in (('mul', lambda: a * b), ('add', lambda: a + b), ('recip', lambda: a.recip()), ('spread', lambda: a.spread())):
        try:
            r = f(); print(n, nm, 'NO ERROR', getattr(r, 'c', r).shape)
        except Exception as e:
            print(n, nm, 'raises', type(e).__name__, str(e)[:80])
