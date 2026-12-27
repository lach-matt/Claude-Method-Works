from edgel1 import *
P=P1(np.radians(60.),1,q=.02,nin=400,far=12.); y=np.linspace(.12,3,1200)
for e0 in (.3,.05,.01):
    e,o=P.dets(e0+1j*y); d=np.abs(np.angle(e[1:]/e[:-1])); k=np.argsort(-d)[:8]; print(e0,'max',d.max().round(3),'at',np.sort(y[k]).round(3))
R=P.Ri; W=P.Wi; s=np.array([.05+1.5j]); m=[np.abs(Q2(R[i],W[i],2/R[i]**5,1.,0.,0.,-6/R[i]**6,s)).max() for i in range(0,len(R),40)]; print(np.round(m,1))
for sg in (.05+1.5j,.05+1.0j,.05+.6j):
    m=[np.abs(Q2(x_,np.sqrt(outside(x_,P.cth)[0]**2),outW1(x_,P.cth),*outside(x_,P.cth)[1:],0.,np.array([sg]))).max() for x_ in np.linspace(P.rb*1.0001,8,40)]; print(sg,np.round(m,1))
