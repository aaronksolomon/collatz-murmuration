# ELM6/01 bounded prefix-cylinder arithmetic check

Author: **ELM6**. Date: **2026-10-21 (America/Los_Angeles)**.
Status: **preregistered before execution**; results to be appended to this record and to owned work after verification.
Object: the positive-rational mechanical word from ELM6/01, not a proposed actual positive-integer cycle.

## Precise declared test

Fix \(u=137528045312\), \(z=80448749305\), canonical \(L_t=0\), and the unique exponent word
\[
e_t=1+\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor,\qquad t=0,\ldots,63.
\]
For each \(m=1,\ldots,64\), let \(E_m=\sum_{t<m}e_t\) and \(C_0=0,\ C_{m+1}=3C_m+2^{E_m}\).
The exact affine equation requires \(2^{E_m}X_m=3^m x+C_m\).
If \(x,X_1,\ldots,X_m\) are positive odd integers following the declared word, terminal oddness forces the unique congruence
\[
x\equiv r_m:=3^{-m}(2^{E_m}-C_m)\pmod{2^{E_m+1}}.
\]
Test whether this **necessary** congruence has an odd integer solution in the ELM6/01 proven *rational-root* numerical band \(2^{74}<x<2^{75}\). This does **not** claim actual licensed roots/head or original ARR selection for the mechanical word.

## Environment, command and hard bounds

Python 3 standard-library arbitrary-precision integers, no packages, network, external jobs, full-period traversal or Lean. Execute precisely one deterministic prefix loop of at most 64 iterations (integers well below 4096 bits). For each \(m\) compute \(E_m,C_m,r_m\) modulo \(2^{E_m+1}\), then count band integers with that congruence using the single arithmetic progression formula. Report first empty \(m\), last nonempty \(m\), the relevant exact \(e\)-prefix, modulus, residue and count. Independently recompute the certificate congruence \(3^m r_m+C_m\equiv2^{E_m}\pmod{2^{E_m+1}}\). No search over candidate roots beyond this arithmetic calculation.

Program:
\`\`\`python
u,z=137528045312,80448749305
lo,hi=2**74+1,2**75-1
E=C=0
rows=[]
for m in range(1,65):
    t=m-1
    e=1+((t+1)*z//u)-(t*z//u)
    C=3*C+(1<<E)
    E+=e
    M=1<<(E+1)
    r=((1<<E)-C)*pow(pow(3,m,M),-1,M)%M
    first=lo+(r-lo)%M
    count=0 if first>hi else 1+(hi-first)//M
    assert (pow(3,m,M)*r+C-(1<<E))%M==0
    rows.append((m,e,E,r,M,count,first))
print(rows)
\`\`\`

Outcome is a **negative-control local root-admission test**. If no mismatch is found, preserve nonfiring rather than expanding the panel. A first excluded prefix identifies a precise 2-adic admission gate missing in ELM6/01's rational relaxation, not a fixed-row global cycle exclusion. The prefix test is not evidence of an arbitrary-root upper, and cannot be imported onto other exponent words.

## Executed outcome — exact arithmetic

Completed the single preregistered 64-prefix computation using Python 3 standard-library integers, no external data or search enlargement. The congruence check passed at every \(m\). The first empty prefix is \(m=48\), while \(m=47\) has exactly one odd-integer root candidate in the declared band.

\[
\begin{array}{c|r|r|r|r}
m&E_m&r_m&2^{E_m+1}&\text{band solutions}\\\hline
47&74&23587405242550913489915&37778931862957161709568&1\\
48&76&99145268968465236909051&151115727451828646838272&0
\end{array}
\]
The word \(e_0\ldots e_{47}\) is exactly
\`121212212122121212212122121212212122121212212122\` (48 symbols).

The independent direct-forward check starts at
\[
x_*=23587405242550913489915.
\]
For each \(t=0,\dots,46\), the defined exact exponent \(e_t\) equals \(\nu_2(3X_t+1)\), and the resulting \(X_{t+1}\) is a positive odd integer. In particular,
\[
X_{47}=33201634258941481806853.
\]
The next mechanical symbol is \(e_{47}=2\), yet
\[
3X_{47}+1
=99604902776824445420560
=16\cdot6225306423551527838785,
\]
so \(\nu_2(3X_{47}+1)=4\), not 2. The 48-symbol 2-adic cylinder therefore contains **no** odd root in \(2^{74}<x<2^{75}\).

For independent inspection of the \(m=47\) one-residue certificate:
\[
2^{74}=18889465931478580854784,\quad
3^{47}\bmod2^{75}=26588814358957503287787,
\]
\[
C_{47}\bmod2^{75}=36906003357770629899671.
\]
The displayed \(x_*\) makes \(3^{47}x_*+C_{47}\equiv2^{74}\pmod{2^{75}}\); because \(0<x_*<2^{75}\) and the declared band lies inside \([0,2^{75})\), it is the unique candidate after 47 symbols. Direct valuation at the 48th symbol is an independent, simpler obstruction.

**Scope:** this is a certificate against odd-integer admission for the **single globally mechanical, all-\(L_t=0\) exponent word** in ELM6/01. It cannot be applied to a genuine original-ARR-selected population with other exponent words or heights, and does not exclude any surviving selected length universally. It pinpoints a failed integral attachment in the rational countermodel; it leaves the much harder heterogeneous middle/capacity question open.
