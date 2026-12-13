import sys, os, re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
sys.path.insert(0,R)
import assemble as A
ch=A.load()
num,labels,p1=A.number(ch)
bad=0
for fname,lines in num:
    if not fname.startswith('33-'): continue
    for i,ln in enumerate(lines,1):
        res=A.REF_RX.sub(lambda m: labels.get(m.group(1)+':'+m.group(2),'[[%s:%s]]'%(m.group(1),m.group(2))), ln)
        if len(res)>121 or len(ln)>121:
            print(fname,i,len(ln),len(res),res[:90]); bad+=1
        if '\\' in ln: print('backslash',i)
# wrapped line start check also on resolved text
print('bad',bad)
# crosswalk order check
cw=[l.split('\t')[0] for l in open(R+'/crosswalk/33-s14-constraint-damping.tsv',encoding='utf-8').read().split('\n')[1:] if l.strip()]
txt=open(R+'/chapters/33-s14-constraint-damping.md',encoding='utf-8').read()
DEF=re.compile(r"\{#([a-z]+):([a-z0-9][a-z0-9\-]*)\}")
defs=[m.group(1)+':'+m.group(2) for m in DEF.finditer(txt)]
print('crosswalk rows',len(cw),'labels',len(defs),'match',cw==defs)
if cw!=defs:
    import difflib
    for d in difflib.unified_diff(cw,defs,lineterm='',n=1): print(d)
