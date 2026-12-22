from fractions import Fraction as F
from math import floor
import mpmath as mp
mp.mp.dps=40
d0lo = F('1.333332740741267489126658250e-6'); d0hi = F('1.333332740741267489126658252e-6')
d1lo = F('3.333330462964850822194855e-7');    d1hi = F('3.333330462964850822194865e-7')
e0lo = F('5.55555327160248712250e-13');        e0hi = F('5.55555327160248716252e-13')
ylo = F('0.847129468486787267383865'); yhi = F('0.847129468486787267383866')
print(floor(ylo/d1hi), floor(yhi/d1lo), floor(4*ylo/d0hi), floor(4*yhi/d0lo))
n = 2541390
th_lo = ylo - n*d1hi; th_hi = yhi - n*d1lo
print('p_n-1 =', floor(th_lo/e0hi), floor(th_hi/e0lo), 'theta/eps0 in', float(th_lo/e0hi), float(th_hi/e0lo))
c0 = 2541391*d1lo - yhi; print('p=0 cand >', float(c0))
# also print 1/(2 d0 d1) bound
print(float(1/(2*d0lo*d1lo)))
