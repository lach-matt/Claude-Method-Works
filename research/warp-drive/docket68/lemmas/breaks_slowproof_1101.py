"""Nine more broken copies of the page's program, by the second reader. Two are missed: see CHECK-SLOWPROOF-1101.md"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'slowproof_1101.py')).read()
B=[('tail of the radial series left out',"t0 = M*q**(n+1)/(1-q)*(1+1e-9); t1 =","t0 = 0*M; t1 =",'s03 s04 s06'),
 ('rounding inward',"up = lambda x: np.nextafter(x, np.inf); dn = lambda x: np.nextafter(x, -np.inf)","dn = lambda x: np.nextafter(x, np.inf); up = lambda x: np.nextafter(x, -np.inf)",'s03 s04 s06'),
 ('parts past d^12 left out',"rest = big*(HW/eta)**(N_+1)/(1-HW/eta)*1.001","rest = 0*big",'s03 s04 s06'),
 ('far part of the sum left out (t0, t = 0)',"lo.append(np.maximum(l-t0, np.where(np.isfinite(t), l/(1+t), 0)))","lo.append(l)",'s03 s04 s06'),
 ('wrong recursion: -p to +p in one step away from the edge',"+g(k-1)*(1.*(k-1)*(k-2)-p)\n                s = s+iw","+g(k-1)*(1.*(k-1)*(k-2)+p)\n                s = s+iw",'s03 s04 s06'),
 ('friction half',"(r3*(k+1.))+g(k)*(r2*(3.*k))","(r3*(k+1.)*.5)+g(k)*(r2*(3.*k))",'s03 s04 s06'),
 ('kappa_5 first law: area r^2',"2*sp.pi**2*r**3)-","2*sp.pi**2*r**2)-",'s02'),
 ('eps twice as large in s09',"4*pi/3*r**3*B[i]**2/2/mu0/E[i]","4*pi/3*r**3*B[i]**2/mu0/E[i]",'s09'),
 ('soft climb S 1.1',"S, S2 = 1.2, 12.; B1","S, S2 = 1.1, 12.; B1",'s08')]
for name,a,b,ts in B:
    assert src.count(a)==1,(name,src.count(a))
    g={'__name__':'x'}; exec(compile(src.replace(a,b),'m','exec'),g); out=[]
    for t in ts.split():
        try: r=g[t](); out.append((t,bool(r[0]),r[1][:60]))
        except Exception as e: out.append((t,False,type(e).__name__))
    print('caught' if not all(o[1] for o in out) else 'MISSED',name,out,flush=True)
