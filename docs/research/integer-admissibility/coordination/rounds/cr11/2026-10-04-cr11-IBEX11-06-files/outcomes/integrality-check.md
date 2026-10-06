# Exact integer-admissibility check for the largest FGC control

Object:
\[
(u,k,A,z,n)=(998,369,259,628,1626),
\]
gap word \(1^{259}0^{369}1^{369}0\).

Using the full odd-step affine numerator
\[
\rho_0=\sum_{j=0}^{997}3^{997-j}2^{E_j}
\]
and
\[
D=2^{1626}-3^{998},
\]
the exact standard-library checker returns:

- \(\operatorname{bitlength}(D)=1626\);
- \(\operatorname{bitlength}(\rho_0)=1691\);
- \(\gcd(D,\rho_0)=1\);
- reduced denominator \(D/\gcd(D,\rho_0)=D\);
- \(D\nmid\rho_0\).

Therefore the largest word-level all-coprime control is **maximally nonintegral
with respect to the scalar cycle criterion**: no determinant cancellation
occurs at the chosen root. By CC-R5 it is not an integer Collatz cycle.

This identifies the exact first missing target predicate in this control:
integer admissibility \(D\mid\rho\) (and consequently the actual integer-state
placement structure derived from it), not cyclic word closure or long-factor
complexity.
