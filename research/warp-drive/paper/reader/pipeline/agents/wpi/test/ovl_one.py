"""WP-I test: Lambda on one strip of one element, from one region file (the full agg needs every region of the
element's strips).  s5layout.strips is narrowed to that strip for this process only; the output is renamed so that it
can never be taken for an element's overlap file.   usage: ovl_one.py RUNDIR i j region"""
import sys, os, json
CODE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')
os.environ.setdefault('NAPP1', os.path.join(CODE, 'reused', 'napp1B'))
for p_ in (os.environ['NAPP1'], os.path.join(CODE, 'reused'), CODE):
    sys.path.insert(0, p_)
import s5layout, s5ovl
rundir, i, j, k = sys.argv[1], int(sys.argv[2]) - 1, int(sys.argv[3]) - 1, int(sys.argv[4])
full_regs = list(s5layout.strip_regions().items())        # before narrowing: strip_regions calls strips
key = full_regs[k][0]
s5ovl.regions = lambda: full_regs
full = s5layout.strips
s5layout.strips = lambda a, b: [s for s in full(a, b) if (tuple(s[0]), tuple(s[1]), s[2]) == key]
assert len(s5layout.strips(i, j)) == 1
out = s5ovl.cmd_agg(rundir, i, j)
os.replace(os.path.join(rundir, 'ovl_%d%d.json' % (i + 1, j + 1)), os.path.join(rundir, 'test_ovl_%d%d_region%d.json' % (i + 1, j + 1, k)))
print('resources', out['resources'])
