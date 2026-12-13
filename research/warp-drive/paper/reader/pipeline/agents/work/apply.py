import sys
# usage: apply.py FILE OLDFILE NEWFILE  -- replace exact unique occurrence
f,oldf,newf=sys.argv[1:4]
t=open(f,encoding='utf-8').read()
old=open(oldf,encoding='utf-8').read().rstrip('\n')
new=open(newf,encoding='utf-8').read().rstrip('\n')
n=t.count(old)
if n!=1: print('occurrences',n); sys.exit(1)
open(f,'w',encoding='utf-8').write(t.replace(old,new))
print('replaced')
