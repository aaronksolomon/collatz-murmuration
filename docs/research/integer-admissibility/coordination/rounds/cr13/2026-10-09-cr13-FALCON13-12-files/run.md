# CR13 FALCON13/12 — bounded height-entropy adversarial numerical prerecord

- Date: 2026-10-09 America/Los_Angeles; agent FALCON13. Authorized active CR13 round; bounded mathematical verification only, not a Collatz cycle search.
- Frozen source CR13 r3; analytic candidates are independent of the results of this check. Source prior ORCA13-SP6.v1 and FALCON13-UNI1.v1. Python 3 stdlib, exact integers and \`math\` logs, no installs/network/models/background tasks.
- **Hypothesis to falsify:** The actual integer/basin class \(a\ge3,\eta=n-u\log_23\ge1/u\) can use \(M<u^2\) and \(\beta<3/(5a)\). For \(G(x)=(1+x)\ln(1+x)-x\ln x\), \(A=2/\ln3,\lambda=\ln2/\ln3,\rho=3/5,\ S=A+\lambda av\), define \(F_a(v)=S G(\rho/a+v/S)\). On \(0\le v\le1/(500\ln(a+1))\), propose \(F_a(v)<1\) uniformly in \(a\ge3\), with an independent analytic proof using \(F_a(0)<197/200\) and \(F'_a(v)<5.2\ln(a+1)\).
- **Checks/command:** one local Python 3 program, independent integer inequality \`2**480 * 3**283 < 5**400\`; and deterministic fixed grid of \(3\le a\le10000\) (all integers), \(v\in\{0,v_{\max}/2,v_{\max}\}\) evaluating \(F_a(v)\), derivative and strict margin. Total at most 30,000 double-precision function pairs, 10000 integers, under 5 seconds typical; stop and record any violation. This is *finite calibration*, not an infinite-range proof. No long searches, numerical Collatz trajectories or external jobs.
- **Falsifiers:** failure of the exact integer inequality, \(F_a(v)\ge1\) at a tested pair or \(F'_a(v)\ge5.2\ln(a+1)\); record smallest tested \((a,v)\) and details. If all pass, report maximum with argmax and remind that the uniform proof remains symbolic, not established by this run.
- **Future middle-attachment checks:** none authorized or executed by this prerecord. A separate exact generator/command must be preregistered before any AB1 integer-trajectory enumeration or completion scan.

## Execution result

Pending. This file records the question and finite domain **before** code execution.
