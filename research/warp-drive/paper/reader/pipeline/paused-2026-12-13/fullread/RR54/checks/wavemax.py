"""RR54 orientation only (numpy): over the angle zeta and phase theta, the operator and Frobenius norms of W_TT
divided by A env r^(-3/2); checks the chapter's description of X* (theta-angle 0) as where the wave is largest."""
import numpy as np
z = np.linspace(-1, 1, 2001)[:, None]
th = np.linspace(0, 2*np.pi, 2001)[None, :]
c2, s2 = (1+z)/2, (1-z)/2
h = np.sqrt(2/(1+z**2))
p1 = h/3*(2*c2*np.cos(th) - s2*np.sin(th))
p2 = h/3*(2*s2*np.sin(th) - c2*np.cos(th))
op = 2*np.maximum(np.maximum(abs(p1), abs(p2)), abs(p1+p2))
fr = 2*np.sqrt(p1**2 + p2**2 + (p1+p2)**2)
i = np.unravel_index(op.argmax(), op.shape); j = np.unravel_index(fr.argmax(), fr.shape)
print("max op  =", op.max(), "at zeta =", z[i[0],0], " (4/3 =", 4/3, ")")
print("max fro =", fr.max(), "at zeta =", z[j[0],0], " (sqrt(8/3) =", np.sqrt(8/3), ")")
