import os, sys; sys.dont_write_bytecode=True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp, importlib.util
import z3q as Z
BQ=Z._load("bounce_qm.py","zz"); P=Z.P; mp.mp.dps=40
kv={a:BQ.kav(a,P) for a in (0.5,-1,-1.5)}; mu=P["xi0"]*BQ.kav(2,P)/9
xf=lambda T:BQ.xicf(T,P,kv); yf=lambda T:BQ.Ycf(T,P,kv); y0=yf(mp.mpf(0))
def me(T):
    Y,Yd=yf(T),mp.diff(yf,T); return Y*(1+xf(T)*Y*Yd**2)
best=(0,0)
for i in range(60,1000,8):
    s=i/100; T=mp.mpf(s)/P["sg"]; r=float((y0/yf(T))**2); d=float(me(T)/mu-1)
    if .02<r<.45 and i%24==12: print(s, round(r,4), round(d/r/r,4))
    if .03<=r<=.25 and d/r/r>best[0]: best=(d/r/r,r,s)
print(best)
