from mpmath import iv
iv.dps=50
def vr(r): return 2*(r-10)+iv.log(11*(r-1)/(9*(r+1)))
for v0,(a,b) in ((iv.mpf(9)/4,('11.1148','11.1149')),(iv.mpf(2),('10.9909','10.9910'))):
    print('v0',v0,' v(a)',vr(iv.mpf(a)),' v(b)',vr(iv.mpf(b)))
rs=iv.mpf(['10.24756039','10.24756040'])
# seed 1
r0=iv.mpf(['11.1148','11.1149'])
env=iv.sin(iv.pi*7/12)**4
c=iv.cos(iv.mpf(9)/4)
phi=iv.mpf(1)/2*r0**(-iv.mpf(3)/2)*env
P=iv.mpf(4)/3*phi*c
print('seed1 env',env,' cos',c,' r0^-3/2',r0**(-iv.mpf(3)/2),' phi',phi,' P',P,' e^{-2P}-1',iv.exp(-2*P)-1,' -2P',-2*P)
# seed 2
r0=iv.mpf(['10.9909','10.9910'])
lam=1/iv.sqrt(10)
c=iv.cos(2*iv.sqrt(10))
phi=lam/2*r0**(-iv.mpf(3)/2)
P=iv.mpf(4)/3*phi*c
W=iv.mpf('8.55e-4')
d=W*r0*(r0-rs)**2/2
q=r0/(r0-d)
val=1-iv.exp(-2*P)*q**2
print('seed2 cos',c,' phi',phi,' P',P,' r0-R<=',d,' r0/R<=',q,' 1-e^{-2P}r^2/R^2 >=',val)
