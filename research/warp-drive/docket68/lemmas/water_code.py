#!/usr/bin/env python3
"""water_code.py -- item 706: a code that takes the water's bonds however they lie, crowded molecules included.

A skeptic found it: body_bits.py's code K2 refuses a water that takes three bonds, gives three, or has five neighbours
("more than two given or taken").  In simulated water some 6 in 100 have five bonds (READ, Chandra and Chowdhuri 2001,
Table 2).  A README has no tolerance (146), so its code has to take every arrangement that can turn up.  This one does.

  W1 (computed) The code, written and read back: K2 for the bonds that keep to two given and two taken, and after it the
     rest, each by its direction and the way round to its other end through what is written already.  It takes any set of
     bonds at all: crowded molecules, two bonds between one pair, networks in pieces, bonds thrown down at random.
  W2 (computed on a model network) What it costs: for bonds shared out as in the simulated water (1, 2, 3, 4 and 5 bonds
     for 1.2, 9.6, 33.2, 49.5 and 6.2 molecules in 100), set beside K2 on a network with as many bonds and none crowded.
  W3 (estimate) What it does to a body's count: a few parts in 100, well inside the count's own range.  The count is
     kept at 2.5e28.  A smarter code would spend less on it; the shortest is not known (body_bits.py, B6).
  W4 (computed) K2 alone refuses such a network, and says so.  Nothing false was ever written by it.

ASSUMED: the model network (ice with its bonds switched about, not simulated water).
python3 water_code.py [--selftest | --mutants]
"""
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import body_bits as bb  # noqa: E402

enc = bb.enc
SHARES = {1: 1.2, 2: 9.6, 3: 33.2, 4: 49.5, 5: 6.2}      # molecules in 100 by their bonds, 298 K (READ)
WATERS, BODY = 1.40e27, 2.5e28                           # BITS-702.md
MUT = set()


def split(edges):
    """the bonds K2 takes (two given, two taken, one bond a pair), in the order given, and the rest"""
    out, inn, pairs, keep, rest = {}, {}, set(), [], []
    for a, b in edges:
        p = (min(a, b), max(a, b))
        if out.get(a, 0) < 2 and inn.get(b, 0) < 2 and p not in pairs:
            out[a], inn[b] = out.get(a, 0) + 1, inn.get(b, 0) + 1
            pairs.add(p)
            keep.append((a, b))
        else:
            rest.append((a, b))
    return keep, rest


def _known(n, edges):
    nb = [[] for _ in range(n)]
    for a, b in sorted(edges):
        nb[a].append(b)
        nb[b].append(a)
    return nb


def _way(nb, a, b):
    """the way round, or None when the two are in separate pieces"""
    seen, q = {a: None}, [a]
    for v in q:
        for u in nb[v]:
            if u not in seen:
                seen[u] = v
                q.append(u)
    if b not in seen:
        return None
    p = [b]
    while p[-1] != a:
        p.append(seen[p[-1]])
    return p[::-1]


def write(labels, edges):
    n = len(labels)
    keep, rest = split(edges)
    if "drop" in MUT:                                                   # the mutant: the crowded bonds left out
        rest = []
    first, order, _ = bb.net_code(labels, keep)
    num = {v: k for k, v in enumerate(order)}
    nb = _known(n, [(num[a], num[b]) for a, b in keep])
    own = [[] for _ in range(n)]
    for a, b in rest:
        x, y = num[a], num[b]
        own[min(x, y)].append((max(x, y), int(x < y)))
    bits, wide = [enc.gamma(len(first)), first], n.bit_length()
    for v in range(n):
        for x, gives in sorted(own[v]):
            bits += ["1", str(gives)]
            p = _way(nb, v, x)
            if p is None:
                bits += [enc.gamma(1), format(x, "b").zfill(wide)]
            else:
                bits.append(enc.gamma(len(p)))
                for a, b in zip(p, p[1:]):
                    w = bb._width(len(nb[a]))
                    bits.append(format(nb[a].index(b), "b").zfill(w) if w else "")
            nb[v].append(x)
            nb[x].append(v)
        bits.append("0")
    return "".join(bits), order, len(first), len(rest)


def read(bits):
    m, i = enc.ungamma(bits, 0)
    labels, edges, whole = bb.net_read(bits[i:i + m])
    i, n = i + m, len(labels)
    nb, wide = _known(n, edges), n.bit_length()
    for v in range(n):
        while bits[i] == "1":
            gives, i = int(bits[i + 1]), i + 2
            k, i = enc.ungamma(bits, i)
            if k == 1:
                x, i = int(bits[i:i + wide], 2), i + wide
            else:
                x = v
                for _ in range(k - 1):
                    w = bb._width(len(nb[x]))
                    x, i = nb[x][int(bits[i:i + w], 2) if w else 0], i + w
            edges.append((v, x) if gives else (x, v))
            nb[v].append(x)
            nb[x].append(v)
        i += 1
    return labels, edges, whole and i == len(bits)


def back(labels, edges):
    bits, order, _, _ = write(labels, edges)
    return bb.same_net(labels, edges, order, read(bits))


def crowded(rng, broken, extra, L=4):
    """a switched network with bonds broken, and then bonds from full molecules to near ones they aren't joined to"""
    n, pairs = bb.diamond(L)
    edges = [e for e in bb.orient(n, bb.switch(n, pairs, 0.15, rng), rng) if rng.random() >= broken]
    nb = _known(n, edges)
    made = 0
    while made < extra * n:
        v = rng.randrange(n)
        if len(nb[v]) != 4:
            continue
        far = sorted({x for u in nb[v] for y in nb[u] for x in [y] + nb[y]} - set(nb[v]) - {v})
        far = [x for x in far if len(nb[x]) < 4]
        if not far:
            continue
        x = rng.choice(far)
        edges.append((v, x) if rng.random() < 0.5 else (x, v))
        nb[v].append(x)
        nb[x].append(v)
        made += 1
    share = {k: 100 * sum(len(u) == k for u in nb) / n for k in range(7)}
    return n, edges, share


def compute():
    rng = random.Random(706)
    o = {"nets": []}
    for _ in range(4):
        n, edges, share = crowded(rng, 0.155, 0.062)
        rng.shuffle(edges)
        bits, order, first, rest = write([0] * n, edges)
        plain = [e for e in bb.orient(n, bb.switch(n, bb.diamond(4)[1], 0.15, rng), rng)]
        rng.shuffle(plain)
        alone = len(bb.net_code([0] * n, plain[:len(edges)])[0]) / n
        o["nets"].append({"bonds": 2 * len(edges) / n, "share": share, "bits": len(bits) / n, "rest": rest / n,
                          "ok": bb.same_net([0] * n, edges, order, read(bits)), "alone": alone})
    m = lambda k: sum(x[k] for x in o["nets"]) / len(o["nets"])
    o["mean"] = {k: m(k) for k in ("bonds", "bits", "alone", "rest")}
    o["body"] = WATERS * (m("bits") - m("alone")) / BODY
    star = [(1, 0), (2, 0), (3, 0)]
    odd = {"three taken": (4, star), "three given": (4, [(b, a) for a, b in star]),
           "five neighbours": (6, [(0, 1), (0, 2), (3, 0), (4, 0), (5, 0)]), "a pair bonded both ways": (2, [(0, 1),
           (1, 0)]), "two pieces, each crowded": (8, star + [(a + 4, b + 4) for a, b in star])}
    o["odd"] = {k: back([0] * n, e) for k, (n, e) in odd.items()}
    wild = []
    for _ in range(40):
        n = rng.randrange(2, 30)
        e = {(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randrange(4 * n))}
        e = sorted((a, b) for a, b in e if a != b)
        rng.shuffle(e)
        wild.append(back([rng.randrange(3) for _ in range(n)], e))
    o["wild"] = (sum(wild), len(wild))
    try:
        bb.net_code([0] * 4, star)
        o["k2"] = False
    except AssertionError:
        o["k2"] = True
    return o


def checks(o):
    m, s = o["mean"], o["nets"][0]["share"]
    return [
        ("W1", "computed", "read back whole: %s; and %d of %d thrown down at random" % (", ".join(o["odd"]), *o["wild"]),
         all(o["odd"].values()) and o["wild"][0] == o["wild"][1]),
        ("W2", "computed on a model", "%.2f bonds each, %s in 100 with 1 to 5; %.1f bits a molecule, against %.1f for "
         "as many bonds and none crowded; %.3f bonds a molecule go in the second part" % (
             m["bonds"], ", ".join("%.0f" % s[k] for k in range(1, 6)), m["bits"], m["alone"], m["rest"]),
         all(x["ok"] for x in o["nets"]) and 3.4 < m["bonds"] < 3.6 and 4 < s[5] < 9 and m["bits"] > m["alone"]),
        ("W3", "estimate", "a body's count goes up by %.0f parts in 100, to %.2g; its range was 0.5 to 3e28" % (
            100 * o["body"], BODY * (1 + o["body"])), 0 < o["body"] < 0.2),
        ("W4", "computed", "K2 alone refuses a crowded molecule", o["k2"])]


def selftest(quiet=False):
    r = checks(compute())
    if not quiet:
        for k, l, t, ok in r:
            print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", k, l, t))
        print("selftest: %d/%d" % (sum(x[3] for x in r), len(r)))
    return all(x[3] for x in r)


def mutants():
    MUT.add("drop")
    bad = not selftest(True)
    MUT.clear()
    print("mutant drop (the crowded bonds left out of the README) %s" % ("caught" if bad else "MISSED"))
    print("%d/1 caught" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
