set -e
cd /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 1 2 8 --ckpt tests/t_12.json
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 2 1 62 --ckpt tests/t_21.json
python3 fix/gf/gphi_gf.py batches /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A 2 2 4 --ckpt tests/t_22.json
