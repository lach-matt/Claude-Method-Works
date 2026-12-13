import sys,re
f,pat=sys.argv[1],sys.argv[2]
ctx=int(sys.argv[3]) if len(sys.argv)>3 else 400
mx=int(sys.argv[4]) if len(sys.argv)>4 else 6
pages=open(f,encoding='utf-8',errors='replace').read().split('\f')
rx=re.compile(pat)
n=0
for i,p in enumerate(pages,1):
    lines=[l.strip() for l in p.strip().split('\n') if l.strip()]
    pn=''
    for cand in (lines[:1]+lines[-1:]):
        m=re.search(r'(?:^|\s)(\d{1,3})\s*$',cand) or re.match(r'^(\d{1,3})\s',cand)
        if m: pn=m.group(1)
    for m in rx.finditer(p):
        n+=1
        if n>mx: sys.exit()
        s=p[max(0,m.start()-100):m.end()+ctx]
        s=re.sub(r'[ \t]+',' ',s)
        print('--- pdfp.%d printed=%s:' % (i,pn), s.replace('\n',' / '))
