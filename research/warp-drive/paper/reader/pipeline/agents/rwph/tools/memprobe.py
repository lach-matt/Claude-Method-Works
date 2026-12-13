#!/usr/bin/env python3
"""R-WPH: retained memory of run_case's row results (tracemalloc), and the number of rows run_blocked keeps.
Usage: memprobe.py WPHDIR CASE.json"""
import json, sys, tracemalloc
sys.path.insert(0, sys.argv[1])
import h
raw = json.load(open(sys.argv[2]))
raw['sweep'] = dict(r=[0.001, 0.003], sp=[0.999, 0.99, 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001])
raw['rule_over'] = 'all'
case = h.load_case(raw)
n = len(case['rows'])
tracemalloc.start()
m0 = tracemalloc.get_traced_memory()[0]
out = h.run_case(case)
m1, pk = tracemalloc.get_traced_memory()
print('%d rows: retained by run_case %.1f kB/row (%.2f MB), traced peak %.2f MB' % (n, (m1 - m0) / n / 1024, (m1 - m0) / 2**20, pk / 2**20))
del out
tracemalloc.reset_peak()
m2 = tracemalloc.get_traced_memory()[0]
b = h.run_blocked(case, block=50)
m3, pk2 = tracemalloc.get_traced_memory()
print('run_blocked: kept %d rows; distinct f pins over all rows: rule %s same-floor %s; retained %.2f MB, peak above start %.2f MB'
      % (len(b['kept']), b['rule'], b['same_floor'], (m3 - m2) / 2**20, (pk2 - m2) / 2**20))
print('grid estimate at the measured retention: 195300 rows x %.1f kB = %.2f GB' % ((m1 - m0) / n / 1024, 195300 * (m1 - m0) / n / 2**30))
