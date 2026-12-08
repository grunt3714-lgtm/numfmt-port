/* numfmt: a small C library of integer and string helpers. This header is the list of what a port must do. */
#ifndef NUMFMT_H
#define NUMFMT_H

long nf_gcd(long a, long b);
int nf_idiv(long a, long b, long *q, long *r);
int nf_popcount(unsigned long x);
void nf_to_base(long n, int base, char *out);
long nf_parse_int(const char *s, int *end);
unsigned nf_crc8(const char *s);
long nf_collatz(long n);
void nf_rot13(const char *s, char *out);

#endif
