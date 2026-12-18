#!/bin/bash
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
set -e
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad; D=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ckpt/scratch/wpdp-p1A
cd $D
nice -n 19 tar -C $S -cf - wpdp axmod_p1A cpfmod2gf_p1A cplmod_p1A prov_p1A wpd prodprep/run_s1A/s1A.cfg | split -b 95M -d -a 2 - wpdp-p1A.tar.part
sha256sum wpdp-p1A.tar.part* > parts.sha256
cat wpdp-p1A.tar.part* | md5sum | cut -d' ' -f1 > tar.md5
cat wpdp-p1A.tar.part* | tar -tvf - > LISTING.txt
echo "done $(date -u +%H:%M:%S): $(ls wpdp-p1A.tar.part* | wc -l) parts, $(cat wpdp-p1A.tar.part* | wc -c) bytes, md5 $(cat tar.md5), $(wc -l < LISTING.txt) entries"
