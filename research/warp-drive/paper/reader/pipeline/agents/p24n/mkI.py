"""P-GRD24 writer: build levelI.py = round 23's program (P-GRD23's mkH.py patches, giving p23n/levelH.py exactly) with
SCOPE-D's switches (mkD.py patches) on top, the new bracket following lem:tl5-hftheta-rec when P23REC=1:
the denominators of its nonlinear and H parts are 1 - x^psi and the H part's 2x is 2 x^psi (X^Theta of eq:tl5-hftheta-rec).
With every SD_* switch off levelI.py computes what levelH.py computes; with every P23* switch off as well, what levelG.py
computes."""
import ast, hashlib, os
SRC = 'levelG_src.py'
s = open(SRC).read()
assert hashlib.md5(s.encode()).hexdigest() == 'ee03a96b7b73075dfaaf80806039a8e8', 'source is not g0w/levelG.py'

# 1. round 23's patches, taken from P-GRD23's mkH.py by executing its rep() calls on this source
mk = open('mkH.py').read()
body = mk.split("src = open('levelG_copy.py').read()", 1)[1].split('ast.parse(src)', 1)[0]
ns = {'src': s}
exec(compile(body, 'mkH-reps', 'exec'), ns)
s = ns['src']
H_MD5 = hashlib.md5(s.encode()).hexdigest()
assert H_MD5 == '20ad723f7a528de7b497f4983557a01d', ('round 23 patches do not give p23n/levelH.py', H_MD5)

# 2. SCOPE-D's patches, taken from mkD.py (its md5 assertion of the source skipped, as the source is now levelH)
mkd = open('mkD.py').read()
bodyd = mkd.split("assert hashlib.md5(s.encode()).hexdigest() == 'ee03a96b7b73075dfaaf80806039a8e8', 'source is not g0w/levelG.py'", 1)[1]
bodyd = bodyd.split('ast.parse(s)', 1)[0]
ns = {'s': s, 'os': os}
exec(compile(bodyd, 'mkD-reps', 'exec'), ns)
s = ns['s']

# 3. the new bracket on top of round 23: X^Theta in its nonlinear and H parts when P23REC=1
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)
rep("""            nl_ = P21NL * s2 * SQ(43 * n) / (1 - x)
            lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)
            lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * SQ(43 * n / 2) * ALM[mu]
                   + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * x)) + dgam * np.sqrt(2 * wp))
""", """            xr_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x      # P-GRD24: X^Theta (lem:tl5-hftheta-rec)
            nl_ = P21NL * s2 * SQ(43 * n) / (1 - xr_)
            lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)
            lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * SQ(43 * n / 2) * ALM[mu]
                   + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * xr_)) + dgam * np.sqrt(2 * wp))
""")
ast.parse(s)
open('levelI.py.tmp', 'w').write(s)
os.replace('levelI.py.tmp', 'levelI.py')
print('levelH md5', H_MD5, 'levelI md5', hashlib.md5(s.encode()).hexdigest())
