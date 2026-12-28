#!/usr/bin/env python3
"""chain_829.py -- the warp chain as one statement, checked by machine (item 829).  The statement is warp_chain.json.
Third edition.  A step comes about only if all that it needs is met; if not, the trip ends there.  So the END is reached
only if every need of every step is met: no step can be skipped.

This program knows nothing about the chain but what that file says.  It
  --numbers    works the numbers out by running the record's own scripts (read only) and looks up every quoted number on
               its page, word for word; writes numbers_829.json, which the rest reads
  --run        (a) runs each shape at both ends of the bulk's depth, for the body and for the register's example README
  --check      (b) checks every joint with Z3, for every depth at once: does NEED follow from the start, the changes
               before it, the facts and the shape?  holds / clash / open.  Then the trip as a whole: where it ends, or
               all that has to be there.  And apart from all that, the tests that stand beside a step (a law that we put
               in by hand: does it bear what is asked?), at each end of the depth.  Writes joints_829.tsv
               --check M830 M830f: these shapes only; --check example, light, between: other sizes, another carrier
  --letters    (c) which settings of the letters meet everything that is shown, if every missing thing were there; if
               none, the smallest sets that can't be met together
  --words      (d) the whole statement in plain sentences
  --selftest   (e) is it sound: no set of facts contradicts itself; Z3's verdicts against plain arithmetic; what never
               changes doesn't; known clashes are found
  --mutants    (e) every condition and every number made wrong: who notices?  One kind at a time, each under a minute:
               --mutants needs, facts, changes, numbers.  It needs --check first
Words.  holds: NEED follows, and is no surer than the weakest fact it leans on (the least sure of a smallest set of
facts that will do, sure ones taken first).  clash: NEED can't be met; a smallest set that clashes is named.  open:
neither; then the ?things that would close it are named, or the letters it hangs on.  A joint is asked by itself: the
steps before it are taken as gone through (else all would hang on S01), so each clash is told where it is.  What
the whole owes is in --check's last lines.  It sees whether the steps fit as written.
It can't see a step or a debt that nobody wrote down, nor how good a page is that a number was read from.
exact: the logic, on the statement as written.  Not more: an estimate in the file stays one (M 441).
Its file and what it writes lie beside it, or in data/ beside it.  The record's pages are found from its own place, or
by the variable DOCKET68.  Needs z3 (pip z3-solver), numpy, scipy.
Closed here: how shares are found or read, coupled sides, quiet light.
"""
import ast
import functools
import hashlib
import importlib
import json
import math
import os
import re
import sys
import time
from fractions import Fraction

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "warp_chain.json")) else os.path.join(HERE, "data")


def find_record():
    """the folder with the record's pages: the one above lemmas/, or the one that DOCKET68 names, or the usual place"""
    for path in (os.path.dirname(HERE), os.environ.get("DOCKET68", ""),
                 "/home/user/Claude-Method-Works/research/warp-drive/docket68"):
        if os.path.exists(os.path.join(path, "WARPTHEOREM.md")) and os.path.isdir(os.path.join(path, "lemmas")):
            return path
    raise SystemExit("the record's pages aren't found: set DOCKET68 to their folder")


RECORD = find_record()
SURE = ["exact", "computed", "READ", "estimate", "recalled", "deduced", "assumed", "yours", "none"]
MAIN = "M830"


def load():
    with open(os.path.join(DATA, "warp_chain.json"), encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------- the record's own numbers
class Record:
    """names of the record's scripts, imported when first asked for"""

    def __getitem__(self, name):
        if name in ("min", "max", "sum", "abs", "float"):
            return getattr(__import__("builtins"), name)
        if name == "pi":
            return math.pi
        if name == "math":
            return math
        if name == "num":
            return lambda pattern, text: float(re.search(pattern, text).group(1))
        if name == "near_ring":
            return near_ring
        if os.path.exists(os.path.join(RECORD, "lemmas", name + ".py")):
            sys.path.insert(0, os.path.join(RECORD, "lemmas"))
            try:
                return importlib.import_module(name)
            finally:
                sys.path.pop(0)
        raise KeyError(name)


def near_ring(waist, b, load_):
    """823's ring, 1.5 to 4 waists out: its weight in E x depth/size, the planes' distance; it must stand"""
    rec = Record()["check_turn_823"]
    ring = (load_, 1.5 * waist, 4 * waist)
    k = rec.Shake(waist, b, n=250, ring=ring)
    if max(k.grow(lobes) for lobes in range(3)) > 0:
        raise ValueError("this ring doesn't hold")
    return 4 * math.pi * float((k.wt * k.A["m"]).sum()) / math.pi**2, float(rec.gap(waist, b, True, 80.0, ring))


def flat(text):
    return re.sub(r"\s+", " ", text)


def work_out(chain):
    """every number: by the record's scripts, or read on a page where its words must stand"""
    out, sure = {}, []
    for name, n in chain["given"]["numbers"].items():
        t = time.time()
        if "from" in n:
            tree = ast.walk(ast.parse(n["from"], mode="eval"))
            made = {x.id for x in ast.walk(ast.parse(n["from"], mode="eval")) if isinstance(x, ast.Name)
                    and isinstance(x.ctx, ast.Store)}
            known = {x.id: Record()[x.id] for x in tree if isinstance(x, ast.Name) and x.id not in made}
            v = float(eval(n["from"], {"__builtins__": {}, **known}))                       # our own file's expressions
            how = "by script"
        else:
            v, how = float(n["value"]), "read"
        if "quote" in n:
            where, words = n["quote"]
            with open(os.path.join(RECORD, where), encoding="utf-8") as f:
                if flat(words) not in flat(f.read()):
                    raise SystemExit("%s: its words don't stand in %s" % (name, where))
            how += ", words found"
        out[name] = v
        sure.append("%-13s %-12.6g %-20s %4.1fs  %s" % (name, v, how, time.time() - t, n["words"]))
    with open(os.path.join(DATA, "numbers_829.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    return sure


def numbers(chain):
    path = os.path.join(DATA, "numbers_829.json")
    if not os.path.exists(path):
        work_out(chain)
    with open(path, encoding="utf-8") as f:
        got = json.load(f)
    if set(got) != set(chain["given"]["numbers"]):
        raise SystemExit("numbers_829.json is out of date: run --numbers")
    return {k: Fraction("%.9g" % v) for k, v in got.items()}


# ------------------------------------------------------------------------------------------------- the small language
@functools.lru_cache(None)
def tree(expr):
    return ast.parse(expr, mode="eval").body


@functools.lru_cache(None)
def names(expr):
    return frozenset(n.id for n in ast.walk(tree(expr)) if isinstance(n, ast.Name))


class ToZ3:
    """an expression of the file as a Z3 term"""

    def __init__(self, z3, env, extra):
        self.z, self.env, self.extra = z3, env, extra

    def __call__(self, expr):
        return self.go(tree(expr))

    def go(self, n):
        z = self.z
        if isinstance(n, ast.BoolOp):
            return (z.And if isinstance(n.op, ast.And) else z.Or)([self.go(v) for v in n.values])
        if isinstance(n, ast.UnaryOp):
            return z.Not(self.go(n.operand)) if isinstance(n.op, ast.Not) else -self.go(n.operand)
        if isinstance(n, ast.Compare):
            a, b = self.go(n.left), self.go(n.comparators[0])
            return {ast.Eq: lambda: a == b, ast.Lt: lambda: a < b, ast.LtE: lambda: a <= b, ast.Gt: lambda: a > b,
                    ast.GtE: lambda: a >= b}[type(n.ops[0])]()
        if isinstance(n, ast.BinOp):
            a = self.go(n.left)
            if isinstance(n.op, ast.Pow):
                p = ast.literal_eval(n.right)
                if p == 0.5:                                                 # a root: a new number whose square it is
                    r = z.FreshReal("root")
                    self.extra.append(z.And(r >= 0, r * r == a))
                    return r
                out = a
                for _ in range(p - 1):
                    out = out * a
                return out
            b = self.go(n.right)
            return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                    ast.Div: lambda: a / b}[type(n.op)]()
        if isinstance(n, ast.Constant):
            return z.BoolVal(n.value) if isinstance(n.value, bool) else z.RealVal(Fraction(str(n.value)))
        if isinstance(n, ast.Name):
            if n.id in ("yes", "no"):
                return z.BoolVal(n.id == "yes")
            return self.env(n.id)
        raise ValueError(ast.dump(n))


class Plain:
    """the same expressions in plain arithmetic, equal to one part in a million"""

    def __init__(self, env):
        self.env = env

    def __call__(self, expr):
        return self.go(tree(expr))

    def go(self, n):
        if isinstance(n, ast.BoolOp):
            return (all if isinstance(n.op, ast.And) else any)(self.go(v) for v in n.values)
        if isinstance(n, ast.UnaryOp):
            return not self.go(n.operand) if isinstance(n.op, ast.Not) else -self.go(n.operand)
        if isinstance(n, ast.IfExp):
            return self.go(n.body) if self.go(n.test) else self.go(n.orelse)
        if isinstance(n, ast.Compare):
            a, b = self.go(n.left), self.go(n.comparators[0])
            if isinstance(a, bool) or isinstance(b, bool):
                return a == b
            if a is None or b is None:                                                # an amount this shape doesn't have
                return False
            same = abs(a - b) <= 1e-6 * max(abs(a), abs(b))
            return {ast.Eq: same, ast.Lt: a < b and not same, ast.LtE: a < b or same, ast.Gt: a > b and not same,
                    ast.GtE: a > b or same}[type(n.ops[0])]
        if isinstance(n, ast.BinOp):
            a, b = self.go(n.left), self.go(n.right)
            return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b, ast.Div: lambda: a / b,
                    ast.Pow: lambda: a**b}[type(n.op)]()
        if isinstance(n, ast.Call):
            return min(self.go(x) for x in n.args)
        if isinstance(n, ast.Constant):
            return n.value
        if n.id in ("yes", "no"):
            return n.id == "yes"
        return self.env[n.id]


class Run:
    """one shape at one size and depth, in numbers; `lack`: ?things that aren't there; `other`: amounts set by hand.
    at: the state before each step if all steps before went through; ends: the first need that isn't met, or None"""

    def __init__(self, chain, num, letters, bits, depth, lack=(), other=None):
        Q = chain["quantities"]
        self.x = x = {k: float(v) for k, v in num.items()}
        x.update({k: k not in lack for k, q in Q.items() if q["group"] == "thing"})
        rule = {f["expr"].split(" == ")[0]: f["expr"].split(" == ", 1)[1] for f in chain["given"]["facts"]
                if re.match(r"\w+ == \(", f["expr"]) and Q[f["expr"].split()[0]]["unit"] == "yes/no"}
        todo = {k: q["value"] for k, q in Q.items() if "value" in q}
        todo.update(rule)
        todo.update(letters)
        todo.update({"bits": bits, "depth": depth})
        todo.update(other or {})
        if "m" not in todo:
            todo["m"] = "lump*e"
        self.say = say = Plain(x)
        while todo:
            ready = [k for k, e in todo.items() if not names(e) & set(todo)]
            if not ready:
                raise SystemExit("these hang on one another: %s" % sorted(todo))
            for k in ready:
                x[k] = say(str(todo.pop(k)))
        self.at, self.ends = [], None
        for s in chain["steps"]:
            self.at.append(dict(x))
            self.ends = self.ends or next((n["id"] for n in s["need"] if not say(n["expr"])), None)
            x.update({g["set"]: say(g["to"]) for g in s["change"]})
        self.at.append(dict(x))
        self.false = [f["id"] for f in chain["given"]["facts"] if not Plain(self.at[0])(f["expr"])]

    def need(self, k, expr):
        return Plain(self.at[k])(expr)


# ------------------------------------------------------------------------------------- the statement as a set of facts
class Item:
    """one piece: id, what it says (raw; and with the shape's plain letters put in), its variables, how sure"""
    __slots__ = ("id", "raw", "term", "vars", "sure", "kind", "hard")

    def __init__(self, id_, raw, sure, kind):
        self.id, self.raw, self.sure, self.kind = id_, raw, sure, kind
        self.term, self.vars, self.hard = raw, frozenset(), 0


class Statement:
    """the chain for one shape and one size, as facts over x(0), x(1) ... x(K)"""

    def __init__(self, chain, num, bits, letters, depth=None, wrong=None):
        import z3
        self.runs = self.examples(chain, num, bits, letters, wrong or {}, (depth,) if depth else (
            "depth_lo", "depth_hi")) if "a" in letters and type(bits) is str else []
        self.z, self.c, self.num, self.wrong = z3, chain, dict(num), wrong or {}
        if self.wrong.get("number"):
            k, f = self.wrong["number"]
            self.num[k] = self.num[k] * f
        self.Q, self.letters = chain["quantities"], letters
        self.state = {k for k, q in self.Q.items() if q["group"] == "state" and k != "object"}
        self.things = {k for k, q in self.Q.items() if q["group"] == "thing"}
        self.yes = {k for k, q in self.Q.items() if q["unit"] == "yes/no"}
        self.var, self.items, self.gave_up = {}, [], 0
        self.fixed(bits, depth)
        self.put_in = self.plain(dict(bits=bits, depth=depth))
        for f in chain["given"]["facts"]:
            self.add(f["id"], self.turned(f), f["status"], "fact")
        for i in self.items:
            self.settle(i)
        self.now = {k: 0 for k in self.state}                                  # which version of a quantity is current
        self.at, self.new = [], []
        for s in chain["steps"]:
            self.at.append(dict(self.now))                                                  # the state before this step
            self.step(s)
        self.at.append(dict(self.now))

    def examples(self, chain, num, bits, letters, wrong, depths):
        """the same shape in numbers: all ?things there, at both depths; one ?thing missing; amounts otherwise"""
        if wrong and not any(n["id"] == wrong.get("id") for s in chain["steps"] for n in s["need"]):
            return []
        things = [k for k, q in chain["quantities"].items() if q["group"] == "thing"]
        out = [Run(chain, num, letters, bits, d) for d in depths]
        for d in depths:
            out += [Run(chain, num, letters, bits, d, other={k: v}) for k, v in
                    (("leak", "1"), ("alike", "0"), ("thick", "thick_hi"), ("rim", "0"), ("rim", "1"), ("life", "1e60"))]
        out += [Run(chain, num, letters, bits, depths[0], lack=(x,)) for x in things]
        return [x for x in out if not x.false]

    def turned(self, cond):
        return "not (%s)" % cond["expr"] if cond["id"] == self.wrong.get("id") else cond["expr"]

    def v(self, name, when=None):
        z = self.z
        if name in self.num:
            return z.RealVal(self.num[name])
        key = "%s@%d" % (name, (when or self.now)[name]) if name in self.state else name
        if key not in self.var:
            self.var[key] = z.Bool(key) if name in self.yes else z.Real(key)
        return self.var[key]

    def term(self, expr, when=None):
        extra = []
        t = ToZ3(self.z, lambda name: self.v(name, when), extra)(expr)
        return self.z.And([t] + extra) if extra else t

    def speaks_of(self, term):
        got, todo, seen = set(), [term], set()
        while todo:
            x = todo.pop()
            if x.get_id() in seen:
                continue
            seen.add(x.get_id())
            if self.z.is_const(x) and x.decl().kind() == self.z.Z3_OP_UNINTERPRETED:
                got.add(x.decl().name())
            todo += x.children()
        return frozenset(got)

    def settle(self, i):
        """the shape's plain letters put in"""
        i.term = self.z.simplify(self.z.substitute(i.raw, *self.put_in)) if self.put_in else i.raw
        i.vars = self.speaks_of(i.term)
        i.hard = 0 if self.straight(i.term) else 2 if i.kind == "letter" else 1
        return i

    def straight(self, term):
        """no product of two unknowns in it"""
        if self.z.is_mul(term) and sum(not self.z.is_rational_value(x) for x in term.children()) > 1:
            return False
        return not self.z.is_app_of(term, self.z.Z3_OP_POWER) and all(self.straight(x) for x in term.children())

    def weakest(self, sure, expr):
        """a condition is no surer than the numbers in it"""
        n = self.c["given"]["numbers"]
        return max([sure] + [n[x]["status"] for x in names(expr) if x in n], key=SURE.index)

    def add(self, id_, expr, sure, kind):
        self.items.append(Item(id_, self.term(expr), self.weakest(sure, expr) if kind != "size" else sure, kind))

    def fixed(self, bits, depth):
        """ranges, the size, the shape's letters"""
        for k, q in self.Q.items():
            if "range" in q:
                lo, hi = (str(x) for x in q["range"])
                self.add("range of " + k, "%s >= %s and %s <= %s" % (k, lo, k, hi), "exact", "range")
        for k in ("size", "depth", "bits", "full", "a", "e", "tracks", "T"):
            self.add("range of " + k, k + " > 0", "exact", "range")
        if isinstance(bits, tuple):
            self.add("size", "bits >= %s and bits <= %s" % bits, "exact", "size")
        else:
            self.add("size", "bits == " + bits, "exact", "size")
        if depth:
            self.add("depth", "depth == " + depth, "exact", "size")
        for k, e in self.letters.items():
            self.add(k, k if e == "yes" else "not " + k if e == "no" else "%s == %s" % (k, e), "exact", "letter")

    def plain(self, sizes):
        """sizes that are given, and letters that are a yes, a no or a bare number"""
        z = self.z
        out = [(self.v(k), z.RealVal(self.num[x])) for k, x in sizes.items() if isinstance(x, str)]
        for k, e in self.letters.items():
            if e in ("yes", "no"):
                out.append((self.v(k), z.BoolVal(e == "yes")))
            elif not names(e) & set(self.Q):
                v = eval(e, {"__builtins__": {}}, self.num)
                out.append((self.v(k), z.RealVal(Fraction(str(v)) if not isinstance(v, Fraction) else v)))
        return out

    def step(self, s):
        """CHANGE as facts, the step taken as gone through; all new values from those before the step"""
        before, new = dict(self.now), []
        for g in s["change"]:
            new.append((g, self.term(g["to"] if g["id"] != self.wrong.get("id") else "(%s) + 1" % g["to"], before)))
        for g, t in new:
            self.now[g["set"]] = before[g["set"]] + 1
            self.new.append((self.v(g["set"]), t))
            sure = g["status"] if g["status"] == "none" else self.weakest(g["status"], g["to"])     # as for a fact
            self.items.append(self.settle(Item(g["id"], self.v(g["set"]) == t, sure, "change")))

    # -------------------------------------------------------------------------------------------------- asking
    def sat(self, terms, ms=400):
        """True, False or None (Z3 gives up)"""
        z = self.z
        for make in (lambda: z.SolverFor("QF_NRA"), z.Solver):
            s = make()
            s.set("timeout", ms)
            s.add(*terms)
            r = s.check()
            if r != z.unknown:
                return r == z.sat
        self.gave_up += 1
        return None

    def rings(self, used, items):
        """what can bear on it: first what shares a variable with it, then what shares one with that, and so on"""
        got, todo, rest = [], set(used), [i for i in items if i.vars or not self.z.is_true(i.term)]
        while True:
            hit = [i for i in rest if i.vars & todo or not i.vars]
            if not hit:
                return
            got += hit
            rest = [i for i in rest if not (i.vars & todo or not i.vars)]
            for i in hit:
                todo |= i.vars
            yield list(got)

    def smallest(self, target, used, items):
        """a smallest set of items that contradicts the target, sure ones kept first; None if there is none"""
        keep = None
        plain = [i for i in items if not i.hard]
        for pool, most in ((plain, 999), ([i for i in items if i.hard < 2], 999), (items, 60)):
            for some in self.rings(used, pool):
                if len(some) > most:
                    break
                if self.sat([i.term for i in some] + target) is False:
                    keep = some
                    break
            if keep is not None:
                break
        if keep is None:
            return None
        rank = lambda i: (i.kind == "thing", i.sure == "none", i.kind in ("fact", "change"),
                          SURE.index(i.sure))
        keep.sort(key=rank, reverse=True)
        lump = len(keep) // 2
        while lump:                                                                # drop in lumps, at last one by one
            j = 0
            while j < len(keep):
                less = keep[:j] + keep[j + lump:]
                if self.sat([i.term for i in less] + target) is False:
                    keep = less
                else:
                    j += lump
            lump = lump // 2 if lump > 1 else 0
        return keep

    def letters_of(self, core, goal):
        """which of the shape's letters the set really needs"""
        said = set().union(*[self.speaks_of(i.raw) for i in core], self.speaks_of(goal))
        mine = [i for i in self.items if i.kind == "letter" and i.id in said]
        base = [i.raw for i in core] + [goal]
        base += [i.raw for i in self.items if i.id in ("size", "depth") and i not in core]
        if self.sat(base + [i.raw for i in mine]) is not False:
            return [i.id for i in mine if i not in core]
        for i in list(mine):
            if self.sat(base + [x.raw for x in mine if x is not i]) is False:
                mine.remove(i)
        return [i.id for i in mine if i not in core]

    def before(self, k):
        """what may be used at step k: facts, letters, and the changes of earlier steps"""
        early = {g["id"] for s in self.c["steps"][:k] for g in s["change"]}
        return [i for i in self.items if i.kind != "change" or i.id in early]

    def granted(self):
        return [self.settle(Item("?" + n, self.v(n), "none", "thing")) for n in sorted(self.things)]

    def judge(self, need, k):
        """one joint: verdict, how sure, what it leans on"""
        z, raw = self.z, self.term(self.turned(need), self.at[k])
        goal = self.settle(Item(need["id"], raw, "exact", "need"))
        no, yes, items = [z.simplify(z.Not(goal.term))], [goal.term], self.before(k)
        seen = {x.need(k, self.turned(need)) for x in self.runs}
        for verdict, target, said in (("holds", no, z.Not(raw)), ("clash", yes, raw)):
            if (verdict == "clash") in seen:                                      # an example in numbers says otherwise
                continue
            core = self.smallest(target, goal.vars, items) if not z.is_true(target[0]) else None
            if z.is_false(target[0]):
                core = []
            if core is not None:
                return dict(verdict=verdict, owes=[], shown=True, **self.lean(core, need, said))
        shown = seen == {True, False}                                          # open for certain: both have an example
        core = self.smallest(no, goal.vars, items + self.granted())
        if core is not None:
            return dict(verdict="open", sure="", why=sorted(i.id for i in core if i.kind in ("fact", "change")),
                        owes=[i.id for i in core if i.kind == "thing"], after=[], shown=shown)
        loose = sorted(n for n in names(need["expr"]) if n in self.Q and n not in self.letters and n not in self.state)
        return dict(verdict="open", sure="", why=[], owes=["an amount: " + ", ".join(loose)], after=[], shown=shown)

    def lean(self, core, need, said):
        """how sure, what it leans on, and after which steps (of those it isn't said again how sure they are)"""
        letters = self.letters_of(core, said)
        sure = [i.sure for i in core if not (i.kind == "change" and i.sure == "none") and i.id != "range of depth"]
        sure += [i.sure for i in self.items if i.kind == "letter" and i.id in letters]
        after = {i.id[:3] for i in core if i.kind == "change"} - {self.c["steps"][0]["id"]}
        return dict(sure=self.weakest(max(sure, key=SURE.index, default="exact"), need["expr"]), after=sorted(after),
                    why=sorted(i.id for i in core if i.kind in ("fact", "change")) + letters)

    def keeps(self):
        """what never changes, step by step; where it breaks"""
        z, bad, items = self.z, [], self.items
        for inv in self.c["invariants"]:
            wrong = inv["id"] == self.wrong.get("id")
            for k in range(len(self.c["steps"])):
                if k == 0 and inv["form"] != "true":
                    continue
                a = self.term(self.turned(inv) if inv["form"] == "true" else inv["expr"], self.at[k + 1])
                if inv["form"] != "true":
                    b = self.term(inv["expr"], self.at[k])
                    a = (a == b + (1 if wrong else 0)) if inv["form"] == "same" else (a < b if wrong else a >= b)
                goal = self.settle(Item(inv["id"], a, "exact", "need"))
                if not z.is_true(goal.term) and self.smallest([z.Not(goal.term)], goal.vars, items) is None:
                    bad.append("%s at %s" % (inv["id"], self.c["steps"][k]["id"]))
        return bad


def whole(chain, got):
    """the trip as a whole.  A step comes about only if all its needs are met.  So the END is reached only if every joint
    is met: the ?things that this takes, the joints that hang on an amount, and the first joint that can't be met"""
    ids = [n["id"] for s in chain["steps"] for n in s["need"]]
    owes = [(i, o) for i in ids for o in got[i]["owes"]]
    return dict(things=sorted({o for _, o in owes if o[0] == "?"}), amounts=[i for i, o in owes if o[0] != "?"],
                ends=next((i for i in ids if got[i]["verdict"] == "clash"), None))


# ------------------------------------------------------------------------------------- what the letters may be
LEMMAS = (("L1", "depth >= 50000000*size", ("G01",), "the bulk is 5e7 times deeper than a body's README is wide"),
          ("L2", "q <= 1e12", ("G01", "G03", "L1"), "no tube has more than 1e12 lines"),
          ("L3", "gather or lump <= 0.000001", ("G04", "G05", "G06", "G12", "G15", "L2"),
           "part by part, less than a millionth of a body's README is in the middle at one moment"),
          ("L4", "a > waist_hi or b > K_snap or free <= 7.8", ("G08",), "how far apart such a bare tube has its planes"),
          ("L5", "not stand_full or d > K_run_hi*a or w*depth <= K_ring_hi*size", ("G19",),
           "round a hole of E, at a distance at which the opening was run, the ring is a light one"),
          ("L6", "not stand_full or d > K_run_hi*a or w*w*depth*50000000 <= K_ring_hi**2*size", ("G19", "L1", "L5"),
           "and so its weight squared is small"),
          ("L7", "not stand_full or d > K_run_hi*a or rs <= 0.5", ("G09", "G19", "L4", "L6"),
           "and gives not half of the pull that an empty tube needs"),
          ("L8", "not stand_free or d < K_run_lo*a", ("G08", "G16"),
           "a bare tube stands only at a distance nearer than the opening was run at"))


WEAKER = {"S11.N2": "not same or (lump >= 1 and e >= 1)", "S13.N3": "beside == 0"}     # these follow, without products
FAMILIES = (("any", ()), ("a tube", ("not into",)), ("a tube, part by part", ("not into", "not gather")),
            ("a second hole", ("not same", "m > 0")), ("nothing in the middle", ("m == 0",)),
            ("not charge", ("not charge",)))


def pieces(st, i):
    """a fact as its parts: `x is (A and B)` gives x -> A, x -> B, and A and B -> x"""
    z, x = st.z, i.raw
    if z.is_eq(x) and z.is_bool(x.arg(0)) and z.is_and(x.arg(1)):
        a, parts = x.arg(0), x.arg(1).children()
        return [z.Implies(a, p) for p in parts] + [z.Implies(z.And(parts), a)]
    if z.is_or(x) and all(z.is_and(y) for y in x.children()) and x.num_args() == 2:                 # (A, p) or (B, q)
        return [z.Or(p, q) for p in x.arg(0).children() for q in x.arg(1).children()]
    return x.children() if z.is_and(x) else [x]


def letters(chain, num, most=6, show=print):
    """all letters and the depth free, every ?thing there: the smallest sets of needs that must be given up"""
    st = Statement(chain, num, "bits_body", {})
    z, told = st.z, []
    for id_, expr, use, words in LEMMAS:
        goal = st.settle(Item(id_, st.term(expr), "computed", "fact"))
        said = goal.vars | {v for i in st.items if i.id in use for v in i.vars}
        near = [i.term for i in st.items if i.id in use or (i.kind == "range" and i.vars <= said)]
        ok = st.sat(near + [z.Not(goal.term)], 9000)
        told.append((id_, ok is False, words))
        show("%s %s: %s" % (id_, "shown by Z3" if ok is False else "NOT SHOWN", words))
        if ok is False:
            st.items.append(goal)
    known = list(st.put_in) + [(st.v(n), z.BoolVal(True)) for n in st.things]
    for x, new in st.new:
        known.append((x, z.simplify(z.substitute(new, *known))))
    put = lambda term: z.simplify(z.substitute(term, *known))
    hard = [put(x) for i in st.items if i.kind in ("fact", "range") for x in pieces(st, i)]
    hard = [x for x in hard if st.straight(x) and not z.is_true(x)]
    needs = {n["id"]: put(st.term(n["expr"], st.at[k])) for k, s in enumerate(chain["steps"]) for n in s["need"]}
    needs = {k: v for k, v in needs.items() if not z.is_true(v)}
    for id_, expr in WEAKER.items():
        if id_ in needs and st.sat([i.term for i in st.items if i.kind == "range" and i.vars <= st.speaks_of(needs[id_])]
                                   + [needs[id_], z.Not(st.term(expr))], 5000) is False:
            needs[id_] = st.term(expr)
    left = [k for k, v in needs.items() if not st.straight(v)]
    show("%d needs hang on the letters; left out here, for they multiply unknowns: %s" % (len(needs), ", ".join(left)))
    on, out = {k: z.Bool("on " + k) for k in needs if k not in left}, []
    for name, terms in FAMILIES:
        s = z.Solver()
        s.set("timeout", 5000)
        s.add(*hard, *[z.Implies(on[k], needs[k]) for k in on])
        aside = {x[3:] for x in terms if x.startswith("no ")}
        s.add(*[st.term(x) for x in terms if not x.startswith("no ")], *[z.Not(on[k]) for k in aside])
        sets, may = [], [k for k in on if k not in aside]
        for size in range(4):                                              # the smallest first; four and more: not asked
            while len(sets) < most:
                s.push()
                s.add(z.PbLe([(z.Not(on[k]), 1) for k in may], size))
                if s.check() != z.sat:
                    s.pop()
                    break
                m = s.model()
                s.pop()
                off = sorted(k for k in may if not z.is_true(m.eval(on[k], model_completion=True)))
                yes = [k for k in ("same", "gather", "e_first", "into", "round", "charge")
                       if z.is_true(m.eval(st.v(k), model_completion=True))]
                sets.append((off, yes))
                if not off:
                    break
                s.add(z.Or([on[k] for k in off]))                                # not this set again, nor a bigger one
            if sets and not sets[-1][0]:
                break
        out.append((name, sets))
    return told, out


# ------------------------------------------------------------------------------------------------------ what it prints
def g(v):
    if v is None:
        return "-"
    if isinstance(v, bool):
        return "yes" if v else "no"
    return "%.3g" % v


def show_run(chain, num):
    """(a) every shape in numbers"""
    want = ("size", "full", "q", "T", "T_out", "a", "b", "d", "w", "m", "lump", "rim", "life", "drift", "column",
            "below_light", "below_lines")
    for bits in ("bits_body", "bits_example"):
        print("\n%s: %.3g bits.  Each pair: smallest; largest depth of the bulk.  Units: warp_chain.json" % (
            "The body" if bits == "bits_body" else "The register's example", float(num[bits])))
        for name, s in chain["shapes"].items():
            two = [Run(chain, num, s["set"], bits, d) for d in ("depth_lo", "depth_hi")]
            if two[0].false or two[1].false:
                raise SystemExit("%s contradicts %s" % (name, two[0].false + two[1].false))
            x, y = two[0].at[0], two[1].at[0]
            print("  %-6s %s" % (name, s["name"]))
            print("         " + ", ".join("%s %s" % (k, g(x[k]) if g(x[k]) == g(y[k]) else g(x[k]) + "; " + g(y[k]))
                                          for k in want if x[k] is not None))
            sec = [z.at[0]["T"] * z.at[0]["size"] / z.x["light"] for z in two]
            ends = [z.ends for z in two]
            print("         the write lasts %.2g; %.2g s;  energy to bring %.6g; %.6g E" % (
                *sec, *(z.at[0]["supply"] for z in two)))
            no = [[n["id"] for k, t in enumerate(chain["steps"]) for n in t["need"] if not z.need(k, n["expr"])]
                  for z in two]
            print("         not met though every ?thing were there: %s%s.  The trip ends at %s" % (
                ", ".join(no[0]) or "none", "" if no[0] == no[1] else ";  largest: " + (", ".join(no[1]) or "none"),
                "; ".join(e[:3] if e else "the END" for e in ends)))


def beside(chain, num, letters_, wrong=None):
    """the tests beside the steps: would one law that we put in by hand bear what a need asks?  At each end of the depth
    by itself.  No joint counts them, and no trip ends on them"""
    out = {}
    for d, name in (("depth_lo", "smallest"), ("depth_hi", "largest")):
        st = Statement(chain, num, "bits_body", letters_, d, wrong)
        for k, s in enumerate(chain["steps"]):
            for t in s.get("test", ()):
                out.setdefault(t["id"], {})[name] = st.judge(t, k)
    return out


def results(chain, num, bits, shapes, change=None):
    out = {}
    for name in shapes:
        t = time.time()
        st = Statement(chain, num, bits, {**chain["shapes"][name]["set"], **(change or {})})
        got = {n["id"]: st.judge(n, k) for k, s in enumerate(chain["steps"]) for n in s["need"]}
        got["end"] = whole(chain, got)
        got["never changes"] = st.keeps()
        if name == MAIN and bits == "bits_body" and not change:
            got["tests"] = beside(chain, num, chain["shapes"][name]["set"])
        out[name] = got
        n = {v: sum(x["verdict"] == v for k, x in got.items() if "." in k) for v in ("holds", "clash", "open")}
        print("%-6s %-9s holds %d, clash %d, open %d;  not shown either way %d;  breaks a sum that never changes: %s;"
              "  the trip ends at: %s  (%.0f s)" % (
                  name, bits[5:] if isinstance(bits, str) else "between", n["holds"], n["clash"], n["open"],
                  sum(not x["shown"] for k, x in got.items() if "." in k), got["never changes"] or "none",
                  got["end"]["ends"] or "END, if all is there", time.time() - t), flush=True)
    return out


def cell(r):
    if r["verdict"] == "holds":
        return "holds (%s%s)" % (r["sure"], ", after " + " ".join(r["after"]) if r["after"] else "")
    if r["verdict"] == "clash":
        return "CLASH (%s) %s" % (r["sure"], " ".join(r["why"]))
    return "open: " + " ".join(r["owes"])


def mark():
    with open(os.path.join(DATA, "warp_chain.json"), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def keep_results(bits, new):
    path, of = os.path.join(DATA, "joints_829.json"), mark()
    old = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = json.load(f)
    old = old if old.get("of") == of else {"of": of}                                    # of another edition: thrown away
    old.setdefault(bits, {}).update(new)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(old, f, indent=0, sort_keys=True)
    return old


def basis(chain, joints):
    """what the joints that hold for M's shape rest on, as the file sorts them"""
    out = {}
    for s in chain["steps"]:
        for n in s["need"]:
            if joints[n["id"]]["verdict"] == "holds":
                out.setdefault(n.get("rests", "not sorted"), []).append(n["id"])
    return out


def missing_pages(chain):
    """pages and scripts that a source names and that the record doesn't have"""
    said = json.dumps([chain[k] for k in ("given", "quantities", "invariants", "steps", "shapes")], ensure_ascii=False)
    pages = set(re.findall(r"\b[A-Z][A-Z0-9-]*[0-9]*[A-Z]?\.md\b", said)) | set(re.findall(r"lemmas/\w+\.py", said))
    return sorted(p for p in pages if not os.path.exists(os.path.join(RECORD, p)))


def show_check(chain, num, args):
    """(b) every joint of every shape"""
    kind = args[0] if args and args[0] in ("example", "light", "between") else "body"
    shapes = [a for a in args if a in chain["shapes"]] or (["M830", "T784"] if kind == "between" else
                                                          list(chain["shapes"]))
    bits = {"example": "bits_example", "between": ("bits_example", "bits_body")}.get(kind, "bits_body")
    got = results(chain, num, bits, shapes, {"charge": "no"} if kind == "light" else None)
    all_ = keep_results(kind, got)
    if kind == "body" and MAIN in got:
        print("\n%s, joint by joint:" % MAIN)
        for s in chain["steps"]:
            for n in s["need"]:
                print("  %-7s %-44s %s" % (n["id"], cell(got[MAIN][n["id"]])[:44], n["words"]))
        for k, ids in basis(chain, got[MAIN]).items():
            print("  of those that hold, %d rest on: %s (%s)" % (len(ids), k, " ".join(ids)))
    for name, x in got.items():
        print("\n%s, the clashes:" % name)
        for id_ in (k for k, v in x.items() if "." in k and v["verdict"] == "clash"):
            print("  %-7s %s" % (id_, cell(x[id_])))
        e = x["end"]
        print("  the END %s %d ?things: %s; and the amounts of %s as asked" % (
            "is reached only with" if e["ends"] is None else "is never reached, for %s can't be met.  It would ask for" %
            e["ends"], len(e["things"]), " ".join(e["things"]), ", ".join(e["amounts"]) or "nothing"))
        for id_, at in x.get("tests", {}).items():
            said = {"holds": "yes", "clash": "no, too weak", "open": "it may"}
            print("  a test beside the step, counted nowhere: %s.  %s" % (id_, "; ".join(
                "%s depth: %s (%s)" % (d, said[v["verdict"]], cell(v)) for d, v in at.items())))
        if kind != "body" and name in all_.get("body", {}):
            b = all_["body"][name]
            new = [k for k in x if "." in k and (b[k]["verdict"], b[k]["owes"]) != (x[k]["verdict"], x[k]["owes"])]
            print("  unlike the body%s: %s" % (" as charge" if kind == "light" else "", "; ".join(
                "%s %s -> %s" % (k, cell(b[k]).split(" G")[0][:60], cell(x[k]).split(" G")[0][:60]) for k in new)
                or "nothing"))
    body = all_.get("body", {})
    if set(body) == set(chain["shapes"]):
        rows = ["\t".join(["joint", "step", "kind", "words", "asks", *chain["shapes"]])]
        for s in chain["steps"]:
            for n in s["need"]:
                rows.append("\t".join([n["id"], s["name"], n["kind"], n["words"], n["asks"],
                                       *(cell(body[x][n["id"]]) for x in chain["shapes"])]))
        with open(os.path.join(DATA, "joints_829.tsv"), "w", encoding="utf-8") as f:
            f.write("\n".join(rows) + "\n")


def show_letters(chain, num):
    """(c)"""
    told, out = letters(chain, num)
    for name, sets in out:
        print("%s:" % name)
        for off, yes in sets:
            print("    give up %-28s with %s" % (", ".join(off) or "nothing more", ", ".join(yes)))
    return told, out


def show_words(chain):
    """(d)"""
    print("THE WARP CHAIN.  %s\n" % chain["how_to_read"]["sentence"])
    for k in chain["invariants"]:
        print("Never changes: %s" % k["words"])
    print()
    for s in chain["steps"]:
        need = " ".join(n["words"] for n in s["need"])
        print("%s %s. %s%s  [%s: %s]" % (s["id"], s["name"], s["words"], "  It needs: " + need if need else "",
                                         s["law"]["status"], s["law"]["words"]))
    print("\n" + chain["given"]["closed"])


# ----------------------------------------------------------------------------------------------- is the machine sound?
def selftest(chain, num):
    bad = []

    def test(name, ok, say=""):
        print("%-4s %s%s" % ("ok" if ok else "BAD", name, ": " + say if say else ""), flush=True)
        if not ok:
            bad.append(name)
    ids = [x["id"] for s in chain["steps"] for x in s["need"] + s["change"]]
    ids += [x["id"] for x in chain["given"]["facts"] + chain["invariants"]]
    known = set(chain["quantities"]) | set(num)
    used = [x["expr"] for s in chain["steps"] for x in s["need"]] + [x["expr"] for x in chain["given"]["facts"]]
    used += [x["to"] for s in chain["steps"] for x in s["change"]]
    used += [x["expr"] for s in chain["steps"] for x in s.get("test", ())]
    test("a step hangs on its needs and on nothing else", not any(set(x) - {"id", "set", "to", "status", "words"}
                                                                 for s in chain["steps"] for x in s["change"]))
    test("one list", len(ids) == len(set(ids)) and not set().union(*map(names, used)) - known - {"yes", "no"}, "%d ids, "
         "every condition speaks only of the %d quantities and %d numbers of the list" % (
             len(ids), len(chain["quantities"]), len(num)))
    full = all(all(n.get(x) for x in ("id", "kind", "expr", "words", "status", "source", "fails", "asks"))
               for s in chain["steps"] for n in s["need"])
    full = full and all(all(n.get(x) for x in ("id", "expr", "words", "status", "source", "fails"))
                        for n in chain["given"]["facts"] + chain["invariants"])
    sure = all(n["status"] in SURE for n in chain["given"]["facts"] + chain["invariants"]) and all(
        n["status"] in SURE for s in chain["steps"] for n in s["need"] + s["change"] + [s["law"]])
    test("every condition has its words, how sure, a source and what fails", full and sure)
    said = [Run(chain, num, s["set"], b, d) for s in chain["shapes"].values() for b in ("bits_body", "bits_example")
            for d in ("depth_lo", "depth_hi")]
    test("no fact contradicts another", not any(r.false for r in said), "%d cases in plain numbers, all %d facts true "
         "in each" % (len(said), len(chain["given"]["facts"])))
    x = {k: [Run(chain, num, chain["shapes"][k]["set"], "bits_body", d).at[0] for d in ("depth_lo", "depth_hi")]
         for k in ("M830", "T784", "H823", "L792")}
    close = lambda a, b, t: abs(a / b - 1) < t
    test("the numbers are the record's", all(close(a, b, 0.06) for a, b in (
        (x["T784"][0]["size"], 8.5e-18), (x["T784"][1]["size"], 2.1e-16), (x["T784"][0]["full"], 1.5e19),
        (x["T784"][1]["full"], 6.1e17), (x["T784"][0]["w"], 3.5e-3), (x["T784"][1]["w"], 1.4e-4),
        (x["L792"][0]["w"], 6.4e-4), (x["L792"][1]["w"], 1.1e-6), (x["H823"][1]["w"], 1.1e-7))),
         "size, E, and the three rings of 784, 792 and 823")
    sec = lambda k, i, what: x[k][i][what] * x[k][i]["size"] / x[k][i]["light"]
    test("and the times are EDGE-850's", all(lo <= sec("M830", i, k) * f <= hi for k, lo, hi in (
        ("T", 0.22, 0.46), ("T_out", 0.15, 0.35)) for i, f in ((0, 1e6), (1, 1e3))) and all(
            close(x["M830"][i][k], 0.4714, 1e-3) for i in (0, 1) for k in ("feed", "glow")),
         "write %.2g; %.2g s, leaving %.2g; %.2g s, and %.2f E runs through" % (
             *(sec("M830", i, k) for k in ("T", "T_out") for i in (0, 1)), x["M830"][0]["feed"]))
    gone = missing_pages(chain)
    test("every page and script that is named stands in the record", not gone, ", ".join(gone))
    want_all = [n["id"] for s in chain["steps"] for n in s["need"]]
    st = {k: Statement(chain, num, "bits_body", chain["shapes"][k]["set"]) for k in ("M830", "H823")}
    wrong, joints = [], {}
    for k, s in st.items():
        for i, step in enumerate(chain["steps"]):
            for n in step["need"]:
                r = joints.setdefault(k, {})[n["id"]] = s.judge(n, i)
                seen = {v.need(i, n["expr"]) for v in s.runs}
                if {"holds": seen != {True}, "clash": seen != {False}, "open": seen != {True, False}}[r["verdict"]]:
                    wrong.append("%s %s" % (k, n["id"]))
    test("Z3 and plain arithmetic agree on every joint of two shapes", not wrong,
         ", ".join(wrong) or "%d joints" % (2 * len(want_all)))
    rests, facts = basis(chain, joints["M830"]), {f["id"]: f["expr"] for f in chain["given"]["facts"]}
    need = {n["id"]: n["expr"] for s in chain["steps"] for n in s["need"]}
    loose = [i for i in rests.get("amount", ()) if not re.search(r"\d\.\d", need[i]) and not set(num) & set().union(
        names(need[i]), *(names(facts[w]) for w in joints["M830"][i]["why"] if w in facts))]
    other = [n["id"] for s in chain["steps"] for n in s["need"]
             if n.get("rests") and joints["M830"][n["id"]]["verdict"] != "holds"]
    test("each joint that holds is sorted by what it rests on, and those on an amount do lean on a number",
         "not sorted" not in rests and not loose and not other,
         ", ".join("%s %d" % (k, len(v)) for k, v in rests.items()) + ("; no number: %s" % loose if loose else ""))
    test("what never changes doesn't", not st["M830"].keeps() and not st["H823"].keeps())
    want = (("H823", "S02.N2"), ("H823", "S06.N4"), ("H823", "S13.N3"), ("T781", "S13.N2"), ("M830a", "S11.N2"),
            ("ROWS", "S05.N3"), ("M830f", "S12.N5"), ("M830f", "S12.N7"))
    for k in ("T781", "M830a", "ROWS", "M830f"):
        st[k] = Statement(chain, num, "bits_body", chain["shapes"][k]["set"])
    where = {n["id"]: (n, i) for i, s in enumerate(chain["steps"]) for n in s["need"]}
    miss = [w for w in want if st[w[0]].judge(*where[w[1]])["verdict"] != "clash"]
    test("it can fail: clashes that are known are found", not miss, str(miss) if miss else
         ", ".join(" ".join(w) for w in want))
    near = Statement(chain, num, "bits_body", {**chain["shapes"]["M830f"]["set"], "d": "1", "b": "1.2"})
    test("a stroke with the planes near leaves a tube for good", near.judge(*where["S13.N2"])["verdict"] == "clash")
    far = Statement(chain, num, "bits_body", {**chain["shapes"]["M830f"]["set"], "d": "K_into"})
    test("and with the planes at the window's far edge it doesn't", far.judge(*where["S13.N2"])["verdict"] == "holds")
    ref, mine = whole(chain, joints["M830"]), chain["shapes"]["M830"]["set"]
    trip = lambda d="depth_lo", **x: Run(chain, num, x.pop("set", mine), "bits_body", d, **x)
    full, owed = trip(), [x[1:] for x in ref["things"]]
    test("with every ?thing there the END is reached in M's own shape, at both ends of the depth", ref["ends"] is None
         and all(x.ends is None and all(x.need(17, n["expr"]) for n in chain["steps"][17]["need"]) for x in (
             full, trip("depth_hi"))), "and with the amounts of %s as asked" % " and ".join(ref["amounts"]))
    short = [x for x in owed if trip(lack=(x,)).ends is None]
    test("and with any one of them missing it isn't", not short, " ".join(short) or "%d ?things, one after the other" %
         len(owed))
    more = [k for k, q in chain["quantities"].items() if q["group"] == "thing" and k not in owed]
    test("of all others none is asked for", trip(lack=more).ends is None, "%d left out at once" % len(more))
    lists = [k for k, q in chain["quantities"].items() if q["unit"] == "list" and k != "object"]
    stands = [[k for k in lists if x.get(k, 0) > 0] for x in full.at]
    test("the README is never at two places", all(len(x) <= 1 for x in stands) and stands[-1] == ["copy"] and all(
        stands[2:]), " ".join(x[0] if x else "-" for x in stands[1:]))
    way = ["S01.G1", "S03.G1", "S09.G1", "S10.G1", "S12.G1", "S15.G1", "S16.G1"]
    deaf = [g for g in way if Statement(chain, num, "bits_body", mine, wrong=dict(id=g)).judge(*where["S17.N1"])[
        "verdict"] != "clash"]
    test("the copy is what arrived: a list changed on any part of the way changes the copy", not deaf, " ".join(deaf))
    off = []
    for b, d in (("0.6", "0.5"), ("0.6", "K_into"), ("1", "0.5"), ("1", "K_into")):
        s = Statement(chain, num, "bits_body", {**mine, "b": b, "d": d})
        off += ["%s at b = %s, D = %s" % (i, b, d) for i in where if s.judge(*where[i])["verdict"] != joints["M830"][i][
            "verdict"]]
    test("M's shape stands inside what was worked: every joint reads the same at the window's four corners", not off,
         ", ".join(off) or "b 0.6 to 1, D 0.5 to 1.65")
    said = {k: [v[d]["verdict"] for d in ("smallest", "largest")] for k, v in beside(chain, num, mine).items()}
    test("the test beside S12: the one law found may bear 850 at the smallest depth, and is too weak at the largest",
         said == {"S12.T1": ["open", "clash"]}, str(said["S12.T1"]))
    test("a tube without a ring never gets to the END", trip(set=chain["shapes"]["T781"]["set"]).ends is not None)
    return len(bad)


def differs(a, b):
    return any(a[k] != b[k] for k in ("verdict", "sure", "owes"))


def mutants(chain, num, which):
    """every condition turned wrong; does a joint notice?  It needs joints_829.json of the body"""
    with open(os.path.join(DATA, "joints_829.json"), encoding="utf-8") as f:
        base = json.load(f)["body"]
    where = {n["id"]: (n, i) for i, s in enumerate(chain["steps"]) for n in s["need"]}
    deaf, n = [], 0

    def built(shape, wrong):
        return Statement(chain, num, "bits_body", chain["shapes"][shape]["set"], wrong=dict(id=wrong))
    if which == "needs":                                    # a need turned wrong leaves the rest of the statement alone
        st = Statement(chain, num, "bits_body", chain["shapes"][MAIN]["set"])
        for id_, (need, i) in where.items():
            n, st.wrong = n + 1, dict(id=id_)
            if not differs(st.judge(need, i), base[MAIN][id_]):
                deaf.append(id_)
        for k in chain["invariants"]:
            n, st.wrong = n + 1, dict(id=k["id"])
            if not any(b.startswith(k["id"]) for b in st.keeps()):
                deaf.append(k["id"])
    elif which in ("facts", "changes"):
        todo = [f["id"] for f in chain["given"]["facts"]] if which == "facts" else [
            x["id"] for s in chain["steps"] for x in s["change"]]
        for id_ in todo:
            n += 1
            lean = [(len(r["why"]), s, k) for s in chain["shapes"] for k, r in base[s].items()
                    if "." in k and id_ in r["why"]]
            heard, plain = False, sorted(lean)
            for s in sorted({x[1] for x in plain}, key=[x[1] for x in plain].index)[:3]:      # three shapes at the most
                st = built(s, id_)                                         # and the joints that lean on it most plainly
                heard = any(differs(st.judge(*where[k]), base[s][k]) for k in [x[2] for x in plain if x[1] == s][:3])
                if heard:
                    break
            test = [(k, d) for k, x in base[MAIN]["tests"].items() for d, v in x.items() if id_ in v["why"]]
            if not heard and test:                                                # or a test that stands beside a step
                now = beside(chain, num, chain["shapes"][MAIN]["set"], dict(id=id_))
                heard = any(differs(now[k][d], base[MAIN]["tests"][k][d]) for k, d in test)
            if not heard and which == "changes":                                  # or a sum that never changes
                heard = bool(built(MAIN, id_).keeps())
            if not heard:
                deaf.append(id_ + ("" if lean else " (no joint leans on it)"))
    else:
        def truth(numbers_):
            out = []
            for s in chain["shapes"].values():
                for d in ("depth_lo", "depth_hi"):
                    try:
                        r = Run(chain, numbers_, s["set"], "bits_body", d)
                    except (ZeroDivisionError, OverflowError):
                        out.append("breaks")
                        continue
                    out.append((r.false, [r.need(i, x["expr"]) for x, i in where.values()]))
            return out
        plain = truth(num)
        for k in num:
            n += 1
            if all(truth({**num, k: num[k] * f}) == plain for f in (30, Fraction(1, 30))):
                deaf.append(k)
    print("%s: %d turned wrong%s, %d noticed.  Not noticed%s: %s" % (
        which, n, " (30 times too big, 30 times too small)" if which == "numbers" else "", n - len(deaf),
        ", so no verdict hangs on their size" if which == "numbers" else ", so they do no work",
        ", ".join(deaf) or "none"))
    return deaf


def main(argv):
    chain = load()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--numbers":
        print("\n".join(work_out(chain)))
        return 0
    num = numbers(chain)
    if argv[0] == "--run":
        show_run(chain, num)
    elif argv[0] == "--check":
        show_check(chain, num, argv[1:])
    elif argv[0] == "--letters":
        show_letters(chain, num)
    elif argv[0] == "--words":
        show_words(chain)
    elif argv[0] == "--selftest":
        n = selftest(chain, num)
        print("all good" if not n else "%d BAD" % n)
        return n
    elif argv[0] == "--mutants":
        for which in argv[1:] or ["needs", "facts", "changes", "numbers"]:
            mutants(chain, num, which)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
