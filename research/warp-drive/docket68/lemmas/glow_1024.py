"""glow_1024.py -- the board's own run for CHECK-CHAIN-1024.md, 2: how quickly free waves can bring N bits into a small round
hole that keeps its size, wave by wave and not by rays (five directions, every known kind on the plane, no lines on its edge)."""
# r_h = c = hbar = 1, T = 1/2pi.
# metric on the plane h = 1 - 1/r^2; tortoise x = r + (1/2) ln((r-1)/(r+1)); -psi'' + V psi = w^2 psi
import numpy as np, sys
from scipy.integrate import solve_ivp
T=1/(2*np.pi)
def V(kind,L,r):
    h=1-1/r**2; hp=2/r**3
    if kind=='spin0': return h*(L*(L+1)/r**2+hp/r)
    if kind=='spin1': return h*L*(L+1)/r**2
    k=L; W=k*np.sqrt(h)/r; dW=h*k*(hp/(2*np.sqrt(h)*r)-np.sqrt(h)/r**2); return W*W+dW      # spin 1/2, k = j+1/2
def trans(kind,L,w):
    # integrate in y=ln(r-1) from near the face outward: purely ingoing at the face, match to plane waves far out
    y0=-18.0; r1=max(60.0,60/w, 12*(L+1)/w)
    if kind!='spinh': pass
    f=lambda y,u:(lambda r,g:[g*u[1], g*(V(kind,L,r)-w*w)*u[0]])(1+np.exp(y),np.exp(y)/(1-1/(1+np.exp(y))**2))
    x=lambda r: r+0.5*np.log((r-1)/(r+1))
    s=solve_ivp(f,(y0,np.log(r1-1)),[1+0j,-1j*w],method='DOP853',rtol=1e-9,atol=1e-12)
    u,du=s.y[0,-1],s.y[1,-1]; r=r1
    # far solution: WKB-corrected plane waves; flux is exact
    k=np.sqrt(w*w-V(kind,L,r)+0j).real
    a=(u+1j*du/k)/2            # part running in
    return min(1.0, w/(k*abs(a)**2)*1.0) if abs(a)>0 else 0
def run(kind,sign,nw=44):
    wm=2.6 if kind!='spinh' else 2.6
    xg,wg=np.polynomial.legendre.leggauss(nw); ws=(xg+1)/2*wm; wg=wg/2*wm
    P=S=0
    for w,q in zip(ws,wg):
        L=0 if kind=='spin0' else 1
        while True:
            G=trans(kind,L,w); deg=(2*L+1) if kind!='spinh' else 2*L
            n=G/(np.exp(w/T)-sign) if sign==1 else G/(np.exp(w/T)+1)
            s=((1+n)*np.log1p(n)-n*np.log(n) if sign==1 else -(1-n)*np.log1p(-n)-n*np.log(n)) if n>0 else 0
            P+=q*deg*w*n/(2*np.pi); S+=q*deg*s/(2*np.pi)
            if G<1e-7 or L>40: break
            L+=1
    return P,S
if __name__=='__main__':
    for nw in (28,):
        out={k:run(k,s,nw) for k,s in (('spin0',1),('spinh',-1),('spin1',1))}
        ray=1/(120*np.pi)
        for k,(P,S) in out.items(): print(nw,k,'P per state/rays',round(P/ray/(7/8 if k=='spinh' else 1),4),' S/(P/T)',round(S*T/P,4))
        P=4*out['spin0'][0]+90*out['spinh'][0]+24*out['spin1'][0]; S=4*out['spin0'][1]+90*out['spinh'][1]+24*out['spin1'][1]
        bP=1.9*ray; bS=1.9/45
        print(nw,'all known kinds on the plane: T_w =',round(np.log(2)/(S),4),'N beats; with the bulk by rays',round(np.log(2)/(S+bS),4),'; rays',round(45*np.log(2)/108.65,4),'; energy/E',round(2/3*(P+bP)/(T*(S+bS)),4))
        for k,g in (('spin1',2),): print(nw,'light alone: T_w',round(np.log(2)/(g*out[k][1]),3),' energy/E',round(2/3*out[k][0]/(T*out[k][1]),4),'with bulk T_w',round(np.log(2)/(g*out[k][1]+bS),3))
        ok=abs(np.log(2)/S-0.2521)<2e-4 and abs(out['spin1'][0]/ray-0.6883)<2e-3 and abs(out['spin0'][1]*T/out['spin0'][0]-1.8109)<2e-3
        print('ok' if ok else 'FAIL'); sys.exit(0 if ok else 1)
