from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=80
X=F(40,13)
def terms(e):
    # list of coefficient lists for p3..p9 as (coef, power of xi)
    return {3:[(5*e-2,3),(47-36*e,2),(-(251+2*e),1),(360,0)],
            4:[(29*e-7,3),(135-47*e,2),(-378,1)],
            5:[(6*e-5,4),(e+55,3),(-85,2)],
            6:[(7*e-15,4),(96,3)],
            7:[(e-4,5),(14,4)],
            8:[(-6,5)],9:[(-1,6)]}
bounds={3:1636,4:2646,5:2856,6:4142,7:2359,8:1655,9:849}
for ename,e in (('0',F(0)),('1e-5',F(1,10**5)),('1/102400',F(1,102400))):
    T=terms(e); out=[]
    for j in range(3,10):
        s=sum(abs(c)*X**k for c,k in T[j]); out.append((j,float(s), s<bounds[j]))
    print('e=',ename,out)
# worst-case modulus over e in [0,1e-5]: each coefficient's max modulus
def maxabs(cfun):
    return max(abs(cfun(F(0))),abs(cfun(F(1,10**5))))
T0=terms(F(0)); T1=terms(F(1,10**5))
for j in range(3,10):
    s=sum(max(abs(a[0]),abs(b[0]))*X**a[1] for a,b in zip(T0[j],T1[j]))
    print(j,'worst',float(s),s<bounds[j])
tail=sum(F(bounds[j])*F(1,10**6)**(j-2) for j in range(3,10)); print('tail bound',float(tail), tail<F(17,10000))
e=F(1,102400)
p2=lambda x:(2+10*e)*x**2-(11+159*e)*x-40*(1-e)
print('p2(40/13)=',p2(X),float(p2(X)), ' formula',(-9280-59920*e)/169==p2(X))
print('p2(38/13)=',p2(F(38,13)),float(p2(F(38,13))),' formula',(-9306-57346*e)/169==p2(F(38,13)))
print("p2' at 38/13 lower:", float((4+20*e)*F(38,13)-11-159*e), float(F(152,13)-11-159*e))
print('6e6*e =',6*10**6*e, F(1875,32)==6*10**6*e)
print('margin lower end:', float(F(1875,32)-F(5507,100)-F(17,10000)))
# root check
def P2(i,h,e=mp.mpf(1)/102400):
    k=8; w=i-2
    f0=h*k*(k-3)*(3*e-(1-e)*h+(k+1)*h**2)
    f1=-3*e*(k+5)-h*(k+3+21*e*k-9*e)-h**2*((4-e)*k**2-(1-9*e)*k+3-6*e)-6*h**3*(k**2-1)
    f2=2+10*e+h*(5*k+7-9*e*k+36*e)+h**2*(16*k+7-8*e*k+17*e)-h**3*(3*k**2-12*k-11)
    f3=-2+5*e-h*(7-29*e)+h**2*(8*k-9-2*e*k+17*e)+12*h**3*k
    f4=-h*(5-6*e)-h**2*(15-7*e)+h**3*(3*k-10)
    f5=-h**2*(4-e)-6*h**3
    f6=-h**3
    return f0+f1*w+f2*w**2+f3*w**3+f4*w**4+f5*w**5+f6*w**6
fails=0
for k in range(0,200):
    h=mp.mpf(10)**(-6-k*mp.mpf(14)/199)
    lo=2+h*mp.mpf(40)/13*(1-5*10**4*h); hi=2+h*mp.mpf(40)/13
    a=P2(lo,h)/h**2; b=P2(hi,h)/h**2
    if not (a>3.5 and b<0): fails+=1; print('fail',h,a,b)
    if k in (0,50,199): 
        r=mp.findroot(lambda i:P2(i,h),(lo+hi)/2)
        print('h',mp.nstr(h,4),'(r-2)/h',mp.nstr((r-2)/h,10),'P/h^2 lo',mp.nstr(a,6),'hi',mp.nstr(b,6))
print('sign fails',fails)
# h=1e-6 the root
h=mp.mpf('1e-6'); r=mp.findroot(lambda i:P2(i,h),2+2.93*h); print('root at 1e-6: (r-2)/h=',mp.nstr((r-2)/h,10))
