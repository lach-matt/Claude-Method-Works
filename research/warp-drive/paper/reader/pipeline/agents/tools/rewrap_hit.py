import sys,re,json
W=sys.argv[1]; R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
sys.path.insert(0,W); import os; os.chdir(W)
import assemble
chs=assemble.load(); numbered,labels,_=assemble.number(chs)
RX=assemble.REF_RX
def worst(lab):
    v=labels.get(lab,'??')
    # pad a chapter-local number to three digits after the last dot
    m=re.match(r'^(.*\b\d+\.)(\d+)(.*)$',v)
    if m and len(m.group(2))<3: v=m.group(1)+'9'*3+m.group(3)
    return v
def rlen(s): return len(RX.sub(lambda mm: worst(mm.group(1)+':'+mm.group(2)), s))
H=open(R+'chapters/83-localised-data.md',encoding='utf-8').read().split('\n')
start=[i for i,l in enumerate(H) if l.startswith('in u (∂_uΨ = G < 0 since f > 0, [[prop:bg-rays]])')]
assert len(start)==1; s=start[0]
e=s
while H[e+1].strip(): e+=1
old=H[s:e+1]
words=' '.join(old).split(' ')
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
out=[];cur=[]
for w in words:
    cand=' '.join(cur+[w])
    if cur and (len(cand)>121 or rlen(cand)>121):
        nxt=[w]
        while BAD.match(' '.join(nxt)+' ') and len(cur)>1: nxt=[cur.pop()]+nxt
        out.append(' '.join(cur)); cur=nxt
    else: cur.append(w)
out.append(' '.join(cur))
# trim common tail (resync)
k=0
while k<min(len(old),len(out)) and old[-1-k]==out[-1-k]: k+=1
oldc=old[:len(old)-k] if k else old; newc=out[:len(out)-k] if k else out
print('start line',s+1,'old lines',len(oldc),'new lines',len(newc))
for l in newc: print(len(l),rlen(l),l)
json.dump({'line':s+1,'old':'\n'.join(oldc),'new':'\n'.join(newc)},open(sys.argv[2],'w'),ensure_ascii=False)
