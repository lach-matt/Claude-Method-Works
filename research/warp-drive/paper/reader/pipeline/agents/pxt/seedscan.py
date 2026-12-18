import math
def vr(r): return 2*(r-10)+math.log(11*(r-1)/(9*(r+1)))
def rv(v):
    lo,hi=10.0,13.0
    for _ in range(100):
        m=(lo+hi)/2
        if vr(m)<v: lo=m
        else: hi=m
    return lo
def env(v): return math.sin(math.pi*(v-0.5)/3)**4 if 0.5<v<3.5 else 0
for seed,lam in ((1,1.0),(2,10**-0.5)):
    best=[]
    for i in range(1,3000):
        v=0.5+3*i/3000
        r=rv(v); phi=lam/2*r**-1.5*env(v); th=v/lam
        for x in (1.0,):
            h=math.sqrt(2/(1+x*x))
            m=h*phi*math.cos(th); n=h*phi*math.sin(th)
            P=(2*(1+x)*m-(1-x)*n)/3; Q=(2*(1-x)*n-(1+x)*m)/3
            best.append((math.exp(-2*P)-1, v, 'P', P))
            best.append((math.exp(-2*Q)-1, v, 'Q', Q))
    best.sort(reverse=True)
    print(seed, best[:3])
    # most negative (for positive P) 
    best.sort()
    print(seed, best[:3])
