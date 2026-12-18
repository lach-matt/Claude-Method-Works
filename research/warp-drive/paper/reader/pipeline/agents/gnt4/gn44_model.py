"""GN4-4: the cheap independent test of the continuation along the generators.

Flat 1+2 dimensions, u = t - x, v = t + x, y in S^1 (period 2 pi):  box = -4 d_u d_v + d_y^2.
  Model A (linear jets):    box phi = d_u phi * d_v phi
  Model B (Luk, Riccati):   box phi = (d_u phi)^2
Characteristic data on {u = 0} (0 <= v <= V1) and on {v = 0} (0 <= u <= U1), agreeing at the corner.

(1) Jets on C_out = {u = 0}: w := d_u phi solves, along each generator,
      A:  d_v w = -(d_v phi / 4) w + (d_y^2 phi)/4                (linear: bounded on [0, V1])
      B:  d_v w = -w^2/4 + (d_y^2 phi)/4                          (Riccati: blows up if w is very negative)
    integrated directly from the data.
(2) The characteristic problem solved by the second-order diamond scheme (predictor-corrector, spectral d_y^2),
    marching in u; for each v the width W(v) := sup{u : the solution stays bounded on [0, u] x [0, v] x S^1}
    is recorded. The continuation argument predicts inf_v W(v) > 0 for A; for B it must fail where the jet
    blows up (W(v) -> 0 as v -> v*).
"""
import numpy as np


def jets_on_face(model, f, fv, fyy, V1, nv=4001, w0=None):
    v = np.linspace(0, V1, nv)
    w = np.array(w0, dtype=float)
    out = [np.max(np.abs(w))]
    dv = v[1] - v[0]
    def rhs(vv, ww):
        if model == 'A':
            return -(fv(vv) / 4) * ww + fyy(vv) / 4
        return -ww**2 / 4 + fyy(vv) / 4
    for k in range(nv - 1):
        vv = v[k]
        k1 = rhs(vv, w); k2 = rhs(vv + dv / 2, w + dv / 2 * k1)
        k3 = rhs(vv + dv / 2, w + dv / 2 * k2); k4 = rhs(vv + dv, w + dv * k3)
        w = w + dv / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(np.max(np.abs(w)) if np.all(np.isfinite(w)) else np.inf)
        if not np.all(np.isfinite(w)) or np.max(np.abs(w)) > 1e8:
            out += [np.inf] * (nv - 2 - k)
            break
    return v, np.array(out)


def solve(model, F, G, U1, V1, h, Ny=32, blow=1e6):
    """F(v, y) data on u = 0, G(u, y) data on v = 0. Returns grid and the bounded-width function W(v)."""
    y = np.linspace(0, 2 * np.pi, Ny, endpoint=False)
    kk = np.fft.fftfreq(Ny, d=1.0 / Ny)
    def dyy(f):
        return np.real(np.fft.ifft(-(kk**2) * np.fft.fft(f, axis=-1), axis=-1))
    nu, nv = int(round(U1 / h)) + 1, int(round(V1 / h)) + 1
    u = np.linspace(0, U1, nu); v = np.linspace(0, V1, nv)
    prev = np.array([F(vv, y) for vv in v])          # row u = 0
    alive = np.ones(nv, dtype=bool)                   # bounded so far at (u_i, v_j) for all v' <= v_j
    W = np.full(nv, U1)
    for i in range(nu - 1):
        cur = np.empty_like(prev)
        cur[0] = G(u[i + 1], y)
        for j in range(nv - 1):
            a, b, c = prev[j], cur[j], prev[j + 1]        # (i,j), (i+1,j), (i,j+1)
            d = b + c - a                                  # predictor
            for _ in range(3):
                pu = ((b - a) + (d - c)) / (2 * h)
                pv = ((c - a) + (d - b)) / (2 * h)
                pyy = dyy(0.25 * (a + b + c + d))
                N = pu * pv if model == 'A' else pu**2
                d = b + c - a + (h * h / 4) * (pyy - N)
            cur[j + 1] = d
        bad = ~np.isfinite(cur).all(axis=1) | (np.abs(cur).max(axis=1) > blow)
        bad = np.logical_or.accumulate(bad)            # past sets: once bad at v_j, bad beyond
        newly = alive & bad
        W[newly] = u[i]
        alive &= ~bad
        cur[bad] = np.nan
        prev = cur
        if not alive.any():
            break
    return u, v, W


if __name__ == '__main__':
    np.seterr(all='ignore')
    U1, V1 = 1.0, 3.0
    # Model A data: large, y-dependent; on v = 0 a profile that drives phi -> -infinity in the interior
    FA = lambda vv, y: -2.5 * np.sin(vv) * (1 + 0.4 * np.cos(y))
    GA = lambda uu, y: 4 * np.log(1 - 0.5 * uu * (1 + 0.2 * np.sin(y)))
    # Model B data (Luk's sign): phi = 0 on u = 0; d_u phi = -C near the corner on v = 0
    C = 2.0
    FB = lambda vv, y: 0.0 * y
    GB = lambda uu, y: -C * uu * (1 + 0.2 * np.cos(y))
    yv = np.linspace(0, 2 * np.pi, 32, endpoint=False)
    kk = np.fft.fftfreq(32, d=1.0 / 32)
    d_yy = lambda f: np.real(np.fft.ifft(-(kk**2) * np.fft.fft(f)))
    # (1) jets on the face
    fvA = lambda vv: -2.5 * np.cos(vv) * (1 + 0.4 * np.cos(yv))
    fyyA = lambda vv: d_yy(FA(vv, yv))
    w0A = -2.0 * (1 + 0.2 * np.sin(yv))              # d_u G at u = 0
    vA, mA = jets_on_face('A', FA, fvA, fyyA, V1, w0=w0A)
    print(f'(1) model A: max_y |d_u phi| on u = 0 at v = 0, 1, 2, 3: '
          + ', '.join(f'{mA[np.argmin(abs(vA - q))]:.4f}' for q in (0, 1, 2, 3)))
    w0B = -C * (1 + 0.2 * np.cos(yv))
    vB, mB = jets_on_face('B', FB, lambda vv: 0 * yv, lambda vv: 0 * yv, V1, w0=w0B)
    vstar = vB[np.argmax(~np.isfinite(mB))] if np.any(~np.isfinite(mB)) else None
    print(f'(1) model B: max_y |d_u phi| on u = 0 at v = 0, 0.5, 1, 1.5: '
          + ', '.join(f'{mB[np.argmin(abs(vB - q))]:.4f}' for q in (0, 0.5, 1, 1.5))
          + f'; blows up at v* = {vstar:.4f} (exact 4/(C*1.2) = {4 / (C * 1.2):.4f})')
    # (2) characteristic problem
    for h in (0.02, 0.01):
        u, v, W = solve('A', FA, GA, U1, V1, h)
        print(f'(2) model A, h = {h}: width W(v) at v = 0, 1, 2, 3: '
              + ', '.join(f'{W[np.argmin(abs(v - q))]:.3f}' for q in (0, 1, 2, 3))
              + f'; min over the face {W.min():.3f}; interior blow-up present: {W.min() < U1}')
    for h in (0.02, 0.01, 0.005):
        u, v, W = solve('B', FB, GB, U1, V1, h)
        qs = (0.5, 1.0, 1.4, 1.6, 1.65)
        print(f'(2) model B, h = {h}: W(v) at v = ' + ', '.join(f'{q}' for q in qs) + ': '
              + ', '.join(f'{W[np.argmin(abs(v - q))]:.3f}' for q in qs)
              + f'; W = 0 from v = {v[np.argmax(W <= 0)] if np.any(W <= 0) else None}')
