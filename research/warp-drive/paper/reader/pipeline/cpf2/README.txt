Frozen for p1A by the coordinator, 2026-12-12, after R-WP-CPF2 (CONFIRMED WITH THE FIXED COPY AND THE FIXED CODE;
notes/reviews/R-WP-CPF2.md). R-WP-CPF2's code_fix (cpfmod2.py c097ac5a, cpfcheck2.py 0d7786e5, cpfself2.py a1efe38b)
with vm.py fb6bcf6e; code.md5 is R-WP-CPF2's code_fix.md5 (74 files), checked intact at the freeze and again after the
quick selftest (all_pass). Replaces cpfmod 58dc59e4 (S/cpfmod_p1A, kept as the fallback) on p1A, under NAME cpf2.
It accepts wpd.py 1477e3e6, c0bb1c5a, 15288c29 and 042da6c7; the frozen WP-CPF2 copy (S/wpcpf2/cpfmod2_p1A, fb70b41c)
refuses WP-GF's two.
Place: R-WP-CPF §2 step 5, alone, after the 042da6c7 install, after WP-L4's workers exit and after the last refinement
pass; then cpfcheck2, verify, then the ax pass (S/axmod_p1A), then finish. Settings: WPCPF_MMAX=3 WPCPF_IMAX=0
WPCPF_SPLIT=10.2,7.35,0,16,0.6,11 WPCPF_MEMCAP_MB=2400, timeout 43200, detached; repeat until "extra cpf2: 0 chunks
written". Check: cpfcheck2.py RUN cpf2 c097ac5a65143d1109d0bce12a11d4bf 3 0 SPLIT. After the pass, a FLOAT check of
the budget on p1A's final v < 0.6 leaves (R-WP-CPF2 m5). Run every job with PYTHONDONTWRITEBYTECODE=1: a __pycache__
under code/ breaks the md5 check (n6). Command lines: R-WP-CPF2's review §3.
