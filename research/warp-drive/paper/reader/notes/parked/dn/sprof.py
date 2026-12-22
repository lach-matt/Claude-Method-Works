"""profile of max_x |s| and max_x |s (1-x^2)| along u on G0's interpolants (FLOAT), to see where beta-hat is large"""
import sys, numpy as np
from numpy.polynomial import chebyshev as Ch
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
a = 1/500; xa, xb = np.arcsinh(-9/a), np.arcsinh(-0.1/a); h = (xb - xa)/2
for f in ('appC_R528_264_40_48.npz', 'appC2_R528_264_40_48.npz'):
    Z = np.load(HERE + '/g0/' + f)
    for u in (-10, -4, -2.03, -1.5, -1.3, -1.2, -1.13):
        t = (np.arcsinh((u+1)/a) - xa)/h - 1
        out = []
        for v in (0.5, 1.5, 2.5, 3.41):
            s = (2*v-4)/3; x = np.linspace(-1, 1, 201)
            val = Ch.chebval3d(np.full_like(x, t), np.full_like(x, s), x, Z['s'])
            out.append('%.3f' % np.max(np.abs(0.5*np.sqrt(1-x**2)*val)))
        print(f[:5], 'u=%6.2f' % u, 'max|beta| at v=0.5,1.5,2.5,3.41:', ' '.join(out))
