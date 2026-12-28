#!/usr/bin/env python3
"""check_languages_829.py -- second reader of LANGUAGES-829 (item 829).  Own code: own reader of the statement's small
language, own reader of Lean's text, own exact numbers (fractions and roots).  No line of lang_829.py or chain_829.py is
used; Lean itself is run as a program.
  (nothing)    l1 to l10, one line each; Lean runs beside them
  --twelve     twelve joints, each worked from the file
  --walk       l5 alone
  --selftest   is this reader sound?  Known sums, known lines
  --mutants    things spoiled on purpose: does this reader notice?
  --second     with any of these: on the second edition, the one that CHECK-LANGUAGES-829.md read (kept beside the data
               in statement829_second/); without it: on the edition that stands.  --from DIR: on the files in DIR
From the third edition on a step comes about only if all that it needs is met; the second had `if`s written by hand.
What an item says is exact unless marked (points): tried at places, not for all.  Closed here: how shares are found or
read, coupled sides, quiet light.  Python 3 alone; Lean 4 at $LEAN or /root/sci/bin/lean/lean.
"""
import functools
import json
import math
import os
import random
import re
import subprocess
import sys
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction as F

sys.dont_write_bytecode = True
getcontext().prec = 90
HERE = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(HERE)
NOW = [os.path.join(HERE, "data"), UP, HERE, os.path.join(HERE, "lang")]              # in the record; in its own folder
BEFORE = [os.path.join(HERE, "data", "statement829_second"), os.path.join(UP, "lang"), os.path.join(UP, "final")]
LEAN = os.environ.get("LEAN", "/root/sci/bin/lean/lean")
MAIN = "M830"


# ------------------------------------------------------------------------------------------- two readers, one meaning
TOKEN = re.compile(r"\s*(\d+\.?\d*(?:e[+-]?\d+)?|[A-Za-z_][\w']*(?:\.[A-Za-z_]\w*)*|"
                   r"\*\*|==|<=|>=|[-+*/()<>=^¬∧∨↔≤≥])")


def tokens(text):
    out, i, text = [], 0, text.strip()
    while i < len(text):
        m = TOKEN.match(text, i)
        if not m:
            raise ValueError("can't read %r" % text[i:i + 30])
        out.append(m.group(1))
        i = m.end()
    return out


class Reader:
    """or < and < not < comparison < sum < product < power; `<->` binds weakest.  For the file and for Lean alike"""
    SAME = {"or": "or", "∨": "or", "and": "and", "∧": "and", "not": "not", "¬": "not", "==": "=", "=": "=", "<": "<",
            "<=": "<=", "≤": "<=", ">": ">", ">=": ">=", "≥": ">=", "**": "^", "^": "^", "↔": "="}

    def __init__(self, text, strip=False):
        self.t, self.i, self.strip = tokens(text), 0, strip
        self.tree = self.iff()
        if self.i != len(self.t):
            raise ValueError("left over: %s" % self.t[self.i:])

    def peek(self):
        return self.SAME.get(self.t[self.i], self.t[self.i]) if self.i < len(self.t) else None

    def next(self):
        self.i += 1
        return self.t[self.i - 1]

    def many(self, op, below):
        got = [below()]
        while self.peek() == op:
            self.next()
            got.append(below())
        flat = [y for x in got for y in (x[1:] if x[0] == op else (x,))]
        return got[0] if len(got) == 1 else (op, *flat)

    def iff(self):
        a = self.many("or", lambda: self.many("and", self.no))
        if self.i < len(self.t) and self.t[self.i] == "↔":
            self.next()
            return ("=", a, self.iff())
        return a

    def no(self):
        if self.peek() == "not":
            self.next()
            return ("not", self.no())
        a = self.sum()
        op = self.peek()
        if op in ("=", "<", "<=", ">", ">=") and self.t[self.i] != "↔":
            self.next()
            b = self.sum()
            return (op, a, b) if op in ("=", "<", "<=") else ("<" if op == ">" else "<=", b, a)
        return a

    def sum(self):
        a = self.product()
        while self.peek() in ("+", "-"):
            op = self.next()
            a = plain((op, a, self.product()))
        return a

    def product(self):
        a = self.power()
        while self.peek() in ("*", "/"):
            op = self.next()
            a = plain((op, a, self.power()))
        return a

    def power(self):
        a = self.one()
        if self.peek() == "^":
            self.next()
            a = plain(("^", a, self.one()))
        return a

    def one(self):
        x = self.next()
        if x == "(":
            a = self.iff()
            if self.next() != ")":
                raise ValueError("a bracket")
            return a
        if x == "-":
            return plain(("-", ("num", F(0)), self.product()))
        if x[0].isdigit():
            return ("num", F(x))
        if x in ("yes", "True", "no", "False"):
            return ("yes", x in ("yes", "True"))
        return ("name", re.sub(r"^[xts]\.", "", x) if self.strip else x)


def plain(t):
    """sums of bare numbers are done at once"""
    if all(x[0] == "num" for x in t[1:]):
        a, b = t[1][1], t[2][1]
        return ("num", a + b if t[0] == "+" else a - b if t[0] == "-" else a * b if t[0] == "*" else a / b if t[0] == "/"
                else a**int(b))
    return t


@functools.lru_cache(None)
def read(expr):
    return Reader(expr).tree


def names(t):
    return {t[1]} if t[0] == "name" else set() if t[0] in ("num", "yes") else set().union(*map(names, t[1:]))


# ----------------------------------------------------------------------------------------- exact numbers, roots and all
class Root:
    """a + b sqrt(r) + ... with fractions: exact sums and products; a comparison to 80 digits, a tie only if exact"""

    def __init__(self, parts):
        self.p = {r: c for r, c in parts.items() if c}

    @staticmethod
    def of(x):
        return x if isinstance(x, Root) else Root({F(1): F(x)})

    def __add__(self, o):
        o, out = Root.of(o), dict(self.p)
        for r, c in o.p.items():
            out[r] = out.get(r, 0) + c
        return Root(out)

    def __neg__(self):
        return Root({r: -c for r, c in self.p.items()})

    def __sub__(self, o):
        return self + (-Root.of(o))

    def __mul__(self, o):
        out = {}
        for r, c in self.p.items():
            for s, d in Root.of(o).p.items():
                k, f = (F(1), r) if r == s else (r * s, 1)
                out[k] = out.get(k, 0) + c * d * f
        return Root(out)

    def __truediv__(self, o):
        o = Root.of(o)
        ((r, c),) = o.p.items()                                                 # by one term only
        return self * Root({r: 1 / (c * r)})

    def __pow__(self, n):
        if n == F(1, 2):
            ((r, c),) = self.p.items() if self.p else ((F(1), F(0)),)
            if r != 1:
                raise ValueError("a root of a root")
            return Root({c: F(1)}) if c not in (0, 1) else Root.of(c)
        out = Root.of(1)
        for _ in range(int(n)):
            out = out * self
        return out

    def sign(self):
        if not self.p:
            return 0
        dec = lambda f: Decimal(f.numerator) / Decimal(f.denominator)
        parts = [dec(c) * dec(r).sqrt() for r, c in self.p.items()]
        v, big = sum(parts), max(map(abs, parts))
        if abs(v) < big * Decimal("1e-70"):
            raise ValueError("too near to tell")
        return 1 if v > 0 else -1

    def __float__(self):
        return float(sum(float(c) * math.sqrt(r) for r, c in self.p.items()))


def worth(t, v):
    """a piece of the statement at one place, exactly"""
    op = t[0]
    if op == "name":
        x = v[t[1]]
        return x if isinstance(x, bool) else Root.of(x)
    if op == "num":
        return Root.of(t[1])
    if op == "yes":
        return t[1]
    if op in ("and", "or"):
        return (all if op == "and" else any)(worth(x, v) for x in t[1:])
    if op == "not":
        return not worth(t[1], v)
    a = worth(t[1], v)
    if op == "^":
        return a ** t[2][1]
    b = worth(t[2], v)
    if op in "+-*/":
        return a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else a / b
    if isinstance(a, bool):
        return a == b
    s = (a - b).sign()
    return s == 0 if op == "=" else s < 0 if op == "<" else s <= 0


# -------------------------------------------------------------------------------------------------------- what is read
class Files:
    def __init__(self, args):
        self.where = [args[args.index("--from") + 1]] if "--from" in args else BEFORE if "--second" in args else NOW
        get = lambda name: json.loads(self.text(name))
        self.c, self.z3 = get("warp_chain.json"), get("joints_829.json")["body"]
        self.num = {k: F("%.9g" % v) for k, v in get("numbers_829.json").items()}
        self.lean, self.page = self.text("WarpChain.lean"), self.text("LANGUAGES-829.md")
        self.rows = [r.split("\t") for r in self.text("LANGUAGES-829.tsv", "languages_829.tsv").split("\n")[1:] if r]
        self.Q, self.steps = self.c["quantities"], self.c["steps"]
        self.things = [k for k, q in self.Q.items() if q["group"] == "thing"]
        self.state = [k for k, q in self.Q.items() if q["group"] == "state"]
        self.need = {n["id"]: (read(n["expr"]), k) for k, s in enumerate(self.steps) for n in s["need"]}
        self.hangs = not any(g.get("if") for s in self.steps for g in s["change"])

    def path(self, *names_):
        """each file is taken from the first of the folders that has it"""
        return [os.path.join(p, n) for p in self.where for n in names_ if os.path.exists(os.path.join(p, n))][0]

    def text(self, *names_):
        with open(self.path(*names_), encoding="utf-8") as f:
            return f.read()


def lean_def(f, name):
    m = re.search(r"\ndef %s \(t[^\n]*Prop :=\n((?:  .*\n)+)" % re.escape(name), f.lean)
    return Reader(m.group(1), True).tree


# ------------------------------------------------------------------------------------------------------------ the items
def start_lean(f):
    return subprocess.Popen([LEAN, "-j2", f.path("WarpChain.lean")], stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)


def l1(f, job=None):
    """Lean accepts the file; nothing is left unproved, no axiom of its own, no shortcut"""
    bad = re.findall(r"\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|macro|elab|run_cmd|opaque)\b",
                     re.sub(r"/-.*?-/|#print axioms", "", f.lean, flags=re.S))
    n = len(re.findall(r"(?m)^theorem ", f.lean))
    if bad or not job:
        return not bad, "%d theorems; forbidden words: %s" % (n, bad or "none")
    said = job.communicate()[0]
    rests = set(re.findall(r"axioms: \[(.*?)\]", said))
    ok = job.returncode == 0 and "error" not in said and "sorry" not in said and all(
        x.strip() in ("propext", "choice", "Classical.choice", "Quot.sound") for y in rests for x in y.split(","))
    return ok, "%d theorems, Lean's answer %d, errors %d; the two whole ones rest on %s" % (
        n, job.returncode, said.count("error"), "; ".join(rests) or "nothing")


def l2(f):
    """what Lean speaks of is the file: numbers, ranges, facts, steps, needs, shapes, read back from Lean's own text"""
    off, n = [], 0

    def same(what, a, b):
        nonlocal n
        n += 1
        if a != b:
            off.append(what)
    for k, v in f.num.items():
        m = re.search(r"def %s : R := (.*(?:\n    .*)*)" % k, f.lean)
        same(k, Reader(m.group(1)).tree, ("num", v))
    facts = f.lean[f.lean.index("structure Facts"):f.lean.index("/-! ## The steps")]
    line = dict(re.findall(r"(?m)^  (\w+) : (.*(?:\n      .*)*)", facts))
    for x in f.c["given"]["facts"]:
        same(x["id"], Reader(line.pop(x["id"]), True).tree, read(x["expr"]))
    for k, q in f.Q.items():
        if "range" in q and q["group"] != "state":
            lo, hi = (("num", f.num[e]) if e in f.num else ("num", F(str(e))) for e in q["range"])
            same("range " + k, Reader(line.pop("of_" + k), True).tree, ("and", ("<=", lo, ("name", k)),
                                                                        ("<=", ("name", k), hi)))
    same("nothing else is taken for granted", sorted(line), sorted("above_" + k for k in line_above(f)))
    for s in f.steps:
        m = re.search(r"noncomputable def %s \(t[^\n]*State R := (s\n|\{ s with\n(?:  .*\n)+)" % s["id"], f.lean)
        sets = dict(re.findall(r"  (\w+) := ((?:.|\n)*?)(?:,\n| \}\n)", m.group(1)))
        for g in s["change"]:
            said = " ".join(sets.pop(g["set"]).split())
            on = re.fullmatch(r"if (\w+) t x s then (.*) else s\.(\w+)", said)
            if g.get("if"):
                same(g["id"] + " if", (lean_def(f, on.group(1)), on.group(3)), (read(g["if"]), g["set"]))
            same(g["id"], Reader(on.group(2) if on else said, True).tree, read(g["to"]))
        same(s["id"] + " names nothing more", sets, {})
    for i, (t, _) in f.need.items():
        same(i, lean_def(f, i.replace(".", "_")), t)
    for sh in shapes_of(f):
        body = re.search(r"structure %s \(x[^\n]*\n((?:  .*\n)+)" % sh, f.lean).group(1)
        got = dict(re.findall(r"  is_(\w+) : (.*)", body))
        for k, e in {"bits": "bits_body", **f.c["shapes"][sh]["set"]}.items():
            t, u = read(e), Reader(got.pop(k), True).tree
            want = ("name", k) if t == ("yes", True) else ("not", ("name", k)) if t == ("yes", False) else (
                "=", plain(("*", ("name", k), t[2])), t[1]) if t[0] == "/" and names(t[2]) - set(f.num) else (
                    "=", ("name", k), t)
            same("%s %s" % (sh, k), u, want)
        same(sh + " says nothing more", got, {})
    return not off, "%d lines held against each other, unlike: %s" % (n, ", ".join(map(str, off)) or "none")


def line_above(f):
    return ("size", "depth", "bits", "full", "a", "e", "tracks", "T")


def shapes_of(f):
    return [s for s in f.c["shapes"] if re.search(r"\nstructure %s \(x" % s, f.lean)]


def theorems(f):
    """name -> (hypotheses, claim), as they stand"""
    out = {}
    for m in re.finditer(r"(?m)^theorem (\w+)((?:.|\n)*?) :=(?: by)?\n", f.lean):
        text, hyps, depth, start = " ".join(m.group(2).split()), [], 0, 0
        for i, ch in enumerate(text):
            if ch == "(":
                start, depth = (i + 1 if depth == 0 else start), depth + 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    hyps.append(text[start:i])
            elif ch == ":" and depth == 0:
                out[m.group(1)] = (hyps, text[i + 1:].strip())
                break
    return out


BASE = ["t : Things", "x : Amounts R", "s : State R"]


def l3(f):
    """each joint's theorem claims just its joint, at its own step, from the shape, the facts, START, the steps before
    and the ?things that Z3 names; the two whole ones claim the END and all joints; no claim is its own hypothesis"""
    th, off, n = theorems(f), [], Counter()
    for sh in shapes_of(f):
        for i, (t, k) in f.need.items():
            z, name = f.z3[sh][i], "%s_%s" % (sh, i.replace(".", "_"))
            if name not in th:
                n["no theorem"] += 1
                continue
            hyps, claim = th[name]
            want = "%s t x (at%d t x s)" % (i.replace(".", "_"), k)
            given = sorted("h%d : t.%s" % (j, o[1:]) for j, o in enumerate(sorted(z["owes"])))
            rest = [h for h in hyps if h not in BASE + ["M : %s x" % sh, "F : Facts t x", "B : Begin s",
                                                        "W : %s_gone t x s %d" % (sh, k)]]
            ok = claim == ("¬ " if z["verdict"] == "clash" else "") + want and sorted(rest) == given
            off += [] if ok else [name]
            n[z["verdict"]] += 1
    who = BASE + ["M : %s x" % MAIN, "F : Facts t x", "B : Begin s"]
    f.given = re.findall(r"  is_(\w+) : t\.", re.search(r"structure %s_given(?:.|\n)*?\ntheorem" % MAIN,
                                                         f.lean).group(0))
    if f.hangs:
        return the_trip(f, th, off, n, who)
    hyps, claim = th[MAIN + "_START_to_END"]
    last = len(f.steps) - 1
    end = ["%s t x (at%d t x s)" % (i.replace(".", "_"), last) for i, (_, k) in f.need.items() if k == last]
    nine = sorted(h.split("t.")[1] for h in hyps if re.match(r"h\d+ : t\.", h))
    off += [] if claim.split(" ∧ ") == end and set(hyps) == set(who) | {
        "h%d : t.%s" % (j, g) for j, g in enumerate(nine)} else ["START_to_END"]
    hyps, claim = th[MAIN + "_every_joint"]
    every = ["%s t x (at%d t x s)" % (i.replace(".", "_"), k) for i, (_, k) in f.need.items()]
    taken = [h.split(" : ")[1].split()[0].replace("_", ".") for h in hyps if re.match(r"a\d+ : ", h)]
    off += [] if claim.split(" ∧ ") == every and len(hyps) == len(who) + 1 + len(taken) else ["every_joint"]
    f.nine, f.taken = nine, taken
    draw = random.Random(829).sample([x for x in th if x not in (MAIN + "_START_to_END", MAIN + "_every_joint")], 8)
    return not off, "%s; START to END with %d ?things; every joint with %d ?things and %s taken as met; read by eye " \
        "besides: %s; off: %s" % (", ".join("%d %s" % (v, k) for k, v in n.items()), len(nine), len(f.given),
                                  " ".join(taken), " ".join(draw), off or "none")


def the_trip(f, th, off, n, who):
    """l3, third edition: the trip in Lean is what the rule says, and the four whole theorems claim what the page says"""
    last, flat, who_ = len(f.steps) - 1, " ".join(f.lean.split()), "(t : Things) (x : Amounts R) (s : State R)"
    name = lambda k: f.steps[k]["id"]
    has = lambda text: text in flat
    for k in range(1, last + 1):                                                   # what a step needs: all of it
        all_ = " ∧ ".join("%s t x s" % i.replace(".", "_") for i, (_, j) in f.need.items() if j == k)
        off += [] if has("def %s_needs %s : Prop := %s " % (name(k), who_, all_)) else [name(k) + "_needs"]
        waits = "def trip%d %s : Option (State R) := only_if (%s_needs t x) (%s t x) (trip%d t x s)" % (
            k, who_, name(k), name(k), k - 1)
        off += [] if k == last or has(waits) else ["trip%d" % k]
    said = ("(step : S → S) : Option S → Option S | none => none | some s => if need s then some (step s) else none",
            "def trip0 %s : Option (State R) := some (S00 t x s)" % who_,
            ": Prop := ∃ s1, trip%d t x s = some s1 ∧ %s_needs t x s1" % (last - 1, name(last)))
    off += [x for x in said if not has(x)]
    every = " ∧ ".join("%s_needs t x (at%d t x s)" % (name(k), k) for k in range(1, last + 1))
    hyps, claim = th["no_short_cut"]
    off += [] if set(hyps) == set(BASE + ["h : Arrives t x s"]) and claim == every else ["no_short_cut"]
    f.taken = [i for i, (_, k) in f.need.items() if any(o[0] != "?" for o in f.z3[MAIN][i]["owes"])]
    amounts = ["a%d : %s t x (at%d t x s)" % (j, i.replace(".", "_"), f.need[i][1]) for j, i in enumerate(f.taken)]
    for t, want in (("every_joint", every), ("START_to_END", "Arrives t x s")):
        hyps, claim = th["%s_%s" % (MAIN, t)]
        off += [] if set(hyps) == set(who + ["G : %s_given t" % MAIN] + amounts) and claim == want else [t]
    hyps, claim = th[MAIN + "_can_t_do_without"]
    f.strict = [x[2:] for x in claim.split(" ∧ ")]
    off += [] if set(hyps) == set(who + ["h : Arrives t x s"]) and all(x in f.given for x in f.strict) else ["can't"]
    return not off, "%s; START to END with %d ?things and %s as asked; no short cut in any shape; %d of the ?things " \
        "can't be done without; off: %s" % (", ".join("%d %s" % (v, k) for k, v in n.items()), len(f.given),
                                            " ".join(f.taken), len(f.strict), off or "none")


# ------------------------------------------------------------------------------------------ one place, exact, all in it
def place(f, sh, r, lack=(), **other):
    """all amounts of a shape at one size r (a fraction), worked out here from the facts; the depth follows from r"""
    n, v = f.num, dict(f.num)
    v.update({k: k not in lack for k in f.things})
    let = {k: read(e) for k, e in f.c["shapes"][sh]["set"].items()}
    v.update({k: t[1] for k, t in let.items() if t[0] == "yes"})
    v.update(size=F(r), bits=n["bits_body"], depth=F(r)**3 / (n["K_size"] * n["bits_body"]), thick=n["thick_lo"],
             leak=F(0), alike=F(1), rs=F(0), chosen=F(1), gap0=F(0), e_share=F(0), object=F(1), folds=n["K_folds_lo"])
    late = {}
    for k, t in let.items():
        if t[0] != "yes":
            try:
                v[k] = worth(t, v)
            except KeyError:
                late[k] = t
    v.update({k: x for k, x in other.items() if k in v or k in f.Q})
    b = F(1) if v["b"] is None else sum(v["b"].p.values())
    a, e, same, into, charge, gather, first = (v[k] for k in ("a", "e", "same", "into", "charge", "gather", "e_first"))
    root = lambda x: Root({F(1): F(1)}) if x == 1 else Root({F(x): F(1)})
    v["free"] = Root.of(n["K_rest"]) * a * root(1 + b * b)                                                        # G08
    if "d" in late:
        v["d"] = worth(late.pop("d"), v)
    if "leave" in late:
        late.pop("leave")
        v["leave"] = None
    v["full"] = n["K_full"] * v["size"]**2 / v["depth"]                                                           # G02
    v["q"] = Root.of(n["mix"] * n["K_lines"]) * v["b"] * a * a * Root.of(v["size"]**2 / v["depth"])               # G03
    v["tracks"] = v["q"] * n["K_kinds_hi"] if charge else Root.of(n["K_tracks"]) * a * a                    # G04, G05
    bits, one = Root.of(v["bits"]), Root.of(1)
    kk = n["K_edge"] * n["K_lane"]
    if first and charge and into:                                                                                 # G07
        v["T"] = Root({kk: F(1)}) * bits / v["tracks"]
    elif not first:
        v["T"] = bits * n["K_lane"] / (v["tracks"] * e)                                                           # G06
    else:
        v["T"] = (Root.of(2 * n["K_life"] * n["K_lane"]) / v["tracks"])**F(1, 2) * bits                           # G58
    v["lump"] = one if gather else Root.of(n["K_cross"]) / v["T"]                                                 # G12
    v["m"] = v["lump"] * e if same else v["m"]                                                                    # G11
    v["beside"] = Root.of(0) if same else v["m"]
    v["e_now"], v["e_later"] = (e, F(0)) if first else (F(0), e)                                                  # G13
    v["feed"] = bits * n["K_lane"] / (v["T"] * v["tracks"]) if first else F(0)                                    # G54
    v["glow"] = F(0) if not first else v["T"] * v["tracks"] / (Root.of(n["K_edge"]) * bits) if charge and into else (
        v["T"] / (bits * 2 * n["K_life"]))                                                                        # G55
    v["T_out"] = bits * n["K_out_lo"] / (v["tracks"] * e) if gather else F(0)                                     # G44
    if v["leave"] is None:
        v["leave"] = v["T_out"]
    for k, t in late.items():
        v[k] = worth(t, v)
    lone = not into and not v["beside"].p
    v["column"] = Root.of(v["w"]) * v["full"] / (Root.of(n["K_col"]) * (Root.of(v["ring_at"]) * a)**2 * v["size"]**2)
    v["rim"] = Root.of(n["K_rim"]) * (Root.of(v["b"]) - 1)**3 * a**3 * v["size"] / v["depth"] if lone else F(0)   # G31
    v["life"] = Root.of(n["K_life"]) * bits * v["beside"]**2 if v["beside"].p else F(1)                           # G32
    v["drift"] = v["T"] / v["life"] if v["beside"].p else F(0)                                                    # G33
    v["zone"] = n["K_zone"]
    v["first"] = (F(1) if v["stroke"] else F(1, 2)) if into else n["K_first"]                                # G29, G30
    v["stray"] = F(1, 10) if v["mouth_held"] or into and not charge else n["K_stray"]                             # G25
    v["supply"] = Root.of(e) + v["beside"] + Root.of(v["w"]) * 2 + v["feed"] if v["supplied"] else F(0)           # G51
    v["stock"] = F(1) if v["brought"] else F(0)
    v["heat"] = n["K_dose"] / v["full"] if v["passes_by"] else F(1)
    v["beside_us"] = F(1) if v.get("chosen_here", v.get("chosen_near")) else F(2)
    v["below_light"] = F(0) if v["round"] or charge else n["K_owed"]
    v["below_lines"] = F(0) if v["round"] or not charge else n["K_owed"]
    v["share1"] = (F(1) if v["let_out"] else F(0)) if gather else n["K_charge"]
    v["colour"] = F(1) if not gather or v["let_out"] else F(2)
    slow = into and charge and (v["leave"] - n["K_swept"]).sign() > 0
    v["rest"] = n["K_rest_lo"] if slow else F(0)
    v["turns"], v["whole"] = True, (Root.of(v["share1"]) - F(1, 2)).sign() > 0
    v["near_always"] = Root.of(v["d"]).sign() > 0 and not v.get("drawn_here", v.get("drawn_near"))
    v.update({k: x for k, x in other.items() if k in v})
    for x in f.c["given"]["facts"]:                                               # a yes-or-no that a fact spells out
        t = read(x["expr"])
        if t[0] == "=" and t[1][0] == "name" and f.Q.get(t[1][1], {}).get("unit") == "yes/no" and t[1][1] not in v:
            if names(t[2]) <= set(v) | {"kept", "centred"}:
                v[t[1][1]] = worth(t[2], v)
    v["stay"] = v["T"] if v["kept"] else F(0)                                                                # G24, G53
    slow = (Root.of(v["leave"]) - n["K_tear"]).sign() >= 0 or (Root.of(v["d"]) - n["K_far"]).sign() >= 0
    v["shuts"] = into and slow or bool(v["beside"].p) and v["let_go"] and v["shut_on_hole"] or (
        lone and Root.of(v["w"]).sign() > 0 and v["let_go"])
    return v


def false_facts(f, v):
    """which facts and ranges are not so at this place"""
    bad = [x["id"] for x in f.c["given"]["facts"] if not worth(read(x["expr"]), v)]
    for k, q in f.Q.items():
        if "range" in q and k in v:
            lo, hi = (f.num[e] if e in f.num else F(str(e)) for e in q["range"])
            if (Root.of(v[k]) - lo).sign() < 0 or (Root.of(v[k]) - hi).sign() > 0:
                bad.append("range " + k)
    return bad


def walk(f, v, until=None):
    """the steps one after the other, as the file has them: the state before each, and which `if`s came true"""
    x, at, went = dict(v), [], []
    for s in f.steps:
        at.append(dict(x))
        new = {}
        for g in s["change"]:
            on = not g.get("if") or worth(read(g["if"]), x)
            went.append((s["id"], g["id"], on))
            if on:
                new[g["set"]] = worth(read(g["to"]), x)
        x.update(new)
    return at + [x], went


SIZES = [F(x) for x in ("8.5e-18", "3e-17", "9e-17", "2.13e-16")]             # the depth's two ends, nearly, and between


def l4(f):
    """the theorems speak of something: at one exact place all that they take for granted is so at once"""
    out, ok = [], True
    for sh in shapes_of(f):
        for r in (SIZES[0], SIZES[2]):
            v = place(f, sh, r)
            bad, (at, went) = false_facts(f, v), walk(f, v)
            stuck = sorted({(s, s + "_if%d" % 1) for s, g, on in went if not on})
            text = (re.search(r"structure %s_gone(?:.|\n)*?\ntheorem" % sh, f.lean) or [""])[0]
            hidden = [s for s, _ in stuck if "went_%s_if1" % s in text]
            met = [i for i, (t, k) in f.need.items() if worth(t, at[k])]
            if sh == MAIN:
                ok = ok and len(met) == len(f.need)
            ok = ok and not bad and not hidden
        out.append("%s: no fact false, %d of %d joints met with every ?thing there%s" % (
            sh, len(met), len(f.need), "; can't go: " + " ".join(s for s, _ in stuck) if stuck else ""))
    return ok, "; ".join(out)


def l5(f):
    """every verdict of all shapes at four exact places, and at one with each ?thing missing in turn (points)"""
    off = []
    for sh in f.c["shapes"]:
        for r in SIZES:
            for lack in [()] + [(g,) for g in f.things] * (r in SIZES[:1]):
                v = place(f, sh, r, lack)
                at, went = walk(f, v)
                if false_facts(f, v):
                    off.append("%s: false %s" % (sh, false_facts(f, v)))
                    continue
                gone = {}
                for s, _, on in went:
                    gone[int(s[1:])] = gone.get(int(s[1:]), True) and on
                can = [k for k in gone if k < 17]
                for i, (t, k) in f.need.items():
                    z = f.z3[sh][i]
                    if any(not gone[j] and lack for j in can if j < k):                      # a step before didn't go
                        continue
                    met = worth(t, at[k])
                    if z["verdict"] != "open" and met != (z["verdict"] == "holds"):
                        off.append("%s %s" % (sh, i))
                    if z["verdict"] == "open" and "?" in z["owes"][0] and met == bool(
                            {"?" + g for g in lack} & set(z["owes"])):
                        off.append("%s %s without %s" % (sh, i, lack))
    return not off, "%d places a shape; unlike Z3: %s" % (len(SIZES) + len(f.things), sorted(set(off)) or "none")


# --------------------------------------------------------------------------------------------------------- twelve joints
def twelve(f):
    """twelve joints with a sum, drawn with seed 829 from the second edition's: what settles each, from the file, and
    whether that is so"""
    n, s = f.num, f.c["shapes"][MAIN]["set"]
    fact = {x["id"]: x["expr"] for x in f.c["given"]["facts"]}
    has = lambda i, words: words in fact[i]
    gives = lambda i: [g["to"] for st in f.steps for g in st["change"] if g["id"] == i][0]
    r3 = n["K_size"] * n["bits_body"] * n["depth_lo"]                                          # the least r, cubed
    v = place(f, MAIN, SIZES[0])
    b, d = (Root.of(v[k]) for k in "bd")
    within = lambda x, lo, hi: (x - lo).sign() >= 0 >= (x - hi).sign()
    way = " -> ".join(map(gives, ("S01.G1", "S03.G1", "S09.G1", "S10.G1", "S12.G1"))) == (
        "object -> list -> carried -> on_way -> in_middle")
    off = [g["id"] for st in f.steps[6:12] for g in st["change"] if g["set"] in (
        "tube", "gap", "poles_ours", "poles_theirs") and g["id"] != "S06.G1"]
    shut = (v["T_out"] - n["K_tear"]).sign() > 0 and has("G48", "leave >= K_tear")
    return [
        ("S05.N5", "holds", "thick <= 1e-19 (its range), and 0.1 r >= 8.49e-19, for r^3 = K_size N l grows with l",
         (10 * n["thick_hi"])**3 <= r3 and s["a"] == "1"),
        ("S08.N1", "holds", "window 5: I yes; m = u e = 1 (G11, G12); a = 1; b in 0.6 to 1; 0 < D <= K_into",
         s["into"] == "yes" and s["a"] == s["e"] == "1" and s["gather"] == "yes" and within(b, F(6, 10), 1) and within(
             d, F(1, 100), n["K_into"]) and has("G20", "b >= 0.6 and b <= 1") and has("G12", "gather and lump == 1") and
         has("G11", "m == lump*e")),
        ("S10.N4", "holds", "no ring: w = 0, and S05 sets the ring to w", s["w"] == "0" and gives("S05.G3") == "w"),
        ("S15.N1", "holds", "the list goes object, list, carrier, way, middle, out: handed on whole five times", way),
        ("S05.N4", "holds", "b <= 1.4, and I yes", (b - n["K_snap"]).sign() <= 0 and s["into"] == "yes"),
        ("S11.N8", "holds", "in_middle as at S15.N1; way, planes, poles set at S06, S04, S05 to just these, not touched "
         "since", way and not off and [gives(x) for x in ("S06.G1", "S04.G1", "S05.G1", "S05.G2")] == [
             "a", "d", "q", "-q"]),
        ("S02.N1", "open", "S00 puts all of `supply` on our side; only G51 says how much that is, and only with "
         "?supplied; without it nought is allowed", has("G51", "not supplied or") and sum(
             "supply" in names(read(e)) for e in fact.values()) == 1),
        ("S17.N2", "holds", "S13 sets the tube to 0" + (" outright" if f.hangs else " if it shuts, and it does: D = "
         "1.654 >= 1.6, and L = T' = 6e18 >= 20 (G48)"), gives("S13.G1") == "0" and (
             f.hangs or shut and n["K_into"] >= n["K_far"])),
        ("S12.N2", "open", "p = 1 with ?let_out (G42); without it no fact speaks of p for a gathered README, so 0 too",
         has("G42", "not (gather and let_out)") and all(has(i, "gather or") for i in ("G37", "G38", "G39", "G40"))),
        ("S11.N1", "holds", "the flip was set to 44, and an instant is 64 at the most", 44 <= n["K_instant"]
         and s["flip"] == "44"),
        ("S02.N2", "holds", "M yes, so nothing stands beside (G11), and e = 1", s["same"] == "yes" and s["e"] == "1"
         and has("G11", "same and beside == 0")),
        ("S11.N2", "holds", "all at one stroke: u = 1 (G12), e = 1, so u e^3 = 1", s["gather"] == "yes"
         and s["e"] == "1")]


def l6(f):
    """twelve joints drawn with seed 829, each worked from the file (--twelve), against Z3 and the six"""
    got, table = twelve(f), {r[1]: r for r in f.rows if r[0] == MAIN}
    drawn = [x[0] for x in got] if f.hangs else random.Random(829).sample([i for i in f.need if not table[i][4]], 12)
    off = [i for i, v, _, ok in got if not ok or f.z3[MAIN][i]["verdict"] != v or any(
        x not in (v, "silent") for x in table[i][7:13])]
    return not off and drawn == [x[0] for x in got], "%s; off: %s" % (" ".join(x[0] for x in got), off or "none")


# ------------------------------------------------------------------------------------------------------------ the counts
def bare(f, sh, t):
    """what is left of a need once the shape's yes and no are put in"""
    v = {k: e == "yes" for k, e in f.c["shapes"][sh]["set"].items() if e in ("yes", "no")}

    def go(t):
        if t[0] == "name":
            return ("yes", v[t[1]]) if t[1] in v else t
        if t[0] == "not":
            x = go(t[1])
            return ("yes", not x[1]) if x[0] == "yes" else ("not", x)
        if t[0] in ("and", "or"):
            stop, got = t[0] == "or", [go(x) for x in t[1:]]
            if ("yes", stop) in got:
                return ("yes", stop)
            got = [x for x in got if x[0] != "yes"]
            return ("yes", not stop) if not got else got[0] if len(got) == 1 else (t[0], *got)
        return t
    return go(t)


def l7(f):
    """the page's counts, counted again from the file and the table"""
    off = [i for i, (t, _) in f.need.items() if bare(f, MAIN, t)[0] == "yes" or names(bare(f, MAIN, t)) <= set(f.things)]
    mine = [r for r in f.rows if r[0] == MAIN]
    sums = [r for r in mine if r[1] not in off]
    v = Counter(x["verdict"] for k, x in f.z3[MAIN].items() if "." in k)
    spoke = [sum(x != "silent" for x in r[7:13]) for r in sums]
    differ = [r[:2] for r in f.rows if r[1] in f.need and any(x not in ("silent", r[5]) for x in r[7:13])]
    owed = {o for k, x in f.z3[MAIN].items() if "." in k for o in x["owes"] if o[0] == "?"}
    by = [sum(r[7 + j] != "silent" for r in sums) for j in range(6)]
    say = "%d with a sum, %d without; %d, %d, %d; %d ?things; at least %d, on average %.1f; the six spoke of %s; " \
        "%d rows of %d shapes, %d differ" % (len(sums), len(off), v["holds"], v["clash"], v["open"], len(owed),
                                             min(spoke), sum(spoke) / len(spoke), by, len(f.rows),
                                             len({r[0] for r in f.rows}), len(differ))
    told = f.page.replace("\n", " ")
    want = ("Of M's %d joints, %d have no sum" % (len(mine), len(off)), "Left are %d." % len(sums),
            "%d hold, %d clash, %d" % (v["holds"], v["clash"], v["open"]), "by %.1f on average" % (
                sum(spoke) / len(spoke)),
            ("with the %d ?things" if f.hangs else "beside the %d ?things") % len(owed), "%d, %d, 0" % (by[0], by[0]),
            "%d theorems" % len(re.findall(r"(?m)^theorem ", f.lean)))
    miss = [w for w in want if w not in re.sub(r"\s+", " ", told)]
    ok = not miss and not differ and [r[1] for r in mine if r[4]] == off
    return ok, say + "; not so on the page: %s" % (miss or "none")


def l8(f):
    """how sure: what each `holds` leans on, by Z3's list, and the weakest of it; against the page's own count"""
    z = Counter(x["sure"] for k, x in f.z3[MAIN].items() if "." in k and x["verdict"] == "holds")
    m = re.search(r"one fact after the other: (.*?)\. Z3's count", re.sub(r"\s+", " ", f.page))
    page = {k: int(n) for n, k in re.findall(r"(\d+) (\w+)", m.group(1))}
    return sum(page.values()) == sum(z.values()), "the page %s; the statement's program %s; together %d and %d" % (
        page, dict(z), sum(page.values()), sum(z.values()))


def verdicts(f, r=None, **num):
    """which of the joints that hold are met at both ends, with a number changed; None where nothing fits"""
    keep, f.num = f.num, {**f.num, **num}
    out = set()
    try:
        for end in ("depth_lo", "depth_hi"):
            size = F(round(float(f.num["K_size"] * f.num["bits_body"] * f.num[end])**(1 / 3) * 1e30 * (
                1.000001 if end == "depth_lo" else 0.999999)), 10**30)                     # a hair inside
            for thick in ("thick_lo", "thick_hi"):
                v = place(f, MAIN, size, thick=f.num[thick])
                if false_facts(f, v):
                    return None
                at, _ = walk(f, v)
                out |= {i for i, (t, k) in f.need.items() if f.z3[MAIN][i]["verdict"] == "holds" and not worth(t, at[k])}
        return out
    except (ZeroDivisionError, ValueError, OverflowError):
        return None
    finally:
        f.num = keep


def l9(f):
    """which numbers matter by their size: each up to a million times too big or small, at both ends of l (points)"""
    turn, none, by = {}, set(), (3, 30, 1000, 10**6)
    for k in f.num:
        for up in (True, False):
            for x in by:
                got = verdicts(f, **{k: f.num[k] * (F(x) if up else F(1, x))})
                if got is None:
                    none.add(k)
                    break
                if got:
                    turn[k] = sorted(got)
                    break
    text = re.sub(r"\s+", " ", f.page)
    m = re.search(r"the size of (\d+) matters to what holds in M's shape: (.*?)\. Any", text)
    page = set(re.findall(r"\w+", m.group(2))) - {"and"}
    return True, "%d turn a joint: %s.  The page names %d; it alone: %s; here alone: %s" % (
        len(turn), " ".join(turn), len(page), " ".join(sorted(page - set(turn))) or "none",
        " ".join(sorted(set(turn) - page)) or "none")


def mended(f):
    """the third edition: are the five gaps closed?"""
    out, hi, lo = [], place(f, MAIN, SIZES[-1]), place(f, MAIN, SIZES[0])

    def unmet(v):
        at = walk(f, v)[0]
        return [i for i, (t, k) in f.need.items() if not worth(t, at[k])]
    short = [g for g in f.given if not unmet(place(f, MAIN, SIZES[0], (g,)))]
    spare = [g for g in f.things if g not in f.given]
    ends = [lo, hi, place(f, MAIN, SIZES[0], tuple(spare))]
    out.append(("0.3", not short and not any(map(unmet, ends)), "all needs are met with the %d, at both ends; with any "
                "one of them missing some need isn't, and there the trip ends; the other %d aren't asked for" % (
                    len(f.given), len(spare))))
    lists = [k for k, q in f.Q.items() if q["unit"] == "list" and k != "object"]
    stands = [[k for k in lists if Root.of(x.get(k, F(0))).sign() > 0] for x in walk(f, lo)[0][1:]]
    out.append(("0.4", all(len(x) <= 1 for x in stands) and stands[-1] == ["copy"], "the list is at %d place at the "
                "most, at the END with the copy" % max(map(len, stands))))
    fails = {}
    far = f.num["K_into"]
    for b, d in ((F(6, 10), F(1, 2)), (F(6, 10), far), (F(1), F(1, 2)), (F(1), far),                # the four corners
                 (F(11, 10), F(1)), (F(8, 10), F(17, 10)), (F(1, 2), F(1))):                                  # outside
        zone = Root({b: f.num["K_zone"]}) if b < 1 else f.num["K_zone"]
        w = place(f, MAIN, SIZES[0], b=Root.of(b), d=Root.of(d), zone=zone)
        fails["b %.2g, D %.3g" % (b, d)] = false_facts(f, w) or unmet(w)
    got = list(fails.values())
    out.append(("0.5", not any(got[:4]) and all(got[4:]), "none fails at the window's four corners; outside it: %s" % {
        k: x for k, x in fails.items() if x}))
    test = [(read(t["expr"]), k) for k, s in enumerate(f.steps) for t in s.get("test", ())]
    said = [worth(test[0][0], dict(lo, folds=f.num[x])) for x in ("K_folds_lo", "K_folds_hi")]
    out.append(("0.6", len(test) == 1 and said == [True, False] and "folds" not in set().union(*[
        names(t) for t, _ in f.need.values()]),
                "a test beside S12 and no need: the law bears it at the least amount of the smallest depth, not at the "
                "largest; no joint speaks of it"))
    asks = [k for k in f.c["shapes"] if "?hole_ended" in {o for x in f.need for o in f.z3[k][x]["owes"]}]
    out.append(("0.7", "hole_ended" not in f.given and asks == ["L792", "H823"], "?hole_ended is asked for in the "
                "shapes with a second hole, %s, and not in M's" % " ".join(asks)))
    return out


def gaps(f):
    if f.hangs:
        return mended(f)
    out = []
    lack = tuple(g for g in f.things if g not in f.nine)
    v = place(f, MAIN, SIZES[0], lack)
    at, _ = walk(f, v)
    end = at[-1]
    yes = all(worth(t, at[k]) for t, k in f.need.values() if k == len(f.steps) - 1)
    less = [g for g in f.nine if worth(f.need["S17.N1"][0], walk(f, place(f, MAIN, SIZES[0], (g,)))[0][-1])]
    out.append(("0.3", yes and not less and not Root.of(at[10]["tube"]).sign() and Root.of(end["e_ours"]).sign() < 0,
                "with the %d alone the END is met, with one of them less it isn't; the way was never open (%g), and our "
                "energy ends at %.2f E: spent though none was there" % (len(f.nine), float(at[10]["tube"]),
                                                                        float(end["e_ours"]))))
    full = walk(f, place(f, MAIN, SIZES[0]))[0][-1]
    lists = [k for k, q in f.Q.items() if q["unit"] == "list"]
    there = [k for k in lists if Root.of(full[k]).sign() > 0]
    out.append(("0.4", len(there) == 8, "at the END the list stands at %d of %d places: %s" % (
        len(there), len(lists), " ".join(there))))
    fails = {}
    for k, x in (("b", F(8, 10)), ("b", F(11, 10)), ("d", F(17, 10)), ("d", F(1, 2)), ("a", F(101, 100))):
        w = place(f, MAIN, SIZES[0], **{k: Root.of(x)}, **({"zone": F(0)} if x == F(8, 10) else {}))
        bad = false_facts(f, w)
        at = walk(f, w)[0]
        fails["%s=%g" % (k, x)] = bad or [i for i, (t, j) in f.need.items() if not worth(t, at[j])]
    out.append(("0.5", "S03.N3" in fails["b=0.8"] and "S08.N1" in fails["b=1.1"] and "S08.N1" in fails["d=1.7"]
                and not fails["d=0.5"], str(fails)))
    hi = f.num["K_folds_hi"] > f.num["K_borne"] >= f.num["K_folds_lo"]
    out.append(("0.6", hi, "at the largest depth at least %g e-folds, borne %g: no trip meets S12.N8 there; at the "
                "smallest "
                "%g to %g are allowed" % (f.num["K_folds_hi"], f.num["K_borne"], f.num["K_folds_lo"], f.num["K_borne"])))
    v = place(f, MAIN, SIZES[0], ("hole_ended",))
    at, went = walk(f, v)
    out.append(("0.7", all(worth(t, at[k]) for t, k in f.need.values()) and [g for _, g, on in went if not on] == [
        "S13.G2", "S13.G3", "S13.G4"] and "hole_ended" in f.given, "without ?hole_ended all %d joints are met "
                "all the same"
                % len(f.need)))
    return out


def l10(f):
    """the five gaps of the second edition, its page's 0.3 to 0.7, at exact places: true there, closed in the third"""
    got = gaps(f)
    return all(ok for _, ok, _ in got), ";\n      ".join(
        "%s %s: %s" % (n, "NOT SO" if not ok else "closed" if f.hangs else "true", say) for n, ok, say in got)


ITEMS = (l2, l3, l4, l5, l6, l7, l8, l9, l10, l1)


# ------------------------------------------------------------------------------------------------- is this reader sound?
def selftest(f):
    bad = 0

    def test(name, ok):
        nonlocal bad
        bad += not ok
        print("%-4s %s" % ("ok" if ok else "BAD", name))
    test("the file's words and Lean's words read alike", read("not a or b**2 >= 3*c - 0.5") == Reader(
        "(¬ x.a ∨ (((3 * x.c) - (1 / 2)) ≤ x.b ^ 2))", True).tree)
    test("not binds tighter than or, and tighter than or", read("a or b and not c") == (
        "or", ("name", "a"), ("and", ("name", "b"), ("not", ("name", "c")))))
    two = Root({F(2): F(1)})
    test("root 2 twice is 2, and lies between 1.414213 and 1.414214", not (two * two - 2).p and (two - F(
        1414213, 10**6)).sign() > 0 > (two - F(1414214, 10**6)).sign())
    test("a third and a sixth are a half", not (Root.of(F(1, 3)) + F(1, 6) - F(1, 2)).p)
    v = place(f, MAIN, SIZES[0])
    test("feed and glow are one number, root of 2/9, 0.4714", not (v["feed"] - v["glow"]).p and abs(
        float(v["feed"]) - math.sqrt(2) / 3) < 1e-4)
    r = (2 * math.log(2) * 1.054571817e-34 * 6.6743e-11 * 2.5e28 * float(f.num["depth_lo"]) / (
        math.pi**2 * 299792458**3))**(1 / 3)
    test("the README's size from h, G and light's speed alone: %.4g m" % r, abs(r / 8.489e-18 - 1) < 1e-3)
    test("a place with a false fact is caught", bool(false_facts(f, place(f, MAIN, SIZES[0], rest=F(0)))))
    return bad


def mutants(f):
    """something spoiled: which item notices?"""
    import copy

    def swap(a, b):                                                     # wherever Lean's lines are broken
        def spoil(g):
            new, n = re.subn(r"\s+".join(map(re.escape, a.split())), lambda _: b, g.lean, count=1)
            if n != 1:
                raise SystemExit("nothing to spoil: %s" % a[:60])
            g.lean = new
        return spoil
    line = lambda i, j, x: lambda g: g.rows[[r[:2] for r in g.rows].index([MAIN, i])].__setitem__(j, x)
    verdict = lambda i, x: lambda g: g.z3[MAIN].__setitem__(i, dict(g.z3[MAIN][i], verdict=x))
    head = "theorem M830_S11_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)"
    wrong = [
        ("a proof left out", l1, swap("  exact ⟨a, b, by grind, by grind⟩", "  sorry")),
        ("a need made weaker in Lean", l2, swap("(x.T ≤ x.stay)\n", "(0 ≤ x.stay)\n")),
        ("a fact too many in Lean", l2, swap("  G36 : x.turns\n", "  G36 : x.turns\n  G99 : False\n")),
        ("a number changed in Lean", l2, swap("K_borne : R := 10", "K_borne : R := 1000")),
        ("a step that sets something else", l2, swap("in_middle := s.on_way", "in_middle := s.object")),
        ("a shape that says more", l2, swap("  is_flip : x.flip = 44\n", "  is_flip : x.flip = 44\n  is_no : False\n")),
        ("a ?thing hidden in a theorem", l3, swap(head, head + " (h9 : t.stroke)")),
        ("the claim among the hypotheses", l3, swap(head, head + " (h9 : S11_N5 t x (at11 t x s))")),
        ("a claim at the wrong step", l3, swap("S11_N5 t x (at11 t x s) := by", "S11_N5 t x (at10 t x s) := by")),
        ("a fact that no place meets", l4, lambda g: g.c["given"]["facts"].append(dict(id="G99", expr="feed < glow"))),
        ("Z3 wrong at one joint", l5, verdict("S10.N2", "clash")),
        ("one of the twelve wrong", l6, verdict("S11.N2", "open")),
        ("a language that differs", l7, line("S14.N2", 8, "open")),
        ("a count on the page", l7, lambda g: setattr(g, "page", re.sub(r"\d+ hold,", "61 hold,", g.page)))]
    expr = lambda i, x: lambda g: [n for st in g.steps for n in st["need"] + st["change"] if n["id"] == i][0].update(x)
    wrong += [
        ("a step that comes about whatever it needs", l3, swap("if need s then some (step s) else none", "some (step s)")
         ),
        ("a need left out of its step", l3, swap("S06_N7 t x s ∧ S06_N8 t x s", "S06_N7 t x s")),
        ("a short cut", l3, swap("only_if (S06_needs t x) (S06 t x) (trip5 t x s)", "trip5 t x s")),
        ("what holds, taken for granted in the whole", l3, swap(
            "(a1 : S04_N6 t x (at4 t x s)) :\n    Arrives",
            "(a1 : S04_N6 t x (at4 t x s)) (a9 : S13_N2 t x (at13 t x s)) :\n    Arrives")),
        ("the list left behind", l10, expr("S10.G9", dict(to="on_way"))),
        ("the test a need again", l10, lambda g: g.need.update({"S12.N8": (read("folds <= K_borne"), 12)}))
    ] if f.hangs else [
        ("one of the nine not needed", l10, lambda g: g.nine.append("stroke")),
        ("a step that can't go, taken as gone", l4, swap(
            "  went_S13_if2 : 13 < k → S13_if2 t x (at13 t x s)\n  went_S15_if1 : 15 < k → S15_if1 t x (at15 t x s)\n"
            "  went_S16_if1 : 16 < k → S16_if1 t x (at16 t x s)\ntheorem T781_size",
            "  went_S13_if1 : 13 < k → S13_if1 t x (at13 t x s)\ntheorem T781"))]
    deaf = []
    l3(f)
    for name, item, spoil in wrong:
        g = copy.deepcopy(f)
        spoil(g)
        try:
            heard = not item(g)[0]
        except (ValueError, KeyError, AttributeError, IndexError) as e:
            heard = "can't be read: %s" % type(e).__name__
        print("%-10s %s" % ("noticed" if heard else "NOT", name))
        deaf += [] if heard else [name]
    print("%d of %d noticed" % (len(wrong) - len(deaf), len(wrong)))
    return len(deaf)


def main(argv):
    f = Files(argv)
    if "--selftest" in argv:
        return selftest(f)
    if "--mutants" in argv:
        return mutants(f)
    if "--walk" in argv:
        ok, say = l5(f)
        print("%s: %s; %s" % (f.c["title"], "ok" if ok else "BAD", say))
        return not ok
    if "--twelve" in argv:
        for i, v, why, ok in twelve(f):
            print("%-7s %-6s %s%s" % (i, v, why, "" if ok else "   NOT SO"))
        return 0
    bad, job = 0, start_lean(f)                                                 # Lean works while the rest is looked at
    for item in ITEMS:
        ok, say = item(f, job) if item is l1 else item(f)
        bad += not ok
        print("%-4s %-4s %s\n      %s" % (item.__name__, "ok" if ok else "BAD", " ".join(item.__doc__.split()), say),
              flush=True)
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
