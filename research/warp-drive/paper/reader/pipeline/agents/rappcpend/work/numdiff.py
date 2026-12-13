import sys
def labs(d):
    sys.path.insert(0,d)
    import importlib
    import assemble as a
    importlib.reload(a)
    a.HERE=d
    n,l,p=a.number(a.load())
    sys.path.pop(0)
    return l
b=labs(sys.argv[1]); t=labs(sys.argv[2])
new=[k for k in t if k not in b]
print('new labels:',len(new))
for k in new:
    if not k.startswith(('app:','sec:appc','def:appc','lem:appc','eq:appc','rem:appc','prop:appc')): print('  ',k,t[k])
ch=[k for k in b if k in t and b[k]!=t[k]]
print('changed printed numbers:',len(ch),'of',len(b))
import collections
kinds=collections.Counter(k.split(':')[0] for k in ch); print(kinds)
print('examples:',[(k,b[k],t[k]) for k in ch[:3]],[(k,b[k],t[k]) for k in ch[-3:]])
print('app:approximant',t.get('app:approximant'),' app:tables',t.get('app:tables'))
