import sys,csv,math,collections
sys.path.insert(0,'/home/user/REPO/tools'); sys.dont_write_bytecode=True
import populate as P
rows=list(csv.DictReader(open('/home/user/REPO/drive/The Method Materials/COORDINATES-2_13.csv')))
cmp_=[r for r in rows if r['grade']=='computed' and int(r['Z'])<=118]
bad=collections.Counter(); mx=0; w=None
for r in cmp_:
    Z,c,l=int(r['Z']),int(r['charge']),int(r['l']); d=P.channel_delta(Z,c,l,'aufbau'); e=abs(d-float(r['delta'])); 
    dec=len(r['delta'].split('.')[1]) if '.' in r['delta'] else 0
    if e>mx: mx,w=e,(Z,c,l,d,r['delta'])
    bad['same' if e<=.5*10**-4+1e-9 else 'differs']+=1
print('computed rows Z<=118:',len(cmp_),dict(bad),'largest gap',mx,w)
new=[r for r in rows if int(r['Z'])>118]; print('rows of 119, 120:',len(new),collections.Counter((r['Z'],r['grade']) for r in new),collections.Counter(r['delta'] for r in new))
out=open('o118_119_120.tsv','w'); out.write('Z\tcharge\tl\tmult\tdelta_aufbau\tdelta_observed\tB_aufbau\tdomain\n'); nz=0; n0=0; gap=0; same=0
for r in new:
    Z,c,l=int(r['Z']),int(r['charge']),int(r['l']); d=P.channel_delta(Z,c,l,'aufbau'); core=Z-c
    B=P.pauli_bound(Z,c,l,config=P.aufbau_config(core) if core>=1 else [])
    o=P.channel_delta(Z,c,l,'observed') if 0<=core<=108 else None
    nz+=abs(d)>5e-5; n0+=abs(d)<=5e-5
    if o is not None: gap+=abs(o-d)>5e-5
    out.write('%d\t%d\t%d\t%s\t%.4f\t%s\t%d\textrapolated: Z > 103%s\n'%(Z,c,l,r['mult'],d,'' if o is None else '%.4f'%o,B,'' if c<=10 else ', charge > 10'))
print('filled: nonzero',nz,'zero',n0,'observed table differs on',gap)
for Z in (119,120):
    for c in (1,2): print(Z,c,['%.3f'%P.channel_delta(Z,c,l,'aufbau') for l in range(6)],[P.pauli_bound(Z,c,l,config=P.aufbau_config(Z-c)) for l in range(6)])
# levels: neutral lowest ns by E=-1/(2 (n-delta)^2)
for Z,n in ((119,8),(120,8)):
    d=P.channel_delta(Z,1,0,'aufbau'); print(Z,'8s at n*',n-d,'E eV',-13.605693/(n-d)**2)
for Z,n in ((55,6),(87,7),(56,6),(88,7)):
    d=P.channel_delta(Z,1,0,'aufbau'); print('check',Z,n-d,'E eV',-13.605693/(n-d)**2)
