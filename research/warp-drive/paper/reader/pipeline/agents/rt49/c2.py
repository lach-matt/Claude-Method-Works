from parse import *
print(len(D), sorted(D))
print(len(S))
# grouping check: each coefficient: first group <=10 digits, rest exactly 10
import re
for a,b in [(385,402),(423,474)]:
    for n in range(a,b+1):
        ln=L[n-1]
        body=ln.split('=',1)[1] if '=' in ln else ln
        toks=body.replace('−','').split()
        if not toks: continue
        first = '=' in ln
        for j,t in enumerate(toks):
            if (j==0 and first):
                if not (1<=len(t)<=10): print('first group bad',n,t)
            else:
                if len(t)!=10: print('group bad',n,t)
