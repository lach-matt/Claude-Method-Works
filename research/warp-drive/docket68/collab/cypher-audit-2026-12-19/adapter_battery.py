"""Recommendation 9: per-adapter deliberate-breakage battery (warp-theory-collaboration, 2026-12-19).

Run from the root of a clean checkout at the head under test:
    python3 adapter_battery.py <revision> <output-file>

For each of the six native adapters it applies three probes in turn -- P1 corrupts a native field, P2 invalidates a
declared dependency or the source-schema binding, P3 makes the native validator return no findings -- and records
the hub status and exit code, every failing unittest, and the runner's first failing check. Every probe is restored
with `git checkout -- .` before the next. The runner's `global index frontier` check fails on any dirty tree, so an
uncommitted probe that nothing else catches stops there; re-run such a probe as a local, unpushed commit.
"""
import json
import os
import re
import shutil
import subprocess
import sys

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
HEAD, OUT = sys.argv[1], sys.argv[2]
REPORT = os.path.join(os.path.dirname(os.path.abspath(OUT)), "adapter_rsv.json")
GRAPH = "research/typed-constraint-graph.v0.1.json"
CLAIMS = "research/claim-hypothesis-contracts.v0.1.json"
EQUATIONS = "research/equation-registry.v0.1.json"
COSMO = "research/cosmological-polytope-face-index.v0.1.json"
POSITIVE = "research/positive-geometry-index.v0.1.json"
TROPICAL = "research/tropical-positive-face-index.v0.1.json"
READY = ("NATIVE_ADAPTER_READY", "NATIVE_FINITE_CELL", "NOT-RUN", "UNSUPPORTED")


def clean():
    for root, dirs, _ in os.walk("."):
        if "__pycache__" in dirs:
            shutil.rmtree(os.path.join(root, "__pycache__"))


def restore():
    subprocess.run(["git", "checkout", "--", "."], check=True)
    clean()
    status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
    assert status == "", status


def jedit(path, fn):
    data = json.load(open(path))
    fn(data)
    json.dump(data, open(path, "w"), indent=2, ensure_ascii=False)


def bypass(path, funcname):
    """Insert `return []` as the first statement of a top-level validator function."""
    text = open(path).read()
    match = re.search(r"^def %s\(.*?\).*?:\n" % funcname, text, re.M | re.S)
    assert match, funcname
    end = match.end()
    doc = re.match(r'(\s+"""[\s\S]*?"""\n)', text[end:])
    if doc:
        end += doc.end()
    open(path, "w").write(text[:end] + "    return []\n" + text[end:])


def drop_node(node_id):
    def fn(graph):
        before = len(graph["nodes"])
        graph["nodes"] = [n for n in graph["nodes"] if n["id"] != node_id]
        assert len(graph["nodes"]) == before - 1, node_id
        graph["edges"] = [e for e in graph["edges"] if node_id not in (e["from"], e["to"])]
    jedit(GRAPH, fn)


def set_field(path, section, key, value_fn):
    def fn(data):
        data[section][0][key] = value_fn(data[section][0][key])
    return lambda: jedit(path, fn)


def break_schema(path):
    return lambda: jedit(path, lambda d: d.__setitem__("schema", d["schema"] + "-x"))


def observe(target):
    hub_run = subprocess.run([sys.executable, "computational/native_index_hub.py"],
                             capture_output=True, text=True)
    try:
        report = json.loads(hub_run.stdout)
        mine = [x for x in report["results"] if x["index_id"] == target]
        hub = f"exit {hub_run.returncode}; {target}: "
        hub += f"{mine[0]['status']} ({(mine[0].get('reason') or '')[:110]})" if mine else "absent"
        others = sorted({x["index_id"] for x in report["results"]
                         if x["index_id"] != target and x["status"] not in READY})
        if others:
            hub += f"; others not ready: {others}"
    except (ValueError, KeyError):
        hub = f"exit {hub_run.returncode}; unparsed ({(hub_run.stdout + hub_run.stderr)[:160]})"
    tests = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "computational",
                            "-p", "test_*.py"], capture_output=True, text=True)
    failing = sorted(set(re.findall(r"^(?:FAIL|ERROR): (\S+) \(", tests.stderr, re.M)))
    tail = tests.stderr.strip().splitlines()[-1] if tests.stderr.strip() else ""
    subprocess.run([sys.executable, "computational/validate_research_system.py", "--revision", HEAD,
                    "--report", REPORT], capture_output=True, text=True)
    try:
        result = json.load(open(REPORT))
        runner = (f"{result['status']} {result['passed_checks']}/{result['total_checks']} "
                  f"failed_check={result['failed_check']}")
    except (OSError, ValueError, KeyError):
        runner = "no report"
    return hub, tail, failing, runner


PROBES = [
    ("index.typed-constraint-graph", "P1 edges[0].to -> 'no.such.node'",
     set_field(GRAPH, "edges", "to", lambda _: "no.such.node")),
    ("index.typed-constraint-graph", "P2 source schema binding broken", break_schema(GRAPH)),
    ("index.typed-constraint-graph", "P3 validate_graph returns []",
     lambda: bypass("computational/validate_constraint_graph.py", "validate_graph")),
    ("index.claim-hypothesis-contracts", "P1 contracts[0].equation -> 'eq.no.such'",
     set_field(CLAIMS, "contracts", "equation", lambda _: "eq.no.such")),
    ("index.claim-hypothesis-contracts", "P2 drop graph node of contracts[0].claim and its edges",
     lambda: drop_node(json.load(open(CLAIMS))["contracts"][0]["claim"])),
    ("index.claim-hypothesis-contracts", "P3 validate_claim_contracts returns []",
     lambda: bypass("computational/validate_claim_hypothesis_contracts.py", "validate_claim_contracts")),
    ("index.equation-registry", "P1 dimensional_checks[0].equation -> 'eq.no.such'",
     set_field(EQUATIONS, "dimensional_checks", "equation", lambda _: "eq.no.such")),
    ("index.equation-registry", "P2 drop graph node of equations[0].coordinate and its edges",
     lambda: drop_node(json.load(open(EQUATIONS))["equations"][0]["coordinate"])),
    ("index.equation-registry", "P3 validate_equation_registry returns []",
     lambda: bypass("computational/validate_equation_registry.py", "validate_equation_registry")),
    ("index.cosmological-polytope-faces", "P1 finite_witnesses[0].expected_dimension + 1",
     set_field(COSMO, "finite_witnesses", "expected_dimension", lambda v: v + 1)),
    ("index.cosmological-polytope-faces", "P2 source schema binding broken", break_schema(COSMO)),
    ("index.cosmological-polytope-faces", "P3 validate_cosmological_index returns []",
     lambda: bypass("computational/validate_cosmological_polytope_index.py", "validate_cosmological_index")),
    ("index.positive-geometry", "P1 geometries[0].dimension + 1",
     set_field(POSITIVE, "geometries", "dimension", lambda v: v + 1)),
    ("index.positive-geometry", "P2 source schema binding broken", break_schema(POSITIVE)),
    ("index.positive-geometry", "P3 validate_index returns []",
     lambda: bypass("computational/positive_geometry_index.py", "validate_index")),
    ("index.tropical-positive-face", "P1 finite_witnesses[0].complex_dimension + 1",
     set_field(TROPICAL, "finite_witnesses", "complex_dimension", lambda v: v + 1)),
    ("index.tropical-positive-face", "P2 source schema binding broken", break_schema(TROPICAL)),
    ("index.tropical-positive-face", "P3 validate_registry returns []",
     lambda: bypass("computational/validate_tropical_positive_face_index.py", "validate_registry")),
]

restore()
with open(OUT, "w") as out:
    hub, tail, failing, runner = observe("index.typed-constraint-graph")
    out.write(f"BASELINE | hub: {hub} | tests: {tail} {failing} | runner: {runner}\n")
    out.flush()
    for target, label, apply in PROBES:
        apply()
        clean()
        hub, tail, failing, runner = observe(target)
        out.write(f"{target} | {label}\n   hub: {hub}\n   tests: {tail} | failing: {failing}\n"
                  f"   runner: {runner}\n")
        out.flush()
        restore()
    out.write("done; tree clean\n")
