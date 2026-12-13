import re,sys
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
L=s.split('\n')
names={'thm':'Theorem 87.123','lem':'Lemma 87.123','prop':'Proposition 87.123','cor':'Corollary 87.123','def':'Definition 87.123',
'rem':'Remark 87.123','eq':'(87.123)','sec':'Section 87.12.3','ch':'Chapter 87','app':'Appendix A','part':'Part III'}
bad=0
for i,l in enumerate(L,1):
    r=re.sub(r'\[\[(\w+):[a-z0-9\-]+\]\]',lambda m:names[m.group(1)],l)
    r=re.sub(r'\{#(\w+):[a-z0-9\-]+\}',lambda m:'(87.123)' if m.group(1)=='eq' else '',r)
    if len(l)>121 or len(r)>121:
        print('LONG',i,len(l),len(r),l[:50]); bad+=1
    if '\\' in l: print('BACKSLASH',i); bad+=1
    if '`' in l: print('BACKTICK',i); bad+=1
for i in range(1,len(L)):
    prev=L[i-1]; cur=L[i]
    if prev.strip()!='' and not cur.startswith('    ') and re.match(r'^(\+ |- |\* |> |#|=|\|)',cur):
        print('BADSTART',i+1,cur[:40]); bad+=1
for m in re.finditer(r'\{#(\w+):([^}]+)\}|\[\[(\w+):([^\]]+)\]\]',s):
    key=m.group(2) or m.group(4)
    if key!=key.lower(): print('UPPER',key); bad+=1
print('bad',bad)
