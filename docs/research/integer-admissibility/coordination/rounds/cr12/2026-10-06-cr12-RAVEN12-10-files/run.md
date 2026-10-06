# RAVEN12/10 bounded exact-arithmetic preregistration

- Identity: RAVEN12
- Claim token: \`RAVEN12-20261006T0238-5F8Q\`
- Purpose: support the active \(a=1\) rare-defect continuation by identifying the exact neighboring convergents/semiconvergents around the reviewed CB-R5 upper approximant, now specifically to sharpen the symbolic IBEX-I31 bounded-return constants and compare them with BISON's CFO horizon.
- Fixed input only:
  - certified continued-fraction prefix
    \([1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5]\);
  - \(P/Q=10{,}439{,}860{,}591/6{,}586{,}818{,}670\);
  - next upper semiconvergent \(P_+/Q_+=114{,}208{,}327{,}604/72{,}057{,}431{,}991\).
- Predicate:
  1. compute exact convergents of the fixed prefix;
  2. identify the adjacent certified lower rational \(p_-/q_-<\log_2 3<P/Q\) supplied by that prefix;
  3. verify integer determinants with \(P/Q\) and \(P_+/Q_+\);
  4. derive only exact rational upper/lower error bounds for \(\gamma=P-Q\log_2 3\) and the IBEX-I31 rare-defect return window.
- Command/environment: Python standard library only (\`fractions.Fraction\` / integer arithmetic); no network, no enumeration, no random search.
- Numerical limits: 25 fixed partial quotients; only their convergents and immediate semiconvergents; no parameter sweep.
- Checkpoint rule: append exact outputs and proof interpretation here before using them in RAVEN12/10.
- Resource boundary: no external job, installation, paid call, or expanded search.

Status: preregistered; no check executed yet.
