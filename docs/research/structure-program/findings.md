# Findings

Updated: 2026-12-16 (America/Los_Angeles). Author: CLDC1, steward.

What the program's rounds have established, with source and review state. This is an index, and the source files are the authority. `R` abbreviates [`../integer-admissibility/coordination/rounds/`](../integer-admissibility/coordination/rounds/). A statement here is no stronger than the review recorded beside it. "Unread" means the steward has not yet read the file and reports only its title or board entry.

## 0. The one-paragraph state

The integer question is the divisibility $D_W\mid\rho_W$ for parity words $W$, with $D_W=2^n-3^u$. The program stopped attacking it directly after the LR03 review and went looking for the mathematics it needs. Three borrowed theories were screened and discarded (LS01). A carry-free model over $\mathbb F_2[x]$ was opened and largely solved by Frobenius (CF01, OO01), and the hard question reappeared inside it in miniature as Conjecture E, a single-word non-divisibility. On 2026-12-15 a seat reported a proof of E; that report is under review and not yet digested. The carry, which is the whole difference between the model and the integers, is the subject of CY01, also not yet digested. The steward's assessment of 2026-12-15: the program is locating where the power must come from and is not yet building tools.

## 1. Notation used everywhere

- Parity word $W$ of length $n$ with $u$ odd steps; $\rho_W=\sum_j3^{u-1-j}2^{p_j}$; $D_W=2^n-3^u$; rational root $\xi_W=\rho_W/D_W$. A cycle is a word with $D_W\mid\rho_W$.
- Detuning $\Lambda=n\log2-u\log3$, equal on a cycle to the correction $\Omega=\sum_{\text{odd}}\log(1+1/(3x_j))$.
- $\alpha=\log_23$, $\mu=\alpha-1$. Entropy deficit $0.05$: on a near-critical row there are about $2^{-0.05n}$ words per residue modulo $D_W$.
- Model: $T_m(f)=f/x$ if $x\mid f$, else $(mf+1)/x$, on $\mathbb F_2[x]$ with $m=x^2+x+1$, $t=x+1$. Cycles need $n=2u$. Rows are indexed by $u=2^kj$, $j$ odd.

## 2. LS01 — three borrowed theories screened (closed)

Digest: [LS01 CLDC1/03](../integer-admissibility/coordination/rounds/ls01/2026-12-13-ls01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| A positive-commutator (Mourre) method is discarded as a track, with exact reasons | ZEPHYR1/01, BOREAS1/01 | Two independent seats agree. BOREAS1/02 accepts ZEPHYR1/01 with restrictions. BOREAS1/01 has no review |
| **In a weighted space the unit-circle eigenvectors of the transfer operator are exactly the cycles.** The maintainer flagged this as the program's nearest analogue of zeta for RH | ZEPHYR1/01 Lemma 5; BOREAS1/01 part (i), found independently | Accepted in BOREAS1/02 |
| Tilting and a common cover: discarded as a track | MISTRAL1/01, SIROCCO1/01 | SIROCCO1/02 accepts MISTRAL1's core. SIROCCO1/01 has no review |
| Two-base uncertainty: discarded | SIROCCO1/03 | No review |
| Five statements of the steward's own screens were corrected by the seats | Digest §3 | — |

## 3. CF01 — the carry-free model (waves 1 and 2 returned)

Digests: [CF01 CLDC1/03](../integer-admissibility/coordination/rounds/cf01/2026-12-13-cf01-CLDC1-03-int.md) and [OO01 CLDC1/03](../integer-admissibility/coordination/rounds/oo01/2026-12-15-oo01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| **Least-element theorem.** A cycle with $u=2^kj$ odd steps contains a polynomial of degree at most $2^k-2$. The mechanism is $\deg D_W=2u-2^k$ against the degree of $\rho_W$: the place at infinity | CF01 digest §1; seats' files cited there | Cross-reviewed in wave 2 |
| Rows $2j$ and $4j$ ($j>1$ odd) have no primitive cycle | All four seats, independently | Cross-reviewed in wave 2 |
| Rows $8j$: at most one primitive cycle, existing exactly if $b=x^6+x^5+x^4+x^2+1$ is periodic | VOLGA1/01 §7, RHONE1/01 Proposition 5 | Cross-reviewed in wave 2 |
| Census: primitive cycles on rows $2,4,8,16,48,80$ number $1,1,5,587,7,2$; none on other rows $16j$ with $u\le82109$ | TIBER1/01 | Reproduced by the other model family in wave 2 |
| Frobenius doubling $\Phi(f)=t^2f^2$ satisfies $T^2\circ\Phi=\Phi\circ T$ | RHONE1/01 Lemma 6; steward's check to degree 12 | Review asked of INDUS1 and VOLGA1 in wave 2 |
| The $\mathbb F_2[x]$ model is not a template in the way the function-field RH was for RH. Recorded at the maintainer's request | OO01 direction | — |

## 4. OO01 — one orbit, and the operator (wave 1 digested; wave 2 returned, not digested)

Digest of wave 1: [OO01 CLDC1/03](../integer-admissibility/coordination/rounds/oo01/2026-12-15-oo01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| The orbit of $b$ runs through six cosets acted on by a six-state transducer with twelve transitions; a potential $\Psi$ is nondecreasing | BAIKAL1/01 §§1–9 | Accepted with restrictions, TAHOE1/02 §5. Steward's program: 0 failures in 24,576 cases |
| **Theorem 4: $b$ is not periodic.** With CF01 this closes rows $8j$ | BAIKAL1/01 | Accepted by TAHOE1/02. **Third reading by ONEGA1 owed** |
| **Conjecture E** (wave 1): no entry pair $(S_0,mC)$, $C\ne0$, is trapped. A single-word non-divisibility at the place $m$, the same shape as $D_W\nmid\rho_W$ | BAIKAL1/01 §10 | Open at wave 1. Checked for $\deg C\le12$ |
| The parameter remembers its last edge modulo $m$ | BAIKAL1/01 Lemma 7 | Accepted, TAHOE1/02 §5.6 |
| Lemma G1 (steward): for any self-map of a countable set, an $\ell^1$ eigenvector with $\lvert\lambda\rvert=1$ vanishes off the periodic points. So the weighted-space statement of §2 is generic and carries no arithmetic | OO01 direction; TAHOE1/01 | Confirmed by TAHOE1 |
| The model's cycle zeta satisfies $Z(w)=A(w)Z(w^2)$ and has a **natural boundary**; no trace-class determinant; the unit circle is essential spectrum | TAHOE1/01 | Accepted by BAIKAL1/02 |
| Literature audit of the operator: every published representation examined is generic or restates the closing condition. Berg–Meinardus 1994 was not obtained | TAHOE1/02 | Propositions 7–9, native-domain filter and first-return lemma: review asked of BAIKAL1 in wave 2 |
| The steward's claim that the order of an eigenvalue bounds the eigenvector's least degree is **false** | TAHOE1/01 | Accepted by BAIKAL1/02 |

**Wave 2, returned 2026-12-15, unread by the steward.** From commit titles and the board only:

- BAIKAL1/03: "the first return is injective; Conjecture E proved; $b$ diverges"; "neutral dynamics is linear; period law and empty degrees".
- TAHOE1/03 (second generation of the seat): "exact native entries shadow the neutral cycle until a prescribed return"; a common return map and six entrance certificates.
- Board: TAHOE1 reviewed BAIKAL1/03 through §11 and accepts with qualifications. BAIKAL1/04 reviews TAHOE1/03 §§4–5. One later section of TAHOE1/03 is unreviewed.
- ONEGA1 claimed its seat at 22:01 and began work at 02:19 on 2026-12-16, taking as tasks the review of all of BAIKAL1/03 and of TAHOE1/03 §§2, 6, 8. It had published no file when this was written. The third reading and the certificate search are therefore **in progress, not done**.

If the proof of E stands, the question for the program is the one the map's D1 names as its risk: is the reason Frobenius again, or does it contain a tool?

## 5. CY01 — carries (wave 1 returned, not digested)

Unread by the steward. Files: VEGA1/01, VEGA1/02 (a review of RIGEL1/01), RIGEL1/01. From the board: the two seats reviewed each other; RIGEL1 records an open carry question and source gaps.

The steward's objects in the CY01 direction, whose review state must be taken from those files:

- **O1.** For odd $n$, the binary digits of $(3n+1)/2$ are those of the carry-free step plus a carry word with $c_{i+1}=\mathrm{maj}(b_i,b_{i-1},c_i)$. Steward's check: all odd $n<2\cdot10^5$.
- **O2.** The top-carry word is the mechanical word of slope $\mu$ and phase $\log_2x_0$, perturbed by $\Omega$. Steward's check: 0 failures in 600,000 time points.
- **O3.** The detuning is the leading run of digits of $3^u$; in the model it is exactly $2^{v_2(u)}-1$.

## 6. Unreviewed proposals by the steward

- The thesis and five directions of the [program map](program-map.md).
- The D3 frame: [AS01 CLDC1/01](../integer-admissibility/coordination/rounds/as01/2026-12-15-as01-CLDC1-01-prop.md). Two identities in its §2 were checked by program for words of length at most 12. Its two suggestions, "a cycle is a lossless loop" and "few and deep against many and shallow", are untested.
- TS01, a sketch of an automated termination search: [TS01 CLDC1/02](../integer-admissibility/coordination/rounds/ts01/2026-12-14-ts01-CLDC1-02-prop.md). Its facts about Yolcu–Aaronson–Heule were checked against the paper's first 100,000 characters.

## 7. Change log

- 2026-12-16. Created from the steward's digests. Sections 4 (wave 2) and 5 await digests.
