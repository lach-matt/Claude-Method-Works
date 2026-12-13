# Flat slice of Minkowski R^{4+1}; meridional plane (rho1, rho2).
# Face section of an outgoing round cone: circle |x| = R0.
# Leaf of the ellipse family w = t - d_E through the axis-2 point (R0, 0):
# the outer parallel curve of the ellipse rho1^2/a1^2 + rho2^2/a2^2 = 1 at distance d = R0 - a1.
# Compare z = h(y) (z = rho1, y = rho2) for both near y = 0.
import math
def parallel_point(a1, a2, d, t):
    y = (a1*math.cos(t), a2*math.sin(t))
    n = (a2*math.cos(t), a1*math.sin(t)); nn = math.hypot(*n)
    return (y[0] + d*n[0]/nn, y[1] + d*n[1]/nn)
def leaf_h(a1, a2, d, yv):
    # solve for t with second coordinate = yv (bisection), return first coordinate
    lo, hi = 0.0, 0.5
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if parallel_point(a1,a2,d,mid)[1] < yv: lo = mid
        else: hi = mid
    return parallel_point(a1,a2,d,0.5*(lo+hi))[0]
for (a1, a2) in [(0.5, 1/3), (1/3, 0.5)]:
    R0 = 2.0; d = R0 - a1
    print(f"a1={a1:.4f} a2={a2:.4f}  (axis 2; a1>a2 means alpha1>alpha2)")
    for yv in [0.2, 0.1, 0.05, 0.025]:
        hA = leaf_h(a1, a2, d, yv)
        hF = math.sqrt(R0**2 - yv**2)
        pred = 0.5*yv**2*(a2**2 - a1**2)/((a1+d)*(a2**2+d*a1))
        print(f"  y={yv:6.3f}  hA-hF={hA-hF:+.3e}  (hA-hF)/y^2={(hA-hF)/yv**2:+.6f}  predicted coeff={pred/yv**2:+.6f}")
# transverse speed of the family across the face: eta^{-1}(du,dw) = -1 + cos(beta), beta/theta -> |a1^2-a2^2|/(a2^2 + d a1)
