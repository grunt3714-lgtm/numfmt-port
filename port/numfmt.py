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
    """CRC-8, polynomial 0x07, initial value 0, no reflection, as in ref/numfmt.c.

    The C loops over the string's bytes; the argument arrives here as text, so
    match the bytes the CLI would have seen (UTF-8, with undecodable bytes
    passed through unchanged).
    """
    crc = 0
    for byte in s.encode("utf-8", "surrogateescape"):
        crc ^= byte
        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ 0x07) & 0xff
            else:
                crc = (crc << 1) & 0xff
    return str(crc)
