"""GN-M3, second run: a non-constant eta(z, r) (so that the umbilic cancellation of a constant perturbation of H plays no
role) and smaller depths, tilted slicing only, and the untilted value at d = 0 against (c r^2)^N."""
import numpy as np
from gn_m3_residual import W_and_H, sigma_state, sigma_true_closed
from scipy.optimize import brentq

def run(a1, a2, Nord, zF0=5.6):
    eta = lambda z, r: 1 + 3 * r * r + (z - zF0) / 5
    print(f"=== a1={a1}, a2={a2}, N={Nord}, eta = 1 + 3 r^2 + (z - {zF0})/5")
    Htrue = lambda z, r: W_and_H(z, r, a1, a2, 'T')[3]
    WF = W_and_H(zF0, 1e-9, a1, a2, 'T')[0]
    sdef = lambda z, r: W_and_H(z, r, a1, a2, 'T')[0] - WF
    zface = lambda r: brentq(lambda z: W_and_H(z, r, a1, a2, 'T')[0] - WF, zF0 - 0.3, zF0 + 0.3, xtol=1e-15)
    Hhat = lambda z, r: Htrue(z, r) + eta(z, r) * sdef(z, r) ** Nord
    ds = [0.0, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2]
    print("  [T]  r_x  " + "  ".join("d=%-9.0e" % d for d in ds) + "  local slopes")
    for rx in [0.1, 0.3]:
        zf = zface(rx)
        row = [sigma_state(zf + d, rx, Hhat) - sigma_true_closed(zf + d, rx, a1, a2, 'T') for d in ds]
        sl = [np.log(abs(row[i + 1] / row[i])) / np.log(ds[i + 1] / ds[i]) for i in range(1, len(ds) - 1)]
        print("       %.1f  " % rx + "  ".join("%+.3e" % v for v in row) + "   " + " ".join("%.2f" % s for s in sl))
    # untilted at d = 0 against (c r^2)^N, c of S-T5 (2.1)
    HU = lambda z, r: W_and_H(z, r, a1, a2, 'U')[3]
    sU = lambda z, r: np.hypot(z, r) - zF0
    HUhat = lambda z, r: HU(z, r) + eta(z, r) * sU(z, r) ** Nord
    d = zF0 - a1
    c = (a2 ** 2 - a1 ** 2) / (2 * (a1 + d) * (a2 ** 2 + d * a1))
    print("  [U]  r_x   Res(d=0)      Res/(c r^2)^N")
    for rx in [0.05, 0.1, 0.2, 0.3]:
        zf = np.sqrt(zF0 ** 2 - rx ** 2)
        res = sigma_state(zf, rx, HUhat) - sigma_true_closed(zf, rx, a1, a2, 'U')
        print("       %.2f  %+.4e   %+.4e" % (rx, res, res / (c * rx * rx) ** Nord))

run(0.5, 1 / 3, 2)
run(3.0, 1.0, 2)
run(3.0, 1.0, 4)
