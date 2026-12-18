"""SCOPE-P: per-NAME elasticities of lam on every cell of V0x's cover (1, D_A), FLOAT (stub enclosures; sizes a budget,
certifies nothing).  Same construction as ebud.py (same cell order); for each of the ten bulk entries B_k_l, sqcO3 and the
six lower ends Eo_k / Ei_k in turn, one relative widening h of that name alone; e = d lam / d log q at the max-lam piece.
usage: ebud2.py CASE COVER.npz SCALE EBUD.npz OUT.npz"""
import sys, json
sys.dont_write_bytecode = True
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpek')
from wk import *
from ratetest import RateTest, mbar, diag_lo
from r2check import rates_of, own

HI = ['B_%d_%d' % (k, l) for k in range(4) for l in range(k, 4)] + ['sqcO3']
LO = ['Eo_%d' % k for k in range(4)] + ['Ei_%d' % k for k in range(4)]


def main(case, spec, scale, ebfn, outfn, blk=250, h=1e-4):
    t0 = time.process_time()
    E = np.load(ebfn)
    Z = load(case); N = Z['C'].shape[0] - 1; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, ids = own(T, d)
    L = len(ids); lam = np.zeros(L); el = {nm: np.zeros(L) for nm in HI + LO}; seen = set()
    for s0 in range(0, L, blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub)); r = np.arange(len(sub))
        hi = {}; lo = {}
        def gh(nm):
            if nm not in hi: hi[nm] = np.asarray(P.cell(nm, C, sub).hi, float)
            seen.add(nm); return hi[nm]
        def gl(nm):
            if nm not in lo: lo[nm] = np.asarray(P.cell(nm, C, sub).lo, float)
            seen.add(nm); return lo[nm]
        al, be = T.rates_on(C, sub); al = al * scale; be = be * scale
        Mb = mbar(gh, N, T.names, T.mu); D = diag_lo(gl, N, al, be)
        s = 1 / np.sqrt(D); G = s[..., :, None] * Mb * s[..., None, :]
        lm = np.linalg.eigvalsh(G)[..., -1]; kl = np.argmax(lm, axis=1); lam[sl] = lm[r, kl]
        sk = s[r, kl]
        for nm in HI:
            Mg = mbar(lambda q: gh(q) + h * np.abs(gh(q)) if q == nm else gh(q), N, T.names, T.mu)[r, kl]
            el[nm][sl] = (np.linalg.eigvalsh(sk[..., :, None] * Mg * sk[..., None, :])[..., -1] - lam[sl]) / h
        for nm in LO:
            Dg = diag_lo(lambda q: gl(q) - h * np.abs(gl(q)) if q == nm else gl(q), N, al, be)[r, kl]
            sg = 1 / np.sqrt(Dg)
            el[nm][sl] = (np.linalg.eigvalsh(sg[..., :, None] * Mb[r, kl] * sg[..., None, :])[..., -1] - lam[sl]) / h
        del Mb, D, G
    chk = float(np.abs(lam - E['lam']).max())
    np.savez_compressed(outfn, lam=lam, **{'e_' + nm: el[nm] for nm in HI + LO})
    print('cells %d chk %.2e names %s cpu %.1f VmHWM %d' % (L, chk, sorted(seen), time.process_time() - t0, hwm()), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5])
