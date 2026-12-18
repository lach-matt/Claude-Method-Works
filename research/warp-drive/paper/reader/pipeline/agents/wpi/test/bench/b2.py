import sys, time, resource, random, flint
sys.path.insert(0, sys.argv[1])
from flint import arb, arb_mat, fmpq
import cert
def rss(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
for prec in (192, 256):
    flint.ctx.prec = prec
    pi = arb.pi()
    A = arb_mat(140, 137, [pi*random.random() for _ in range(140*137)])
    B = arb_mat(137, 185, [pi*random.random()*1e-20 for _ in range(137*185)])
    t=time.process_time(); C = A*B; t1=time.process_time()-t
    D = arb_mat(185, 346, [pi*random.random() for _ in range(185*346)])
    t=time.process_time(); E = C*D; t2=time.process_time()-t
    print(prec, 'full-prec mul 140x137x185 %.3fs (%.1f ns/ma)' % (t1, t1/(140*137*185)*1e9), ' 140x185x346 %.3fs (%.1f ns/ma)' % (t2, t2/(140*185*346)*1e9), flush=True)
    # per-node residual with realistic magnitudes
    u = arb(-5.3); v = arb(1.7); one = arb(1)
    t=time.process_time()
    for _ in range(50): sj = cert.seed_jets(u, v)
    ts = (time.process_time()-t)/50
    a_ch = arb(fmpq(1,500)); xi = (u+1)/a_ch; xi = xi.asinh(); ch = xi.cosh(); hx = arb(0.6); p1 = 1/(ch*hx*a_ch); p2 = -(p1*p1)*(xi.sinh()/ch)*hx
    Gd = {F: {nm: arb(random.random()*1e-3)*pi for nm in cert.DER} for F in cert.FN}
    n = 400; t=time.process_time()
    for q in range(n):
        x = arb(fmpq(q, n)) * 2 - 1
        J = cert.node_jets(Gd, (p1, p2, 1/hx), sj, v - one/2, x, 1)
        f = cert.residual_at(J, x, one)
    tn = (time.process_time()-t)/n
    print(prec, 'seed_jets %.0f us, node (jets+residual) %.0f us' % (ts*1e6, tn*1e6), 'rss %.0f MB' % rss(), flush=True)
