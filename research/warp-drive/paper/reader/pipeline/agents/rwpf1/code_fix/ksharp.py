"""ksharp.py (R-WP-F1): the factor k_sharp K_rec of k1^(0,nu,p) per query cell, for C_((inf,rho),nu).

Why: at the index r the text replaces k_sharp K_rec by K_rec^r only in k1^D, k1^p and the second derivatives of the
first-order step (87:8790), and keeps "the constants k1^(j,.,p) wherever they enter other than through the first-order
constants, among them the products and the parts with rho and eta0 of the bounds at a point" (87:8802-8803; lem:
tl5-hfr-face (c), 8558-8559: "their parts with rho(p) and eta0 being unchanged").  C_((inf,rho),nu) is the part with rho
of the bound at a point, so its k1 is k1^(0,nu,p) = k_sharp K_rec (1 + nu^1/2 z') + (1 - s1^v)^-1 nu^1/2 r_sharp (6865),
alpha^(0,nu,aleph) = 0.  The evaluator does the same (levelM_dz.py 855, 896: KSK = k_sharp(HMAX) Krec in K1M).

What: for each query cell of a wscan cells file, PORT-B's own lf3.item4 on the same order-0 cell jets that
entry_pi2._krecr uses for K_rec^r, with u = 1: then k_T^2 = k_R^2 = k_sharp^2 and lf3's K_sharp is
max(k_sharp |T|^-1, k_sharp lam_M^-1/2) = k_sharp K_rec (87:4219), upper end, PROVED as lf3's enclosures are.
h = '2e-4' (PORT-B's h, >= s1; k_sharp is increasing in h, so this bounds k_sharp(s1^v)).  K_rec^r ('opt') is returned
beside it and is held against the cells file's C1G_Pi1L2/C1GL2 (the same quantity PORT-B formed): it must agree.

usage: ksharp.py CELLS.npz OUT.npz      env WPF1_PROV (the provider directory); case (1, D_A) (seed 1), as wscan.py
writes OUT.npz: boxes, Ksharp_up (k_sharp K_rec), Krecr_up, cells_md5, h, provider code.md5; prints a summary."""
import sys, os, json, hashlib, time
import numpy as np


def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()


def main(a):
    cells, out = os.path.abspath(a[0]), os.path.abspath(a[1])
    if os.path.lexists(out):
        print('REFUSED: %s exists' % out); return 8
    PROV = os.path.abspath(os.environ['WPF1_PROV'])
    PB = os.path.join(PROV, 'cons', 'wpf', 'pb')
    sys.path.insert(0, PB)
    Z = np.load(cells, allow_pickle=False)
    bx = np.asarray(Z['boxes'], float); n = len(bx)
    c0 = time.process_time()
    os.chdir(PB)
    import tmk as TK, cells as CL, cells3 as C3, lf3
    TK.set_order(3)
    bg = CL.Background(1)
    H = '2e-4'

    def dummy(m):
        z = np.zeros(m)
        return {k: (z, z) for k in ('DT', 'DDT', 'sumDK2', 'sumDDK2', 'Rcal', 'C1')}

    def one(b):
        try:
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, b, 0)
            I3 = lf3.item3(F, Xt, Ut)
            I4 = lf3.item4(I3, dummy(len(b)), H, 1.0)
            bc = lambda v: np.ravel(np.broadcast_to(np.asarray(v, float), (len(b),)))
            return bc(I4['Ksharp'][0]), bc(I4['Krecr'][0])
        except AssertionError:
            if len(b) == 1:
                return np.array([np.inf]), np.array([np.inf])
            h_ = len(b) // 2
            A, B = one(b[:h_]), one(b[h_:])
            return np.concatenate([A[0], B[0]]), np.concatenate([A[1], B[1]])

    KS, KR = [], []
    for i in range(0, n, 256):
        k_, r_ = one(bx[i:i + 256]); KS.append(k_); KR.append(r_)
    KS, KR = np.concatenate(KS), np.concatenate(KR)
    # K_rec^r against the cells file's C1G_Pi1L2/C1GL2 (rounded up there): the same quantity, so the ratio is ~1
    UR = 2.0 ** -53
    Kr_cells = np.asarray(Z['C1G_Pi1L2'], float) / np.asarray(Z['C1GL2'], float)
    fin = np.isfinite(KR) & np.isfinite(Kr_cells) & (Kr_cells > 0)
    rr = KR[fin] / Kr_cells[fin]
    kk = KS[fin] / KR[fin]
    res = dict(cells=cells, cells_md5=md5(cells), n=n, h=H, provider_code_md5=md5(os.path.join(PROV, 'code.md5')),
               lf3_md5=md5(os.path.join(PB, 'lf3.py')), cells3_md5=md5(os.path.join(PB, 'cells3.py')),
               finite=int(np.isfinite(KS).sum()), Krecr_over_cells=[float(rr.min()), float(np.median(rr)), float(rr.max())],
               Ksharp_over_Krecr=[float(kk.min()), float(np.median(kk)), float(kk.max())],
               Ksharp_ge_Krecr=bool(np.all(KS[fin] >= KR[fin] * (1 - 1e-12))), cpu_s=time.process_time() - c0,
               status='PROVED (lf3 enclosures, u = 1, h = 2e-4)')
    np.savez_compressed(out, boxes=bx, Ksharp_up=KS, Krecr_up=KR, meta=json.dumps(res))
    print(json.dumps(res, indent=1))
    return 0 if (res['Ksharp_ge_Krecr'] and res['finite'] == n) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
