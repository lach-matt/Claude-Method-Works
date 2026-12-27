#!/usr/bin/env python3
"""fill119.py -- the 3,504 rows of elements 119 and 120 in the spectra index, filled.

COORDINATES-2.13 admitted elements 119 and 120 on Janet's authority (register 1656): 1,744 and 1,760 rows,
each with grade `computed`, source `the channel equation` -- and with a bare 0 for the shift delta and for the
bound B, on every row. The equation had never been run for them. The author ruled on 2026-12-27 that the
numbers go in (item 775 of the warp-drive record, answering O118).

What this does
  * runs the index's own equation (`populate.channel_delta`, registers 1205 and 1188-1190) and its own bound
    (`populate.pauli_bound`) for the 3,504 rows, on the aufbau configurations the whole computed column was
    built on, and rounds as that column is rounded: str(round(delta, 5));
  * writes them to tables/spectra-119-120/ROWS.csv, in the index's ten columns and in its order. Every other
    field is the index's own text, unchanged;
  * `--full OUT` writes the whole index with those rows in place, every other byte as in the mirror.

What it does not do. The mirrored file, drive/The Method Materials/COORDINATES-2_13.csv, is a byte-exact copy
of the one on Drive and is not touched: its md5 is in drive/MANIFEST.tsv. `populate.Spectra` lays ROWS.csv over
it when it reads the index, so every instrument that reads the index through populate has the filled rows.

How far to trust them. The equation is VALIDATED to Z = 103 and to charge 10, and EXTRAPOLATED beyond (registers
1191-1194). All 3,504 rows are extrapolated, and no nuclide of either element has been made.

  python3 tools/fill119.py              write ROWS.csv
  python3 tools/fill119.py --verify     the file on disk against the equation (exit 1 on drift)
  python3 tools/fill119.py --selftest   the checks, each with a control that must fail
  python3 tools/fill119.py --full OUT   the whole index, filled, for Drive
"""

import csv
import hashlib
import io
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import populate  # noqa: E402

OUT = os.path.join(ROOT, "tables", "spectra-119-120", "ROWS.csv")
EARLIER = os.path.join(ROOT, "research", "warp-drive", "docket68", "OPEN-NUMERICS-O118-761.tsv")
MIRROR_MD5 = "906d08be19630b6f824ec0164de11773"      # drive/MANIFEST.tsv
FIELDS = ["Z", "charge", "l", "mult", "delta", "grade", "source", "B", "witness", "bound"]
TABLE = "aufbau"                                     # the table the computed column was built on


def mirror():
    """(the file's bytes, its rows). The bytes are kept so that --full changes nothing it doesn't name."""
    with open(populate.DEFAULT_SPECTRA, "rb") as fh:
        raw = fh.read()
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    return raw, rows


def value(Z, charge, l):
    """(delta as the column prints it, B) of one channel, from the index's own equation and bound."""
    core = Z - charge
    config = populate.aufbau_config(core) if core >= 1 else []
    delta = populate.channel_delta(Z, charge, l, TABLE)
    return str(round(delta, 5)), str(populate.pauli_bound(Z, charge, l, config=config))


def filled(rows):
    out = []
    for r in rows:
        if int(r["Z"]) > 118:
            d, b = value(int(r["Z"]), int(r["charge"]), int(r["l"]))
            out.append(dict(r, delta=d, B=b))
    return out


def text(rows, header=True):
    buf = io.StringIO(newline="")
    w = csv.DictWriter(buf, FIELDS, lineterminator="\n")
    if header:
        w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def full(raw, rows):
    """The whole index with the 3,504 rows in place; every other line is the mirror's own bytes."""
    lines = raw.split(b"\n")
    end = b"\r" if lines[0].endswith(b"\r") else b""
    new = [ln + end for ln in text(filled(rows), header=False).encode("utf-8").split(b"\n")[:-1]]
    at = [i for i, ln in enumerate(lines) if ln.startswith((b"119,", b"120,"))]
    if len(at) != len(new) or at != list(range(at[0], at[0] + len(at))):
        raise SystemExit("the rows of 119 and 120 aren't one block of %d lines" % len(new))
    return b"\n".join(lines[:at[0]] + new + lines[at[-1] + 1:])


def selftest():
    bad = []

    def check(what, got, want):
        ok = got == want
        print("  %s  %s%s" % ("ok  " if ok else "FAIL", what, "" if ok else "   got %r, want %r" % (got, want)))
        if not ok:
            bad.append(what)

    raw, rows = mirror()
    check("the mirror is Drive's file, untouched", hashlib.md5(raw).hexdigest(), MIRROR_MD5)
    below = [r for r in rows if r["grade"] == "computed" and int(r["Z"]) <= 118]
    vals = {}
    for r in below:
        k = (int(r["Z"]), int(r["charge"]), int(r["l"]))
        if k not in vals:
            vals[k] = value(*k)
    check("computed rows up to Z = 118", len(below), 100041)
    off = [r for r in below
           if abs(float(vals[(int(r["Z"]), int(r["charge"]), int(r["l"]))][0]) - float(r["delta"])) > 1.01e-5]
    check("the equation gives back delta on every one, to one in the last place", len(off), 0)
    same = sum(vals[(int(r["Z"]), int(r["charge"]), int(r["l"]))][0] == r["delta"] for r in below)
    print("        (the very digits on %d of %d)" % (same, len(below)))
    check("and B on every one", sum(vals[(int(r["Z"]), int(r["charge"]), int(r["l"]))][1] != r["B"]
                                    for r in below), 0)
    blank = [r for r in rows if int(r["Z"]) > 118]
    check("rows of 119 and 120 in the mirror", [sum(r["Z"] == z for r in blank) for z in ("119", "120")], [1744, 1760])
    check("every one a bare 0 there", {(r["delta"], r["B"], r["grade"], r["source"]) for r in blank},
          {("0.0", "0", "computed", "the channel equation")})
    new = filled(rows)
    zero = [r for r in new if float(r["delta"]) == 0]
    check("filled: with a shift, and a true 0", [len(new) - len(zero), len(zero)], [1744, 1760])
    check("a true 0 is g or beyond, or a one-electron ion",
          [sum(int(r["l"]) >= 4 for r in zero), sum(int(r["l"]) < 4 and r["Z"] == r["charge"] for r in zero)], [1752, 8])
    first = [r["delta"] for r in new[:4]]
    check("119's first four channels", first, ["6.03693", "5.6763", "4.82728", "3.65947"])
    with open(EARLIER, encoding="utf-8", newline="") as fh:
        earlier = [(r["Z"], r["charge"], r["l"], r["mult"], float(r["delta_aufbau"]), r["B_aufbau"])
                   for r in csv.DictReader(fh, delimiter="\t")]
    check("the record's earlier run (O118, checked by a second reader) agrees on every row",
          [len(earlier), sum(not (tuple(a[:4]) == (b["Z"], b["charge"], b["l"], b["mult"])
                                  and abs(a[4] - float(b["delta"])) < 5.6e-5 and a[5] == b["B"])
                             for a, b in zip(earlier, new))], [3504, 0])
    check("only delta and B differ", all(a[f] == b[f] for a, b in zip(blank, new)
                                         for f in FIELDS if f not in ("delta", "B")), True)
    whole = full(raw, rows)
    a, b = raw.split(b"\n"), whole.split(b"\n")
    diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
    check("--full: same number of lines, and only rows of 119 and 120 differ",
          [len(a) == len(b), all(a[i].startswith((b"119,", b"120,")) for i in diff)], [True, True])
    check("--full: the rows that differ are the ones with a shift or a bound",
          len(diff), sum(float(r["delta"]) != 0 or r["B"] != "0" for r in new))
    # controls, each of which must fail
    keep = populate.A_COEFF
    populate.A_COEFF = keep * 1.001
    broke = sum(abs(float(value(int(r["Z"]), int(r["charge"]), int(r["l"]))[0]) - float(r["delta"])) > 1.01e-5
                for r in below[::50])
    populate.A_COEFF = keep
    check("control: a coefficient off by 1 in 1,000 is caught", broke > 100, True)
    check("control: the blank rows don't pass for filled ones",
          sum(x["delta"] != y["delta"] for x, y in zip(blank, new)), 1744)
    # what every reader sees
    sp = populate.Spectra(populate.DEFAULT_SPECTRA)
    check("populate.Spectra reads the filled rows",
          [r["delta"] for r in sp.channels(119, 1)][:4], first)
    check("and still holds 104,832 rows", len(sp.rows), 104832)
    print("SELFTEST %s" % ("FAILED: %d" % len(bad) if bad else "OK"))
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ["--selftest"]:
        return selftest()
    raw, rows = mirror()
    if argv[:1] == ["--full"] and len(argv) == 2:
        data = full(raw, rows)
        with open(argv[1], "wb") as fh:
            fh.write(data)
        print("%s: %d bytes, md5 %s" % (argv[1], len(data), hashlib.md5(data).hexdigest()))
        return 0
    want = text(filled(rows))
    if argv[:1] == ["--verify"]:
        with open(OUT, encoding="utf-8", newline="") as fh:
            ok = fh.read() == want
        print("ROWS.csv %s" % ("is what the equation gives" if ok else "has drifted"))
        return 0 if ok else 1
    if argv:
        print(__doc__)
        return 2
    with open(OUT, "w", encoding="utf-8", newline="") as fh:
        fh.write(want)
    print("%s: %d rows" % (os.path.relpath(OUT, ROOT), want.count("\n") - 1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
