# Handoff for G0s (written by the G0s evaluator mid-run, 16:15)

SP = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Everything is in SP/g0s.

## Built and checked
- `patchS.py` builds `levelS_tail.py` from `SP/g0r/levelR_tail.py`. `levelS.py` = g0l head + g0p mid + `levelS_tail.py`.
- Switches: `G0S_N17` (round 17), the prices `G0S_C1K`, `G0S_KS`, `G0S_C1E`, `G0S_K3S`, `G0S_S1M` and `G0S_K1W` (L4), and
  `G0S_DG=t1,t2,x` (the full diagnostic). Every run sets `G0R_K16=1` with G0r's refined OMG grid.
- Checks (computed): off reproduces G0r's level 6 to 0.001 (−29.272 / −27.260 / −37.874 / −33.692); level 4 reproduces
  G0r's round 16 to 0.001 (−21.652 / −20.597 / −28.486 / −25.662).
- Confirmed text b19817d3 (md5 abb90f19): only three wording changes in the chapter text, constants unchanged.

## Results so far (computed)
- **Level 6:** −28.463 / −26.453 / −37.143 / −32.942, gains +0.808 / +0.807 / +0.732 / +0.749. The optimum's parameters
  are G0r's; the gain equals the fall of 𝔰_\*'s θ-weighted supremum. 𝔐_n^(2) leads it by 0.39–0.45 over C₁.
- **Prices at L6:** C₁^k ÷ 2 +0.289–0.292; 𝔨_♯ ÷ 2 +0.295–0.300. 𝔰₁^v × 2 via k₃ ÷ 2: −0.034 / +0.112 / 0 / +0.109;
  × 2 after the caps: +0.168 / +0.168 / +0.032 / +0.116 (both upper figures, x clamped at 𝔵^z = 1/4; 87:6357 needs
  𝔵 ≤ 1/4).
- **Price at L4:** kind 1 taking ω: +0.255 / +0.221 / +0.120 / +0.131.
- **Item 5:** `item5.py`; f is the stricter everywhere (L4 by 0.05–0.44, L6 by 3.2–7.1).

## Pending when written
- Queue C (`schedC.out`): c1e and k3sb. k3sb was redefined as lever C (K3S = 0.6257) with 𝔰_♭ raised.
- Queue D (`schedD.out`, chained after C): k3c (lever C on the main grid) and c1kc1e. The `skip_c1kc1e` flag made queue C
  skip the joint price; queue D removes the flag first.
- The report: assemble `G0s_head.md` + `G0s_body.md` + `G0s_prices.md` (fill @S1@, @C1E@, @C1KC1E@, @S1TEXT@) +
  `G0s_item5.md` (renumber to G0s.4) + `G0s_tail.md` (renumber to G0s.5, G0s.6). Write to SP/reader/reports/G0s.md, with a
  copy in SP/g0s/.
- Printers: `sumS.py`, `prS.py TAG N`, `dgS.py`, `ruleS.py TAG [N]`, `item5.py`.
