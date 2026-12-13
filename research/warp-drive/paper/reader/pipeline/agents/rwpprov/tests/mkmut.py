"""R-WP-PROV: negative controls.  Builds S/rwpprov/mut/<name>/ as a copy of S/rwpprov/w/prov with one mutation each and
TEST pointed at S/rwpprov/mut/<name>/test.  usage: mkmut.py  (then run each mut/<name>/selftest.py)"""
import os, shutil, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
SRC = S + '/rwpprov/w/prov'
MUT = {
  'checked_noop': ("    return got if (want and want[0] == got) else False",
                   "    return got                                    # MUTANT: no comparison"),
  'up_takes_min': ("vals[n][ip] = max(xs) if end == 'up' else min(xs)",
                   "vals[n][ip] = min(xs) if end == 'up' else max(xs)   # MUTANT"),
  'from_uv_float': ("xl = lo_fr((aq((u0 + 1) / A)).asinh()); xh = hi_fr((aq((u1 + 1) / A)).asinh())",
                    "xl = Fr(math.asinh(float((u0 + 1) / A))); xh = Fr(math.asinh(float((u1 + 1) / A)))   # MUTANT: point map"),
  'no_sha_binding': ("if meta.get('chunk_sha256') != self.csha[(lev, c)]:",
                     "if False and meta.get('chunk_sha256') != self.csha[(lev, c)]:   # MUTANT"),
}
for name, (old, new) in MUT.items():
    d = S + '/rwpprov/mut/' + name
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    for f in ('storeprov.py', 'adapters.py', 'selftest.py'):
        shutil.copy(SRC + '/' + f, d + '/' + f)
    t = open(d + '/storeprov.py').read()
    assert t.count(old) == 1, (name, t.count(old))
    open(d + '/storeprov.py', 'w').write(t.replace(old, new))
    s = open(d + '/selftest.py').read()
    old_t = "TEST = S + '/rwpprov/w/test'"
    assert s.count(old_t) == 1
    open(d + '/selftest.py', 'w').write(s.replace(old_t, "TEST = S + '/rwpprov/mut/%s/test'" % name))
    print(name, 'built')
# hbind: check() ignores the certificate's set_id
d = S + '/rwpprov/mut/hbind_noset'
if os.path.exists(d):
    shutil.rmtree(d)
os.makedirs(d)
t = open(S + '/rwpprov/w/cons/wph/hbind.py').read()
old = "    if cert.get('set_id') != st['set_id']:"
assert t.count(old) == 1
open(d + '/hbind.py', 'w').write(t.replace(old, "    if False and cert.get('set_id') != st['set_id']:   # MUTANT"))
print('hbind_noset built')
