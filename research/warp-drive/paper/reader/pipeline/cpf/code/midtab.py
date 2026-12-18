import json,sys
def last_json(p):
    for l in reversed(open(p).read().splitlines()):
        if l.startswith('{'): return json.loads(l)
f3=last_json('logs/f3.log')['0_0']
a=last_json('logs/t4v_m2.log'); b=last_json('logs/t4v_m3.log')
names=[f'F_{m}_{k}' for m in range(4) for k in ('p','m','par','0')]+[f'FD_{m}' for m in range(4)]
names=sorted(names,key=lambda n:(n.split('_')[1] if n.startswith('F_') else n[3],n))
print('| quantity | centre (FLOAT) | 2^-8 | 2^-10 | 2^-12 | 2^-14 | contained |')
print('|---|---|---|---|---|---|---|')
for m in range(4):
  for k in ['F_%d_p'%m,'F_%d_m'%m,'F_%d_par'%m,'F_%d_0'%m,'FD_%d'%m]:
    c=f3[k]
    if m<3: v=a['vals'][k]; ok=all(x>=c for x in v)
    else: v=[None,b['vals'][k][0],None,None]; ok=b['vals'][k][0]>=c
    cells=[('%.3f %%'%(100*(x/c-1)) if x is not None else '') for x in v]
    print('| %s | %.6g | %s | %s |'%(k,c,' | '.join(cells),'yes' if ok else 'NO'))
