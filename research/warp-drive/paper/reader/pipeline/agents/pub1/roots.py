import mpmath as mp, pickle
from poly import pis
mp.mp.dps = 80
Cc = [409605307200000000, -204794385598692800, -307198795200, -102400]  # low->high
out = []
r = mp.polyroots(Cc[::-1], maxsteps=500, extraprec=400)
for z in r:
    if mp.re(z) > 1.9: out.append((0, z))
for l in range(1, 1101):
    k = l*(l+2)
    c = pis(k)
    rr = mp.polyroots(c[::-1], maxsteps=800, extraprec=600)
    for z in rr:
        if mp.re(z) > 1.9: out.append((l, z))
pickle.dump([(l, mp.nstr(mp.re(z), 70), mp.nstr(mp.im(z), 70)) for l, z in out], open('roots.pkl','wb'))
sel = [(l,z) for l,z in out if 2 < mp.re(z) < 3]
print('total Re>1.9:', len(out), ' in (2,3):', len(sel))
print('real', sum(1 for l,z in sel if abs(mp.im(z)) < mp.mpf(10)**-50), 'nonreal', sum(1 for l,z in sel if abs(mp.im(z)) >= mp.mpf(10)**-50))
print('max l in (2,3):', max(l for l,z in sel))
# near 3 from above
above = sorted([(mp.re(z)-3, l) for l,z in out if mp.re(z) >= 3])[:5]
print('smallest Re-3 above:', [(mp.nstr(a,8), l) for a,l in above])
below2 = sorted([(mp.re(z)-2, l) for l,z in out if mp.re(z) > 2])[:5]
print('smallest Re-2:', [(mp.nstr(a,8), l) for a,l in below2])
