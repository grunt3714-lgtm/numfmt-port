/* numfmt: the reference. A port must print exactly what `numfmt_cli <function> <args...>` prints. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "numfmt.h"

/* Euclid with C's truncating %, so the sign follows the inputs. */
long nf_gcd(long a, long b) {
    while (b != 0) {
        long t = a % b;
        a = b;
        b = t;
    }
    return a;
}

/* Truncating division; -1 when b is 0. */
int nf_idiv(long a, long b, long *q, long *r) {
    if (b == 0)
        return -1;
    *q = a / b;
    *r = a % b;
    return 0;
}

int nf_popcount(unsigned long x) {
    int n = 0;
    while (x) {
        x &= x - 1;
        n++;
    }
    return n;
}

/* Lower-case digits; base outside 2..36 gives an empty string. */
void nf_to_base(long n, int base, char *out) {
    static const char digits[] = "0123456789abcdefghijklmnopqrstuvwxyz";
    char tmp[80];
    int i = 0, j = 0;
    unsigned long m;
    if (base < 2 || base > 36) {
        out[0] = '\0';
        return;
    }
    m = n < 0 ? 0UL - (unsigned long)n : (unsigned long)n;
    do {
        tmp[i++] = digits[m % (unsigned long)base];
        m /= (unsigned long)base;
    } while (m);
    if (n < 0)
        out[j++] = '-';
    while (i)
        out[j++] = tmp[--i];
    out[j] = '\0';
}

/* Like strtol(s, &e, 10): leading spaces and tabs, one sign, digits; saturates at LONG_MIN/LONG_MAX.
   *end is the index just past the last digit, or 0 when there are no digits. */
long nf_parse_int(const char *s, int *end) {
    int i = 0, neg = 0, any = 0;
    unsigned long acc = 0, lim;
    int over = 0;
    while (s[i] == ' ' || s[i] == '\t')
        i++;
    if (s[i] == '+' || s[i] == '-')
        neg = s[i++] == '-';
    lim = neg ? (unsigned long)LONG_MAX + 1UL : (unsigned long)LONG_MAX;
    while (s[i] >= '0' && s[i] <= '9') {
        unsigned d = (unsigned)(s[i] - '0');
        any = 1;
        if (!over && (acc > (lim - d) / 10UL))
            over = 1;
        if (!over)
            acc = acc * 10UL + d;
        i++;
    }
    if (!any) {
        *end = 0;
        return 0;
    }
    *end = i;
    if (over)
        return neg ? LONG_MIN : LONG_MAX;
    return neg ? (long)(0UL - acc) : (long)acc;
}

/* CRC-8, polynomial 0x07, initial value 0, no reflection. */
unsigned nf_crc8(const char *s) {
    unsigned crc = 0;
    for (; *s; s++) {
        crc ^= (unsigned char)*s;
        for (int k = 0; k < 8; k++)
            crc = (crc & 0x80) ? ((crc << 1) ^ 0x07) & 0xff : (crc << 1) & 0xff;
    }
    return crc;
}

/* Steps to reach 1; -1 for n <= 0. */
long nf_collatz(long n) {
    long steps = 0;
    if (n <= 0)
        return -1;
    while (n != 1) {
        n = (n % 2) ? 3 * n + 1 : n / 2;
        steps++;
    }
    return steps;
}

void nf_rot13(const char *s, char *out) {
    int i = 0;
    for (; s[i]; i++) {
        char c = s[i];
        if (c >= 'a' && c <= 'z')
            c = (char)('a' + (c - 'a' + 13) % 26);
        else if (c >= 'A' && c <= 'Z')
            c = (char)('A' + (c - 'A' + 13) % 26);
        out[i] = c;
    }
    out[i] = '\0';
}

int main(int argc, char **argv) {
    char buf[4096];
    const char *f;
    if (argc < 2)
        return 2;
    f = argv[1];
    if (!strcmp(f, "gcd") && argc == 4) {
        printf("%ld\n", nf_gcd(atol(argv[2]), atol(argv[3])));
    } else if (!strcmp(f, "idiv") && argc == 4) {
        long q, r;
        if (nf_idiv(atol(argv[2]), atol(argv[3]), &q, &r))
            printf("ERR div0\n");
        else
            printf("%ld %ld\n", q, r);
    } else if (!strcmp(f, "popcount") && argc == 3) {
        printf("%d\n", nf_popcount(strtoul(argv[2], NULL, 10)));
    } else if (!strcmp(f, "to_base") && argc == 4) {
        nf_to_base(atol(argv[2]), atoi(argv[3]), buf);
        printf("%s\n", buf);
    } else if (!strcmp(f, "parse_int") && argc == 3) {
        int end;
        long v = nf_parse_int(argv[2], &end);
        printf("%ld %d\n", v, end);
    } else if (!strcmp(f, "crc8") && argc == 3) {
        printf("%u\n", nf_crc8(argv[2]));
    } else if (!strcmp(f, "collatz") && argc == 3) {
        printf("%ld\n", nf_collatz(atol(argv[2])));
    } else if (!strcmp(f, "rot13") && argc == 3 && strlen(argv[2]) < sizeof buf) {
        nf_rot13(argv[2], buf);
        printf("%s\n", buf);
    } else {
        return 2;
    }
    return 0;
}
