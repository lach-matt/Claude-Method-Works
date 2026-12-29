#!/usr/bin/env python3
"""lang_829.py -- the one statement of the warp chain (item 829) put into other languages, each with its own sum.
Fitted by the second reader to the third edition, where a step comes about only if all that it needs is met.

It reads warp_chain.json (the statement) and numbers_829.json beside it (its numbers, worked out by the record's own
scripts), and nothing else about the chain.  The verdicts of the logic program (Z3) are read from joints_829.json for one
purpose only: to be compared with.  No line of chain_829.py is used here.  It finds the files in data/ beside itself, or
in ../final; --source FILE names another version, --out DIR where to write.
  --run [shape ...]     all six languages on M830, T781, H823 (or the shapes named), at every joint; WarpChain.lean
  --all                 the first five languages on every other shape of the file
  --more                the windows laid over the needs, each number's margin, how sure each joint is, both ends of l
  --part ID [shape]     one joint, step, fact, ?thing, or one of K1 to K8, in every language (one command, ten seconds)
  --words               the trip in one paragraph;  --page: LANGUAGES-829.md anew (the first three do it too)
  --selftest            is each language sound: known cases, each against plain numbers
  --mutants [which]     the statement spoiled on purpose: who notices?  needs, changes, numbers, lean: one kind a call
Each stays under a minute.  For a version of the file never seen before, --run first finds out once which joints Lean can
prove, and from which facts, and asks to be called again.  Results: languages_829.json (all), LANGUAGES-829.tsv (table).
In the record it lies in lemmas/, with its data in lemmas/data/, the page and its table beside the other pages.
A verdict: holds (the need follows from the start, the changes before it, the facts and the shape), clash (it can't be
met), open (it follows if ?things that nobody has are given, or it hangs on an amount), silent (the language can't say).
*Read off*: the shape's letters or a bare ?name settle it; there is no sum to do, so it isn't counted as agreement.
  order         a least fixed point: what is known grows from nothing by the facts, never shrinks; no sums
  algebra       polynomials with exact fractions; yes is 1, no is 0; equations are put in until nothing is left to put in
  geometry      boxes with exact ends, cut along the bulk's depth; a clash is an empty overlap
  information   lists run through with several objects, over every setting of the ?things; lanes x clocks x energy
  statistics    many trips drawn at random from all that the facts allow, in plain numbers
  Lean          a proof assistant: one theorem a joint, over every ordered field; Lean's kernel checks each
exact: the verdicts of algebra, geometry, order and Lean, on the statement as written; statistics: a sample.  An estimate
in the statement stays one (M 441).  Closed here: how shares are found or read, coupled sides, quiet light.
stdlib only; Lean 4 (core, no Mathlib) at /root/sci/bin/lean/lean.
"""

import ast
import copy
import functools
import hashlib
import itertools
import json
import math
import multiprocessing.pool
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = os.environ.get("LEAN") or shutil.which("lean") or "/root/sci/bin/lean/lean"
SEATED = os.path.isdir(os.path.join(HERE, "data"))  # in the record: lemmas/ with data/
WORK = os.path.join(tempfile.gettempdir(), "lang_829") if SEATED else os.path.join(HERE, "work")
OUT = os.path.join(HERE, "data") if SEATED else HERE


def page_file(out_dir, name):
    """the page and its table lie in the folder of the pages when this program is in the record, else with the rest"""
    return os.path.join(os.path.dirname(HERE) if SEATED and out_dir == OUT else out_dir, name)


def find_source():
    """the statement's file: named by --source, in data/ beside this program, or in the folder of the second edition"""
    for place in (
        os.path.join(HERE, "data"),
        HERE,
        os.path.dirname(HERE),
        os.path.join(os.path.dirname(HERE), "final"),
        os.path.join(os.environ.get("DOCKET68", HERE), "lemmas", "data"),
    ):
        if os.path.exists(os.path.join(place, "warp_chain.json")):
            return os.path.join(place, "warp_chain.json")
    raise SystemExit("no warp_chain.json found: name it with --source")


SURE = ["exact", "computed", "READ", "estimate", "recalled", "deduced", "assumed", "yours", "none"]
MAIN, OTHERS = "M830", ("T781", "H823")
LANGS = ("order", "algebra", "geometry", "information", "statistics", "Lean")


# ------------------------------------------------------------------------------------------------ reading the statement
def tree(expr):
    """the file's small language as nested tuples; every language below reads these in its own way"""

    def go(n):
        if isinstance(n, ast.BoolOp):
            return ("and" if isinstance(n.op, ast.And) else "or", *map(go, n.values))
        if isinstance(n, ast.UnaryOp):
            return ("not", go(n.operand)) if isinstance(n.op, ast.Not) else ("-", ("num", F(0)), go(n.operand))
        if isinstance(n, ast.Compare):
            op = {ast.Eq: "==", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}[type(n.ops[0])]
            a, b = go(n.left), go(n.comparators[0])
            return (op, a, b) if op in ("==", "<", "<=") else ("<" if op == ">" else "<=", b, a)
        if isinstance(n, ast.BinOp):
            op = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "**"}[type(n.op)]
            return (op, go(n.left), go(n.right))
        if isinstance(n, ast.Constant):
            return ("num", F(str(n.value)))
        if isinstance(n, ast.Name):
            return ("yes", n.id == "yes") if n.id in ("yes", "no") else ("name", n.id)
        raise ValueError(ast.dump(n))

    return go(ast.parse(expr, mode="eval").body)


@functools.lru_cache(maxsize=None)
def names(t):
    if t[0] == "name":
        return frozenset([t[1]])
    return frozenset().union(*[names(x) for x in t[1:] if isinstance(x, tuple)])


def put(t, new):
    """names replaced by trees"""
    if t[0] == "name":
        return new.get(t[1], t)
    if t[0] in ("num", "yes"):
        return t
    return (t[0], *(put(x, new) for x in t[1:]))


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def made_ready(path):
    """the folder that holds just this version of the statement, its numbers and Z3's verdicts.  What lies beside the
    file and is newer than it is taken over; what is missing or older is made anew, once, by their program, on a copy
    """
    with open(path, "rb") as f:
        body = f.read()
    home = os.path.join(WORK, hashlib.md5(body).hexdigest()[:10])
    if all(os.path.exists(os.path.join(home, n)) for n in ("warp_chain.json", "numbers_829.json", "joints_829.json")):
        return home
    os.makedirs(home, exist_ok=True)
    with open(os.path.join(home, "warp_chain.json"), "wb") as f:
        f.write(body)
    c, near_ = json.loads(body), os.path.dirname(os.path.abspath(path))
    tool = [os.path.join(p, "chain_829.py") for p in (near_, os.path.dirname(near_), HERE)]  # their program
    tool = ([p for p in tool if os.path.exists(p)] or [None])[0]
    ids = {n["id"] for s in c["steps"] for n in s["need"]}
    fits = {
        "numbers_829.json": lambda x: set(x) == set(c["given"]["numbers"]),
        "joints_829.json": lambda x: all(ids <= set(x.get("body", {}).get(s, ())) for s in c["shapes"]),
    }
    for name, job in (("numbers_829.json", "--numbers"), ("joints_829.json", "--check")):
        old = os.path.join(near_, name)
        got = read_json(old) if os.path.exists(old) else {}
        fresh = got.get("of") == hashlib.md5(body).hexdigest() if "of" in got or name[0] == "j" else bool(got)
        if (fresh or got and "of" not in got and os.path.getmtime(old) >= os.path.getmtime(path)) and fits[name](got):
            shutil.copy(old, home)
            continue
        if tool is None:
            raise SystemExit("%s is missing or older than the statement, and chain_829.py isn't beside it" % name)
        shutil.copy(tool, home)
        print("(once for this version: chain_829.py %s, on a copy)" % job, flush=True)
        r = subprocess.run([sys.executable, os.path.join(home, "chain_829.py"), job], capture_output=True, text=True)
        if r.returncode or not fits[name](read_json(os.path.join(home, name))):
            raise SystemExit("chain_829.py %s failed on this version:\n%s" % (job, (r.stdout + r.stderr)[-800:]))
    return home


class Source:
    """the statement as data: quantities, numbers, facts, steps, what never changes, shapes"""

    def __init__(self, path=None, spoil=None):
        self.path = path or find_source()
        self.home = made_ready(self.path)
        c, num = (read_json(os.path.join(self.home, n)) for n in ("warp_chain.json", "numbers_829.json"))
        self.num = {k: F("%.9g" % v) for k, v in num.items()}
        if spoil:
            c = copy.deepcopy(c)
            spoil(c, self.num)
        self.c, self.Q = c, c["quantities"]
        self.steps, self.facts, self.inv, self.shapes = c["steps"], c["given"]["facts"], c["invariants"], c["shapes"]
        # from the third edition on no change has an `if` of its own: a step comes about only if all its needs are met
        self.hangs = not any(g.get("if") for s in self.steps for g in s["change"])
        group = lambda g: [k for k, q in self.Q.items() if q["group"] == g]
        self.things, self.state = set(group("thing")), group("state")
        self.yes = {k for k, q in self.Q.items() if q["unit"] == "yes/no"}
        self.fixed = [k for k in self.Q if k not in self.state and k not in self.things]  # sizes, letters, worked
        self.need = {n["id"]: (n, k) for k, s in enumerate(self.steps) for n in s["need"]}
        self.T = {}
        for f in self.facts + self.inv + [n for n, _ in self.need.values()]:
            self.T[f["id"]] = self.typed(tree(f["expr"]))
        for s in self.steps:
            for g in s["change"]:
                self.T[g["id"]] = self.typed(tree(g["to"]))
                self.T[g["id"] + "?"] = self.typed(tree(g["if"])) if g.get("if") else ("yes", True)
        self.moved = {g["set"] for s in self.steps for g in s["change"]}  # state that some step changes
        self.range = self.ends(self.num)
        self.positive = {k for k in ("size", "depth", "bits", "full", "a", "e", "tracks", "T") if k in self.Q}

    def ends(self, num):
        """the two ends that the file gives an amount"""
        return {
            k: tuple(num[x] if x in num else F(str(x)) for x in q["range"]) for k, q in self.Q.items() if "range" in q
        }

    def yesno(self, t):
        return t[0] in ("and", "or", "not", "==", "<", "<=", "yes", "iff") or t[0] == "name" and t[1] in self.yes

    def typed(self, t):
        """== between two yes/no parts is told apart from == between amounts"""
        if t[0] in ("name", "num", "yes"):
            return t
        t = (t[0], *(self.typed(x) for x in t[1:]))
        return ("iff", *t[1:]) if t[0] == "==" and self.yesno(t[1]) else t

    def letters(self, shape):
        return {"bits": ("name", "bits_body"), **{k: tree(v) for k, v in self.shapes[shape]["set"].items()}}

    def guards(self, step):
        """the different `if`s of a step, as (id, tree)"""
        out = {}
        for g in step["change"]:
            if g.get("if"):
                out.setdefault(g["if"], (g["id"] + "?", self.T[g["id"] + "?"]))
        return list(out.values())

    def status(self, t):
        return [self.c["given"]["numbers"][n]["status"] for n in names(t) if n in self.num]

    def read_off(self, shape, id_):
        """does the shape's letters, or a bare ?name, settle this need without any sum?"""
        let = {k: v for k, v in self.letters(shape).items() if v[0] == "yes"}

        def go(t):
            if t[0] in ("and", "or"):
                got = [go(x) for x in t[1:]]
                stop = t[0] == "or"
                if any(x == ("yes", stop) for x in got):
                    return ("yes", stop)
                got = [x for x in got if x[0] != "yes"]
                return ("yes", not stop) if not got else got[0] if len(got) == 1 else (t[0], *got)
            if t[0] == "not":
                x = go(t[1])
                return ("yes", not x[1]) if x[0] == "yes" else ("not", x)
            return let.get(t[1], t) if t[0] == "name" else t

        t = go(self.T[id_])
        return t[0] == "yes" or names(t) <= self.things


DOUBT = "a step that may not be able to go through"


def judged(verdict, used=(), owes=(), note=""):
    if DOUBT in used:
        verdict, used, owes = "silent", (), ()
    return dict(verdict=verdict, used=sorted(used), owes=sorted(owes), note=note)


SILENT = judged("silent")


# ------------------------------------------------------------------------------------------------------------- 1. order
class Clash(Exception):
    pass


class Order:
    """What is known, as a set that only grows.  Unknown is below yes and below no; each fact is a monotone push upward,
    so the pushing ends in one least fixed point, whatever the turn in which facts are taken (Knaster, Tarski; Kleene).
    Amounts: x <= y is an arrow, and arrows are followed (transitivity).  No sums, but for numbers that are all known.
    """

    def __init__(self, src, shape, given=()):
        self.s, self.know, self.why, self.val, self.up, self.gates = src, {}, {}, {}, {}, set()
        self.now = {k: k + "@0" for k in src.state}
        for k, v in src.num.items():
            self.val[k], self.why["=" + k] = v, frozenset()
        self.rules = []
        for k, t in src.letters(shape).items():
            self.rules.append(
                (
                    k,
                    (
                        t
                        if src.yesno(t) and t == ("yes", True)
                        else ("iff", ("name", k), t) if src.yesno(t) else ("==", ("name", k), t)
                    ),
                )
            )
        self.rules = [(k, ("name", k)) if t == ("yes", True) else (k, t) for k, t in self.rules]
        for k, (lo, hi) in src.range.items():
            if k not in src.moved:
                self.rules.append(
                    ("range of " + k, ("and", ("<=", ("num", lo), ("name", k)), ("<=", ("name", k), ("num", hi))))
                )
        self.rules += [("range of " + k, ("<", ("num", F(0)), ("name", k))) for k in src.positive]
        self.rules += [(f["id"], src.T[f["id"]]) for f in src.facts]
        self.rules += [("?" + k, ("name", k)) for k in given]
        self.close()

    def fresh(self):
        new = copy.copy(self)
        new.know, new.why, new.val, new.now = dict(self.know), dict(self.why), dict(self.val), dict(self.now)
        new.up, new.rules = {k: dict(v) for k, v in self.up.items()}, list(self.rules)
        new.gates = set(self.gates)
        return new

    # -- amounts: a node is a name, a number or a piece of arithmetic taken as one thing
    def node(self, t):
        """its key; if all in it is known, its value too"""
        if t[0] == "num":
            key = "#%s" % t[1]
            self.val[key] = t[1]
            self.why.setdefault("=" + key, frozenset())
            return key
        if t[0] == "name":
            return self.now.get(t[1], t[1])
        parts = [self.node(x) for x in t[1:]]
        key = "(%s %s)" % (t[0], " ".join(parts))
        if key not in self.val and all(p in self.val for p in parts):
            a, b = (self.val[p] for p in parts)
            if t[0] == "**" and b.denominator != 1 or t[0] == "/" and b == 0:
                return key
            self.val[key] = {
                "+": lambda: a + b,
                "-": lambda: a - b,
                "*": lambda: a * b,
                "/": lambda: a / b,
                "**": lambda: a ** int(b),
            }[t[0]]()
            self.why["=" + key] = self.why["=" + parts[0]] | self.why["=" + parts[1]]
            if self.up.get(key):
                self.gates.add(key)
        return key

    def below(self, a, b):
        """is a <= b known, and is it a < b?  (strict or not, reasons) or None: the arrows are followed from a"""
        if a in self.val and b in self.val:
            x, y = self.val[a], self.val[b]
            return (x < y, self.why["=" + a] | self.why["=" + b]) if x <= y else None
        best, todo, low = {a: (False, frozenset())}, [a], None
        while todo:
            x = todo.pop()
            strict, why = best[x]
            steps = list(self.up.get(x, {}).items())
            if x in self.val and (low is None or self.val[x] < low):  # from a number to any larger one that leads on
                low = self.val[x]
                ends = self.gates | {b} if b in self.val else self.gates
                steps += [
                    (y, (self.val[y] > self.val[x], self.why["=" + x] | self.why["=" + y]))
                    for y in ends
                    if y != x and self.val[y] >= self.val[x]
                ]
            for y, (s, w) in steps:
                got = (strict or s, why | w)
                if y not in best or got[0] and not best[y][0]:
                    best[y] = got
                    todo.append(y)
        return best.get(b)

    def arrow(self, a, b, strict, why):
        old = self.up.setdefault(a, {}).get(b)
        if a in self.val and b not in self.val:
            self.gates.add(a)
        if old is None or strict and not old[0]:
            self.up[a][b] = (strict, why)
            return True
        return False

    def look(self, t):
        """yes, no or None, and why"""
        op = t[0]
        if op == "yes":
            return t[1], frozenset()
        if op == "name":
            return self.know.get(t[1]), self.why.get(t[1], frozenset())
        if op == "not":
            v, w = self.look(t[1])
            return (None if v is None else not v), w
        if op in ("and", "or"):
            stop, all_, why = op == "or", True, frozenset()
            for x in t[1:]:
                v, w = self.look(x)
                if v is stop:
                    return stop, w
                all_, why = all_ and v is not None, why | w
            return (not stop, why) if all_ else (None, frozenset())
        if op == "iff":
            (a, u), (b, v) = self.look(t[1]), self.look(t[2])
            return (None, frozenset()) if a is None or b is None else (a == b, u | v)
        a, b = self.node(t[1]), self.node(t[2])
        ab, ba = self.below(a, b), self.below(b, a)
        if op == "==":
            if ab and ba and not ab[0] and not ba[0]:
                return True, ab[1] | ba[1]
            far = ab if ab and ab[0] else ba if ba and ba[0] else None
            return (False, far[1]) if far else (None, frozenset())
        if ab and (ab[0] or op == "<="):
            return True, ab[1]
        if ba and (ba[0] or op == "<"):
            return False, ba[1]
        return None, frozenset()

    def push(self, t, want, why):
        """make t yes (or no); True if anything new was learnt"""
        op = t[0]
        v, w = self.look(t)
        if v is not None:
            if v is not want:
                raise Clash(sorted(w | why))
            if op != "==" or not want:
                return False
        if op == "name":
            self.know[t[1]], self.why[t[1]] = want, why
            return True
        if op == "not":
            return self.push(t[1], not want, why)
        if op in ("and", "or"):
            if (op == "and") == want:
                return any([self.push(x, want, why) for x in t[1:]])
            left, w = [], why
            for x in t[1:]:
                v, u = self.look(x)
                if v is None:
                    left.append(x)
                w = w | u
            return self.push(left[0], want, w) if len(left) == 1 else False
        if op == "iff":
            (a, u), (b, w) = self.look(t[1]), self.look(t[2])
            if a is not None:
                return self.push(t[2], a == want, why | u)
            return self.push(t[1], b == want, why | w) if b is not None else False
        a, b = self.node(t[1]), self.node(t[2])
        if op == "==":
            if not want:
                return False
            new = False
            for x, y in ((a, b), (b, a)):
                if x in self.val and y not in self.val:
                    self.val[y], self.why["=" + y] = self.val[x], self.why["=" + x] | why
                    if self.up.get(y):
                        self.gates.add(y)
                    new = True
                new = self.arrow(x, y, False, why) or new
            return new
        return self.arrow(a, b, op == "<", why) if want else self.arrow(b, a, op == "<=", why)

    def close(self):
        while True:
            self.gates = {x for x in self.gates if any(y not in self.val for y in self.up[x])}
            if not any([self.push(t, True, frozenset([id_])) for id_, t in self.rules]):
                break
            self.rules = [r for r in self.rules if r[1][0] == "==" or not self.look(r[1])[0]]  # known stays so

    def step(self, s, top=None):
        """the step is taken as gone through; if it can't, by what is known, all stays as it was.  If not even all the
        ?things together tell that it can, the supposition is marked, and what leans on it isn't said"""
        for id_, t in self.s.guards(s):
            if self.look(t)[0] is None:
                if top is None:
                    top = self.fresh()
                    top.rules += [("?" + k, ("name", k)) for k in self.s.things]
                    top.close()
                sure = top.look(t)[0]
                self.push(t, True, frozenset(["supposing " + s["id"]] + ([] if sure else [DOUBT])))
        self.close()
        old, new = dict(self.now), {}
        for g in s["change"]:
            v, w = self.look(self.s.T[g["id"] + "?"])
            if v is None:
                raise Clash([g["id"]])
            key = "%s@%s" % (g["set"], g["id"])
            src = self.node(self.s.T[g["id"]]) if v else old[g["set"]]
            why = frozenset([g["id"]]) | (w if g.get("if") else frozenset())
            new[g["set"]] = key
            if src in self.val:
                self.val[key], self.why["=" + key] = self.val[src], self.why["=" + src] | why
            self.arrow(key, src, False, why)
            self.arrow(src, key, False, why)
        self.now = {**old, **new}
        self.close()


def order(src, shape, exact=True):
    out, o, all_ = {}, Order(src, shape), tuple(sorted(src.things))
    for s in src.steps:
        base, tops = None, {}

        def top(given):
            if given not in tops:
                tops[given] = x = base.fresh()
                x.rules += [("?" + k, ("name", k)) for k in given]
                x.close()
            return tops[given]

        for n in s["need"]:
            t = src.T[n["id"]]
            v, why = o.look(t)
            if v is not None:
                out[n["id"]] = judged("holds" if v else "clash", why)
                continue
            base = base or o.fresh()
            v, why = top(all_).look(t)
            owes = sorted(w[1:] for w in why if w[0] == "?")
            for k in list(owes) if v and len(owes) > 1 and exact else ():  # is each of them really needed?
                less = tuple(x for x in owes if x != k)
                if top(less).look(t)[0]:
                    owes = list(less)
            out[n["id"]] = (
                judged("open", {w for w in why if w[0] != "?"}, ["?" + k for k in owes]) if (v and owes) else SILENT
            )
        o.step(s, tops.get(all_))
    return out


def leans(src):
    """read in the statement: which earlier steps does a step lean on, by what its needs and changes speak of?"""
    said, last, by = {}, {}, {}
    for k, s in enumerate(src.steps):
        sets = {}
        for n in s["need"]:
            sets[n["id"]] = src.T[n["id"]]
        for g in s["change"]:
            sets[g["id"]] = ("and", src.T[g["id"]], src.T[g["id"] + "?"])
        for id_, t in sets.items():
            said[id_] = {j for x in names(t) for j in last.get(x, ())}
        by[k] = {j for id_ in sets for j in said[id_]}
        for g in s["change"]:
            last[g["set"]] = (last.get(g["set"], set()) if g.get("if") else set()) | {k}
    far = {}
    for k in by:
        far[k] = set(by[k]).union(*[far[j] for j in by[k]], set())
    chain = {}
    for k in by:
        chain[k] = max((chain[j] for j in by[k]), key=len, default=[]) + [k]
    return said, by, far, max(chain.values(), key=len)


def left_out(src, shape):
    """found again: take a step's changes away, give every ?thing, and see which needs no longer follow"""

    def follows(skip):
        o, got = Order(src, shape, sorted(src.things)), set()
        for k, s in enumerate(src.steps):
            got |= {n["id"] for n in s["need"] if o.look(src.T[n["id"]])[0]}
            if k != skip:
                try:
                    o.step(s)
                except Clash:
                    return got
        return got

    full, out = follows(None), {}
    for j in range(len(src.steps) - 1):
        for id_ in full - follows(j):
            out.setdefault(id_, set()).add(j)
    return full, out


# ----------------------------------------------------------------------------------------------------------- 2. algebra
class Poly:
    """a sum of terms with exact fractions; a term is a product of letters to fraction powers.  A letter that stands for
    yes or no is its own square.  ("is0", P): P = 0; ("neg", P): P < 0; ("root", P)"""

    __slots__ = ("t", "h")

    def __init__(self, t):
        self.t = {k: v for k, v in t.items() if v}
        self.h = None

    @staticmethod
    def of(v):
        return Poly({(): F(v)})

    @staticmethod
    def gen(g, p=F(1)):
        return Poly({((g, p),): F(1)})

    def key(self):
        if self.h is None:
            self.h = tuple(sorted(self.t.items(), key=repr))
        return self.h

    def __eq__(self, o):
        return isinstance(o, Poly) and self.key() == o.key()

    def __hash__(self):
        return hash(self.key())

    def __repr__(self):
        return "Poly%r" % (self.key(),)

    def __add__(self, o):
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t.get(k, 0) + v
        return Poly(t)

    def __sub__(self, o):
        return self + o * Poly.of(-1)

    def __mul__(self, o):
        t = {}
        for a, x in self.t.items():
            for b, y in o.t.items():
                k = join(a, b)
                t[k] = t.get(k, 0) + x * y
        return tidy(Poly(t))

    def const(self):
        return self.t.get((), F(0)) if set(self.t) <= {()} else None

    def gens(self):
        return {g for k in self.t for g, _ in k}


ONE, NIL = Poly.of(1), Poly.of(0)
LOGIC = set()  # letters of the statement that are yes or no


def logic(g):
    return g in LOGIC or isinstance(g, tuple) and g[0] in ("is0", "neg")


def join(a, b):
    if not a or not b:
        return a or b
    d = dict(a)
    for g, p in b:
        d[g] = F(1) if logic(g) else d.get(g, 0) + p
    return tuple(sorted(((g, p) for g, p in d.items() if p), key=repr))


def root(v, n):
    """the exact n-th root of a fraction, or None"""

    def whole(x):
        lo, hi = 0, 1 << (x.bit_length() // n + 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            lo, hi = (mid, hi) if mid**n <= x else (lo, mid - 1)
        return lo if lo**n == x else None

    if v < 0:
        return None
    a, b = whole(v.numerator), whole(v.denominator)
    return None if a is None or b is None else F(a, b)


def power(p, e):
    if e.denominator == 1 and e >= 0:
        out = ONE
        for _ in range(int(e)):
            out = out * p
        return out
    if len(p.t) == 1:
        ((k, v),) = p.t.items()
        r = root(v, e.denominator)
        rest = Poly({tuple((g, q * e) for g, q in k): r ** e.numerator if r else F(1)})
        return rest if r else tidy(rest, ((("root", Poly.of(v), F(1, e.denominator)), F(e.numerator)),))
    return Poly.gen(("root", p, e))


def tidy(p, more=()):
    """roots of plain numbers: a root as often as it takes to make a whole number again is that number"""
    if not any(isinstance(g, tuple) and g[0] == "root" for g in p.gens()) and not more:
        return p
    out = {}
    for k, v in p.t.items():
        new = []
        for g, q in join(k, more):
            if isinstance(g, tuple) and g[0] == "root" and g[1].const() is not None:
                n = (q * g[2]).numerator // (q * g[2]).denominator  # the whole part
                v *= g[1].const() ** n
                q -= n / g[2]
            if q:
                new.append((g, q))
        k = tuple(new)
        out[k] = out.get(k, 0) + v
    return Poly(out)


class Algebra:
    """the state as polynomials; what is known is put in, letter by letter, until nothing is left to put in"""

    def __init__(self, src):
        self.s, self.x, self.state, self.done = src, {}, {}, {}
        LOGIC.clear()
        LOGIC.update(src.yes)

    def shape(self, shape, given=()):
        src = self.s
        for k, t in src.letters(shape).items():
            self.x[k] = (self.poly(t), frozenset([k]))
        for k in given:
            self.x[k] = (ONE, frozenset(["?" + k]))
        self.facts = [
            ("range of " + k, ("<", ("num", F(0)), ("name", k)), None) for k in src.positive if k not in self.x
        ]
        for k, (lo, hi) in src.range.items():
            if k not in self.x and k not in src.moved:
                self.facts.append(
                    (
                        "range of " + k,
                        ("and", ("<=", ("num", lo), ("name", k)), ("<=", ("name", k), ("num", hi))),
                        None,
                    )
                )
        self.facts += [(f["id"], src.T[f["id"]], None) for f in src.facts]
        self.settle()
        return self

    def poly(self, t):
        """a piece of the statement as a polynomial"""
        op = t[0]
        if op == "num":
            return Poly.of(t[1])
        if op == "yes":
            return ONE if t[1] else NIL
        if op == "name":
            n = t[1]
            if n in self.state:
                return self.state[n][0]
            if n in self.x:
                return self.x[n][0]
            return Poly.of(self.s.num[n]) if n in self.s.num else Poly.gen(n)
        a = [self.poly(x) for x in t[1:]]
        if op == "and":
            out = ONE
            for x in a:
                out = out * x
            return out
        if op == "or":
            out = ONE
            for x in a:
                out = out * (ONE - x)
            return ONE - out
        if op == "not":
            return ONE - a[0]
        if op == "iff":
            return ONE - a[0] - a[1] + Poly.of(2) * a[0] * a[1]
        if op == "+":
            return a[0] + a[1]
        if op == "-":
            return a[0] - a[1]
        if op == "*":
            return a[0] * a[1]
        if op == "/":
            return a[0] * power(a[1], F(-1))
        if op == "**":
            return power(a[0], a[1].const())
        return {"==": self.is0(a[0] - a[1]), "<": self.neg(a[0] - a[1]), "<=": ONE - self.neg(a[1] - a[0])}[op]

    @staticmethod
    def scaled(p, sign):
        v = abs(next(iter(sorted(p.t.items(), key=repr)))[1])
        q = p * Poly.of(1 / v)
        return q * Poly.of(-1) if sign and next(iter(sorted(q.t.items(), key=repr)))[1] < 0 else q

    def is0(self, p):
        c = p.const()
        if c is not None:
            return ONE if c == 0 else NIL
        return Poly.gen(("is0", self.scaled(p, True).key()))

    def neg(self, p):
        c = p.const()
        if c is not None:
            return ONE if c < 0 else NIL
        if len(p.t) == 1:  # one term of letters that are above nought
            ((k, v),) = p.t.items()
            if all(g in self.s.positive for g, _ in k):
                return ONE if v < 0 else NIL
        return Poly.gen(("neg", self.scaled(p, False).key()))

    def redo(self, p):
        """what is known, put into a polynomial; returns it with the reasons"""
        why, out, hit = frozenset(), NIL, False
        for k, v in p.t.items():
            term = Poly.of(v)
            for g, e in k:
                if g in self.x:
                    q, w = self.x[g]
                    why, hit = why | w, True
                    term = term * (q if e == 1 else power(q, e))
                elif isinstance(g, tuple):
                    inner = Poly(dict(g[1])) if g[0] != "root" else g[1]
                    q, w = self.redo(inner)
                    if q.key() != inner.key():
                        why, hit = why | w, True
                        new = self.is0(q) if g[0] == "is0" else self.neg(q) if g[0] == "neg" else power(q, g[2])
                        term = term * (new if g[0] != "root" else power(new, e))
                    else:
                        term = term * Poly.gen(g, e)
                else:
                    term = term * Poly.gen(g, e)
            out = out + term
        return self.redo_all(out, why) if hit else (out, why)

    def redo_all(self, p, why):
        q, w = self.redo(p)
        return q, why | w

    def learn(self, g, v, why):
        """a letter gets its value; if it says `P is nought`, that equation gives another letter its value"""
        self.x[g] = (v, why)
        if isinstance(g, tuple) and g[0] == "is0" and v is ONE:
            p, w = self.redo(Poly(dict(g[1])))
            free = [
                h
                for h in p.gens()
                if not isinstance(h, tuple)
                and not logic(h)
                and len([k for k in p.t if h in dict(k)]) == 1
                and h not in self.x
            ]
            rank = lambda h: list(self.s.Q).index(h)
            for h in sorted(free, key=rank, reverse=True):  # the letter that is worked out last
                ((k, c),) = [(k, c) for k, c in p.t.items() if h in dict(k)]
                e = dict(k)[h]
                rest = [(g_, -q) for g_, q in k if g_ != h]
                above = (
                    lambda g_: g_ in self.s.positive or isinstance(g_, tuple) and g_[0] == "root" and g_[1].const()
                )
                if all(above(g_) for g_, _ in rest) and (e == 1 or h in self.s.positive):
                    others = Poly({a: b for a, b in p.t.items() if a != k})
                    self.x[h] = (power(others * Poly({tuple(rest): F(-1) / c}), 1 / e), why | w)
                    break

    def settle(self):
        """each fact is a polynomial that must be 1; a letter without which it can't be (Boole) gets its value"""
        again = True
        while again:
            again, left = False, []
            for id_, t, p in self.facts:
                q, w = self.redo(p) if p is not None else (None, None)
                if p is None:
                    p0 = self.poly(t)
                    q, w = self.redo(p0)
                    w = w | self.known(t) | {id_}
                else:
                    w = w | self.done[id_]
                c = q.const()
                if c == 1:
                    continue
                if c is not None:
                    raise Clash(sorted(w))
                self.done[id_] = w
                left.append((id_, t, q))
                for g in sorted((g for g in q.gens() if logic(g)), key=repr):
                    if len(q.t) > 60:
                        break
                    if g in self.x:
                        continue
                    for v, no in ((ONE, NIL), (NIL, ONE)):
                        if with_(q, g, no).const() == 0:
                            self.learn(g, v, w)
                            again = True
                            break
            self.facts = left

    def known(self, t):
        """reasons behind the names that already have a value"""
        out = frozenset()
        for n in names(t):
            if n in self.state:
                out |= self.state[n][1]
            elif n in self.x:
                out |= self.x[n][1]
        return out

    def ask(self, t):
        p, w = self.redo(self.poly(t))
        return p, w | self.known(t)

    def step(self, s, suppose=True):
        """the changes as a map: new = old + yes x (to - old).  suppose: the step is taken as gone through"""
        if suppose:
            for id_, t in self.s.guards(s):
                p, w = self.ask(t)
                if p.const() is None:
                    top = copy.copy(self)
                    top.x, top.done, top.facts = dict(self.x), dict(self.done), list(self.facts)
                    for k in self.s.things:
                        top.x.setdefault(k, (ONE, frozenset()))
                    top.settle()
                    sure = top.redo(p)[0].const() == 1
                    self.facts.append((id_ + s["id"], t, p))
                    self.done[id_ + s["id"]] = w | {"supposing " + s["id"]} | (set() if sure else {DOUBT})
            self.settle()
        new = {}
        for g in s["change"]:
            to, w = self.ask(self.s.T[g["id"]])
            on, u = self.ask(self.s.T[g["id"] + "?"])
            old, z = self.state.get(g["set"], (Poly.gen(g["set"] + "@0"), frozenset()))
            p = to if on.const() == 1 else old if on.const() == 0 else old + on * (to - old)
            new[g["set"]] = (p, w | u | z | {g["id"]} if on.const() != 1 else w | u | {g["id"]})
        self.state.update(new)


def with_(p, g, v):
    """the polynomial with one yes-or-no letter set"""
    out = {}
    for k, c in p.t.items():
        if any(h == g for h, _ in k):
            if not v.t:
                continue
            k = tuple(x for x in k if x[0] != g)
        out[k] = out.get(k, 0) + c
    return Poly(out)


def algebra(src, shape):
    out, a = {}, Algebra(src).shape(shape)
    for s in src.steps:
        for n in s["need"]:
            p, w = a.ask(src.T[n["id"]])
            c = p.const()
            if c is not None:
                out[n["id"]] = judged("holds" if c == 1 else "clash", w)
                continue
            owes = sorted(g for g in p.gens() if g in src.things)
            b = copy.copy(a)
            b.x, b.done, b.facts = dict(a.x), dict(a.done), list(a.facts)
            for k in src.things:
                b.x.setdefault(k, (ONE, frozenset(["?" + k])))
            b.settle()
            q, w2 = b.ask(src.T[n["id"]])
            owes = sorted(x for x in w2 | w if x[0] == "?") or ["?" + k for k in owes]
            out[n["id"]] = judged("open", {x for x in w | w2 if x[0] != "?"}, owes) if q.const() == 1 else SILENT
        a.step(s)
    return out


def books(src, shapes=None):
    """each thing that never changes, at each step, for every shape at once: the difference that the step makes, as a
    polynomial that has to vanish (for the clocks: to be a sum of things not below nought).  First from any state
    whatever; if that fails, from the state that really comes in; if that fails, by what the facts say, shape by shape
    """
    out, run, facts = {}, Algebra(src), {}
    low = lambda g: g in src.positive or src.num.get(g, -1) >= 0 or src.range.get(g, (-1,))[0] >= 0
    for k, s in enumerate(src.steps):
        free = Algebra(src)
        free.state = {n: (Poly.gen(n + "@0"), frozenset()) for n in src.state}
        cases = [("any state", free), ("the state that comes in", run)]
        old = [{i["id"]: a.poly(src.T[i["id"]]) for i in src.inv} for _, a in cases]
        for _, a in cases:
            a.step(s, suppose=False)
        for inv in src.inv:
            if k == 0 and inv["form"] != "true":  # the start opens the books
                continue
            got = None
            for (name, a), was in zip(cases, old):
                new = a.poly(src.T[inv["id"]])
                d = a.redo(new - was[inv["id"]])[0]
                if inv["form"] == "true":  # it holds before, so it has to hold after
                    ok = new.const() == 1 or k > 0 and not d.t
                else:
                    ok = (
                        not d.t
                        if inv["form"] == "same"
                        else all(v > 0 and all(low(g) for g, _ in m) for m, v in d.t.items())
                    )
                if ok:
                    got = name
                    break
            if got is None and inv["form"] == "same":
                for sh in shapes or src.shapes:
                    if sh not in facts:
                        facts[sh] = Algebra(src).shape(sh)
                if all(not facts[sh].redo(d)[0].t for sh in facts):
                    got = "by the facts: %s = 0" % " ".join(
                        ("+" if v > 0 else "-") + " ".join(g for g, _ in m) for m, v in d.t.items()
                    )
                LOGIC.clear()
                LOGIC.update(src.yes)
            out.setdefault(inv["id"], []).append((s["id"], got))
    return out


@functools.lru_cache(maxsize=None)
def asked(src, shape, n=1600):
    """for a trip whose steps come about only if their needs are met: the ?things without which some need fails, told by
    trips from which just that one is missing.  {thing: (the joint, does it always fail?)}; None if a need always fails
    """
    out = {}
    for id_, use in tally(src, drawn(src, shape, n)).items():
        full = {ok for gone, ok in use if not gone}
        if full == {False}:
            return None
        for g in src.things if full == {True} else ():  # else it hangs on an amount
            got = {ok for gone, ok in use if gone == (g,)}
            if False in got and not out.get(g, (0, False))[1]:
                out[g] = (id_, True not in got)
    return dict(sorted(out.items()))


def to_the_end(src, shape):
    """no step taken as gone through: the copy as one product; the ?things in it are what the whole hangs on.  Where a
    step comes about only if its needs are met, the END hangs on every need of every step"""
    if src.hangs:
        got = asked(src, shape)
        return {n["id"]: (None if got is None else ["?" + g for g in got], "") for n in src.steps[-1]["need"]}
    a = Algebra(src).shape(shape)
    for s in src.steps[:-1]:
        a.step(s, suppose=False)

    def follows(p, missing=None):
        b = copy.copy(a)
        b.x, b.done, b.facts = dict(a.x), dict(a.done), list(a.facts)
        for g in src.things:
            b.x[g] = (NIL if g == missing else ONE, frozenset())
        try:
            b.settle()
        except Clash:
            return True
        return b.redo(p)[0].const() == 1

    out = {}
    for n in src.steps[-1]["need"]:
        p, _ = a.ask(src.T[n["id"]])
        out[n["id"]] = (sorted("?" + g for g in src.things if not follows(p, g)) if follows(p) else None, show(p))
    return out


def show(p):
    """a polynomial, to be read"""

    def one(g):
        if isinstance(g, tuple):
            return "[%s %s]" % (
                show(Poly(dict(g[1]))) if g[0] != "root" else show(g[1]),
                {"is0": "= 0", "neg": "< 0"}.get(g[0], "root"),
            )
        return "?" + g if g in LOGIC else g

    out = []
    for k, v in sorted(p.t.items(), key=repr):
        term = " ".join(one(g) + ("" if e == 1 else "^%s" % e) for g, e in k)
        out.append(("%s " % v if v != 1 or not term else "") + term)
    return " + ".join(out) or "0"


# ---------------------------------------------------------------------------------------------------------- 3. geometry
class Empty(Exception):
    pass


BITS = 160  # ends are cut to so many bits, always outward


def cut(x, up):
    """a fraction with fewer digits, never on the wrong side"""
    if x.denominator.bit_length() < 2 * BITS and x.numerator.bit_length() < 2 * BITS or not x:
        return x
    s = BITS - x.numerator.bit_length() + x.denominator.bit_length()
    y = x * F(2) ** s
    n = -((-y.numerator) // y.denominator) if up else y.numerator // y.denominator
    return F(n) / F(2) ** s


def near_root(x, n, up):
    """a fraction just below (or above) the n-th root"""
    if x <= 0:
        return F(0)
    s = n * (BITS + (x.denominator.bit_length() - x.numerator.bit_length()) // n + 1)
    y = x * F(2) ** s
    v = y.numerator // y.denominator + (1 if up else 0)
    lo, hi = 0, 1 << (v.bit_length() // n + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        lo, hi = (mid, hi) if mid**n <= v else (lo, mid - 1)
    return F(lo + (1 if up else 0)) / F(2) ** (s // n)


def times(a, b):
    if a[0] >= 0 and b[0] >= 0:
        return cut(a[0] * b[0], False), cut(a[1] * b[1], True)
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return cut(min(c), False), cut(max(c), True)


def over(a, b):
    if b[0] <= 0 <= b[1]:
        return None
    return times(a, (1 / b[1], 1 / b[0]))


def raised(a, e):
    """a box's side to a power; only for sides that don't go below nought, or whole even powers"""
    if a[0] < 0 and e == 2:
        far = max(a[0] ** 2, a[1] ** 2)
        return (F(0) if a[1] >= 0 else a[1] ** 2, cut(far, True))
    if a[0] < 0 or e < 0 and a[0] == 0:
        return None
    if e < 0:
        got = raised(a, -e)
        return 1 / got[1], 1 / got[0]
    lo, hi = a[0] ** e.numerator, a[1] ** e.numerator
    if e.denominator != 1:
        lo, hi = near_root(lo, e.denominator, False), near_root(hi, e.denominator, True)
    return cut(lo, False), cut(hi, True)


class Box:
    """every amount between two exact ends, every yes-or-no yes, no or either; each fact cuts off what can't be"""

    def __init__(self, src, letters=()):
        self.s, self.x, self.said, self.less = src, {k: v for k, v in src.range.items()}, set(), set()
        for k in src.positive:
            self.x[k] = (max(self.x.get(k, (F(0), F(0)))[0], F(1, 10**40)), self.x.get(k, (0, F(10) ** 60))[1])
        self.let = {k: v for k, v in dict(letters).items() if v[0] == "name" and v[1] not in src.num}  # d is `free`
        self.rules = [
            ("iff", ("name", k), t) if src.yesno(t) else ("==", ("name", k), t) for k, t in dict(letters).items()
        ]
        self.rules = [put(t, self.let) for t in self.rules + [src.T[f["id"]] for f in src.facts]]

    def fresh(self):
        b = copy.copy(self)
        b.x, b.rules, b.said, b.less = dict(self.x), list(self.rules), set(self.said), set()
        return b

    def side(self, t):
        """the two ends between which an amount lies"""
        op = t[0]
        if op == "num":
            return t[1], t[1]
        if op == "name":
            n = t[1]
            return (self.s.num[n],) * 2 if n in self.s.num else self.x.get(n, (F(-10) ** 81, F(10) ** 81))
        a, b = self.side(t[1]), self.side(t[2])
        if a is None or b is None:
            return None
        if op == "+":
            return cut(a[0] + b[0], False), cut(a[1] + b[1], True)
        if op == "-":
            return cut(a[0] - b[1], False), cut(a[1] - b[0], True)
        return times(a, b) if op == "*" else over(a, b) if op == "/" else raised(a, b[0])

    def look(self, t, borders=False):
        """yes all over the box, no all over it, or None.  borders: the box was cut along this very border already"""
        op = t[0]
        if op == "yes":
            return t[1]
        if op == "name":
            return self.x.get(t[1])
        if op == "not":
            v = self.look(t[1], borders)
            return None if v is None else not v
        if op in ("and", "or"):
            got = [self.look(x, borders) for x in t[1:]]
            stop = op == "or"
            return stop if stop in got else None if None in got else not stop
        if op == "iff":
            a, b = self.look(t[1], borders), self.look(t[2], borders)
            return None if a is None or b is None else a == b
        if t[1] == t[2]:
            return op != "<"
        if borders and t in self.said:
            return True
        a, b = self.side(t[1]), self.side(t[2])
        if a is None or b is None:
            return None
        if op == "==":
            return False if a[1] < b[0] or b[1] < a[0] else True if a[0] == a[1] == b[0] == b[1] else None
        if a[1] < b[0] or op == "<=" and a[1] <= b[0]:
            return True
        return False if a[0] > b[1] or op == "<" and a[0] >= b[1] else None

    def keep(self, t, side):
        """the amount lies within `side`: what does that leave of the amounts in it?"""
        if side is None:
            return False
        now = self.side(t)
        if now is not None:
            side = max(now[0], side[0]), min(now[1], side[1])
            if side[0] > side[1]:
                raise Empty
            if side == now and t[0] != "name":
                return False
        op = t[0]
        if op == "name":
            if t[1] in self.s.num or t[1] not in self.x:
                return False
            old = self.x[t[1]]
            if side == old:
                return False
            self.x[t[1]] = side
            wide = old[1] - old[0]
            if (side[1] - side[0]) * 1000 < wide * 999:  # tiny gains don't start a new round
                self.less.add(t[1])
                return True
            return False
        if op in ("num",):
            return False
        a, b = self.side(t[1]), self.side(t[2])
        if a is None or b is None:
            return False
        if op == "+":
            return self.keep(t[1], (side[0] - b[1], side[1] - b[0])) | self.keep(
                t[2], (side[0] - a[1], side[1] - a[0])
            )
        if op == "-":
            return self.keep(t[1], (side[0] + b[0], side[1] + b[1])) | self.keep(
                t[2], (a[0] - side[1], a[1] - side[0])
            )
        if op == "*":
            return self.keep(t[1], over(side, b)) | self.keep(t[2], over(side, a))
        if op == "/":
            return self.keep(t[1], times(side, b)) | self.keep(t[2], over(a, side))
        return self.keep(t[1], raised(side, 1 / b[0])) if a[0] >= 0 and b[0] > 0 else False

    def cutoff(self, t, want=True):
        """keep only the part of the box where t is yes (or no); True if that made it smaller"""
        op = t[0]
        v = self.look(t)
        if v is not None:
            if v is not want:
                raise Empty
            if op != "==":
                return False
        if op == "name":
            self.x[t[1]] = want
            self.less.add(t[1])
            return True
        if op == "not":
            return self.cutoff(t[1], not want)
        if op in ("and", "or"):
            if (op == "and") == want:
                return any([self.cutoff(x, want) for x in t[1:]])
            left = [x for x in t[1:] if self.look(x) is None]
            return self.cutoff(left[0], want) if len(left) == 1 else False
        if op == "iff":
            a, b = self.look(t[1]), self.look(t[2])
            return (
                self.cutoff(t[2], a == want)
                if a is not None
                else self.cutoff(t[1], b == want) if b is not None else False
            )
        a, b = self.side(t[1]), self.side(t[2])
        if want or op == "<=":
            self.said |= (
                {t, ("<=", t[1], t[2])} if op == "<" else {t} if want else {("<", t[2], t[1]), ("<=", t[2], t[1])}
            )
        if a is None or b is None:
            return False
        if op == "==":
            return self.keep(t[1], b) | self.keep(t[2], a) if want else False
        big = F(10) ** 90
        if want:
            return self.keep(t[1], (-big, b[1])) | self.keep(t[2], (a[0], big))
        return self.keep(t[2], (-big, a[1])) | self.keep(t[1], (b[0], big))

    def settle(self, rounds=40):
        """fact after fact, until nothing gets smaller; after the first round only facts that speak of what did"""
        now = None
        for _ in range(rounds):
            self.less = set()
            for t in self.rules:
                if now is None or names(t) & now:
                    self.cutoff(t)
            if not self.less:
                break
            self.rules = [t for t in self.rules if t[0] == "==" or not names(t) & self.less or not self.look(t)]
            now = self.less
        return self


class Pieces:
    """the shape's region: the bulk's depth cut into pieces, each a box; cut finer only where it is asked for"""

    def __init__(self, src, shape, given=(), out=()):
        root = Box(src, src.letters(shape))
        root.x.update({k: True for k in given})
        root.x.update({k: False for k in out})
        self.s, self.boxes, self.tips = src, [root.settle()], []
        for v in root.x["depth"]:  # the two ends of the depth alone
            b = root.fresh()
            b.x["depth"] = (v, v)
            self.tips.append(b.settle())

    def split(self, t):
        """every piece on which t isn't settled yet is cut in two along the depth"""
        new = []
        for b in self.boxes:
            if b.look(t, True) is not None:
                new.append(b)
                continue
            lo, hi = b.x["depth"]
            mid = near_root(lo * hi, 2, True) if hi > lo else hi
            for side in ((lo, mid), (mid, hi)) if hi > lo else ((lo, hi),):
                c = b.fresh()
                c.x["depth"] = side
                try:
                    new.append(c.settle())
                except Empty:
                    pass
        self.boxes = new

    def add(self, t):
        """a further condition on the region"""
        for which in ("boxes", "tips"):
            new = []
            for b in getattr(self, which):
                b.rules.append(put(t, b.let))
                try:
                    new.append(b.settle())
                except Empty:
                    pass
            setattr(self, which, new)

    def look(self, t, deep=0):
        t = put(t, self.boxes[0].let)
        for level in range(deep + 1):
            self.level = level
            got = {b.look(t, True) for b in self.boxes}
            if got == {True} or got == {False}:
                return got.pop()
            if got >= {True, False} or level == deep or level == 0 and None in {b.look(t, True) for b in self.tips}:
                return None  # a finer cut of the depth is no help
            self.split(t)


def pinned(b, first=()):
    """a single place in the box that meets every fact (roots to 40 digits), or None: side by side, each amount is set to
    one end, the middle or the other end, each yes-or-no to no or yes"""

    def same(t):
        """a fact at one place: equal means equal to 40 digits"""
        op = t[0]
        if op == "not":
            return not same(t[1])
        if op in ("and", "or"):
            return (all if op == "and" else any)(same(x) for x in t[1:])
        if op == "iff":
            return same(t[1]) == same(t[2])
        if op == "==" and t[1] != t[2]:
            x, y = b.side(t[1]), b.side(t[2])
            far = max(abs(x[0]), abs(y[1]), abs(x[1]))
            return x[0] <= y[1] + far / 10**35 and y[0] <= x[1] + far / 10**35
        v = b.look(t)
        if v is None and op in ("<", "<="):
            return op == "<="  # just on the border
        return bool(v)

    b = b.fresh()
    todo = [k for k in sorted(b.s.fixed, key=lambda k: k not in first) + sorted(b.s.things) if k not in b.let]
    for k in todo:
        if k in b.s.yes:
            if b.x.get(k) is not None:
                continue
            ways = (False, True)
        else:
            lo, hi = b.x.get(k, (F(0), F(1)))
            if hi - lo <= abs(hi) / 10**38:
                continue
            ways = [(v, v) for v in ((lo + hi) / 2, lo, hi)][:: 1 if k in first else -1]
        for v in ways:
            c = b.fresh()
            c.x[k] = v
            try:
                c.settle()
            except Empty:
                continue
            b.x, b.rules, b.said = c.x, c.rules, c.said
            break
        else:
            return None
    return b if all(same(put(b.s.T[f["id"]], b.let)) for f in b.s.facts) else None


def geometry(src, shape, deep=6):
    """a need is a region too.  The shape's region lies wholly in it: holds.  They don't meet: clash.  Its border cuts
    through, along a side that nothing known fixes: open.  Silent where a need speaks of no amount at all"""
    out, state = {}, {}
    all_, met = Pieces(src, shape), Pieces(src, shape, src.things)
    asks = src.things | set(src.letters(shape))
    amount = lambda t: any(n not in asks and n not in src.num for n in names(t)) or any(
        n in src.fixed and n not in src.yes for n in names(t)
    )
    for s in src.steps:
        for n in s["need"]:
            t = put(src.T[n["id"]], state)
            if not amount(src.T[n["id"]]):
                out[n["id"]] = SILENT
                continue
            v = all_.look(t)
            if v is None:
                given = met.look(t, deep)
                v = all_.look(t, met.level if given else deep) if given is not None else None
            out[n["id"]] = judged("holds" if v else "clash") if v is not None else across(src, shape, t, met, given)
        for _, t in src.guards(s):
            t = put(t, state)
            if all_.look(t) is not False:
                all_.add(t)
        new = {}
        for g in s["change"]:
            v = all_.look(put(src.T[g["id"] + "?"], state))
            new[g["set"]] = put(src.T[g["id"]], state) if v else state.get(g["set"], ("name", g["set"]))
        state.update(new)
    return out


def across(src, shape, t, met, given):
    """does the need's border run through the region?  Look for a place on both sides of it"""
    if given:  # with every ?thing there it is met
        owes = []
        for k in sorted(src.things & near(src, t)):  # and which of them does it need?
            p = Pieces(src, shape, src.things - {k}, {k})
            if {b.look(put(t, b.let), True) for b in p.tips} != {True}:
                owes.append("?" + k)
        return judged("open", (), owes) if owes else SILENT
    free = [
        n
        for n in names(t)
        if n not in src.yes and n in src.range and any(b.x[n][0] < b.x[n][1] for b in met.boxes) and n != "depth"
    ]
    seen = {}
    for b in met.tips:
        for want in (True, False):
            if want in seen:
                continue
            c = b.fresh()
            try:
                c.cutoff(put(t, c.let), want)
                c.settle()
            except Empty:
                continue
            c = pinned(c, names(t))
            if c is not None and c.look(put(t, c.let)) is want:
                seen[want] = c
    if set(seen) == {True, False}:
        return judged("open", (), ["an amount: " + ", ".join(sorted(free))])
    return SILENT


def near(src, t):
    """names that share a fact with those of t, and so on, three times over"""
    got = names(t)
    for _ in range(3):
        got = got.union(*[names(src.T[f["id"]]) for f in src.facts if names(src.T[f["id"]]) & (got - set(src.num))])
    return got


def windows(src, most=80):
    """each window in which something was shown to stand, laid over each need, every letter free and every ?thing there:
    for which pairs is there no place in common?  {window: {need: "empty", "meets" or "not settled"}}"""
    wins = [k for k, q in src.Q.items() if "window" in q["words"] and k in src.yes]
    kinds = [k for k, q in src.Q.items() if q["group"] == "letter" and k in src.yes]
    out = {}
    for w in wins:
        roots = []
        for ways in itertools.product((True, False), repeat=len(kinds)):
            b = Box(src)
            b.x.update({k: True for k in src.things})
            b.x.update(dict(zip(kinds, ways)))
            b.x["bits"] = (src.num["bits_body"],) * 2
            b.x[w] = True
            try:
                roots.append(b.settle())
            except Empty:
                pass
        out[w], found = {}, []  # places that were found serve for other needs too
        for n, k in src.need.values():
            t0, got = src.T[n["id"]], "empty"
            if not any(x in src.fixed and x not in src.yes for x in names(t0)) and not names(t0) & {
                "gap",
                "hole",
                "shuts",
            }:
                continue
            for r in roots:
                state = {}
                for s in src.steps[:k]:
                    for g in s["change"]:
                        if r.look(put(src.T[g["id"] + "?"], state)) is not False:
                            state[g["set"]] = put(src.T[g["id"]], state)
                t1 = put(t0, state)
                v = "meets" if any(b.look(t1) for b in found) else meets(r, t1, most, found)
                got = v if v != "empty" else got
                if v == "meets":
                    break
            out[w][n["id"]] = got
    return out


def meets(root, t, most, found):
    """is there a place in the box where t holds?  Boxes are cut in two, the widest side first, until one place is found
    or none is left; if neither, it isn't settled (nothing is called empty that wasn't shown empty)"""
    todo, seen = [root.fresh()], 0
    todo[0].rules.append(t)
    while todo and seen < most:
        b, seen = todo.pop(), seen + 1
        try:
            b.settle()
        except Empty:
            continue
        place = pinned(b)
        if place is not None:
            found.append(place)
            return "meets"
        side = [
            (float((b.x[k][1] - b.x[k][0]) / (abs(b.x[k][1]) + abs(b.x[k][0]))), k)
            for k in ("a", "b", "d", "m", "depth")
            if b.x[k][1] > b.x[k][0]
        ]
        if not side:
            return "not settled"
        k = max(side)[1]
        lo, hi = b.x[k]
        mid = near_root(lo * hi, 2, True) if lo > 0 else (lo + hi) / 2
        for v in ((lo, mid), (mid, hi)):
            c = b.fresh()
            c.x[k] = v
            todo.append(c)
    return "not settled" if todo else "empty"


# ------------------------------------------------------------------------------------------------------- 4. information
HBAR, GRAV = 1.054571817e-34, 6.67430e-11  # two constants of nature (CODATA 2018)


def plain(t, v):
    """a piece of the statement in plain numbers, given the values of its names"""
    op = t[0]
    if op == "name":
        return v[t[1]]
    if op in ("num", "yes"):
        return t[1] if op == "yes" else float(t[1])
    if op in ("and", "or"):
        return (all if op == "and" else any)(plain(x, v) for x in t[1:])
    if op == "not":
        return not plain(t[1], v)
    a, b = plain(t[1], v), plain(t[2], v)
    if op in ("iff", "==", "<", "<="):
        return a == b if op == "iff" or op == "==" else a < b if op == "<" else a <= b
    return a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else a / b if op == "/" else a**b


def spelled(src, t):
    """a yes-or-no that a fact spells out is replaced by what it stands for"""
    says = {
        src.T[f["id"]][1][1]: src.T[f["id"]][2]
        for f in src.facts
        if src.T[f["id"]][0] == "iff" and src.T[f["id"]][1][0] == "name"
    }
    while names(t) & set(says):
        t = put(t, says)
    return t


@functools.lru_cache(maxsize=None)
def list_steps(src, shape):
    """the changes that touch a list, with their `if`s spelled out; the places; what information knows of amounts"""
    places, know = [k for k in src.state if src.Q[k]["unit"] in ("list", "share")] + ["mass_over"], own_amounts(
        src, shape
    )
    steps = [
        [
            (g["set"], src.T[g["id"]], settled(spelled(src, src.T[g["id"] + "?"]), know))
            for g in s["change"]
            if g["set"] in places
        ]
        for s in src.steps
    ]
    return places, steps, know


def settled(t, v):
    """what is left of a condition when all that is known is put in"""
    x = tells(t, v)
    if x is not None:
        return ("yes", x)
    if t[0] == "not":
        return ("not", settled(t[1], v))
    if t[0] in ("and", "or"):
        got = [settled(x, v) for x in t[1:]]
        got = [x for x in got if x[0] != "yes"]
        return got[0] if len(got) == 1 else (t[0], *got)
    return t


def lists(src, shape, missing, obj):
    """the lists alone, from START to END, for one object (a number stands for its list) and some ?things missing:
    [what each place holds before each step], [did the step's own `if`s for the lists come true, or can't it be told]
    """
    places, steps, know = list_steps(src, shape)
    v = {**know, **{k: k not in missing for k in src.things}}
    now, at, went = dict.fromkeys(places, None), [], []
    now["object"] = obj
    for changes in steps:
        at.append(dict(now))
        new, ok = {}, True
        for k, to, if_ in changes:
            on = tells(if_, {**v, **now})
            ok = None if on is None or ok is None else ok and on  # it can't be told: as if it went, and marked
            new[k] = now[k] if on is False else to[1] if to[0] == "num" else now[to[1]]
        now.update(new)
        went.append(ok)
    return at + [dict(now)], went


def gates(src, shape):
    """the ?things that stand in the way of a list anywhere"""
    return sorted(set().union(*[names(if_) & src.things for s in list_steps(src, shape)[1] for _, _, if_ in s]))


def own_room(src, bits, depth):
    """information's own numbers, from the three constants of nature: a hole's size for its bits, its energy, and what
    one bit costs in lanes x clocks x energy (the most that a lane can carry in a time with an energy; Pendry 1983)"""
    c = float(src.num["light"])
    size = (2 * HBAR * GRAV * math.log(2) * bits * depth / (math.pi**2 * c**3)) ** (1 / 3)
    full = 3 * math.pi * c**4 * size**2 / (8 * GRAV * depth)
    bit = 3 * HBAR * math.log(2) ** 2 * bits / (math.pi * full * size / c)
    return size, full, bit


def information(src, shape):
    """is a list still whole?  Told by counting: send several objects through, count how many different lists arrive.
    Every setting of the ?things is tried.  And is there room, and are there lanes, for so many bits?"""
    out, things = {}, gates(src, shape)
    runs = []
    for r in range(len(things) + 1):
        for missing in itertools.combinations(things, r):
            runs.append((missing, [lists(src, shape, missing, o) for o in (1, 2, 3, 5)]))
    places_ = set(runs[0][1][0][0][0])
    know = own_amounts(src, shape)
    for n, k in src.need.values():
        t = src.T[n["id"]]
        said = names(t)
        if said & places_ and said <= places_ | src.things:
            seen = {}
            can = [
                any(all(w[j] is True for _, w in got) for _, got in runs) for j in range(k)
            ]  # steps that can happen
            if any(not can[j] and any(w[j] is None for _, got in runs for _, w in got) for j in range(k)):
                out[n["id"]] = SILENT  # a step hangs on what isn't information's
                continue
            asks = sorted(said & src.things - set(things))
            for missing, got in runs:
                if all(w[j] is not False or not can[j] for _, w in got for j in range(k)):
                    for gone in [()] + [(x,) for x in asks]:
                        have = {x: x not in missing + gone for x in src.things}
                        ok = all(tells(t, {**at[k], **have}) for at, _ in got)
                        seen.setdefault(ok, []).append(missing + gone)
            if set(seen) == {True, False}:
                out[n["id"]] = judged("open", (), sorted("?" + m[0] for m in seen[False] if len(m) == 1))
            else:
                out[n["id"]] = judged(
                    "holds" if True in seen else "clash", (), (), "%d settings x 4 objects" % len(runs)
                )
        elif said & {"q", "T_out", "lump"}:
            a, b = (tells(t, {**know, **dict.fromkeys(src.things, have)}) for have in (True, False))
            out[n["id"]] = (
                SILENT
                if a is None
                else (
                    judged("holds" if a else "clash")
                    if a == b
                    else (
                        judged("open", (), sorted("?" + x for x in said & src.things)) if a and b is False else SILENT
                    )
                )
            )
        else:
            out[n["id"]] = SILENT
    return out


def own_amounts(src, shape):
    """lines, lanes, the least time to run out, and what part of its own room a part of the README takes; each between
    two ends, for all depths: each goes as one power of the depth, so what is so at both ends is so between them.
    Known too: the shape's letters, and that a letter set equal to an amount is that amount"""
    let, ends = src.letters(shape), {}
    num = {k: float(v) for k, v in src.num.items()}
    know = {**num, **{k: v[1] for k, v in let.items() if v[0] == "yes"}}
    for k, v in let.items():
        if names(v) <= set(num) and v[0] != "yes" and k != "bits":
            know[k] = plain(v, num)
        elif v[0] == "name" and v[1] not in num:
            know[k] = ("is", v[1])
    if not {"a", "b", "e", "gather", "charge"} <= set(know):
        return know
    for end in ("depth_lo", "depth_hi"):
        size, _, bit = own_room(src, num["bits_body"], num[end])
        q = num["mix"] * num["K_lines"] * know["b"] * know["a"] ** 2 * size**2 / num[end]
        most = (
            q * max(1, num.get("K_kinds_lo", 1), num.get("K_kinds_hi", 1))
            if know["charge"]
            else (num["K_tracks"] * know["a"] ** 2)
        )
        least = bit * num["bits_body"] / (most * know["e"]) if most else math.inf
        ends.setdefault("q", []).append(q)
        ends.setdefault("T_out", []).append(least if know["gather"] else 0.0)
        ends.setdefault("lump", []).append(num["K_cross"] / least if not know["gather"] else 1.0)
    know["q"] = (min(ends["q"]), max(ends["q"]))
    know["T_out"] = (min(ends["T_out"]), math.inf) if know["gather"] else (0.0, 0.0)  # a least time: at least so
    know["lump"] = (1.0, 1.0) if know["gather"] else (0.0, max(ends["lump"]))
    return know


def tells(t, v):
    """yes, no, or None where information has no number of its own"""
    op = t[0]
    if op == "yes":
        return t[1]
    if op == "name":
        x = v.get(t[1])
        return x if isinstance(x, bool) else None
    if op == "not":
        x = tells(t[1], v)
        return None if x is None else not x
    if op in ("and", "or"):
        got, stop = [tells(x, v) for x in t[1:]], op == "or"
        return stop if stop in got else None if None in got else not stop
    if op == "iff":
        a, b = tells(t[1], v), tells(t[2], v)
        return None if a is None or b is None else a == b
    same = [v.get(x[1]) if x[0] == "name" else None for x in t[1:]]
    if ("is", t[2][1:][0]) == same[0] or ("is", t[1][1:][0]) == same[1]:
        return op != "<"
    a, b = between(t[1], v), between(t[2], v)
    if a is None or b is None:
        return None
    if op == "==":
        return True if a[0] == a[1] == b[0] == b[1] else False if a[1] < b[0] or b[1] < a[0] else None
    if a[1] < b[0] or op == "<=" and a[1] <= b[0]:
        return True
    return False if a[0] > b[1] or op == "<" and a[0] >= b[1] else None


def between(t, v):
    """the two ends of an amount, or None; only for amounts that aren't below nought"""
    if t[0] == "num":
        return (float(t[1]),) * 2
    if t[0] == "name":
        x = v.get(t[1])
        return (
            x
            if isinstance(x, tuple) and x[0] != "is"
            else None if x is None or isinstance(x, (bool, tuple)) else (x, x)
        )
    a, b = between(t[1], v), between(t[2], v)
    if a is None or b is None or min(a[0], b[0]) < 0 or t[0] in ("-", "/"):
        return None
    return (
        (a[0] + b[0], a[1] + b[1])
        if t[0] == "+"
        else (a[0] * b[0], a[1] * b[1]) if t[0] == "*" else (a[0] ** b[0], a[1] ** b[0])
    )


def places(src, shape):
    """where the README's list is after each step, if every ?thing is there: read off by counting different lists"""
    at = [lists(src, shape, (), o)[0] for o in (1, 2, 3, 5)]
    rows = []
    for k, s in enumerate(src.steps):
        held = [p for p in at[0][0] if src.Q[p]["unit"] == "list" and len({x[k + 1][p] for x in at}) == 4]
        rows.append((s["id"], held))
    return rows


# -------------------------------------------------------------------------------------------------------- 5. statistics
NEAR = 1e-9  # equal, in plain numbers


def code(t):
    """a piece of the statement as fast plain arithmetic"""
    op = t[0]
    if op == "name":
        return "v[%r]" % t[1]
    if op == "num":
        return repr(float(t[1]))
    if op == "yes":
        return repr(t[1])
    if op == "not":
        return "(not %s)" % code(t[1])
    if op in ("and", "or"):
        return "(" + (" %s " % op).join(code(x) for x in t[1:]) + ")"
    a, b = code(t[1]), code(t[2])
    if op == "iff":
        return "(%s == %s)" % (a, b)
    if op in ("==", "<", "<="):
        return "%s(%s, %s)" % ({"==": "eq", "<": "lt", "<=": "le"}[op], a, b)
    return "(%s %s %s)" % (a, op, b)


def may(t, want, known):
    """can it still come out so, whatever the amounts are that aren't drawn yet?"""
    if names(t) <= known:
        return code(t) if want else "(not %s)" % code(t)
    op = t[0]
    if op == "not":
        return may(t[1], not want, known)
    if op in ("and", "or"):
        parts = [may(x, want, known) for x in t[1:]]
        if (op == "and") == want:
            parts = [x for x in parts if x != "True"]
            return "(" + " and ".join(parts) + ")" if parts else "True"
        return "True" if "True" in parts else "(" + " or ".join(parts) + ")"
    if op == "iff":
        both = ["(%s and %s)" % (may(t[1], x, known), may(t[2], x == want, known)) for x in (True, False)]
        return "True" if "(True and True)" in both else "(%s or %s)" % tuple(both)
    return "True"


def eq(a, b):
    return abs(a - b) <= NEAR * max(abs(a), abs(b))


def lt(a, b):
    return a < b and not eq(a, b)


def le(a, b):
    return a < b or eq(a, b)


def made(expr):
    return eval("lambda v: " + expr, {"eq": eq, "lt": lt, "le": le, "__builtins__": {}})  # our own file's words


def atoms(t):
    if t[0] in ("==", "<", "<="):
        return [t]
    return [] if t[0] in ("name", "num", "yes") else [a for x in t[1:] for a in atoms(x)]


def solved(t, x):
    """a comparison solved for x by undoing one operation after the other: the value of x at which its two sides meet"""
    a, b = (t[1], t[2]) if x in names(t[1]) else (t[2], t[1])
    if x in names(b):
        return None
    while a != ("name", x):
        op, p, q = a
        left = x in names(p)
        if left and x in names(q):
            return None
        if op == "**":
            a, b = p, ("**", b, ("/", ("num", F(1)), q))
        elif op == "+":
            a, b = (p, ("-", b, q)) if left else (q, ("-", b, p))
        elif op == "-":
            a, b = (p, ("+", b, q)) if left else (q, ("-", p, b))
        elif op == "*":
            a, b = (p, ("/", b, q)) if left else (q, ("/", b, p))
        else:
            a, b = (p, ("*", b, q)) if left else (q, ("/", p, b))
    return made(code(b))


class Trips:
    """trips drawn at random from all that the facts allow: the depth, each ?thing there or not, each loose amount
    anywhere in what is left for it.  Amounts are drawn one after the other; if one finds no room,
    it is drawn earlier next time"""

    def __init__(self, src, shape, seed=829, leave=()):
        self.s, self.rng = src, random.Random(seed)
        self.num, self.range = {k: float(v) for k, v in src.num.items()}, src.range
        let = src.letters(shape)
        self.facts = {f["id"]: src.T[f["id"]] for f in src.facts if f["id"] not in leave}
        self.let = {k: made(code(t)) for k, t in let.items()}
        self.need_of = {k: names(t) - set(src.num) for k, t in let.items()}
        self.border = [
            a for n, _ in src.need.values() for a in atoms(src.T[n["id"]]) if not names(a) & set(src.state)
        ]
        self.order = self.by_facts([k for k in src.fixed if k not in let and k != "depth"])
        start = src.steps[0]["id"] + "."  # a line of START can't be left out: it is changed
        to = lambda g: "(%s) + 1" % code(src.T[g["id"]]) if g["id"] in leave else code(src.T[g["id"]])
        self.steps = [
            (
                [
                    (g["id"], g["set"], made(to(g)), made(code(src.T[g["id"] + "?"])), bool(g.get("if")))
                    for g in s["change"]
                    if g["id"] not in leave or g["id"].startswith(start)
                ],
                s,
            )
            for s in src.steps
        ]
        self.needs = [[(n["id"], made(code(src.T[n["id"]]))) for n in s["need"]] for s in src.steps]
        self.plan()

    def by_facts(self, left):
        """the turn in which amounts are drawn: first what a fact pins down once the rest of it is known"""
        got, order = set(self.num) | self.s.things | {"depth", "bits"}, []
        equal = {
            i: {x for a in atoms(t) if a[0] == "==" for x in names(a)} | (names(t[1]) if t[0] == "iff" else set())
            for i, t in self.facts.items()
        }
        while left:
            got |= {k for k, n in self.need_of.items() if n <= got}
            lacks = {i: names(t) - got for i, t in self.facts.items()}
            pinned_ = [x for x in left if any(lacks[i] == {x} and x in equal[i] for i in lacks)]
            ready = [x for x in left if all(lacks[i] <= {x} for i in lacks if x in lacks[i])]
            x = (pinned_ or ready or [min(left, key=lambda x: sum(x in n for n in lacks.values()))])[0]
            order.append(x)
            left = [y for y in left if y != x]
            got.add(x)
        return order

    def plan(self):
        """which facts speak when each amount is drawn"""
        got, self.todo = set(self.num) | self.s.things | {"depth", "bits"}, []
        left, waiting = dict(self.facts), dict(self.let)

        def letters_next():
            more = []
            while True:
                ready = [k for k in waiting if self.need_of[k] <= got]
                if not ready:
                    return more
                for k in ready:
                    more.append((k, waiting.pop(k)))
                    got.add(k)

        self.first = letters_next()
        for x in self.order:
            before = set(got)
            got.add(x)
            here = {i: t for i, t in left.items() if x in names(t)}
            pts = [
                p
                for a in [a for t in here.values() for a in atoms(t)] + self.border  # cut at the needs' own
                if x in names(a) and names(a) <= got
                for p in [solved(a, x)]
                if p
            ]  # borders too
            tests = [c for c in (may(t, True, got) for t in here.values()) if c != "True"]
            more = letters_next()
            late = [
                c
                for c in (may(t, True, got) for t in left.values() if names(t) & {k for k, _ in more})
                if c != "True"
            ]
            speak = (
                set().union(
                    *[names(t) for t in here.values()],
                    *[names(t) for t in left.values() if names(t) & {k for k, _ in more}],
                    set()
                )
                & before
            )
            left = {i: t for i, t in left.items() if not names(t) <= got}
            self.todo.append((x, [made(c) for c in tests], pts, more, [made(c) for c in late], speak))

    def draw(self, have, depth):
        """one trip's amounts; None if some amount finds no room (then the order is mended)"""
        rng, v = self.rng, {**self.num, **have, "depth": depth}
        v.update({k: float(rng.randint(1, 10**9)) for k in self.s.state if k not in self.s.moved})  # the object
        for k, f in self.first:
            v[k] = f(v)
        for x, facts, pts, more, late, speak in self.todo:
            if x in self.s.yes:
                ways = [True, False]
                rng.shuffle(ways)
            else:
                lo, hi = (float(z) for z in self.range[x])
                at = {lo, hi}
                for p in pts:
                    try:
                        z = p(v)
                    except (ZeroDivisionError, OverflowError, TypeError):
                        continue
                    if not isinstance(z, complex) and lo <= z <= hi:
                        at.add(z)
                at, between = sorted(at), []
                for a, b in zip(at, at[1:]):
                    a0 = a if a > 0 else b * 1e-6 if b > 0 and a == 0 else None
                    between.append(
                        a + (b - a) * rng.random()
                        if a0 is None or b / a0 < 1e3 or rng.random() < 0.3
                        else a0 * (b / a0) ** rng.random()
                    )
                ways = between + at
                rng.shuffle(ways)
                if x in self.s.positive:
                    ways = [z for z in ways if z > 0]
            for z in ways:
                v[x] = z
                if all(f(v) for f in facts):
                    break
            else:
                self.mend(x, speak)
                return None
            for k, f in more:
                v[k] = f(v)
            if not all(f(v) for f in late):
                self.mend(x, speak)
                return None
        return v

    def mend(self, x, speak):
        """x found no room: it goes before the last of the others that the same facts speak of"""
        i = self.order.index(x)
        others = [j for j, y in enumerate(self.order[:i]) if y in speak]
        if not others:
            raise Clash(["no room for " + str(x)])
        self.order.insert(others[-1], self.order.pop(i))
        self.plan()

    def trip(self, have, depth, tries=400):
        """a whole trip: [need: met?] and which `if`s came true"""
        for _ in range(tries):
            v = self.draw(have, depth)
            if v is not None:
                break
        else:
            raise Clash(["no trip found"])
        met, went = {}, []
        for (changes, s), needs in zip(self.steps, self.needs):
            for id_, f in needs:
                met[id_] = f(v)
            new, ok = {}, {}
            for id_, k, to, on, guarded in changes:
                yes = on(v)
                if guarded:
                    ok[id_] = yes
                if yes:
                    new[k] = to(v)
            v = {**v, **new}
            went.append(ok)
        return met, went, v


def drawn(src, shape, n=700, seed=829, leave=(), trips=None):
    """n trips: all ?things there, each one missing in turn, and any missing at random"""
    t = trips or Trips(src, shape, seed, leave)
    lo, hi = float(src.num["depth_lo"]), float(src.num["depth_hi"])
    things, out = sorted(src.things), []
    for i in range(n):
        depth = (lo, hi)[i] if i < 2 else lo * (hi / lo) ** t.rng.random()
        kind = i % 4
        gone = (
            ()
            if kind < 1
            else (things[(i // 4) % len(things)],) if kind < 3 else tuple(k for k in things if t.rng.random() < 0.08)
        )
        out.append((gone, *t.trip({k: k not in gone for k in things}, depth)))
    return out


def tally(src, rows):
    """of the trips in which the steps before went through: how many met the need?"""
    can = [{i for _, _, went, _ in rows for i, ok in went[k].items() if ok} for k in range(len(src.steps))]
    upto = []
    for _, _, went, _ in rows:
        k = 0
        while k < len(went) and all(ok or i not in can[k] for i, ok in went[k].items()):
            k += 1
        upto.append(k)
    out = {}
    for n, k in src.need.values():
        use = [(gone, met[n["id"]]) for (gone, met, _, _), u in zip(rows, upto) if u >= k]
        out[n["id"]] = use
    return out


def statistics(src, shape, n=3000, trips=None):
    out = {}
    for id_, use in tally(src, drawn(src, shape, n, trips=trips)).items():
        yes, note = sum(ok for _, ok in use), "%d of %d" % (sum(ok for _, ok in use), len(use))
        if not use:
            out[id_] = SILENT
        elif yes in (0, len(use)):
            out[id_] = judged("holds" if yes else "clash", (), (), note)
        else:
            full = {ok for gone, ok in use if not gone}
            owes = sorted({"?" + gone[0] for gone, ok in use if len(gone) == 1 and not ok}) if full == {True} else []
            out[id_] = judged("open", (), owes or ["an amount"], note)
    return out


# -------------------------------------------------------------------------------------------------------------- 6. Lean
HEAD = """/- WarpChain.lean -- made by lang_829.py from warp_chain.json (md5 %s); don't edit it, run the program again.
The warp chain (item 829) for Lean 4, core only: the state is a record, each step a function on it, the numbers are
fractions, each fact a line of `Facts`, each shape a line of settings, each need a `def`, each joint a theorem.
R is any ordered field: so what is proved holds for the real numbers, roots and all.
A theorem here says that the joints fit as written.  An estimate in the statement stays an estimate. -/
set_option linter.unusedVariables false
set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false
set_option maxHeartbeats 1000000
open Classical
namespace WarpChain
variable {R : Type} [Lean.Grind.Field R] [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R]
  [Lean.Grind.OrderedRing R]
"""
ROOTS = """
theorem up2 (a b : R) (hb : 0 ≤ b) (h : a ^ 2 ≤ b ^ 2) : a ≤ b := by
  apply Classical.byContradiction; intro h1
  have h2 : 0 < a - b := by grind
  have h3 := Lean.Grind.OrderedRing.mul_pos h2 h2
  have h4 := Lean.Grind.OrderedRing.mul_nonneg hb (show 0 ≤ a - b by grind)
  grind
theorem up3 (a b : R) (hb : 0 ≤ b) (h : a ^ 3 ≤ b ^ 3) : a ≤ b := by
  apply Classical.byContradiction; intro h1
  have h2 : 0 < a - b := by grind
  have h3 := Lean.Grind.OrderedRing.mul_pos h2 h2
  have h4 := Lean.Grind.OrderedRing.mul_pos h3 h2
  have h5 := Lean.Grind.OrderedRing.mul_nonneg hb hb
  have h6 := Lean.Grind.OrderedRing.mul_nonneg h5 (show 0 ≤ a - b by grind)
  have h7 := Lean.Grind.OrderedRing.mul_nonneg hb (show 0 ≤ (a - b) * (a - b) by grind)
  grind
theorem cancel {a b c : R} (hc : 0 < c) (h : (a - b) * c = 0) : a = b := by
  apply Classical.byContradiction; intro no
  have := Lean.Grind.Field.mul_inv_cancel (show a - b ≠ 0 by grind)
  grind
theorem times_pos {a b c : R} (h : a < b) (hc : 0 < c) : 0 < (b - a) * c :=
  Lean.Grind.OrderedRing.mul_pos (by grind) hc
theorem times_nonneg {a b c d : R} (h : a ≤ b) (h2 : c ≤ d) : 0 ≤ (b - a) * (d - c) :=
  Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)
"""


class Lean:
    """the statement as a Lean file"""

    def __init__(self, src):
        self.s = src

    def fraction(self, v):
        v = F(v)
        top = str(v.numerator) if v >= 0 else "(-%d)" % -v.numerator
        return top if v.denominator == 1 else "(%s / %d)" % (top, v.denominator)

    def say(self, t):
        """a piece of the statement in Lean's words"""
        op = t[0]
        if op == "num":
            return self.fraction(t[1])
        if op == "yes":
            return "True" if t[1] else "False"
        if op == "name":
            n = t[1]
            return n if n in self.s.num else ("t." if n in self.s.things else "s." if n in self.s.state else "x.") + n
        if op == "not":
            return "¬ %s" % self.say(t[1])
        if op in ("and", "or"):
            return "(" + (" ∧ " if op == "and" else " ∨ ").join(self.say(x) for x in t[1:]) + ")"
        if op == "**":
            if t[2][0] != "num" or t[2][1].denominator != 1 or t[2][1] < 0:
                raise ValueError("a root")
            return "%s ^ %d" % (self.say(t[1]), t[2][1])
        if op == "-" and t[1] == ("num", F(0)):
            return "(-%s)" % self.say(t[2])
        sign = {"iff": "↔", "==": "=", "<": "<", "<=": "≤"}.get(op, op)
        return "(%s %s %s)" % (self.say(t[1]), sign, self.say(t[2]))

    def frame(self):
        """numbers, record, facts, steps, needs"""
        s, say = self.s, self.say
        out = [HEAD % hashlib.md5(json.dumps(s.c, sort_keys=True).encode()).hexdigest()]
        out += ["/-! ## The numbers -/"] + [
            "@[reducible] def %s : R := %s" % (k, self.fraction(v)) for k, v in s.num.items()
        ]
        kinds = lambda names_: " ".join(k for k in names_)
        rows = lambda ks, kind: (
            [] if not ks else ["  (%s : %s)" % (" ".join(ks[i : i + 12]), kind) for i in range(0, len(ks), 12)]
        )
        out += [
            "",
            "/-! ## The list -/",
            "/-- sizes, letters, and what is worked out from them -/",
            "structure Amounts (R : Type) where",
        ]
        out += rows([k for k in s.fixed if k not in s.yes], "R") + rows([k for k in s.fixed if k in s.yes], "Prop")
        out += ["/-- the things nobody has yet -/", "structure Things where"] + rows(sorted(s.things), "Prop")
        out += ["/-- what may change on the way -/", "structure State (R : Type) where"] + rows(s.state, "R")
        out += ["", "/-! ## The facts -/", "structure Facts (t : Things) (x : Amounts R) : Prop where"]
        for k, (lo, hi) in s.range.items():
            if k in s.fixed:
                out.append("  of_%s : %s ≤ x.%s ∧ x.%s ≤ %s" % (k, self.fraction(lo), k, k, self.fraction(hi)))
        out += ["  above_%s : 0 < x.%s" % (k, k) for k in sorted(s.positive)]
        out += ["  %s : %s" % (f["id"], say(s.T[f["id"]])) for f in s.facts]
        out += ["", "/-! ## The steps: what is named gets its new value, all else stays as it was -/"]
        for st in s.steps:
            out += self.step(st)
        out += [
            "",
            "/-- the state before each step, from START on -/",
            "noncomputable def at0 (t : Things) (x : Amounts R) (s : State R) : State R := s",
        ]
        for k, st in enumerate(s.steps):
            out.append(
                "noncomputable def at%d (t : Things) (x : Amounts R) (s : State R) : State R := %s t x (at%d t x s)"
                % (k + 1, st["id"], k)
            )
        out += ["/-- what is so before START -/", "structure Begin (s : State R) : Prop where"]
        out += [
            "  of_%s : %s ≤ s.%s ∧ s.%s ≤ %s" % (k, self.fraction(lo), k, k, self.fraction(hi))
            for k, (lo, hi) in s.range.items()
            if k in s.state
        ]
        out += ["", "/-! ## The needs -/"]
        for n, k in s.need.values():
            out.append("/-- %s -/" % n["words"].replace("-/", "- /"))
            out.append(
                "def %s (t : Things) (x : Amounts R) (s : State R) : Prop :=\n  %s"
                % (lid(n["id"]), say(s.T[n["id"]]))
            )
        return out + (self.trip() if s.hangs else [])

    def trip(self):
        """a step comes about only if all that it needs is met; else the trip ends there.  And there is no short cut"""
        s, who = self.s, "(t : Things) (x : Amounts R) (s : State R)"
        last = len(s.steps) - 1
        out = ["", "/-! ## The trip: a step comes about only if all that it needs is met; else the trip ends there -/"]
        for st in s.steps[1:]:
            out.append("/-- all that %s needs -/" % st["id"])
            out.append(
                "def %s_needs %s : Prop :=\n  %s"
                % (st["id"], who, " ∧ ".join("%s t x s" % lid(n["id"]) for n in st["need"]))
            )
        out += [
            "noncomputable def only_if {S : Type} (need : S → Prop) (step : S → S) : Option S → Option S",
            "  | none => none",
            "  | some s => if need s then some (step s) else none",
            "noncomputable def trip0 %s : Option (State R) := some (S00 t x s)" % who,
        ]
        out += [
            "noncomputable def trip%d %s : Option (State R) := only_if (%s_needs t x) (%s t x) (trip%d t x s)"
            % (k, who, s.steps[k]["id"], s.steps[k]["id"], k - 1)
            for k in range(1, last)
        ]
        out += [
            "/-- the trip arrives: every step has come about, and the END is as it is asked for -/",
            "def Arrives %s : Prop := ∃ s1, trip%d t x s = some s1 ∧ %s_needs t x s1"
            % (who, last - 1, s.steps[-1]["id"]),
            "theorem came {S : Type} {need : S → Prop} {step : S → S} {s : S} (h : need s) :"
            " only_if need step (some s) = some (step s) := by",
            "  simp [only_if, h]",
            "theorem came_from {S : Type} {need : S → Prop} {step : S → S} {o : Option S} {s1 : S}"
            " (h : only_if need step o = some s1) : ∃ s, o = some s ∧ need s ∧ step s = s1 := by",
            "  cases o with",
            "  | none => simp [only_if] at h",
            "  | some s =>",
            "    by_cases n : need s",
            "    · simp [only_if, n] at h; exact ⟨s, rfl, n, h⟩",
            "    · simp [only_if, n] at h",
            "/-- no short cut, in any shape: a trip that arrives has met every need of every step -/",
            "theorem no_short_cut %s (h : Arrives t x s) :" % who,
            "    %s := by"
            % " ∧ ".join("%s_needs t x (at%d t x s)" % (s.steps[k]["id"], k) for k in range(1, last + 1)),
            "  obtain ⟨s%d, h%d, e⟩ := h" % (last - 1, last - 1),
        ]
        out += [
            "  obtain ⟨s%d, h%d, n%d, r%d⟩ := came_from h%d" % (k - 1, k - 1, k, k, k)
            for k in range(last - 1, 0, -1)
        ]
        out += ["  have r0 : S00 t x s = s0 := Option.some.inj h0"] + ["  subst r%d" % k for k in range(last)]
        return out + ["  exact ⟨%s, e⟩" % ", ".join("n%d" % k for k in range(1, last))]

    def step(self, st):
        """a step as a function"""
        s, say, out, ifs = self.s, self.say, [], {}
        for g in st["change"]:
            if g.get("if") and g["if"] not in ifs:
                ifs[g["if"]] = "%s_if%d" % (st["id"], len(ifs) + 1)
                out.append(
                    "def %s (t : Things) (x : Amounts R) (s : State R) : Prop :=\n  %s"
                    % (ifs[g["if"]], say(s.T[g["id"] + "?"]))
                )
        sets = [
            "%s := %s"
            % (
                g["set"],
                (
                    ("if %s t x s then %s else s.%s" % (ifs[g["if"]], say(s.T[g["id"]]), g["set"]))
                    if g.get("if")
                    else say(s.T[g["id"]])
                ),
            )
            for g in st["change"]
        ]
        out.append("/-- %s -/" % st["words"].replace("-/", "- /"))
        body = "{ s with\n  %s }" % ",\n  ".join(sets) if sets else "s"
        out.append(
            "noncomputable def %s (t : Things) (x : Amounts R) (s : State R) : State R := %s" % (st["id"], body)
        )
        self.ifs = getattr(self, "ifs", {})
        self.ifs[st["id"]] = ifs
        return out

    def books(self):
        """what never changes, at each step, from any state whatever"""
        s, out = self.s, ["", "/-! ## What never changes, step by step, from any state -/"]
        known = {(k, st): why for k, v in books(s).items() for st, why in v}
        for inv in s.inv:
            t, k0 = s.T[inv["id"]], 0 if inv["form"] == "true" else 1
            kind = "Prop" if inv["form"] == "true" else "R"
            out.append(
                "def %s (t : Things) (x : Amounts R) (s : State R) : %s := %s" % (inv["id"], kind, self.say(t))
            )
            for st in s.steps[k0:]:
                now, new = "%s t x s" % inv["id"], "%s t x (%s t x s)" % (inv["id"], st["id"])
                if inv["form"] == "true":
                    claim = "(h : %s) : %s" % (now, new) if st is not s.steps[0] else ": %s" % new
                else:
                    claim = ": %s %s %s" % (now, "=" if inv["form"] == "same" else "≤", new)
                extra = ""
                if inv["form"] == "same" and {g["set"] for g in st["change"]} & names(t) and self.sets_anew(st, t):
                    extra = "(h0 : %s) " % " ∧ ".join("s.%s = 0" % n for n in sorted(names(t)))
                use = "" if inv["form"] != "never falls" else "(F : Facts t x) "
                why = known.get((inv["id"], st["id"])) or ""
                if why.startswith("by the facts"):
                    out += self.by_facts(inv, st, re.findall(r"[-+](\w+)", why))
                    continue
                low = (
                    "".join(
                        "  have := F.of_%s\n" % n
                        for g in st["change"]
                        if g["set"] in names(t)
                        for n in sorted(names(s.T[g["id"]]) - s_names(s))
                    )
                    if use
                    else ""
                )
                nums = [n for g in st["change"] if g["set"] in names(t) for n in names(s.T[g["id"]]) if n in s.num]
                out.append(
                    "theorem %s_%s (t : Things) (x : Amounts R) (s : State R) %s%s%s := by\n%s  simp only [%s] at *"
                    "\n  try grind"
                    % (
                        inv["id"],
                        st["id"],
                        use,
                        extra,
                        claim,
                        low,
                        ", ".join([inv["id"], st["id"]] + sorted(set(nums))),
                    )
                )
        return out

    def by_facts(self, inv, st, said):
        """a sum that only stays the same because two amounts are equal: that is shown first"""
        s = self.s
        amount = lambda f: names(s.T[f]) & set(s.fixed) - s.yes
        near_ = [f["id"] for f in s.facts if amount(f["id"]) & set(said) and s.T[f["id"]][0] != "iff"]
        near_ = [f for f in near_ if any(a[0] == "==" and names(a) & set(said) for a in atoms(s.T[f]))]
        span = set().union(*map(amount, near_))
        near_ += [f["id"] for f in s.facts if amount(f["id"]) and amount(f["id"]) <= span and f["id"] not in near_]
        above = sorted(span & s.positive)
        a, b = said if len(said) == 2 else (said[0], None)
        times = " * ".join("x." + y for y in above)
        out = [
            "theorem %s_%s (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) :"
            " %s t x s = %s t x (%s t x s) := by" % (inv["id"], st["id"], inv["id"], inv["id"], st["id"])
        ]
        out += ["  have := F.%s" % f for f in near_] + ["  have h_%s := F.above_%s" % (y, y) for y in above]
        term = "h_" + above[0]
        for y in above[1:]:
            term = "(Lean.Grind.OrderedRing.mul_pos %s h_%s)" % (term, y)
        out += ["  have p : 0 < %s := %s" % (times, term)]
        nums = sorted(set().union(*[names(s.T[f]) for f in near_]) & set(s.num))
        out += [
            "  have key : x.%s = x.%s := " "by" % (a, b),
            "    apply cancel p",
            "    simp only [%s] at *" % ", ".join(nums),
            "    grind",
            "  simp only [%s, %s]" % (inv["id"], st["id"]),
            "  grind",
        ]
        return out

    def sets_anew(self, st, t):
        """does the step give what t speaks of a value that forgets the old one?  Then nothing may have been there"""
        got = [g for g in st["change"] if g["set"] in names(t)]
        return all(not names(self.s.T[g["id"]]) & set(self.s.state) for g in got)


def powers(s):
    """facts of the kind x ^ n = ...: there the two ends of x are proved first, from the ends that geometry gives"""
    out = {}
    for f in s.facts:
        for a in atoms(s.T[f["id"]]) if s.T[f["id"]][0] in ("==", "and") else ():
            if a[0] == "==" and a[1][0] == "**" and a[1][1][0] == "name" and a[1][2][1] in (2, 3):
                out[a[1][1][1]] = (f["id"], int(a[1][2][1]))
    return out


def short(v, up):
    """six digits, on the safe side"""
    e = 6 - len(str(int(v))) if v >= 1 else 6 + int(-math.log10(v))
    y = v * F(10) ** e
    return F(int(y) + (1 if up else 0)) / F(10) ** e


def lean_shape(lean, shape, told, hints):
    """the shape's settings, the steps that go through, and a theorem for each joint; told: which way to try each"""
    s, say, sh = lean.s, lean.say, shape
    out = [
        "",
        "/-! ## The shape %s: %s -/" % (sh, s.shapes[sh]["name"]),
        "structure %s (x : Amounts R) : Prop where" % sh,
    ]
    let = s.letters(sh)
    parts = {k for k, v in let.items() if v[0] == "/" and names(v[2]) - set(s.num)}  # w = A / B: w B = A
    for k, v in let.items():
        out.append(
            "  is_%s : %s"
            % (
                k,
                (
                    ("x.%s" if v == ("yes", True) else "¬ x.%s") % k
                    if v[0] == "yes"
                    else "x.%s * %s = %s" % (k, say(v[2]), say(v[1])) if k in parts else "x.%s = %s" % (k, say(v))
                ),
            )
        )
    gone = [
        (k, i)
        for k, st in enumerate(s.steps)
        for g, i in lean.ifs[st["id"]].items()
        if (st["id"], g) not in hints["stuck"]
    ]
    out += [
        "/-- the steps before step k went through -/",
        "structure %s_gone (t : Things) (x : Amounts R) (s : State R) (k : Nat) : Prop where" % sh,
    ] * bool(gone)
    out += ["  went_%s : %d < k → %s t x (at%d t x s)" % (i, k, i, k) for k, i in gone]
    nums = lambda *ts: sorted(set().union(*[names(t) for t in ts]) & set(s.num))
    lets = ["M.is_%s" % k for k in let if k not in parts]
    boxes = {}
    for x, (f, n) in powers(s).items():
        lo, hi = hints["box"][x]
        lo, hi = short(lo, False), short(hi, True)
        boxes[x] = "%s_%s" % (sh, x)
        rest = set().union(*[names(a) for a in atoms(s.T[f])]) & set(s.range) - {x}
        out += [
            "theorem %s (t : Things) (x : Amounts R) (M : %s x) (F : Facts t x) :" % (boxes[x], sh),
            "    %s ≤ x.%s ∧ x.%s ≤ %s ∧ %s * x.%s ≤ x.%s ^ 2 ∧ x.%s ^ 2 ≤ %s * x.%s := by"
            % (lean.fraction(lo), x, x, lean.fraction(hi), lean.fraction(lo), x, x, x, lean.fraction(hi), x),
        ]
        out += ["  have := F.%s" % f] + ["  have := F.of_%s" % y for y in sorted(rest) if y in s.fixed]
        out += [
            (
                "  have h0 : 0 < x.%s := by grind [F.above_%s]" % (x, x)
                if x in s.positive
                else "  have h0 : 0 < x.%s := by grind" % x
            ),
            "  simp only [%s] at *" % ", ".join(lets + nums(s.T[f], *let.values()) + PLAIN),
            "  have a : %s ≤ x.%s := by apply up%d <;> grind" % (lean.fraction(lo), x, n),
            "  have b : x.%s ≤ %s := by apply up%d <;> grind" % (x, lean.fraction(hi), n),
            "  have c := times_nonneg a (show (0 : R) ≤ x.%s by grind)" % x,
            "  have d := times_nonneg b (show (0 : R) ≤ x.%s by grind)" % x,
            "  exact ⟨a, b, by grind, by grind⟩",
        ]
    ratio = {}  # x depth = c size^2: x is at least ...
    for f in s.facts:
        t = s.T[f["id"]]
        if (
            t[0] == "=="
            and t[1][0] == "*"
            and t[1][2] == ("name", "depth")
            and t[1][1][0] == "name"
            and "size" in boxes
        ):
            x = t[1][1][1]
            if names(t[2]) - set(s.num) - set(let) - {"size"} or x in let:
                continue
            ratio[x] = "%s_%s" % (sh, x)
            lo, hi = (
                lean.fraction(short(v, up))
                for v, up in ((hints["box"][x][0] * F(9, 10), False), (hints["box"][x][1] * F(11, 10), True))
            )
            out += [
                "theorem %s (t : Things) (x : Amounts R) (M : %s x) (F : Facts t x) : %s ≤ x.%s ∧ x.%s ≤ %s := "
                "by" % (ratio[x], sh, lo, x, x, hi),
                "  have := F.%s" % f["id"],
                "  have hd := F.above_depth",
                "  have := F.of_depth",
                "  have := %s t x M F" % boxes["size"],
                "  simp only [%s] at *" % ", ".join(lets + nums(t, *let.values()) + PLAIN),
                "  constructor",
                "  · by_cases h : %s ≤ x.%s" % (lo, x),
                "    · exact h",
                "    · have := times_pos (show x.%s < %s by grind) hd" % (x, lo),
                "      grind",
                "  · by_cases h : x.%s ≤ %s" % (x, hi),
                "    · exact h",
                "    · have := times_pos (show %s < x.%s by grind) hd" % (hi, x),
                "      grind",
            ]
    for n, k in s.need.values():
        how = told.get(n["id"])
        if how is None:
            continue
        use, t = hints[n["id"]], s.T[n["id"]]
        need = "%s t x (at%d t x s)" % (lid(n["id"]), k)
        ids = {f["id"] for f in s.facts}
        facts = [u for u in use if u in ids]
        given = sorted(u[1:] for u in how["owes"] if u[0] == "?") if how["verdict"] == "open" else []
        claim = "¬ " + need if how["verdict"] == "clash" else need
        lines = [
            "theorem %s_%s (t : Things) (x : Amounts R) (s : State R) (M : %s x) (F : Facts t x) (B : Begin s)"
            % (sh, lid(n["id"]), sh),
            "    %s%s : %s := by"
            % (
                "(W : %s_gone t x s %d)" % (sh, k) if gone else "",
                "".join(" (h%d : t.%s)" % j for j in enumerate(given)),
                claim,
            ),
        ]
        ranges = [u[9:] for u in use if u.startswith("range of ")]
        whole = ("and", t, *(how.get("hard") or ()))
        clock = names(put(whole, let)) & {"life", "drift", "T_out"} and how.get("hard") is not None
        squares = [a[2][1] for f in facts for a in atoms(s.T[f]) if a[0] == "<=" and a[2][0] == "**"]
        squares = {a[1] for a in squares if a[0] == "name"}
        if clock:  # what q's own theorem says already
            facts = [
                f
                for f in facts
                if f not in {x for x, _ in powers(s).values()}
                and not (s.T[f][0] == "==" and names(s.T[f][1]) & set(ratio))
            ]
        lines += ["  have := M.is_%s" % k for k in sorted(parts) if not clock] + ["  have := F.%s" % u for u in facts]
        lines += ["  have := %s.of_%s" % ("F" if u in s.fixed else "B", u) for u in ranges if u in s.range]
        lines += ["  have := F.above_%s" % u for u in ranges if u in s.positive]
        lines += [
            "  have := W.went_%s (by decide)" % i for j, i in gone if j < k and "supposing " + s.steps[j]["id"] in use
        ]
        steps = [st["id"] for st in s.steps[:k]]
        defs = (
            [lid(n["id"])]
            + ["at%d" % j for j in range(k + 1)]
            + steps
            + [i for st in steps for i in lean.ifs[st].values()]
        )
        said = nums(
            t,
            *[s.T[f] for f in facts],
            *let.values(),
            *[s.T[g["id"] + e] for st in s.steps[:k] for g in st["change"] for e in ("", "?")]
        )
        opened = "  simp only [%s] at *" % ", ".join(defs + lets + said + PLAIN)
        fixed = (
            [
                y
                for y in sorted(
                    set().union(names(t), *[names(s.T[f]) for f in facts]) & set(s.fixed) - s.yes - set(let)
                )
                if hints["box"][y][0] == hints["box"][y][1]
            ]
            if how.get("hard") is not None
            else []
        )
        if fixed:  # amounts that come out as one number
            opened = "\n".join(
                [opened]
                + ["  have e_%s : x.%s = %s := by grind" % (y, y, lean.fraction(hints["box"][y][0])) for y in fixed]
                + ["  simp only [%s] at *" % ", ".join("e_" + y for y in fixed)]
            )
        if clock:  # times: by q
            y = "T_out" if "T_out" in names(put(whole, let)) else "T"
            lo, hi = (
                lean.fraction(short(v, up))
                for v, up in (
                    (hints["box"]["tracks"][0] * F(4, 5), False),
                    (hints["box"]["tracks"][1] * F(6, 5), True),
                )
            )
            use_ = [x for x in ratio if x in names(s.T["G04"])]
            lines += ["  have p_T : 0 ≤ x.%s := by grind [F.above_T, F.of_%s]" % (y, y)]
            lines += ["  have r_%s := %s t x M F" % (x, ratio[x]) for x in use_]
            lines += [
                "  have r_tracks : %s ≤ x.tracks ∧ x.tracks ≤ %s := by" % (lo, hi),
                "    have := F.G04",
                "    have := F.G05",
                "    simp only [%s] at *" % ", ".join(lets + nums(s.T["G04"], s.T["G05"], *let.values()) + PLAIN),
                "    grind",
            ]
            lines += ["  have := times_nonneg r_tracks.1 p_T", "  have := times_nonneg r_tracks.2 p_T"]
            lines += [opened, "  apply Classical.byContradiction; intro no"]
            for j, a in enumerate(how["hard"]):
                a, b = say(a[1]), say(a[2])
                lines += ["  by_cases n%d : %s ≤ %s" % (j, a, b), "  rotate_left"]
                lines += (
                    ["  have := times_pos (show %s < %s by grind) (show 0 < x.life by grind)" % (b, a)]
                    if ("drift" in names(t))
                    else []
                )
                lines += ["  grind"]
            lines += ["  grind"]
        elif how.get("hard") is not None:  # amounts: the two ends of size, and products to help
            lines += ["  have hd := F.above_depth", "  have hs := F.above_size"]
            lines += ["  have b_%s := %s t x M F" % (x, boxes[x]) for x in boxes]
            lines += [
                "  have := times_nonneg b_%s.2.1 (show (0 : R) ≤ x.%s by grind)" % (x, y)
                for x in boxes
                for y in boxes
                if x != y
            ]
            lines += [opened, "  apply Classical.byContradiction; intro no"]
            for j, (_, u, v) in enumerate(how["hard"]):
                a, b = say(u), say(v)
                lines += [
                    "  by_cases n%d : %s ≤ %s" % (j, a, b),
                    "  rotate_left",
                    *[  # v^2 is known to be large: then v is
                        "  have := times_pos (show %s < %s by grind) (show 0 < %s + %s by grind)" % (b, a, a, b)
                        for _ in names(v) & squares
                    ],
                    "  have := times_pos (show %s < %s by grind) hd" % (b, a),
                    "  have := times_pos (show %s < %s by grind) hs" % (b, a),
                    "  grind",
                ]
            lines += ["  grind"]
        else:
            lines += [opened + " <;> grind"]
        out += lines
    return out


def lean_whole(lean, shape, told, hints, end):
    """{START} S01; S02; ... {END}: first from the least list of ?things that the END hangs on, no step taken as gone
    through; then every joint at once, from all ?things that some joint owes"""
    s, sh = lean.s, shape
    if any(h["verdict"] == "clash" for h in told.values()) or any(v[0] is None for v in end.values()):
        return [], []
    if s.hangs:
        return lean_trip(lean, shape, told, hints), []
    last = len(s.steps) - 1
    lets = ["M.is_%s" % k for k, v in s.letters(sh).items()]
    steps = [st["id"] for st in s.steps]
    ifs = [i for st in steps for i in lean.ifs[st].values()]
    defs = lambda k, ids: ", ".join(
        ids + ["at%d" % j for j in range(k + 1)] + steps[:k] + ifs + lets + sorted(s.num) + PLAIN
    )
    must = sorted({g[1:] for v in end.values() for g in v[0]})
    trips = Trips(s, sh)
    facts = sorted(
        set().union(
            *[
                upstream(s, trips, s.T[g["id"] + "?"], False)[0]
                for st in s.steps
                for g in st["change"]
                if names(s.T[g["id"] + "?"]) & s.yes - set(s.letters(sh))
            ],
            set()
        )
    )
    who = "(t : Things) (x : Amounts R) (s : State R) (M : %s x) (F : Facts t x) (B : Begin s)" % sh
    out = [
        "",
        "/-- {START} S01; S02; ... {END}: with these %d things, and no step taken as gone through, START leads to END -/"
        % len(must),
        "theorem %s_START_to_END %s" % (sh, who),
    ]
    out += ["    " + "".join(" (h%d : t.%s)" % j for j in enumerate(must)) + " :"]
    out += ["    " + " ∧ ".join("%s t x (at%d t x s)" % (lid(n["id"]), last) for n in s.steps[-1]["need"]) + " := by"]
    out += ["  have := F.%s" % f for f in facts] + ["  refine ⟨%s⟩" % ", ".join("?_" for _ in s.steps[-1]["need"])]
    out += [
        "  · simp only [%s, %s] at * <;> "
        "grind" % (defs(last, [lid(n["id"])]), ", ".join("h%d" % j for j in range(len(must))))
        for n in s.steps[-1]["need"]
    ]
    owed = hints["owed"]
    gone = [(k, i, g) for k, st in enumerate(s.steps) for g, i in lean.ifs[st["id"]].items()]
    top, extra = Order(s, sh, sorted(owed)), set()
    for st in s.steps:
        for _, t in s.guards(st):
            if top.look(t)[0] is None:
                extra |= names(t) & s.things
        top.step(st)
    asks = [n["id"] for n, _ in s.need.values() if n["id"] not in told]  # hang on an amount
    given = sorted(owed | extra)
    out += [
        "",
        "/-- the things that some joint of this shape owes%s -/"
        % (
            ""
            if not extra
            else "; and %s, which a step uses and no joint owes" % ", ".join("?" + e for e in sorted(extra))
        ),
    ]
    out += ["structure %s_given (t : Things) : Prop where" % sh] + ["  is_%s : t.%s" % (g, g) for g in given]
    out += ["theorem %s_goes %s (G : %s_given t) (k : Nat) : %s_gone t x s k := by" % (sh, who, sh, sh)]
    out += ["  have := F.%s" % f for f in facts]
    out += [
        "  constructor <;> intro _ <;> simp only [%s, %s] at * <;> grind"
        % (defs(last, []), ", ".join("G.is_" + g for g in given))
    ]
    out += ["/-- every joint at once -/", "theorem %s_every_joint %s (G : %s_given t)" % (sh, who, sh)]
    out += [
        "    " + "".join("(a%d : %s t x (at%d t x s)) " % (j, lid(i), s.need[i][1]) for j, i in enumerate(asks)) + ":"
    ]
    rows = ["%s t x (at%d t x s)" % (lid(n["id"]), k) for n, k in s.need.values()]
    out += ["    " + " ∧\n    ".join(rows) + " := by", "  have g := %s_goes t x s M F B G" % sh]
    proofs = []
    for n, k in s.need.values():
        if n["id"] in asks:
            proofs.append("a%d" % asks.index(n["id"]))
        else:
            things = sorted(u[1:] for u in told[n["id"]]["owes"] if u[0] == "?")
            proofs.append("%s_%s t x s M F B (g %d)%s" % (sh, lid(n["id"]), k, "".join(" G.is_" + g for g in things)))
    out += ["  exact ⟨" + ",\n    ".join(proofs) + "⟩"]
    return out, sorted(extra)


def lean_trip(lean, shape, told, hints):
    """every joint at once, from all ?things that some joint owes; so the trip arrives; and what a trip that arrives must
    have had"""
    s, sh, last = lean.s, shape, len(lean.s.steps) - 1
    who = "(t : Things) (x : Amounts R) (s : State R) (M : %s x) (F : Facts t x) (B : Begin s)" % sh
    lets = ["M.is_%s" % k for k in s.letters(sh)]
    asks = [n["id"] for n, _ in s.need.values() if n["id"] not in told]  # hang on an amount
    dumb = [i for i in asks if hints["said"][i] != "open"]
    if dumb:  # what holds and has no proof isn't to slip in among the hypotheses
        print("Lean has no proof of %s: so none of the whole trip" % " ".join(dumb))
        return []
    given = sorted(hints["owed"])
    amounts = " ".join("(a%d : %s t x (at%d t x s))" % (j, lid(i), s.need[i][1]) for j, i in enumerate(asks))
    out = [
        "",
        "/-- the things that some joint of this shape owes -/",
        "structure %s_given (t : Things) : Prop where" % sh,
    ]
    out += ["  is_%s : t.%s" % (g, g) for g in given]
    out += [
        "/-- every joint at once -/",
        "theorem %s_every_joint %s (G : %s_given t)" % (sh, who, sh),
        "    %s :" % amounts,
    ]
    out += ["    " + " ∧\n    ".join("%s_needs t x (at%d t x s)" % (s.steps[k]["id"], k) for k in range(1, last + 1))]
    out[-1] += " := by"
    rows = []
    for k in range(1, last + 1):
        proofs = []
        for n in s.steps[k]["need"]:
            if n["id"] in asks:
                proofs.append("a%d" % asks.index(n["id"]))
            else:
                things = sorted(u[1:] for u in told[n["id"]]["owes"] if u[0] == "?")
                proofs.append(
                    "%s_%s t x s M F B%s" % (sh, lid(n["id"]), "".join(" G.is_" + g for g in things))
                )
        rows.append("⟨" + ",\n     ".join(proofs) + "⟩" if len(proofs) > 1 else proofs[0])
    out += ["  exact ⟨" + ",\n    ".join(rows) + "⟩"]
    out += [
        "/-- {START} S01; S02; ... {END}: with these %d things, and %d amounts as asked, every step comes about, and the"
        " END is reached -/" % (len(given), len(asks)),
        "theorem %s_START_to_END %s (G : %s_given t)" % (sh, who, sh),
        "    %s :" % amounts,
        "    Arrives t x s := by",
        "  obtain ⟨%s⟩ := %s_every_joint t x s M F B G %s"
        % (", ".join("n%d" % k for k in range(1, last + 1)), sh, " ".join("a%d" % j for j in range(len(asks)))),
        "  have e0 : trip0 t x s = some (at1 t x s) := rfl",
    ]
    for k in range(1, last):
        out += [
            "  have e%d : trip%d t x s = some (at%d t x s) := by" % (k, k, k + 1),
            "    show only_if (%s_needs t x) (%s t x) (trip%d t x s) = _" % (s.steps[k]["id"], s.steps[k]["id"], k - 1),
            "    rw [e%d]; exact came n%d" % (k - 1, k),
        ]
    out += ["  exact ⟨_, e%d, n%d⟩" % (last - 1, last)]
    hard = {g: s.need[i][1] for g, (i, never) in asked(s, sh).items() if never}
    for g, k in hard.items():  # told by the needs of the step that asks for it, and the facts on it
        speak = [f["id"] for f in s.facts if g in names(s.T[f["id"]])]
        said = [n["id"] for n in s.steps[k]["need"]]
        spoke = set().union(*[names(s.T[i]) for i in said]) & set(s.fixed) - set(s.letters(sh))
        speak += [
            f["id"]
            for f in s.facts
            if f["id"] not in speak
            and names(s.T[f["id"]]) & spoke
            and not names(s.T[f["id"]]) & {"bits", "tracks", "size"}
        ]
        nums = sorted(
            set().union(*[names(s.T[i]) for i in said + speak], *[names(v) for v in s.letters(sh).values()]) & set(s.num)
        )
        at = ".2" * (k - 1) + (".1" if k < last else "")
        out += [
            "theorem %s_asks_%s %s (h : Arrives t x s) : t.%s := by" % (sh, g, who, g),
            "  have n := (no_short_cut t x s h)%s" % at,
            *("  have := F.%s" % f for f in speak),
            "  simp only [%s] at *"
            % ", ".join(["%s_needs" % s.steps[k]["id"]] + [lid(i) for i in said] + lets + nums + PLAIN),
            "  grind",
        ]
    out += [
        "/-- a trip that arrives has had these %d; the others only help an amount to be right -/" % len(hard),
        "theorem %s_can_t_do_without %s (h : Arrives t x s) :" % (sh, who),
        "    %s :=" % " ∧ ".join("t." + g for g in hard),
        "  ⟨%s⟩" % ", ".join("%s_asks_%s t x s M F B h" % (sh, g) for g in hard),
    ]
    return out


def upstream(s, trips, t, wide):
    """the facts behind a need: each fact fixes the amount that is drawn last of all it speaks of; back from there.
    wide: also the facts that only speak of what is asked for"""
    rank = {x: i for i, x in enumerate(trips.order)}
    head = {}
    for f in s.facts:
        said = [x for x in names(s.T[f["id"]]) if x in rank]
        if said:
            head.setdefault(max(said, key=rank.get), []).append(f["id"])
    asked, free = names(t), s.yes - set(trips.let)
    amounts = lambda f: names(s.T[f]) & set(rank) - s.yes

    def bears(f):
        """it speaks of what is asked, and of no yes-or-no that nobody asked for, unless all its amounts are asked for"""
        said = names(s.T[f])
        return (
            wide
            and bool(said & asked & set(rank))
            and (not said & free - asked or s.T[f][0] == "or" and amounts(f) <= asked)
        )

    got, done = [f["id"] for f in s.facts if bears(f["id"])], set()
    asked = asked.union(*[v for k, v in trips.need_of.items() if k in asked])  # a letter set by an amount
    todo = [x for x in asked.union(*[names(s.T[f]) for f in got]) if x in rank]
    while todo:
        x = todo.pop()
        if x in done:
            continue
        done.add(x)
        for f in head.get(x, ()):
            if x in free or not names(s.T[f]) & free:
                got.append(f)
                todo += [y for y in names(s.T[f]) if y in rank]
    return sorted(set(got)), done


def lean_hints(s, shape, own, ways):
    """which way to try each joint, and what to try it with.  The way comes from the statistics; the facts from what
    order or algebra leaned on; where these were silent, from the facts behind the amounts.  Lean trusts none of it.
    ways: {joint: "narrow", "wide" or "none"}, what was found to do"""
    trips = Trips(s, shape)
    root = Pieces(s, shape).boxes[0]
    told, hints = {}, {"box": root.x, "stuck": set()}
    hints["said"] = {i: r["verdict"] for i, r in own["statistics"].items()}
    hints["owed"] = {g[1:] for h in own["statistics"].values() for g in h["owes"] if g[0] == "?"}
    for _, _, went, _ in drawn(s, shape, 150):
        hints.setdefault("seen", set()).update(i for ok in went for i, yes in ok.items() if yes)
    for st in s.steps:
        for g in st["change"]:
            if g.get("if") and not any(h["id"] in hints["seen"] for h in st["change"] if h.get("if") == g["if"]):
                hints["stuck"].add((st["id"], g["if"]))
    for id_, (n, k) in s.need.items():
        how = dict(own["statistics"][id_])
        if how["verdict"] == "silent" or any(o == "an amount" for o in how["owes"]) or ways.get(id_) == "none":
            continue
        t, use = s.T[id_], [
            own[l][id_]["used"] for l in ("order", "algebra") if own[l][id_]["verdict"] == how["verdict"]
        ]
        if use:
            hints[id_] = min(use, key=len)
        else:
            asks, back, told_by, more = t, [], set(names(t)), []
            if not atoms(t):  # a bare yes-or-no: what the facts on it ask of an amount, where that is so in every trip
                rows = [{**trips.num, **v} for _, _, _, v in drawn(s, shape, 60)]
                about = [a for f in s.facts if names(s.T[f["id"]]) & names(t) & s.yes for a in atoms(s.T[f["id"]])]
                about = [(a, put(a, s.letters(shape))) for a in about if a[0] != "=="]
                more = [b for a, b in about if names(b) & {"T_out"} and all(made(code(a))(v) for v in rows)]
                pins = {n for a in about for n in names(a[0]) & set(s.fixed) - set(s.letters(shape)) - {"T_out"}}
                asks = ("and", t, *more) if more else t
            for j in range(k - 1, -1, -1):  # the steps that made what it asks about
                for g in s.steps[j]["change"]:
                    if g["set"] in told_by:
                        back.append("supposing " + s.steps[j]["id"])
                        asks = ("and", asks, s.T[g["id"]], s.T[g["id"] + "?"])
                        told_by |= names(s.T[g["id"]]) | names(s.T[g["id"] + "?"])
            facts, _ = upstream(s, trips, asks, ways.get(id_) == "wide")
            if more:  # and what fixes the other amounts that those facts speak of
                let = {k: v[1] for k, v in s.letters(shape).items() if v[0] == "yes"}
                one = {k for k, v in root.x.items() if not isinstance(v, bool) and v is not None and v[0] == v[1]}
                left = {f["id"]: settled(s.T[f["id"]], let) for f in s.facts}  # the shape's yes and no put in
                for _ in range(3):
                    for n in sorted(pins & one):
                        for f, x in left.items():
                            said = names(x) - set(s.num)
                            if f not in facts and said <= one and any(a[0] == "==" and n in names(a) for a in atoms(x)):
                                facts.append(f)
                                pins = pins | said
            fixed = {k: v for k, v in s.letters(shape).items() if v[0] == "num"}  # as the proof itself has them
            how["hard"] = [put(a, fixed) for a in atoms(t) if a[0] != "=="] + more
            hints[id_] = (
                facts + ["range of " + x for x in sorted(names(asks) | {"depth"}) if x in s.range] + sorted(set(back))
            )
        told[id_] = how
    return told, hints


PLAIN = (
    "true_and and_true false_and and_false true_or or_true false_or or_false not_true_eq_false not_false_eq_true "
    "true_iff iff_true false_iff iff_false if_true if_false true_implies"
).split()


def s_names(s):
    return set(s.state) | set(s.num) | s.things


def lid(id_):
    return id_.replace(".", "_")


def run_lean(text, name, keep=False, threads=2):
    """compile; returns (ok, {line number: message})"""
    path = os.path.join(WORK, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    r = subprocess.run([LEAN, "-j%d" % threads, path], capture_output=True, text=True)
    bad = {int(m.group(1)): m.group(2) for m in re.finditer(r":(\d+):\d+: error[^:]*: (.*)", r.stdout + r.stderr)}
    if not keep:
        os.remove(path)
    return r.returncode == 0 and not bad, bad, r.stdout + r.stderr


# --------------------------------------------------------------------------------- 5b. statistics: margins and sureness
STEPS_OUT = (1.0001, 1.01, 1.1, 1.3, 1.7, 3, 10, 30, 1e3, 1e6)


def margins(src, shape, own, n=20):
    """how far may each number, and each letter that is an amount, go before any joint reads otherwise?  By how many
    times up, by how many times down (None: no change up to a million times).  Every ?thing is there"""
    base = Trips(src, shape)
    have = dict.fromkeys(src.things, True)
    ids = [i for i, (_, k) in src.need.items()]

    def reads(t):
        t.rng = random.Random(7)
        if any(lo > hi for lo, hi in t.range.values()):  # an amount has no room left: that turns no joint
            return None
        got = {i: set() for i in ids}
        lo, hi = t.num["depth_lo"], t.num["depth_hi"]
        if lo > hi:
            return None
        try:
            for j in range(n):
                met, _, _ = t.trip(have, lo * (hi / lo) ** (j / (n - 1)), 12)
                for i in ids:
                    got[i].add(met[i])
        except (Clash, ZeroDivisionError, OverflowError):
            return None
        return got

    plain_ = reads(base)
    sure = [i for i in ids if own["statistics"][i]["verdict"] in ("holds", "clash")]
    out = {}
    let = src.letters(shape)
    amounts = [k for k, v in let.items() if v[0] != "yes" and k != "bits" and not names(v) & set(src.fixed)]
    for k in list(src.num) + ["letter " + x for x in amounts]:
        ways = []
        for down in (False, True):
            first = None
            for f in STEPS_OUT:
                t = copy.copy(base)
                t.order = list(base.order)
                f = 1 / f if down else f
                if k in src.num:
                    if src.num[k] == 0:
                        break
                    t.num = {**base.num, k: base.num[k] * f}
                    t.range = src.ends({**src.num, k: src.num[k] * F(f)})
                else:
                    x, was = k[7:], base.let[k[7:]]
                    t.let = {**base.let, x: lambda v, was=was, f=f: was(v) * f}
                    t.plan()
                got = reads(t)
                turned = ["nothing fits"] if got is None else [i for i in sure if got[i] != plain_[i]]
                if turned:
                    first = (f, turned)
                    break
            ways.append(first)
        out[k] = ways
    return out


def k_free(src, shape, end):
    """is it the end of an amount that nothing but its range fixes?"""
    let, spoken = src.letters(shape), set().union(*[names(src.T[f["id"]]) for f in src.facts])
    return any(end in map(str, q.get("range", ())) and k not in let and k not in spoken for k, q in src.Q.items())


def sureness(src, shape, own, n=70):
    """what each joint that holds really leans on, found by leaving out one fact or one change after the other: does a
    trip turn up in which the need fails?  Then the joint is no surer than that fact, or a number in it"""
    held = [i for i, r in own["statistics"].items() if r["verdict"] == "holds"]
    leans_on = {i: [] for i in held}
    parts = [f["id"] for f in src.facts] + [g["id"] for s in src.steps for g in s["change"]]
    status = {f["id"]: f["status"] for f in src.facts}
    status.update({g["id"]: g["status"] for s in src.steps for g in s["change"]})
    for p in parts:
        try:
            got = tally(src, drawn(src, shape, n, 11, (p,)))
        except Clash:
            continue
        for i in held:
            if any(not ok for _, ok in got[i]):
                leans_on[i].append(p)
    out = {}
    for i in held:
        says = [status[p] for p in leans_on[i] if not (p[0] == "S" and status[p] == "none")]
        said = src.T[i]
        for p in leans_on[i]:
            said = ("and", said, src.T[p])
        for k, v in src.letters(shape).items():
            if k in names(said) and k != "bits":
                said = ("and", said, v)
        ends = [
            str(x) for k in names(said) if k != "depth" and "range" in src.Q.get(k, ()) for x in src.Q[k]["range"]
        ]
        says += src.status(said) + [
            src.c["given"]["numbers"][x]["status"] for x in ends if x in src.num and k_free(src, shape, x)
        ]
        out[i] = (max(says, key=SURE.index, default="exact"), leans_on[i])
    return out


# ------------------------------------------------------------------------------------------------------------- 7. words
def words(src, joints, keeps=True):
    """the trip in one paragraph, from the statement's own words; joints: verdicts, to say how much of it isn't shown"""
    said = []
    for s in src.steps:
        owes = sum(joints[n["id"]]["verdict"] != "holds" for n in s["need"]) if joints else 0
        text = s["words"] if s["id"] not in ("S00",) else "START: " + s["words"][0].lower() + s["words"][1:]
        said.append(text + (" (%d not shown.)" % owes if owes else ""))
    keep = " ".join(k["words"] for k in src.inv)
    return " ".join(said) + (" All the way: " + keep if keeps else "")


# --------------------------------------------------------------------------------------------- all languages, one table
def own_sums(src, shape, slow=True):
    own = {
        "order": order(src, shape),
        "algebra": algebra(src, shape),
        "information": information(src, shape),
        "statistics": statistics(src, shape),
    }
    if slow:
        own["geometry"] = geometry(src, shape)
    return own


def woven(parts, width=118):
    """the lines of a Lean text, none too long: broken at a blank, and what follows is set in further"""
    out = []
    for line in "\n".join(parts).split("\n"):
        lead = " " * (len(line) - len(line.lstrip()) + 4 + 2 * line.lstrip().startswith("·"))
        while len(line) > width and " " in line[len(lead) + 8 : width]:
            cut_ = line.rfind(" ", 0, width)
            out.append(line[:cut_])
            line = lead + line[cut_ + 1 :]
        out.append(line)
    return "\n".join(out)


def lean_file(src, shapes, own, ways):
    """the Lean text, and which theorem belongs to which joint"""
    lean, blocks, told_all, extra = Lean(src), [], {}, {}
    text = lean.frame() + [ROOTS] + lean.books()
    for sh in shapes:
        told, hints = lean_hints(src, sh, own[sh], ways.get(sh, {}))
        told_all[sh] = told
        try:
            text += lean_shape(lean, sh, told, hints)
        except ValueError:  # a letter set by a root: silent
            told_all[sh] = {}
            continue
        whole, more = lean_whole(lean, sh, told, hints, to_the_end(src, sh))
        text += whole
        if whole:
            extra[sh] = more
            blocks += ["#print axioms %s_START_to_END" % sh, "#print axioms %s_every_joint" % sh]
            blocks += ["#print axioms no_short_cut", "#print axioms %s_can_t_do_without" % sh] * src.hangs
    return woven(text + [""] + blocks + ["end WarpChain", ""]), told_all, extra


def failed(text, bad):
    """the theorems in which Lean found an error"""
    lines, out = text.split("\n"), set()
    for k in bad:
        j = min(k, len(lines)) - 1
        while j > 0 and not lines[j].startswith("theorem"):
            j -= 1
        out.add(lines[j].split()[1] if lines[j].startswith("theorem") else "line %d" % k)
    return out


def find_ways(src, shapes, own):
    """once for a version: which joints Lean can prove, and with a narrow or a wide choice of facts"""
    path = os.path.join(src.home, "lean_ways.json")
    ways = read_json(path) if os.path.exists(path) else kept(src).get("ways", {})
    for sh in shapes:
        if sh in ways:
            continue
        print("(once for this version: which joints of %s can Lean prove, and from which facts?)" % sh, flush=True)
        ways[sh] = {}
        for way in ("narrow", "wide", "none"):
            trial = {sh: dict(ways[sh])}
            only = [i for i, w in ways[sh].items() if w == way] if way != "narrow" else list(src.need)
            if not only:
                break
            if way == "none":
                break
            lean = Lean(src)
            told, hints = lean_hints(src, sh, own[sh], trial[sh])
            text = lean.frame() + [ROOTS]
            try:
                text = "\n".join(
                    text
                    + lean_shape(lean, sh, {k: v for k, v in told.items() if k in only}, hints)
                    + ["end WarpChain"]
                )
            except ValueError:
                break
            ok, bad, _ = run_lean(text, "try_%s.lean" % sh)
            for name in failed(text, bad):
                if name.startswith(sh + "_S"):
                    id_ = name[len(sh) + 1 :].replace("_", ".")
                    ways[sh][id_] = "wide" if way == "narrow" else "none"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(ways, f, indent=0, sort_keys=True)
    return ways


# --------------------------------------------------------------------------------------------------- the run, the table
def compared(src, shape, own, z3):
    """joint by joint: the verdicts side by side; a joint that is only read off counts for nobody"""
    rows = []
    for id_, (n, k) in src.need.items():
        off = src.read_off(shape, id_)
        got = {l: own[l][id_]["verdict"] for l in LANGS}
        spoke = [l for l in LANGS if got[l] != "silent"]
        rows.append(
            dict(
                shape=shape,
                joint=id_,
                step=src.steps[k]["name"],
                words=n["words"],
                expr=n["expr"],
                read_off=off,
                z3=z3[id_]["verdict"],
                owes=z3[id_]["owes"],
                got=got,
                spoke=len(spoke),
                differ=[l for l in spoke if got[l] != z3[id_]["verdict"]],
                lacks={
                    l: own[l][id_]["owes"]
                    for l in spoke
                    if got[l] == "open"
                    and all(o[0] == "?" for o in own[l][id_]["owes"])
                    and sorted(own[l][id_]["owes"]) != sorted(z3[id_]["owes"])
                },
            )
        )
    return rows


def lean_verdicts(src, shapes, told, ok, bad):
    """what Lean proved: a joint is silent if it had no theorem, or if its theorem fell"""
    out = {}
    for sh in shapes:
        out[sh] = {}
        for id_ in src.need:
            how = told[sh].get(id_)
            out[sh][id_] = (
                SILENT if how is None or "%s_%s" % (sh, lid(id_)) in bad else judged(how["verdict"], (), how["owes"])
            )
    return out


def start_lean(path):
    return subprocess.Popen([LEAN, "-j2", path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def mark(src):
    return hashlib.md5(json.dumps(src.c, sort_keys=True).encode()).hexdigest()


def kept(src, out_dir=OUT):
    """what earlier runs found for just this version"""
    path = os.path.join(out_dir, "languages_829.json")
    old = read_json(path) if os.path.exists(path) else {}
    return old if old.get("md5") == mark(src) else {}


def keep(src, out_dir, **new):
    """results are gathered in one file; the table and the page are made from it"""
    got = {**kept(src, out_dir), "md5": mark(src), **new}
    with open(os.path.join(out_dir, "languages_829.json"), "w", encoding="utf-8") as f:
        json.dump(got, f, indent=0, default=str)
    write_table(got.get("rows", []) + got.get("others", []), page_file(out_dir, "LANGUAGES-829.tsv"))
    return got


def run(src, shapes, out_dir):
    """all languages; Lean runs beside the others"""
    t0 = time.time()
    own = {sh: own_sums(src, sh, False) for sh in shapes}
    known = {**kept(src).get("ways", {}), **kept(src, out_dir).get("ways", {})}
    ways_file = os.path.join(src.home, "lean_ways.json")
    known.update(read_json(ways_file) if os.path.exists(ways_file) else {})
    ways = find_ways(src, shapes, own)
    if not set(shapes) <= set(known):
        print("found; now call --run again")
        return None
    text, told, extra = lean_file(src, shapes, own, ways)
    path = os.path.join(out_dir, "WarpChain.lean")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    job = start_lean(path)
    for sh in shapes:
        own[sh]["geometry"] = geometry(src, sh)
    main = MAIN if MAIN in shapes else shapes[0]
    said, by, far, chain = leans(src)
    full, needed = left_out(src, main)
    rooms = {end: own_room(src, float(src.num["bits_body"]), float(src.num[end])) for end in ("depth_lo", "depth_hi")}
    know = own_amounts(src, main)
    more = dict(
        main=main,
        chain=[src.steps[k]["id"] for k in chain],
        idle=[s["id"] for s in src.steps if not s["change"]],
        needed={i: [src.steps[j]["id"] for j in sorted(js)] for i, js in needed.items()},
        surprises=[i for i, js in needed.items() if js - {0} - far[src.need[i][1]]],
        spoke_order=len(full),
        books=books(src),
        end={sh: {k: v[0] for k, v in to_the_end(src, sh).items()} for sh in shapes},
        strict=[g for g, (_, never) in (asked(src, main) or {}).items() if never] if src.hangs else [],
        places=places(src, main),
        rooms=rooms,
        know={k: know[k] for k in ("q", "T_out") if k in know},
        words=words(src, z3_of(src)[main], False),
        extra=extra,
        shape_words={sh: s["name"] for sh, s in src.shapes.items()},
        owed=sorted({o for r in own[main]["statistics"].values() for o in r["owes"] if o[0] == "?"}),
        counts=dict(
            quantities=len(src.Q),
            numbers=len(src.num),
            facts=len(src.facts),
            needs=len(src.need),
            things=len(src.things),
            changes=sum(len(s["change"]) for s in src.steps),
            keeps=len(src.inv),
        ),
    )
    said_ = job.communicate()[0]
    bad = failed(text, {int(m.group(1)) for m in re.finditer(r":(\d+):\d+: error", said_)})
    more["lean"] = dict(
        ok=job.returncode == 0 and not bad,
        bad=sorted(bad),
        theorems=len(re.findall(r"(?m)^theorem", text)),
        lines=text.count("\n"),
        axioms=sorted(set(re.findall(r"axioms: \[(.*?)\]", said_))),
    )
    lean, rows = lean_verdicts(src, shapes, told, more["lean"]["ok"], bad), []
    for sh in shapes:
        own[sh]["Lean"] = lean[sh]
        rows += compared(src, sh, own[sh], z3_of(src)[sh])
    old = [r for r in kept(src, out_dir).get("others", []) if r["shape"] not in shapes]
    return keep(
        src, out_dir, rows=rows, others=old, shapes=list(shapes), ways=ways, seconds=round(time.time() - t0), **more
    )


def one_shape(job):
    path, sh = job
    src = Source(path)
    own = own_sums(src, sh)
    own["Lean"] = {i: SILENT for i in src.need}
    return compared(src, sh, own, z3_of(src)[sh])


def run_others(src, out_dir):
    """every other shape in five languages, without Lean; two at a time"""
    done = {r["shape"] for r in kept(src, out_dir).get("rows", [])} or {MAIN, *OTHERS}
    todo = [(src.path, sh) for sh in src.shapes if sh not in done]
    with multiprocessing.Pool(2) as pool:
        rows = [r for some in pool.imap(one_shape, todo, 1) for r in some]
    return keep(src, out_dir, others=rows, shape_words={sh: s["name"] for sh, s in src.shapes.items()})


def run_more(src, out_dir):
    """the windows laid over the needs; each number's margin; how sure each joint is; each end of the depth by itself"""
    with multiprocessing.Pool(2) as pool:
        a = pool.apply_async(more_a, (src.path,))
        b = pool.apply_async(more_b, (src.path,))
        return keep(src, out_dir, **a.get(), **b.get())


def more_a(path):
    src = Source(path)
    return dict(
        windows=windows(src), window_words={k: src.Q[k]["words"] for k in src.Q if "window" in src.Q[k]["words"]}
    )


def more_b(path):
    src = Source(path)
    own = {"statistics": statistics(src, MAIN)}
    return dict(margins=margins(src, MAIN, own), sure=sureness(src, MAIN, own), at_ends=at_ends(src, MAIN))


def at_ends(src, shape, n=60):
    """each end of the depth by itself, every ?thing there: the joints that no trip meets there"""
    trips, out, have = Trips(src, shape), {}, dict.fromkeys(src.things, True)
    for end in ("depth_lo", "depth_hi"):
        got = [trips.trip(have, float(src.num[end]))[0] for _ in range(n)]
        out[end] = [i for i in src.need if not any(g[i] for g in got)]
    return out


def z3_of(src):
    return read_json(os.path.join(src.home, "joints_829.json"))["body"]


def write_table(rows, path):
    head = [
        "shape",
        "joint",
        "step",
        "words",
        "read off",
        "Z3",
        "owes",
        *LANGS,
        "own sums",
        "differ",
        "other ?things named",
    ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write(
                "\t".join(
                    [
                        r["shape"],
                        r["joint"],
                        r["step"],
                        r["words"],
                        "yes" if r["read_off"] else "",
                        r["z3"],
                        " ".join(r["owes"]),
                        *(r["got"][l] for l in LANGS),
                        str(0 if r["read_off"] else r["spoke"]),
                        " ".join(r["differ"]),
                        "; ".join("%s: %s" % (l, " ".join(o)) for l, o in r["lacks"].items()),
                    ]
                )
                + "\n"
            )


def score(rows, shape, lang=None):
    """of the joints with a sum to do: how many a language spoke of, agreed on, differed on"""
    use = [r for r in rows if r["shape"] == shape and not r["read_off"]]
    if lang is None:
        return dict(
            joints=sum(r["shape"] == shape for r in rows),
            sums=len(use),
            least=min(r["spoke"] for r in use),
            mean=sum(r["spoke"] for r in use) / len(use),
            differ=sum(bool(r["differ"]) for r in use),
            verdicts={v: sum(r["z3"] == v for r in rows if r["shape"] == shape) for v in ("holds", "clash", "open")},
        )
    spoke = [r for r in use if r["got"][lang] != "silent"]
    return len(spoke), sum(lang not in r["differ"] for r in spoke), sum(lang in r["differ"] for r in spoke)


def part(src, id_, shape):
    """one part of the statement in every language: a joint, a step, a fact, a thing that never changes, or a ?thing"""
    steps = {s["id"]: s for s in src.steps}
    if id_ in {i["id"] for i in src.inv}:
        inv = [i for i in src.inv if i["id"] == id_][0]
        print("%s  %s\n  %s   (%s)" % (id_, inv["words"], inv["expr"], inv["form"]))
        for st, why in books(src)[id_]:
            print(
                "  algebra, %s: %s" % (st, "kept, from " + why if why and "facts" not in why else why or "NOT KEPT")
            )
        lean = Lean(src)
        frame = lean.frame() + [ROOTS]
        only = [i for i in src.inv if i["id"] == id_]
        src.inv, all_ = only, src.inv
        ok, bad, _ = run_lean("\n".join(frame + lean.books() + ["end WarpChain"]), "part.lean")
        src.inv = all_
        print("  Lean, every step, any state, any ordered field: %s" % ("proved" if ok else "NOT PROVED: %s" % bad))
        return 0 if ok else 1
    ids = [id_] if id_ in src.need else [n["id"] for n in steps[id_]["need"]] if id_ in steps else []
    if not ids:
        fact = {f["id"]: f for f in src.facts}.get(id_)
        if fact:
            print(
                "%s  %s\n  %s\n  how sure: %s; from %s"
                % (id_, fact["words"], fact["expr"], fact["status"], fact["source"])
            )
        elif id_.lstrip("?") in src.things:
            print("?%s  %s" % (id_.lstrip("?"), src.Q[id_.lstrip("?")]["words"]))
        else:
            print("no such part: a joint (S10.N2), a step (S10), a fact (G20), K1 to K8, or a ?thing")
            return 1
        z3, hits = z3_of(src)[shape], []
        for i in src.need:
            if id_ in z3[i]["why"] or "?" + id_.lstrip("?") in z3[i]["owes"]:
                hits.append(i)
        print("  joints of %s that lean on it: %s" % (shape, " ".join(hits) or "none"))
        ids = hits[:4]
    own = own_sums(src, shape)
    told, hints = lean_hints(src, shape, own, kept(src).get("ways", {}).get(shape, {}))
    lean, told = Lean(src), {i: h for i, h in told.items() if i in ids}
    text = "\n".join(lean.frame() + [ROOTS] + lean_shape(lean, shape, told, hints) + ["end WarpChain"])
    ok, bad, _ = run_lean(text, "part.lean")
    own["Lean"] = lean_verdicts(src, [shape], {shape: told}, ok, failed(text, bad))[shape]
    wrong = 0
    for i in ids:
        n, k = src.need[i]
        print(
            "\n%s  %s\n  %s\n  in the shape %s, %s; source: %s"
            % (i, n["words"], n["expr"], shape, src.shapes[shape]["name"][:60], n["source"])
        )
        if src.read_off(shape, i):
            print("  read off: the shape's letters or a bare ?name settle it; there is no sum to do")
        for l in ("Z3 (the statement's own)",) + LANGS:
            r = own[l][i] if l in own else z3_of(src)[shape][i]
            more = " ".join(r["owes"]) if r["verdict"] == "open" else ""
            used = " ".join(u for u in (r.get("used") or r.get("why") or ()) if u[0] in "GS")
            print(
                "  %-26s %-7s %s%s%s"
                % (
                    l,
                    r["verdict"],
                    more,
                    "  by " + used if used else "",
                    ("  (%s trips)" % r["note"] if r.get("note") and l == "statistics" else ""),
                )
            )
            wrong += l in own and r["verdict"] not in ("silent", z3_of(src)[shape][i]["verdict"])
    return wrong


# --------------------------------------------------------------------------------------------------------- is it sound?
def selftest(src):
    bad = []

    def test(name, ok, say=""):
        print("%-4s %s%s" % ("ok" if ok else "BAD", name, ": " + str(say) if say != "" else ""), flush=True)
        if not ok:
            bad.append(name)

    a, z3 = Trips(src, MAIN), z3_of(src)
    own = own_sums(src, MAIN)
    # each language on something whose answer is known
    toy = Order(src, MAIN)
    orders = []
    for seed in range(4):
        s2 = copy.copy(src)
        s2.facts = random.Random(seed).sample(src.facts, len(src.facts))
        orders.append({i: r["verdict"] for i, r in order(s2, MAIN).items()})
    test("order: one fixed point, whatever the turn of the facts", all(o == orders[0] for o in orders), "4 turns")
    test(
        "order: no arrow goes round (a number is never below itself)",
        all((toy.below(k, k) or (0,))[0] is not True for k in list(toy.up)[:200]),
    )
    x, y = Poly.gen("x"), Poly.gen("y")
    test(
        "algebra: (x - y)(x + y) = x^2 - y^2, and the root of 2 twice is 2",
        not ((x - y) * (x + y) - x * x + y * y).t
        and (power(Poly.of(2), F(1, 2)) * power(Poly.of(2), F(1, 2))).const() == 2,
    )
    keeps = books(src)
    test(
        "algebra: what never changes doesn't, at every step",
        all(w for v in keeps.values() for _, w in v),
        "; ".join("%s at %s %s" % (k, st, w) for k, v in keeps.items() for st, w in v if w != "any state"),
    )
    end = to_the_end(src, MAIN)
    ref = {k: v for k, v in z3[MAIN]["end"].items()}
    test(
        "%s: the END hangs on the same ?things as for Z3" % ("statistics" if src.hangs else "algebra"),
        (
            all(v[0] == ref["things"] for v in end.values())
            if src.hangs
            else all(
                (v[0] is None) == (ref[k] is None) and sorted(v[0] or []) == sorted(ref[k] or [])
                for k, v in end.items()
            )
        ),
    )
    box, depth = Pieces(src, MAIN).boxes[0], float(src.num["depth_lo"]) * 40
    v = a.trip(dict.fromkeys(src.things, True), depth)[2]
    out = [
        k
        for k in src.fixed
        if k not in src.yes
        and k in box.x
        and not float(box.x[k][0]) * (1 - 1e-9) <= v[k] <= float(box.x[k][1]) * (1 + 1e-9)
    ]
    test("geometry: a trip in plain numbers lies in the box", not out, out or "%d amounts" % len(box.x))
    r = near_root(F(2), 2, False), near_root(F(2), 2, True)
    test("geometry: ends on the safe side", r[0] ** 2 < 2 < r[1] ** 2 and r[1] - r[0] < F(1, 10**40))
    n = float(src.num["bits_body"])
    size, full, bit = own_room(src, n, float(src.num["depth_lo"]))
    size2 = (float(src.num["K_size"]) * n * float(src.num["depth_lo"])) ** (1 / 3)
    full2 = float(src.num["K_full"]) * size2**2 / float(src.num["depth_lo"])
    test(
        "information: size, E and 4 ln 2 a bit, from light's speed, gravity and h alone",
        max(abs(size / size2 - 1), abs(full / full2 - 1), abs(bit / float(src.num["K_lane"]) - 1)) < 1e-4,
        "%.6g m, %.6g J, %.7f" % (size, full, bit),
    )
    rows = drawn(src, MAIN, 60)
    wrong = 0
    for gone, met, went, v in rows:
        for f in src.facts:
            t = src.T[f["id"]]
            if not names(t) & set(src.state):
                wrong += not made(code(t))({**a.num, **v})
    test(
        "statistics: every fact is true in every trip drawn",
        not wrong,
        "%d trips x %d facts" % (len(rows), len(src.facts)),
    )
    ok, _, _ = run_lean("example : (1 : Rat) / 3 + 1 / 6 = 1 / 2 := by grind\n", "yes.lean")
    no, _, _ = run_lean("example : (1 : Rat) / 3 + 1 / 6 = 1 / 3 := by grind\n", "no.lean")
    test("Lean: a true line passes, a false one doesn't", ok and not no)
    differ = [
        (l, i) for l in own for i, r in own[l].items() if r["verdict"] not in ("silent", z3[MAIN][i]["verdict"])
    ]
    test(
        "five languages and Z3 on M's shape",
        not differ,
        differ or "%d verdicts" % sum(r["verdict"] != "silent" for l in own for r in own[l].values()),
    )
    clash = [
        sh
        for sh in OTHERS
        if {i for i, r in statistics(src, sh, 400).items() if r["verdict"] == "clash"}
        != {i for i in src.need if z3[sh][i]["verdict"] == "clash"}
    ]
    test("the known clashes of the two other shapes are found", not clash, ", ".join(OTHERS))
    return len(bad)


# ------------------------------------------------------------------------------------- spoiled on purpose: who notices?
def spoiled(src, what, id_, by=None):
    """the statement with one thing wrong"""

    def spoil(c, num):
        for s in c["steps"]:
            for n in s["need"]:
                if what == "need" and id_ in (n["id"], "all"):
                    n["expr"] = "not (%s)" % n["expr"]
            for g in s["change"]:
                if what == "change" and g["id"] == id_:
                    g["to"] = "(%s) + 1" % g["to"]
        if what == "number":
            num[id_] = num[id_] * by

    return Source(src.path, spoil)


ONCE = {}


def heard(job):
    """which languages read any joint, or any sum that never changes, otherwise"""
    path, what, id_, by, base, kept_ = job
    if path not in ONCE:
        ONCE[path] = Source(path)
        ONCE["trips"] = Trips(ONCE[path], MAIN)
    s, t = spoiled(ONCE[path], what, id_, by), None
    if what == "number":
        t = copy.copy(ONCE["trips"])
        t.range = s.range
        t.order, t.rng, t.num = list(t.order), random.Random(829), {k: float(v) for k, v in s.num.items()}
    out, tried = [], [("statistics", lambda s, sh: statistics(s, sh, 120, t))]
    if what == "change":
        tried += [("algebra", algebra), ("order", lambda s, sh: order(s, sh, False))]
    if any(g["id"] == id_ and s.Q[g["set"]]["unit"] == "list" for x in s.steps for g in x["change"]):
        tried.append(("information", information))
    for name, f in tried:
        try:
            got = {i: r["verdict"] for i, r in f(s, MAIN).items()}
        except (Clash, KeyError, ZeroDivisionError, SystemExit):
            out.append(name)
            continue
        plain_ = ("silent", "open") if name == "statistics" else ("silent",)  # few trips: only a yes or a no counts
        if (
            any(v != base[name][i] for i, v in got.items() if v != "silent" and base[name][i] not in plain_)
            or name == "algebra"
            and (what == "change" and [w is None for v in books(s, [MAIN]).values() for _, w in v] != kept_)
        ):
            out.append(name)
    return what, id_, by, out


def mutants(src, which, out_dir=OUT):
    told = dict(kept(src, out_dir).get("spoiled", {}))
    own = {k: {i: r["verdict"] for i, r in v.items()} for k, v in own_sums(src, MAIN, which == "needs").items()}

    def keep_it(**new):
        if kept(src, out_dir):
            keep(src, out_dir, spoiled={**told, **new})

    if which == "needs":  # all turned round at once: no need is a premise of another
        s = spoiled(src, "need", "all")
        flip, count = {"holds": "clash", "clash": "holds"}, [0, 0]
        for l, f in (
            ("order", order),
            ("algebra", algebra),
            ("geometry", geometry),
            ("information", information),
            ("statistics", statistics),
        ):
            got = f(s, MAIN)
            use = [i for i in src.need if own[l][i] in flip and not src.read_off(MAIN, i)]
            deaf = [i for i in use if got[i]["verdict"] != flip[own[l][i]]]
            print(
                "needs turned round, %-11s %d with a yes or a no, %d turned with them%s"
                % (l + ":", len(use), len(use) - len(deaf), "; not: " + " ".join(deaf) if deaf else ""),
                flush=True,
            )
            count = [count[0] + len(use), count[1] + len(use) - len(deaf)]
        return keep_it(needs=count)
    if which == "lean":
        return keep_it(lean=mutants_lean(src))
    todo = (
        [("change", g["id"], None) for s in src.steps for g in s["change"]]
        if which == "changes"
        else [("number", k, f) for k in src.num for f in (F(30), F(1, 30))]
    )
    keeps_ = [w is None for v in books(src, [MAIN]).values() for _, w in v]
    with multiprocessing.Pool(2) as pool:
        got = pool.map(heard, [(src.path, *x, own, keeps_) for x in todo], 4)
    ids = list(dict.fromkeys(i for _, i, _, _ in got))
    ears = {i: sorted(set().union(*[out for _, j, _, out in got if j == i])) for i in ids}
    count = {
        l: sum(l in e for e in ears.values())
        for l in (("order", "algebra", "information", "statistics") if which == "changes" else ("statistics",))
    }
    print(
        "%s spoiled one by one%s: %d; noticed in M's shape by some language: %d (%s)"
        % (
            which,
            "" if which == "changes" else " (30 times too big, 30 times too small)",
            len(ids),
            sum(map(bool, ears.values())),
            ", ".join("%s %d" % x for x in count.items()),
        )
    )
    print("  not noticed: %s" % (" ".join(i for i, e in ears.items() if not e) or "none"))
    keep_it(**{which: [len(ids), sum(map(bool, ears.values())), [i for i, e in ears.items() if not e]]})


def mutants_lean(src, many=9):
    """one change or one number spoiled: does the Lean file still compile?  Each time the file is cut down to the steps,
    the sums that never change, the first theorem and the joints that the thing bears on; a random %d of all that matter
    """
    full = {k: v for k, v in own_sums(src, MAIN, False).items()}
    ways, rng = kept(src).get("ways", {}).get(MAIN, {}), random.Random(829)
    told, hints = lean_hints(src, MAIN, full, ways)
    z3 = z3_of(src)[MAIN]
    bears = {}
    for i in told:
        for u in z3[i]["why"]:
            if u in src.T and u[0] == "S":
                bears.setdefault(("change", u), []).append(i)
        for t in (
            [src.T[i]]
            + [src.T[u] for u in z3[i]["why"] if u in src.T]
            + [v for k, v in src.letters(MAIN).items() if k in names(src.T[i])]
        ):
            for x in names(t) & set(src.num):
                bears.setdefault(("number", x), []).append(i)
    margin = kept(src).get("margins", {})
    numbers = [
        k for k in bears if k[0] == "number" and any(w and w[1] != ["nothing fits"] for w in margin.get(k[1], ()))
    ]
    todo = rng.sample(sorted(k for k in bears if k[0] == "change"), many - 3) + rng.sample(
        sorted(numbers), min(3, len(numbers))
    )

    def compiles(what, id_):
        for by in (None,) if what == "change" else (F(10**7), F(1, 10**7)):
            lean = Lean(spoiled(src, what, id_, by))
            text = "\n".join(
                lean.frame()
                + [ROOTS]
                + lean_shape(lean, MAIN, {i: told[i] for i in bears[what, id_][:3]}, hints)
                + ["end WarpChain"]
            )
            if not run_lean(text, "spoiled_%s.lean" % lid(id_), False, 1)[0]:
                return False
        return True

    with multiprocessing.pool.ThreadPool(2) as pool:
        deaf = [k[1] for k, ok in zip(todo, pool.starmap(compiles, todo, 1)) if ok]
    ok, _, _ = run_lean("\n".join(Lean(src).frame() + [ROOTS, "end WarpChain"]), "whole.lean")
    print(
        "Lean, spoiled one by one: %d of the %d changes and numbers that bear on a joint of M's shape: %s"
        % (len(todo), len(bears), " ".join(i for _, i in todo))
    )
    print(
        "  the file no longer compiles: %d; still compiles: %s; unspoiled it does: %s"
        % (len(todo) - len(deaf), " ".join(deaf) or "none", ok)
    )
    return [len(todo), len(todo) - len(deaf), deaf]


# ------------------------------------------------------------------------------------------------------------- the page
def fill(text, lead=""):
    """plain lines of at most 118 characters; what follows the first line of a point is set in"""
    out, line = [], lead
    for word in text.split():
        if len(line) + len(word) + 1 > 118:
            out.append(line)
            line = " " * len(lead)
        line += ("" if not line.strip() and not line or line == lead or line == " " * len(lead) else " ") + word
    return out + [line]


def listed(some, last=" and "):
    some = list(some)
    return some[0] if len(some) == 1 else ", ".join(some[:-1]) + last + some[-1] if some else "none"


KNOWN = {
    l: w
    for l, w in (
        ("order", "who comes before whom; what follows from bare names, with no sums"),
        ("algebra", "what is equal, lists and energy and signs, for every size at once"),
        ("geometry", "how big, how far, how near; which windows can't meet"),
        ("information", "whether a list is whole; lanes, room, time"),
        ("statistics", "everything; margins; but only as a sample"),
        ("Lean", "proof that can't slip: it checks, it doesn't search"),
    )
}


def white(src):
    """how many times more lanes the README would need to run out while a white edge of known laws lasts, both ends"""
    n, out = {k: float(v) for k, v in src.num.items()}, []
    for end, kinds in (("depth_lo", "K_kinds_lo"), ("depth_hi", "K_kinds_hi")):
        size = own_room(src, n["bits_body"], n[end])[0]
        a, b = (plain(src.letters(MAIN)[k], n) for k in "ab")
        lanes = n[kinds] * n["mix"] * n["K_lines"] * b * a**2 * size**2 / n[end]
        out.append(n["K_out_lo"] * n["bits_body"] / lanes / n["K_white"])
    return out


def page(src, out_dir):
    """LANGUAGES-829.md, from what the runs found; each sentence with a finding in it is said only if it was found"""
    m = kept(src, out_dir)
    if not {"rows", "windows", "lean"} <= set(m):
        print("the page waits for --run and --more")
        return None
    rows, main, c = m["rows"] + m.get("others", []), m["main"], m["counts"]
    mine, s = [r for r in rows if r["shape"] == main], score(rows, main)
    shapes = [sh for sh in m["shape_words"] if any(r["shape"] == sh for r in rows)]
    differ, v, out = [r for r in rows if r["differ"]], s["verdicts"], []
    points = iter(range(1, 20))

    def say(text, lead="", ok=True):
        if ok:
            out.extend(fill(text, "%d. " % next(points) if lead == "#. " else lead))

    owed, must = m["owed"], sorted({x for y in m["end"][main].values() for x in (y or [])})
    marg, sure = m["margins"], m["sure"]
    edge = lambda k, up: (marg["letter " + k][0 if up else 1] or (99,))[0]
    real = [
        k for k, w in marg.items() if not k.startswith("letter ") and any(x and x[1] != ["nothing fits"] for x in w)
    ]
    held = {k: sum(x[0] == k for x in sure.values()) for k in SURE}
    unlike = [i for i, x in sure.items() if x[0] != z3_of(src)[main][i]["sure"]]
    amounts = [r["joint"] for r in mine if any(o.startswith("an amount") for o in r["owes"])]
    edition = (re.findall(r"(\w+) edition", src.c["title"]) or ["first"])[0]
    helps = [x for x in must if x[1:] not in m["strict"]]
    out += ["# LANGUAGES-829: the one statement, checked in six other languages"]
    say(
        "*[Made by `lang_829.py` from the %s edition's `warp_chain.json`; no count or verdict in it is typed, but for "
        "the story in section 3. `CHECK-LANGUAGES-829.md` read the page on the second edition; its reader made this "
        "run, and nobody has read it yet.]* Every joint "
        "of every shape: `LANGUAGES-829.tsv`. The "
        "proofs: `WarpChain.lean`. *E, r, clock, joint, ?thing* as in `STATEMENT-829.md`. *Own sum*: the language "
        "worked it "
        "out by its own road. *Read off*: the shape's letters or a bare ?name settle it. *Silent*: it can't say. "
        "441, 459, "
        "746 hold. *Closed here: which partner, how shares are told apart, the reading at n.*" % edition
    )
    out += ["## 0. What goes against it, first"]
    say(
        "**That they agree says how the statement is written, not how the world is** (441). All read the same file. "
        "What is "
        "wrong or missing there is so in all of them, and an estimate stays one.",
        "#. ",
    )
    say(
        "**Of M's %d joints, %d have no sum in them.** They are read off, any language says the same, and they aren't "
        "counted. Left are %d." % (s["joints"], s["joints"] - s["sums"], s["sums"]),
        "#. ",
    )
    rest = [x for x in owed if x not in must]
    say(
        "**The END asks for less than the trip does** (exact: algebra, Lean). By the file's own changes START leads "
        "to END "
        "with %d ?things. Not among them: %s. So the copy stands at n though the corridor never opened and no energy "
        "was at "
        "hand. The needs do ask for these, but a step's change comes about even if its needs aren't met. *Better:* "
        "let the "
        "change hang on them."
        % (
            len(must),
            listed([x for x in rest if x in ("?stroke", "?supplied", "?gap_held", "?sharing_used", "?entangler")]),
        ),
        "#. ",
        "?stroke" in rest and "?supplied" in rest,
    )
    say(
        "**START leads to END, but only with everything there** (exact: Lean): %d ?things that nobody has, and the "
        "amounts of %s. %d of the ?things no trip can do without; %s only help an amount to be right. Before this "
        "edition 9 were enough, and the way needn't have opened."
        % (len(must), listed(amounts), len(m["strict"]), listed(helps)),
        "#. ",
        src.hangs,
    )
    last = m["places"][-1][1]
    say(
        "**\"Nothing is doubled\" can't be shown from this file** (exact: information). Nothing is lost: each object "
        "sent "
        "through comes out as itself. But no step takes the list from the place it leaves. At the END it stands at "
        "%d places, "
        "in the middle too; the energy's books do say what has left. And a list that is unsettled till n (S03.N5) "
        "can't stand "
        "at two. *Better:* set the place behind to 0, as S12.G4 does for the energy." % len(last),
        "#. ",
        len(last) > 2,
    )
    say(
        "**M's shape stands on the edge of what was worked** (exact). D can only shrink. b can't move at all: above "
        "1 its "
        "window ends (S08.N1), and below 1 the file no longer says that charge has no rest mass so near (S03.N3). So "
        "\"b "
        "0.6 to 1\" (its section 5) is b = 1 till that is worked too; Z3, asked for b = 0.8, says the same.",
        "#. ",
        edge("d", 1) < 1.001 and edge("b", 1) < 1.001 and edge("b", 0) > 0.999,
    )
    say(
        "**M's shape stands inside what was worked, and what was worked is small** (exact). b may go from 0.6 to 1 and "
        "D from 0.5 to 1.65, and no joint turns. The way's width can't move at all: one hole as wide as the README is "
        "all that was worked.",
        "#. ",
        edge("d", 1) > 1.001 and edge("b", 1) > 1.001 and edge("b", 0) < 0.999 and edge("a", 1) < 1.001,
    )
    ends = m["at_ends"]
    say(
        (
            "**At the largest depth alone %s is a clash, not an open joint:** no trip meets it there. It reads \"open\" "
            "because all depths are asked at once."
            + (" The statement says so itself now: there the trip ends at that step." if src.hangs else "")
        )
        % listed(ends["depth_hi"]),
        "#. ",
        bool(ends["depth_hi"]) and not ends["depth_lo"],
    )
    more = m["extra"].get(main, [])
    say(
        "**One thing is taken for granted.** For every joint at once Lean needs %s beside the %d ?things that are "
        "owed: S13 "
        "uses it and no joint of this shape asks for it. No harm here, for the hole is gone by then."
        % (listed("?" + x for x in more), len(owed)),
        "#. ",
        bool(more),
    )
    quiet = [
        (r["shape"], r["joint"])
        for r in m["rows"]
        if r["got"]["Lean"] == "silent" and not any(o.startswith("an amount") for o in r["owes"])
    ]
    say(
        "**Lean doesn't decide.** It is told what to prove, and its kernel checks each step. Of an open joint it "
        "shows that it "
        "follows *with* the ?things; that it doesn't without them is shown by example, in statistics%s. No proof was "
        "found for "
        "%s."
        % (
            " (for %d of the ?things by Lean too)" % len(m["strict"]) if src.hangs else "",
            listed("%s of %s" % (b, a) for a, b in quiet),
        ),
        "#. ",
    )
    say(
        "**Four times a language differed from Z3 at first, and each time the language was wrong** (section 3). "
        "Without Z3 to "
        "hold against I might not have seen it.",
        "#. ",
    )
    out += ["## 1. Do they agree?"]
    say(
        "**%s** In all %d shapes, %d joints each. M's: %d hold, %d clash, %d are open. Each joint with a sum in it "
        "was worked "
        "by at least %d languages beside Z3, by %.1f on average. (The first edition went "
        "through as well%s, by the same program: no difference.)"
        % (
            (
                "Yes. No language disagrees with the %s edition's verdict at any joint." % edition
                if not differ
                else "NOT EVERYWHERE: "
                + "; ".join("%s %s: %s" % (r["shape"], r["joint"], " ".join(r["differ"])) for r in differ)
            ),
            len(shapes),
            s["joints"],
            v["holds"],
            v["clash"],
            v["open"],
            s["least"],
            s["mean"],
            ", and the second" if edition == "third" else "",
        )
    )
    out += [
        "",
        "| language | its own road | M's shape: of %d it spoke, agreed, differed | what it is good for |" % s["sums"],
        "|---|---|---|---|",
    ]
    roads = {
        "order": "one least fixed point; ≤ followed like arrows",
        "algebra": "polynomials, exact fractions; yes = 1, no = 0",
        "geometry": "boxes with exact ends, cut along the depth",
        "information": "different objects sent through, and counted",
        "statistics": "3,000 trips drawn from all the facts allow",
        "Lean": "a theorem a joint, over every ordered field",
    }
    for l in LANGS:
        out.append("| **%s** | %s | %d, %d, %d | %s |" % (l, roads[l], *score(rows, main, l), KNOWN[l]))
    out += ["", "| joints with a sum | Z3 | " + " | ".join(LANGS) + " |", "|---|---|" + "---|" * len(LANGS)]

    def table(some, name):
        kinds = {}
        for r in some:
            if not r["read_off"]:
                kinds.setdefault(
                    (
                        r["z3"],
                        *(
                            (
                                "–"
                                if r["got"][l] == "silent"
                                else "yes" if r["got"][l] == r["z3"] else "**%s**" % r["got"][l]
                            )
                            for l in LANGS
                        ),
                    ),
                    [],
                ).append(name(r))
        return [
            "| %s | %s |" % (" ".join(ids), " | ".join(k))
            for k, ids in sorted(kinds.items(), key=lambda x: (x[0][0] != "holds", x[0][0], -len(x[1])))
        ]

    out += table(mine, lambda r: r["joint"])
    two = [sh for sh in m["shapes"] if sh != main]
    out += table(
        [r for r in rows if r["shape"] in two and r["z3"] == "clash"], lambda r: "%s:%s" % (r["shape"], r["joint"])
    )
    five = [sh for sh in shapes if sh not in m["shapes"]]
    out += [""]
    say(
        "*yes*: its own sum gives Z3's verdict. *–*: silent. The last rows are the clashes of the two other shapes "
        "that went "
        "through all six (%s). The other %d (%s) went through the first five languages: %d joints with a sum, %s."
        % (
            "; ".join("%s, %s" % (sh, m["shape_words"][sh].split(",")[0]) for sh in two),
            len(five),
            " ".join(five),
            sum(score(rows, sh)["sums"] for sh in five),
            "none differs" if not [r for r in differ if r["shape"] in five] else "some differ",
        )
    )
    out += ["## 2. What each found that Z3 wasn't asked"]
    say(
        "*Order.* No circle: a step leans on earlier ones only. The longest chain is the list's own way, %s. Found "
        "again by "
        "leaving out one step after the other: %s. %s change nothing: a break there is seen at their own joints only."
        % (
            " ".join(m["chain"]),
            "the same" if not m["surprises"] else "NOT the same at " + " ".join(m["surprises"]),
            listed(m["idle"]),
        ),
        "- ",
        not src.hangs,
    )
    say(
        "*Order.* No circle: a step leans on earlier ones only. The longest chain is the list's own way, %s. Found "
        "again by leaving out one step after the other: %s. %s change nothing, but if one of their needs isn't met, "
        "the trip ends there."
        % (
            " ".join(m["chain"]),
            "the same" if not m["surprises"] else "NOT the same at " + " ".join(m["surprises"]),
            listed(m["idle"]),
        ),
        "- ",
        src.hangs,
    )
    odd = [(k, st, w) for k, x in m["books"].items() for st, w in x if w != "any state"]
    why = lambda w: (
        "since no poles lay there before"
        if w.startswith("the state")
        else (
            "by the facts, for "
            + w[14:].replace("-feed +glow = 0", "what the write brings is what the hole glows out")
        )
    )
    say(
        "*Algebra.* %s K1 to K8 keep at "
        "every "
        "step, from any state whatever, in every shape; but %s. So that all energy stays the same isn't mere "
        "bookkeeping "
        "at S10. Lean proves it as well."
        % (
            (
                "If every step comes about, the copy is the object, for whatever object."
                if src.hangs
                else "The copy is one product: the object times %s. One of them nought, and no copy." % " ".join(must)
            ),
            "; and ".join("%s at %s only %s" % (k, st, why(w)) for k, st, w in odd),
        ),
        "- ",
    )
    wins = m["windows"]
    win = "; ".join(
        "%s: %s"
        % (
            m["window_words"][w].split("window ")[1].replace(":", ",", 1),
            " ".join(i for i, x in e.items() if x == "empty") or "none, **it meets them all**",
        )
        for w, e in wins.items()
    )
    say(
        "*Geometry.* The six windows, laid over every need that speaks of an amount, one need at a time, all letters "
        "free. No "
        "place in common: window "
        "%s.%s"
        % (
            win,
            (
                ""
                if not any(x == "not settled" for e in wins.values() for x in e.values())
                else " (Some pairs aren't settled.)"
            ),
        ),
        "- ",
    )
    a, b = m["rooms"]["depth_lo"], m["rooms"]["depth_hi"]
    say(
        "*Information.* From light's speed, gravity and h alone: r = %.4g; %.4g m, E = %.4g; %.4g J, and 4 ln 2 = "
        "%.6f lanes × "
        "clocks × energy a bit; the file has the same to 2 in 100,000. To run out in the %d clocks that a known white "
        "edge lasts at the most M's README would need %.0e; %.0e times the lanes it has."
        % (a[0], b[0], a[1], b[1], a[2], src.num["K_white"], *white(src)),
        "- ",
    )
    say(
        "*Statistics.* How sure is what holds, found by leaving out one fact after the other: %s. Z3's count is the "
        "same%s. **The "
        "whole is as sure as its weakest leg, and that is none:** %d ?things, and the amounts of %s. Of %d "
        "numbers "
        "the size of %d matters to what holds in M's shape: %s. Any other alone may be a million times too big or "
        "small, and "
        "no joint turns, though some then no longer fit one another."
        % (
            listed("%d %s" % (held[k], k) for k in SURE if held[k]),
            " but at " + listed(unlike) if unlike else "",
            len(owed),
            listed(amounts),
            c["numbers"],
            len(real),
            listed(real),
        ),
        "- ",
    )
    say(
        "*Lean.* %d theorems, %s, over every ordered field: so for the real numbers, roots and all. **The first is "
        "`%s_START_to_END`:** with the %d ?things of the product, and no step taken as gone through, START; S01; … "
        "S16 leads "
        "to END. The second, `%s_every_joint`: with all %d, and the amounts of %s as asked, all %d joints hold at once."
        % (
            m["lean"]["theorems"],
            "all accepted" if m["lean"]["ok"] else "NOT ALL ACCEPTED: " + " ".join(m["lean"]["bad"]),
            main,
            len(must),
            main,
            len(owed) + len(more),
            listed(amounts),
            s["joints"],
        ),
        "- ",
        not src.hangs,
    )
    say(
        "*Lean.* %d theorems, %s, over every ordered field: so for the real numbers, roots and all. **The first is "
        "`%s_START_to_END`:** with the %d ?things, and the amounts of %s as asked, every step comes about and the END "
        "is reached. The second, `no_short_cut`, holds for any shape: a trip that arrives has met every need of every "
        "step. The third, `%s_can_t_do_without`: it has had %d of the ?things, whatever the amounts are."
        % (
            m["lean"]["theorems"],
            "all accepted" if m["lean"]["ok"] else "NOT ALL ACCEPTED: " + " ".join(m["lean"]["bad"]),
            main,
            len(must),
            listed(amounts),
            main,
            len(m["strict"]),
        ),
        "- ",
        src.hangs,
    )
    out += ["## 3. Where one differed on the way, and why"]
    out += [
        "| joint | who said what | whose fault |",
        "|---|---|---|",
        "| S04.N4 | statistics: clash, 0 of 663 trips | its own: a window 0.0004 wide in a range of 1e40 is "
        "never hit by "
        "chance. Now ranges are cut at the needs' own borders |",
        "| S10.N2 of T781 | geometry: open | its own: a box had forgotten that two of its sides are one letter. "
        "Now it has "
        "to name a real place on both sides |",
        "| S13.N1, S15.N1, S17.N1 of M830f | order, algebra: hold | their own: they took S12 as gone through, "
        "and there it "
        "can't be. Now they are silent unless they can tell |",
        "| S06.N8 | information: holds | its own: it hadn't asked for the ?thing in the need itself |",
    ]
    say(
        "In the second edition itself no wrong verdict was found, but five gaps in what it *said*. The third has closed "
        "them: a step hangs on its needs, the list leaves the place it has passed, b has its window, the law found for "
        "M's 850 is a test told by depth and no need, and ?hole_ended is asked for where it is used."
        if src.hangs
        else "In the second edition itself I found no wrong verdict. Points 3 to 7 above are gaps in what it *says*."
    )
    out += ["## 4. How to check a part yourself", "```"]
    out += [
        "python3 lang_829.py --part S10.N10       one joint in every language, with a Lean proof of just that joint",
        "python3 lang_829.py --part S06.N4 H823   the same in another shape;  --part S12: a whole step",
        "python3 lang_829.py --part K2            what never changes, at every step;  --part G20;  --part let_out",
        "lean WarpChain.lean                      all proofs again, without this program (Lean 4, core only)",
        "python3 lang_829.py --run                anew after a change of the file; then --all, --more; under a "
        "minute each",
        "```",
    ]
    sp = m.get("spoiled", {})
    if {"needs", "changes", "numbers", "lean"} <= set(sp):
        say(
            "*Spoiled on purpose* (`--mutants`). Needs turned round: %d verdicts of %d turn with them. Changes made "
            "wrong: %d of "
            "%d are noticed; the rest are START's noughts and lines that no joint of M's shape reads. Numbers 30 "
            "times too big "
            "or small: %d of %d. Changes and numbers spoiled in the Lean file, drawn at random: %d of %d stop it.%s"
            % (
                sp["needs"][1],
                sp["needs"][0],
                sp["changes"][1],
                sp["changes"][0],
                sp["numbers"][1],
                sp["numbers"][0],
                sp["lean"][1],
                sp["lean"][0],
                " Not: " + " ".join(sp["lean"][2]) + "." if sp["lean"][2] else "",
            )
        )
    out += ["## 5. The trip in one paragraph, from the same file"]
    say(m["words"])
    out += ["## 6. For M, in plain words"]
    say(
        "You asked for one statement that can be checked in any mathematical language. It can. Six languages went "
        "over it, each "
        "by its own road, and at no joint do they contradict one another. That is your method from the first index, "
        "used on "
        "the trip. It says the statement is sound as a piece of writing, not that the trip works. A proof program "
        "accepts the "
        "sentence itself: give the missing things, and the start leads to the end. The languages saw three things we "
        "hadn't "
        "written down. On paper the end can be reached without the corridor ever opening, so the steps have to be tied "
        "together more tightly. The list is never said to leave the place it has passed. And your shape stands right "
        "at the "
        "edge of what we've worked. None of this goes against your picture. It is ours to write better.",
        "",
        not differ and not src.hangs,
    )
    say(
        "You asked for one statement that any mathematical language can check. Here it is again, mended. Six languages "
        "went over it, each by its own road, and none contradicts another. That says it is written soundly, not that "
        "the trip works: they all read the same file. The last time they found that on paper your copy could stand at "
        "n though the corridor never opened. That is closed. Now each step waits for all that it needs, and a proof "
        "program has checked two things: with everything there, your trip gets from its start to its end; and there is "
        "no short cut. Everything means twenty-three things that nobody has yet, and two amounts that nobody has "
        "measured. One thing goes against us at the largest reach of the bulk. You have said what keeps the edge open: "
        "the corridor itself. The one law we have found that would do it is far too weak there. At a reach of up to "
        "two millionths of a "
        "millimetre it may just do. So a better law is still owed, and that is ours to find.",
        "",
        not differ and src.hangs and len(must) == 23 and len(amounts) == 2 and any(s.get("test") for s in src.steps),
    )
    path = page_file(out_dir, "LANGUAGES-829.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    long = [i + 1 for i, x in enumerate(out) if len(x) > 121 and not x.startswith("|")]
    print("%s: %d lines%s" % (path, len(out), "; too long: %s" % long if long else ""))
    return out


def main(argv):
    args, path, out_dir = list(argv), None, None
    for flag in ("--source", "--out"):
        if flag in args:
            i = args.index(flag)
            value = os.path.abspath(args[i + 1])
            del args[i : i + 2]
            path, out_dir = (value, out_dir) if flag == "--source" else (path, value)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    os.makedirs(WORK, exist_ok=True)
    out_dir = out_dir or (OUT if path is None else os.path.dirname(path))
    src, what, rest = Source(path), args[0], args[1:]
    if what in ("--run", "--all", "--more"):
        m = (
            run(src, rest or [MAIN, *OTHERS], out_dir)
            if what == "--run"
            else (run_others if what == "--all" else run_more)(src, out_dir)
        )
        if m is None:
            return 0
        for sh in dict.fromkeys(r["shape"] for r in m.get("rows", []) + m.get("others", [])):
            both = m.get("rows", []) + m.get("others", [])
            print(
                "%-6s %d joints, %d with a sum: " % (sh, score(both, sh)["joints"], score(both, sh)["sums"])
                + ", ".join(
                    "%s %d of %d" % (l, score(both, sh, l)[1], score(both, sh, l)[0])
                    for l in LANGS
                    if score(both, sh, l)[0]
                )
            )
        for r in m.get("rows", []) + m.get("others", []):
            for l in r["differ"]:
                print("DIFFERS: %s %s, %s says %s, Z3 %s" % (r["shape"], r["joint"], l, r["got"][l], r["z3"]))
        if "lean" in m:
            print(
                "Lean: %d theorems, %s"
                % (m["lean"]["theorems"], "all accepted" if m["lean"]["ok"] else m["lean"]["bad"])
            )
        page(src, out_dir)
        return 0
    if what == "--part":
        return part(src, rest[0], rest[1] if len(rest) > 1 else MAIN) if rest else 1
    if what == "--words":
        print("\n".join(fill(words(src, z3_of(src)[MAIN]))))
        return 0
    if what == "--page":
        return 0 if page(src, out_dir) else 1
    if what == "--selftest":
        bad = selftest(src)
        print("all good" if not bad else "%d BAD" % bad)
        return bad
    if what == "--mutants":
        for which in rest or ("needs", "changes", "numbers", "lean"):
            mutants(src, which, out_dir)
        return 0
    print("unknown: %s" % what)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
