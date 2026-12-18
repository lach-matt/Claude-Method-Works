# Robustness checks at candidate points, in parallel: eps_ind-type distances, real roots <= 6, closest pairs, Q check.
import sys, multiprocessing as mpc
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
def work(g):
    import epsind, qcheck, mpmath as mp
    w, r6, pr = epsind.check(g)
    q = qcheck.check(g)
    qmin = min((d for _, d in q if d is not None), default=None)
    # least distance excluding the P_2 root near 2 (which is ~2.92h from 2 at every h)
    w2 = [t for t in w if not (t[1] == 'P' and t[2] == 2 and abs(t[3].real - 2) < 1e-4)]
    fam = lambda t: '%s%d@%s' % (t[1], t[2], mp.nstr(t[3].real if hasattr(t[3], 'real') else t[3], 10))
    return '%d\tmin_all %s (%s)\tmin_excl_P2 %s (%s)\treal<=6 %s (%s)\tpair %s (l=%d)\tQ %.3f' % (
        g, mp.nstr(w[0][0], 5), fam(w[0]), mp.nstr(w2[0][0], 5), fam(w2[0]), mp.nstr(r6[0][0], 5),
        'l=%d %s' % (r6[0][1], mp.nstr(r6[0][2].real if hasattr(r6[0][2],'real') else r6[0][2], 12)),
        mp.nstr(pr[0][0], 4), pr[0][1], qmin)
if __name__ == "__main__":
    gs = [int(a) for a in sys.argv[2:]]
    with mpc.Pool(4) as pool, open(sys.argv[1], 'w') as f:
        for line in pool.imap(work, gs):
            f.write(line + '\n'); f.flush()
