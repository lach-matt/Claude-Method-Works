"""R-WP-G1: the K_0 condition C_(P,0)^0 k_A <= C_(P,0)^v k_B that the factored R_0 = sup C_(P,0)^v * Phi rests on.

    python3 k0check.py --nodes [--out FILE.json]
    python3 k0check.py --G G1OUT.json --kA-up X[:LABEL] [--out FILE.json]

Why a cheap route exists.  WPP forms C_(P,0)^v = fx max(C_(P,0)^0, C_(1,0), krec0) with fx = 1/(1 - xpsiq) >= 1 (wpp.py
products, 87:6415 with 7969), so C_(P,0)^0 <= C_(P,0)^v at every point, and k_B = max(z, g_1) >= z.  Hence the condition
holds at every point where k_A <= z, and on all of D^kappa as soon as sup k_A <= inf z.  PORT-B's order-1 table carries a
lower end of z on every box of the cover, so inf z >= min over the boxes of zfr's lower end (Z_LO below).

--nodes      measures, at the 13,320 evaluator nodes (FLOAT): max k_A, min k_B, the ratio C_(P,0)^0 k_A / (C_(P,0)^v k_B),
             and Z_LO; labels 'computed'.
--G --kA-up  given an upper end X of k_A over D^kappa (from a producer of k1mu and xpsi, with its label), checks X <= Z_LO and
             writes a file rowc.py --k0 accepts for that G output (its sha256 is recorded): label = the weaker of X's label
             and 'PROVED' (Z_LO and the structural inequality), 'FLOAT' when X > Z_LO.
stdlib + numpy."""
import os, sys, json, argparse, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
O1 = os.path.join(DATA, 'sup_s1_A_o1.npz')
WPPDUMP = os.path.join(DATA, 'wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz')
ORDER = ['PROVED', 'CHOICE', 'MIXED', 'computed', 'FLOAT']


def sha(fn):
    return hashlib.sha256(open(fn, 'rb').read()).hexdigest()


def z_lo():
    z = np.load(O1); names = [str(x) for x in z['names']]
    lo = np.asarray(z['lo'][names.index('zfr')], float)
    assert not np.any(np.isnan(lo)), 'a box without a lower end of z'
    return float(lo.min()), int(lo.size)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--nodes', action='store_true'); ap.add_argument('--G')
    ap.add_argument('--kA-up', dest='kA_up'); ap.add_argument('--out')
    a = ap.parse_args()
    ZL, nb = z_lo()
    out = dict(schema='RWPG1-K0/1', Z_LO=ZL, boxes=nb, o1=os.path.basename(O1), o1_sha256=sha(O1))
    if a.nodes:
        D = np.load(WPPDUMP)
        kA, kB = np.asarray(D['d_kA'], float), np.asarray(D['kB'], float)
        CP0v = np.asarray(D['d_CP0'], float)                # C_(P,0)^v at the nodes (the evaluator's)
        ratio = None
        if 'CP00v' in D.files:
            ratio = float(np.max(np.asarray(D['CP00v'], float) * kA / (CP0v * kB)))
        out.update(nodes=int(kA.size), kA_max=float(kA.max()), kB_min=float(kB.min()), kA_over_kB_max=float(np.max(kA / kB)),
                   ratio_max=ratio, kA_max_le_Z_LO=bool(kA.max() <= ZL), margin_dec=float(np.log10(ZL / kA.max())),
                   label='computed', wppdump_sha256=sha(WPPDUMP))
    if a.G:
        v, _, lab = (a.kA_up or '').partition(':')
        if not v:
            sys.exit('--G needs --kA-up X[:LABEL]')
        X = float(v); lab = lab or 'FLOAT'
        holds = X <= ZL
        out.update(G=os.path.abspath(a.G), G_sha256=sha(a.G), kA_up=X, kA_up_label=lab, holds=holds,
                   label=(ORDER[max(ORDER.index(lab if lab in ORDER else 'FLOAT'), 0)] if holds else 'FLOAT'))
    print(json.dumps(out, indent=1))
    if a.out:
        json.dump(out, open(a.out, 'w'), indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
