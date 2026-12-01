"""
Levels of the cycle chart: k = (p - 1) / ord_p(2), the "index" of 2 mod p.

The cycle length of 2^x mod p always divides p - 1, so every prime sits on a
whole-number level k = 1, 2, 3, ...  This script measures what share of primes
lands on each level, in several ranges of p, and compares it with the
prediction from the extension of Artin's conjecture (conditional on GRH):

    share(level = k) = sum over n of  mu(n) / [Q(zeta_m, 2^(1/m)) : Q],   m = k*n

where the field degree is m * phi(m), halved when 8 divides m (because
sqrt(2) already lies in Q(zeta_8)).  It also checks two exact rules:
    level is even        <=>  p = 1 or 7 (mod 8)   (2 is a square mod p)
    level divisible by 3  =>  p = 1 (mod 3)

Requires: numpy.   Run:  python cycle_levels.py [LIMIT]   (default 10,000,000; takes ~1 minute)
"""

import sys

import numpy as np

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
MAX_LEVEL = 12

# Smallest-prime-factor sieve (0 means n is prime)
spf = np.zeros(LIMIT + 1, dtype=np.int32)
for i in range(2, int(LIMIT ** 0.5) + 1):
    if spf[i] == 0:
        block = spf[i * i :: i]
        block[block == 0] = i
spf = spf.tolist()


def prime_factors(n):
    out = []
    while n > 1:
        q = spf[n] or n
        out.append(q)
        while n % q == 0:
            n //= q
    return out


def order2(p):
    """Multiplicative order of 2 mod p: start at p - 1 and divide out prime factors while 2^(t/q) = 1."""
    t = p - 1
    for q in prime_factors(p - 1):
        while t % q == 0 and pow(2, t // q, p) == 1:
            t //= q
    return t


def phi(n):
    r = n
    for q in prime_factors(n):
        r -= r // q
    return r


def mobius(n):
    fs = prime_factors(n)
    prod = 1
    for q in fs:
        prod *= q
    return 0 if prod != n else (-1) ** len(fs)


def predicted(k, terms=200_000):
    s = 0.0
    for n in range(1, terms):
        u = mobius(n)
        if u:
            m = k * n
            s += u / (m * phi(m) / (2 if m % 8 == 0 else 1))
    return s


def main():
    P = np.array([p for p in range(3, LIMIT + 1) if spf[p] == 0])
    levels = np.array([(p - 1) // order2(int(p)) for p in P])

    edges = [3] + [10 ** e for e in range(4, 20) if 10 ** e < LIMIT] + [LIMIT + 1]
    ranges = list(zip(edges[:-1], edges[1:]))
    sel = [(P >= a) & (P < b) for a, b in ranges]

    print(f"share of primes on each level k, by range of p  (all odd primes below {LIMIT:,})")
    print("k  " + "".join(f"{f'{a:,}-{b - 1:,}':>22}" for a, b in ranges) + f"{'all':>10}{'predicted':>11}")
    for k in range(1, MAX_LEVEL + 1):
        row = "".join(f"{(levels[s] == k).mean():22.4f}" for s in sel)
        print(f"{k:<3}{row}{(levels == k).mean():10.4f}{predicted(k):11.4f}")
    print("primes per range:", [int(s.sum()) for s in sel])

    even = levels % 2 == 0
    print("\neven level, count by p mod 8:", {r: int((even & (P % 8 == r)).sum()) for r in (1, 3, 5, 7)})
    print("odd level,  count by p mod 8:", {r: int((~even & (P % 8 == r)).sum()) for r in (1, 3, 5, 7)})
    by3 = levels % 3 == 0
    print("level divisible by 3, count by p mod 3:", {r: int((by3 & (P % 3 == r)).sum()) for r in (1, 2)})


if __name__ == "__main__":
    main()
