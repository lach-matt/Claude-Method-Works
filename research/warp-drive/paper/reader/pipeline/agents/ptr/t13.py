exec(open('t10.py').read().split('for rho in')[0])
for (xa,xb) in [(0,0.03),(0.03,1),(1,5),(5,10),(10,20),(20,40),(40,50),(50,60),(60,65.5),(65.5,70)]:
  out=[]
  for rho in [0.02,0.05,0.1,0.2]:
    worst=0;arg=None
    for xv in np.linspace(max(xa,1e-4),xb,80):
        b0=blo(xv)
        for bv in np.geomspace(max(b0,1e-9),56,200):
            if 2*bv<=rho*1.01: continue
            r=ratio(xv,bv,rho)
            if r>worst: worst=r;arg=(round(xv,3),round(bv,3))
    out.append((round(worst,3),arg))
  print((xa,xb),out)
