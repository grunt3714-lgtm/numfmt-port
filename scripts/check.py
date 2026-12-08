"""Run one function's differential check locally, the way the board runs it (with a seed of your choosing; the board
uses its own secret ones).

    python3 scripts/check.py <function> [--seed N] [--n 200] [--show K]

Prints TAP: one line per case, `not ok` where the port's line differs from the C reference's. --show K prints case
K's arguments, the reference's answer and yours. Needs gcc and python3 (or run it in the project's image, see
README.md)."""
import argparse
import json
import os
import subprocess
import sys
import tempfile

ap = argparse.ArgumentParser()
ap.add_argument("function")
ap.add_argument("--seed", default="1")
ap.add_argument("--n", type=int, default=200)
ap.add_argument("--show", type=int)
a = ap.parse_args()
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp(prefix="numfmt-check-")
cases, ref, port = (os.path.join(tmp, d) for d in ("cases", "ref", "port"))
for d in (cases, ref, port):
    os.mkdir(d)
env = {**os.environ, "SWARM_SEED": a.seed, "SWARM_CASES_COUNT": str(a.n)}
subprocess.run([sys.executable, "ref/gen.py", a.function], cwd=root, env={**env, "SWARM_OUT": cases}, check=True)
subprocess.run([sys.executable, "ref/run.py", a.function], cwd=root, env={**env, "SWARM_CASES": cases, "SWARM_OUT": ref}, check=True)
subprocess.run([sys.executable, "port/run.py", a.function], cwd=root, env={**env, "SWARM_CASES": cases, "SWARM_OUT": port}, check=True)
names = sorted(os.listdir(cases))
print(f"1..{len(names)}")
bad = 0
for i, c in enumerate(names):
    want = open(os.path.join(ref, c + ".out"), "rb").read()
    got = open(os.path.join(port, c + ".out"), "rb").read()
    ok = want == got
    bad += not ok
    print(f"{'ok' if ok else 'not ok'} {i + 1} - {c}")
    if a.show == i + 1:
        print(f"# args: {json.load(open(os.path.join(cases, c)))!r}\n# reference: {want!r}\n# port:      {got!r}")
print(f"# {len(names) - bad} of {len(names)} agree", file=sys.stderr)
sys.exit(1 if bad else 0)
