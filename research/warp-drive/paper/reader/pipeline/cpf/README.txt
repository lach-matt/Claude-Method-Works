Frozen copy of WP-CPF's F module for the jets pass's store p1A, made 2026-12-12T12:15Z from S/wpcpf/code and
S/wpcpf/addq/vm.py (CONFIRMED WITH THE FIXED COPY by R-WP-CPF; review notes/reviews/R-WP-CPF.md, md5 7cdcd6fa as
saved). Keep for the life of the store. __pycache__ removed. code.md5 lists every file.
cpfmod.py 58dc59e4080d7b688c0b69b41508a13d, cpfcheck.py 0727cda0, cpl.py 39db23ad, cpf.py 5e7a0f55, cpfp.py 9de73e43,
vm.py fb6bcf6e. cpfself.py is R-WP-CPF's fixed selftest (94fc807d, adds gram2 and vertex2; not in cpfmod's PIN, so
cpfmod's md5 is unchanged); the original is kept beside it as cpfself.py.orig (600c6e43). Quick selftest run here
2026-12-12T12:14Z: all pass, every control caught, 2.8 CPU-s.
Settings on p1A (R-WP-CPF m3, m4): WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1, the same NAME (cpf), MMAX and FINE on every
pass. One chunk costs about 4,970 CPU-s, so a pass needs a long timeout (12 h) and must run detached, not as an agent
job; the whole pass is about 155.4 x N CPU-s, N the cells over all levels.
Order on p1A (coordinator, 2026-12-12, on R-WP-CPF's recommendation; the author may overrule it):
  1. DONE.json; 2. the coupling addq (S/cplmod_p1A); 3. the optional finish; 4. WP-L4's install, enable, resume
  (R-WP-L4 section 9); 5. when those workers have exited: this F addq, repeated to 0 chunks, then cpfcheck;
  6. verify, then finish. Never beside enable, retol, the workers or another addq.
Command lines: notes/reviews/R-WP-CPF.md section 2 (block B), with F=$S/cpfmod_p1A/code, and
  python3 $F/cpfcheck.py $RUN cpf 58dc59e4080d7b688c0b69b41508a13d 3 3
If a revised module (a new NAME and md5) is confirmed before step 5, it replaces this one; record which ran.
