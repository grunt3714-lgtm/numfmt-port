"""Coverage judge (check `surface`): which functions ref/numfmt.h exports, and which of them a parity item checks.
Reports reference_coverage (0..1) and the uncovered functions. Runs in the referee's copy, so it reads the frozen
swarm.yaml."""
import json
import os
import re

exported = re.findall(r"\bnf_(\w+)\s*\(", open("ref/numfmt.h").read())
yaml_text = open("swarm.yaml").read()
par = yaml_text.split("\nparity:", 1)[1] if "\nparity:" in yaml_text else ""
listed = set(re.findall(r"checks:\s*\[\s*diff_(\w+)\s*\]", par))
uncovered = [f for f in exported if f not in listed]
json.dump({"status": "pass",
           "metrics": {"reference_coverage": (len(exported) - len(uncovered)) / len(exported)},
           "uncovered": uncovered},
          open(os.path.join(os.environ["SWARM_OUT"], "result.json"), "w"))
