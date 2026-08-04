# Independent OAC Variational Audit

Audit the proposed theorem promotions below independently. Work from this
packet only, do not assume repository access, and do not propose a new research
program. For each of OAC-R7, OAC-R7a, and the received second-minimum claim,
return one verdict: proved as stated; proved after precise repair; not
established; or false. Give compact derivation checks, missing hypotheses or
counterexamples, a minimal notation repair list, and exactly which statements
may remain theorem-facing. Finite data is not proof. Do not infer any
positive-cycle exclusion.

## Setting

~~~math
n>u>0,\quad z:=n-u,\quad 0<z<u,\quad D:=2^n-3^u>1.
~~~

Hence n/u<2 and D>1 imply 1<u/z<2. The closed triangle is

~~~math
\mathcal T:=\{(a,b)\in\mathbb Z_{>0}^2:a<z,\ b<u,\ au+bz\le uz\},
~~~

ordered by (a,b) <= (c,e) iff a>=c and b>=e. Define

~~~math
\operatorname{wt}_{+}(a,b):=2^{u+a-b}3^b,\qquad
\kappa(a,b):=\operatorname{wt}_{+}(a,b)/24
=2^{u+a-b-3}3^{b-1},
\qquad S_+(I):=\sum_{x\in I}\kappa(x).
~~~

I is a legal order ideal. b_min(I) is the number of global minimal cells;
these are ambient minimal cells, and any subset of ambient minima is an order
ideal. Equality cells in noncoprime rows are retained as a seam antichain.
This is solely a common scalar weighted-poset audit, not a decoding or sheet
symmetry statement.

The raw probe reports W_+=24S_+ on 9 coprime positive rows, 3<=u<=8, with
787 nonzero profiles and 31 bottom-count strata. It is finite evidence only.

## OAC-R7

For 1<=k<z:

~~~math
\tau_k:=\left\lceil\frac{ku}{z}\right\rceil,\quad
\beta_k:=(k,u-\tau_k),\quad
\vartheta_k:=\kappa(\beta_k)=2^{\tau_k+k-3}3^{u-\tau_k-1}.
~~~

Let vartheta_[1]<...<vartheta_[z-1] order the weights increasingly, and set

~~~math
\widetilde{\mathcal E}^{\mathrm S}_b(n,u):=
\min\{S_+(I):I\text{ legal},\ b_{\min}(I)=b\},\quad 1\le b\le z-1.
~~~

Claim:

~~~math
\widetilde{\mathcal E}^{\mathrm S}_b(n,u)=\sum_{i=1}^b\vartheta_{[i]},
~~~

with unique minimizer the b lightest ambient minimal cells. Intended proof:
for a=k, the least positive b satisfying ku+bz<=uz is
u-ceil(ku/z), giving beta_k; positive weights give the lower bound; selected
ambient minima attain it; 3-exponents u-tau_k-1 are distinct.

## OAC-R7a

For x=(a,b):

~~~math
g(x):=uz-au-bz,\quad
\varepsilon_{n,u}:=n-u\log_2 3,\quad
\Phi_\varepsilon(x):=g(x)+\varepsilon_{n,u}b.
~~~

Claim:

~~~math
\kappa(a,b)=\frac{2^n}{24}\,2^{-\Phi_\varepsilon(a,b)/u}.
~~~

Also:

~~~math
\frac{\vartheta_{k+1}}{\vartheta_k}
=\begin{cases}4/3,&\tau_{k+1}-\tau_k=1,\\8/9,&\tau_{k+1}-\tau_k=2.\end{cases}
~~~

The increment is claimed to lie in {1,2} from 1<u/z<2.

## Received but not promoted

The return asserted the next distinct fixed-bottom value is the minimum of a
bottom swap, a horizontal one-cell excitation, and a vertical one-cell
excitation. It did not give exact legal conditions, endpoint b=z-1 handling,
or a proof that no other cover is cheaper. Its notation widehat q_t cannot be
used because that symbol already means temporal polynomial coefficient. Audit
whether the received assertion is enough for theorem promotion.

No claim here proves extremal rigidity, monotone carry completion, sheet
periodicity, or positive-cycle exclusion.
