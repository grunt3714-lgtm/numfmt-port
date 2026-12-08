"""numfmt in Python: a port of ref/numfmt.c.

Each nf_<name> takes the command-line arguments numfmt_cli takes (as strings) and returns the line it prints,
without the newline. ref/numfmt.c is the specification: same inputs, same output, byte for byte.
"""


_LONG_MIN = -(2 ** 63)
_LONG_MAX = 2 ** 63 - 1


def _atol(s):
    """C atol(): strtol(s, NULL, 10) cast to long.

    Skips leading whitespace, then one optional sign, then digits.
    Stops at the first non-digit; no digits gives 0. Values that do not
    fit in a long saturate at LONG_MAX / LONG_MIN (with the sign applied).
    """
    i, n = 0, len(s)
    while i < n and s[i] in " \t\n\v\f\r":
        i += 1
    neg = False
    if i < n and s[i] in "+-":
        neg = s[i] == "-"
        i += 1
    acc = 0
    over = False
    while i < n and "0" <= s[i] <= "9":
        acc = acc * 10 + (ord(s[i]) - 48)
        if acc > _LONG_MAX:
            acc = _LONG_MAX
            over = True
        i += 1
    if over:
        # strtol saturates: LONG_MAX positive, LONG_MIN negative (|LONG_MIN| = LONG_MAX + 1)
        return _LONG_MIN if neg else _LONG_MAX
    v = -acc if neg else acc
    return v


def _trunc_mod(a, b):
    """C's % for truncating division: the remainder takes the sign of a."""
    r = abs(a) % abs(b)
    return -r if a < 0 else r


def nf_gcd(a, b):
    a = _atol(a)
    b = _atol(b)
    while b != 0:
        t = _trunc_mod(a, b)
        a = b
        b = t
    return str(a)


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
