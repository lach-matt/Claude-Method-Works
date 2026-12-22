from fractions import Fraction as F
def exp_bounds(x, n=80):
    # x > 0 rational; returns (lo, hi) with lo <= e^x <= hi
    s=F(0); t=F(1)
    for k in range(n):
        s+=t; t=t*x/(k+1)
    # remainder sum_{k>=n} x^k/k! <= t * 1/(1 - x/(n+1))
    return s, s + t/(1-x/(n+1))
def u_corner(c):  # c = c_(i-1) - d < 0; u = -1 + sinh(c)/500
    a=-c
    lo,hi=exp_bounds(a)
    # sinh(c) = -(e^a - e^-a)/2
    s_lo=-(hi-1/lo)/2; s_hi=-(lo-1/hi)/2
    return -1+s_lo/500, -1+s_hi/500
cases={'(1,D_A)':[F(-801,100)-F(11,200)],'(2,D*)':[F(-343,50)-F(14,125)],'(1,D*)':[F(-761,100)-F(3,40),F(-611,100)-F(3,40)]}
vmax=F(2)-F(3,80)
for k,cs in cases.items():
    for c in cs:
        lo,hi=u_corner(c)
        t1hi=hi+(vmax-F(1,2))/100
        t2hi=vmax+(hi+10)/100
        print(k,'c-d=',c,'u in [%.6f, %.6f]'%(float(lo),float(hi)),'tau1 <= %.6f'%float(t1hi),'tau2 <= %.6f'%float(t2hi))
