import re,sys
W={'thm':'Theorem 49.38','lem':'Lemma 49.35','prop':'Proposition 49.31','cor':'Corollary 49.39','def':'Definition 49.1','rem':'Remark 49.40','eq':'(49.12)','sec':'Section 49.8','ch':'Chapter 49'}
def res(x): return re.sub(r'\[\[(\w+):[a-z0-9\-]+\]\]',lambda m:W[m.group(1)],x)
txt=open(sys.argv[1]).read().split('\n')
for x in txt:
    if not x.strip() or x.startswith('#'): print(x); continue
    print('%3d %3d | %s'%(len(x),len(res(x)),x))
