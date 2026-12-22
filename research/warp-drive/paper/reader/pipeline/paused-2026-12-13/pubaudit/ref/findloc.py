import sys,re
f,pat=sys.argv[1],sys.argv[2]
ctx=int(sys.argv[3]) if len(sys.argv)>3 else 300
pages=open(f,encoding='utf-8',errors='replace').read().split('\f')
rx=re.compile(pat)
n=0
for i,p in enumerate(pages,1):
    for m in rx.finditer(p):
        n+=1
        if n>12: break
        s=p[max(0,m.start()-80):m.end()+ctx]
        s=re.sub(r'[ \t]+',' ',s)
        print('--- p.%d:' % i, s.replace('\n',' / ')[:ctx+200])
