# CTF Green-Order Targeted Extension Preregistration

Date: 2026-07-30

Status: adaptive rapid-cycle extension authorized by the user's instruction
to pursue meaningful falsification after the existing panel is exhausted

## 1. Purpose

The complete E15 pair catalog reproduces 5,261 strict-sign integral
responses, but those pairs were already visible when the Green no-crossing
conjecture was proposed. A genuine additional falsification attempt therefore
needs new neutral pairs.

This extension is not another unary full-zero search. It samples the next
coprime rational-Catalan language only to populate the binary same-class
predicate and stops after a bounded number of neutral pairs.

## 2. Frozen Row And Arithmetic

```math
(n,u,z)=(31,19,12),
\qquad
D=2^{31}-3^{19}=985222181.
```

CTF-R13c gives

```math
\#\operatorname{Legal}(a)
=
\frac1{31}\binom{31}{19}
=
4552275,
```

including the zero profile.

Every profile is displayed at the common height $H_{\mathrm{hom}}=z=12$
and labeled by its exact fixed-height obstruction residue modulo $D$.

## 3. Exact Uniform Sampler

Use deterministic seed `20260730`. Each draw:

1. samples uniformly a weak composition
   $\mathbf g\in\mathbb Z_{\ge0}^{19}$ of total weight $12$ by uniformly
   choosing the 18 separator positions among 30 star-and-bar positions;
2. finds the unique cycle-lemma maximum and rotates $\mathbf g$ to its
   canonical legal root;
3. reconstructs and validates the endpoint-displayed bridge from

   ```math
   L_{t+1}=L_t+a_t-g_t,
   \qquad
   L_0=L_{19}=0;
   ```

4. rejects the zero profile and any previously accepted bridge; and
5. streams the accepted bridge code, height, obstruction residue, draw
   count, and accepted count before the next chunk.

Because every cyclic orbit has exactly $u=19$ composition roots,
composition sampling followed by canonical rotation is uniform on legal
profiles. Rejection of duplicates makes the accepted distinct sequence a
uniform sample without replacement. Focused tests must reproduce the exact
rational-Catalan language on complete small coprime rows before launch.

## 4. Frozen Falsification Predicate

When two distinct accepted profiles $L,M$ have the same fixed-height
obstruction residue, compute and independently validate

```math
\Delta y
=
(\mathsf A_a^{\mathrm{br}})^{-1}
\left(
v^{\mathrm{temp},[12]}(M)
-
v^{\mathrm{temp},[12]}(L)
\right)
\in\mathbb Z^{19}.
```

A pair falsifies Green no-crossing exactly when $\Delta y$ has a zero
coordinate or contains both positive and negative coordinates. Write the
complete witness durably and stop immediately on the first falsifier.

For every neutral pair, retain both bridges and sources, the shared residue,
the full integral response, $\Delta y_0$, response minimum and maximum
absolute values, exact condition ratio, and source support.

## 5. Stopping And Incidence Budget

Absent a falsifier, stop when either:

- 1,000,000 distinct positive profiles have been accepted; or
- 250 neutral unordered pairs have been written.

The uniform-residue birthday baselines are diagnostic only:

| distinct profiles | expected neutral pairs $\binom N2/D$ |
|---:|---:|
| 100,000 | about 5.1 |
| 300,000 | about 45.7 |
| 1,000,000 | about 507.5 |

No equidistribution assumption enters the exact pair classification, and
the observed count will not be treated as a $p$-value.

## 6. Durability And Execution

The probe must maintain append-only accepted-profile, neutral-pair, and
falsifier streams; periodic metadata, checkpoint, event, and factual summary
files; replay-sufficient seed and draw counters; empty-on-success failure
stream; and progress or heartbeat output at least every three seconds.
Ordinary interrupt, termination, or screen shutdown is deferred to a durable
sample boundary.

The detached launch is:

```text
screen -dmS ctf-green31-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_green_sampler_20260730.zsh
```

Both stdout and stderr go to a durable log. The launcher pins the tool, test,
and this preregistration and refuses to overwrite any artifact.

## 7. Boundary

Passing this sampled test does not prove Green no-crossing on row $(31,19)$
or on any infinite family. Failing it supplies an exact finite
counterexample to the proposed general theorem. No full-zero, cap-collision,
charged-cone, or unconditioned exhaustive row claim is made.
