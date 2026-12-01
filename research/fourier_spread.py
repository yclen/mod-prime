"""
Fourier "spread" of f(x) mod p across primes.

For each prime p, take the sequence y_x = f(x) mod p for x = 0 .. p-2
(p - 1 points, so any cycle length of a^x divides the window exactly),
remove the mean, and compute its power spectrum with an FFT.

The "spread" score is exp(spectral entropy) / number of frequency bins:
roughly the share of frequencies that carry the power.
  - a perfectly repeating pattern  -> close to 0 (power in a few spikes)
  - white noise                    -> about 0.65

Outputs (written next to this script, or to the folder given as argv[1]):
  fourier_examples.png   five sequences and their power spectra
  fourier_landscape.png  spread vs p for 2^x, x^2 and random noise
and prints summary statistics.

Requires: numpy, matplotlib.   Run:  python fourier_spread.py
"""

import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
LIMIT = 4000  # scan every prime up to this
BLUE = "#2353d1"


def primes(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return np.nonzero(s)[0]


def seq(kind, p):
    """f(x) mod p for x = 0 .. p-2."""
    xs = range(p - 1)
    if kind == "2^x":
        return np.array([pow(2, x, p) for x in xs], float)
    if kind == "3^x":
        return np.array([pow(3, x, p) for x in xs], float)
    if kind == "x^2":
        return np.array([x * x % p for x in xs], float)
    if kind == "x^3":
        return np.array([pow(x, 3, p) for x in xs], float)
    if kind == "random":
        return np.random.default_rng(p).integers(0, p, p - 1).astype(float)
    raise ValueError(kind)


def power(y):
    """Power spectrum without the zero-frequency bin."""
    return (np.abs(np.fft.rfft(y - y.mean())) ** 2)[1:]


def spread(y):
    P = power(y)
    q = P / P.sum()
    q = q[q > 0]
    return np.exp(-(q * np.log(q)).sum()) / len(P)


def order(a, p):
    """Multiplicative order of a mod p: steps until a^x returns to 1."""
    k, v = 1, a % p
    while v != 1:
        v = v * a % p
        k += 1
    return k


def examples():
    cases = [("2^x", 101), ("2^x", 683), ("2^x", 97), ("x^2", 1009), ("random", 1009)]
    fig, axes = plt.subplots(2, len(cases), figsize=(4.2 * len(cases), 6.5))
    for j, (kind, p) in enumerate(cases):
        y = seq(kind, p)
        n = len(y)
        axes[0, j].scatter(range(n), y, s=2 if n > 300 else 5, color=BLUE)
        name = f"{kind} mod {p}" if kind != "random" else f"random noise, 0..{p - 1}"
        axes[0, j].set_title(name, family="monospace", fontsize=10)
        axes[0, j].set_xlabel("x")
        P = power(y)
        f = np.arange(1, len(P) + 1) / n
        axes[1, j].plot(f, P / P.max(), color=BLUE, lw=0.8)
        axes[1, j].set_xlabel("frequency (cycles per step)")
        axes[1, j].set_title(f"spread = {spread(y):.3f}", fontsize=10)
    axes[0, 0].set_ylabel("f(x) mod p")
    axes[1, 0].set_ylabel("power (normalized)")
    fig.tight_layout()
    fig.savefig(OUT / "fourier_examples.png", dpi=80)


def landscape():
    ps = [int(p) for p in primes(LIMIT) if p > 7]
    res = {k: np.array([spread(seq(k, p)) for p in ps]) for k in ["2^x", "x^2", "random"]}
    ords = np.array([order(2, p) for p in ps])
    ratio = ords / (np.array(ps) - 1)

    fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)
    axes[0].scatter(ps, res["2^x"], s=6, color=BLUE)
    axes[0].set_ylabel("spread of 2^x mod p")
    for p, s in zip(ps, res["2^x"]):
        if s < 0.02:
            axes[0].annotate(str(p), (p, s), fontsize=7, xytext=(2, 2), textcoords="offset points")
    axes[1].scatter(ps, ratio, s=6, color="#c2410c")
    axes[1].set_ylabel("cycle length of 2 / (p - 1)")
    axes[2].scatter(ps, res["x^2"], s=6, color=BLUE, label="x^2 mod p")
    axes[2].scatter(ps, res["random"], s=6, color="#999999", label="random noise")
    axes[2].set_ylabel("spread")
    axes[2].set_xlabel("prime p")
    axes[2].legend()
    fig.tight_layout()
    fig.savefig(OUT / "fourier_landscape.png", dpi=80)

    r = np.corrcoef(np.log(res["2^x"]), np.log(ratio))[0, 1]
    print(f"correlation of log(spread) with log(cycle/(p-1)) for 2^x: {r:.3f}")
    ks = (np.array(ps) - 1) // ords
    for k in [1, 2, 3, 4, 6, 10]:
        sel = ks == k
        if sel.any():
            print(f"(p-1)/cycle = {k:2d}: {sel.sum():3d} primes, mean spread {res['2^x'][sel].mean():.3f}")
    print(f"x^2 spread: mean {res['x^2'].mean():.3f}, range {res['x^2'].min():.3f}-{res['x^2'].max():.3f}")
    print(f"random spread: mean {res['random'].mean():.3f}")
    low = sorted(zip(res["2^x"], ps, ords))[:10]
    print("lowest-spread primes for 2^x (p, spread, cycle):", [(p, round(s, 4), int(o)) for s, p, o in low])


if __name__ == "__main__":
    examples()
    landscape()
