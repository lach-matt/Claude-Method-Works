from mpmath import iv, mp
iv.prec = 200; mp.dps = 40
def show(name, x, d=9): print(f"{name:55s} [{mp.nstr(mp.mpf(x.a),d)}, {mp.nstr(mp.mpf(x.b),d)}]")
ln = iv.log; L10 = ln(10)
m=1456; n=1455
# Step A
show("ln 1456", ln(1456)); show("1455 ln 2", 1455*ln(2)); show("(1/2) ln 1455", ln(1455)/2)
numA = 1455*ln(2) - ln(1455)/2 + 1454
show("numA", numA); show("numA/1456", numA/1456)
lnC = ln(1456) + numA/1456
show("ln C_(1,1456) >=", lnC); show("log10 C >=", lnC/L10)
# Step B
show("ln 1456.5", ln(iv.mpf('1456.5'))); show("1456.5 ln 1456.5", iv.mpf('1456.5')*ln(iv.mpf('1456.5')))
show("1.5 ln 1.5", iv.mpf('1.5')*ln(iv.mpf('1.5')))
lfm = iv.mpf('1456.5')*ln(iv.mpf('1456.5')) - 1455 - iv.mpf('1.5')*ln(iv.mpf('1.5'))
show("ln 1456! >= (midpoint)", lfm)
s = iv.pi/5776
show("s = pi/5776", s); show("ln s", ln(s)); show("s^2/6", s**2/6); show("ln(1 - s^2/6)", ln(1-s**2/6))
t12 = 12*ln(s*(1-s**2/6)); show("12 ln(s - s^3/6)", t12)
show("1444/5775", iv.mpf(1444)/5775)
show("ln(5776/3)", ln(iv.mpf(5776)/3)); show("1456 ln(5776/3)", 1456*ln(iv.mpf(5776)/3))
lnM = lfm + t12 - 1443 - iv.mpf(1444)/5775 + 1456*ln(iv.mpf(5776)/3)
show("ln M_1456 >= (c_e>1)", lnM); show("log10 M_1456 >=", lnM/L10); show("ln M /1456", lnM/1456); show("log10 M^(1/m)", lnM/1456/L10)
# Step C
show("ln(32 pi)", ln(32*iv.pi)); show("ln2/1456", ln(2)/1456)
lnB = ln(32*iv.pi) - ln(2)/1456 + lnC + lnM/1456
show("ln B_1456 >=", lnB); show("log10 B >=", lnB/L10)
e = iv.mpf(1456)/1442
show("1456/1442", e)
lnL = -e*lnB
show("ln Lam4 <=", lnL); show("log10 Lam4 <=", lnL/L10); show("Lam4(0) <=", iv.exp(lnL)*10**12)
show("ln(2.709e-12)", ln(iv.mpf('2.709e-12')))
# with c_e > 1.3240867
lnL2 = -e*(lnB + ln(iv.mpf('1.3240867'))/1456); show("Lam4 with c_e>1.3240867", iv.exp(lnL2)*10**12)
# Delta tau at P* and equality point
q_hi = iv.mpf('0.5627922'); dt = iv.mpf(13)/2 - q_hi; show("Dtau P* >", dt); show("Dtau/(2pi) P* >", dt/(2*iv.pi))
dtup = iv.mpf(13)/2 - iv.mpf('0.5627915'); show("Dtau/(2pi) P* <", dtup/(2*iv.pi))
qe = (iv.mpf(227)/192)**(iv.mpf(1)/4); show("(227/192)^(1/4)", qe); show("Dtau eq", iv.mpf(13)/2-qe); show("Dtau eq/(2pi)", (iv.mpf(13)/2-qe)/(2*iv.pi))
a = dt/(2*iv.pi); b = iv.mpf('0.945'); f = iv.mpf('1.0097')
fac = (b/a)**f; show("(0.945/a)^1.0097", fac); show("Lam4(0)*(b/a)^f (x1e12)", iv.exp(lnL)*fac*10**12)
# K>=7 crude: beta(m) = ln(256 pi/(3e)) + 3 ln m - (14 ln2 + 3/2 + 12.5 ln m)/m
def beta(mm): return ln(256*iv.pi/(3*iv.e)) + 3*ln(mm) - (14*ln(2) + iv.mpf(3)/2 + iv.mpf(25)/2*ln(mm))/mm
show("ln(256pi/(3e))", ln(256*iv.pi/(3*iv.e)))
for mm in (1568,1680):
    show(f"beta({mm})", beta(mm)); show(f"log10 beta({mm})", beta(mm)/L10)
show("Lam4 K=7 <= B^(-1568/1554)", iv.exp(-beta(1568)*iv.mpf(1568)/1554)*10**12)
show("Lam4 K>=8 <= B^-1", iv.exp(-beta(1680))*10**12)
