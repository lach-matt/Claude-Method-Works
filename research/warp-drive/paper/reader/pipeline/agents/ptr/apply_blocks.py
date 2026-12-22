import re,sys,os
D=sys.argv[1]; files=sys.argv[2:]
tot=0
for pf in files:
    t=open(pf).read()
    # split on headers "### X. ... <file>.md lines"
    hdrs=list(re.finditer(r'^### ([A-Z][0-9a-z]*)\. (.*?)(\d\d[a-z0-9\-]*\.md) lines? ([0-9]+)(?:–([0-9]+))?.*$',t,re.M))
    for k,m in enumerate(hdrs):
        seg=t[m.end(): hdrs[k+1].start() if k+1<len(hdrs) else len(t)]
        olds=re.findall(r'```old\n(.*?)\n```',seg,re.S); news=re.findall(r'```new\n(.*?)\n```',seg,re.S)
        if not olds or not news:
            print('skip',m.group(1),os.path.basename(pf)); continue
        assert len(olds)==1 and len(news)==1,(m.group(1),len(olds),len(news))
        f=os.path.join(D,'chapters',m.group(3)); c=open(f).read()
        o=olds[0]; n=news[0]
        cnt=('\n'+c+'\n').count('\n'+o+'\n')
        if cnt!=1:
            print('OLD NOT ONCE',m.group(1),m.group(3),cnt); continue
        c=('\n'+c).replace('\n'+o+'\n','\n'+n+'\n',1)[1:]
        open(f,'w').write(c); tot+=1
print('applied',tot)
