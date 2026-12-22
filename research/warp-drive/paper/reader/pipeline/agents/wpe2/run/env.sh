# WP-E2 run procedure: common settings (source this; nothing here starts a job)
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
CODE=$S/wpe2/code
COVER=$S/wpek/r/cov_1A_cand_1A_VL4~kc_x1.npz          # V0x's cover (V0's rates; R2 is run at 1.01 s)
COVER_MD5=a98a02cdd7a24099671cb8d48ab4242e
RUN=${RUN:-$S/wpe2/run/E1A}                           # the run directory (created by 00_init.sh)
NX=${NX:-16}                                          # x pieces per cell at level 0
SM=${SM:-1.05}                                        # the uniform rate margin s (R2 at V0x * s = V0 * 1.01 s)
NPARTS=${NPARTS:-1}                                   # parallel parts per tier (one job per part)
JOB_TIMEOUT=${JOB_TIMEOUT:-5700}                      # per job, seconds (< 100 min); a killed job loses only its open chunk
export JOB_TIMEOUT
J="$CODE/job.sh python3 $CODE/e2.py"                  # job.sh: autogroup 10, oom_score_adj 800, nice 19, 1 thread, free > 4000 MB
