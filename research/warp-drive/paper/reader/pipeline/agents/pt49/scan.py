from roots import *
import sys
hh = mp.mpf(sys.argv[1])
lo, hi, n = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
prev = None
for j in range(n+1):
    kap = mp.mpf(10)**(lo + (hi-lo)*j/n)
    r = roots(kap, hh)
    nreal = sum(1 for z in r if abs(mp.im(z)) < mp.mpf(10)**-30*max(1,abs(z)))
    left = r[:3]; right = r[3:]
    # pair structure
    s = (nreal, sum(1 for z in left if abs(mp.im(z))<1e-30*max(1,abs(z))), sum(1 for z in right if abs(mp.im(z))<1e-30*max(1,abs(z))))
    if s != prev:
        print(mp.nstr(kap,8), s, [mp.nstr(z,10) for z in r])
        prev = s
