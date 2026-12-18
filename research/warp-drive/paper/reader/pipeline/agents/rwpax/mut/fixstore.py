"""R-WP-AX: axself's store test (its six controls) with the checker replaced by code_fix/axcheck.py; axmod stays the
frozen 995444fe (the s1xf fixture's module).  usage: fixstore.py"""
import sys, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, 'code'))
import axself as AS
FIX = os.path.join(R, 'code_fix', 'axcheck.py')
def run_check(st, md5, out=False):
    r = subprocess.run([sys.executable, FIX, st, 'ax', md5, 'cpl', 'cpf'], capture_output=True, text=True)
    return (r.returncode, r.stdout + r.stderr) if out else r.returncode
AS.run_check = run_check
AS.t_store()
