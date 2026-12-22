"""RR42 check 6: numbers of sec:ec-linear quoted from the resolvent chapter.
F_Gamma of the interpolation lemma at kappa_Gamma = 2^(-3/2); the ratios of rem:ec-lower-bounds-observed.
mpmath at 40 digits; exact Fractions for the ratios."""
from mpmath import mp, mpf, sqrt, pi, log, exp, findroot
from fractions import Fraction as Fr
mp.dps = 40
k = mpf(2)**(-mpf(3)/2)
c = pi/(2*k)
f = lambda s: 3*log(s)*exp(-c*s)
# maximiser on s >= 1: f'(s) = 0  <=>  1/s = c log s
s0 = findroot(lambda s: 1/s - c*log(s), 1.2)
FG = exp(f(s0))
print("argmax s0 =", mp.nstr(s0, 12), " F_Gamma = sup exp(...) =", mp.nstr(FG, 12), "<= 1.002659:", FG <= mpf('1.002659'))
assert f(mpf(1)) == 0 and FG <= mpf('1.002659')
# rem:ec-lower-bounds-observed
lower = [Fr('0.450'), Fr('0.250'), Fr('0.147'), Fr('0.0827'), Fr('0.0448'), Fr('0.0241')]
obs   = [Fr('1.132'), Fr('0.618'), Fr('0.336'), Fr('0.181'), Fr('0.0972'), Fr('0.0519')]
band  = [Fr('8.878'), Fr('4.683'), Fr('5.990'), Fr('4.097'), Fr('3.022'), Fr('2.252')]
pr    = [Fr('19.8'), Fr('18.8'), Fr('40.8'), Fr('49.6'), Fr('67.5'), Fr('93.5')]
for lo, ob, bd, p in zip(lower, obs, band, pr):
    print("  lower/observed = %.4f   band/lower = %.3f <= %s : %s" % (float(lo/ob), float(bd/lo), p, bd/lo <= p))
    assert bd/lo <= p
print("ratio range %.1f%% .. %.1f%% (printed 'about 40 to 46 per cent')" % (100*min(float(l/o) for l,o in zip(lower,obs)), 100*max(float(l/o) for l,o in zip(lower,obs))))
# rem:ec-linear-observed: eta threshold 16.48 gamma_C^(-1/2) <-> eta^2 gamma_C/192 = sqrt(2) = nu_min/2 at leading order
print("sqrt(192*sqrt 2) =", mp.nstr(sqrt(192*sqrt(2)), 8), " (printed 'about 16.48')")
