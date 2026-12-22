## 5. The run procedure the coordinator should use

This replaces the report's §7. It runs inside WP-PROV2's plan (`S/wpprov2/draft_plan.md`): F1-a comes after its step
2c and before step 5, F1-b replaces step 5's command, F1-c comes after step 5, and F1-d is steps 6–9 with the bindings
below. Names: RUN = S/wpdp/runs/p1A; P = the provider copy step 5 uses (S/wpprov2/prov_p1A2); O = $P/out/pass_k
(absolute); C = a frozen copy of `S/rwpf1/code_fix/` (its md5s in §4; check them before starting). Every heavy step goes
through `$P/drun.sh`, so each one has the store's digest before and after it, its exit status and its output's sha256,
and each refuses to overwrite. One job at a time, `free -m` above 4,000 MB, timeouts under 100 minutes. Nothing is
written under RUN; drun's `moved: false` checks that for every step.

**Preconditions** (WP-PROV2 steps 1, 1a, 2, 2b, 2c):
1. DONE.json says `complete: true`, refine.log's last line says `hot: 0`, the four installs and the gphi records of all
   four elements are in place.
2. `rundigest.py $RUN --out $O/digest.json` gives D_k; its `incomplete` list is empty.
3. `s1file.py make-h $O/s1.json --case 1 A --store-digest D_k -- 0.2 <K₃> 0.0003 0.001875 0.00022499683598199398 6`,
   with its .sha256; K₃ from `storeprov.py k3`.
4. The dumps at 𝔰₁^Ξ exist (step 2c).
5. P's code is the version WP-PROV2's report names. Today (05:12Z) `S/wpprov2/prov_p1A2/code.md5` is still the frozen
   provider's list (its own md5 1eed1752) and fails on the 15 files WP-PROV2 patched, among them `cons/wpf/wpfrun.py`
   (903f8356) and `drun.sh` (8343db35); the coordinator needs WP-PROV2's own record of those md5s.
6. Record the md5 of `$P/cons/wpf/pb/ce0_cache.json` (a cache PORT-B writes when it meets new (𝔶₀, 𝔶₁)).

**F1-a. The scan** (once per pass, before any constant; about 310 CPU-s, 440 MB):

    cd $C
    $P/drun.sh $RUN pass_k/F1a $O/F1a/wscan_scan_k.jsonl pass_k_F1a.log 5400 env WPF1_PROV=$P WPPROV_PATH=$P/prov \
      WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A WPPROV_S1=$O/s1.json WPPROV_ACCT=$O/F1a/acct.json \
      WSCAN_OUT=$O/F1a WSCAN_SAVE=none python3 $C/wscan.py scan_k
    python3 $C/sufix.py choose $O/F1a/wscan_scan_k.jsonl $O/F1a/su_choice.json pass_k

- `choose` refuses unless the 19 constants are exactly 2⁻⁶ … 2¹², all lines agree on store digest, s1 and code md5s,
  the store digest has no incomplete file, and every ℵ letter was read from the store (status PROVED, i.e.
  WPPROV_PURE=1). It prints SHA_u and exits 0.
- Check by hand: drun rc 0, `moved: false`, before = D_k; every line's `store_digest.digest` = D_k and `s1_used` names
  $O/s1.json with its sha256; acct.json has `fell_back` empty and no refusals. Record SHA_u.
- Writes: $O/F1a/ (jsonl, log, acct.json, su_choice.json and .sha256), $O/F1a.{before,after,digests}.json,
  $P/logs/pass_k_F1a.log.

**F1-b. F with the frozen choice** (replaces step 5's command; about 215 CPU-s):

    cd $P/cons/wpf
    $P/drun.sh $RUN pass_k/F $O/F/wpfrun_s1_A.json pass_k_F.log 5400 env WPF_OUT=$O/F WPPROV_STORE=$RUN \
      WPPROV_CASE=1A WPPROV_PURE=1 WPPROV_ACCT=$O/F/acct.json WPPROV_S1=$O/s1.json \
      python3 $C/sufix_run.py $O/F1a/su_choice.json SHA_u $P/cons/wpf/wpfrun.py 1 A

- Checks: drun rc 0, `moved: false`, before = D_k; the output's `su2` is the choice and its `sufix.choice_sha256` is
  SHA_u (sufix_run refuses otherwise, rc 6); log10 W[entry_txtPi1L2] equals the F1-a line for that s_u bit for bit;
  acct.json `fell_back` empty.
- Writes: $O/F/ (wpfrun_s1_A.json, .log, _cells.npz, acct.json), $O/F.{before,after,digests}.json,
  $P/logs/pass_k_F.log. drun's output_sha256 now covers the choice.

**F1-c. The C_∞ cells and s_ρ** (about 200 CPU-s for the cells with 16 refinement levels, under 2 CPU-s for cinf):

    cd $C
    $P/drun.sh $RUN pass_k/F1c $O/F1c/wscan_cells_k_choice_cells.npz pass_k_F1c.log 5400 env WPF1_PROV=$P \
      WPPROV_PATH=$P/prov WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_CASE=1A WPPROV_S1=$O/s1.json \
      WPPROV_ACCT=$O/F1c/acct.json WSCAN_OUT=$O/F1c WSCAN_CANDS=choice WSCAN_CHOICE=$O/F1a/su_choice.json \
      WSCAN_CHOICE_SHA=SHA_u WSCAN_SAVE=choice WSCAN_CREF=16 python3 $C/wscan.py cells_k
    $P/job.sh pass_k_ksharp.log 3000 env WPF1_PROV=$P python3 $C/ksharp.py \
      $O/F1c/wscan_cells_k_choice_cells.npz $O/F1c/ksharp_k.npz
    $P/job.sh pass_k_cinf.log 600 python3 $C/cinf.py store $O/F1c/wscan_cells_k_choice_cells.npz $O/F1c/cinf_k \
      --s1-file $O/s1.json --dump <the dump at 𝔰₁^Ξ> --ksharp $O/F1c/ksharp_k.npz
    $P/job.sh pass_k_cinf_selftest.log 300 python3 $C/cinf.py --selftest

- Checks: drun rc 0, `moved: false`; cells_k's W equals F's bit for bit; ksharp exits 0 (K_rec^r agrees with the cells,
  𝔨_♯K_rec ≥ K_rec^r, all finite); cinf exits 0, its label names the ksharp file as the source of 𝔨_♯K_rec (not the
  fallback), and it has checked the s1 file's sha256, value and store digest against the cells' meta; s_ρ finite; the
  selftest passes. Record the md5s of cinf_k.npz and cinf_k.json.
- Writes: $O/F1c/ (cells npz, jsonl, log, acct.json, ksharp_k.npz, cinf_k.npz, cinf_k.json),
  $O/F1c.{before,after,digests}.json, $P/logs/pass_k_{F1c,ksharp,cinf,cinf_selftest}.log.

**F1-d. The consumers.**
- H takes W from F's digests (`--F $O/F.digests.json`, step 7) and s_ρ from $O/F1c/cinf_k.json. s_η0 stays the case
  file's (no producer).
- G reads $O/F1c/cinf_k.npz (C1rho_mu, k2z; and C_((∞,ϱ),ν) if it uses it) and su_choice.json by SHA_u.
- G's and H's outputs record SHA_u and the md5 of cinf_k.npz beside D_k.
- W-L2 (step 5b) runs at its own s_u (PORT-B's scan inside wdrun2); sufix_run cannot hook it. Its W is a check: report
  it with its s_u, and never combine it with constants at the chosen s_u.
- If the digest moves between F1-a and step 9, the pass is repeated from step 1.

**Undo** (everything the pass wrote, and nothing else): `rm -r $O/F1a $O/F $O/F1c`, `rm $O/F1a.*.json $O/F.*.json
$O/F1c.*.json`, `rm $P/logs/pass_k_F1a.log $P/logs/pass_k_F.log $P/logs/pass_k_F1c.log $P/logs/pass_k_ksharp.log
$P/logs/pass_k_cinf.log $P/logs/pass_k_cinf_selftest.log`; if the md5 of `$P/cons/wpf/pb/ce0_cache.json` changed,
say so (it only gained keys; it is not in code.md5).
