# Sums for MICRO-PRINT-1093.md. Pairs: smallest; largest l. python3.11 -B micro_print_1093.py
from math import pi, sqrt
G,c,h,kB,yr=6.674e-11,2.998e8,1.0546e-34,1.381e-23,3.156e7
al=1/137.036; eV=1.602e-19; mn=1.675e-27
lP=sqrt(h*G/c**3); mP=sqrt(h*c/G); L=(0.667e-9,10.607e-6)
rho=0.4e9*eV/c**2*1e6             # 0.4 GeV/cm3 in kg/m3
v=2.9e5                           # m/s, mean speed through the Earth (rough)
RE,nE=6.371e6,5513/mn             # Earth: radius, nucleons per m3
def p(n,*a): print(f"{n:<66}",*[f"{x:.3g}" for x in a])
p("s1 Planck length m, weight kg",lP,mP)
l5=[(lP*lP*l)**(1/3) for l in L]; m5=[h/c/x for x in l5]
p("s2 least length in our bulk m",*l5); p("s2 least weight kg",*m5)
p("s2 the same, joule",*[m*c*c for m in m5]); p("s2 the same, GeV",*[m*c*c/eV/1e9 for m in m5])
p("s3 wider than lP; lighter than mP",l5[0]/lP,l5[1]/lP,mP/m5[0],mP/m5[1])
for nm,m in (("plain",mP),("bulk small l",m5[0]),("bulk large l",m5[1])):
    n=rho/m; F=n*v                # crossings per m2 and s (both ways, flat counter that faces them)
    p(f"s4 {nm}: apart m; per m2 s; per m2 yr; /cm2 s sr",n**(-1/3),F,F*yr,F*1e-4/(4*pi))
    p(f"s4 {nm}: through the Earth a second; inside it now",F*pi*RE**2,n*4/3*pi*RE**3)
# s5 share of the dark matter that a flux limit leaves
def share(lim,m): return lim/(rho/m*v*1e-4/(4*pi))
for nm,lim in (("1.4e-16",1.4e-16),("1e-15",1e-15),("1e-18",1e-18)):
    p(f"s5 flux limit {nm} /cm2 s sr: share, plain; bulk",share(lim,mP),share(lim,m5[0]),share(lim,m5[1]))
# s6 swallowing. slow fall-in, as a point: 4D sigma=16 pi (GM/c2)^2/b^2 ; 5D sigma=pi r0^2/b^2, r0^2=8G5M/(3pi c2), G5=G l
b=v/c; rs=2*lP; s4=4*pi*rs**2/b**2
r0=[sqrt(8*G*l*m/(3*pi*c*c)) for l,m in zip(L,m5)]; s5=[pi*r*r/b**2 for r in r0]
p("s6 radius of a least hole m: plain; bulk",rs,*r0)
p("s6 sigma as a point m2",s4,*s5)
p("s6 nucleons met in one pass through the Earth",*[s*nE*2*RE for s in [s4]+s5])
p("s6 years to meet one, sitting in rock at 290 km/s",*[1/(s*nE*v)/yr for s in [s4]+s5])
p("s6 nucleon's wave length/2pi at that speed, m",h/(mn*v))
# wave rule: low-energy spinless: sigma = area/beta (area of edge: 4pi rs^2 ; on the plane 4pi r0^2 taken as the upper guess)
p("s6 sigma by waves, area/beta m2",4*pi*rs**2/b,*[4*pi*r*r/b for r in r0])
# s7 glow kT of a least hole GeV (by the law that fails there)
p("s7 warmth of a hole of mP, GeV; bulk",h*c/(4*pi*rs)/eV/1e9,*[h*c/(2*pi*r)/eV/1e9 for r in r0])
# s8 charged: least weight for one e, one magnetic line (4D), in mP and kg
p("s8 sqrt(alpha) mP kg; 1/(2 sqrt alpha) mP kg; /mP",sqrt(al)*mP,mP/(2*sqrt(al)),1/(2*sqrt(al)))
# s9 knock by pull alone: 2GMm/(b v) on 1 g at 1 mm, kg m/s ; the quantum floor sqrt(h m/t)
bb=1e-3; m=1e-3
p("s9 knock on 1 g at 1 mm; floor",2*G*mP*m/(bb*v),sqrt(h*m/(bb/v)))
# s10 cosmic ray 3e20 eV on a proton at rest: GeV in the middle
p("s10 sqrt(2 m E) for 3e11 GeV, GeV",sqrt(2*0.938*3e11))
# ---- added after reading ----
# s11 foam holes that break up protons: print's rule (hep-ph/0009154 eqs 4-5, matter on the plane): 1e33 yr at 1.4e16 GeV, 4th power
g5=[m*c*c/eV/1e9 for m in m5]
p("s11 proton life yr if our bulk's foam broke the matter count",*[1e33*(x/1.4e16)**4 for x in g5])
# s12 relics made by a hot start (2306.01520 eq 46, fig 5): all dark matter at T=0.0143 M*; n=1
T=[0.0143*x for x in g5]; p("s12 T of the first heat, GeV, for all dark matter (flat way)",*T)
rhoT=[pi**2/30*107*t**4*(1e9*eV)**4/(h*c)**3/c**2 for t in T]      # kg/m3
lam=[3*c*c/(4*pi*G*l*l) for l in L]                                # the plane's tension, kg/m3
f=[sqrt(1+r/(2*q)) for r,q in zip(rhoT,lam)]; p("s12 bent way: stretching faster by",*f)
from math import log,exp
p("s12 so T/M* must be about",*[1/(70-log(x)) for x in f])
p("s12 share if T is 1 in 50, 1 in 100 of M* (e^(70-M/T))",exp(20),exp(-30))
# s13 pole limit 1.4e-16 /cm2 s sr turned into counts (isotropic)
F=1.4e-16*4*pi*1e4; n=F/v
p("s13 per m2 yr; through the Earth a second; apart m",F*yr,F*pi*RE**2,n**(-1/3))
p("s13 share at weights 1; 4.1; 5.85 mP",*[n*w*mP/rho for w in (1,4.1,5.85)])
p("s13 mica 4e-6 /m2 yr share at mP",4e-6/yr/v*mP/rho)
# s14 the one claimed sighting: 1e-7 /cm2 s ; over all dark matter at mP; over the pole limit
p("s14 per m2 yr; over the most there can be; over the pole limit",1e-3*yr,1e-3/(rho/mP*v),1e-3/F)
# s15 a 1/r^2 pull takes a wave to the middle only if (m c r0/hbar)^2 > 1/4
p("s15 (m c r0/hbar)^2 for a nucleon; bulk",*[(mn*c*r/h)**2 for r in r0])
# s16 in a neutron star (1e18 kg/m3, area rule, at c): weight doubles in, s ; its own glow by the law that fails there, W; intake W
q=[pi*r*r*1e18*c for r in r0]; p("s16 doubles in, s",*[m/x for m,x in zip(m5,q)]); p("s16 intake W",*[x*c*c for x in q])
p("s16 glow ~ one weight per crossing, W (upper guess)",*[m*c*c/(r/c) for m,r in zip(m5,r0)])
q4=pi*rs**2*1e18*c; p("s16 plain: doubles in, yr",mP/q4/yr)
# s17 relic that shines (2610.31226): 1e8 quanta a second of 1 to 6 eV, W
p("s17 W",1e8*1*eV,1e8*6*eV)
# s18 area rule in rock: rate = nE*area*c, whatever the speed: years for one nucleon ; that nucleon over the hole's weight
p("s18 yr for one nucleon in rock: plain; bulk",*[1/(nE*4*pi*r*r*c)/yr for r in [rs]+r0])
p("s18 a nucleon over its weight: plain; bulk",mn/mP,*[mn/m for m in m5])
# s19 light: longest wave that fits the mouth, photon energy J ~ h c/r ; over the hole's own weight
p("s19 photon that fits, over the hole's weight: plain; bulk",*[h*c/r/(m*c*c) for r,m in zip([rs]+r0,[mP]+m5)])
# s20 foam: least time s; holes per m3 (one per least cell): plain; bulk
p("s20 least time s: plain; bulk",lP/c,*[x/c for x in l5]); p("s20 one per least cell, per m3",lP**-3,*[x**-3 for x in l5])
# s21 mothers' share that leaves all the dark matter (2002.12778 eq 55 over 4, kappa 1) for 1e6 g
p("s21 share for mothers of 1e6 g",8e-28*(1e3/mP)**1.5/4)
# s22 print's swallowing mouth (0806.3381 C.6): D=4 pi R^2/2 ; D=5 2 pi R^2, m2
p("s22 mouth m2: plain; bulk",pi*rs*rs/2,*[2*pi*r*r for r in r0])
# s23 what a ready one would bring of the record's first hole that holds a line (8e9 J, item 940)
p("s23 J: plain leftover; bulk; over 8e9 J",mP*c*c,*[m*c*c for m in m5]); p("s23 share",mP*c*c/8e9,*[m*c*c/8e9 for m in m5])
# s24 radius in our bulk of a hole of the Planck weight, m ; time to cross 1 m, s
p("s24 radius at mP in our bulk",*[sqrt(8*G*l*mP/(3*pi*c*c)) for l in L]); p("s24 s to cross 1 m",1/v)
# s25 magnetic, 4.1 mP, at share 2e-13 (2103.01850 eq 3.14): through the Earth a year ; apart m
n=rho*2e-13/(4.1*mP); p("s25 through the Earth a year; apart m",n*v*pi*RE**2*yr,n**(-1/3))
# s26 the same kind as all the dark matter: per m2 yr
p("s26 all of it: per m2 yr",rho/(4.1*mP)*v*yr)
# s27 our bulk's least hole passing a xenon tank: pull -m c^2 r0^2/(2 r^2), first-order wave sum: f = pi/(2k) (m c r0/hbar)^2
mX=131*1.66e-27; k=mX*v/h
sg=[4*pi*(pi/(2*k)*(mX*c*r/h)**2)**2 for r in r0]; N=1e4/mX
p("s27 knock area on a xenon core m2; years a knock in 10 tonnes",*sg,*[1/(N*s*rho/m*v)/yr for s,m in zip(sg,m5)])
