"""R-WP-GF: run code_fix supersede.py --move --all-residue with os.remove made to raise right after its first call,
that is after the first chunk's .sha256 is removed and before its .npz is: the crash window of the move."""
import sys, os, runpy
run, script = sys.argv[1], sys.argv[2]
sys.argv = [script, run, '--move', '--all-residue']
real = os.remove; n = [0]
def boom(p):
    n[0] += 1; real(p)
    if n[0] == 1:
        raise SystemExit('simulated crash after removing %s' % p)
os.remove = boom
runpy.run_path(script, run_name='__main__')
