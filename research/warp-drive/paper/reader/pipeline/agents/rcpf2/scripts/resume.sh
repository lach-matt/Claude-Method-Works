#!/bin/bash
# R-WP-CPF2, check 6: resume behaviour on a finished pilot run (copied first): same settings -> 0 chunks; other settings ->
# refused before config.json changes; a removed leaf sidecar -> recomputed, compared with the removed one.
# usage: resume.sh RUN WPD MMAX IMAX SPLIT OTHER_SPLIT CHUNKFILE_REL
set -u
R=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rcpf2
SRC=$1; WPD=$2; MMAX=$3; IMAX=$4; SPLIT=$5; OTHER=$6; CH=$7
RUN=${SRC}_resume; rm -rf $RUN; cp -a $SRC $RUN
# the copy's sidecars name the source path in nothing but WPCPF_RUN; the module binds by chunk sha256 and background
a() { WPCPF_RUN=$RUN WPCPF_NAME=cpf2 WPCPF_MMAX=$1 WPCPF_IMAX=$2 WPCPF_SPLIT=$3 python3 $R/vm.py $WPD addq $RUN cpf2 $R/code/cpfmod2.py F 2>&1 | grep -v "^\[vm\] [a-z]"; echo "rc ${PIPESTATUS[0]}"; }
echo "== same settings"; c0=$(md5sum $RUN/config.json | cut -c1-8); a $MMAX $IMAX $SPLIT; echo "config $c0 -> $(md5sum $RUN/config.json | cut -c1-8)"
echo "== other split $OTHER"; c0=$(md5sum $RUN/config.json | cut -c1-8); a $MMAX $IMAX $OTHER; echo "config $c0 -> $(md5sum $RUN/config.json | cut -c1-8)"
echo "== other IMAX"; a $MMAX $MMAX $SPLIT; echo "config $c0 -> $(md5sum $RUN/config.json | cut -c1-8)"
echo "== split none"; a $MMAX $IMAX none; echo "config $c0 -> $(md5sum $RUN/config.json | cut -c1-8)"
echo "== removed sidecar $CH, recomputed"
mkdir -p $RUN/removed; mv $RUN/$CH $RUN/$CH.sha256 $RUN/removed/
a $MMAX $IMAX $SPLIT
python3 - $RUN/removed/$(basename $CH) $RUN/$CH <<'PY'
import sys, numpy as np, json
A, B = np.load(sys.argv[1]), np.load(sys.argv[2])
diff = [k for k in A.files if k not in ('meta', 'cpf_cpu') and not np.array_equal(A[k], B[k])]
print('arrays', len(A.files), 'differ (other than meta, cpf_cpu):', diff, 'meta equal:', str(A['meta']) == str(B['meta']))
PY
python3 $R/code/cpfcheck2.py $RUN cpf2 $(md5sum $R/code/cpfmod2.py | cut -c1-32) $MMAX $IMAX $SPLIT | python3 -c "import sys,json; d=json.loads(sys.stdin.read().strip().splitlines()[-1]); print('cpfcheck2 after resume: nprob', d['nprob'], d['problems'][:3], 'chunks', d['chunks'])"
