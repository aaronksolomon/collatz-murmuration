## IAQH-R14 (provisional) — Defect-tolerant ordinary factor capacity and linear exception density

**Status: Proved (analytic, source independently audited; final assembled-text review pending).** **Bound Result.** The code \`IAQH-R14\` is an integration **proposal**, not a canonical reservation; Codex checks the current IAQH namespace after the proposed R8–R13 insertions. This section is one theorem family with an exact finite inequality and an eventual-density consequence, not two independent arithmetic obstructions.

### Common result context

Suppose a **nontrivial positive odd integer cycle of least odd period** \(u\) has actual odd integer states \(X_t\), actual accelerated exponents \(e_t=\nu_2(3X_t+1)\ge1\), and
\[
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=X_0,\quad
n=\sum_{t<u}e_t=u+z,\quad 0<z<u,\quad D=2^n-3^u>0.
\tag{IAQH-R14.1}
\]
Choose a *canonical maximum-walk root*; it is **not** assumed to be the numerical minimum. Put
\[
m_t=\lfloor tn/u\rfloor,\quad
E_t=\sum_{i<t}e_i,\quad L_t=m_t-E_t\ge0,\quad
L_0=L_u=0,\quad
c_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor\in\{0,1\},
\quad b_t=e_t-1=c_t+L_t-L_{t+1}.
\tag{IAQH-R14.2}
\]
The indexed ordinary height \(L\) is used even if the **actual gap gcd** \(a=\gcd_t(e_t-1)>1\); it is not silently replaced by the quotient height \(H\).

Define the **single union** of exceptional starting edges, charging an overlap only once:
\[
\mathcal E=\{t\pmod u:L_t\ge2\ \textbf{or}\ e_t\ge3\},\qquad
N=|\mathcal E|,\quad
M=\rho_{\mathrm{mech}}/D,\quad
\rho_{\mathrm{mech}}=\sum_{t=0}^{u-1}2^{m_t}3^{u-1-t}.
\tag{IAQH-R14.3}
\]
Let \(\varphi=(1+\sqrt5)/2\) and \(F_1=F_2=1\) be the Fibonacci sequence. The mechanical word \(c\) has at most \(s+1\) distinct cyclic length-\(s\) factors, for \(1\le s<u\).

**Imported proved:** IAQH-R1 (canonical legal coordinates at \(a=1\)), the ordinary phase state ceiling from TRA-S135,
\(0<X_t<2^{L_t+1}M\), and the IAQH-R4/TRA-S136 *integer past-factor injection*: at phases of height at most \(h\), equal length-\(s\) cyclic past exponent factors imply \(3^s\mid X_t-X_{t'}\); if \(3^s\ge2^{h+1}M\) and \(s<u\), the distinct actual integer phases cannot share that factor. This is **one** inherited actual-state restriction, not a new endpoint congruence.

### IAQH-R14a — Exact finite defect-tolerant factor bound

**Status: Proved.** **Bound Result.** Set
\[
s=\lceil\log_3(4M)\rceil,\quad 1\le s<u,\quad 0\le r\le s,\qquad
P_r(s)=2\varphi^2(s+1)\varphi^s\sum_{j=0}^r\binom{s}{j}300^j.
\tag{IAQH-R14.4}
\]
Then **on that same genuine integer cycle**
\[
\boxed{\quad
u\le P_r(s)+\left(2+\frac{s}{r+1}\right)N,
\qquad
N\ge\max\!\left\{0,\,
\frac{u-P_r(s)}{\,2+s/(r+1)\,}\right\}.
\quad}
\tag{IAQH-R14.5}
\]
The formula is an exact finite necessary condition, not an experimentally calibrated estimate. It is meaningful whenever the stated depth \(s<u\) is available. No particular exponent alphabet, determinant primality, gap-gcd, basin \(X_t>2^{71}\), or quotient-root/minimum identification is assumed.

**Proof — local factor-language lemma.** Fix a length-\(s\) cyclic mechanical \(c\)-factor and a set \(J\subseteq\{0,\ldots,s-1\}\) of \(j\) *permitted* exceptional starting edges. Outside \(J\), impose the clean conditions \(L_i\le1\) and \(b_i=e_i-1\le1\). An edge of type \(c_i=0\) or \(1\) between clean binary heights has the standard two-state Fibonacci path grammar; the number of length-\(\ell\) clean paths, with both initial and terminal heights at most one, is at most \(F_{\ell+3}\le\varphi^{\ell+2}\), allowing both initial states. Only the **last** clean transition can finish at height two (it necessarily has \(c_i=1,L_i=1,b_i=0\)). Replace that final height two with one; this injects the additional clean-terminal-two paths into ordinary binary-height paths. Thus every nonempty clean interval has at most \(2F_{\ell+3}\le2\varphi^{\ell+2}\) paths; the same inequality harmlessly overcounts empty clean intervals.

Break \(J\) into \(g\le j\) maximal nonempty *bad runs*, interspersed with \(g+1\) (possibly empty) clean intervals. Every bad run begins at an actual height \(h\in\{0,1,2\}\): at the global window start the height is assumed at most one; after a clean interval the final height is at most two. Within a bad run of \(m\ge1\) transitions, no height or exponent-size bound is needed beyond ordinary legality \(h_{i+1}\le h_i+c_i\le h_i+1\).

Set \(d_i=h_i+1-h_{i+1}\ge0\), and encode the bad-run height sequence by
\[
\boxed{\quad
\mathsf U^{h_0}
\left(\prod_{i=0}^{m-1}\mathsf U\mathsf D^{\,d_i}\right)
\mathsf U\mathsf D^{\,h_m+1}.
\quad}
\tag{IAQH-R14.6}
\]
Here \(\mathsf U,\mathsf D\) are formal up/down **Dyck** steps, not the quotient service variables. The final \(\mathsf U\) is an **essential delimiter**: for fixed \(h_0\), the down-runs following the first \(m\) new up-steps recover every \(d_i\), **including** the last; then the final descent recovers \(h_m\). Before the delimiter the formal walk is nonnegative because it tracks the actual nonnegative \(h_i\); the last descent returns to zero. Hence this is an *injective* Dyck word of semilength \(m+h_0+1\).

Let \(C_q=\binom{2q}{q}/(q+1)\) denote the Catalan number (this \(\smash{C_q}\) is only local and **not** the IAQH quotient-change count). The number of all possible bad-run height sequences for the three initial heights is bounded by
\[
\sum_{h=0}^{2}C_{m+h+1}
\le4^m\left(\frac4{m+2}+\frac{16}{m+3}+\frac{64}{m+4}\right)
\le\frac{272}{15}4^m<21\cdot4^m,
\quad m\ge1.
\tag{IAQH-R14.7}
\]
All arbitrary peaks and large downward exponent jumps are accounted for. For a fixed \(c\)-factor and \(J\), overcounting even incompatible segment endpoints gives
\[
\begin{aligned}
\#\{\text{admissible local }(L,b)\text{ paths}\}
&\le (2\varphi^2)^{g+1}\varphi^{s-j}\,21^g4^j\\
&\le 2\varphi^2\varphi^s(168\varphi)^j
<2\varphi^2\varphi^s300^j,
\end{aligned}
\tag{IAQH-R14.8}
\]
since \(g\le j\) and \(168\varphi<300\). Given the mechanical word and the height path, \(b_i=c_i+L_i-L_{i+1}\) is determined, so the same bound applies to distinct exponent factors. There are at most \(s+1\) cyclic mechanical length-\(s\) factors and \(\binom sj\) choices of \(J\). Summing \(0\le j\le r\) proves that **all length-\(s\) exponent factors with two low boundary heights and at most \(r\) exceptional starting edges** have cardinality at most \(P_r(s)\).

**Proof — genuine integer-state attachment.** Among the \(u\) indexed length-\(s\) cyclic *past* windows of the one true cycle, at most \(2N\) have an initial or terminal height \(L\ge2\). Every edge in \(\mathcal E\) belongs to exactly \(s\) cyclic length-\(s\) windows; by double counting, at most \(sN/(r+1)\) windows contain more than \(r\) exceptional edges. The remaining at least
\(u-2N-sN/(r+1)\) windows end at **different actual integer states** of height at most one. The imported ceiling makes each such state \(<4M\le3^s\). Two with equal exponent past factors would have state difference divisible by \(3^s\), forcing equality in contradiction with least period \(u\). Thus those remaining exponent factors are pairwise distinct, and their total number is bounded by the just-proved \(P_r(s)\). Rearranging proves (IAQH-R14.5). \(\square\)

### IAQH-R14b — Linear ordinary exception population away from ultra-close detuning

**Status: Proved conditional on the genuine cycle in (IAQH-R14.1).** **Bound Result.** Put \(\eta=n-u\log_2 3>0\). Along **any hypothetical unbounded family** of the genuine cycles in the common context for which \(\eta\ge1/u\),
\[
\boxed{\quad
N=\#\{t:L_t\ge2\ \textbf{or}\ e_t\ge3\}
\ge\bigl(\tfrac1{202}-o(1)\bigr)u.
\quad}
\tag{IAQH-R14.9}
\]
The \(o(1)\) is as \(u\to\infty\) on this specified domain; it is **not** a claim \(N\ge u/202\) at every finite \(u\), nor a statement for the residual ultra-close class \(\eta<1/u\).

**Proof.** Termwise
\(2^{m_t}3^{u-1-t}\le2^n/3\), so
\[
M=\rho_{\mathrm{mech}}/D\le\frac{u}{3(1-2^{-\eta})}.
\]
When \(\eta\ge1/u\), the elementary \(1-2^{-1/u}>1/(3u)\) holds for all sufficiently large \(u\). Consequently \(M<u^2\), and
\[
s=\lceil\log_3(4M)\rceil
\le\frac{2\ln u}{\ln3}+O(1)<u.
\tag{IAQH-R14.10}
\]
Choose \(r=\lfloor s/200\rfloor\) and \(\epsilon=1/200\). With the binary entropy
\(\mathcal H(\epsilon)=-\epsilon\ln\epsilon-(1-\epsilon)\ln(1-\epsilon)\),
\[
P_r(s)\le 2\varphi^2(s+1)^2
\exp\{s[\ln\varphi+\mathcal H(\epsilon)+\epsilon\ln300]\}.
\tag{IAQH-R14.11}
\]
The exponent is **strictly subcritical**, with an exact integer certificate:
\[
2[\ln\varphi+\mathcal H(1/200)+(\ln300)/200]<\ln3.
\tag{IAQH-R14.12}
\]
Indeed, \(\varphi<13/8\), \(\mathcal H(1/200)\le[1+\ln200]/200\) and \(e<3\) reduce (IAQH-R14.12) to
\((192/169)^{100}>180000\). It follows from the direct integer chain
\[
(192/169)^{100}>(17/15)^{100}>
(37/20)^{20}>21^4=194481>180000.
\tag{IAQH-R14.13}
\]
Therefore \(P_r(s)=o(u)\) uniformly in this asymptotic domain. Since \(r+1>s/200\), the finite bound (IAQH-R14.5) gives
\(u\le o(u)+202N\), which is precisely (IAQH-R14.9). \(\square\)

**Scope and nonduplication.** This is a **linear** lower bound on the union of physical-height and large-exponent exceptional edges in ONE actual cycle, with no exact gap-gcd, alphabet, prime-\(D\), \(R=1\), or verified basin assumption. It covers both \(a=1\) automatic full-\(D\) minimal-spacing rows and nontrivially absorbed \(a>1,Q\mid D,R=1\) rows *when their other actual-cycle hypotheses hold*. The finite bound (IAQH-R14.5) also applies outside \(\eta\ge1/u\) whenever its own \(s<u\) guard holds.

It uses the same accepted integer-state past-factor injection as IAQH-R4 and the same height-one Fibonacci base grammar as KITE13/03 and BOBCAT13/02. OTTER13-LANG1's \(N=\Omega(u/\ln u)\) is asymptotically absorbed on the **shared** \(\eta\ge1/u\) domain, but its simpler exact bound and broader fine-window cases remain useful. The original HERON13/09 proof used a **noninjective** Dyck code; the terminal-\(\mathsf U\) repair is essential. HERON13/10's valid \(600^j\), \(1/252\) repair is weaker on the same scope and need not be separately promoted. These are successive proofs/strengthenings of **one** integer-factor budget.

**Open boundary.** This theorem does **not** show \(\mathcal Z_{u,z}=\varnothing\), prohibit a singleton endpoint zero, force a contradictory *upper* exception population or establish integer-cycle likelihood. The hard survivor can have \(N\) of positive linear order; any future exclusion needs a *separately proved* genuine-cycle upper constraint incompatible with (IAQH-R14.9), or a target-sensitive long-middle integer-genealogy obstruction on the same word/root. The \(\eta<1/u\) branch and finite-row coverage remain separate.

**Source map:** Original defect-tolerant statement [HERON13/09](../coordination/rounds/cr13/2026-10-09-cr13-HERON13-09-work.md), **proof encoding falsified**; valid weaker [HERON13/10](../coordination/rounds/cr13/2026-10-09-cr13-HERON13-10-work.md); exact terminal-delimiter repair [OTTER13/08](../coordination/rounds/cr13/2026-10-09-cr13-OTTER13-08-rev.md), independently checked [ORCA13/15](../coordination/rounds/cr13/2026-10-09-cr13-ORCA13-15-rev.md) and [KITE13/22](../coordination/rounds/cr13/2026-10-09-cr13-KITE13-22-rev.md). All source checks are scoped to mathematics; this **proposed insertion's exact bytes** require KITE's independent final text review.
