"""WP-I test: the cost of s5own.reduce_own at the production (N2, N3) on synthetic chunk files with a short t-axis
(N1 = n1t), to extrapolate the reduction of a full element (linear in N1 for the loads, quadratic for D1 . MID).
usage: time_reduce.py WORKDIR N2 N3 n1t"""
import sys, os, time, shutil
import numpy as np
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
os.environ.setdefault('NAPP1', os.path.join(CODE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(CODE, 'reused'), CODE):
    sys.path.insert(0, p_)
import s5own, s5guard
work, N2, N3, n1t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
s5guard.start()
odir = os.path.join(work, 'chunks'); os.makedirs(odir, exist_ok=True)
rng = np.random.default_rng(1)
N1 = n1t + 1
for a in range(0, N1, 2):
    b = min(N1, a + 2)
    np.savez(os.path.join(odir, 'c_%04d_%04d.npz' % (a, b)), mid=rng.standard_normal((8, b - a, (N2 + 1) * (N3 + 1))) * 1e-20,
             rad=np.full((8, b - a), 1e-40), l1=np.array([a, b]))
disk = sum(os.path.getsize(os.path.join(odir, f)) for f in os.listdir(odir))
c0 = s5guard.usage()['cpu_s']; t0 = time.time()
s5own.reduce_own([n1t, N2, N3], odir, 4)
print('N1 %d N2 %d N3 %d: reduce %.1f CPU-s, %.0f s, disk %.1f MB, %s' % (N1, N2 + 1, N3 + 1, s5guard.usage()['cpu_s'] - c0,
      time.time() - t0, disk / 1e6, s5guard.usage()))
shutil.rmtree(work)
