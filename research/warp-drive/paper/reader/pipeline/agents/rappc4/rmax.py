import sys, statistics as st
fn=sys.argv[1]
rows=[l.split('\t') for l in open(fn) if l[0]!='#' and not l.startswith('i\t')]
cells={}
for r in rows:
    i,j=int(r[0]),int(r[1]); v=[float(x) for x in r[2:]]; cells[(i,j)]=v
print('cells',len(cells),'cols',sorted({i for i,j in cells})[0],sorted({i for i,j in cells})[-1],'rows',len({j for i,j in cells}))
g=[];gcol={}
for (i,j),v in cells.items():
    for k in range(len(v)-1):
        d=v[k]-v[k+1]; g.append(d); gcol.setdefault(i,[]).append(d)
print('gains all: min %.3f median %.3f max %.3f n %d'%(min(g),st.median(g),max(g),len(g)))
g80=[]
for (i,j),v in cells.items():
    for k in range(len(v)-1):
        if v[k+1]>-80: g80.append(v[k]-v[k+1])
print('gains (next>-80): min %.3f median %.3f'%(min(g80),st.median(g80)))
for c in sorted(gcol): print(' col',c,'median gain %.2f min %.2f'%(st.median(gcol[c]),min(gcol[c])), 'worst last %.3e'%max(10**cells[(c,j)][-1] for j in range(30)))
last=sorted(((v[-1],k) for k,v in cells.items()),reverse=True)[:6]
print('worst last',[(k,'%.3e'%10**x) for x,k in last])
print('above -57:',[(k,'%.3e'%10**v[-1]) for k,v in cells.items() if v[-1]>-57])
# where min gain
mg=min(((v[k]-v[k+1],(i,j,k)) for (i,j),v in cells.items() for k in range(len(v)-1)))
print('min gain at',mg)
w=cells[(15,1)]; print('(15,1) gains',[round(w[k]-w[k+1],2) for k in range(len(w)-1)])
