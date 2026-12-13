"""mkvals.py (R-WP-F1): the values JSON for mkfixed.py; md5s measured now.  usage: python3 mkvals.py EXTRA.json OUT.json"""
import sys, json, hashlib, os
R = os.path.dirname(os.path.abspath(__file__))
X = json.load(open(sys.argv[1]))
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
CH = [('cinf.py', "k₁ with 𝔨_♯K_rec (from --ksharp, else the cells' Ksharp_tab, else the bound c(h)K_rec^r), each labelled; "
       "the s1 file's dict digest read, a missing one refused; refuses an existing output; records the cells' su_spec; fx "
       "and x_z sources labelled; selftest tests face_int, store() and the fixes, exits 1 on failure"),
      ('ksharp.py', 'new: 𝔨_♯K_rec per query cell with PORT-B\'s lf3.item4 at u = 1, h = 2 × 10⁻⁴; checks K_rec^r against '
       'the cells; refuses an existing output'),
      ('sufix.py', 'outward rounding tested against exact rationals; absolute final step; write refuses existing files and '
       'missing directories; install keeps the originals per module and refuses foreign patches and overriding '
       'subclasses; `installed`; choose checks the candidates, the store digest and (unless --allow-hybrid) that the '
       'letters were read from the store, and records the code md5s; exits 1 on failure'),
      ('sufix_run.py', 'only wpfrun.py; absolute OUT; runs under `installed`; checks the hook ran and the output su2; '
       'writes the choice, its sha256 and the code md5s into the output JSON'),
      ('wscan.py', 'absolute WSCAN_OUT, refused inside the store; 𝔨_♯K_rec in the CREF objective and in the saved cells; '
       'letter status in the jsonl; uninstalls in a finally'),
      ('test_hooks.py', 'new: the hook fixes on fake modules, 12 checks')]
V = dict(code_fix=[(f, md5(os.path.join(R, 'code_fix', f)), c) for f, c in CH],
         proc_file=os.path.join(R, 'review_draft_proc.md'),
         cinf_fix_file=('S/rwpf1/out/cinf_jobC_ksharp.npz (md5 %s), on the 2,636 cells refined with 𝔨_♯K_rec, and '
                        'S/rwpf1/out/cinf_p70_auto_fix2.npz (md5 %s), on WP-F1\'s cells' % (md5(os.path.join(R, 'out', 'cinf_jobC_ksharp.npz')),
                        md5(os.path.join(R, 'out', 'cinf_p70_auto_fix2.npz')))))
V.update(X)
json.dump(V, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
print(json.dumps(V, indent=1, ensure_ascii=False)[:3000])
