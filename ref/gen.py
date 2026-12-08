"""Inputs for one function: python3 ref/gen.py <function>. Writes $SWARM_CASES_COUNT case files to $SWARM_OUT,
each a JSON list of the command-line arguments after the function name. Seeded by $SWARM_SEED."""
import json
import os
import random
import sys

fn = sys.argv[1]
rng = random.Random(f"{fn}:{os.environ.get('SWARM_SEED', '0')}")
out = os.environ["SWARM_OUT"]
n = int(os.environ.get("SWARM_CASES_COUNT", "200"))
PRINTABLE = [chr(c) for c in range(32, 127)] + ["\t"]


def num(big=10 ** 12):
    return rng.choice([0, 1, -1, 2, -2, 7, -7, rng.randint(-100, 100), rng.randint(-big, big), rng.randint(-big, big)])


def text(k=None):
    k = rng.randint(0, 40) if k is None else k
    return "".join(rng.choice(PRINTABLE) for _ in range(k))


def case():
    if fn == "gcd":
        return [num(), num()]
    if fn == "idiv":
        return [num(), rng.choice([0, num(), num(1000)])]
    if fn == "popcount":
        return [rng.choice([0, 1, 2 ** 64 - 1, 2 ** 63, rng.getrandbits(rng.randint(1, 64))])]
    if fn == "to_base":
        return [rng.choice([num(), -(2 ** 63), 2 ** 63 - 1]), rng.choice([rng.randint(2, 36), rng.randint(-3, 40), 10, 16, 2])]
    if fn == "parse_int":
        sign = rng.choice(["", "+", "-", "--", "+-"])
        lead = rng.choice(["", " ", "  ", "\t", " \t "])
        digits = rng.choice(["", "0", str(rng.randint(0, 10 ** 6)), str(rng.randint(0, 10 ** 25)),
                             "9223372036854775807", "9223372036854775808", "00012"])
        return [lead + sign + digits + rng.choice(["", "abc", " 5", "x1", "-3", text(3)])]
    if fn == "crc8":
        return [text()]
    if fn == "collatz":
        return [rng.choice([0, -5, 1, 2, 27, rng.randint(1, 10 ** 6), rng.randint(-10, 10)])]
    if fn == "rot13":
        return [text()]
    raise SystemExit(f"gen.py: no such function {fn!r}")


for i in range(n):
    with open(os.path.join(out, f"{fn}-{i:04}"), "w") as f:
        json.dump([str(a) for a in case()], f)
