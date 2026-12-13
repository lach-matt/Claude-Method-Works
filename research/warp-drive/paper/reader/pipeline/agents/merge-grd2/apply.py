import hashlib, sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
praw=open(R+'proofs/P-GRD2.md','rb').read()
assert hashlib.md5(praw).hexdigest()=='244bcb342034949ea1bdfcfd39d6ffa6'
P=praw.decode('utf-8').split('\n')
chp=R+'chapters/87-ten-l5.md'
craw=open(chp,encoding='utf-8').read()
assert craw.endswith('\n') and not craw.endswith('\n\n')
C=craw[:-1].split('\n')
print('chapter lines', len(C))
# section: line 1 through last line of rem:tl5-hfs-what (before '### Placement')
pl=P.index('### Placement')
sec=P[:pl]
while sec[-1]=='': sec.pop()
assert sec[0]=='### The constants sharpened a second time {#sec:tl5-hfs}'
rw=[i for i,l in enumerate(sec) if '{#rem:tl5-hfs-what}' in l]; assert len(rw)==1
print('section lines', len(sec), 'rem:tl5-hfs-what at', rw[0]+1, 'last line:', sec[-1])
# item 2 old/new, explicit
old=["its coefficients, less 1 for the subtracted term. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of",
     "[[thm:tl5-hfg]] and [[thm:tl5-hf4g]] are established in this paper for no background at 10 l5."]
new=["its coefficients, less 1 for the subtracted term. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of",
     "[[thm:tl5-hfg]] and [[thm:tl5-hf4g]] are established in this paper for no background at 10 l5. [[sec:tl5-hfs]]",
     "sharpens these constants a second time ([[thm:tl5-hfs]], [[thm:tl5-hf4s]])."]
# confirm these are verbatim in the proof file's item 2
i2=[i for i,l in enumerate(P) if l.startswith('*2. ')][0]
assert P[i2+2:i2+4]==old and P[i2+4]=='' and P[i2+5]=='New:' and P[i2+6]=='' and P[i2+7:i2+10]==new and P[i2+10]==''
hits=[k for k in range(len(C)-len(old)+1) if C[k:k+len(old)]==old]
print('item2 old hits (1-based):', [h+1 for h in hits])
if len(hits)!=1: sys.exit('STOP: item 2 old text not unique')
k=hits[0]
C=C[:k]+new+C[k+len(old):]
print('item2 applied at lines', k+1, '-', k+len(new))
# item 1: rem:tl5-hfg-powers last line must be the line k+len(new) (1-based); confirm it is end of chapter / of remark
rp=[i for i,l in enumerate(C) if '{#rem:tl5-hfg-powers}' in l]; assert len(rp)==1
after=k+len(new)  # index of line after item-2 end (0-based)
assert after==len(C), ('remark not last', after, len(C))
C=C+['']+sec
open(chp,'w',encoding='utf-8').write('\n'.join(C)+'\n')
print('section inserted at lines', after+2, '-', len(C), '; new length', len(C))
