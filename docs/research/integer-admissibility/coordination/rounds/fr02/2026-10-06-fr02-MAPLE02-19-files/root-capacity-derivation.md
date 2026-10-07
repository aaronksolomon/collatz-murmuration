# MAPLE02 / 19 — root-sensitive saturated capacity

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Author: internal MAPLE02 integer-geometry helper; coauthor of this derivation, not its independent reviewer.
- Object/revision: RCAP r1, root-sensitive saturation and mechanical-cell weight caps.
- Source cutoff: MAPLE18 publication 09a30fe25608e3ca92cc2f32e9d1c1a3afcdfe80.
- Status: author proof submitted for independent review.
- Resources: analytic geometry, finite binomial identities and source inspection; no research enumeration or numerical run.

## 1. Sources and conclusion

FR02 paths are under docs/research/integer-admissibility/coordination/rounds/fr02/.

| Source | Exact blob | Input |
| --- | --- | --- |
| AGENTS.md | 6651f445567c4c3e855fa99885a1ac4e2c2dfa60 | Unchanged operating contract |
| 2026-10-06-fr02-MAPLE02-11-work.md | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Cell q-width below \(1/50\), log state ratio below \(1/70\) |
| 2026-10-06-fr02-MAPLE02-17-work.md | e4269b70cea7f4fa771d6a3774366e92aad17e9b | Saturation quotient and first-difference valuation |
| 2026-10-06-fr02-MAPLE02-18-work.md | 5c1ad9292c3ba772c8faf2c0c68477356fae8598 | FC2/FC3 models and omitted incidence |
| 2026-10-06-fr02-ASPEN02-12-work.md | f061f2dad585bed9a1c15f21e59cbe29f6845738 | Mechanical55 is incoming54 plus outgoing bit; selected mass share |
| 2026-10-06-fr02-WILLOW02-11-work.md | a2f0f814b1b42f5b826998a98c1ac8965e1d6b35 | \(53z=31u+d\), \(d=414308493\), \(331d<u\) |

The CEDAR source is docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-05-cr12-CEDAR12-01-rev.md, blob 1cf8328e6c25df9115cec3f6add28e2d9aa793ad, directly read at a4886433f530608560f10a9c507459b65c24efd4. A1 supplies
\[
X_{\rm lo}=2^{71}+3,\qquad
\delta X_{\rm lo}>B:=21218888209/10,\qquad
\Lambda=1+\delta<1+2^{-40}.
\]

**Conclusion.** For every licensed root \(X_{\rm lo}\le x<2^{75}\), the actual population supported on
\[
r=34,\qquad \ell=33,\qquad Q\le12,\qquad h\in\{6,7\}
\]
has weight strictly below the compulsory selected mass share \(7781W/5440000\). This support cannot carry the heavy selected population. Individual words, other supports and the full row remain open. All sixteen head possibilities are retained; no minimum-root assumption is used.

## 2. Keep the root in the diameter

Fix a mechanical55 cell and height \(h\). Its actual phase corridors \((A_tx,\Lambda A_tx)\), where
\[
A_t=2^{h+q_t/u}\Lambda^{-t/u},
\]
have a common containing interval \(I\). MAPLE11 gives \(\log(\sup I/\inf I)<1/70\). Keeping the actual root gives
\[
\sup I<2^{h+1}\Lambda x,\qquad
\boxed{\operatorname{diam}I<
\frac{\Lambda\,2^h x}{35}.}
\tag{RCAP.1}
\]
Indeed \(1-e^{-a}<a\), so the diameter is less than \((\sup I)/70\).

At \(x=X_{\rm lo}\), use \(\Lambda<101/100\), \(X_{\rm lo}<(101/100)2^{71}\), and \(32(101/100)^2<35\):
\[
\operatorname{diam}I<2^{h+66}.
\tag{RCAP.2}
\]
More generally, for \(j=0,1,2,3\),
\[
2^{71+j}\le x<2^{72+j}
\quad\Longrightarrow\quad
\operatorname{diam}I<2^{h+67+j},
\tag{RCAP.3}
\]
because \(32(101/100)<35\).

## 3. The immediate FC3 incidence deficit

Let \(H\) be the exponent in a valid diameter bound, and \(L=H-r\). The saturated code merges the stopping entry and every tail at first \(2i+K_i\ge L\). Its closed inventory is
\[
N(L,Q)=
\sum_{i=\lceil(L-Q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(Q,L-2i+1)+i-1}{i-1}.
\tag{RCAP.4}
\]
Each residue class modulo \(2^H\) has at most one integer representative in \(I\). Genuine distinct starts therefore have at most one occupant per class.

At \(X_{\rm lo}\), \(r=34\) and \(h=6,7\) give \(L=38,39\). Exact finite identities give
\[
\begin{aligned}
N(38,12)
&=\binom{25}{12}+\binom{23}{9}+\binom{22}{7}
+\binom{21}{5}+\binom{20}{3}+19\\
&=5200300+817190+170544+20349+1140+19
=6209542,\\
N(39,12)
&=\binom{25}{12}+\binom{24}{10}+\binom{23}{8}
+\binom{22}{6}+\binom{21}{4}+190+1\\
&=5200300+1961256+490314+74613+5985+190+1
=7732659.
\end{aligned}
\tag{RCAP.5}
\]
The first identity combines its first two stopping-depth terms by Pascal's identity. These count the full \(Q\le12\) family, not only the FC3 subset.

Even the crude 56-cell weight cap is
\[
W_{\rm face}<
56\left(\frac{6209542}{64}+\frac{7732659}{128}\right)
=\frac{141062201}{16}
=8816387.5625<9000000.
\tag{RCAP.6}
\]
But \(W>6300000000\) gives \(7781W/5440000>9000000\). Thus the full face is too light at \(X_{\rm lo}\).

This already constrains MAPLE18's incidence relation itself. Its original codes are distinct modulo \(2^{h+70}\). A group merging modulo \(2^{h+66}\) has at most one integer in its common containing interval; that integer can belong to only one of the distinct finer residue classes. Hence all FC3 code-to-phase incidences cannot hold simultaneously, even before global word gluing. The full-face weight deficit also prevents repairing the control merely by pruning fine codes while retaining its required mass.

## 4. Exact cell positions give a total cap below 42

Put \(c_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor\). The boundaries in \(q_t=[zt]_u\) for incoming bits \(c_{t-i}\), \(1\le i\le54\), are \(\{0,[z]_u,\ldots,[54z]_u\}\). The outgoing bit adds \([-z]_u\). Thus the exact 56 cell left endpoints are
\[
\mathcal B=\{[-z]_u,0,[z]_u,\ldots,[54z]_u\}.
\tag{RCAP.7}
\]
There is no ordinary-q wrap within a cell.

WILLOW11 gives
\[
\frac zu=\frac{31}{53}+\frac{d}{53u},\qquad
\frac du<\frac1{331}<\frac1{53}.
\]
For \(0\le k\le52\), the integers \(j_k=[31k]_{53}\) permute \(0,\ldots,52\), and
\[
\frac{[kz]_u}{u}=\frac{j_k}{53}+\frac{kd}{53u}.
\]
The perturbation is nonnegative and below \(1/53\), so no point wraps. Consequently
\[
\sum_{k=0}^{52}2^{-[kz]_u/u}
\le\sum_{j=0}^{52}2^{-j/53}
=\frac1{2(1-2^{-1/53})}
<\frac{53}{2\log2}+\frac12.
\]
Here \(1/(e^a-1)<1/a\) proves the final inequality. The other three cuts add at most 3. Also
\[
\log2>2(1/3+1/81)=56/81.
\]
It follows that
\[
\boxed{
S_{\rm cell}:=\sum_{b\in\mathcal B}2^{-b/u}
<\frac{53}{2\log2}+\frac72
<\frac{4685}{112}<42.}
\tag{RCAP.8}
\]

An actual nonroot phase in the cell beginning at \(b\) has
\[
w_t=2^{-h-q_t/u}\Lambda^{t/u-1}
<2^{-h}2^{-b/u}.
\]
Thus the population's weighted capacity is
\[
W_{\rm face}<
S_{\rm cell}\sum_h2^{-h}N(H_h-r,Q).
\tag{RCAP.9}
\]
This uses actual cell positions, with no occupancy-distribution assumption.

## 5. The whole lower octave, then all licensed root octaves

For \(x<2^{72}\), RCAP.3 gives \(H=h+67\), hence \(L=39,40\) at heights 6 and 7. In addition to RCAP.5,
\[
\begin{aligned}
N(40,12)
&=\binom{26}{12}+\binom{24}{9}+\binom{23}{7}
+\binom{22}{5}+\binom{21}{3}+20\\
&=9657700+1307504+245157+26334+1330+20
=11238045.
\end{aligned}
\tag{RCAP.10}
\]
Therefore
\[
W_{\rm face}<
42\left(\frac{7732659}{64}+\frac{11238045}{128}\right)
=\frac{560770623}{64}
=8762040.984375<9000000.
\tag{RCAP.11}
\]
This excludes the support throughout the lower octave.

The octave transfer needs no further binomial table:
\[
N(L+j,12)\le2^jN(L,12).
\tag{RCAP.12}
\]
These codes are precisely the parity-residue classes of the same full positive-word language at modulus \(2^{r+L}\); adding \(j\) bits gives at most \(2^j\) refinements of each class. Every counted prefix is realized with total excess exactly 12 by putting the remainder in the saturation entry and zero thereafter. All captures here occur inside the fixed 33-edge positive word, including \(L\le43\). Thus the language is unchanged as \(L\) increases from 39 or 40 by \(j\le3\). Distinct codes give distinct residue classes by the exact first-difference valuation.

For the lower mass scaling, \(3\delta<1\) and CEDAR's bound imply
\[
\delta2^{71}>B-1>2121000000.
\]
Since \(\Lambda<101/100\),
\[
W_0:=\frac{3\delta2^{71}}{\Lambda}>6300000000.
\tag{RCAP.13}
\]
The auxiliary \(W_0\) is a value of the same exact linear root-to-mass formula; no legal root at \(2^{71}\) is asserted.

For \(2^{71+j}\le x<2^{72+j}\), \(j=0,1,2,3\), the bounds now give
\[
\begin{aligned}
H&=h+67+j,\\
W_{\rm face}
&<2^j\frac{560770623}{64}<2^j\,9000000,\\
\frac{7781W(x)}{5440000}
&\ge2^j\frac{7781W_0}{5440000}>2^j\,9000000.
\end{aligned}
\tag{RCAP.14}
\]
This proves the all-licensed-root support exclusion.

## 6. Scope and adaptation

The new conjunction retains the actual root scale in saturated parity capacity and weights each mechanical cell by its actual position. Common-cell geometry, parity saturation and the root normalization are prior inputs. No additional resource is charged.

FC2 and FC3 remain feasible for the weaker models they explicitly declared. Those models omitted common-root integer residue/corridor incidence. RCAP proves that adding this necessary constraint rejects their displayed support; it does not contradict a previous integer-realization claim.

The exclusion requires \(r=34,\ell=33,Q\le12,h\in\{6,7\}\), or a separately proved generalization with enough positive length for the same capture argument. It is not a row exclusion. A different aggregate/height distribution, its root-sensitive weighted capacity, and actual common-path compatibility remain unresolved. No independent existential packets are joined.

