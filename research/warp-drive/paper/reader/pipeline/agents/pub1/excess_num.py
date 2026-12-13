import mpmath as mp, pickle
mp.mp.dps = 80
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
I = 17 + 2*z - mp.sqrt(1000001000001)/125000
d1 = (mp.sqrt(I) - 3)/2
eps0 = d0 - 4*d1
roots = pickle.load(open('roots.pkl','rb'))
sel = [(l, mp.mpf(a), mp.mpf(b)) for l,a,b in roots if 2 < mp.mpf(a) < 3]
def m(y):
    # least positive p d0 + q d1 - y
    best = None
    nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
    cands = [((nplus+1)*d1 - y, (0, nplus+1))]
    for n in range(nminus+1, nplus+1):
        th = y - n*d1
        p = int(mp.floor(th/eps0)) + 1
        if 4*p <= n:
            cands.append((p*d0 + (n-4*p)*d1 - y, (p, n-4*p)))
    return min(cands)
res = []
for l,a,b in sel:
    e, pq = m(3 - a)
    res.append((e, l, a, b, pq))
res.sort()
for r in res[:12]:
    print(mp.nstr(r[0], 12), r[1], mp.nstr(r[2], 25), mp.nstr(r[3], 6), r[4])
# one-offset (d1 only)
res1 = sorted([((mp.ceil((3-a)/d1))*d1 - (3-a), l, a) for l,a,b in sel])
print('d1 only:', [(mp.nstr(r[0],8), r[1]) for r in res1[:6]])
S1 = sum(3-a for l,a,b in sel); S2 = sum((3-a)**2 for l,a,b in sel)
print('S1', mp.nstr(S1, 15), 'S2', mp.nstr(S2, 15))
pickle.dump(res, open('excess.pkl','wb'))
