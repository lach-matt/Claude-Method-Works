from mpmath import mp, mpf, log, pi, sin, e, exp, loggamma, factorial, iv, findroot
from fractions import Fraction as F
mp.dps = 60
m=1456; n=m-1
# closed form C_(1,m)
lnC_exact = log(m) + (n*log(2*n) - loggamma(n+1))/m
print("ln C exact", lnC_exact, "log10", lnC_exact/log(10))
# direct min check
a=2*n**2
def br(k): return a*k**(-1) + k**(m-1)/factorial(m-1)
kopt=(a*1/((m-1)/factorial(m-1)))**(mpf(1)/m)
print("direct min ln", log(br(kopt)), "kopt", kopt)
# first form lower bound
ff = log(m) + (n*log(2)+n-1-log(n)/2)/m
print("first form", ff)
print("ln1456",log(1456),"1455ln2",1455*log(2),"half ln1455",log(1455)/2)
print("numerator", 1455*log(2)+1454-log(1455)/2, "/1456", (1455*log(2)+1454-log(1455)/2)/1456)
sf = log(2*e*m) - (log(2*e**2)+log(m)/2)/m
print("second form", sf)
# M_1456 bound
s = pi/5776; w = s**2/6
print("s",s,"w",w, "w/(1-w)", w/(1-w))
mid = mpf('1456.5')*log(mpf('1456.5')) - 1455 - mpf('1.5')*log(mpf('1.5'))
print("midpoint", mid, "exact lnfact", loggamma(1457))
g1 = mid; g2 = 12*log(s) - 12*mpf(10)**-7; g3 = -(1443 + mpf(1444)/5775); g4 = 1456*log(mpf(5776)/3)
print("1456.5 ln1456.5", mpf('1456.5')*log(mpf('1456.5')), "1.5ln1.5", mpf('1.5')*log(mpf('1.5')), "ln s", log(s), "1444/5775", mpf(1444)/5775, "1456ln(5776/3)", g4)
print("groups", g1, g2, g3, g4)
lnM = g1+g2+g3+g4
print("lnM lower", lnM, "/1456", lnM/1456)
# exact env value check
t = mpf(1)/2888
env_true_c1 = sin(pi*t/2)**12*exp(1-1/(2*t)-1/(4-2*t))
print("env (c_e=1)", log(env_true_c1), "vs printed lower", g2+g3, "12 ln sin s", 12*log(sin(s)))
print("ln(32pi)", log(32*pi), "ln2/1456", log(2)/1456)
lnB = log(32*pi) - log(2)/1456 + ff + lnM/1456
print("lnB from first-form + midpoint", lnB)
printed = mpf('4.610465') - mpf('0.000477') + mpf('8.972244') + mpf('12.796221')
print("printed sum", printed)
print("1456/1442*26.378453", mpf(1456)/1442*mpf('26.378453'))
print("ln(2.709e-12)", log(mpf('2.709e-12')))
print("Lambda4 bound via lnB", exp(-mpf(1456)/1442*lnB))
# best: exact C, exact factorial, c_e=1
lnM_exact_c1 = loggamma(1457) + log(env_true_c1) - 1456*log(mpf(3)/5776)
lnB_best = log(32*pi) - log(2)/1456 + lnC_exact + lnM_exact_c1/1456
print("exact inputs c_e=1:", exp(-mpf(1456)/1442*lnB_best))
lnB_best2 = lnB_best + log(mpf('1.3240867'))/1456
print("exact inputs c_e>1.3240867:", exp(-mpf(1456)/1442*lnB_best2))
# K>=7
def beta(m): m=mpf(m); return log(256*pi/(3*e)) + 3*log(m) - (14*log(2)+mpf(3)/2+mpf(25)/2*log(m))/m
print("ln(256pi/3e)", log(256*pi/(3*e)), "ln1568", log(1568), "ln1680", log(1680))
print("beta1568", beta(1568), "beta1680", beta(1680))
print("1568/1554*26.598", mpf(1568)/1554*mpf('26.598'), "e^-26.837", exp(-mpf('26.837')), "e^-26.809", exp(-mpf('26.809')))
# check beta matches the actual lnB lower bound composition at general m
def lnB_lower_general(m):
    m=mpf(m)
    lc = log(2*e*m) - (log(2*e**2)+log(m)/2)/m
    lM = (mpf(1)/2 - 12*log(2*m) + m*log(4*m**2/(3*e**2)))/m
    return log(32*pi) - log(2)/m + lc + lM
print("composed vs beta", lnB_lower_general(1568), beta(1568))
# ratio bound exponent
print("1456/1442", mpf(1456)/1442)
