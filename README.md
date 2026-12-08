# numfmt: C to Python, at parity

`ref/numfmt.c` is a small C library (integer and string helpers) with a command-line front end, `numfmt_cli
<function> <args...>`. `port/numfmt.py` is its Python port: each `nf_<function>(*args)` takes the same arguments as
strings and returns the line the C prints, without the newline.

**The C is the specification.** Same inputs, same output, byte for byte: C's truncating `/` and `%`, overflow,
invalid input, the exact format.

## How "done" is decided

`swarm.yaml` has a `parity:` list with one item per function, each checked by a differential check
(`diff_<function>`). It generates inputs, runs the C and the port on them, and compares the output. After every merge
the board runs every item's check on `main` itself, with a secret seed it picks for that commit, and shows each
item's state on the project page. A failing item opens a task to fix it. The coverage check `surface` compares the
list with what `ref/numfmt.h` exports; a function the list misses opens a task to list it. The goal is reached only
when every exported function is listed and matches.

## Run a check yourself

    python3 scripts/check.py gcd              # TAP, one line per case
    python3 scripts/check.py gcd --seed 7 --show 3

It needs gcc and python3. The board runs checks in the image named under `environment:` in swarm.yaml (gcc 14.4,
Python 3.13). To run it the same way:

    docker run --rm -v "$PWD":/work -w /work gcc@sha256:6c530332472c90f01c645c37b849518d5d26e450ff7812d49ace44fade708727 python3 scripts/check.py gcd

Protected (changes need the rules process): `ref/`, `port/run.py`, `scripts/`, `swarm.yaml`.
