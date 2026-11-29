# The geometry of arcs on the Sacks spiral

[Polska wersja](README.md)

*I did these experiments as a hobby, with AI assistance for the code and writing. This note has not been peer reviewed.*

I traced a few dense, curved bands by hand on a plot of the prime numbers. When I grouped the points by the directions of the arcs they belonged to, **all 341 points** in one group fell between 120° and 240°. What fixes those two angles? And if you choose an integer in that part of the spiral, are you more likely to get a prime?

[Folds into four and six sectors](#four-and-six) · [Rotating one turn of the spiral](#one-turn) · [Certificates for blocks of 7 and 21](#shifts)

## Euler’s polynomial on the Sacks spiral

On the Sacks spiral, the integer $n$ lies at distance $\sqrt n$ from the origin. Its angle is the fractional part of $\sqrt n$ multiplied by 360°. All perfect squares therefore lie on the ray pointing to the right. The curve in the figure passes through the values of $t^2+t+41$ at successive integers $t$. Every value from $t=0$ to $t=39$ is prime. At $t=40$ the polynomial gives $41^2$. Robert Sacks also described families of arcs approaching other directions, including 60° and 300°. [Sacks’s equations and illustrations](https://www.numberspiral.com/p/quad.html)

![The spiral and a close-up of two consecutive points on Euler’s arc. The first, 1,601, is prime. The next, 1,681, is 41 squared.](grafiki/en/spirala.png)

## What happens to one arc when the disk is folded?

I divide the disk into equal sectors and lay them over the first one, reflecting every other sector. Each point keeps its distance from the origin. Follow Euler’s arc from $t=40$ to $t=255$ in the figure. Wherever the original arc crossed the edge of a sector, the folded arc changes direction. The diamond marks the same prime in all four views.

![Euler’s arc on the full disk and after folding it into two, four, and six sectors. The diamond marks the prime 10,141. Open circles mark clicks from two hand-drawn traces.](grafiki/en/zlozenia.png)

The open circles in the two right-hand panels show where I clicked while tracing a band. I picked one red trace that matched Euler’s arc in each view. Within the range shown, there were six clicks in the quarter-disk and nine in the sixth of a disk. For each click, I measured the distance **along the circle** to the curve at the same radius. The largest distance was under 0.54 plot units in each of these two traces.

## Where do different groups of primes fall?

I label an arc by the angle its points approach far from the origin. An arc labelled 180° can therefore have points on the right of the plot as well. For each odd prime up to one million I checked 12 directions. To assign a direction, I counted the other primes nearby on that arc and compared their frequency with the frequencies on two neighbouring arcs. Above each plot is the exact set of directions assigned to its points. Below it are the angles of the shaded sector, measured counterclockwise from the positive horizontal axis.

In the first group, most points lie in the lower-left quarter of the disk. In the third, all 341 lie between 120° and 240° on every third turn. The 60°, 120°, and 300° directions alone are enough to derive those bounds.

![Three direction filters. The shaded sectors contain 1,362 of 2,164 points, 236 of 677, and 341 of 341, respectively.](grafiki/en/wycinki.png)

<a id="four-and-six" name="four-and-six"></a>

### Why do the four- and six-sector folds give mirror images?

Take the 341 primes in the third group. The prime **711,563** starts at 195.1°. It lands at 15.1° when the disk is folded into four sectors and at 44.9° when it is folded into six. The two positions lie equally far on either side of the 30° ray. Every other point in the figure has a matching pair in the same way.

![The same 341 primes on the full disk and after both folds. The diamond shows the two images of 711,563 on opposite sides of the 30° ray.](grafiki/en/odbicie-4-6.png)

Take any angle $\theta$ between 120° and 240° and let $u$ be its distance from 180°. Folding into two sectors gives the angle $180^\circ-u$. Folding into four gives $u$, and folding into six gives $60^\circ-u$. **The last two angles add up to 60°, and the radius stays the same.** The two images of the entire set are therefore reflections across the line at 30°. The argument works for every point in the original sector, including points representing composite numbers.

**Are primes more common in these parts of the spiral?** I counted every integer from 1 to one million, both inside and outside the intervals picked out by those directions. Each entry gives the number of primes divided by the total number of integers in that group.

| Region | Before sieving | After sieving through 97 |
| --- | ---: | ---: |
| Inside the intervals | 8,636 / 111,222 (**7.76%**) | 8,636 / 13,367 (**64.61%**) |
| Outside the intervals | 69,862 / 888,778 (**7.86%**) | 69,862 / 107,417 (**65.04%**) |

For the last column I start at 2 and cross out each composite with a prime factor at most 97. The proportion of primes is slightly lower inside the intervals in both columns. In the **next million integers** the difference goes the other way. Before sieving, the counts are 7,873 / 111,090 (**7.09%**) inside and 62,562 / 888,910 (**7.04%**) outside. The fold tells us where a point from this group will land. Across these two samples, choosing a number by its sector alone gave no consistent advantage in finding primes.

<details>
<summary>How directions are assigned and where the sector boundaries come from</summary>

A direction has parameters $(m,b)$ and limiting angle $360^\circ s$, where $s=b/(2m)$. I take the smallest positive integer $m$ for which $b=2ms$ is an integer. The arcs in that direction have equations $n=(mk)^2+bk+c$. Changing $c$ selects a different arc. I compute $j=\lfloor\sqrt n+1/2-s\rfloor$, where the brackets mean rounding down. A direction is eligible for $n$ when $j=mk$ for an integer $k\ge 0$. For the 60°, 120°, and 300° directions, all three indices must be multiples of 3. They differ by at most one, so they must all equal the same $3k$. The three conditions together give

$$3k+\tfrac13\ \le\ \sqrt n\ <\ 3k+\tfrac23.$$

Squaring the bounds gives all integers from $9k^2+2k+1$ to $9k^2+4k$, inclusive. Up to one million, these intervals contain 111,222 integers. Applying the local density rule and requiring the exact set of five directions leaves the 341 primes in the figure.

I compare the fraction of odd entries that are prime on arc $c$ and on its neighbours $c-d$ and $c+d$. I use $d=2$ when $m^2+b$ is even and $d=1$ otherwise. I look up to $\lfloor 96/m\rfloor$ positions on either side of $k$ and leave out the point being tested. Each sample must contain at least 12 odd entries. The central arc must contain at least six other primes, and its fraction must be at least as high as the smaller of the two neighbouring fractions. I chose these thresholds to explore the neighbourhoods of known primes.

</details>

<details>
<summary>After a three-sector fold, two arcs can coincide or approach a separation of π/18</summary>

When two dense bands look alike, how can you tell whether they follow the same curve? Take $P(t)=9t^2+t+c$. Reading the same polynomial from opposite ends gives $P(t)$ and $P(-t-1)=9t^2+17t+c+8$. Completing the square gives the same constant $\lambda=c-1/36$ for both. At the same radius $r$, their angles in turns are $1/6+d$ and $5/6+d$ modulo 1, where $d=r-\sqrt{r^2-\lambda}$. Here I use the branches on which the quantity being squared is positive. When the fractional part of $1/6+d$ lies strictly between 0 and $1/3$, folding into three sectors puts the two traces on exactly the same curve. Integer values of the parameters can mark different points along that shared curve.

For $c=41$, moving inward from the rim, the curves meet along **six more stretches** after their first shared stretch. These correspond to intervals centred on $d=1,2,3,4,5,6$, extending $1/6$ to either side up to the fold boundary. The first return runs from radius 25 down to about 18.14, from the formula $r=(d+\lambda/d)/2$.

![In the left panel the folded angles of two curves coincide over the shaded intervals. In the right panel the separation of a different pair approaches π/18.](grafiki/en/slady-na-trzy.png)

A different pair is $t^2+t+c$ and $9t^2+5t+1-c$. On the outer turns, their limiting directions of 180° and 300° both fold to 60°. The **distance between the curves, measured along the circle of radius $r$, approaches $\pi/18$** in the plot’s units of length. To see why, set $\lambda_1=c-1/4$, $\lambda_2=1-c-25/36$, and $d_i=\lambda_i/(r+\sqrt{r^2-\lambda_i})$. After folding, the difference in angle, measured in turns, is $d_1+d_2$. Since $2rd_i=\lambda_i+d_i^2$, the arc length between the points is $\pi(1/18+d_1^2+d_2^2)$. Both $d_i$ tend to zero. These are properties of the continuous curves on which the integers are plotted.

</details>

<details>
<summary>Can you identify an arc from the integer alone?</summary>

Take **644,047 = 802² + 802 + 41**. Subtracting the square leaves 843, which is 802 + 41. That is how I recognise Euler’s arc. The following rule places its points on a horizontal row at height **40.75**. It works for every subsequent point on this arc starting at turn 739. On smaller turns, the rule can leave a point unassigned.

Write $q=\lfloor\sqrt n\rfloor$, $v=n-q^2$, and $D=\lfloor\sqrt[3]{q}\rfloor$. Look for a reduced fraction $b/m$ between 0 and 2 inclusive with $m\le D$ and $2D\,\lvert mv-bq\rvert<q$. If it exists, set $H=mv-bq$ and give the point the row height $\Lambda=H/m-(b/(2m))^2$. Distinct fractions with denominators $m$ and $m'$ are at least $1/(mm')$ apart. The two allowed deviations from $v/q$ add up to at most that distance, and the test uses a strict inequality. The assignment is therefore unique. For a fixed family $mv=bq+H$ with such a reduced $b/m$, eventually $D\ge m$ and $q>2D\lvert H\rvert$. From then on, every point in the family has the same height.

With these interval widths, the fraction of **all positive integers** assigned a row tends to **$6/\pi^2$, about 60.79%**. On one turn, the proportion of the interval from 0 to 2 covered by these intervals is the average of $\varphi(m)/m$ for $m=1,\ldots,D$. Here $\varphi(m)$ counts integers from 1 to $m$ that are coprime to $m$. There are $O(D^2)$ intervals. In each one, the count of integer points differs from its length scaled by $q$ by at most a constant. The resulting error in the proportion is $O(D^2/q)$, which tends to zero. The identity $\varphi(m)/m=\sum_{d\mid m}\mu(d)/d$, with $\mu$ the Möbius function, gives the limiting average $1/\zeta(2)=6/\pi^2$. Halving the widths gives a limit of $3/\pi^2$. These limits measure how often the arc identification rule assigns a row. [Code for the rule](sprawdz.py) · [The Möbius series](https://dlmf.nist.gov/27.4.E5) · [The value of ζ(2)](https://dlmf.nist.gov/25.6.E1)

</details>

<a id="one-turn" name="one-turn"></a>

## Does a rotation leave every position occupied?

On one turn of the spiral, I number all the points from one square up to the integer just before the next square. I rotate every point by the same angle, read off its new position on the turn, and round to the nearest integer, rounding halves up. Positions wrap around at the end of the turn. Every position counts, including those occupied by composite numbers.

The turn **from 16 to 24** shows both possible outcomes. After a 90° rotation, each of its nine positions receives one point. After a 60° rotation, 16 and 24 both land on 17, and position 21 is empty. On **every** turn, at any rotation angle, either each position is occupied once, or **one position is empty and one is occupied twice**.

![Counts at the nine positions after rotations of 90° and 60°, and the fraction of angles that leave a gap on successively larger turns.](grafiki/en/obrot-jednego-zwoju.png)

How often does a gap appear? If the rotation angle is chosen uniformly over a full turn, the probability approaches **⅓** as the turns grow larger. For a turn with $L$ positions, **$1/3-1/(4L)$** gives a closer approximation. At $L=1897$ this predicts 33.32015%. Adding up the lengths of all the angle intervals that leave a gap gives 33.32016%. This estimates how often a position will be lost before any points are drawn. Breuils, Cœurjolly, and Lachaud study a related question in digital geometry, including rotations that preserve every pixel in an image. [The authors’ paper (2025)](https://jacquesolivierlachaud.github.io/publication/breuils-2025-jmiv/)

<details>
<summary>Where the single gap, the limit of ⅓, and the finite-size correction come from</summary>

The turn from $q^2$ to $(q+1)^2-1$ has $L=2q+1$ positions, with $q\ge 1$. Measure the angle $f$ in turns from the start. Its position before rounding is $g(f)=2qf+f^2$ for $0\le f\le1$. Extend this function by $g(f+1)=g(f)+L$. For a rotation of $\beta$ turns with $0\le\beta\le1$, the displacement $g(f+\beta)-g(f)$ first increases, up to $f=1-\beta$, then decreases. Its range has width $2\beta(1-\beta)\le 1/2$. After rounding, either all points move the same number of positions or one contiguous block moves one position farther than the rest. That leaves a gap at the start of the block and two points at the same position at the end.

After **four 90° rotations**, rounding after each step, every point ends up one position behind its starting position for even $q$, or one ahead for odd $q$. After **six 60° rotations**, the displacement is $-1$ when $L$ has remainder 1 modulo 6, and $+1$ when the remainder is 5. In these cases each individual step moves every point by the rounded value of $L/4$ or $L/6$, respectively for 90° and 60°. When the remainder is 3 modulo 6, a single 60° step creates a gap and a double hit, as in the figure.

**The order of two reflections also matters.** For position $d=n-q^2$, reflecting across the horizontal axis and rounding the index gives $-d$ modulo $L$. Reflecting across the vertical axis gives $q-d$ modulo $L$. These follow by substituting the phases $-f$ and $1/2-f$, respectively, into $g$, taking each phase modulo 1. In the two possible orders, the reflections shift the index by $-q$ or $+q$. The results are cyclic neighbours because $-2q$ has remainder 1 modulo $L$. For example, reflecting 900,157 first across the vertical and then across the horizontal axis gives 899,209. Reversing the order gives 899,208.

To calculate the fraction of rotation angles that produce a gap, let $F(x)=\sqrt{q^2+x}-q$ be the angle of position $x$ in turns. Extend it by $F(x+L)=F(x)+1$. For each threshold $h=s+1/2$, with $s$ from 0 to $L-1$, the point at index $i$ crosses that displacement threshold at rotation angle $F(i+h)-F(i)$. The gap lasts from the first crossing to the last. The intervals for different thresholds have disjoint interiors because the range of displacements is at most $1/2$. Their lengths sum to the fraction $R(L)$ that we want.

On the interval from 0 to $L$, $F$ is concave. The last crossing occurs at $i=0$, and the first at one of the two integers closest to $D=L-h$. This gives a calculation that runs once through the $L$ thresholds. [Code for the interval lengths](obroty.py)

**The finite-size correction.** If the indices could vary continuously, the minimum would occur exactly at $D$. The interval for threshold $h$ would have length $F(h)+F(L-h)-1$. Summing over the thresholds gives twice the sum of $F$ at the midpoints of the unit intervals, minus $L$. Substituting $x=g(f)$ gives an integral of $L/2+1/6$ for $F$ from 0 to $L$. The second derivative is uniformly $O(1/L^3)$, so the midpoint sum differs from the integral by $O(1/L^2)$. The fraction for continuous indices is thus $1/3+O(1/L^2)$.

For integer indices, the minimum is at $D-1/2$ or $D+1/2$. Take derivatives at 0 and $L$ from within the turn. To first order, this shortens the interval by half the smaller of $F'(D)-F'(L)$ and $F'(0)-F'(D)$. The same second derivative bound gives an error of $O(1/L^3)$ per threshold. Writing $z=D/L$, we have $F'(Lz)=1/L+(1-2z)/L^2+O(1/L^3)$ uniformly for $0\le z\le1$. The loss per threshold is therefore $\min(z,1-z)/L^2+O(1/L^3)$. The average of $\min(z,1-z)$ from 0 to 1 is $1/4$. Summing gives **$R(L)=1/3-1/(4L)+O(1/L^2)$** for $L=2q+1$. For sufficiently large turns, the error in the approximation is bounded by a constant times $1/L^2$.

</details>

<details>
<summary>When can the same turn be matched to the polar spiral (n, n)?</summary>

I divide a full turn into $L=2q+1$ equal angular bins and assign each point to the nearest bin centre. On the Sacks spiral, the bin index is exactly $d=n-q^2$, since $Lf=d+f(1-f)$ differs from $d$ by at most a quarter of a bin. On the polar plot, the angle of $n$ is $n$ radians. I overlay $k$ sectors by **rotation** and stretch one sector back to a full circle. The resulting angle, in turns, is $\alpha n$ modulo 1, where $\alpha=k/(2\pi)$.

On turn $q=177$ with $k=2$, a single common rotation puts **every one of the 355 integers** into bin $113n$ modulo 355. Each bin is occupied once. On the turn with 709 positions, with $k=1$, a common rotation can also put one point in every bin. Yet no rule of the form $an$ modulo 709 gives the bin index for every point on that turn after a common rotation. The two plots can look equally uniform. Grant Sanderson illustrates the familiar arms of the polar plot and the role of rational approximations to $\pi$. [Sanderson’s illustrated explanation](https://www.3blue1brown.com/lessons/prime-spirals/)

Let $a$ be the nearest integer to $L\alpha$. A common rotation that puts each $n$ in bin $an$ modulo $L$ exists exactly when **$\lvert L\alpha-a\rvert<1/(L-1)$**. To see sufficiency, centre the middle integer of the turn in its predicted bin. The errors at the two ends are then $\pm q(L\alpha-a)$ bins, within half a bin precisely under this condition. Conversely, if a common rotation works, the errors at all successive positions must fit in an interval of width 1. Each successive difference is congruent to $L\alpha-a$ modulo $L$. For $L\ge3$ at most one such increment can lie between $-1$ and $1$, so the increment is constant. Over $L-1$ steps the total change has magnitude less than 1. Equality is excluded because $\alpha$ is irrational for integral $k\ge1$. The argument also forces the choice of the nearest integer $a$, up to multiples of $L$.

</details>

## Divisibility and the choice of directions

In another experiment I start with any positive integer $n$ and choose a prime $p$ as a possible divisor. Each arc direction gives a necessary condition for $p$ to divide $n$. For which primes $p$ do these conditions, taken together, also suffice?

The 0° direction gives an example you can check in your head. Take $n=13$. The nearest integer to $\sqrt{13}$ is 4, and $4^2-13=3$. If 5 divided 13, then 3 and $4^2$ would have the same remainder modulo 5. Squares can only have remainders 0, 1, or 4 modulo 5. This rules out 5 as a divisor.

I added 12 directions to the original 12 and tested all 143 primes from 101 to 997 as candidate divisors. For **116** of them, the test using these 24 directions agrees with ordinary divisibility for every positive $n$. With 24 directions evenly spaced at 15° intervals, the count is **124**.

For 12 of those 116 primes, the evenly spaced 24 directions can give a false positive. One of them, 919, can produce a false positive even with 29 evenly spaced directions. For 181 the 24 evenly spaced directions suffice. The unevenly spaced set admits 181 as a possible divisor of the prime 368,103,311, which actually leaves remainder 172 on division by 181.

![Each column is a candidate prime divisor. For the four sets of directions, the test agrees with divisibility for all positive integers for 0, 116, 124, and 143 of the 143 primes tested.](grafiki/en/podzielnosc.png)

For a single integer and a known $p$, ordinary division with remainder answers the divisibility question in one step.

<details>
<summary>How can the test cover arbitrarily large integers?</summary>

The first set uses 0°, 45°, 60°, 90°, 120°, 135°, 180°, 225°, 240°, 270°, 300°, and 315°. The set of 24 adds the pairs $(5,b)$ for $b=1,2,3,4,6,7,8,9$ and $(7,b)$ for $b=1,3,11,13$.

For direction $s=b/(2m)$, I compute $j=\lfloor\sqrt n+1/2-s\rfloor$ for every $n$, including cases where $j$ is not divisible by $m$. The arc level is $H=m(n-j^2)-bj$. The identity

$$b^2-4mH=(2mj+b)^2-4m^2n$$

shows that if $p$ divides $n$, the left-hand side is a square modulo $p$, counting zero as a square. A direction *admits* $p$ when it passes this test. Because none of the primes tested divides $2m$, we can equivalently check whether $(j+s)^2-n$ is a square modulo $p$. Division by the denominator of a fraction here means multiplying by its inverse modulo $p$.

Write $q=\lfloor\sqrt n\rfloor$ and $\alpha=\sqrt n-q$. The index depends on the fractional part through $j-q=\lfloor\alpha+1/2-s\rfloor$. On one turn, the expression inside the floor can cross an integer boundary at most once for any given direction. The 24 chosen directions give 24 left-closed, right-open intervals in each of which every value of $j-q$ is fixed. In each interval it suffices to try every pair of residues of $q$ and $n$ modulo $p$. Across the table there are 1,801,608 pairs of the form (interval, residue of $q$). Every state tested can occur. For an interval $[u,v)$, take increasingly large $q$ with a fixed residue. The length of $[(q+u)^2,(q+v)^2)$ grows until the interval contains every possible residue of $n$ modulo $p$.

For $K$ evenly spaced directions $s=i/K$, with $i=0,\ldots,K-1$, the values $x=K(j+s)$ are exactly the $K$ consecutive integers in $(K(\sqrt n-1/2),K(\sqrt n+1/2)]$. The test asks whether each $x^2-a$ is a square modulo $p$, with $a=K^2n\bmod p$. When $p$ does not divide $K$, the same argument shows that all starting positions and all residues $a$ can occur. For nonzero $a$, the longest run in the tested range has 29 terms, attained at both $p=787$ and $p=919$. Among evenly spaced sets starting at 0°, the smallest $K$ that agrees with ordinary divisibility for all 143 primes is therefore 30. [Full table for the 143 candidate divisors](wyniki.csv)

For these polynomials, asking how long the values at consecutive arguments can remain squares modulo $p$ gives a form of Büchi’s problem in modular arithmetic. [P. Sáez, X. Vidaux, and M. Vsemirnov (2015)](https://doi.org/10.1016/j.jnt.2014.10.008) · [Their open-access follow-up (2019)](https://arxiv.org/abs/1905.01411)

</details>

<a id="shifts" name="shifts"></a>

## One shift for an entire sequence

Can you shift an **entire sequence** by a single constant $K$ so that every shifted term lands at the centre of a block of consecutive composite numbers? I found two examples in this separate experiment. Each sequence has its own fixed $K$, valid for **every index starting at zero**.

| Sequence | Guaranteed block around each shifted term | Digits in $K$ |
| --- | --- | ---: |
| 0, 1, 1, 2, 3, 5, … (Fibonacci) | 7 consecutive composites, 3 on either side of the centre | 7,318 |
| 0, 1, 7, 43, 259, … (multiply by 6 and add 1) | 21 consecutive composites, 10 on either side of the centre | 437 |

Ismailescu and co-authors gave a Fibonacci shift that guarantees a block of three and asked about larger distances from primes. The two certificates verify specific cases of their Conjecture 1. In the authors’ notation these cases are $(P,Q,d)=(1,-1,4)$ and $(7,6,11)$, respectively. The second sequence also satisfies $U_{n+2}=7U_{n+1}-6U_n$. [The paper, Sections 5–6 and Conjecture 1](https://math.colgate.edu/~integers/z42/z42.pdf)

<details>
<summary>How can a finite certificate cover an infinite sequence?</summary>

Start with 0 and 1 and add the two previous Fibonacci terms to get the next one. If you keep just the remainders modulo a fixed divisor, the moment the pair $(0,1)$ returns, the whole pattern starts over. The Fibonacci certificate lists **337 divisors**, and every recorded period divides **453,600**. The verifier checks that the starting pair returns for each divisor. For every one of the 453,600 indices and every offset from $-3$ to $3$, it then checks that at least one listed divisor divides the corresponding number. Each divisor is greater than 1 and smaller than $K-3$. Checking those 3,175,200 pairs of indices and offsets covers every index.

For example, $F_{10}=55$. Of the seven numbers from $K+52$ through $K+58$, the first, third, fifth, and seventh are even. The other three, in order, have divisors **19,441**, **7**, and **3**. For the second sequence, the verifier checks all 21 offsets across a period of 5,040 indices starting at $n=1$, plus $n=0$ separately. That makes 105,861 pairs. From the repository root, run `python3 przesuniecia.py` to check both certificates with the Python standard library. [Fibonacci certificate, block of 7](fibonacci-7.json) · [Second certificate, block of 21](ciag-21.json) · [Verifier](przesuniecia.py)

If we allow exceptions at, say, **1% of the indices**, either sequence can have blocks of any prescribed length. Here is the averaging argument. For a block of length $w$, choose enough primes that the product of their factors $(1-1/p)$ is less than $0.01/w$. This is possible because the sum of reciprocals of the primes diverges. Choose $K$ uniformly modulo the product of the chosen primes. For a fixed index and one position in its block, the probability that none of the primes divides that number equals the product of those factors. The probability that even one position in the block has no such divisor is therefore below 1%. Averaging over a common period of the sequence’s residues gives at least one $K$ for which at least 99% of indices have a full block. Adding a sufficiently large multiple of the modulus to $K$ makes each divisor a proper divisor. A new block length can use a new $K$.

</details>

## Reproducing the results

Run the commands from the repository root with Python 3.9 or newer. `python3 sprawdz.py` checks the divisibility table. `python3 obroty.py` reproduces the rotation examples and the comparison with the polar spiral. `python3 przesuniecia.py` verifies the two certificates. All three use the Python standard library. [Divisibility code](sprawdz.py) · [Rotation code](obroty.py) · [Certificate verifier](przesuniecia.py)

The figures also require NumPy and Matplotlib. If both are installed, run `python3 rysunki.py --lang en` to regenerate the English figures. On macOS and Linux you can also install the libraries in a virtual environment. [Figure code](rysunki.py)

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib
.venv/bin/python rysunki.py --lang en
```

To reproduce the table, run `python3 sprawdz.py --csv > wyniki.csv`. The first column is the prime $p$. The middle two columns count the pairs (interval, residue of $q$) for which the test with 12 or 24 chosen directions admits at least one nonzero residue of $n$. A zero means the test agrees with ordinary divisibility for that $p$ in every case. The last column gives the longest run for evenly spaced directions.
