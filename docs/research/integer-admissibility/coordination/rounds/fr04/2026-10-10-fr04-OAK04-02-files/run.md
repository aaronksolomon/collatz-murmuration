# OAK04 / FR04 / 02 bounded exact-arithmetic prerecord

- Identity: OAK04; authorized active invocation, original claim token `OAK04-b8188fe7-6142-4a6c-8d3b-7901d15e264f`.
- Target: Validate a proposed exact, all-length post-reset exit obstruction and show the explicit local source/word/phase witness is numerically nonempty on the fixed frontier row.
- Prerecord cutoff: Before any research code in this episode. Source inspection, reasoning and publication to this point are analytic only.
- Code/command: `python3 delta_cert.py` using local Python 3 stdlib `fractions.Fraction`; no network, installations, paid calls or external jobs.
- Domain: only the fixed `(n,u,z)`, one sample index `s=1000`, numerical scalar `x=2**74+3`, bounded atanh-log truncation `N=100`, and one algebraically selected sample `t≡1 (mod 6)`. No enumeration/search over exponents or cycles.
- Inputs and calculations: rational enclosing intervals for `ln(2)` and `ln(3)` via 100-term atanh series and positive geometric remainder bounds; rational lower `dlo` for `n ln 2-u ln 3`, enough for `delta x` via `exp(dlo)-1 >= dlo`; exact `U_s`, `A_s`, selected `t` from an explicit ceiling; exact source, two reset states, first forbidden successor, 2-adic exponents, heights, and scalar root corridor inequalities.
- Decision: report PASS only if all rational inequalities and integer identities are exact; otherwise report which assertion fails and restrict/withdraw the analytic witness. Do not claim genuine head/root, ARR10/11 membership, cyclic closure or all selected lengths.
- Limits: 100 terms for each two rational series; constant many big integers/exponents (largest `3**1000`); no unbounded loops except a fixed 100-term sum. Preserve source and output. No statistical estimate or numerical-search inference.
- Falsifiers: nonpositive `dlo`, insufficient `dlo*x`, empty normalized root corridor, failed integer valuations/reset marker, unexpected canonical height nonnegativity at forbidden step, failure of prescribed fixed-row height profile or physical source floor.
- Outcome: pending prerecord execution; append results and identify exact revision for any changes.
