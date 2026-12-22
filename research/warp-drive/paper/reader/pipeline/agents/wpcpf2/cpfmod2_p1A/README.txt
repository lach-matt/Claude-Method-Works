Frozen copy of WP-CPF2's F module (cpfmod2) for the jets pass's store p1A, made 2026-12-12T15:25Z from S/wpcpf2/code and
S/wpcpf2/vm.py by scripts/freeze.sh. __pycache__ removed; code.md5 lists every file under code/. Keep for the life of the
store if the coordinator confirms it (it replaces S/cpfmod_p1A's cpfmod 58dc59e4 on p1A, as that copy's README foresees).
cpfmod2.py fb70b41cc9df79489f84a386790cdbc2, cpfcheck2.py 0342c86d, cpfq.py fa8bf462, cpfsplit.py f6bb0f21,
cpfself2.py ce4889dc (not pinned), vm.py fb6bcf6e. cpfmod2's PIN checks 25 files at every import and refuses any that
differs. Every file shared with S/cpfmod_p1A/code is byte-identical to it, so the engine check passes on p1A as cpfmod's.
Settings on p1A: WPCPF_NAME=cpf2 WPCPF_MMAX=3 WPCPF_IMAX=0 WPCPF_SPLIT=10.2,7.35,0,16,0.6,11 WPCPF_MEMCAP_MB=2400
(BATCH default), the same on every pass. Order, command lines and costs: S/reader/reports/WP-CPF2.md section 7.
A log written by the addq lines there goes to addq.log here; nothing else here is to be written.
