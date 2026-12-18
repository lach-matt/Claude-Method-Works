exec(open('base.py').read())
print('G =',sp.collect(G,[h,eta]))
for j,c in enumerate(alpha): print('alpha_%d ='%j, sp.collect(c,eta))
print('Fbar(2,0,0,0)=',Fbar(2,0,0,0))
