import sys; sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpd/w'); sys.argv=['wpd.py']; import wpd
CD='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/out'
for cf in ['/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/s1A.cfg', '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/prodprep/run_s1A/s1A_v1.cfg', '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpd/w/ref/tB2.cfg']:
    try: print(cf.split('/')[-1], 'BOUND', wpd.bind_check(CD, cf))
    except SystemExit as e: print(cf.split('/')[-1], 'REFUSED:', str(e)[:220])
