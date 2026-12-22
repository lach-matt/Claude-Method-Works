from flint import arb, ctx
import sys
sys.path.insert(0, '.')
ctx.prec = 200
exec(open('check.py').read().split("def vfun")[0])  # helpers only
def vfun(r): return 2*(r-10) + ((11*(r-1))/(9*(r+1))).log()
def f(r): return 1 - 1/(r*r)
rs = I("10.24756039", "10.24756040"); re = I("11.73508635", "11.73508636")
f10 = f(arb(10)); ep2 = f(re)/(2*f10); em2 = f(rs)/(2*f10)
ell = (re-rs)/2
sqrt2 = arb(2).sqrt()
le("r_s^(-3/2) <= 0.0304839", rs**(-arb(3)/2), "0.0304839")
le("sqrt2 + 2(2/3)^(3/2) <= 2.502876", sqrt2 + 2*(arb(2)/3)**(arb(3)/2), "2.502876")
le("1/(2 sqrt10) <= 0.1581139", 1/(2*arb(10).sqrt()), "0.1581139")
# |h'| max on [-1,1] equals (2/3)^(3/2)
import math
mx = max(math.sqrt(2)*abs(x)*(1+x*x)**-1.5 for x in [i/100000 for i in range(-100000,100001)])
print("  max |h'| sampled:", mx, " (2/3)^(3/2) =", (2/3)**1.5)
seeds = {
 "seed1": dict(lam=arb(1), Wb=A("1.99e-3"), X="0.025895", Xp="0.034817",
   phi="0.0152420", p="0.0381489", Th="0.0473155", a="0.0033976", b="0.00024659", c="0.0025270",
   d="0.0492402", fprod="0.0528844", ff="0.05251", ex="1.010214", z="0.03106", s="0.03111", K="0.1038"),
 "seed2": dict(lam=1/arb(10).sqrt(), Wb=A("8.55e-4"), X="0.011112", Xp="0.014940",
   phi="0.00481993", p="0.0120637", Th="0.0310142", a="0.0014580", b="0.00010582", c="0.0010844",
   d="0.0314220", fprod="0.0329859", ff="0.03275", ex="1.003219", z="0.01924", s="0.01928", K="0.09194")}
for nm, S in seeds.items():
    print("---", nm)
    lam = S["lam"]
    # printed chain
    if nm == "seed1":
        phib = A("0.5")*A("0.0304839")
    else:
        phib = A("0.1581139")*A("0.0304839")
    le(nm+" phibar <= "+S["phi"], phib, S["phi"])
    le(nm+" phibar true <= "+S["phi"], lam/2*rs**(-arb(3)/2), S["phi"])
    le(nm+" pbar <= "+S["p"], A("2.502876")*A(S["phi"]), S["p"])
    le(nm+" Thetabar <= "+S["Th"], (A("9")/8*S["Wb"]).sqrt(), S["Th"])
    le(nm+" Xbar'/r_s <= "+S["a"], A(S["Xp"])/rs, S["a"])
    le(nm+" Xbar/r_s^2 <= "+S["b"], A(S["X"])/rs**2, S["b"])
    le(nm+" Xbar/r_s <= "+S["c"], A(S["X"])/rs, S["c"])
    le(nm+" Theta(1+X/r_s+p) <= "+S["d"], A(S["Th"])*(1+A(S["c"])+A(S["p"])), S["d"])
    le(nm+" a+b+d <= "+S["fprod"], A(S["a"])+A(S["b"])+A(S["d"]), S["fprod"])
    le(nm+" 0.992739 x "+S["fprod"]+" <= "+S["ff"], A("0.992739")*A(S["fprod"]), S["ff"])
    le(nm+" e^(2 phibar/3) <= "+S["ex"], (2*A(S["phi"])/3).exp(), S["ex"])
    le(nm+" zeta bar = 2 e^(..) 3 ff/r_s <= "+S["z"], 2*A(S["ex"])*3*A(S["ff"])/rs, S["z"])
    sv = sqrt2*(A("4.6464e-4")**2 + A("0.501384")*A(S["z"])**2).sqrt()
    le(nm+" sqrt2(...)^(1/2) <= "+S["s"], sv, S["s"])
    le(nm+" K1 <= 0.072657 + "+S["s"]+" <= "+S["K"], A("0.072657")+A(S["s"]), S["K"])
    # full true chain without intermediate rounding
    Wb = S["Wb"]
    Xt = 2*ell**2*Wb*re/(1-2*ell**2*Wb); Xpt = 2*ell*Wb*(re+Xt)
    phit = lam/2*rs**(-arb(3)/2); pt = (sqrt2 + 2*(arb(2)/3)**(arb(3)/2))*phit
    Tht = (arb(9)/8*Wb).sqrt()
    fft = f(re)*(Xpt/rs + Xt/rs**2 + Tht*(1+Xt/rs+pt))
    zt = 2*(2*phit/3).exp()*3*fft/rs
    st = sqrt2*((1/(2*rs**3))**2 + ep2*zt**2).sqrt()
    Kt = st + 3*f(re)/(4*rs)
    print("  true chain: fbar", fft.str(8), " zeta", zt.str(8), " sqrt-term", st.str(8), " K1 bound", Kt.str(8))
    le(nm+" K1 (true chain) <= "+S["K"], Kt, S["K"])
# thm (b)
le("e^0.3114 <= 1.3654", A("0.3114").exp(), "1.3654")
le("e^0.27582 <= 1.3177", A("0.27582").exp(), "1.3177")
le("3*0.1038 = 0.3114", A("0.3114")-3*A("0.1038"), "0")
le("c_R seed1 <= 1.2006", 9*A("1.001142")*A("1.3654")/A("10.24756039"), "1.2006")
le("c_R seed2 <= 1.1587", 9*A("1.001142")*A("1.3177")/A("10.24756039"), "1.1587")
lt("0.8329*1.2006 < 1", A("0.8329")*A("1.2006"), "1")
lt("0.8630*1.1587 < 1", A("0.8630")*A("1.1587"), "1")
for nm, K, eps in [("seed1","0.1038","0.8329"),("seed2","0.09194","0.8630")]:
    cR = 9*(ep2/em2).sqrt()*(3*A(K)).exp()/rs
    print("  true c_R", nm, cR.str(8), " max eps_R/kappa_m =", (1/cR).str(8))
    lt(nm+" eps*c_R (true) < 1", A(eps)*cR, "1")
# thm (c)
le("sqrt2 (8/7)^(1/2) <= 1.511858", sqrt2*(arb(8)/7).sqrt(), "1.511858")
le("sqrt5 + 1/4 <= 2.486068", arb(5).sqrt()+arb(1)/4, "2.486068")
le("4.996 chain", A("1.511858")*A("1.875")*A("2.486068")*A("0.501384")/A("0.707277"), "4.996")
c_true = sqrt2*(arb(8)/7).sqrt()*arb(3)/2*arb(5)/4*(arb(5).sqrt()+arb(1)/4)*ep2/em2.sqrt()
print("  true constant", c_true.str(10))
le("3*4.996 = 14.988", 3*A("4.996"), "14.988")
le("e^0.33 <= 1.39097", A("0.33").exp(), "1.39097")
le("14.988*1.39097 <= 20.9", A("14.988")*A("1.39097"), "20.9")
# placement remark numbers
le("0.495 = f(10)/2", A("0.495")-f10/2, "0")
ge("0.495^(3/2) >= 0.3482", (f10/2)**(arb(3)/2), "0.3482")
# sqrt2 min Omega on N1 (report)
ge("sqrt2 e- >= 1.0002", sqrt2*em2.sqrt(), "1.0002")
print("FAILS:", fails)
