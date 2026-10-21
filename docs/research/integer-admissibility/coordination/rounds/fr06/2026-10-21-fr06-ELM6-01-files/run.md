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

## Preregistered follow-up B — single-slot height repair (before execution)

Question: Is Lemma B's flat-height 48-symbol integer failure stable even under a **single** canonical height \(L_{i+1}=1\) and \(L_t=0\) at every other \(0\le t\le48\)? This is a finite-local odd-integer prefix question, not cycle closure or original ARR source selection.

**Frozen model:** same \(u,z\), root band \(2^{74}<x<2^{75}\) and baseline \(e_t^0=1+\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor\), \(0\le t<48\). Try every \(i\in\{0,\ldots,46\}\) **with** \(e_i^0=2\), in increasing order, replacing only
\[
e_i=e_i^0-1=1,\qquad
e_{i+1}=e_{i+1}^0+1;
\]
all other \(e_t=e_t^0\). This is exactly the \(L_{i+1}=1\) height spike. It keeps \(e_t\ge1\) and \(E_{48}=76\).

**Exact bounded command:** Python 3 standard-library integers, no network or packages. For at most 47 candidate words, compute \(C_{48}\) by the recurrence above and terminal-odd residue \(r_{48}\pmod{2^{77}}\); test root-band membership by arithmetic progression. For each qualifying \(x\), directly verify every exact \(2\)-adic valuation, oddness and positive states over all 48 edges and all canonical heights. Stop at the first witness, or report null after the 47 possibilities. Record the actual \(i\), root, starting/terminal states and max height. Hard cap: 47 words and 48 steps each. No wider excursion widths or further search automatically authorized by this record.

Use this complete deterministic Python logic:
\`\`\`python
u,z=137528045312,80448749305
e0=[1+((t+1)*z//u)-(t*z//u) for t in range(48)]
lo,hi=(1<<74)+1,(1<<75)-1
for i in range(47):
    if e0[i]!=2: continue
    e=e0.copy(); e[i]-=1; e[i+1]+=1
    E=C=0
    for letter in e:
        C=3*C+(1<<E); E+=letter
    M=1<<(E+1)
    r=((1<<E)-C)*pow(pow(3,48,M),-1,M)%M
    x=lo+(r-lo)%M
    if x>hi: continue
    values=[x]; y=x; valid=True
    for t,letter in enumerate(e):
        number=3*y+1
        v2=(number&-number).bit_length()-1
        if v2!=letter: valid=False; break
        y=number//(1<<letter); values.append(y)
    if valid and all(a>0 and a%2 for a in values):
        print("WITNESS",i,x,y,min(values),max(values),e)
        break
else:
    print("NULL: no single-slot repair")
\`\`\`
Disposition: a witness disproves robustness of the flat-prefix failure under a one-slot height perturbation, *within this finite interval only*. It does not extend to a genuine same-root, period-\(u\) integral history or the selected source mass. A null result does not prohibit longer excursions.

## Executed follow-up B — exact one-slot attained witness

The frozen finite enumeration found a witness at the first accepted index \(i=11\), with changes at zero-based exponents 11 and 12:
\[
(e_{11}^0,e_{12}^0)=(2,1)\longmapsto(e_{11},e_{12})=(1,2),\qquad
L_{12}=1,\quad L_t=0\ (t\ne12,\ 0\le t\le48).
\]
The complete 48-symbol exponent word is
\`121212212121221212212122121212212122121212212122\`; total exponent \(E_{48}=76\).

The *one* exact integer source and terminal state are
\[
x=35426307635295000615931,\quad
X_{48}=37399555943842129161103.
\]
The direct word run checked every \(t=0,\ldots,47\):
\(\nu_2(3X_t+1)=e_t\) exactly, all resulting states are positive odd integers,
\[
\min_{0\le t\le48}X_t=35426307635295000615931,\quad
\max_{0\le t\le48}X_t=71819276260409585656481.
\]
In particular \(2^{74}<x<2^{75}\) and all prefix states exceed \(2^{71}\).
Near the perturbed pair, the exact states are
\[
\begin{aligned}
X_{10}&=63839356675919631694649,\\
X_{11}&=47879517506939723770987,\\
X_{12}&=71819276260409585656481,\\
X_{13}&=53864457195307189242361.
\end{aligned}
\]
Independent terminal odd-cylinder certificate:
\[
3^{48}\equiv79766443076872509863361\pmod{2^{77}},\qquad
C_{48}\equiv3155211057486806233285\pmod{2^{77}},
\]
and for the displayed \(x\),
\[
3^{48}x+C_{48}\equiv
75557863725914323419136=2^{76}\pmod{2^{77}}.
\]
The standard positive-exponent word-cylinder implication (or direct 48-step verification) ensures that the original word is attained with exact valuations, not just terminal congruence.

**Disposition:** **attained finite-local opposite outcome** for Lemma B's fragile flat-template obstruction. A *single* one-index height increment suffices to admit an odd-integer 48-step prefix in the same root magnitude band. This does not supply an integer closing orbit, root/head license, the required original \(\mathcal A_1\), nor the far-later 250-step matched connector in the one rational countermodel. Without a theorem forcing repeated disjoint height departures in a compulsory population, the 48-edge cylinder rejection cannot be promoted to a growing common-resource cost.

No further search was performed; the experiment stops at the preregistered first witness.
