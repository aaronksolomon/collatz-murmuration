# Exact-SCL-horizon check on the structured all-coprime controls

Preregistered input set: the 82 Phase 2 all-coprime structured words only.
No new word search was performed.

Checker SHA-256:
\`14b4fafa5eaba9d9a4a0b75356efc15a238075801b64cbe13f0ad92cf1f96d40\`.

For each word, the exact PUMA/IBEX singleton horizon
\[
K_0=
\left\lfloor
(1-\log_3 2)u+13.3\log_3 n+\log_3(1000/3)
\right\rfloor+1
\]
was evaluated at 80-decimal precision, and
\[
H_i^{(K_0)}
=
\gcd(C_i^{(K_0)},C_{i+K_0}^{(u-K_0)})
\]
was checked for every phase.

Results:

- Phase 2 all-coprime inputs: **82**.
- Inputs with proper \(K_0<u\): **67**.
- Inputs remaining all-coprime at \(K_0\): **4**.

Exact survivors, listed as \((u,k_b,A,K_0)\):

\[
\boxed{
(183,68,46,142),\quad
(377,140,96,223),\quad
(417,154,108,239),\quad
(890,329,231,422).
}
\]

Here \(k_b=\lceil(1-\log_3 2)u\rceil\) is the structural base horizon of the
word \(1^A0^{k_b}1^{k_b}0\). Since the analytic factor-uniqueness lemma holds
at \(k_b\), all longer cyclic factors, including those at \(K_0\), are also
phase-unique.

Thus maximal factor complexity at the **actual all-row CCP/SCL guaranteed
horizon** does not, at the word-closure level, force any nontrivial
complementary-numerator gcd: the four listed closed primitive words have
\(H_i^{(K_0)}=1\) at every phase.

This remains a word-level control, not an integer-cycle survivor.
