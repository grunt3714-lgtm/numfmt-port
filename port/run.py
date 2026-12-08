"""The port's answers: python3 port/run.py <function>. For each case in $SWARM_CASES, calls numfmt.nf_<function>
with the case's arguments (strings) and writes the line it returns to $SWARM_OUT/<case>.out.
Protected: the board's checks rely on it. Change port/numfmt.py instead."""
import json
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numfmt  # noqa: E402

fn = sys.argv[1]
impl = getattr(numfmt, "nf_" + fn, None)
cases, out = os.environ["SWARM_CASES"], os.environ["SWARM_OUT"]
for c in sorted(os.listdir(cases)):
    args = json.load(open(os.path.join(cases, c)))
    try:
        line = "MISSING nf_" + fn if impl is None else impl(*args)
    except Exception:
        line = "EXCEPTION " + traceback.format_exc().strip().splitlines()[-1]
    with open(os.path.join(out, c + ".out"), "w") as f:
        f.write(f"{line}\n")
