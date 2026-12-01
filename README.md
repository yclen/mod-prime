# Mod Prime

**Try it: [yclen.github.io/mod-prime](https://yclen.github.io/mod-prime/)**

Mod Prime is a small interactive page for one operation: take a function f(x), reduce it mod a prime p, and see what happens as you change p.

```
y = f(x) mod p        for x = 0, 1, 2, ..., p
```

You type the function (`x^2`, `2^x`, `x^x`, `3x^3 + 1`, `e^x`, ...), and a slider steps through the first 10,000 primes. The page reports how many distinct values appear, where the mod first starts to matter, and whether the picture repeats.

![Six example plots: 2^x mod 101 looks random, 2^x mod 127, 257 and 683 repeat with short cycles, x^2 mod 101 and x^2 mod 1009 are mirror-symmetric](docs/patterns.png)

The plots range from orderly to noisy, and which one you get depends on p in a way that is not obvious at first. This README explains the math behind what you see.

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

The "Repeats every" stat on the page detects this automatically: it shows the shortest period that fits at least twice in the window.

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

## Run it locally

The site is a single file, `index.html`, with no build step and no dependencies beyond Google Fonts. Open it in a browser, or serve the folder:

```
python -m http.server
```
