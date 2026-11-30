#!/bin/bash
# copies the s1A_r checkpoint written at the end of Q1 column 15 (read-only), and extracts the line state
B=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv
Q=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/irule/qdref
SOL=/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver
LOG=$B/s1A_r/s1A.log
# wait for the column-15 line and the checkpoint line right after it (the checkpoint is renamed into place atomically)
until awk 'f && /checkpoint written/ {ok=1; exit} /^Q1 column 15\/30/ {f=1} END {exit !ok}' $LOG; do
  kill -0 11454 2>/dev/null || { echo "run ended before column 15 $(date -u)" > $Q/grab.status; exit 1; }
  sleep 20
done
cp $B/s1A_r/s1A.ckpt $Q/s1A_col15.ckpt.part && mv $Q/s1A_col15.ckpt.part $Q/s1A_col15.ckpt
cp $B/s1A_r/s1A.cfg $Q/s1A.cfg
col=$(python3 -c "import struct; f=open('$Q/s1A_col15.ckpt','rb'); f.read(6); print(struct.unpack('<ii', f.read(8))[1])")
nice -n 10 python3 $SOL/ckptline.py $Q/s1A.cfg $Q/s1A_col15.ckpt $Q/line15.npz > $Q/line15.txt 2>&1
md5sum $Q/s1A_col15.ckpt $Q/line15.npz > $Q/MD5
chmod a-w $Q/s1A_col15.ckpt $Q/line15.npz $Q/s1A.cfg
echo "copied $(date -u); checkpoint column $col" > $Q/grab.status
