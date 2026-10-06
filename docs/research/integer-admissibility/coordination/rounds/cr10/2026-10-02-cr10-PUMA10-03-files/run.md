# PUMA10/03 R1 — early-defect bounded-height check

Owner: PUMA10; same token as /01. Registered before this new research execution. Independent of E1. This is a separate bounded run, not an expansion or repeat of R0.

Purpose: falsify the analytic strengthening in progress after PUMA10/02 M2. In even rows n=2d,u=2r+1, take a coprime base (d,r) only where available; base legality itself does not require coprimality. Require 3/2<d/r<5/3. Define base heights H_h(t)=1 for 4<=t<=h and 0 otherwise, h=3,...,r-1, including terminal zero. Decode v_h by j_t=floor(dt/r)-H_h(t). Each v_h starts 110. Change bit 2 of its first copy to one and append the unchanged second copy, giving W_h. All words should be canonical legal profiles on the common global row, with height <=4. Complete indexed windows of lengths d and n should agree for every h. h=r-1 is the parent and h=3 the maximal removal.

Set A=3^r,B=2^d,D=B^2-3A^2,beta_h=rho(v_h). Intended formulas:

rho(W_h)=beta_h(A+B)+14 A^2/9;

9(B-A)rho(W_h)=9 beta_h D+2 A^2[9 beta_h+7(B-A)].

Consecutive members should differ by a unit mass modulo D. The macro removal should have depth one in 2(r-4) columns and exact mass W satisfying 24W >= (r-4)A^2. All full-D phases should be distinct when D exceeds the base numerator span. Nonintegrality is asserted only when 0<9 beta_h+7(B-A)<D has been checked (or later proved analytically), not from a conjectured absence of cycles.

Run limits: one local CPU process; Python standard library; no network/dependencies/services/paid calls; 35 CPU seconds; <=100,000 candidate records; n<=2,000; exact exponent products n*u<=400,000 bits/order-of-exponent budget; output<=200KB. Stop on the first failed assertion or limit. No enlarged rerun is authorized.

Search grid: odd u=25,...,401; set n to the least even integer strictly above u log_2(3), selected using 90-digit Decimal arithmetic and then verified by exact 2^n>3^u. Keep gcd(n,u)=1, 3/2<d/r<5/3 and the candidate condition u log(Lambda)<6 log2. Verify the last condition by the exact integer inequality 2^(n*u)<64*3^(u*u), not by trusting Decimal rounding. Check every h for each retained row; one word/h is one candidate record. At most 189 row candidates and fewer than 40,000 word records.

Outputs: compact JSON rows, primitive word hashes, exact gcd/mass/support checks, rational criticality bounds and the source code. No state-slot realization, exact product, original-orbit population, positive-zero or minimal-zero premise is supplied. Passing checks support finite formulas only; the all-scale even/odd approximation lemma and polynomial nonintegrality argument require a separate written proof. A failure must be retained and repaired in a new revision rather than concealed.
