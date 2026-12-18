import sys, re, importlib.util
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
spec=importlib.util.spec_from_file_location('asm',P+'assemble.py'); asm=importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
chs=asm.load()
numbered,labels,p1=asm.number(chs)
# resolve per file, keeping per-file line numbers
def resolve_line(ln):
    return asm.REF_RX.sub(lambda m: labels.get(m.group(1)+':'+m.group(2),'??'+m.group(0)), ln)
src={f:l for f,l in chs}; num={f:l for f,l in numbered}
ranges={'40-s21-parameters.md':[(493,498,'m3'),(589,592,'n1'),(752,758,'m2sec'),(1143,1147,'m2stmt')],
        '41-s22-kerr-face.md':[(1428,1434,'m1a'),(1460,1462,'m1b')]}
bad=re.compile(r'(?i)\b(file|files|program|script|code|python|software|algorithm|AI|LLM|model|Claude|agent|tool)\b|\.py\b|\.md\b')
for f,rs in ranges.items():
    for a,b,nm in rs:
        print('====',nm,f,a,b)
        for i in range(a-3,b+4):
            s=src[f][i-1]; r=resolve_line(num[f][i-1])
            flags=[]
            if len(s)>121: flags.append('SRC>121')
            if len(r)>121: flags.append('RES>121')
            if a<=i<=b:
                if re.match(r'^(\+ |- |\* |> |#|=|\|)',s) or re.match(r'^(\+ |- |\* |> |#|=|\|)',r): flags.append('BADSTART')
                if '\\' in s: flags.append('BACKSLASH')
                if bad.search(s): flags.append('WORD:'+bad.search(s).group(0))
            print('%5d %s src=%3d res=%3d %s | %s'%(i,'>>' if a<=i<=b else '  ',len(s),len(r),' '.join(flags),r[:70]))
# labels cited in the new ranges
cited=set()
for f,rs in ranges.items():
    for a,b,nm in rs:
        for i in range(a,b+1):
            for m in asm.REF_RX.finditer(src[f][i-1]): cited.add(m.group(1)+':'+m.group(2))
for k in sorted(cited): print(k,'->',labels.get(k))
# whole-file max lengths for 40 and 41
for f in ranges:
    mx=max((len(resolve_line(l)),i+1) for i,l in enumerate(num[f])); ms=max((len(l),i+1) for i,l in enumerate(src[f]))
    print(f,'max resolved',mx,'max src',ms)
