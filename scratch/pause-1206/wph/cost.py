#!/usr/bin/env python3
"""CPU cost of H per row (process time): the chain alone, and the chain with A1 at the bounds and at the targets, on one
validation case swept over the evaluator's r and sp grids (2 x 15 per row). Usage: cost.py CASE.json"""
import json, os, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h

RB = [0.001, 0.003]
SPL = [0.999, 0.99, 0.95, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001]


def main(fn):
    raw = json.load(open(fn))
    raw['sweep'] = dict(r=RB, sp=SPL)
    raw['rule_over'] = 'all'
    t0 = time.process_time()
    case = h.load_case(raw)
    t1 = time.process_time()
    res = [h.chain(row, case['policy']) for row in case['rows']]
    t2 = time.process_time()
    out = h.run_case(case)
    t3 = time.process_time()
    n = len(case['rows'])
    print('%s: %d rows; load %.3f s, chain %.4f s/row, chain + A1 (twice) + rule %.4f s/row (process time)'
          % (os.path.basename(fn), n, t1 - t0, (t2 - t1) / n, (t3 - t2) / n))
    ids = [r['id'] for r in case['rows']]
    print('  rule row over the sweep: %s, pins %.2f / %.2f' % (ids[out['rule']], float(out['rows'][out['rule']]['pin_rho']),
                                                               float(out['rows'][out['rule']]['pin_f'])))
    h.PREC = 128
    t4 = time.process_time()
    out2 = h.run_case(h.load_case(raw))
    t5 = time.process_time()
    print('  at 128 bits: %.4f s/row, same rule row %s, same pins %s' % ((t5 - t4) / n, out2['rule'] == out['rule'],
          (out2['rows'][out2['rule']]['pin_f'], out2['rows'][out2['rule']]['pin_rho'])
          == (out['rows'][out['rule']]['pin_f'], out['rows'][out['rule']]['pin_rho'])))


if __name__ == '__main__':
    main(sys.argv[1])
