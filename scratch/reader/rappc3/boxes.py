from fractions import Fraction as F
from decimal import Decimal, getcontext
import math
getcontext().prec=60
def asinh(x):
    x=Decimal(x); return (x+(x*x+1).sqrt()).ln()
def toF(d): return F(d)  # exact decimal -> fraction (60 digits)
xi0=-toF(asinh(4500)); xiA=-toF(asinh(500)); xis=-toF(asinh(50))
print('xi0',float(xi0),'xiA',float(xiA),'xis',float(xis))
def rnd_even(x,q):
    k=x/q; fl=math.floor(k); r=k-fl
    if r>F(1,2): fl+=1
    elif r==F(1,2):
        print('   TIE at',x,'q',q)
        if fl%2: fl+=1
    return fl*q
def ceilq(x,q): return math.ceil(x/q)*q
def floorq(x,q): return math.floor(x/q)*q
def build(a,b,q,first,firstlo):
    m=rnd_even((a+b)/2,q); h=ceilq(max(b-m,m-a)/F(9,10),q)
    lo,hi=m-h,m+h
    if first: lo=firstlo
    return lo,hi,m,h
cases={'(1,D_A)':([F(-801,100)],F(11,200),xiA,['-1821/200','-7891/1000','-813/100','-3421/500']),
'(2,D_A)':([F(-801,100)],F(11,200),xiA,['-1821/200','-7891/1000','-813/100','-3421/500']),
'(2,D*)':([F(-343,50)],F(14,125),xis,['-1821/200','-827/125','-1421/200','-4473/1000']),
'(1,D*)':([F(-761,100),F(-611,100)],F(3,40),xis,['-1821/200','-7447/1000','-7777/1000','-5943/1000','-6273/1000','-4517/1000'])}
flo=floorq(xi0,F(1,1000)); print('xi0 floor',flo, float(xi0-flo))
allok=True
for name,(c,d,top,printed) in cases.items():
    cc=[None]+c
    n=len(c)+1
    ends=[]
    for i in range(1,n+1):
        a= xi0 if i==1 else cc[i-1]-d
        b= top if i==n else cc[i]+d
        lo,hi,m,h=build(a,b,F(1,1000),i==1,flo)
        w=(b-a)/2
        # actual box
        M=(lo+hi)/2; H=(hi-lo)/2
        alpha = M-H if i==1 else M-F(9,10)*H
        adm = alpha<=a and b<=M+F(9,10)*H
        out_hi=(hi-b)/w; out_lo=(a-lo)/w
        print(name,i,'box',lo,hi,'m',m,'h',h,'adm',adm,'out_hi/w',float(out_hi),'out_lo/w',float(out_lo))
        # oneninth rounding outward alternative
        alt_hi=ceilq(b+w/9,F(1,1000)); alt_lo=floorq(a-w/9,F(1,1000))
        if i>1 and alt_lo!=lo: print('   1/9-wording lo would be',alt_lo,'vs',lo)
        if alt_hi!=hi: print('   1/9-wording hi would be',alt_hi,'vs',hi)
        ends += [lo,hi]
    pr=[F(s) for s in printed]
    print(name,'MATCH' if pr==ends else 'MISMATCH', [str(e) for e in ends])
    allok &= pr==ends
# v
q=F(1,10000)
vb=[]
for j,(a,b) in enumerate([(F(1,2),F(2)+F(3,80)),(F(2)-F(3,80),F(7,2))],1):
    lo,hi,m,h=build(a,b,q,j==1,F(1,2)); w=(b-a)/2
    M=(lo+hi)/2; H=(hi-lo)/2
    alpha = M-H if j==1 else M-F(9,10)*H
    print('v',j,lo,hi,'m',m,'h',h,'adm',alpha<=a and b<=M+F(9,10)*H,'out_hi/w',float((hi-b)/w),'out_lo/w',float((a-lo)/w))
    alt_hi=ceilq(b+w/9,q); alt_lo=floorq(a-w/9,q)
    print('  1/9 alt',alt_lo,alt_hi)
    vb+=[lo,hi]
print('v MATCH' if vb==[F(1,2),F(21231,10000),F(18769,10000),F(7171,2000)] else 'v MISMATCH', vb)
