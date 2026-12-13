from c15 import Dt,bis
from fractions import Fraction as F
win=[(4.62e-8,6.67e-8),(2.22e-7,2.43e-7),(3.94e-7,4.15e-7),(5.62e-7,5.83e-7),(7.27e-7,7.47e-7),(8.88e-7,9.07e-7)]
for l,(lo,hi) in zip(range(130,136),win):
    kap=l*(l+2); a=F(lo); b=F(hi)
    n=200; grid=[a+(b-a)*i/n for i in range(n+1)]
    vals=[Dt(kap,g) for g in grid]
    ch=[i for i in range(n) if vals[i]*vals[i+1]<=0]
    print(l,[bis(kap,grid[i],grid[i+1],40) for i in ch])
