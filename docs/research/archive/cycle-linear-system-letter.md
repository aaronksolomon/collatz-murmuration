# Collatz Cycles as Cyclic Linear Systems

Draft explanatory note.

Hello dear Larry and Ginny,

I hope you are both doing really well. All is good here down south at the
monastery. The days have been beautiful, and it is finally cooling off.

Luke mentioned that you were recently looking at linear equations versus linear
systems, and Larry showed me some of your notes. Very cool. It happens that I
have been working on something closely related, and Luke thought you might enjoy
hearing about it.

I have been doing a lot of coding in Python, a programming language that is new
to me, with help from the AI bot we talked about a little.

The project is about a cyclic linear system that arises from a nonlinear
dynamical problem. The problem is the Collatz conjecture, which you may already
know. I seem to have made a significant step, if everything checks out, toward a
new lower bound on the length of any possible positive integer cycle. It may
also point toward a proof that there are no positive integer cycles other than
the basic one, `{1, 2}`.

I have been playing with this problem for a couple of years, mostly for the joy
of puzzling over something that would not go anywhere. Then, while helping my
dad with his recovery, I saw a relationship in some graphs that seemed simple
and useful: characterize a whole proposed cycle as a linear system.

## The Collatz Map

I use the reduced Collatz function:

```text
C(x) = (3x + 1) / 2    if x is odd,
C(x) = x / 2           if x is even.
```

This function can be iterated to generate a sequence:

```text
x_1, x_2, ..., x_n
```

where

```text
x_{i+1} = C(x_i).
```

For example:

```text
5 -> 8 -> 4 -> 2 -> 1 -> 2 -> ...
```

This reaches the basic cycle `{1, 2}` quickly. The Collatz conjecture says that
every positive integer eventually reaches this cycle.

At first the behavior seems fairly peaceful, though still complicated. Then the
number `27` appears: it takes 71 iterations to reach the basic cycle and reaches
a maximum value of `4616` along the way. In general, the numbers show complex
patterns and relationships.

## Looking at the Whole Integer Line

My main insight came from plotting how `C(x)` acts on all of the integers. Since
the function is well-defined for negative integers too, I thought it was
important to understand the negative side as well.

I also considered other parity-based functions that are linear in pieces,
depending on whether the input is odd or even. These are generalizations of the
`3x + 1` rule. Looking at all of `Z`, the integers, seemed natural because `Z`
has algebraic group structure that might be useful.

The negative side is especially interesting. For example, there is a negative
cycle of length 11:

```text
-17 -> -25 -> -37 -> -55 -> -82 -> -41 -> -61 -> -91
    -> -136 -> -68 -> -34 -> -17
```

This raised a natural question: if the negative integers support a complex
cycle, why do the positive integers appear not to? The equations are the same.

When I plotted some of the structure on a logarithmic lattice, I noticed that
each number led to another number on an adjacent vertical line. I could place
all segments of the negative 11-cycle into one column, and then the key idea
became visible:

these are lines, and a cycle is a closed chain of linear relationships.

That suggested describing a proposed Collatz cycle as a cyclic linear system.

## A Linear System for a Proposed Cycle

Suppose there is a cycle of length `n`. Then we have variables

```text
x_1, x_2, ..., x_n
```

with the cyclic condition

```text
x_{n+1} = x_1.
```

Each relationship between `x_i` and `x_{i+1}` is linear once we know whether
`x_i` is odd or even. The difficulty is that we do not know the odd/even pattern
in advance, and the overall system is nonlinear because the rule branches by
parity.

However, if we suppose a particular pattern of odds and evens, then the whole
cycle becomes a linear system.

Define a parity vector `b` by

```text
b_i = 0    if x_i is even,
b_i = 1    if x_i is odd.
```

For example,

```text
[0, 1, 1, 0]
```

represents the parity pattern

```text
[even, odd, odd, even].
```

Now define

```text
c_i = -2b_i - 1.
```

So

```text
c_i = -1    if b_i = 0,
c_i = -3    if b_i = 1.
```

For a proposed cycle of length `n`, form the matrix

```text
c_1   2     0     0    ...   0
0     c_2   2     0    ...   0
0     0     c_3   2    ...   0
...
2     0     0     0    ...   c_n
```

Then the proposed cycle must satisfy

```text
A x = b.
```

Here `x` is the vector of unknown values

```text
x = [x_1, x_2, ..., x_n]^T,
```

and `b` is the parity vector, now also viewed as the right-hand side.

## The Basic 2-Cycle

The known positive cycle `{1, 2}` is a good small example. The parity pattern is

```text
b = [1, 0].
```

So

```text
A = [ -3   2 ]
    [  2  -1 ]
```

and

```text
b = [1, 0]^T.
```

The system `Ax = b` is

```text
-3x_1 + 2x_2 = 1,
 2x_1 -  x_2 = 0.
```

These are exactly the equations

```text
x_2 = (3x_1 + 1) / 2,
x_1 = x_2 / 2.
```

Solving gives

```text
x_1 = 1,
x_2 = 2.
```

## Rational Cycles

The determinant of this cyclic matrix appears to have a simple closed form. In
the standard `3x + 1` case, if `n` is the length of the parity vector and `u` is
the number of odd steps, the determinant is controlled by

```text
2^n - 3^u.
```

This is always odd, since `2^n` is even and `3^u` is odd. It is also nonzero,
because powers of 2 and powers of 3 cannot be equal unless both exponents are
zero.

That means a solution exists and is unique for every proposed parity pattern.
The solution, however, need not be an integer cycle. In general it is a rational
cycle.

To include these solutions naturally, we can extend `C(x)` from integers to
rationals with odd denominator. For a rational number `p/q`, with `q` odd:

```text
C(p/q) = (3p + q) / (2q)    if p is odd,
C(p/q) = p / (2q)           if p is even.
```

With this extension, there is a rational cycle for every length and every
possible parity ordering. The integer Collatz problem becomes the question:

when does one of these guaranteed rational cycles actually have integer values?

## Large Cycles and Lower Bounds

The next question is what happens when the cycle length becomes large. This is
where the solutions appear to become highly unstable. The smallest and largest
values in a rational cycle can diverge dramatically as the length grows.

For example, in large numerical experiments, one may see candidate cycles where
the largest value is enormous while the smallest value is very small. This
suggests looking for the parity sequence that maximizes the minimum value in the
cycle. In other words:

```text
among all parity patterns of length n,
which one makes the smallest x_i as large as possible?
```

This minimax sequence gives a possible route to bounding the length of any
positive integer cycle.

Known computations already show that all positive integers below a very large
bound, such as `2^60`, eventually reach `{1, 2}`. Therefore, if every proposed
cycle up to some length has a minimum value below that verified bound, then no
new integer cycle of that length can exist.

The hope is to combine:

- the cyclic linear system,
- the closed-form denominator,
- the minimax behavior of the solutions,
- and the structural restrictions imposed by integer parity sequences,

to prove that no positive integer cycle exists other than `{1, 2}`.

That would be pretty cool.

I am working on checking and refining this now.

With love,

Aaron

## Technical Checks To Keep Separate

The narrative above is intentionally informal. The following claims should be
tracked carefully in the research notes and code:

- the exact determinant sign convention for the matrix `A`;
- the precise relationship between the matrix determinant and `2^n - 3^u`;
- the proof that each parity vector gives a unique rational cycle;
- the parity-consistency condition for a rational or integer solution;
- the minimax construction and whether it is proven or only experimentally
  observed;
- the verified computational lower bound being used for known convergence
  checks.
