import sys
root=sys.argv[1]; prf=open(sys.argv[2],encoding='utf-8').read().split('\n')
chp=root+'/chapters/87-ten-l5.md'; ch=open(chp,encoding='utf-8').read().split('\n')
trail = ch[-1]==''
if trail: ch=ch[:-1]
end=prf.index('### Placement'); sec=prf[:end]
while sec[-1]=='': sec=sec[:-1]
assert sec[0].startswith('### The constants sharpened a second time')
def item(n):
    k=[i for i,l in enumerate(prf) if l.startswith('*%d. '%n)][0]
    i=k
    while not prf[i].endswith('Old:'): i+=1
    i+=2; old=[]
    while prf[i]!='': old.append(prf[i]); i+=1
    while prf[i]!='New:': i+=1
    i+=2; new=[]
    while prf[i]!='': new.append(prf[i]); i+=1
    return old,new
o,nw=item(2)
m=len(o); hits=[k for k in range(len(ch)-m+1) if ch[k:k+m]==o]
assert len(hits)==1,hits
k=hits[0]; ch=ch[:k]+nw+ch[k+m:]
print('item2 at',k+1,'; last line of chapter is item2 end:', k+len(nw)==len(ch))
assert k+len(nw)==len(ch)
ch=ch+['']+sec
open(chp,'w',encoding='utf-8').write('\n'.join(ch)+('\n' if trail else ''))
print('section lines',len(sec),'new length',len(ch))
