## 8. Where the addq goes on the long run

**After both input addqs, before WP-L4's install.** `ax` reads, for every complete chunk, the `cpl` and the `cpf`
sidecars of that chunk and refuses at import, before addq rewrites config.json, unless both are registered with an
accepted md5 and every complete chunk carries both, bound. So it can only run after the coupling addq (step 3 of
R-WP-L4's order) and after WP-CPF's ℱ addq. It writes only `cNNNNN.ax.npz` and config.json's `extras.ax`, which the L4
and CF job kinds do not touch, and its name is not `l4`, so the reasons R-WP-L4 gives for running the coupling addq in the
window between DONE.json and the install apply to it word for word: no worker runs, no retol is pending, and nothing else
rewrites config.json. It costs a few CPU-seconds for the whole level 0 (§6), so it does not lengthen that window in any
way that matters.

Two conditions are particular to it:
- **WP-CPF's addq must run with `WPCPF_MMAX=2`** (the default). ℱ′_1 and ℱ′_2 enter four of the six 𝒜^Ξ_(ij′) WPF reads;
  with `WPCPF_MMAX=0` `ax` refuses ("cpf_mmax < 2").
- **Run it only once the cpf module is final.** `_accepted()` names cpfmod 58dc59e4. If R-WP-CPF's review changes
  cpfmod, its new md5 must be added there (one line), which changes axmod's md5, and wpd.py's addq refuses to write `ax`
  with a module of another md5 once `ax` is registered. The same holds for a change of cplmod.

The command lines, continuing R-WP-L4's (same variables S, P, RUN, D, CPLMD5; each under the brief's job conventions):

```
# 3. the coupling addq, as R-WP-L4 step 3 (cplmod 2d86d7dd), then cplcheck and verify
# 3b. WP-CPF's addq (WP-CPF §7), m <= 2, FINE = MMAX (the defaults)
DF=<copy of the confirmed cpfmod directory>; CPFMD5=<its cpfmod.py md5>      # 58dc59e4... unless R-WP-CPF changes it
test "$(md5sum < $DF/cpfmod.py | cut -d' ' -f1)" = "$CPFMD5" || exit 1
WPCPF_RUN=$RUN WPCPF_NAME=cpf WPCPF_MMAX=2 timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN cpf $DF/cpfmod.py F
#    repeat until it prints "extra cpf: 0 chunks written"
python3 $DF/cpfcheck.py $RUN cpf $CPFMD5 2 2
# 3c. this module (WP-AX), after both
DA=<copy of S/wpax/code: axmod.py and axmem.py, with axcheck.py>; AXMD5=995444fe66510aab0f526104f014d42d   # §5
test "$(md5sum < $DA/axmod.py | cut -d' ' -f1)" = "$AXMD5" || exit 1
WPAX_RUN=$RUN WPAX_NAME=ax WPAX_CPL=cpl WPAX_CPF=cpf timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN ax $DA/axmod.py A
#    one pass suffices (a few CPU-s in all, §6); run it again until it prints "extra ax: 0 chunks written"
python3 $DA/axcheck.py $RUN ax $AXMD5 cpl cpf                 # "0 problems"
python3 $P/wpd.py verify $RUN                                  # "verify: 0 problems"
# 4. (optional finish) and 5. WP-L4's install, as R-WP-L4 has them
```

Running it after step 7 instead is also correct: the resumed workers run only L4 and CF jobs, which add no store chunk,
so the chunks `ax` binds to do not change. But it would then wait 39–61 h for nothing, and step 7's finish would pack the
store without it. Never run it at the same time as another addq, enable or retol.

If the store is later refined beyond K₃ (§4.3), the three addqs run again in the same order, `cpl`, `cpf`, `ax`, after
the new chunks are complete and the workers have stopped. Each writes only the chunks it lacks, and `ax` intersects each
new child with its parent's `ax`, bound to the parent's sidecar (P-AX7).
