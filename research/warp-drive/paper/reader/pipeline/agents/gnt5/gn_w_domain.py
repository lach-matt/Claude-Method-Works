"""Statement W: how large is D = {p : J^-(p) on the faces avoids N}?  Flat model with the paper's lengths.

Minkowski R^{4+1}; corner sphere t = 0, |x| = R0 = 5.1; C_out = {t = R - R0}, C_in = {t = R0 - R};
u = t - R + R0 in [0, 7.2], v = t + R - R0 in [0, 4.5] (C_in reaches R = 1.5 at u = 7.2; R >= 5.1 on C_out).
A grazing family present on the axis-2 generator of C_in is present there for all u (carried from the corner,
S-T5 Section 1.2), so N contains C_in within angle w of axis 2 and C_out within angle w of axis 2 for v <= w (the
corner axis circle).  For p at angle theta_p from axis 2, J^-(p) meets an orbit of angle theta_q on a face exactly
when |theta_p - theta_q| <= psi_max, the largest angle of the past light cone of p at that face point.
So p is in D iff theta_p > w + Delta(p), Delta(p) := max over the relevant face points of psi_max.
Also printed: the cruder Tier 1 bound w + C0 (uv)^(1/2), C0 = 2 sqrt 2 / R_min (thm:loc-cone-development).
"""
import numpy as np

R0 = 5.1; u1 = 7.2; v1 = 4.5; w = 0.05


def psi_max(t, R, tq, Rq):
    if t - tq < abs(R - Rq):
        return -np.inf
    c = (R * R + Rq * Rq - (t - tq) ** 2) / (2 * R * Rq)
    return np.arccos(np.clip(c, -1, 1))


def Delta(u, v, nq=400):
    t = (u + v) / 2; R = R0 + (v - u) / 2
    best = 0.0
    for uq in np.linspace(0, u, nq):                      # C_in, all u' <= u
        best = max(best, psi_max(t, R, uq / 2, R0 - uq / 2))
    for vq in np.linspace(0, min(v, w), 20):               # C_out near the corner
        best = max(best, psi_max(t, R, vq / 2, R0 + vq / 2))
    return best


us = np.linspace(0, u1, 73); vs = np.linspace(0, v1, 46)
th_min = np.array([[w + Delta(u, v) for v in vs] for u in us])
cover = np.clip((np.pi / 2 - th_min) / (np.pi / 2), 0, 1)
print(f"w = {w}.  Fraction of the orbit-space rectangle [0,{u1}] x [0,{v1}] x [0, pi/2] in D (one grazing axis): "
      f"{cover.mean():.3f}")
print(f"  (u, v) with D empty at every angle: {np.mean(th_min >= np.pi / 2):.3f} of the rectangle")
both = np.clip((np.pi / 2 - 2 * th_min) / (np.pi / 2), 0, 1)
print(f"  if a grazing family sits at both axes (symmetric case): fraction in D = {both.mean():.3f}, "
      f"(u,v) with D empty: {np.mean(2 * th_min >= np.pi / 2):.3f}")
print("\n theta_min(u, v) - w = Delta (radians); rows u, columns v")
print("   u\\v " + " ".join("%6.2f" % v for v in vs[::9]))
for i in range(0, len(us), 8):
    print(" %5.2f " % us[i] + " ".join("%6.3f" % (th_min[i, j] - w) for j in range(0, len(vs), 9)))
Rmin = R0 - u1 / 2
C0 = 2 * np.sqrt(2) / Rmin
print(f"\nTier 1 bound C0 (uv)^(1/2) with C0 = 2 sqrt2 / R_min = {C0:.3f}; at (u,v) = (1,1): {C0:.3f}, true Delta: {Delta(1.0, 1.0):.3f};"
      f" at (7.2, 4.5): {C0*np.sqrt(u1*v1):.2f}, true Delta: {Delta(u1, v1):.3f}")
# where D still reaches deep: the largest uv with Delta < pi/2 - w along v = u * v1/u1
for frac in [0.1, 0.25, 0.5]:
    u = frac * u1; v = frac * v1
    print(f"  diagonal point (u, v) = ({u:.2f}, {v:.2f}): Delta = {Delta(u, v):.3f} rad -> D reaches angles theta > {w + Delta(u, v):.3f}")
