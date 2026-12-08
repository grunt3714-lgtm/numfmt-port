"""The reference's answers: python3 ref/run.py <function>. Builds ref/numfmt.c, then writes what it prints for each
case in $SWARM_CASES to $SWARM_OUT/<case>.out."""
import json
import os
import subprocess
import sys
import tempfile

fn = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
exe = os.path.join(tempfile.mkdtemp(prefix="numfmt-"), "numfmt_cli")
subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(here, "numfmt.c")], check=True)
cases, out = os.environ["SWARM_CASES"], os.environ["SWARM_OUT"]
for c in sorted(os.listdir(cases)):
    args = json.load(open(os.path.join(cases, c)))
    r = subprocess.run([exe, fn, *args], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"reference exited {r.returncode} on {c}: {args!r}")
    with open(os.path.join(out, c + ".out"), "wb") as f:
        f.write(r.stdout)
