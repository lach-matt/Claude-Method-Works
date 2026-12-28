#!/usr/bin/env python3
"""check_statement_829.py -- second reader's own checks of STATEMENT-829 (item 829).
It reads warp_chain.json and joints_829.json as data, walks the chain with an interpreter of its own (plain numbers, no
Z3), and runs chain_829.py only as a black box, on copies in a throw-away folder; nothing in r829/build is written.
  --selftest   c1 to c10, a line each          --mutants    a wrong version of each check: all must be caught
  --broken     twelve wrong chains of my own, through their program: who notices?  Before and after my changes
  --changes    my changes, id by id            --write DIR  the changed warp_chain.json, to try (never into build)
exact: counts and the plain walk; computed: what their program says; READ: numbers of the pages.  A minute at most each.
Closed here: how shares are found, told apart or read; coupled sides; quiet light.  441, 459, 746 hold.
"""
import ast
import copy
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "data", "statement829_first")               # the first edition, as it was read
MAIN = "M830"


def read(name):
    with open(os.path.join(BUILD, name), encoding="utf-8") as f:
        return f.read()


# ------------------------------------------------------------------------------------------------ my own interpreter
OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b,
       ast.Div: lambda a, b: a / b, ast.Pow: lambda a, b: a ** b}


def near(a, b):
    return abs(a - b) <= 1e-9 * max(abs(a), abs(b), 1e-300)


def val(text, env):
    """an expression of the file, by my own rules: a None (an amount that this shape hasn't) makes a comparison false"""
    def go(n):
        if isinstance(n, ast.Expression):
            return go(n.body)
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.Name):
            return {"yes": True, "no": False}[n.id] if n.id in ("yes", "no") else env[n.id]
        if isinstance(n, ast.BoolOp):
            got = [bool(go(v)) for v in n.values]
            return all(got) if isinstance(n.op, ast.And) else any(got)
        if isinstance(n, ast.UnaryOp):
            return (not go(n.operand)) if isinstance(n.op, ast.Not) else -go(n.operand)
        if isinstance(n, ast.IfExp):
            return go(n.body) if go(n.test) else go(n.orelse)
        if isinstance(n, ast.Call):
            return min(map(go, n.args))
        if isinstance(n, ast.BinOp):
            a, b = go(n.left), go(n.right)
            return None if a is None or b is None else OPS[type(n.op)](a, b)
        if isinstance(n, ast.Compare):
            a, b = go(n.left), go(n.comparators[0])
            if a is None or b is None:
                return False
            if isinstance(a, bool) or isinstance(b, bool):
                return bool(a) == bool(b)
            same = near(a, b)
            return {ast.Eq: same, ast.Lt: a < b and not same, ast.LtE: a < b or same, ast.Gt: a > b and not same,
                    ast.GtE: a > b or same}[type(n.ops[0])]
        raise ValueError(ast.dump(n))
    return go(ast.parse(text, mode="eval"))


def names(text):
    return {n.id for n in ast.walk(ast.parse(text, mode="eval")) if isinstance(n, ast.Name)} - {"yes", "no", "min"}


class Walk:
    """one shape walked from start to end; `lack`: things that aren't there"""

    def __init__(self, chain, num, shape, bits="bits_body", depth="depth_lo", lack=(), leaky=False):
        quantities, letters = chain["quantities"], chain["shapes"][shape]["set"]
        env = dict(num)
        env.update({k: k not in lack for k, q in quantities.items() if q["group"] == "thing"})
        todo = {k: str(q["value"]) for k, q in quantities.items() if "value" in q}
        for f in chain["given"]["facts"]:                                        # yes/no amounts that a fact defines
            m = re.match(r"(\w+) == (\(.*\))$", f["expr"])
            if m and quantities[m.group(1)]["unit"] == "yes/no":
                todo[m.group(1)] = m.group(2)
        todo.update({k: str(v) for k, v in letters.items()})
        todo.update(bits=bits, depth=depth)
        todo.setdefault("m", "lump*e")
        while todo:
            ready = [k for k, e in todo.items() if not names(e) & set(todo)]
            for k in ready:
                env[k] = val(todo.pop(k), env)
        self.states, self.touched = [], []
        for s in chain["steps"]:
            self.states.append(dict(env))
            new = {c["set"]: val(c["to"], env) for c in s["change"] if not c.get("if") or val(c["if"], env)}
            if leaky and s["id"] == "S10":                                     # the wrong version: something else moves
                new["hand"] = -env["hand"]
            self.touched.append(set(new))
            env = {**env, **new}
        self.states.append(env)
        self.false_facts = [f["id"] for f in chain["given"]["facts"] if not val(f["expr"], self.states[0])]


def black_box(chain, args=("--check", MAIN), keep=None):
    """their program on a copy of the chain; what it prints, and its verdicts for M's shape"""
    d = keep or tempfile.mkdtemp(dir=HERE)
    try:
        for f in ("chain_829.py", "numbers_829.json"):
            shutil.copy(os.path.join(BUILD, f), d)
        with open(os.path.join(d, "warp_chain.json"), "w", encoding="utf-8") as f:
            json.dump(chain, f)
        num = json.loads(read("numbers_829.json"))
        num.update({k: n["value"] for k, n in chain["given"]["numbers"].items() if k not in num or n.get("mine")})
        with open(os.path.join(d, "numbers_829.json"), "w", encoding="utf-8") as f:
            json.dump(num, f)
        r = subprocess.run([sys.executable, "chain_829.py", *args], cwd=d, capture_output=True, text=True, timeout=300)
        path = os.path.join(d, "joints_829.json")
        got = {}
        if r.returncode == 0 and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                got = json.load(f)["body"]
                got = got.get(MAIN, got)
        return r.stdout + r.stderr, got
    finally:
        if not keep:
            shutil.rmtree(d, ignore_errors=True)


# ----------------------------------------------------------------------------------------- twelve wrong chains of mine
def step(chain, id_):
    return next(s for s in chain["steps"] if s["id"] == id_)


def change(chain, id_):
    return next(c for s in chain["steps"] for c in s["change"] if c["id"] == id_)


def need(chain, id_):
    return next(n for s in chain["steps"] for n in s["need"] if n["id"] == id_)


def add(chain, sid, set_, to, cond=None):
    n = 1 + max([int(c["id"].split("G")[1]) for c in step(chain, sid)["change"]] or [0])
    c = {"id": "%s.G%d" % (sid, n), "set": set_, "to": to, "status": "none", "words": "wrong, put in by the checker"}
    if cond:
        c["if"] = cond
    step(chain, sid)["change"].append(c)


def w_half(c):
    change(c, "S12.G3")["to"] = "e_theirs + (e_middle - beside)/2"
    add(c, "S12", "e_ours", "e_ours + (e_middle - beside)/2", change(c, "S12.G3")["if"])


def w_rest(c):
    change(c, "S12.G3")["to"] = "e_theirs + 0.4*(e_middle - beside)"
    change(c, "S12.G4")["to"] = "beside + 0.6*(e_middle - beside)"
    change(c, "S12.G5")["to"] = "beside + 0.6*(hole - beside)"


def w_hand(c):
    add(c, "S11", "hand", "-hand")


def w_poles(c):
    change(c, "S05.G2")["to"] = "q"


def w_mass(c):
    add(c, "S12", "mass_over", "1")


def w_books(c):
    s = step(c, "S07")
    s["change"] = [g for g in s["change"] if g["id"] == "S07.G1"]


def w_narrow(c):
    add(c, "S10", "tube", "0.3*tube")


def w_drift(c):
    add(c, "S10", "gap", "40*gap")


def w_lines(c):
    add(c, "S10", "poles_ours", "0")
    add(c, "S10", "poles_theirs", "0")


def w_early(c):
    """the flip before the write: S10 and S11 change places"""
    a, b = step(c, "S10"), step(c, "S11")
    i, j = c["steps"].index(a), c["steps"].index(b)
    for s, new in ((a, "S11"), (b, "S10")):
        s["id"] = new
        for x in s["need"] + s["change"]:
            x["id"] = new + x["id"][3:]
    c["steps"][i], c["steps"][j] = b, a


def w_clock(c):
    change(c, "S10.G6")["to"] = "clock_theirs"


def w_cheat(c):
    change(c, "S16.G1")["to"] = "object"


WRONG = (("half of E comes home", w_half), ("0.6 of E stays in the hole", w_rest),
         ("the hand turns with the signs", w_hand), ("both ends get poles of one sign", w_poles),
         ("rest mass goes over", w_mass),
         ("the hole's energy is booked nowhere", w_books), ("the way shrinks to 0.3 during the write", w_narrow),
         ("the planes drift 40 times apart during the write", w_drift), ("the lines go during the write", w_lines),
         ("the flip comes before the write", w_early), ("their clock stands still during the write", w_clock),
         ("the copy stands without what arrived", w_cheat))


def by_words(chain, got):
    """verdicts by what the joint says, so that a step that changed its place is followed"""
    needs = [n for s in chain["steps"] for n in s["need"]]
    return {n["words"]: (got[n["id"]]["verdict"], tuple(got[n["id"]]["owes"])) for n in needs}


def tell(chain, old, wrong_chain, new, out):
    """what their program says otherwise of the wrong chain: verdicts, or a sum that never changes; "" if nothing"""
    if not new:
        return "stops: " + (out.strip().splitlines() or ["?"])[-1][:60]
    a, b = by_words(chain, old), by_words(wrong_chain, new)
    where = {n["words"]: n["id"] for s in chain["steps"] for n in s["need"]}
    unlike = ["%s %s" % (where[k], b[k][0]) for k in a if a[k] != b[k]]
    return "; ".join(unlike + new["never changes"][:2])


# ---------------------------------------------------------------- my changes to warp_chain.json, id by id
OUT = "not gather or (let_out and to_n and white_held and (not into or rest_out))"


def thing(symbol, side, words, source):
    return {"group": "thing", "unit": "yes/no", "symbol": symbol, "side": side, "words": words, "source": source}


NEW_QUANTITIES = {
    "shared": {"group": "state", "unit": "share", "symbol": "B(t)", "side": "all", "clock": "ours",
               "words": "how much of the README's N bits the two positions share beforehand", "source": "M 842, 741, "
                                        "833"},
    "entangler": thing("?38", "ours", "a machine that lets the two positions share N bits: by M a quantum computer, "
                                      "likely "
                       "not built yet", "M 842, 718, 844; it waits by M 135"),
    "reaches_both": thing("?39", "the bulk's", "something that reaches both positions, for else nothing gets shared: "
                                        "by M "
                          "the bulk's fields, gravity and magnetism, which are common to all; the leak is each "
                          "universe's "
                          "own", "M 843; QUBITS-AND-BIRTH-730.md"),
    "to_n": thing("?40", "the bulk's", "something that sends all of it to n: by itself the shape gives each plane "
                                       "half, as "
                  "a mean. Charge written in one hand on whole lines would do it", "r834/onehole/ONEHOLE-834.md, 3; "
                  "CHECK-FLIP-841.md, 3; ONEWAY-772.md, 2"),
    "rest_out": thing("?41", "the bulk's", "a way out for what is still in the hole when the planes come off it: 0.63 "
                                        "of E "
                      "at 1.6 of its radii, 0.06 at 0.5", "r834/onehole/ONEHOLE-834.md, 0.2 (no second reader yet)"),
    "feed": {"group": "worked out", "unit": "E", "symbol": "e_g", "side": "ours", "range": [0, "1e40"],
             "value": "K_lane*bits/(T*tracks) if e_first else 0", "words": "what a write into a hole that has E "
                                        "already "
             "brings along, and the hole's glow takes out again, half on each plane", "source": "G54"},
}
NEW_NUMBERS = {"K_edge": {"value": 18 * math.log(2), "status": "exact", "mine": True, "from": "18*math.log(2)",
                          "words": "18 ln 2: lanes x clocks in which a hole kept at its size gives one E for each bit "
                                   "along its own lines, both planes together",
                          "source": "r850/edge/EDGE-850.md, e3; check_statement_829.py, c6"}}
NEW_FACTS = ({"id": "G54", "expr": "(e_first and feed*T*tracks == K_lane*bits) or (not e_first and feed == 0)",
              "words": "What writes into a hole that is full brings energy along, by lanes x clocks x energy.",
              "status": "exact", "source": "G06, G07", "fails": "the books would leave out half an E"},)
NEW_NEEDS = (
    ("S01", {"id": "S01.N3", "kind": "thing", "expr": "entangler and reaches_both", "status": "yours", "words":
    "First of "
             "all the two positions are entangled: a machine does it, through something that reaches both.",
             "source": "M 842, 843; QUBITS-AND-BIRTH-730.md", "fails": "nothing would be shared when the corridor is "
                                        "to open",
             "asks": "new with M 842, 843"}),
    ("S08", {"id": "S08.N7", "kind": "sum", "status": "computed", "expr":
             "gap == d and poles_ours == q and poles_theirs == -q and ring_ours == w and hole == beside + e_now and "
             "tube == a",
             "words": "What stands there is the shape that was worked: these planes, these lines, this weight, this "
                      "width.",
             "source": "CORE-792.md, 4.3; windows 1 to 6", "fails": "the windows would speak of another shape",
             "asks": "the check of 829"}),
    ("S11", {"id": "S11.N8", "kind": "yours", "status": "yours", "expr":
             "in_middle == object and tube == a and gap == d and poles_ours == q and poles_theirs == -q",
             "words": "When it flips the whole README is there, and way, planes and lines are as they were.",
             "source": "M 162, 163, 432, 740, 832", "fails": "it would flip too soon, or out of a shape that has gone",
             "asks": "the check of 829"}),
    ("S12", {"id": "S12.N5", "kind": "thing", "expr": "not gather or to_n", "status": "exact", "words": "All of it "
                                        "goes to "
             "n, and none of it home.", "source": "r834/onehole/ONEHOLE-834.md, 3; M 110, 163", "fails": "each plane "
                                        "would "
             "have half, and position n no README", "asks": "new with ONEHOLE-834 and CHECK-FLIP-841"}),
    ("S12", {"id": "S12.N6", "kind": "thing", "expr": "not into or rest_out", "status": "computed", "words":
    "Nothing stays "
             "in the hole when the planes come off it.", "source": "r834/onehole/ONEHOLE-834.md, 0.2; M 110, 432 (2)",
             "fails": "0.06 to 0.99 of E, and as much order as fits in it, would stay behind",
             "asks": "new with ONEHOLE-834"}),
    ("S13", {"id": "S13.N4", "kind": "thing", "expr": "hole == 0 or hole_ended", "status": "exact", "words":
    "If a hole is "
             "still there, something ends it.", "source": "M 109, 110, 390", "fails": "a hole would be left, and S14 "
             "would not see it", "asks": "the check of 829"}),
    ("S14", {"id": "S14.N4", "kind": "sum", "expr": "clock_theirs == clock_ours", "status": "computed", "words":
    "As much "
             "time has gone by there as here: side by side the two clocks keep step, to 1e-7; 2e-10.",
             "source": "OPEN-SHARED-784.md, C02; ENERGY-785.md, 1", "fails": "a clock that stands still would pass K7 "
                                        "and K8",
             "asks": "the check of 829"}),
)
NEW_CHANGES = (
    ("S00", {"id": "S00.G27", "set": "shared", "to": "0", "status": "exact", "words": "nothing is shared for the "
                                        "trip"}),
    ("S01", {"id": "S01.G2", "set": "shared", "to": "1", "if": "entangler and reaches_both", "status": "none",
             "words": "the two positions share as many bits as the README has"}),
    ("S12", {"id": "S12.G8", "set": "shared", "to": "0", "if": OUT, "status": "deduced", "words": "and the sharing is "
                                        "used "
             "up (702, 730)"}),
)
EDITS = (                                                                            # id, field, new text or expression
    ("S01", "name", "The sharing, then the read"),
    ("S01", "words", "First the two positions are entangled. Then the object is read at one last instant, into a "
                     "list."),
    ("S02.N1", "expr", "e_ours >= e + beside + 2*w + e_share + feed"),
    ("S02.N1", "words", "There is enough for the README, for what stands beside it in the middle, for the rings, and "
                        "for what "
     "the write brings along and the hole glows away again, 0.47 of E at the shortest."),
    ("S04.N4", "words", "Our dark energy comes out right with a plane so near: only if their own leak is as strong as "
                        "ours, "
     "to 2; 1 in 10,000 in its mean, and to 1e-11; 1e-14 in its swing. (The fields are common to all, the leak "
     "isn't.)"),
    ("S06.N5", "words", "It opens at its full size, at one stroke: known laws let a face start from a point, full a "
                        "clock "
     "later."),
    ("S06.N8", "expr", "shared == 1 and sharing_used"),
    ("S08.N2", "words", "Nothing pushes it off sideways. (Whether it stays there is S09.N1: nothing holds it either.)"),
    ("S09.N1", "words", "The mouth stays where the README is aimed, or the aim follows it. The one hole drifts 17; "
                        "1,800 of "
     "its radii by its own glow in the shortest write."),
    ("S11.N5", "words", "The place's room. Held whole at its own size the README flips at a place as wide as itself. "
                        "That "
     "asks 4 E below nought on a ray, whatever goes through and whatever it is written in. Only a narrower place asks "
     "less, 4e-5; 1e-3 E at 15,800 lines, and no word of M's has one."),
    ("S11.N6", "words", "And if it is a hole of E, a law turns all of its bits from black to white at one stroke. "
                        "(The flip "
     "is that. How its order and energy leave, together, is S12.)"),
    ("S12.N1", "words", "The way out stays open until all is out: 3.6e18 to 7.2e18; 1.5e20 to 3e20 clocks with ten; "
                        "six "
     "kinds of charge, 0.1 to 0.2 microseconds; 0.1 to 0.2 thousandths of a second. By M 850 the corridor itself "
     "keeps it."),
    ("S13.N2", "words", "Each plane closes for itself, and they don't join. In the one run in time they do close, if "
                        "E takes "
     "10 to 20 clocks or more to leave (it takes 3e7; 2e10 at the least); at a true stroke a tube is left that only "
     "widens."),
    ("S15.N3", "words", "The copy takes up next to nothing of the energy: 2e-17; 6e-16 of E at the most. By M 155 and "
                        "280 "
     "the rest goes into position n's own room there."),
    ("S16.N1", "words", "As much of their own matter as the body has is at the spot. (Whose it is M has said: "
                        "theirs.)"),
    ("G04", "words", "Charge on the lines has one lane a line for each kind of charge. Here one kind. Ten; six kinds "
                     "are "
     "light enough: then what runs out, or in with its energy, takes a tenth; a sixth of the time, and a write into a "
     "hole "
     "that has E already (G07) one over the root of that."),
    ("G07", "expr", "not e_first or (charge and into and T**2*tracks**2 == K_edge*K_lane*bits**2) or (not (charge and "
                    "into) "
     "and T**2*tracks == 2*K_life*K_lane*bits**2)"),
    ("G07", "words", "If E is there from the opening, what writes the bits must go out again as glow, or the hole "
                     "would grow. "
     "That sets the shortest write. Along the lines that end on it the one hole glows some 8e7; 3e6 times faster than "
     "through the bulk: so 9e19; 2e21 clocks for one kind of charge, 2.6 microseconds; 1.6 thousandths of a second."),
    ("T", "value", "((K_edge*K_lane)**0.5*bits/tracks if (charge and into) else (2*K_life*K_lane/tracks)**0.5*bits) "
                   "if e_first "
     "else K_lane*bits/(tracks*e)"),
    ("G51", "expr", "not supplied or supply >= e + beside + 2*w + e_share + feed"),
    ("supply", "value", "e + beside + 2*w + e_share + feed if supplied else 0"),
    ("e_share", "words", "what the sharing costs beyond E: nothing known. So many bits can't be shared in so small a "
                         "place for "
     "less than about one E, so E is its price, once (CHECK-SHARING-833.md)"),
    ("G25", "words", "A loose mouth is knocked far off its place during a write. A very soft hold cures that: for a "
                     "tube "
     "2e-10; 5e-9 half pushes a waist; for the one hole 2e-17; 1e-14, or 2e-10; 6e-9 if E's push comes from one side. "
     "Or an "
     "aim that follows it. Light that is sent into a hole from all round holds it."),
    ("G30", "words", "A hole that a shell of E makes at one stroke has its full size at once, to within a clock. "
                     "Worked for "
     "a hole on our plane alone."),
    ("G35", "expr", "((round or not charge) and below_lines == 0) or (not round and charge and below_lines <= K_owed "
                    "and "
     "(below_lines*q >= K_owed*K_own or below_lines == K_owed) and (not (same and into) or below_lines == K_owed))"),
    ("G48", "words", "If each plane grows whole again where the hole was, the corridor is shut. One run in time: so "
                     "it is, "
     "if E leaves over 10 to 20 clocks or more, for then the lines crowd and tear. At a true stroke the planes stay "
     "joined "
     "by a tube that only widens. No second reader yet."),
    ("K_leak", "value", 0.0001),
    ("K_instant", "value", 64),
    ("K_instant", "words", "the strokes that pay last 13 to 64 of our clocks; to M, and to us, an instant (832, 849)"),
    ("K_instant", "quote", ["CHECK-FLIP-841.md", "**44; 64**"]),
    ("K_instant", "source", "CHECK-FLIP-841.md, 1"),
    ("M830", "set.flip", "44"),
    ("below_lines", "value", "0 if (round or not charge) else (K_owed if (same and into) else min(K_owed, "
                             "K_owed*K_own/q))"),
    ("chosen_near", "words", "something that brings the chosen universe's plane beside ours: by M entangling to it "
                             "chooses "
     "it, and the bulk's fields reach it (693, 842, 843)"),
    ("stroke", "words", "something that brings E together at one stroke, into one hole on both planes: open, and M "
                        "and the "
     "board are both thinking about it (841)"),
    ("mouth_held", "words", "a very soft hold on the mouth, or an aim that follows it"),
    ("throat_open", "words", "what pays at the place where the two faces meet: 4 E below nought on a ray at the "
                             "README's "
     "own width; the board's nearest: bits that pass from black to white, with five things put in by hand"),
    ("let_out", "words", "a law by which all bits of a full face pass from black to white at one stroke, once the "
                         "README is "
     "whole; no law in print lets a hole go because its README is complete (row QB)"),
    ("white_held", "words", "a way out at n that stays open until all is out: by M the corridor itself, which is the "
                            "README "
     "(850); being worked"),
    ("filled", "words", "the bulk filled as 676 has it (M has ruled that it is; only a measurement can show it)"),
)


def changed(chain):
    c = copy.deepcopy(chain)
    c["quantities"].update(copy.deepcopy(NEW_QUANTITIES))
    c["given"]["numbers"].update(copy.deepcopy(NEW_NUMBERS))
    c["given"]["facts"] += copy.deepcopy(list(NEW_FACTS))
    for sid, n in NEW_NEEDS:
        step(c, sid)["need"].append(copy.deepcopy(n))
    for sid, g in NEW_CHANGES:
        step(c, sid)["change"].append(copy.deepcopy(g))
    for g in step(c, "S12")["change"][:5]:
        g["if"] = OUT
    for id_, field, new in EDITS:
        if id_ in c["shapes"]:
            c["shapes"][id_]["set"][field.split(".")[1]] = new
            continue
        if id_ in c["given"]["numbers"]:
            c["given"]["numbers"][id_].update({field: new, "mine": True})
            continue
        place = (c["quantities"].get(id_) or next((x for x in c["given"]["facts"] + c["steps"] if x["id"] == id_), None)
                 or need(c, id_))
        place[field] = new
    return c


# ------------------------------------------------------------- what I judged myself, page in hand, joint by joint
SET = "S02.N2 S03.N6 S07.N3 S07.N4 S10.N9 S11.N1 S11.N2 S11.N4 S11.N7".split()                # true as the shape is set
IDLE = ("S06.N1 S06.N4 S06.N6 S07.N1 S07.N2 S08.N3 S08.N4 S08.N5 S09.N2 S09.N3 S10.N3 S10.N4 S10.N5 S10.N6 S10.N7 "
        "S10.N8").split()                                           # ask about a tube, a ring, a second or growing hole
SUMS = "S03.N3 S04.N3 S05.N3 S05.N4 S05.N5 S08.N1 S08.N2 S08.N6 S10.N2".split()            # rest on an amount of a page
BOOKS = ("S01.N1 S03.N1 S05.N1 S06.N2 S06.N3 S10.N1 S11.N3 S12.N4 S13.N1 S13.N3 S14.N1 S14.N2 S14.N3 S15.N1 S17.N1 "
         "S17.N2 S17.N3").split()                                                           # the list's own bookkeeping
SEVEN = ("S06", "S07", "S08", "S10", "S11", "S12", "S13")
MY_OPEN = set("S02.N1 S03.N2 S04.N1 S06.N5 S06.N7 S06.N8 S11.N5 S11.N6 S12.N1 S12.N2 S12.N3 S13.N1 S13.N2 S13.N3 "
              "S15.N2".split())                                # of those I judged; all others I judged: holds, no clash
RECORD = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
RULINGS = "M-RULINGS-2026-10-03.md"
QUOTES = (                                                          # what I quote, on the page or in the changes
    (RULINGS, "only the size that is needed to hold the object"), (RULINGS, "bits are held on both horizons "
                                        "simultaneously"),
    (RULINGS, "held only at the horizon of position 2"), (RULINGS, "an instant for/at the sign flip"),
    (RULINGS, "the corridor itself which is also the README"), (RULINGS, "first we need to entangle the two positions"),
    (RULINGS, "opening position 1 automatically opens position 2"), (RULINGS, "Yes, the bulk is filled with this "
                                        "field"),
    (RULINGS, "Position 2's expansion"), (RULINGS, "the matter is supplied by position n"),
    (RULINGS, "in which I see a quantum computer setup"), (RULINGS, "we are both still thinking about this"),
    (RULINGS, "once we reach it we have already passed it"), (RULINGS, "whatever we chose to entangle to"),
    (RULINGS, "it closes when there is nothing contained within the corridor"),
    (RULINGS, "once the README witnesses itself in position n"), (RULINGS, "rebuild is likely instantaneous"),
    (RULINGS, "it is the fields of the bulk leaking in that are common"),
    ("TURN-788.md", "It wants the two planes alike to 1e-11 or 1e-14"), ("TURN-788.md", "goes against 785's \"own "
                                        "strength\""),
    ("CHECK-BRIDGE-790.md", "to 2 or 1 in 10,000"), ("INSTANT-830.md", "the place, where the two faces meet (794), c "
                                        "wide"),
    ("CHECK-HOLE-828.md", "Sideways nothing pushes and nothing holds"), ("CHECK-FLIP-841.md", "They leave together"),
    ("CHECK-ONE-798.md", "a face starts as a point and is full size a clock later"),
    ("CHECK-FLIP-841.md", "0.1 to 0.2 μs; 0.1 to 0.2 ms"), ("CHECK-INSTANT-830.md", "With the ten; six that are light "
                                        "enough"),
    ("OPEN-SHARED-784.md", "Two like planes run by one clock"),
    ("ONEHOLE-834.md", "Then 0.99, 0.63, 0.36, 0.16, 0.06 of E is left"))


def flat(s):
    return re.sub(r"[\s>]+", " ", s.replace("*", ""))


def page_of(where):
    root = os.path.dirname(os.path.dirname(HERE)) if where.startswith("../") else RECORD
    with open(os.path.join(root, where.replace("../", "")), encoding="utf-8") as f:
        return flat(f.read())


class Data:
    def __init__(self):
        self.chain = json.loads(read("warp_chain.json"))
        self.num = json.loads(read("numbers_829.json"))
        self.joints = json.loads(read("joints_829.json"))["body"]
        self.page = read("STATEMENT-829.md")
        self.ids = [n["id"] for s in self.chain["steps"] for n in s["need"]]
        self.q = self.chain["quantities"]

    def kinds(self, v):
        return [k for k in self.ids if self.joints[MAIN][k]["verdict"] == v]

    def truth(self, walk):
        return {n["id"]: val(n["expr"], walk.states[i]) for i, s in enumerate(self.chain["steps"]) for n in s["need"]}


# --------------------------------------------------------------------------------------------------------- the checks
def c1(d, mut):
    """is everything on the list, and is everything on the list asked for?"""
    known = set(d.q) | set(d.num)
    exprs = [n["expr"] for s in d.chain["steps"] for n in s["need"]]
    asked = set().union(*map(names, exprs))
    facts = set().union(*[names(f["expr"]) for f in d.chain["given"]["facts"]])
    moves = [x for s in d.chain["steps"] for c in s["change"] for x in (c["to"], c.get("if", "0"))]
    used = asked | facts | set().union(*map(names, moves))
    state = [k for k, q in d.q.items() if q["group"] == "state"]
    silent = sorted(k for k in state if k not in asked)
    free = sorted(k for k, q in d.q.items() if q["group"] == "thing" and k not in asked | facts)
    want = ["hole_ended"] if not mut else []
    ok = used <= known and free == want and len(silent) == 9 and "in_middle" in silent and "ring_theirs" not in used
    return ok, "all names are on the list; no joint asks for %s; the thing no joint owes: %s" % (", ".join(silent), free)


def c2(d, mut):
    """all else stays as it was; what never changes, by plain sums"""
    bad = []
    for depth in ("depth_lo", "depth_hi"):
        w = Walk(d.chain, d.num, MAIN, depth=depth, leaky=mut)
        for i, s in enumerate(d.chain["steps"]):
            a, b = w.states[i], w.states[i + 1]
            bad += [k for k in b if k in a and a[k] != b[k] and k not in {c["set"] for c in s["change"]}]
            for inv in d.chain["invariants"]:
                x = val(inv["expr"], b)
                if inv["form"] != "true" and i == 0:
                    continue
                y = None if inv["form"] == "true" else val(inv["expr"], a)
                if not (x if inv["form"] == "true" else near(x, y) if inv["form"] == "same" else x >= y):
                    bad.append(inv["id"])
    later = {c["set"] for s in d.chain["steps"][1:] for c in s["change"]}
    untouched = [i["id"] for i in d.chain["invariants"] if not names(i["expr"]) & later]
    return not bad and untouched == ["K1", "K4", "K5", "K6"], (
        "17 steps, both ends of l: nothing moves that isn't named, all 8 sums keep.  %s keep because no step ever "
        "writes their quantities" % ", ".join(untouched))


def c3(d, mut):
    """their verdicts for M's shape against my own walks"""
    things = [k for k, q in d.q.items() if q["group"] == "thing"]
    full = [d.truth(Walk(d.chain, d.num, MAIN, depth=x)) for x in ("depth_lo", "depth_hi")]
    less = [d.truth(Walk(d.chain, d.num, MAIN, lack=(t,))) for t in things]
    holds, open_ = d.kinds("holds"), d.kinds("open")
    if mut:
        open_ = open_ + [holds.pop()]
    bad = [k for k in holds if not all(t[k] for t in full)]
    never = [k for k in open_ if all(t[k] for t in less)]
    ok = not bad and never == ["S04.N4"]
    return ok, "with every ?thing there all 76 are met; each open one fails if its thing is gone, but %s, an amount" % (
        ", ".join(never))


def c4(d, mut):
    """the page's counts"""
    got = {s: tuple(sum(x[k]["verdict"] == v for k in d.ids) for v in ("holds", "clash", "open"))
           for s, x in d.joints.items()}
    said = {tuple(map(int, m)) for m in re.findall(r"(\d\d), (\d), (\d\d)", d.page)}
    parts = SET + IDLE + SUMS + BOOKS
    ok = got[MAIN] == (51, 0, 25) and set(got.values()) == said and sorted(parts) == sorted(d.kinds("holds"))
    ok = ok and [len(x) for x in (IDLE, SET, BOOKS, SUMS)] == [16, 9, 17, 9 + mut]
    return ok, ("51, 0, 25 and the other shapes as printed.  Of the 51: 16 ask about what this shape hasn't, 9 are true "
                "as it is set, 17 are the list's own books, 9 rest on an amount")


def c5(d, mut):
    """a debt that is paid without being asked for"""
    j = d.joints["H823"]
    t = d.truth(Walk(d.chain, d.num, "H823", lack=() if mut else ("hole_ended",)))
    asks = {y for k in d.ids if j[k]["verdict"] == "open" for y in j[k]["owes"]}
    free = [s for s in d.joints if d.joints[s]["S14.N1"]["verdict"] == "holds"]
    ok = j["S14.N1"]["verdict"] == "holds" and not t["S14.N1"] and "?hole_ended" not in asks and len(free) == 9
    return ok, "'no hole is left' holds in all 9 shapes, in 823's too, where a hole of E stands: ?hole_ended is taken " \
        "for granted and never listed"


def c6(d, mut):
    """how fast a hole of E gives itself away along the lines that end on it, and what that does to the write"""
    nats = d.num["bits_body"] * math.log(2)
    power = math.pi / 12 / (2 * math.pi) ** 2                      # one lane outward, heat 1/(2 pi c): pi T^2/12
    weight = 3 * nats / (4 * math.pi)                                             # E c of a full hole, five dimensions
    one = weight / power                                                          # clocks x lanes for one E: 36 a nat
    out = []
    for x in ("depth_lo", "depth_hi"):
        w = Walk(d.chain, d.num, MAIN, depth=x).states[0]
        t0 = one / (2 * w["q"])                                                            # both planes, one kind
        t = math.sqrt(t0 * d.num["K_lane"] * d.num["bits_body"] / w["q"])              # what comes in = what goes out
        out.append((t, w["T"], t / t0, t * w["size"] / d.num["light"]))
    ok = near(one / nats, 36 if not mut else 18) and all(abs(o[2] - math.sqrt(2) / 3) < 1e-4 for o in out)
    ok = ok and 8e3 < out[0][1] / out[0][0] < 1e4 and 1.7e3 < out[1][1] / out[1][0] < 1.9e3
    return ok, "36 nats of lane for one E (exact); so the write that keeps E is %.1e; %.1e clocks, %.1e; %.1e s, not " \
        "%.1e; %.1e, and takes %.2f E along" % (
            out[0][0], out[1][0], out[0][3], out[1][3], out[0][1], out[1][1], out[0][2])


def c7(d, mut):
    """the bill goes by the width"""
    out = []
    for x in ("depth_lo", "depth_hi"):
        w = Walk(d.chain, d.num, MAIN, depth=x).states[0]
        narrow = math.sqrt(d.num["K_own"] / w["q"])                                   # its width over the README's own
        out.append((4 * w["a"] ** 2, 4 * narrow**2, w["below_lines"], narrow))
    ok = all(near(o[0], 4 if not mut else 1) and near(o[1], o[2]) for o in out)
    return ok, "at its own width 4 E; the file puts %.0e; %.0e for M's shape, which is a place %.3f; %.3f as wide" % (
        out[0][2], out[1][2], out[0][3], out[1][3])


def c8(d, mut):
    """every quoted word stands where I say"""
    miss = [q for where, q in QUOTES if flat(q) not in page_of(where)] + (["x"] if mut else [])
    return not miss, "%d quotes found%s" % (len(QUOTES), ": NOT %s" % miss if miss else "")


def c9(d, mut):
    """the joints I judged"""
    drawn = random.Random(829 + mut).sample(d.ids, 20)
    mine = set(drawn) | {k for k in d.ids if k[:3] in SEVEN}
    other = sorted(k for k in mine if (k in MY_OPEN) != (d.joints[MAIN][k]["verdict"] == "open"))
    idle, lone = [k for k in drawn if k in IDLE], [k for k in other if k in drawn]
    ok = len(mine) == 48 and other == ["S13.N1", "S13.N3"] and len(idle) == 4 and lone == ["S13.N3"] and MY_OPEN <= mine
    return ok, "20 drawn and all 41 of the seven steps, 48 in all: I differ at %s; of the 20, %d ask about what this " \
        "shape hasn't" % (", ".join(other), len(idle))


def c10(d, mut):
    """the 16 questions against the open joints"""
    rows = [r.split("|") for r in d.page.splitlines() if re.match(r"\| \d+ \|", r)]
    got = []
    for r in rows:
        cell = re.sub(r"(S\d\d)\.N(\d+)((?:, \d+)+)", lambda m: ", ".join(
            "%s.N%s" % (m.group(1), x) for x in [m.group(2)] + re.findall(r"\d+", m.group(3))), r[3])
        got += re.findall(r"S\d\d\.N\d+", cell)
    twice = [k for k in got if got.count(k) > 1]
    ok = len(rows) == 16 - mut and sorted(got) == sorted(d.kinds("open")) and not twice
    return ok, "16 rows, each of the 25 open joints in just one"


def c11(d, mut):
    """my changes, through their program"""
    c = changed(d.chain)
    if mut:
        need(c, "S11.N8")["expr"] += " and gap == 2*d"
    _, g = black_box(c)
    n = [sum(v["verdict"] == x for k, v in g.items() if "." in k) for x in ("holds", "clash", "open")] if g else []
    owes = {y for k, v in g.items() if "." in k and v["verdict"] == "open" for y in v["owes"]}
    ok = n == [55, 0, 28] and not g["never changes"] and {"?to_n", "?rest_out", "?entangler", "?reaches_both"} <= owes
    return ok, "7 joints more: %s hold, clash, open; %d ?things and the leak" % (n, len(owes) - 1)


def c12(d, mut):
    """my page keeps its size"""
    path = os.path.join(HERE, "CHECK-STATEMENT-829.md")
    if not os.path.exists(path):
        return not mut, "no page yet"
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 - 60 * mut and not x.startswith("|")]
    here = flat(" ".join(lines))
    loose = [q for _, q in QUOTES if flat(q) not in here]
    return len(lines) <= 100 and not long_, "%d lines, too long: %s; %d of the quotes are for the changes only" % (
        len(lines), long_ or "none", len(loose))


CHECKS = (c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12)


def broken(after):
    d = Data()
    base = changed(d.chain) if after else d.chain
    _, old = black_box(base)
    n = 0
    for name, f in WRONG:
        c = copy.deepcopy(base)
        f(c)
        out, new = black_box(c)
        said = tell(base, old, c, new, out)
        n += bool(said)
        print("%-50s %s" % (name, said or "NOT NOTICED"), flush=True)
    print("%d of %d noticed %s" % (n, len(WRONG), "with my changes" if after else "by the statement as it stands"))


def rows():
    """id, field, what stands there, what to put"""
    chain, out = json.loads(read("warp_chain.json")), []
    dump = lambda x: json.dumps(x, ensure_ascii=False)
    out += [("quantities." + k, "new", "", dump(v)) for k, v in NEW_QUANTITIES.items()]
    out += [("given.numbers." + k, "new", "", dump({a: b for a, b in v.items() if a not in ("mine", "value")}))
            for k, v in NEW_NUMBERS.items()]
    out += [(f["id"], "new fact", "", dump(f)) for f in NEW_FACTS]
    out += [(n["id"], "new need", "", dump(n)) for _, n in NEW_NEEDS] + [(g["id"], "new change", "", dump(g))
                                                                       for _, g in NEW_CHANGES]
    out += [(g["id"], "if", g["if"], OUT) for g in step(chain, "S12")["change"][:5]]
    for id_, field, new in EDITS:
        if id_ in chain["shapes"]:
            old = chain["shapes"][id_]["set"][field.split(".")[1]]
        else:
            place = (chain["given"]["numbers"].get(id_) or chain["quantities"].get(id_) or next(
                (x for x in chain["given"]["facts"] + chain["steps"] if x["id"] == id_), None) or need(chain, id_))
            old = place.get(field, "")
        out.append((id_, field, old if isinstance(old, str) else dump(old), new if isinstance(new, str) else dump(new)))
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--broken":
        broken("after" in argv)
        return 0
    if argv[0] == "--changes":
        text = "\n".join("\t".join(r) for r in [("id", "field", "stands", "to put")] + rows()) + "\n"
        with open(os.path.join(HERE, "changes_829.tsv"), "w", encoding="utf-8") as f:
            f.write(text)
        print(text)
        return 0
    if argv[0] == "--write":
        if os.path.abspath(argv[1]).startswith(os.path.abspath(BUILD)):
            raise SystemExit("not into build")
        with open(os.path.join(argv[1], "warp_chain.json"), "w", encoding="utf-8") as f:
            c = changed(json.loads(read("warp_chain.json")))
            for n in c["given"]["numbers"].values():
                n.pop("mine", None)
            json.dump(c, f, indent=1, ensure_ascii=False)
        return 0
    mut, d, bad = argv[0] == "--mutants", Data(), 0
    for c in CHECKS:
        try:
            ok, said = c(d, mut)
        except (KeyError, ValueError, TypeError) as e:
            ok, said = mut, "%s: %s" % (type(e).__name__, e)                         # a crash is never a catch
        good = ok != mut
        bad += not good
        print("%-4s %-4s %s" % (c.__name__, ("ok" if good else "BAD") if not mut else "caught" if good else "MISSED",
                                said if not mut else ""), flush=True)
    print("all good" if not bad else "%d BAD" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
