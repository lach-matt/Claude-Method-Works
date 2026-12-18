import sys, importlib.util, re
d = sys.argv[1]
def load(n):
    sp = importlib.util.spec_from_file_location(n, d + '/' + n + '.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
G, U, K = load('gen_n0'), load('gen_u'), load('gen_k')
def scan(name, T):
    mq = 0; jets = set(); none = 0
    items = T.items() if isinstance(T, dict) else [('', T)]
    for comp, terms in items:
        if isinstance(terms, dict):
            continue
        for t in terms:
            if len(t) == 3:
                jet, q, ex = t
                jets.add(jet)
            else:
                a, b, q, ex = t; jets.add(a); jets.add(b)
            if q is None: none += 1; continue
            mq = max(mq, q)
    orders = set()
    for j in jets:
        p = j.split('_')
        orders.add(tuple(p[2:]) if p[0]=='J' else tuple(p[2:]))
    print(name, 'max q', mq, 'None entries', none, 'jet suffixes', sorted(orders))
for n in ['S3N','S4N','LAPN','RIEMPN','CVUN','DUCONN','DXN','MDV4N','DV4N','NABLA2']:
    scan(n, getattr(G, n))
for n in ['S4U','MDV4U','DV4U','LAPU','RIEMPU','CVUU','NABLA2U']:
    scan(n, getattr(U, n))
for n in ['LK2','NZ2','Z2']:
    T = getattr(K, n); print(n, type(T), len(T), T[0] if T else None)
