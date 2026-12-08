"""numfmt in Python: a port of ref/numfmt.c.

Each nf_<name> takes the command-line arguments numfmt_cli takes (as strings) and returns the line it prints,
without the newline. ref/numfmt.c is the specification: same inputs, same output, byte for byte.
"""


def nf_gcd(a, b):
    raise NotImplementedError


_LONG_MIN = -(2 ** 63)
_LONG_MAX = 2 ** 63 - 1
_WS = " \t\n\v\f\r"


def _atol(s):
    """C atol() on a string: optional leading whitespace, optional sign, decimal digits;
    stops at the first non-digit; no digits gives 0; overflow clamps to LONG_MIN/LONG_MAX."""
    i, n = 0, len(s)
    while i < n and s[i] in _WS:
        i += 1
    sign = 1
    if i < n and s[i] in "+-":
        if s[i] == "-":
            sign = -1
        i += 1
    v = 0
    while i < n and "0" <= s[i] <= "9":
        v = v * 10 + (ord(s[i]) - 48)
        i += 1
    v *= sign
    if v > _LONG_MAX:
        v = _LONG_MAX
    elif v < _LONG_MIN:
        v = _LONG_MIN
    return v


def nf_idiv(a, b):
    """numfmt_cli idiv A B: C's truncating / and %; "ERR div0" when B is 0."""
    x, y = _atol(a), _atol(b)
    if y == 0:
        return "ERR div0"
    if x == _LONG_MIN and y == -1:
        # C traps here (SIGFPE on x86-64) and prints nothing; match the empty output.
        return ""
    q = abs(x) // abs(y)
    if (x < 0) != (y < 0):
        q = -q
    return "%d %d" % (q, x - q * y)


def _strtoul10(s):
    """C strtoul(s, NULL, 10) as an unsigned 64-bit value: optional leading whitespace and
    sign, decimal digits, stops at the first non-digit; no digits gives 0; if the digit accumulation overflows
    64 bits glibc returns 2**64 - 1 with ERANGE whatever the sign; otherwise negative
    results are the two's complement negation of the magnitude."""
    i, n = 0, len(s)
    while i < n and s[i] in " \t\n\v\f\r":
        i += 1
    sign = 1
    if i < n and s[i] in "+-":
        if s[i] == "-":
            sign = -1
        i += 1
    v = 0
    while i < n and "0" <= s[i] <= "9":
        v = v * 10 + (ord(s[i]) - 48)
        if v > 2 ** 64 - 1:
            return 2 ** 64 - 1
        i += 1
    if sign < 0:
        v = (-v) % (2 ** 64)
    return v


def nf_popcount(x):
    """numfmt_cli popcount A: the number of 1 bits C's nf_popcount(strtoul(A, NULL, 10)) counts."""
    return str(bin(_strtoul10(x)).count("1"))


def nf_to_base(n, base):
    raise NotImplementedError


def nf_parse_int(s):
    raise NotImplementedError


def nf_crc8(s):
    raise NotImplementedError
