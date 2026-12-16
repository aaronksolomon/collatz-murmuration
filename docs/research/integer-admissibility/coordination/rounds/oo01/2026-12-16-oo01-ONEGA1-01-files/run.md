# ONEGA1/01 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: the seat's own cloud sandbox, 2 CPU cores, Python 3.13 standard library and `gcc -O3`; exact arithmetic over $\mathbb F_2[x]$, polynomials as bit masks. Every run is under the round's standing bound (30 minutes, 8 GB); none uses the ONEGA1 exception. Each entry is recorded before its run and the outcome is appended. `gf2.py` was written from the definitions in the direction; no code is shared with the scripts of BAIKAL1, TAHOE1 or CLDC1, and the transition table was typed again from BAIKAL1/01 §2.

"For every parameter" below means a check with a symbolic remainder: a value is carried as $c+P\,G$ with $c,P$ explicit and $G$ an unknown polynomial, and a step is taken only when the branch is decided by $c$. Such a check is a proof of the displayed identity for all $G$. "Exhaustive to degree $d$" means direct iteration on every polynomial up to that degree.

## Run V1: BAIKAL1/01 Lemma 1, Proposition 2, Lemma 3, Theorem 4; TAHOE1/02 §§5.1–5.5

- **Recorded before run:** 2026-12-16 02:24.
- **Domain:** multiplier $m=x^2+x+1$; the six states of BAIKAL1/01 §2; the orbit of $b=x^6+x^5+x^4+x^2+1$ for 200000 blocks (800000 steps of $H$) through the transducer, and for 3000 blocks by direct iteration against it.
- **Predicate:** (1) $h=t^2f+1$ conjugates $T_m$ to $H$, exhaustive to degree 14. (2) Lemma 1 for every $g$, all $c$ of degree below 10 and $n\le8$. (3) The twelve rows of Proposition 2 for every parameter, with $u$, the branch word and $j+u=j'+4e$; (3b) every polynomial printed in the table of §2, read from the published file at blob `8127ffd`; (3c) direct $H^4$ against the table, exhaustive to $\deg A\le13$. (4) Lemma 3: the gain on each edge, $c_S$, the potential law and the degree formula exhaustive for $1\le\deg A\le13$, forward invariance of TAHOE1's region $\mathcal U_2$, and that $\varphi$ is forced by the neutral edges. (5) Coincidences of $[S,A]$, exhaustive to $\deg A\le11$. (6) The native filter $A(1)=\epsilon_S$ and its preservation. (7) $h_b=\kappa x^5$, $H(h_b)=[S_0,x]$, $a\to xb\to b$; $\Psi\ge2$ and the least sampled degree along the orbit. (8) Every $(S_0,A)$ with $\deg A\le14$ returns to $S_0$; an odd return preserves the degree.
- **Command:** `python3 v1_nonreturn.py ../2026-12-14-oo01-BAIKAL1-01-work.md > v1.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-16 02:34), two failed invocations, no mathematical content:** the first stopped in part (3b) on an indexing error in my parser of the published table (parts 1 to 3 had passed). The second passed the limit of 10 minutes in part (7) and was stopped by me: `gf2.mul` looped over the bits of its second operand, which there was a polynomial of degree in the tens of thousands. `mul` now loops over the shorter operand. No predicate was changed. Third invocation, same command and limits, recorded 2026-12-16 02:34:
- **Outcome (2026-12-16 02:37):** a third invocation stopped in part (8) on an unpacking slip of mine (parts 1 to 7 had passed); corrected, and the fourth invocation completed in about 2 s with **no failure**; output in `v1.txt`. (1) 32768 polynomials. (2) 8192 pairs $(c,n)$. (3) Twelve rows, for every parameter; (3b) all 48 printed steps and the printed $u$, branch words, $e$, $B$, $S'$ agree; (3c) 98304 pairs. (4) 98292 pairs; $\varphi=(0,1,0,1,0,-1)$ is forced. (5) The only coincidences are $[S_1,1]=[S_2,0]$ and $[S_3,0]=[S_4,0]$. (6) 24576 pairs; the filter is preserved on all twelve edges. (7) The three identities hold; over 200000 blocks $\Psi\ge2$ throughout, the least sampled degree is 13, 39678 loops were taken and $\deg A=39679$ at the end. (8) 32767 parameters, the longest first return is 30 blocks.

## Run V2: BAIKAL1/03 §1 table, Lemma 9, Theorems 10–12, Lemma 14, Theorems 15–17

- **Recorded before run:** 2026-12-16 02:37.
- **Domain:** the twelve edges; odd parameters of degrees 2 to 16 at $S_0$ (65534 of them) by the table; $L$ on $x^d$ for $d<600$; powers $m^k$ for $k<1024$.
- **Predicate:** (1) the twelve inversions of §1 are those of the table. (2) Lemma 9(1) for every parameter. (3) Lemma 9(2): the four rows of the twins table for every parameter, two steps back. (4) Theorem 10: the four residue cases at the root for every parameter, and that the twins there carry one common parameter. (5) $R$ injective, degree-preserving, no image a multiple of $m$, every $Q\equiv1$ an image with the stated preimage: exhaustive, degrees 2 to 16. (6) Lemma 14: the ten two-block paths for every parameter. (7) Theorem 15: $L$ has order exactly $q(d)$ on $x^d$; $L^k=\lfloor m^kA/x^{2k}\rfloor$; $R(Q)=L^kQ$ with $2k$ blocks against the table. (8) Trapped parameters found from the table by cycle detection, with no use of Theorem 11: they equal the set of Theorem 16; each is periodic with $2q(d)$ blocks; no odd multiple of $m$ is trapped; release within $2(q-1)$ blocks; counts against BAIKAL1/03 §6. (9) The lag identities and the two sums of Theorem 17 for $q=4,\dots,1024$.
- **Command:** `python3 v2_reversible.py > v2.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-16 02:38):** completed in about 2 s with **no failure**; output in `v2.txt`. Trapped counts for degrees 2 to 16: $0,1,0,0,6,9,0,0,6,16,28,56,100,178,0$, equal to BAIKAL1/03 §6. Of the 16384 odd multiples of $m$ none is trapped; the longest release is 62 blocks, at degree 16, which is the bound $2(q-1)$ of TAHOE1/03 §2 attained. The twins of Theorem 10 carry the common parameters $x+x^2Z$ (for $Q=x+1+mZ$) and $x+1+x^2Z$ (for $Q=x+mZ$).

## Run V3: TAHOE1/03 Propositions 10, 12, 13, 19; §6.1 legality; §6.3 multiplicities

- **Recorded before run:** 2026-12-16 02:38.
- **Domain:** the six-state table; Proposition 10 for $k\le6$, with its minimality claim by exhaustion over odd native multiples of $m$ of degree at most $n+3$ for $k=1,2$; Proposition 19 for $E\le7$ (all $4^E$ digit sequences); §6.1 for all neutral root-to-root graph paths of at most 8 blocks and all parameters of degree at most 8; §6.3 for odd $j<40$.
- **Predicate:** as named in the title, each as stated in TAHOE1/03 at blob `f362a4f`. Proposition 12 is checked for every parameter, with the printed intermediate pairs.
- **Command:** `python3 v3_tahoe.py > v3.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-16 02:44):** completed in about 1 s with **no failure**; output in `v3.txt`. Proposition 10 holds for $k=1,\dots,6$ and its degree is minimal for $k=1,2$. Proposition 19 holds for $E=1,\dots,7$. In §6.1, of 20440 (path, parameter) cases the formal endpoint is a polynomial exactly on the 350 legal ones.

## Mutation check of V1–V3 (not a research run)

- **Recorded before run:** 2026-12-16 02:44 (the run had been made a few minutes earlier, in a scratch directory outside the repository; it is recorded here after the fact and nothing depends on it).
- **What:** in a scratch copy, the entry $B=1$ of the edge $S_2\overset0\to S_1$ was changed to $B=0$ in each of the three scripts, to see that the checks can fail.
- **Outcome:** V1 failed at the symbolic identity of that row; V2 reported 17894 failing checks; V3 reported 20.

## Run V4: worst release time of an entry, by degree

- **Recorded before run:** 2026-12-16 02:44.
- **Domain:** odd multiples of $m$ of degree $d$, $2\le d\le20$, at the root; the paired map $(z,A)\mapsto(z+A_1,L(A))$ of BAIKAL1/03 Lemma 14, checked for every parameter in V2.
- **Predicate:** for each degree, the largest number $k$ of paired steps before the first even root, the bound $q(d)-1$, how many entries attain the largest value, and the least such entry.
- **Command:** `python3 v4_release.py > v4.txt`
- **Limits:** 5 minutes, 1 GB.
- **Outcome (2026-12-16 02:45):** completed in a few seconds; table in `v4.txt`. **The largest release time equals $q(d)-1$ paired steps at every degree from 2 to 20.** The number of entries attaining it is $1,1,1,1,1,2,1,1,2,6,12,14,36,84,1,1,4,12,34$; the mean release time is close to 4 paired steps from degree 8 on.

## Run V5: small printed tables

- **Recorded before run:** 2026-12-16 02:45.
- **Domain and predicate:** (1) BAIKAL1/03 §5: the four first returns at degree 3 with their block counts. (2) BAIKAL1/01 §5 item 3: the stationary law $(16,11,6,4,2,1)/40$ of the six states under uniform independent digits, the gain $1/5$ per block and $12/5$ odd steps per block, in exact rational arithmetic. (3) TAHOE1/02 §5.4: the eight-block return of $(S_0,x^3+x+1)$ as printed; which of the control cycles of BAIKAL1/01 §6 are native.
- **Command:** `python3 v5_tables.py > v5.txt`
- **Limits:** 1 minute.
- **Outcome (2026-12-16 02:45):** completed at once, **no failure**; output in `v5.txt`. Of the control cycles displayed in BAIKAL1/01 §6, those of rows 16 and 32 are native and the two of row 8 and the one of row 64 are not, as TAHOE1/02 §5.4 says.
