"""pages for f alone and with the rho requirement at the Pareto rows (f, rho) of each theta; cached in pagesQ_cache.json"""
import json, subprocess, sys, os, re
from sumQ import load, rows, best, pareto, CASES
CN = {(1, '-2.00'): 's1A 2_2', (2, '-2.00'): 's2A 2_2', (1, '-1.10'): 's1D 3_2', (2, '-1.10'): 's2D 2_2'}
cache = json.load(open('pagesQ_cache.json')) if os.path.exists('pagesQ_cache.json') else {}
def pages(case, mu, lf, lfr, L):
    key = '%s|%g|%.1f|%s|%.2f' % (case, mu, lf, '-' if lfr is None else '%.1f' % lfr, L)
    if key not in cache:
        c, lay = case.split()
        out = subprocess.run(['python3', '../g0c/pages.py', c, lay, '4', '%g' % mu, '%.1f' % lf, '-' if lfr is None else '%.1f' % lfr, '%.2f' % L], capture_output=True, text=True).stdout
        m = re.search(r'pages (\d+)', out); cache[key] = int(m.group(1)) if m else None
        json.dump(cache, open('pagesQ_cache.json', 'w'))
    return cache[key]
res = {}
for seed, us in CASES:
    R, X = load(seed); case = CN[(seed, us)]
    if best(R, us, 'q|-|') is None: continue
    ths = sorted(set(d['th'] for k, d in rows(R, us, 'q|-|')))
    print('== %s' % case)
    allbest = None
    for th in ths:
        front = pareto(rows(R, us, 'q|-|%g|' % th))[:8]
        kb, db = best(R, us, 'q|-|%g|' % th)
        pf = pages(case, db['mu'], db['logf'], None, db['L'])
        cand = []
        for k, d in front:
            cand.append((pages(case, d['mu'], d['logf'], d['logrho'], d['L']), k, d))
        pr, kr, dr = min(cand, key=lambda t: t[0])
        print('  th=%-5g best f %s f %.1f rho %.1f: pages f %d | min pages with rho %d at %s (f %.1f rho %.1f)' % (th, kb, db['logf'], db['logrho'], pf, pr, kr, dr['logf'], dr['logrho']))
        if allbest is None or pr < allbest[0]:
            allbest = (pr, th, kr, dr)
    print('  -> printing choice: theta %g, %d pages (%s, f %.1f, rho %.1f)' % (allbest[1], allbest[0], allbest[2], allbest[3]['logf'], allbest[3]['logrho']))
