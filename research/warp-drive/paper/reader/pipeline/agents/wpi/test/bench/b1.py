import time, resource, random, flint
from flint import arb, arb_mat, fmpz_mat, fmpq
def rss(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
for prec in (192, 256):
    flint.ctx.prec = prec
    A = arb_mat(140, 137, [arb(random.random()) for _ in range(140*137)])
    B = arb_mat(137, 185, [arb(random.random()) for _ in range(137*185)])
    t=time.process_time(); C = A*B; t1=time.process_time()-t
    D = arb_mat(185, 346, [arb(random.random()) for _ in range(185*346)])
    t=time.process_time(); E = C*D; t2=time.process_time()-t
    print(prec, 'mul 140x137x185 %.3fs (%.1f ns/ma)' % (t1, t1/(140*137*185)*1e9), ' 140x185x346 %.3fs (%.1f ns/ma)' % (t2, t2/(140*185*346)*1e9), 'rss %.0f MB'%rss(), flush=True)
# fmpz big ints times arb
flint.ctx.prec = 256
Z = fmpz_mat(105, 137*185, [random.getrandbits(170) - (1<<169) if random.random()<0.2 else 0 for _ in range(105*137*185)])
print('fmpz_mat built rss %.0f MB' % rss(), flush=True)
V = arb_mat(24, 105, [arb(random.random()) for _ in range(24*105)])
t=time.process_time(); Za = arb_mat(Z); t1=time.process_time()-t
print('convert %.2fs rss %.0f MB' % (t1, rss()), flush=True)
t=time.process_time(); W = V*Za; t2=time.process_time()-t
print('24x105x25345 mul %.2fs (%.1f ns/ma) rss %.0f MB' % (t2, t2/(24*105*25345)*1e9, rss()), flush=True)
del Za
t=time.process_time(); W2 = V*Z; t3=time.process_time()-t
print('arb_mat*fmpz_mat %.2fs rss %.0f MB' % (t3, rss()), flush=True)
t=time.process_time(); ent = W.entries(); t4=time.process_time()-t
print('entries %d %.2fs rss %.0f MB' % (len(ent), t4, rss()), flush=True)
