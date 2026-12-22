"""tau = vhat(v) - R(u,v) on the background rectangle, by a second-order characteristic scheme.
Purpose: decide whether chapter 81's tau-slices through the far corner of Q1 meet both faces inside the data."""
import numpy as np
co = np.load('cone_out.npy'); ci = np.load('cone_in.npy')
h = 0.005; U1, V1 = 7.5, 5.0
nu, nv = int(round(U1/h)) + 1, int(round(V1/h)) + 1
ug = np.linspace(0, U1, nu); vg = np.linspace(0, V1, nv)
R = np.zeros((nu, nv)); S = np.zeros((nu, nv))
R[0, :] = np.interp(vg, co[0], co[1]); R[:, 0] = np.interp(ug, ci[0], ci[1])
S[0, :] = 0.5*np.log(0.5); S[:, 0] = 0.5*np.log(0.5)
def rhs(Rv_, Su_, Ru, Rv):
    q = np.exp(2*Su_) + 2*Ru*Rv
    return -q/Rv_, 1.5*q/Rv_**2
for i in range(1, nu):
    for j in range(1, nv):
        # predictor with values at the three known corners
        Rm = (R[i-1, j] + R[i, j-1])/2; Sm = (S[i-1, j] + S[i, j-1])/2
        Ru = (R[i, j-1] - R[i-1, j-1] + R[i, j] - R[i-1, j] if False else 2*(R[i, j-1] - R[i-1, j-1]))/(2*h)
        Rv = (R[i-1, j] - R[i-1, j-1])/h
        a, b = rhs(Rm, Sm, Ru, Rv)
        Rp = R[i-1, j] + R[i, j-1] - R[i-1, j-1] + h*h*a
        Sp = S[i-1, j] + S[i, j-1] - S[i-1, j-1] + h*h*b
        for _ in range(2):  # corrector: midpoint values
            Rm = (R[i-1, j-1] + R[i-1, j] + R[i, j-1] + Rp)/4; Sm = (S[i-1, j-1] + S[i-1, j] + S[i, j-1] + Sp)/4
            Ru = (R[i, j-1] + Rp - R[i-1, j-1] - R[i-1, j])/(2*h); Rv = (R[i-1, j] + Rp - R[i-1, j-1] - R[i, j-1])/(2*h)
            a, b = rhs(Rm, Sm, Ru, Rv)
            Rp = R[i-1, j] + R[i, j-1] - R[i-1, j-1] + h*h*a
            Sp = S[i-1, j] + S[i, j-1] - S[i-1, j-1] + h*h*b
        R[i, j] = Rp; S[i, j] = Sp
vhat = np.interp(vg, co[0], co[4])
tau = vhat[None, :] - R
for (uq, vq) in [(5.7, 4.5), (7.2, 4.5), (7.2, 5.0), (7.5, 5.0)]:
    i = int(round(uq/h)); j = int(round(vq/h))
    print(f'(u,v)=({uq},{vq}): R={R[i,j]:.4f}, tau={tau[i,j]:.4f};  C_in: tau(u,0)={-R[i,0]:.4f};  C_out: tau(0,v)={tau[0,j]:.4f}')
print('min over grid of R:', R.min())
