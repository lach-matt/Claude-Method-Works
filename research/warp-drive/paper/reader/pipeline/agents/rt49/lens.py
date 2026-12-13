import importlib.util,os,re
spec=importlib.util.spec_from_file_location('asm','/home/user/Claude-Method-Works/research/warp-drive/paper/reader/assemble.py')
a=importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
a.HERE=os.path.abspath('merged')
numbered,labels,p1=a.number(a.load())
texts=open('newtexts.txt').read().split('\n')
WR=re.compile(r"^(\+ |- |\* |> |#|=|\|)")
prev=''
for t in texts:
    r=a.REF_RX.sub(lambda m: labels.get(m.group(1)+':'+m.group(2),'[[??]]'),t)
    flag=''
    if len(t)>121 or len(r)>121: flag+=' LONG'
    if prev.strip() and WR.match(t): flag+=' WRAP'
    if '[[??]]' in r: flag+=' UNDEF'
    print('%3d %3d%s | %s'%(len(t),len(r),flag,t[:70]))
    prev=t
