"""PHI-F: merge t1w outputs of one site (same site, mu, kmax) into one file: the union of their runs.  usage: merge.py OUT IN..."""
import sys, json
out = None
for p in sys.argv[2:]:
    d = json.load(open(p))
    if out is None:
        out = d
    else:
        assert all(out[k] == d[k] for k in ('site', 'mu', 'kmax')), p
        for m, R in d['runs'].items():
            assert m not in out['runs'], (p, m)
            out['runs'][m] = R
json.dump(out, open(sys.argv[1], 'w'), indent=1)
