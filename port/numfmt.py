"""numfmt in Python: a port of ref/numfmt.c.

Each nf_<name> takes the command-line arguments numfmt_cli takes (as strings) and returns the line it prints,
without the newline. ref/numfmt.c is the specification: same inputs, same output, byte for byte.
"""


def nf_gcd(a, b):
    raise NotImplementedError


def nf_idiv(a, b):
    raise NotImplementedError


def nf_popcount(x):
    raise NotImplementedError


def nf_to_base(n, base):
    raise NotImplementedError


def nf_parse_int(s):
    raise NotImplementedError


def nf_crc8(s):
    raise NotImplementedError
