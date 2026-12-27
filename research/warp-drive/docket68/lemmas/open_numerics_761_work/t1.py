import numpy as np,time
from thick import *
# static stays; layer oscillation frequency
s=Thick(1.,np.radians(80),np.radians(80),401); y0=s.y.copy(); t=time.time(); print(s.run(100.),np.abs(s.y-y0).max(),'sec',time.time()-t, 'R',s.R[0],s.R[-1])
# kick: every layer U = eps*r  -> frequency 2a^2/r^3
s=Thick(1.,np.radians(80),np.radians(80),401); 
# consistent perturbation: change W,U keep constraints: choose U=eps*g(R), M(R) from ham constraint? use light instead
