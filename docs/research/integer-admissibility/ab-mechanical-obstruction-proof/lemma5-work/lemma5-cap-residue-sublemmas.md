# Lemma 5 Cap-Residue Sublemmas

Purpose: split the current L5-main cap-residue exclusion route into three
separately checkable proof debts.  This note should be the short proof-contract
map; the live algebra spike is `lemma5-cap-residue-core-spike.md`, and the
longer route history is `lemma5-interval-residue-proof-attempt.md`.

## Current Theorem Shape

In the L5 lift-zero hard branch, every candidate centered active cell is an
integer interval

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z
```

in the entrance variable $x=q_b$.  The proof-facing exclusion target is

```math
\left(Q_b+2^L\mathbb Z\right)\cap I_p=\emptyset
```

for each relevant nonempty active cell.  Here $L$ is the pinned suffix length,
$M=2^L$, and $Q_b$ is the low-prefix entrance representative.

The dominant observed branch is cap-dominated: the upper endpoint is the AB
floor cap at the active minimizer $p$,

```math
\widehat U_p=
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}},
\qquad
\beta_p=\lfloor\widehat U_p\rfloor.
```

With active width

```math
W_p=\beta_p-\alpha_p+1,
```

the lifted cap-residue exclusion is exactly

```math
0<W_p<M,
\qquad
1\le (Q_b-\beta_p)\bmod M\le M-W_p.
```

In the long-suffix singleton representative branch, when
$0\le Q_b,\alpha_p,\beta_p<M$, the observed cap-above branch reduces to

```math
Q_b>\beta_p.
```

## Sublemma L5-Cap-1: Legal Fiber Normalization

**Claim.**  For a fixed entrance $b$, suffix length $L$, low-prefix affine
data $(s_b,A_b)$, and suffix residue $r_2(s)\pmod {2^L}$, the exact legal
entrance fiber is the set of integers $Q$ for which there exists a bounded
low-prefix representative $R$ satisfying

```math
1\le R<2^b,\qquad
2^bQ=3^{s_b}R+A_b,
\qquad
Q\equiv r_2(s)\pmod {2^L}.
```

In the long-suffix singleton branch this exact fiber must reduce to either
emptiness or the singleton identity $Q=Q_b=[r_2(s)]_{2^L}$.

**Inputs.**

- low-prefix affine normal form

```math
C_b(R)={3^{s_b}R+A_b\over2^b};
```

- bounded low-prefix condition $1\le R<2^b$;
- suffix compatibility modulo $2^L$;
- chosen bounded entrance representative $0\le Q_b<2^L$;
- size or cap hypotheses forcing singleton collapse in the theorem branch.

**Proof obligation.**  Keep the exact legal representative distinct from the
stronger lifted progression.  The lifted target

```math
\left(Q_b+2^L\mathbb Z\right)\cap I_p=\emptyset
```

is sufficient, but stronger than exact low-prefix legality unless the
representative-size hypotheses have collapsed the fiber to the singleton
$Q_b$.  A theorem proof must explicitly choose one of two contracts:

- **lifted contract:** prove the exact legal fiber is contained in
  $Q_b+2^L\mathbb Z$, then exclude the whole lifted progression from $I_p$;
- **singleton contract:** prove the bounded representative hypotheses collapse
  the exact legal fiber to $\emptyset$ or $\{Q_b\}$, then prove $Q_b\notin I_p$.

**Current evidence.**  The lifted exclusion has been robust in the probe data.
The exact low-entry row `(377,237)`, `B=28` run confirms that broad legal
representatives are extremely sparse and do not naturally populate the
theorem hard band: `18` low-entry matches among `268435455` starts, zero
records through the tested Q-gates, top floor only `0.095089`.

**Failure mode.**  Confusing lifted exclusion with exact legal exclusion can
make the theorem statement too strong or misrepresent evidence.  This sublemma
is bookkeeping mathematically, but it is essential for a correct proof.

**Remaining gap.**  Prove the singleton-collapse hypotheses from the theorem
constants, or keep the proof in the lifted contract throughout.  In either
case, document any finite front rows where the bounded representative range
does not yet force the advertised collapse.

## Sublemma L5-Cap-2: Cap Endpoint Dominance

**Claim.**  In every theorem-branch nonempty centered active cell that is not
already discharged by fixed centered damage or a stronger order/center
endpoint, the active upper endpoint is the AB floor cap endpoint:

```math
\beta_p=
\left\lfloor
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}}
\right\rfloor.
```

Ties with order constraints are allowed only if they do not lower the integer
endpoint.

**Endpoint contract.**  Let $\mathcal U_p$ be the full set of rational upper
endpoints produced by the active-cell inequalities after already-routed fixed
damage cells have been removed.  The true active endpoint is

```math
U_p^*=\min_{V\in\mathcal U_p}V,
\qquad
\beta_p=\lfloor U_p^*\rfloor.
```

L5-Cap-2 asserts that $\lfloor\widehat U_p\rfloor=\beta_p$ for every
unrouted theorem-branch cell.  A rational endpoint tie is harmless exactly
when it preserves this integer endpoint.  If a competing endpoint has smaller
floor, the cell must be routed out before L5-Cap-2, or Cap-3 must be restated
with the true endpoint $U_p^*$ instead of the cap endpoint.

**Inputs.**

- row $(n,u)$ with $D=2^n-3^u>0$;
- AB coordinate profile $A_t=\rho_t^A/D$ and $m_A=\rho_{\min}^A/D$;
- theorem constants $f$ and $\varepsilon=C_{\mathrm{AB}}/n$;
- active-cell inequalities defining $I_p$.

**Proof obligation.**  At $x=\widehat U_p$, all other upper-bound-producing
active inequalities must still hold at integer endpoint scale.  It is not
enough to check the rational endpoint informally; the integer statement is

```math
\lfloor\widehat U_p\rfloor\le\lfloor V_j\rfloor
```

for every competing upper endpoint $V_j$, and

```math
\alpha_p\le\lfloor\widehat U_p\rfloor.
```

**Scope caution.**  "Relevant" must be interpreted as the cells that the proof
has not routed elsewhere and that could intersect the legal fiber.  The
current high-row adversarial tool verifies selected beam/frontier cells, not
all nonempty cells in rows `(1024,646)` or `(4096,2584)`.

**Current evidence.**  Row `(89,56)` and row `(145,91)` H2 active-cell probes
show cap-dominated nearest active endpoints.  The high-row adversarial runs at
`(1024,646)` and `(4096,2584)` show the same behavior on the selected exact
cells that survive the loose theorem screen.

**Failure mode.**  If a competing center/order endpoint systematically lowers
$\beta_p$, the cap-residue core still may work but must be restated with the
true endpoint.  If such cells already force fixed centered damage, they should
be routed out of L5-main before this sublemma.

**Remaining gap.**  Exhaust the theorem-scope competing endpoints and prove
the integer-floor dominance inequality for each one, including endpoint ties.
The proof also needs an explicit finite-exception list or a finite-front
discharge for rows where the routed/unrouted split is not yet theorem-safe.

**D1 floor-feasibility reduction, 2026-06-20.**  The endpoint-family theorem
has a simpler equivalent form.  Write every transported coordinate as

```math
q_i(x)=a_ix+b_i,
\qquad a_i={2^{\ell_i}\over3^{o_i}}>0.
```

For a proposed active minimizer $p$, put

```math
\widehat U_p={m_A-b_p\over a_p},
\qquad m_p=\lfloor\widehat U_p\rfloor.
```

The active-cell inequalities used by the probe are exactly:

```math
q_p(x)-fm_A\ge0,
\qquad
m_A-q_p(x)\ge0,
```

and, for every coordinate $i$,

```math
q_i(x)-q_p(x)\ge0,
```

```math
q_i(x)-q_p(x)-\left((A_i-m_A)-\varepsilon m_A\right)\ge0.
```

The cap inequality gives $m_p\le \widehat U_p<m_p+1$, hence
$m_A-q_p(m_p)\ge0$ and $m_A-q_p(m_p+1)<0$.  Therefore the cap floor is the
true integer upper endpoint as soon as $m_p$ satisfies all the other
active-cell inequalities.  Equivalently, D1-Cap-2 can be stated as a cap-floor
feasibility lemma:

```math
q_p(m_p)\ge fm_A,
```

```math
q_i(m_p)-q_p(m_p)\ge0
\quad\text{for all order constraints,}
```

```math
q_i(m_p)-q_p(m_p)
\ge (A_i-m_A)-\varepsilon m_A
\quad\text{for all center constraints.}
```

This formulation automatically gives $\alpha_p\le m_p$ and
$\lfloor U_p^*\rfloor=m_p$.  It also explains the endpoint residual audit:
for any non-cap upper endpoint $V=N/Q$ arising from a negative-slope
constraint $g(x)\ge0$, the residual $N-m_pQ\ge0$ is just $g(m_p)\ge0$ after
multiplying by the positive endpoint denominator.  Thus the theorem proof
does not need to compare every rational endpoint directly; it can prove that
the integer cap floor lies in the active cell.

For the two competing families this becomes:

- **order family**, when $a_i<a_p$:

```math
q_i(m_p)-q_p(m_p)\ge0;
```

- **center family**, when $a_i<a_p$:

```math
q_i(m_p)-q_p(m_p)
\ge (A_i-m_A)-\varepsilon m_A.
```

Constraints with nonnegative slope are lower bounds, so they contribute to
$\alpha_p\le m_p$ rather than to an upper endpoint.  They are still part of
the same feasibility check.

This is now the preferred D1 proof target.  The selected-record endpoint audit
already verifies the equivalent residual statement on the row1024 frontier;
the remaining theorem work is to prove these cap-floor inequalities from the
unrouted theorem hypotheses, or route any failures to centered damage,
finite/front exceptions, or the true-endpoint version of Cap-3.

External D1 endpoint-family review, 2026-06-20:

- output:
  `working_data/tnh_gen_d1_endpoint_family_residual_review_gpt55_20260620.md`
- trace: `a9aa1c567e5d4aad8eefae7ab29114cf`

The review confirms that the endpoint-family split is complete for the four
active-cell inequality families, with two additions that must be explicit in
the theorem:

- equal-slope order/center rows create feasibility conditions rather than
  endpoints;
- lower-bound rows do not create hidden upper endpoint debt, but they must be
  checked at $m_p$ to prove $\alpha_p\le m_p$.

For $a_i<a_p$, define

```math
\Delta_{p,i}=2^{\ell_p}3^{o_i}-2^{\ell_i}3^{o_p}>0.
```

Writing $b_j=-c_j/3^{o_j}$, the order-family upper residual is

```math
R^{\mathrm{ord}}_{p,i}
=3^{o_i}c_p-3^{o_p}c_i-m_p\Delta_{p,i}.
```

Then

```math
R^{\mathrm{ord}}_{p,i}\ge0
\quad\Longleftrightarrow\quad
q_i(m_p)-q_p(m_p)\ge0.
```

For center constraints, put

```math
G_i=(A_i-m_A)-\varepsilon m_A
={\rho_i-\rho_{\min}-\varepsilon\rho_{\min}\over D}.
```

The scaled center residual is

```math
R^{\mathrm{cen}}_{p,i}
=D R^{\mathrm{ord}}_{p,i}
-3^{o_p+o_i}\left(\rho_i-\rho_{\min}-\varepsilon\rho_{\min}\right).
```

If $\varepsilon=E/F$ is rational, the integer form is

```math
FDR^{\mathrm{ord}}_{p,i}
-F3^{o_p+o_i}(\rho_i-\rho_{\min})
+E3^{o_p+o_i}\rho_{\min}\ge0.
```

This is the first real algebraic warning in D1: AB-minimality gives
$A_i\ge m_A$, but it does not prove the center residual.  Order residuals
imply center residuals only when $G_i\le0$, equivalently
$A_i\le(1+\varepsilon)m_A$.  When $G_i>0$, the center endpoint is stricter
than the order endpoint and needs a separate invariant.

The useful cap-slack form is obtained from

```math
s_p=3^{o_p}\rho_{\min}+Dc_p-m_pD2^{\ell_p},
\qquad
0\le s_p<D2^{\ell_p}.
```

Then

```math
q_p(m_p)=m_A-{s_p\over D3^{o_p}},
```

and the center residual asks for

```math
q_i(m_p)-A_i
\ge
-\varepsilon m_A-{s_p\over D3^{o_p}}.
```

Thus the next D1 blackboard target is a transported-coordinate-to-AB-coordinate
lower error invariant at the cap floor.  The next computational target is to
audit all constraint margins at $m_p$, not only negative-slope upper endpoints:
upper/order/center residuals, lower-side residuals, and equal-slope feasibility
margins.  A direct falsifier for the simple AB-minimality route would be a
theorem-scope row with $R^{\mathrm{ord}}_{p,i}\ge0$ but
$R^{\mathrm{cen}}_{p,i}<0$.

Independent D1 agent reviews, 2026-06-20:

- agnostic reviewer: D1 is an integer transported-endpoint domination
  statement, not an AB-minimality statement; falsifiers are center/order
  inequalities with positive AB margin but transported endpoint below $m_p$.
- proof-directed reviewer: restate D1 through the clipped cap-floor margin

```math
B_{p,i}
=q_i(m_p)-A_i+\tau_p+\min(A_i-m_A,\varepsilon m_A),
\qquad
\tau_p=m_A-q_p(m_p)={s_p\over D3^{o_p}}.
```

Then $B_{p,i}\ge0$ is the compact form of order plus center feasibility at the
cap floor.  A center-family failure gives

```math
A_i-q_i(m_p)>\varepsilon m_A+\tau_p\ge\varepsilon m_A,
```

so it should route to fixed centered damage if the normalization matches the
L5/L6 damage threshold.  The delicate non-damage obstruction is a low-AB order
failure:

```math
q_i(m_p)<q_p(m_p),
\qquad
A_i\le(1+\varepsilon)m_A,
```

which likely needs a two-contact/L5B or finite-exception route.  This suggests
the D1 theorem should be phrased as: cap-floor feasible unless the first
failed constraint is already one of the D2 exits.

**Constraint-margin audit, 2026-06-20.**  The probe now writes all active-cell
inequality margins at the cap floor with

```bash
--constraint-audits-csv working_data/*.constraints.csv
```

The accepted floor-tie row1024 prefix panel was rerun with this ledger:

- report:
  `working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.md`
- selector certificate CSV:
  `working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.certificates.csv`
- endpoint audit CSV:
  `working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.endpoints.csv`
- constraint audit CSV:
  `working_data/l5_cap3_d1_constraint_audit_accept_row1024_20260620.constraints.csv`

Across the `96` accepted theorem-scope frontier rows, the constraint ledger has
`196800` exact margin rows:

- by family: `98304` order, `98304` center, `96` floor, `96` cap;
- by bound type: `5480` upper, `191128` lower, `192` feasibility;
- negative margins: `0`;
- exact zero margins: `96`, all equal-slope order self constraints;
- order-pass / center-fail paired falsifiers: `0`.

Smallest observed margins in the full ledger:

- upper order: about `1.1298e-4`, at `order:p151:t663`;
- upper center: about `17.1964`, at `center:p151:t21`;
- lower order: about `12.6324`;
- lower center: about `12.8543`;
- equal-slope center: about `19.1776`;
- floor lower: about `1668.29`;
- cap upper slack: about `0.00291`.

This is still selected-record evidence, but it directly screens the D1
falsifier proposed by all three reviewers: no center-family residual failure
appears after an order pass, and no lower/equal-slope feasibility failure
appears at $m_p$ on the row1024 frontier.

**Certificate-ledger cleanup, 2026-06-20.**  The normalized selector
certificate ledger exposed the active D1 issue cleanly.  In the historical
row `(1024,646)`, `B=24`, `C=8` prefix stress, all `96` frontier certificate
rows have upper source

```text
cap:p151;order:p151:t663
```

and therefore `selector_scope_status=blocked_endpoint_tie`.  There are still
no selector hits, but these records cannot be treated as theorem-scope Cap-3
certificates until the tie is discharged.  The next Cap-2 proof cleanup target
is the integer-floor tie lemma

```math
\left\lfloor \widehat U_p\right\rfloor
=
\left\lfloor V_{\mathrm{order}}\right\rfloor
```

for harmless cap/order ties, or else a restatement of Cap-3 using the true
tied endpoint $U_p^*$.

**D1 floor-tie policy update, 2026-06-20.**  The probe now separates raw
cap/non-cap upper-source ties from the theorem policy applied to them.  A
source such as

```text
cap:p151;order:p151:t663
```

means the selected cap and order constraints produced the same integer upper
bound in the active interval builder.  The certificate ledger now records the
raw tie flag, the cap endpoint numerator and denominator, the cap endpoint
floor, the true selected integer upper floor, and
`cap_endpoint_floor_delta = beta_p - floor(Uhat_p)`.

For the selected active cell, the exact D1 certificate predicate is

```math
\beta_p=\left\lfloor U_p^*\right\rfloor
=\left\lfloor\widehat U_p\right\rfloor,
```

equivalently `cap_endpoint_floor_delta = 0`.  This certifies the selected
integer floor, but not yet the universal theorem statement over all competing
upper endpoints.

The row `(1024,646)`, `B=24`, `C=8` prefix panel was rerun in paired policy
mode:

- conservative policy:
  `working_data/l5_cap3_d1_floor_tie_blocked_row1024_20260620.certificates.csv`;
- accepted floor-tie policy:
  `working_data/l5_cap3_d1_floor_tie_accept_row1024_20260620.certificates.csv`.

Both ledgers have `96` rows, all with `endpoint_tie_hazard=1`,
`endpoint_tie_floor_certified=1`, and `cap_endpoint_floor_delta=0`.  Under
the conservative policy these remain `blocked_endpoint_tie`; under
`--accept-floor-certified-ties` they become `theorem_scope_candidate`, all
with `selector_certificate_status=no_selector_hit`.

The executable certificate check is
`tools/validate_l5_selector_certificates.py`.  It passes the conservative
ledger under default policy and the accepted ledger with
`--accept-floor-certified-ties`.  When the ledger contains D1 aggregate
fields, the validator now also treats the following as theorem-scope
requirements:

- `alpha_le_cap_floor=1`;
- `endpoint_floor_safe_all=1`;
- `endpoint_min_floor_residual>=0`.

The proof debt has therefore narrowed: D1 does not need strict rational cap
dominance for these records.  It needs the theorem-wide integer-floor
dominance statement

```math
\left\lfloor\widehat U_p\right\rfloor
\le
\left\lfloor V_j\right\rfloor
\qquad(V_j\in\mathcal U_p),
```

plus $\alpha_p\le\lfloor\widehat U_p\rfloor$, after routed finite/front and
fixed-damage cells have been removed.  A stricter rational endpoint statement
is sufficient but not necessary for Cap-3, whose interval is integer-valued.

External D1 floor-tie review:

- output: `working_data/tnh_gen_d1_floor_tie_review_gpt55_20260620.md`
- trace: `667b4497ae1f488e95086d641feec578`

The review recommends replacing informal "cap dominance, ties allowed" prose
by a D1-Floor Endpoint Lemma.  Put

```math
m_p=\left\lfloor\widehat U_p\right\rfloor.
```

If $\widehat U_p\in\mathcal U_p$, every competing endpoint
$V_{p,j}=N_{p,j}/Q_{p,j}$ has

```math
V_{p,j}\ge m_p
\quad\Longleftrightarrow\quad
N_{p,j}-m_pQ_{p,j}\ge0,
```

and $\alpha_p\le m_p$, then

```math
\beta_p=\left\lfloor U_p^*\right\rfloor=m_p
=\left\lfloor\widehat U_p\right\rfloor.
```

This also gives the adjacent cap-blocker corollary

```math
m_p+1>\widehat U_p.
```

The caution is downstream: floor-certified ties prove the integer endpoint,
not that the cap is the true rational minimizer.  Any D3/L5B use of
"upper-contact" must be audited as one of: needs only the integer endpoint,
needs the adjacent cap blocker, or needs raw rational dominance.  Only the
last category would require strengthening D1 or restating the branch with
$U_p^*$.

Next exact audit target: emit the full endpoint list for accepted floor-tie
rows, including each competing numerator/denominator, residual
$N_{p,j}-m_pQ_{p,j}$, raw comparison with the cap endpoint, true-min source,
cap remainder, and $\alpha_p\le m_p$ flag.

**Selected-record endpoint-list audit, 2026-06-20.**  The full endpoint audit
was implemented as `--endpoint-audits-csv`.  For the accepted floor-tie
row `(1024,646)`, `B=24`, `C=8` prefix panel:

- report:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.md`
- certificate CSV:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.certificates.csv`
- endpoint audit CSV:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv`
- log:
  `working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.log`

The endpoint audit has `5480` upper-endpoint rows across the `96` frontier
records.  Results:

- `floor_safe=1` for all `5480` endpoints;
- `alpha_le_cap_floor=1` for all `5480` endpoint rows;
- `raw_under_cap=0`;
- true-min rows are exactly `cap:p151` and `order:p151:t663`, one each per
  record (`192` rows total);
- selected upper-source rows are the same two sources;
- the row-level true-min source is always `cap:p151;order:p151:t663`.

Thus, on this selected frontier, the previous cap/order blocker is not merely
a floor-preserving undercut.  It is an exact rational tie between the cap
endpoint and the order endpoint, and every other upper endpoint is rationally
above the cap.  This is still selected-record evidence, not the theorem-wide
D1 proof, but it removes the local obstruction and gives the precise residual
shape needed for the general lemma.

The full audit is now executable:

```bash
uv run python tools/validate_l5_selector_certificates.py \
  working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.certificates.csv \
  --accept-floor-certified-ties \
  --endpoint-audit-csv \
  working_data/l5_cap3_d1_endpoint_audit_accept_row1024_20260620.endpoints.csv
```

This validates both the `96` row-level selector certificates and all `5480`
endpoint residual rows.  For each endpoint row it recomputes

```math
N_{p,j}-m_pQ_{p,j}
```

from the recorded numerator, denominator, and cap floor, and rejects any
negative or inconsistent residual.  The command currently reports `ok` on the
selected row1024 accepted-floor-tie audit.

The same validator now also enforces the D2 route contract when selector route
fields are present.  A theorem-scope selector hit must have exactly one
certified route among:

```text
finite_exception
fixed_centered_damage
l5b_upper_gate
```

and must not carry a missing-certificate reason.  A hit labeled
`unclassified_hit`, `missing_exception_id`, `missing_centered_margin`, or
`missing_l5b_certificate` is a failed D2 certificate.  Conversely, no-hit rows
may not carry exact selector routes.

The finite-exception, centered-damage, and L5B routes now have positive
certificate producers:

- `finite_exception` is certified by a finite bad-`t` rank/count id;
- `fixed_centered_damage` is certified by an exact positive rational margin
  $G_A^-(w)-C_{\mathrm{AB}}/n$.
- `l5b_upper_gate` is certified by an exact suffix-window record
  $(J,i_*,r_i,S_M,\gamma,\sigma)$ with either high endpoint
  $\gamma\ge0$ or low endpoint plus the adjacent local no-shield certificate
  and $\sigma>0$.

The validator checks the L5B suffix-window fields whenever they are present on
an `l5b_upper_gate` route.  This is still selected-record machinery: D2 remains
open until the proof shows that all theorem-scope $Q_b\in H_p$ hits are routed
to one of these exact certificate families.

## Sublemma L5-Cap-3: Dyadic Cap-Residue Gap

**Claim.**  For every theorem-branch cap endpoint cell supplied by
L5-Cap-1 and L5-Cap-2,

```math
0<W_p<2^L,
\qquad
1\le (Q_b-\beta_p)\bmod 2^L\le 2^L-W_p.
```

In singleton cap-above form, this is the sharper-looking comparison

```math
Q_b>\beta_p.
```

**Equivalent numerator form.**  Let

```math
A_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p.
```

Since $\beta_p=\lfloor N_p/A_p\rfloor$, for integer $Q_b$,

```math
Q_b-\beta_p
=
\left\lceil {A_pQ_b-N_p\over A_p}\right\rceil.
```

Thus the singleton cap-above inequality is equivalent to

```math
A_pQ_b-N_p>0.
```

This is the hard core.  It compares the dyadic low-prefix phase $Q_b$ with an
AB mechanical cap endpoint.

**Inputs.**

- L5-Cap-1 endpoint identification;
- low-prefix normal form for $Q_b$;
- suffix compatibility $Q_b\equiv r_2(s)\pmod {2^L}$;
- theorem hard-band hypotheses restricting the active cell.

**Proof obligation.**  Prove the sign and no-wrap/range room of

```math
P_p=A_pQ_b-N_p
```

from exact low-prefix/suffix algebra and AB active-cell structure, not by
generic rarity.  For the lifted progression version, prove the circular gap

```math
\delta_p=(Q_b-\beta_p)\bmod 2^L
```

lies outside the interval residue block with enough room for $W_p$.

**Current evidence.**

- rows `(89,56)` and `(145,91)`: `4,900 / 4,900` exact lifted exclusions;
- row `(1024,646)`: `39 / 39` exact active cap cells excluded, best
  $\log_2(\delta/W)=18.4409`;
- row `(4096,2584)`: `6 / 6` exact active cap cells excluded, best
  $\log_2(\delta/W)=22.3956`.

**Failure mode.**  An exact theorem-branch record with
$(Q_b+2^L\mathbb Z)\cap I_p\ne\emptyset$ would falsify this sublemma and push
the proof back to independent cap-fiber separation, one-cone overspend, or a
different active endpoint.

## Dependency Graph

```text
exact active-cell construction
        |
        v
L5-Cap-1: legal fiber normalization
        |
        v
L5-Cap-2: endpoint = floor(Uhat_p)
        |
        v
L5-Cap-3: dyadic cap-residue gap on the legal or lifted fiber
        |
        v
L5-main lift-zero hard branch closes
```

Fallbacks if L5-Cap-3 fails:

- prove independent cap-fiber separation for a forced second contact;
- prove one-cone overspend at the first positive child;
- build a one-dimensional Chvatal/Farkas certificate using the full active
  inequality system.

## Immediate Work Queue

1. Spike L5-Cap-2 in `lemma5-cap-residue-core-spike.md`.
2. Add exact endpoint audit fields to the high-row adversarial tool:
   $\widehat U_p$ floor, $\beta_p-\lfloor\widehat U_p\rfloor$, cap endpoint
   numerator/denominator, and circular margin divided by $W_p$.
3. Keep running bounded high-row adversarial searches, but judge them by
   whether they drive $\log_2(\delta/W)$ toward `0` or find actual active hits.
4. Ask reviewers to attack the three sublemmas independently; do not preload
   them with the current favored proof route unless they are reviewing that
   route.
