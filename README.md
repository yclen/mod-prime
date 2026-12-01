# Mod Prime

**Try it: [yclen.github.io/mod-prime](https://yclen.github.io/mod-prime/)**

Mod Prime is a small interactive page for one operation: take a function f(x), reduce it mod a prime p, and see what happens as you change p.

```
y = f(x) mod p        for x = 0, 1, 2, ..., p
```

You type the function (`x^2`, `2^x`, `x^x`, `3x^3 + 1`, `e^x`, ...), and a slider steps through the first 10,000 primes. The page reports how many distinct values appear, where the mod first starts to matter, and whether the picture repeats.

![Six example plots: 2^x mod 101 looks random, 2^x mod 127, 257 and 683 repeat with short cycles, x^2 mod 101 and x^2 mod 1009 are mirror-symmetric](docs/patterns.png)

The plots range from orderly to noisy, and which one you get depends on p in a way that is not obvious at first. This README explains the math behind what you see (sections 1 to 8). Section 9 covers ongoing work on measuring how patterned a plot is with Fourier transforms.

**New here? Start with [REPORT.md](REPORT.md),** a plain-language field guide to the patterns: what you see, why it is surprising, and where it comes from.

---

## 1. The operation

`a mod p` is the remainder after dividing a by p. It always lands in `0, 1, ..., p - 1`, like the hour on a clock with p hours.

Remainders can be combined at any point: `(a + b) mod p` and `(a * b) mod p` only depend on `a mod p` and `b mod p`. This is why the page can compute `2^1000000 mod p` exactly without ever building the huge number. It reduces after every multiplication (square-and-multiply).

## 2. Why a prime modulus

Mod a prime p:

- Every non-zero number has a multiplicative inverse, so multiplication by a non-zero number can always be undone.
- A product is never 0 unless one factor is 0.
- For any a not divisible by p, **Fermat's little theorem** says `a^(p-1) ≡ 1 (mod p)`.

With a composite modulus these fail. For example, `2^x mod 16` reaches 0 at x = 4 and stays there forever, and no base mod 15 cycles longer than 4 steps.

## 3. Two ways to look at the plots

**Fixed window, growing p.** If you look at a fixed range of x and let p grow, the plot eventually becomes plain f(x). Once p is larger than every value f takes in the window, the mod does nothing. For `x^2` on 0 to 100, this happens once p > 10,000. The "Plain f(x) until" stat on the page shows how far the clean part reaches. For `x^2` that is about √p, and for `2^x` only about log₂ p.

**Full window (x from 0 to p).** This is what Mod Prime shows. Here nothing settles down. As p grows, most plots look more and more like evenly spread noise, but the specific function leaves fingerprints, described below.

## 4. Exponentials: `a^x mod p`

Keep multiplying by a mod p and you eventually return to 1. The number of steps that takes is the **multiplicative order** of a mod p, written ord_p(a). After that, the sequence repeats:

```
a^x mod p  has period ord_p(a)
```

By Fermat's little theorem, ord_p(a) always divides p − 1. This single number controls what you see:

| ord_p(2) | What the plot looks like | Examples |
|---|---|---|
| p − 1 | One copy of the cycle: every value 1 to p − 1 exactly once, in scrambled order. 2 is a **primitive root**. | 101, 107, 131, 139, 149 |
| (p − 1)/k for small k | k copies of the same shape | 97 (2 copies), 109 (3), 113 (4), 251 (5) |
| very small | A short pattern repeated many times | 127 (cycle 7), 257 (16), 683 (22), 8191 (13) |

### Which primes give short cycles

`ord_p(2) = n` means `2^n ≡ 1 (mod p)`, so p divides `2^n − 1`. A short cycle therefore means **p is a prime factor of 2^n − 1 or 2^n + 1 for small n** (a factor of `2^n + 1` has order dividing 2n):

| n | 2^n − 1 | 2^n + 1 |
|---|---|---|
| 7 | **127** (Mersenne prime) | 3 · **43** |
| 8 | 3 · 5 · 17 | **257** (Fermat prime) |
| 9 | 7 · **73** | 3³ · 19 |
| 11 | 23 · **89** | 3 · **683** |
| 13 | **8191** (Mersenne prime) | 3 · 2731 |
| 15 | 7 · 31 · **151** | 3² · 11 · **331** |
| 21 | 7² · 127 · **337** | 3² · 43 · 5419 |

Mersenne primes (2^k − 1) and Fermat primes (2^k + 1) are the cleanest cases. The same rule works for any base. For example, 1093 divides 3^7 − 1, so `3^x mod 1093` repeats every 7 steps.

For `a^x` with a whole-number base, the "Repeats every" stat on the page shows the exact cycle length ord_p(a), even when the cycle is too long to repeat inside the window. For other exact formulas it shows the shortest period that fits at least twice in the window.

### The cycle chart: every prime at once

Below the main plot, the page draws one dot per prime for the current `a^x`. Each dot sits at height **(p − 1) ÷ ord_p(a)** on a log scale. It plots against p, not x, because the cycle length is one number for the whole plot at a given prime.

Why (p − 1) ÷ cycle instead of 1 ÷ cycle: the cycle always divides p − 1, so this ratio is a whole number. It counts how many times the cycle fits into one lap of p − 1 steps.

- Height 1 means a has the longest possible cycle (a is a primitive root). For a = 2 that is about 37% of primes, the floor of the chart.
- Heights 2, 3, 4, … form horizontal bands.
- The pattern primes stick up as tall dots: 127 at 18, 683 at 31, 8191 at 630.

Plain 1 ÷ cycle would mostly shrink toward 0 as p grows, because typical cycles grow with p. The ratio removes that trend.

Hovering a dot shows its cycle length, and clicking it jumps the slider to that prime. Cycle lengths are computed exactly, by factoring p − 1 and dividing out each prime factor q while `a^((p−1)/q) ≡ 1`. Every prime up to 105,000 is covered, in well under a second. The chart only appears for `a^x`. A polynomial f always has f(x + p) ≡ f(x), so its cycle is p for every prime and there is nothing to compare.

### The levels in the cycle chart

The rows of dots in the cycle chart are the whole numbers k = (p − 1) ÷ ord_p(2) = 1, 2, 3, …. Number theory calls k the **index** of 2 mod p. On the log scale the rows crowd together as they rise: 1 through 4 are clearly separate, and above about 10 they blur into a cloud.

**Each level holds a fixed share of the primes, all the way out.** Measured over every odd prime below 10 million (about 665,000 primes) with [`research/cycle_levels.py`](research/cycle_levels.py):

| level k | p < 10⁴ | 10⁴ – 10⁵ | 10⁵ – 10⁶ | 10⁶ – 10⁷ | predicted |
|---|---|---|---|---|---|
| 1 | 38.3% | 37.5% | 37.4% | 37.4% | 37.40% |
| 2 | 28.3% | 28.4% | 28.1% | 28.1% | 28.05% |
| 3 | 7.2% | 6.6% | 6.7% | 6.6% | 6.65% |
| 4 | 5.1% | 4.8% | 4.6% | 4.7% | 4.67% |
| 5 | 2.0% | 1.7% | 1.9% | 1.9% | 1.89% |
| 6 | 5.1% | 5.0% | 5.0% | 5.0% | 4.99% |
| 7 | 1.0% | 0.9% | 0.9% | 0.9% | 0.89% |
| 8 | 3.3% | 3.7% | 3.5% | 3.5% | 3.51% |

Only the first range wobbles, because it has just 1,228 primes. Level 1 is Artin's constant from section 4 (2 is a primitive root).

The "predicted" column comes from extending Hooley's argument for Artin's conjecture from index 1 to every index. Like Hooley's result, it is conditional on the Generalized Riemann Hypothesis:

share(level = k) = Σₙ μ(n) / [ℚ(ζₘ, 2^(1/m)) : ℚ], with m = k·n.

Here μ is the Möbius function. The field degree is m·φ(m), halved when 8 divides m, because √2 already lies in ℚ(ζ₈). For every level from 1 to 12, the prediction matches the measurement to about three decimal places.

**Why the levels are uneven.** For the level to be a multiple of k, two things must happen:
- p ≡ 1 (mod k), which holds for about 1 in φ(k) primes
- 2 is a k-th power mod p, which holds for about 1 in k of those primes

So the chance is roughly 1/(k·φ(k)). That explains why level 6 (5.0%) beats level 5 (1.9%): φ(6) = 2 but φ(5) = 4. It is also why level 8 (3.5%) beats level 7 (0.9%).

**Two exact rules.** All 665,000 primes obey both:
- **The level is even exactly when p ≡ 1 or 7 (mod 8).** This is the classical fact that 2 is a square mod p exactly for those primes. So primes split 50/50 between even and odd levels, decided by p mod 8 alone.
- **A level divisible by 3 occurs only when p ≡ 1 (mod 3).** The cycle length always divides p − 1, so if 3 divides the level, it divides p − 1.

None of this is new: densities of the index are classical number theory. The chart makes the whole distribution visible at once.

### Details inside each copy

- Each copy begins with the literal powers 1, 2, 4, 8, ... until they pass p.
- When the cycle length is even, `2^(ord/2) ≡ −1`, so the second half of each copy is the first half flipped: y becomes p − y.
- `2^(ord−1)` is the inverse of 2, which is `(p + 1)/2`. It shows up as a horizontal row of points near the middle of the plot.

### Why it looks chaotic as p grows

Short cycles get rare. Among primes below 3,000, only about 50 have ord_p(2) ≤ p/8. For a typical prime the order is p − 1 or a large fraction of it, so you see one or two scrambled copies.

How often is 2 a primitive root? **Artin's conjecture** (1927) predicts it is about 37.4% of primes, with the fraction given by Artin's constant 0.3739558... Hooley proved this in 1967, assuming the Generalized Riemann Hypothesis. An unconditional proof is still open.

The scrambling is also the basis of Diffie-Hellman key exchange. Computing `g^x mod p` is fast, but recovering x from the result (the **discrete logarithm**) has no known fast algorithm for large p.

## 5. Polynomials: `x^2`, `x^3`, ...

Polynomials behave differently. A polynomial mod p always has period p in x, which is the width of the whole window, so there is no repeating pattern to find. They have fingerprints of their own:

**Mirror symmetry.** `x^2` and `(p − x)^2` are equal mod p, so the plot of `x^2 mod p` is symmetric about x = p/2. The same holds for any even power.

**Only some values appear.** `x^k mod p` takes exactly `1 + (p − 1)/gcd(k, p − 1)` distinct values (counting 0):

- `x^2` takes (p + 1)/2 values: the **quadratic residues** plus 0. Mod 13 that is 7 of 13 values.
- `x^3` hits every value when p ≡ 2 (mod 3), but only about a third of them when p ≡ 1 (mod 3).

**Structure at simple fractions of p.** Near x = p/2, write x = (p + 1)/2 + t. Squaring gives `(p + 1)²/4 + (p + 1)·t + t²`, and mod p the middle term collapses to just t. So the points trace a small, smooth parabola, `t² + t + constant`: the "smile" in the middle of every `x^2` plot. Near x = p·a/b the points split into roughly b interleaved parabolas, so fractions with small denominators (p/2, p/3, p/4, ...) show the clearest curves. This happens for every p. It gets visually thinner as p grows, but it never goes away.

**Even spreading.** Over a full window, polynomial values mod p spread out evenly as p grows. This follows from Weil's bound on exponential sums. So the "noise" in large-p polynomial plots is uniform in a precise sense, but it still keeps the symmetries above.

## 6. Real-number x

`a mod p` makes sense for any real number (`13.7 mod 13 = 0.7`, `−0.5 mod 13 = 12.5`), and the page can draw a smooth curve between the integer points. `x mod p` becomes a sawtooth.

Most of the structure above does not survive, though. Cycles, inverses and Fermat's little theorem are statements about integers. For example, `2^0.5 mod 13 ≈ 1.414` but `2^12.5 mod 13 ≈ 7.619`, even though `2^x mod 13` repeats every 12 steps on the integers.

For exponentials the smooth curve wraps faster and faster, so the page stops drawing it once it wraps faster than the screen can resolve.

## 7. How the page computes

- **Exact mode.** Used for formulas built only from whole numbers, `x`, `+ − * ^` and parentheses. Every step is reduced mod p, and exponents are applied by square-and-multiply. If an exponent itself is astronomically large, as in `2^(2^x)`, it is reduced mod p − 1 using Fermat's little theorem. Results are exact for any x.
- **Floating-point mode.** Used for anything with `/`, decimals, `e`, `pi` or functions like `sin`. JavaScript numbers hold about 16 significant digits, so once |f(x)| passes 2^53 the remainder is rounding noise. Those points are drawn in gray.

## 8. Open directions

Most of the ingredients here are classical number theory: multiplicative order, primitive roots, Artin's conjecture, quadratic residues, equidistribution. Interactive "landscape" views of them across thousands of primes are less common. Some questions to explore with the page:

- How is `ord_p(2) / (p − 1)` distributed across primes? Which values of k = (p − 1)/ord_p(2) are common?
- For which primes do `2^x` and `3^x` *both* have short cycles? (683 is one: cycle 22 for 2 and 31 for 3.)
- What do composite exponents and towers like `x^x` or `2^(2^x)` look like? The self-power map `x^x mod p` has its own literature.
- Which fractions a/b of p produce the most visible moiré curves for `x^3`, `x^4`, and general polynomials?

## 9. Fourier analysis: measuring "patternicity" (in progress)

Some plots look orderly and others look like noise. The goal of this section is to turn that impression into a number, so that orderly primes can be found automatically.

Script: [`research/fourier_spread.py`](research/fourier_spread.py). Requires numpy and matplotlib.

### Method

1. For a prime p, take `y_x = f(x) mod p` for x = 0 to p − 2. That is p − 1 points, chosen because every cycle length of `a^x` divides p − 1, so cycles fit the window exactly and the spectrum has no leakage.
2. Subtract the mean and compute the power spectrum with an FFT. Plot it against **frequency** (cycles per step). A pattern that repeats every T steps gives a comb of evenly spaced spikes at 1/T, 2/T, 3/T, …, and the period is 1 / (first spike).
3. Summarize the spectrum with one number, the **spread**: `exp(spectral entropy) / number of frequency bins`. This is roughly the share of frequencies that carry the power.
   - A perfect repeat puts all the power in a few spikes: spread near 0.
   - White noise spreads it everywhere: spread about 0.65. It is not 1, because noise spectra are bumpy.

![Five sequences and their power spectra](research/fourier_examples.png)

| Sequence | Spread |
|---|---|
| 2^x mod 683 (cycle 22) | 0.004 |
| 2^x mod 97 (cycle 48, two copies) | 0.111 |
| 2^x mod 101 (2 is a primitive root, looks chaotic) | 0.325 |
| x^2 mod 1009 | 0.500 |
| random integers 0 to 1008 | 0.661 |

### Findings so far (all primes 11 to 4,000)

![Spread vs p for 2^x, its cycle length, and x^2 vs random noise](research/fourier_landscape.png)

1. **For 2^x, spread tracks the cycle length.** log(spread) and log(ord_p(2) / (p − 1)) have correlation 0.94. The pattern primes from section 4 (683, 1103, 2089, 2731, …) fall to the bottom without being told the rule. The lowest spreads are 2731 (cycle 26), 2113 (44), 2089 (29) and 683 (22).
2. **"Chaotic" 2^x is not noise.** When 2 is a primitive root, the spread sits at a floor of about 0.31, half of white noise. Cause: when the cycle length L is even, `y(x + L/2) = p − y(x)`. That forces the power at every even frequency index to be exactly zero (measured: below 10^−30), so only half the spectrum is used.
3. **The spread falls into bands set by the cycle length L.** Mean spread is 0.310 when L = p − 1 (212 primes). When L = (p − 1)/2, it is 0.308 if L is odd (104 primes) but 0.128 if L is even (55 primes), because the mirror rule removes another half. Smaller L gives proportionally smaller spread: 0.081 at L = (p − 1)/3 and 0.061 at L = (p − 1)/4.
4. **x^2 has hidden structure but no special primes.** Its spread stays in a band around 0.50 for every p (range 0.31 to 0.63, the low values only at small p), clearly below noise at 0.65. Nothing individual stands out, which matches section 5: the symmetry and the curves at p/2, p/4 are present for every prime.

Rough summary: the spread is about 0.65 × (the fraction of frequencies the structure allows). For exponentials that fraction is set by the cycle length and the mirror rule.

### Simpler alternatives

- For exponentials, the exact "Repeats every" stat and the cycle chart (section 4) give the cycle length directly. Fourier adds value for partial patterns, like 97's two copies, and for hidden structure with no exact repeat, like x^2 and the mirror rule.
- Autocorrelation, comparing a sequence with a shifted copy of itself, would show the same information as peaks at lags instead of frequencies.

### Next steps

- Add to the web page:
  - a **spectrum panel**: power vs frequency for the current p, with the period shown when hovering a spike
  - a **spread landscape**: Fourier spread vs prime for *any* function, including polynomials, using the same click-to-jump design as the cycle chart. (Done for `a^x`: the cycle chart in section 4 plots (p − 1) ÷ cycle length.)
- Run the scan for 3^x, x^3, x^x and 2^(2^x). Check whether x^3 separates primes by p mod 3.
- Try the number-theory version of the Fourier transform, the exponential sum `Σ e^(2πi·k·f(x)/p)`. That is the transform Weil's bound is about, and it may be a more natural fit than an FFT of the remainders.

## Repository layout

| Path | What it is |
|---|---|
| `index.html` | The whole web app: HTML, CSS and JavaScript in one file. Edit it directly. |
| `README.md` | This write-up |
| `REPORT.md` | Qualitative field guide to the patterns, for intuition |
| `docs/report/` | Figures used in `REPORT.md` |
| `docs/patterns.png` | Figure at the top of this README |
| `research/fourier_spread.py` | Fourier prototype from section 9. Regenerates the two figures in `research/` |
| `research/cycle_levels.py` | Level shares of the cycle chart (section 4) vs the GRH prediction, and the mod 8 / mod 3 rules |
| `.nojekyll` | Tells GitHub Pages to serve the files as-is |

The site is deployed by GitHub Pages from the `main` branch root. Pushing to `main` updates [yclen.github.io/mod-prime](https://yclen.github.io/mod-prime/) within a minute or two.

## Run it locally

The site has no build step and no dependencies beyond Google Fonts. Open `index.html` in a browser, or serve the folder:

```
python -m http.server
```
