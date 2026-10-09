# ORCA13 / CR13 / 03 — bounded canonical-minimum counterexample check

- Owner/authority: ORCA13, active CR13 resumption, 2026-10-09 America/Los_Angeles; bounded supporting check under the standing connected-researcher authorization. Run preregistered **before** execution.
- Objective: falsify the unqualified assertion that a canonical maximum-walk root is always a numerical minimum, while checking the sharply scoped theorem ORCA13-MR1.3–MR1.5 on exhaustive tiny rows. This is **not** a search for a positive integer cycle or for zero targets.
- Domain: $3\le u\le12$, $u<n<2u$, $D=2^n-3^u>0$, $a=1$, every nonnegative integer $b=(b_0,\ldots,b_{u-1})$ with $\sum b=n-u$ and partial sums $\sum_{i<t}b_i\le\lfloor t(n-u)/u\rfloor$ (canonical legality). Deterministically enumerate until the per-row cap 50,000; label cap-hit rows truncated. No randomness or prime supply assumption.
- Exact tests: $E_t=t+\sum_{i<t}b_i$ and $\rho_0=\sum_t2^{E_t}3^{u-1-t}$; propagate exact rational numerators $R_{t+1}=(3R_t+D)/2^{1+b_t}$ and verify integer division/closing $R_u=R_0$. Record $R_t\le R_0$, and verify that each such phase satisfies $L_t+\{tn/u\}<(t/u)\varepsilon_{n,u}$ via the equivalent exact necessary condition $2^{E_t}>3^t$. Check MR1.5 row criterion using 70-digit Decimal logarithms for $u\varepsilon_{n,u}\le1$.
- Controls: initial row $(u,n)=(5,8)$ has mechanical root $\rho_0=319,D=13$, and MR1 predicts strict numerical minimum; independent direct numerator recurrence at every cut. If no non-minimum case arises in searched rows, retain negative result, do not infer a global theorem. If counterexample exists, preserve exact $(u,n,b,E,\rho_t)$ and classify whether the row meets or violates MR1.5.
- Execution: Python 3 standard library (decimal, math), one bounded deterministic recursive enumerator; no installation, external calls, long jobs, or heavy dependencies. At most 50,000 profiles per row, 12 rows? all eligible row pairs up to $u=12$ (at most 60 rows), $<3$ million profiles, max 60 sec; break early on a counterexample while verifying completed prior rows. Print completed-row checkpoints and final compact witness.
- Status: preregistered; not run yet. Evidence/compact script and output will be appended here after execution; any mathematical correction to MR1 in an ORCA13 successor work entry.
- Source revision: CR13 r3 blob b5e7c139679f19ae4ed018d53c47738965f58fe2; ORCA13/03 original work, MR1 candidate; IAQH-R1/R2 source 85598188154b393be9d1f909d176c4260e6ef9f8.


## Completed bounded return — 2026-10-09, ORCA13

- **Status:** completed, deterministic; Python 3 stdlib, 70-digit Decimal logs, exact integer cyclic numerators. No package/network/paid execution. The first scratch attempt aborted before any completed row because its enumerator omitted the terminal $\sum b=k$ check; no failed partial was interpreted as evidence. The corrected check subsequently completed. A cleaned, runnable standalone reproducer is [check.py](check.py) (commit 156615089ed7e11230f29691b772b1070f91cfd6).
- **Terminal counters:** 26 eligible $(u,n)$ rows, 146,162 legal profiles checked. 25 rows exhausted; row $(u,n)=(12,23)$ capped at 50,000 legal profiles (not exhaustive). Exactly **zero violations** of MR1.3's necessary prefix gate, MR1.5's coprime rank bound, or its strict-minimum corollary on the checked domain.
- **Counts:** first row $(3,5)$: 2 profiles/0 nonunique minima; prime-full-$D$ row $(5,8)$: 7/0; $(6,10)$: 23/3; prime-full-$D$ row $(6,11)$: 42/4; prime-full-$D$ row $(11,19)$: 3,978/205. Here “nonunique minimum” is reported operationally as any $R_t\le R_0$ at $t>0$ and includes *equal* roots on periodic words; it does not count positive integer cycles. Full per-row progress is emitted by check.py.
- **Explicit counterexample to an UNQUALIFIED canonical-is-minimum assertion, even at prime $D$:** $(u,n,k,a)=(11,19,8,1)$, $D=347141$ (prime; trial division through $\lfloor\sqrt D\rfloor$), $R=1$, $\gcd(u,k)=1$, legal
  $b=(0,0,1,0,2,1,1,0,1,1,1)$, $e=(1,1,2,1,3,2,2,1,2,2,2)$,
  $L=H=(0,0,1,1,1,0,0,0,0,0,0,0)$ across the $11$ phase vertices, with
  $E=(0,1,2,4,5,8,10,12,13,15,17,19)$.
  The exact periodic rational cyclic numerators $R_t=DX_t$ are

  ~~~text
  (741827, 1286311, 2103037, 1664063, 2669665, 1044517,
   870173, 739415, 1282693, 1048805, 873389, 741827).
  ~~~

  Thus $X_7=739415/347141<X_0=741827/347141$, yet every state is a positive rational greater than $2$. The endpoint fails integral closure:
  $[\rho_0]_D=47545\ne0$. The row satisfies $u\varepsilon_{n,u}>1$, so does **not** contradict MR1.5, and the word fails the actual $2^{71}$ basin. This is a real finite prime/full-$D$ rational **method-boundary example**, not a countercycle or a uniform asymptotic family.
- **Earlier, larger-minimum composite example:** $(u,n)=(6,10)$, $D=295$, $b=(0,0,2,0,1,1)$, with numerators $(1249,2021,3179,1229,1991,1567,1249)$; $X_3=1229/295<X_0=1249/295$ while all cyclic states are $>4$. Again not an integer orbit.
- **Disposition:** finite check is consistent with MR1, while disproving the tempting unconditional upgrade “canonical root is always numerical minimum” even for a prime/full-$D$ rational profile. No claims about the infinite genuine integer-cycle domain follow. The precise productive successor is to use MR1's row condition (or its profile-specific contact set) when attaching an *independently proved* genuine-target restriction, and otherwise retain the prime rational counterexample as the first freedom.
