import json,re
blocks=json.load(open('blocks.json'))
app=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC2.md').read()
ref=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/98-references.md').read()
def n(s): return re.sub(r'\s+',' ',s).strip()
na=n(app); nr=n(ref)
for c,k,ln,t in blocks:
    if k=='old':
        print(c,ln,'norm occ app:',na.count(n(t)),'ref:',nr.count(n(t)))
