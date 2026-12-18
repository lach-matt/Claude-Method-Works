"""WP-PROV2: the report's file table (section 11), every md5 measured now; and prov_p1A2/code.md5 regenerated.
usage: filelist.py [--code-md5]   (prints the markdown; with --code-md5 also rewrites prov_p1A2/code.md5)"""
import os, sys, hashlib, re
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
W = S + '/wpprov2'; P = W + '/prov_p1A2'
PRUNE = {'p1Acopy', 'pilot', 'test', 'out', 'logs', '__pycache__'}


def md5(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def code_files():
    keep = re.compile(r'(\.py|\.sh)(\.[0-9a-f]{8}|\.wl2orig)?$|^README\.txt(\.prov_p1A)?$')
    out = []
    for d, sub, fs in os.walk(P):
        rel = os.path.relpath(d, P)
        sub[:] = sorted(x for x in sub if not (rel == '.' and x in PRUNE) and x != '__pycache__')
        for f in sorted(fs):
            r = os.path.normpath(os.path.join(rel, f))
            if keep.search(f) or r.startswith('vendor/'):
                out.append('./' + r)
    return sorted(out)


ROWS = [  # (path relative to S, what it is, before)
    ('wpprov2/prov_p1A2/prov/s1file.py', 'step 2c: the s1 file (new)', ''),
    ('wpprov2/prov_p1A2/prov/precheck.py', 'm6: how the run finished, before step 1 (new)', ''),
    ('wpprov2/prov_p1A2/prov/contract.py', 'item 8: contraction tool (new)', ''),
    ('wpprov2/prov_p1A2/prov/refine_named.py', 'item 9: refine-named (new)', 'c80c4de7, 7bac766f'),
    ('wpprov2/prov_p1A2/prov/storeprov.py', 'm9: engine binding; check reports engines', '81e6e73f (S/prov_p1A)'),
    ('wpprov2/prov_p1A2/prov/selftest.py', 'section 19: engine and n3 tests', 'e2bc9ffe (S/prov_p1A)'),
    ('wpprov2/prov_p1A2/prov/planner.py', 'n3: +inf parent letters', 'e2e77798'),
    ('wpprov2/prov_p1A2/prov/rundigest.py', "R-WP-PROV's, unchanged", 'a50d1114'),
    ('wpprov2/prov_p1A2/vendor/d5_residue.npz', "WP-GF's residue census (= S/wpgf/diag/d5_residue.npz)", ''),
    ('wpprov2/prov_p1A2/cons/wph/h_conv.py', 'm3', '0707b3a1'),
    ('wpprov2/prov_p1A2/cons/wph/hbind.py', 'm3, n4', '318d04ce'),
    ('wpprov2/prov_p1A2/drun.sh', 'm6: pass_k, never overwrites', '83586c13'),
    ('wpprov2/prov_p1A2/job.sh', 'path pointed at the copy', '4d33b1e3 (R-WP-PROV fix)'),
    ('wpprov2/prov_p1A2/cons/wpf/wpfrun.py', 'F reads the s1 file; WPF_OUT', '708dc04b'),
    ('wpprov2/prov_p1A2/cons/wl2/wpfrun.py', "W-L2's reader of the s1 file; WPF_OUT", '37f736d7'),
    ('wpprov2/prov_p1A2/cons/wl2/wdproved.py', 'an s1 file replaces each leaf s1', '2d0d9f3e'),
    ('wpprov2/prov_p1A2/cons/wl2/wdrun2.py', 'cache rules, s1 and store account recorded; store-bound cache', '4cd24773, 53350fa6'),
    ('wpprov2/prov_p1A2/cons/wpp/wpp_e2e.py', 'G: s1_check, WPP_OUT', '2255cebf'),
    ('wpprov2/prov_p1A2/README.txt', 'WP-PROV2 paragraph appended', 'README.txt.prov_p1A'),
    ('wpprov2/prov_p1A2/code.md5', 'every program of the copy', ''),
    ('wpprov2/tools/patch2c.py', 'step 2c consumer edits (exact, md5-asserted)', ''),
    ('wpprov2/tools/patch6.py', "item 6: wdrun2's store-bound cache", ''),
    ('wpprov2/tools/test_patch6.py', "patch6's tests", ''),
    ('wpprov2/tools/consumers.sh', 'the consumer runs (F, G, WL2)', ''),
    ('wpprov2/tools/consumers2.sh', 'the same with the split WL2_p1A steps', ''),
    ('wpprov2/tools/cmp2c.py', 'bit-for-bit comparison with the adopted figures', ''),
    ('wpprov2/tools/drun_test.sh', "drun's tests", ''),
    ('wpprov2/tools/postpass.sh', "the pilot's worker and post-passes", ''),
    ('wpprov2/tools/cutl0.py', "the pilot's one-cell level-0 plan", ''),
    ('wpprov2/tools/q1.sh', 'pilot steps (precheck, refine-named dry and live)', ''),
    ('wpprov2/tools/filelist.py', 'this table and code.md5', ''),
    ('wpprov2/tools/assemble.py', 'puts this report together', ''),
    ('wpprov2/tools/mkfiles.sh', 'section 11: code.md5, then this table', ''),
    ('wpprov2/tools/cmpg.py', "G against WP-PROV's adopted G output, every leaf", ''),
    ('wpprov2/prov_p1A2/prov/test_contract_sides.py', "contract's cpl and cpf2 columns (synthetic sidecars on a copy)", ''),
    ('wpprov2/eng/wpd.py', "the pilot's wpd.py (= S/wpgf/patch/wpd_l4_gf.py)", ''),
    ('wpprov2/eng/run/worker.sh', "the pilot's worker (WP-L4's)", ''),
    ('wpprov2/prov_p1A2/out/pass_0/s1_dump.json', 'the s1 file at the dump value', ''),
    ('wpprov2/prov_p1A2/out/pass_0/s1_h_demo.json', 'the s1 file of a real H run (demonstration)', ''),
    ('wpprov2/NOTES.md', 'notes, as at assembly (one line recording this report\'s md5 was appended after)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/F/wpfrun_s1_A.json', 'F through the provider, p1A copy, hybrid (step 5 output)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/F.digests.json', 'drun record of pass_0/F', ''),
    ('wpprov2/prov_p1A2/out/pass_0/F_s1h/wpfrun_s1_A.json', 'F at the H-run s1 (moved)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/F_s1h.digests.json', 'drun record of pass_0/F_s1h', ''),
    ('wpprov2/prov_p1A2/out/pass_0/F_stub/wpfrun_s1_A.json', 'F on the stub', ''),
    ('wpprov2/prov_p1A2/out/pass_0/WL2/wdv_ad_wpf_part.run1.json', 'W-L2 stub run 1, partial record (OOM-killed in the final query)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_build.json', 'item 6 phase 1 record (build cache key and sha256)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/WL2_p1A_build.digests.json', 'drun record of pass_0/WL2_p1A_build', ''),
    ('wpprov2/prov_p1A2/out/pass_0/WL2_p1A/wdv_ad_wpf_part.json', 'item 6: W-L2 through the provider, partial record', ''),
    ('wpprov2/prov_p1A2/out/pass_0/WL2_p1A.digests.json', 'drun record of pass_0/WL2_p1A (stopped in the final query)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/G.json', 'G through the provider (step 6 output)', ''),
    ('wpprov2/prov_p1A2/out/pass_0/G.digests.json', 'drun record of pass_0/G', ''),
    ('wpprov2/prov_p1A2/out/pass_0/check_p1Asnap.json', 'item 5: storeprov check of the p1A chunk copy', ''),
    ('wpprov2/prov_p1A2/logs/selftest_prov_5.log', 'provider selftest 90/90', ''),
    ('wpprov2/prov_p1A2/logs/hbind_selftest.log', 'hbind selftest 37/37', ''),
    ('wpprov2/prov_p1A2/logs/h_conv_selftest.log', 'h_conv selftest 14/14', ''),
    ('wpprov2/prov_p1A2/logs/s1file_selftest.log', 's1file selftest 19/19', ''),
    ('wpprov2/prov_p1A2/logs/refine_named_selftest.log', 'refine-named selftest 21/21 and P10 negative control', ''),
    ('wpprov2/prov_p1A2/logs/test_patch6.log', 'patch6 tests 8/8', ''),
    ('wpprov2/logs/precheck_selftest.log', 'precheck selftest 15/15', ''),
    ('wpprov2/logs/drun_test.log', 'drun tests 8/8', ''),
    ('wpprov2/logs/contract_selftest_rwpd_s1_nopts.log', 'contract selftest, no point column', ''),
    ('wpprov2/logs/contract_selftest_rwpd_s1_pts.log', 'contract selftest with the point column', ''),
    ('wpprov2/logs/test_contract_sides.log', 'contract sidecar test 6/6', ''),
    ('wpprov2/logs/cmpg_G_p1A.log', 'G through the provider: 644 leaves, 0 differ', ''),
    ('wpprov2/logs/rn_live.log', 'refine-named live on the pilot', ''),
    ('wpprov2/pilot/pq/levels/L01.npz', "the pilot's level 1, written by refine-named through wpd.write_level", ''),
    ('wpprov2/pilot/pq/refine_named.log', "refine-named's record on the pilot", ''),
    ('wpprov2/eng_rwpd/wpd.py', "rwpd_s1's wpd.py (= S/wpd/wpd.py), for contract's point column", ''),
]


def main():
    if '--code-md5' in sys.argv:
        lines = ['%s  %s' % (md5(os.path.join(P, f[2:])), f) for f in code_files()]
        open(os.path.join(P, 'code.md5'), 'w').write('\n'.join(lines) + '\n')
        print('code.md5: %d lines, md5 %s' % (len(lines), md5(os.path.join(P, 'code.md5'))), file=sys.stderr)
    print('| file (under S) | md5 | what | before |')
    print('|---|---|---|---|')
    for r, what, before in ROWS:
        fn = os.path.join(S, r)
        m = md5(fn) if os.path.exists(fn) else 'MISSING'
        print('| `%s` | %s | %s | %s |' % (r, m, what, before or '—'))
    for extra in sys.argv[1:]:
        if extra.startswith('--'):
            continue
        fn = os.path.join(S, extra)
        print('| `%s` | %s | | — |' % (extra, md5(fn) if os.path.exists(fn) else 'MISSING'))


if __name__ == '__main__':
    main()
