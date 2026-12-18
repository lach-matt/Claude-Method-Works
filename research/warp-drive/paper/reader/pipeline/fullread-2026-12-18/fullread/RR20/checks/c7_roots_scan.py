#!/usr/bin/env python3
"""RR20 check 7 (orientation, independent of the proofs): all roots of P_l at h = 1e-6 for 1 <= l <= 8365
(x <= 70), mpmath polyroots at 40 digits on the integer sextic of sec:tab-a-sextic. Reports the least distance
dist(Re iota, Z) over non-integer roots with |iota - 1| <= 50, and where it occurs."""
import mpmath as mp
mp.mp.dps = 40
def coeffs(k):
    return [-64, -255998991, 192*k - 319994650002515, 511997982*k - 127994763015010999375,
            -192*k**2 + 319992327003268*k + 895982956005094002579,
            -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
            64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000]
best = []
cnt_in = 0
minleft = None
for l in range(1, 8366):
    k = l*(l + 2)
    rts = mp.polyroots(coeffs(k), maxsteps=200, extraprec=200)
    left = [r for r in rts if mp.re(r) < 0]
    right = [r for r in rts if mp.re(r) >= 0]
    assert len(left) == 3 and len(right) == 3, l
    ml = max(mp.re(r) for r in left)
    minleft = ml if minleft is None or ml > minleft else minleft
    for r in right:
        if abs(r - 1) <= 50:
            cnt_in += 1
            re_ = mp.re(r)
            n = mp.nint(re_)
            dd = abs(re_ - n)
            if dd < mp.mpf('1e-30') and abs(mp.im(r)) < mp.mpf('1e-30'):
                best.append((mp.mpf(0), l, n, r))
                continue
            best.append((dd, l, n, r))
best.sort(key=lambda t: t[0])
print('roots with |iota-1|<=50 counted:', cnt_in, '; largest real part among left roots:', mp.nstr(minleft, 8))
for dd, l, n, r in best[:8]:
    print('  dist %s  l=%d  n=%s  root %s' % (mp.nstr(dd, 8), l, n, mp.nstr(r, 15)))
