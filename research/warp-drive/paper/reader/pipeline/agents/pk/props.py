import re,sys
sys.path.insert(0,'/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/sim')
import os; os.chdir('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/sim')
import assemble
labels=[o for o in assemble.number(assemble.load()) if isinstance(o,dict)][0]
def res(l): return re.sub(r'\[\[([a-z]+:[a-z0-9\-]+)\]\]',lambda m: labels.get(m.group(1),'XXXX'),l)
blocks=open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/proposals.txt').read().split('\n')
bad=0
for i,l in enumerate(blocks):
    if l.startswith('@@'): continue
    r=res(l)
    if len(l)>121 or len(r)>121 or 'XXXX' in r:
        print('LONG/UNRES',i,len(l),len(r),l[:60]); bad+=1
    if i>0 and blocks[i-1].strip() and not blocks[i-1].startswith('@@') and re.match(r'^(\+ |- |\* |> |#|=|\|)',l):
        print('WRAP',i,l[:50]); bad+=1
    if i>0 and blocks[i-1].strip() and not blocks[i-1].startswith('@@') and re.match(r'^(\+ |- |\* |> |#|=|\|)',r):
        print('WRAPR',i,r[:50]); bad+=1
print('bad',bad)
