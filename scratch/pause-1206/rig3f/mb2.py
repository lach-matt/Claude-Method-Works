import numpy as np, time
rng = np.random.default_rng(0)
x = rng.normal(size=(8, 512, 5, 5, 5)); y = rng.normal(size=(8, 512, 5, 5, 5))
s = 'Ppcrs,Ppsmn->pcrmn'
p = np.einsum_path(s, x, y, optimize='greedy')
print(p[0]); print(p[1][:400])
def tm(f, r=3):
    b = 9
    for _ in range(r):
        c = time.process_time(); f(); b = min(b, time.process_time() - c)
    return b
print('opt True', tm(lambda: np.einsum(s, x, y, optimize=True)))
print('path    ', tm(lambda: np.einsum(s, x, y, optimize=p[0])))
print('explicit', tm(lambda: np.einsum(s, x, y, optimize=['einsum_path', (0, 1)])))
print('noopt   ', tm(lambda: np.einsum(s, x, y)))
print('pathcost', tm(lambda: np.einsum_path(s, x, y, optimize='greedy')))
# broadcasting size-1 dims in einsum
a = rng.normal(size=(3, 1, 4)); b = rng.normal(size=(3, 5, 4))
try:
    print('bcast ok', np.einsum('pij,pij->pi', a, b).shape)
except Exception as e: print('bcast fails', e)
v = np.einsum('pmrns->prsmn', y[0]); print('perm view', v.base is not None, np.shares_memory(v, y))
