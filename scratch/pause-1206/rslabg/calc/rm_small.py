"""R-SLAB-G: S_M and r_M (with eps_M) at small K on one dump, with the integrals.py of the directory given first;
run once with code/ (SLAB-G's 0111cec2) and once with code_fix/ (the three rounding fixes), compare the json outputs.
usage: rm_small.py CODEDIR DUMP2.npz RECORD.json K OUT.json"""
import sys, os, json, time
CODE = os.path.abspath(sys.argv[1])
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/code'
sys.path[:0] = [CODE, G]
import integrals as IG
assert IG.__file__.startswith(CODE), IG.__file__
import validate as V, validate_r2 as VR
from slabg import Domain, Slabs, HALF
from fractions import Fraction as Fr
D = V.load(sys.argv[2]); st = VR.setup_r(D); K = int(sys.argv[4])
us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
S1 = Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us_f))
t0 = time.time(); sm = IG.S_M(A, S1); rm = IG.r_M(A, S1, sm)
o = dict(code=IG.__file__, K=K, SM_A=float(sm['A']), SM_B=float(sm['B']), rMr=float(rm['rMr']), rM0=float(rm['rM0']), eMc=float(rm['eMc']),
         choice=[int(c) for c in sm['choice']], time=time.time() - t0)
json.dump(o, open(sys.argv[5], 'w'), indent=1); print(json.dumps(o))
