# R-SCOPE-P: print the files block (path relative to S/rscopep, bytes, md5) for the review.
import hashlib, os
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rscopep'
names = ['SCOPE-P.fixed.md', 'review_draft.md', 'tools/copychunks.py', 'tools/mkfixed.py', 'tools/bfill.txt',
         'tools/fillreview.py', 'tools/fileslist.py', 'runF.sh', 'h/hruns.sh', 'h/hruns.out',
         'w/cons/wpf/wpfrun_r.py', 'w/logs/f_A46.log', 'w/logs/f_B46su2.log',
         'w/cons/wpf/out/wpfrun_s1_A_A46.json', 'w/cons/wpf/out/wpfrun_s1_A_B46su2.json']
print('| file (S/rscopep/) | bytes | md5 |\n|---|---|---|')
for n in names:
    p = os.path.join(R, n)
    if os.path.exists(p):
        b = open(p, 'rb').read()
        print('| `%s` | %d | %s |' % (n, len(b), hashlib.md5(b).hexdigest()))
tot = 0
for dp, dn, fn in os.walk(R):
    for f in fn:
        tot += os.path.getsize(os.path.join(dp, f))
print('\nS/rscopep/ holds %.0f MB in all (p1Acopy/ and p1Acopy46/ are the copied chunks, each checked by sha256).' % (tot / 1e6))
