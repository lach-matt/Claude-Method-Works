"""python3 mkqnext.py PREVQ OUTQ [TAILFILES...]: OUTQ = the lines of PREVQ never started (no 'started <line>' in runs.done),
cz lines first, then the TAILFILES' lines, then PREVQ's other unstarted lines; lines already started anywhere are dropped."""
import sys
prev, out, tails = sys.argv[1], sys.argv[2], sys.argv[3:]
started = set(l.split(' started ', 1)[1].strip() for l in open('runs.done') if ' started ' in l)
norm = lambda l: ' '.join(l.split())
P = [norm(l) for l in open(prev) if l.strip() and norm(l) not in started]
T = [norm(l) for f in tails for l in open(f) if l.strip() and norm(l) not in started]
cz = [l for l in P if l.split()[3] == 'cz']; rest = [l for l in P if l.split()[3] != 'cz']
seen, Q = set(), []
for l in cz + T + rest:
    if l not in seen: seen.add(l); Q.append(l)
open(out, 'w').write('\n'.join(Q) + '\n'); print(len(Q), 'lines ->', out)
