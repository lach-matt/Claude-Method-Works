"""SCOPE-P: E's per-cell budget on V0x's cover at (1, D_A), FLOAT (the stub's cell enclosures; sizes a budget, certifies
nothing).  Extends WPE-K's wpd.py (read in place, never written) with
  - per-cell arrays saved (lam, rho, delta = (1 - lam)/rho, the cell's (u, v) box and depth);
  - per-cell elasticities of lam to a relative widening of each input group's upper end (q -> q + h|q|; for the lower
    ends E, q -> q - h|q|): e_g = (lam(h) - lam(0))/h with h = 1e-4, at the piece that sets lam.
Groups: B (the ten entries of the bulk matrix), O (sqrt(c) Omega^3), M0 (M_0_k), M1p (M_m_k, m >= 1), F0 (FD_0, FY_0),
F1p (FD_m, FY_m, m >= 1), H0, H1p (H_m, m >= 1), E (Eo_k, Ei_k).
usage: ebud.py CASE COVER.npz SCALE OUT.npz"""
import sys
sys.dont_write_bytecode = True
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpek')
from wk import *
from ratetest import RateTest, mbar, diag_lo
from r2check import rates_of, own

GROUPS = ['B', 'O', 'M0', 'M1p', 'F0', 'F1p', 'H0', 'H1p', 'E']


def group_of(nm):
    if nm.startswith('B_'): return 'B'
    if nm == 'sqcO3': return 'O'
    if nm.startswith('M_'): return 'M0' if nm.split('_')[1] == '0' else 'M1p'
    if nm.startswith(('FD_', 'FY_', 'F_')): return 'F0' if nm.split('_')[1] == '0' else 'F1p'
    if nm.startswith('H_'): return 'H0' if nm.split('_')[1] == '0' else 'H1p'
    if nm.startswith(('Eo_', 'Ei_')): return 'E'
    return None


def main(case, spec, scale, outfn, blk=250, h=1e-4):
    t0 = time.process_time()
    Z = load(case); N = Z['C'].shape[0] - 1; t1, t2 = float(Z['t1']), float(Z['t2'])
    (ko, ao, ki, ai), d = rates_of(case, spec)
    P, _ = provider(case, rates=(ko, ao, ki, ai), Z=Z)
    T = RateTest(P, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, ids = own(T, d)
    L = len(ids)
    lam = np.zeros(L); rho = np.zeros(L); dl = np.zeros(L); kp = np.zeros(L, np.int64)
    el = {g: np.zeros(L) for g in GROUPS}; rg = {g: np.zeros(L) for g in GROUPS}
    names_seen = set()
    for s0 in range(0, L, blk):
        sub = ids[s0:s0 + blk]; sl = slice(s0, s0 + len(sub)); r = np.arange(len(sub))
        hi = {}; lo = {}
        def gh(nm):
            if nm not in hi: hi[nm] = np.asarray(P.cell(nm, C, sub).hi, float)
            names_seen.add(nm); return hi[nm]
        def gl(nm):
            if nm not in lo: lo[nm] = np.asarray(P.cell(nm, C, sub).lo, float)
            names_seen.add(nm); return lo[nm]
        al, be = T.rates_on(C, sub); al = al * scale; be = be * scale
        Mb = mbar(gh, N, T.names, T.mu); D = diag_lo(gl, N, al, be)
        s = 1 / np.sqrt(D); G = s[..., :, None] * Mb * s[..., None, :]
        lm = np.linalg.eigvalsh(G)[..., -1]; rh = np.linalg.eigvalsh(np.abs(G))[..., -1]
        de = (1 - lm) / rh
        k = np.argmin(de, axis=1); kl = np.argmax(lm, axis=1)
        dl[sl] = de[r, k]; lam[sl] = lm[r, kl]; rho[sl] = rh[r, k]; kp[sl] = kl
        for g in GROUPS:
            if g == 'E':
                Dg = diag_lo(lambda nm: gl(nm) - h * np.abs(gl(nm)) if group_of(nm) == 'E' else gl(nm), N, al, be)
                Mg = Mb
            else:
                Mg = mbar(lambda nm: gh(nm) + h * np.abs(gh(nm)) if group_of(nm) == g else gh(nm), N, T.names, T.mu)
                Dg = D
            sg = 1 / np.sqrt(Dg); Gg = sg[..., :, None] * Mg * sg[..., None, :]
            lg = np.linalg.eigvalsh(Gg[r, kl])[..., -1]
            el[g][sl] = (lg - lam[sl]) / h
            # rho_g: lambda_max of the entrywise first-order change of G per unit relative widening of group g (>= e_g)
            dG = np.abs(Gg[r, kl] - G[r, kl]) / h
            rg[g][sl] = np.linalg.eigvalsh(dG)[..., -1]
            del Mg, Dg, Gg
        del Mb, D, G
    B = np.array([C.boxes([i]) for i in ids]).reshape(L, 4)
    dep = np.asarray(d['depth'])
    np.savez_compressed(outfn, lam=lam, rho=rho, delta=dl, piece=kp, box=B, depth=dep,
                        **{'e_' + g: el[g] for g in GROUPS}, **{'r_' + g: rg[g] for g in GROUPS})
    print('cells %d lam max %.6f delta min %.5f names %s cpu %.1f VmHWM %d' % (
        L, lam.max(), dl.min(), sorted(names_seen), time.process_time() - t0, hwm()), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4])
