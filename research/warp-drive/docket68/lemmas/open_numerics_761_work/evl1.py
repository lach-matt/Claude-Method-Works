from evc import *
def det1(sig,X=30.,n=4000,dl=.3):
    u,x,dx,r,w=path(X,n,dl); sg=np.asarray(sig,complex); s=sg*sg; h=-X/n; y=np.zeros((2,len(sg)),complex); y[0]=1; y[1]=-(sg+3.5/x[0])
    def f(i,y):
        R,W=r[i],w[i]; H,Hp=y; den=s-8/R**2+12/R**6; dd=(16/R**3-72/R**7)*W
        a=-8*s-80/R**2+80/R**6; da=(160/R**3-480/R**7)*W; b=-16*W/R; db=-16*(2/R**6-W*W/R**2)
        N_=a*H+b*Hp   # D=N/den ; D'=(da H+(a+db)Hp+b H'')/den - N dd/den^2
        # s H = H''+7W/R H' +(5/R^2-4/R^6)H - D/(2R^2) - W/(2R) D'
        rest=7*W/R*Hp+(5/R**2-4/R**6)*H-N_/den/(2*R*R)-W/(2*R)*((da*H+(a+db)*Hp)/den-N_*dd/den**2)
        Hpp=(s*H-rest)/(1-W/(2*R)*b/den)
        return (np.stack([Hp,Hpp])+sg*y)*dx[i]
    for k in range(n):
        i=2*k; k1=f(i,y); k2=f(i+1,y+h/2*k1); k3=f(i+1,y+h/2*k2); k4=f(i+2,y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
        if k%50==0: y=y/np.abs(y).max(axis=0)[None]
    return y[1],y[0]
if __name__=='__main__':
    for n,dl in ((4000,.3),(8000,.3),(8000,.2)):
        e,o=det1(box(.02,2.5,.02,3.7,m=1500),n=n,dl=dl); print('l=1 even',wind(e),'odd',wind(o))
    s=np.linspace(.02,3,200); e,o=det1(s+0j); print('real: even',[round(s[i],3) for i in range(199) if (e[i]/e[i+1]).real<0],'odd',[round(s[i],3) for i in range(199) if (o[i]/o[i+1]).real<0])
