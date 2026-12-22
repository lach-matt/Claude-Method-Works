# Check lem:is-offsets: closed forms and enclosures, exact rational arithmetic + mpmath high precision
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 80
z = F(1,250000)
def D(l): return 4*(l+1)**2*250000**2 + 1000001
print("D1", D(1), "D2", D(2))
# squares
pairs = [("750.000666666370370633744563329125","750.000666666370370633744563329126",562501),
 ("1000000.500000374999812500023437","1000000.500000374999812500023438",D(1)),
 ("1500000.333333629629563785993598","1500000.333333629629563785993599",D(2))]
for a,b,N in pairs:
    A,B = F(a),F(b)
    print(N, A*A < N < B*B, mp.mpf(a)**2, mp.mpf(b)**2)
# I bounds
sq = {562501:(F(pairs[0][0]),F(pairs[0][1])), 'D':(F(pairs[1][0]),F(pairs[1][1])), 'D2':(F(pairs[2][0]),F(pairs[2][1]))}
Ilo = 17+2*z - sq['D'][1]/125000; Ihi = 17+2*z - sq['D'][0]/125000
Iplo = 17+2*z + sq['D'][0]/125000; Iphi = 17+2*z + sq['D'][1]/125000
I2lo = 37+2*z - sq['D2'][1]/125000; I2hi = 37+2*z - sq['D2'][0]/125000
pr = [("9.000003999997000001499999812496","9.000003999997000001499999812504",Ilo,Ihi),
      ("25.000012000002999998500000187496","25.000012000002999998500000187504",Iplo,Iphi),
      ("25.000005333330962963489712051208","25.000005333330962963489712051216",I2lo,I2hi)]
for a,b,lo,hi in pr:
    print("I-encl", F(a) <= lo, hi <= F(b), float(lo-F(a)), float(F(b)-hi))
sqs = [("3.000000666666092592970164438971","3.000000666666092592970164438973",F(pr[0][0]),F(pr[0][1])),
       ("5.000001200000155999812560061301","5.000001200000155999812560061303",F(pr[1][0]),F(pr[1][1])),
       ("5.000000533333067851932844769680","5.000000533333067851932844769682",F(pr[2][0]),F(pr[2][1]))]
for a,b,lo,hi in sqs:
    print("sqrt-encl", F(a)**2 < lo, F(b)**2 > hi, mp.mpf(a)**2, mp.mpf(b)**2)
# true values
zz = mp.mpf(1)/250000
d0 = (mp.sqrt(562501)-750)/500
def d2(l): return (mp.sqrt(1+4*(l+1)**2+2*zz-mp.sqrt(D(l))/125000)-(2*l+1))/2
def d1(l): return (mp.sqrt(1+4*(l+1)**2+2*zz+mp.sqrt(D(l))/125000)-(2*l+3))/2
dd1 = d2(1); dp1 = d1(1); de2 = d2(2)
print("d0", mp.nstr(d0,40)); print("dd1", mp.nstr(dd1,40)); print("dp1", mp.nstr(dp1,40)); print("delta2", mp.nstr(de2,40))
eps0 = d0-4*dd1; print("eps0", mp.nstr(eps0,40))
encl = [(d0,"1.333332740741267489126658250e-6","1.333332740741267489126658252e-6"),
        (dd1,"3.333330462964850822194855e-7","3.333330462964850822194865e-7"),
        (dp1,"6.000000779999062800306505e-7","6.000000779999062800306515e-7"),
        (de2,"2.666665339259664223848400e-7","2.666665339259664223848410e-7"),
        (eps0,"5.55555327160248712250e-13","5.55555327160248716252e-13")]
for v,a,b in encl: print(mp.mpf(a) < v < mp.mpf(b))
# rigorous from brackets: d0 from bracket of sqrt(562501)
lo = (sq[562501][0]-750)/500; hi=(sq[562501][1]-750)/500
# the bracket ends map exactly onto the printed ends (lo == ..250e-6, hi == ..252e-6); the square bracket is
# strict (A^2 < 562501 < B^2), so lo < d0 < hi strictly and the printed open enclosure holds
print("d0 rig", F("1.333332740741267489126658250e-6") <= lo, hi <= F("1.333332740741267489126658252e-6"))
# dd1 from sqrt(I) bracket
a,b = F(sqs[0][0]),F(sqs[0][1]); print("dd1 rig", F("3.333330462964850822194855e-7")<=(a-3)/2, (b-3)/2 <= F("3.333330462964850822194865e-7"))
a,b = F(sqs[1][0]),F(sqs[1][1]); print("dp1 rig", F("6.000000779999062800306505e-7")<=(a-5)/2, (b-5)/2 <= F("6.000000779999062800306515e-7"))
a,b = F(sqs[2][0]),F(sqs[2][1]); print("de2 rig", F("2.666665339259664223848400e-7")<=(a-5)/2, (b-5)/2 <= F("2.666665339259664223848410e-7"))
# eps0 rigorous: lo d0 - 4 hi dd1
e_lo = F("1.333332740741267489126658250e-6") - 4*F("3.333330462964850822194865e-7")
e_hi = F("1.333332740741267489126658252e-6") - 4*F("3.333330462964850822194855e-7")
print("eps0 from printed", float(e_lo), float(e_hi), e_lo >= F("5.55555327160248712250e-13"), e_hi <= F("5.55555327160248716252e-13"))
print(e_lo, e_hi)
print(333333666667*3, sum(int(c) for c in "333333666667"))
# Lemma is-roots (b) numbers
print(float(F(3,20)*z*(1+z)))
print(F(4,21) < F(3,10)*(1-z)/(1+z))
