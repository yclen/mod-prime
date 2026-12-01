# Mod Prime: a field guide to the patterns

*November 30, 2026. A qualitative companion to the [README](README.md), which has the exact numbers and methods.*

Every Mod Prime plot does one thing: take f(x) and keep only its remainder after dividing by a prime p. The surprises come from what that one act keeps and what it throws away.

- Lines survive it unchanged.
- Polynomials keep a mirror and a few hidden smooth curves.
- Exponentials turn into loops. How long the loop is depends on the prime in a way that looks random, yet it follows exact rules and fixed statistics.

This report goes through what we observed, roughly in the order we saw it, and for each pattern says where it comes from. The aim is intuition, not proof. Every plot can be reproduced on the [live page](https://yclen.github.io/mod-prime/).

## How to read a plot

A Mod Prime plot is a number line wrapped around a clock with p hours. As f(x) grows, the hand goes round and round. The plot records only where the hand ends up, from 0 to p − 1, never how many laps it made.

Two consequences run through everything below.

- **Size is forgotten, arithmetic is kept.** 2^20 and 2^20 + p land on the same hour. The remainder of a sum is the sum of the remainders, and the same holds for products. So any pattern you see is a fact about adding and multiplying, not about how big the numbers are.
- **A prime clock has no shortcuts.** On a clock with a prime number of hours, multiplying by any nonzero number can always be undone. Multiplying by 2 therefore shuffles the p − 1 nonzero hours without ever merging two of them. That shuffle is where all the exponential patterns come from.

The plotted window runs from x = 0 to x = p. For a polynomial that is exactly one full turn, because x and x + p always give the same remainder.

## f(x) = x: the baseline where nothing happens

x mod p is just x until x reaches p, so the plot is a straight diagonal that drops back to 0 at the right edge. A line like 5x + 3 looks almost as plain: the diagonal is cut into about 5 parallel slanted stripes, like a barber pole.

The lesson is that wrapping alone creates nothing interesting. A line climbs at a constant rate, so it laps the clock at a constant rhythm. Anything richer than stripes has to come from multiplying x by itself.

## x²: hidden order, the same for every prime

x² mod p looks scattered, but three things are true of it for every prime p.

1. **A mirror down the middle.** (p − x)² equals x² plus multiples of p, so x and p − x always land at the same height. The plot is symmetric about x = p/2.
2. **Only about half the heights are ever used.** Because of the mirror, the nonzero x values pair up and reach only (p − 1)/2 different heights, the squares mod p. Mod 13 only 7 of the 13 heights are hit, counting 0. The other rows of the plot stay empty for every x.
3. **Smooth curves hiding in the scatter.** Near x = p/2 the points trace a small upward parabola, a "smile". With x = (p + 1)/2 + t, the square works out to t² + t plus a constant once the multiples of p drop out: a smooth curve sitting inside the noise. Near p/3 and p/4 the points split into 3 or 4 interleaved parabolas. It is a moiré effect, two regular rhythms (the squares and the wrap) beating against each other.

![Four panels: x mod 101 is a diagonal, 5x + 3 mod 101 is parallel stripes, x² mod 101 is mirrored about p/2, x² mod 1009 shows a smile at p/2 and curves at p/4](docs/report/fig_polynomials.png)

What x² does not have is a favorite prime. Every p shows the same three features. As p grows, the scatter fills in evenly, which Weil's bound on exponential sums guarantees. A big x² plot is uniform noise with a mirror and a few curves built in.

x³ adds one twist that depends on the prime. When p leaves remainder 2 on division by 3, every height gets hit; when it leaves remainder 1, only about a third do.

## 2^x: a few primes repeat, most look chaotic

This is the observation we would not have predicted. Slide through the primes with f(x) = 2^x and most plots look like random scatter. Then every so often a plot snaps into one short, clean motif repeated across the whole window.

| p | cycle length | what the plot looks like |
| --- | --- | --- |
| 101 | 100 | scatter; nothing repeats inside the window |
| 97 | 48 | two identical copies; inside each, the second half is the first half upside down |
| 127 | 7 | a 7-step zigzag repeated 18 times |
| 257 | 16 | a 16-step motif repeated 16 times |
| 683 | 22 | a 22-step motif repeated 31 times |
| 8191 | 13 | a 13-step motif repeated 630 times |

![2^x mod 101 looks chaotic; mod 97 repeats twice with each half flipped; mod 127 is a 7-step zigzag; mod 683 is a 22-step motif repeated 31 times](docs/report/fig_exponentials.png)

The size of the prime gives no warning. 127 is orderly but 131 is pure scatter (cycle 130). 683 is orderly while its neighbours 677 (cycle 676) and 691 (cycle 230) are not. The next section explains what decides it.

## Where the repeats come from

Think of 2^x mod p as a walk around the clock: each step doubles the current hour and wraps. Two simple facts force it into a loop.

1. **The walk must come back to 1.** There are only p − 1 nonzero hours, so sooner or later the walk revisits one. Every step can be undone (halving works on a prime clock), so the first revisit is a return to the start, 1, and from then on the walk retraces itself. The number of steps in the loop is the **cycle length**, which mathematicians call the order of 2 mod p.
2. **The cycle length always divides p − 1.** Multiply every hour on the loop through 1 by some other number a, and you get a second loop of the same length, through a. Loops like this tile all p − 1 nonzero hours without overlapping, so their common length must divide p − 1. (This is Fermat's little theorem, seen as a picture.)

So which primes get a short loop? A loop of length n means 2^n lands back on 1, which means p divides 2^n − 1. That is the whole secret: **the orderly primes are the prime factors of 2^n − 1 for small n.**

- 127 = 2^7 − 1 and 8191 = 2^13 − 1 (Mersenne primes) have cycles 7 and 13.
- 257 = 2^8 + 1 divides 2^16 − 1, giving cycle 16.
- 2^11 + 1 = 3 × 683, and so 683 divides 2^22 − 1, giving cycle 22.

Each small n contributes only a handful of primes, which is why the orderly ones are sprinkled thinly and look unpredictable, until you think to factor 2^n − 1. Every cycle length really does occur: Zsigmondy's theorem says each n except 1 and 6 is the exact cycle length of at least one prime.

Two details are visible inside every copy of the motif.

- Each copy starts with the honest powers 1, 2, 4, 8, … until they pass p, a small exponential ramp.
- When the cycle length is even, the walk reaches p − 1 (that is, −1) exactly halfway round. The second half of each copy is then the first half flipped: height y becomes p − y. At p = 97 you can see it in each 48-step copy, which turns upside down after 24 steps.

## The landscape: one dot per prime

To see every prime at once, the page's cycle chart gives each prime one number: k = (p − 1) ÷ cycle length, the number of separate loops the walk splits the clock into. The cycle always divides p − 1, so k is always a whole number, and the dots stack into horizontal levels like a staircase.

- **Level 1, the floor.** One loop visits every nonzero hour before returning: 2 is a *primitive root*. These are the "chaotic" plots, one long scrambled walk.
- **Level 2.** The walk covers half the hours, and the other half form a second loop it never visits.
- **High levels.** Short loops, the orderly primes: 127 sits at level 18, 683 at 31, 8191 at 630.

![Cycle levels of 2^x for every prime up to 10,000 on a log scale: dense rows at levels 1 and 2, thinner rows above, and isolated high dots such as 8191 at 630](docs/report/fig_landscape.png)

This changes what "orderly" means. It is not a yes-or-no property of a prime but a number, the level, and most primes sit on low levels.

## Patterns in the levels

Which level a given prime lands on looks random, but the levels as a whole follow fixed statistics and exact rules.

![Bar chart of the share of primes on levels 1 to 12, with predicted shares as ticks that match the bars](docs/report/fig_level_shares.png)

*Source: [`research/cycle_levels.py`](research/cycle_levels.py), all 664,578 odd primes below 10,000,000.*

**The shares never drift.** The share on each level comes out the same among primes below 10⁴, from 10⁴ to 10⁵, from 10⁵ to 10⁶, and from 10⁶ to 10⁷. The landscape is statistically the same at every scale. Level 1's share is Artin's constant, 0.3739… Artin guessed in 1927 that 2 is a primitive root for a fixed share of primes. Hooley proved it in 1967, assuming the Generalized Riemann Hypothesis. Without that assumption, nobody has even proved that level 1 holds infinitely many primes.

**Even or odd is decided by p mod 8.** Every prime that leaves remainder 1 or 7 on division by 8 sits on an even level. Every prime that leaves 3 or 5 sits on an odd level. There were no exceptions among the 664,578 primes checked. The reason: on an even level the walk only ever visits perfect squares, so 2 itself must be a square mod p. The classical rule for when 2 is a square is exactly p ≡ 1 or 7 (mod 8).

**Why level 6 beats level 5.** To land on a multiple of k, a prime needs two coincidences: k must divide p − 1, and 2 must be a perfect k-th power mod p. The first holds for about 1 in φ(k) primes, and the second for about 1 in k of those. So roughly 1 in k·φ(k) primes land on a multiple of k.

- p − 1 is always even, so 6 divides it whenever 3 does: half of all primes.
- 5 divides p − 1 for only a quarter of primes.
- That gives about 1 in 12 for multiples of 6, against 1 in 20 for multiples of 5.

Subtracting the higher multiples turns these rough odds into the exact predictions drawn as ticks, which match the counts to about three decimal places.

## Noise or pattern? What the Fourier view adds

To turn "looks orderly" into a number, we took each plot's Fourier transform and measured its **spread**: roughly the share of frequencies that carry the plot's energy. A repeating motif piles its energy into a few spikes, so its spread is near 0. Truly random numbers spread energy everywhere, at about 0.65.

- **For 2^x, the spread rediscovers the levels.** It tracks the cycle length with correlation 0.94 and picks out the orderly primes without being told the rule.
- **Even "chaotic" 2^x is not noise.** On level 1 the spread sits at about 0.31, half of random. The flip rule (the second half of the loop is p − y) cancels every even frequency exactly, so half the spectrum is always empty.
- **x² sits at about 0.50 for every prime.** That is more ordered than noise, because of the mirror and the hidden curves. But no prime stands out, which matches what the eye sees.

![Five sequences and their power spectra: 2^x mod 683 and mod 97 show a few spikes, 2^x mod 101 and x² mod 1009 spread wider, random noise spreads everywhere](research/fourier_examples.png)

So the chaos in these plots is always structured chaos. Nothing here is as random as actual random numbers.

## The intuition in brief

- **Mod p forgets size and keeps arithmetic.** Every pattern is a fact about adding and multiplying on a clock with p hours.
- **Polynomials are tied to themselves.** x and p − x are linked, so the plot has a mirror, uses a fixed fraction of the heights, and shows moiré curves at simple fractions of p. All of it is the same for every prime.
- **Exponentials are loops.** The loop length divides p − 1, and the level k = (p − 1) ÷ length says how orderly the plot looks.
- **Orderly primes are factors of 2^n − 1 for small n.** They are rare, but every cycle length (except 1 and 6) occurs for some prime.
- **Which level a prime lands on looks random but is not lawless.** p mod 8 fixes even or odd, k must divide p − 1, and the share on each level is fixed: 37.4% on level 1, then falling unevenly.

### Open questions

- Is 2 a primitive root (level 1) for infinitely many primes? Everyone believes it, and it is still unproven.
- Are there infinitely many Mersenne primes, the most extreme orderly primes? Also unknown.
- Does the Fourier spread of x³ split primes by p mod 3, the way its value count does?
- What do towers like x^x and 2^(2^x) look like across the landscape?
