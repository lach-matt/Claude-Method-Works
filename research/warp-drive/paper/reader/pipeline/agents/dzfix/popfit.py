"""DZ-FIX queue: print and remove the first line of queue.txt whose estimate (field 5; MAP lines 300 s) fits LEFT seconds.
usage: popfit.py LEFT   (exit 1 if none fits, 2 if the queue is empty)"""
import sys, os
left = int(sys.argv[1])
L = [l for l in open('queue.txt').read().splitlines() if l.strip()]
if not L: sys.exit(2)
for i, l in enumerate(L):
    f = l.split('|')
    est = 300 if f[0] == 'MAP' else int(f[4]) if len(f) > 4 and f[4] else 1800
    if est <= left:
        open('queue.tmp', 'w').write(''.join(x + '\n' for j, x in enumerate(L) if j != i)); os.replace('queue.tmp', 'queue.txt')
        print(l); sys.exit(0)
sys.exit(1)
