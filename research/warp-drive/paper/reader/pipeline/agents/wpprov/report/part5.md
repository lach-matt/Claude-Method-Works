## 5. End-to-end run on pilot data

Two stores were read: the tB2b pilot (`S/wpprov/pilot/tB2b`: element (2,1), chunk c00100 with cells 200 and 201 at
x ∈ [−1, −3/4], every sidecar at the accepted md5s, on tB2's background) and the p1A copy (`S/wpprov/p1Acopy`: p1A's
config, L00 and the complete chunks c00000–c00028, which cover element (1,1) wholly and part of (1,2), plus p1A's
gphi record for element (1,1); no sidecar, because p1A has written none). Neither is the production store complete,
so every consumer runs in hybrid mode: the provider serves what the store holds, the stub (FLOAT) fills the rest, and
the output is labelled FLOAT. Pure mode (no stub) is shown to refuse.

### 5.1 The stubs reproduce the adopted figures, bit for bit (computed)

With the switch unset each consumer runs its own stub, as before the connection:

| consumer | run | adopted figure | reproduced |
|---|---|---|---|
| E | `e_run.py 1A 1` (965de621) | R-WPE: "fix 1A depth 1: 3233 cells, max lam 0.9970788149732, 0 fail" | the same line (6.8 and 7.6 CPU-s, before and after the edit to e_run) |
| F | `wpfrun.py 1 A` (708dc04b) | WPF's W 11.928497971430534 | the same W; all 41 arrays of the cells file bit-identical to WPF's (194 CPU-s) |
| G | `wpp_e2e.py … 50` (2255cebf) | `S/wpp/out/e2e_s1_-2.0_K50_SF.json`: SF_o 14.560788566205085, SF_i 14.952204528161676, nref [3862, 1124], 15,279 cells; the reference SF_o 14.563200166245483, SF_i 14.951792891413541, nref [1813, 617], 7,013 cells | every figure and every statistic identical (640 CPU-s, 296 MB) |
| H | `h.py run` (f9c4165b) on 1DA_form_cr1.json and on `h_conv.py`'s copy of it with nothing set | rule row θ = 0.6875, pins (−20.47, −20.62) | both outputs byte-identical (md5 20fbec1c…), the same rows, pins and hypotheses (`logs/hdemo.log`) |

### 5.2 Values pass through unchanged (computed)

Each consumer run in store mode keeps a trace (`WPPROV_TRACE=N`): for N served (cell, piece) pairs it records the
value the consumer received and the value a fresh `storeprov.py query` returns for the same box, and
`passthrough_all_same` is true only if every pair is equal as binary64. It was true in every run that served anything:
E on tB2b (60 values) and on the md5, interior and noside stores (60, 48 and 60), G on the p1A copy (60), and F on
the p1A copy, where `cons/wpf/fpass.py` held the 120 Λ₁, Λ₂ inputs of 60 traced chart cells against a fresh read
(120 of 120 equal). In the runs that
served nothing (tamper, hole) there is nothing to trace.

### 5.3 Refusals (computed)

E in hybrid mode on five test stores, each a copy of the tB2b pilot with one fault put in (about 11–12 CPU-s each,
VmHWM about 150 MB). The refusal counts are per (cell, piece, quantity) ask; `gap` 2,142,816 and `missing-leaf`
≈ 475,000 in every run are the asks outside the pilot's element and in its unwritten chunks.

| store | fault | refused as | served (cell, piece) pairs | max λ, fails |
|---|---|---|---|---|
| tB2b | none | — | 150 | 4.9546557268770, 5 |
| tamper | one bit of c00100.npz flipped | `checksum` 1,176 | 0 | 1.0065278404690, 2 |
| md5 | the config registers the cpl role under an unaccepted md5 | `md5` 792 | 48 (ℱ only) | 1.0065278404690, 2 |
| interior | cell 200's cpf2 record flagged interior (as cpfmod2 flags a refined parent) and the level-1 plan removed, so cell 200 looks like a leaf | `interior` 256 | 102 (couplings only) | 5.0590898104693, 5 |
| noside | the cpl sidecar removed | `missing-leaf` (no extra kind) | 48 (ℱ only) | 1.0065278404690, 2 |
| hole | a level-1 plan over cell 200 with 7 of its 8 children, the eighth inside D^κ | `gap` +294 (2,143,110) | 0 | 1.0065278404690, 2 |

E in pure mode on tB2b refuses at its first cell: `REFUSED gap: part of the box (ξ −9.104979868664035, v 0.5 …
0.5057079528623816) lies in no element of the store` (0.9 CPU-s, exit 3). The selftest (§6) adds the wrong-md5 sidecar
meta, a tampered `.sha256`, a tampered level plan, a broken binding and every tiling fault, each with its negative
control.

**A finding, not a fault: the hybrid's stub is read on the store's partition.** With nothing served (tamper, hole) E's
hybrid gives λ = 1.0065278404690 with 2 fails, where the native stub gives 0.9970788149732 with none. The hybrid reads
the stub on the store's 16 x intervals (the minimum and maximum of the stub's piecewise-linear interpolant on each
interval, then two binary64 steps outward), where the native stub evaluates at its own 15 x nodes. So the hybrid's
baseline is the stub enclosed on the store's pieces, which is the honest comparison for a store value but is not the
adopted figure. The adopted figure is reproduced by leaving the switch unset (§5.1).

### 5.4 The p1A copy: what level-0 letters do to F, G and H (computed)

**G** (`wpp_e2e.py … 50`, `WPPROV_STORE=p1Acopy`, hybrid, `WPP_RW=0`; 498 CPU-s, 369 MB; `logs/g_store_p1A.log`).
The store served Λ₁, Λ₂, Λ₃ and Λ^R_0 … Λ^R_3 at 17,777 (cell, piece) pairs each, 10.4 % of the 170,416 asked; every
other ask fell back to the stub (Λ₄ and Λ^R_4, which the jets pass does not store; ℋ₀ … ℋ₃, whose cpl sidecars p1A
has not written; and the unwritten chunks), with 2,090,969 `missing-leaf` refusals and no `gap` (p1A's level-0 plan
covers D^κ). G's S_F with the store: outer 10^15.69463915381859, inner 10^15.335546470780345, against the stub's
10^14.560788566205085 and 10^14.952204528161676: **+1.134 and +0.383 decades** (FLOAT: the rest is the stub). Store
over stub at the served pairs, log₁₀, median (90th percentile, maximum): Λ₁ 1.48 (2.23, 2.73), Λ₂ 1.01 (3.87, 4.45),
Λ₃ 1.39 (5.69, 6.44), Λ^R_0 0.35 (0.68, 1.99), Λ^R_1 1.28 (1.88, 2.39), Λ^R_2 0.75 (3.56, 4.14), Λ^R_3 1.11 (5.40,
6.15). All 60 traced values passed through unchanged. Two cautions: the hybrid reads the stub on the store's x pieces,
which by itself moved E's λ by 0.95 % (§5.3); for G it was measured by a run on a store that serves nothing (the
tamper copy of the pilot: no letter served, 776 CPU-s, 332 MB), which gives 10^14.567378110284375 and
10^14.960583311485966, +0.0066 and +0.0084 decades over the stub, so the store's own contribution is +1.127 (outer)
and +0.375 (inner); and the reference grid's S_F (14.563200166245483, 14.951792891413541) does not use the provider, so
`diff_dec` in the output compares WPP-with-store against the stub reference.

**F** (`wpfrun.py 1 A`, `WPPROV_STORE=p1Acopy`, hybrid, through `drun.sh`: the store's digest d37aefc5… before and
after, 32 files, none incomplete; 204 CPU-s, 437 MB). The store served ϖ′ (from Λ₁, Λ₂) at 4,426 of 25,128 chart cells
and refused the aleph letters everywhere (no ax sidecar: `missing-leaf` 45,806; 24 chart cells outside D̄, `empty`).
W (the adopted entry, `entry_txtPi1L2`) is **12.321921895471224 against 11.928497971430534, +0.393 decades** (FLOAT).
31 of the 41 cell arrays moved, at all 848 cells; the entry by a median of +0.39 decades and up to +1.05. With nothing
served (the tB2b run, which meets none of F's cells) W is bit-identical to the stub's, so F's hybrid has no partition
effect: the whole move is the store's ϖ′. F reads ϖ′ at both ends, the upper end in the C₁ integrand and b_Π and the
lower end in b_o (`_bo_lo`, for Σ^Π membership). The adapter hands `varpip` the store's Λ₁, Λ₂ as [0, U], so ϖ′'s lower
end is 0 where the store serves; this is sound but is a direction the jets pass does not produce (§1.2). A second run
with Λ₁, Λ₂ taken as the constants U themselves (`WPPROV_VARPI_POINT=1`, a measurement switch, default off; 203 CPU-s)
gives the same W to the last bit and differs only in C_r^P, C_r^L, C_r^{L2} at 256 cells (down by at most 0.14
decades). So the 0.393 is from ϖ′'s upper end, that is, from the width of level-0 Λ₁, Λ₂ (§7.2).

**H** (`cons/wph/hdemo.sh`, 1.2 CPU-s for all of it). `h_conv.py --store p1Acopy --dW 0.3934 --dSF 1.1339` read the
store at digest d37aefc5… (taken before and after the read, unchanged). K₃ was refused for all seven rows
(`missing-leaf: chunk L00/c00029 not written`: D^κ meets element (1,2)'s unwritten chunks), so each row keeps its
case K₃ (FLOAT). 𝒢^ρ was served for element (1,1), 10.555642475458704 (PROVED about p1A's background), and refused
for the other three (no record). 𝒞_f was refused for all four (no CF record). W and S_F were moved by F's and G's
store runs (FLOAT, rounded up two binary64 steps). h.py then gives rule row θ = 0.6875 again, **ϱ_t 10^(−21.33) and
f 10^(−21.48)** against the stub's 10^(−20.47) and 10^(−20.62), ε^♯ 1.88·10⁻¹⁷ against 1.36·10⁻¹⁶, η₀^♯ unchanged
(2.126·10⁻¹⁸: R₀, r_M0 are not store inputs), all seven hypotheses at the targets hold at the picked row, and rows
θ = 0.875 and 1.0 become inadmissible. The element target is ρ_11 = 2.21556926721·10⁻²³ = round_down(10^(−21.33)/(2 ×
10.555642475458704)) to 12 digits, as WPH forms it. Everything is FLOAT: this shows the chain working, not a figure
for the paper.

### 5.5 One H run, one target set (computed)

`hbind.py selftest`: **23 checks, 0 failed** (1.0 CPU-s), each a refusal or a failure with its control: a
certificate naming another set, another 𝔰₁, a missing value, a target raised after binding, an H output not reproduced
from its case file, a store-read case bound without its store, a consumer run whose store moved, binding after the
store moved, a consumer that formed its constant with another 𝔰₁, h_conv's read of a store that moves during the read (no case file written), and a file without or with
a wrong `.sha256` (named incomplete, digest unchanged); the controls hold at the targets, bind to the digest h_conv
read, and still hold against their own set after the store moves, with the note.

On the p1A copy (`logs/hdemo.log`):

| set | store digest | 𝔰₁ (exact) | ϱ_t | f_t | η₀^♯ | ε^♯ |
|---|---|---|---|---|---|---|
| stub c6ac3d88… | none | 8586222425339459/2^66 | 3.405651·10⁻²¹ | 2.412681·10⁻²¹ | 2.12617012606779915559313·10⁻¹⁸ | 1.3613954854780234136269·10⁻¹⁶ |
| p1A 5e3cd323… | d37aefc5… | the same | 4.707516·10⁻²² | 3.334967·10⁻²² | the same | 1.8818109096275802408112·10⁻¹⁷ |

The p1A set was bound with F's digests (measured by `drun.sh` before and after F's run, equal) and G's (reconstructed:
G ran before `drun.sh` existed, and every file of the copy has mtime and ctime at or before 19:40:53 UTC, before G
started, so F's digest at 20:38 is the state G read; the record says so). A certificate at each set's own targets
holds against that set (exit 0). Each set's certificate checked against the other set is refused, `mixed runs`
(exit 3). The stub set's values re-held against the p1A set (the certificate re-issued under the p1A set's id) fail:
ϱ, f and δ_w are over (exit 1). That is R-T-87's point 3 measured: a later run's targets can be lower, so a certificate
that passed one set has to be held again against the next.
