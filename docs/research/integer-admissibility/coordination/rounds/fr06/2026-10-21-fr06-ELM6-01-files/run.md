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
