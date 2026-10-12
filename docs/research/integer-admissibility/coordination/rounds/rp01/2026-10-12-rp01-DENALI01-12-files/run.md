# DENALI01/12 — bounded original-root dyadic-prefix-compatible legal bridge pilot

- Identity: DENALI01; user-authorized RP01 resumed scope, 2026-10-12 America/Los_Angeles.
- **Preregistered before execution**; purpose is to distinguish existence of a legal *early-dyadic-prefix-compatible* original root from actual full-D integrality. Not a search for a Collatz countercycle.
- Sources: DENALI01/08 strict prefix failure, DENALI01/11 local temporal-edit spacing, FUJI01/06 fixed-prefix classes and EIGER01/05 integer phase budget.
- Planned standard-library command: `python3 rp01_prefix_seed_probe.py` (script archived in this folder with output).

## Frozen domain / selector

Exactly four finite coprime positive-D rows (n,u,z): (485,306,179), (1600,1009,591), (3197,2017,1180), (4757,3001,1756). For each compute exact mechanical rho and m_mech = rho_mech/D, define B0=least positive b with 2^b D>rho_mech. Enumerate all positive odd initial integers x in the exact range `3<=x<=min(4095,floor(m_mech))` with x≡3 mod4. At most 4*1024 candidates, no random searches.

For each x evaluate its **actual deterministic integer parity** at physical phases up to the first odd entrance with physical index >=B0 (at most 2B0+100 map steps, else mark nonactivation); derive complete odd-to-odd gaps g_t. Starting L_0=0, reconstruct L_{t+1}=L_t+a_t-g_t on this prefix and reject if negative or t>u/4, preserving first failed t. If feasible, extend immediately to L=0 at next temporal step and thereafter all zero. Require L_0=L_u=0, canonical legal g>=0, primitive coprime original parity word and exact first B0 parity bits identical to those from x.

Record per row: count searched and prefix feasible, smallest feasible seed and its first failed/retained times, root cylinder R_B0 and bound check, exact rho(L)%D separately, rooted loss fraction and full-word length/weight. Enumerate all seeds, but publish at most first three per row and counts. Do not automatically add gadgets: if a seed exists, an analytic follow-on can retain that fixed initial prefix while adding later spatially distributed dense nonunit gadgets, subject to a separate preregistration if computed.

## Resource constraints / branches

Python 3 standard library only, exact integer/Fraction, no external jobs, no installs or paid calls, <=4096 seeds and <=200 primitive parity steps/seed. Preserve script, raw summary, exact counters and first failed premise. Outcome options: (i) at least one legal genuinely cylinder-size-compatible initial root (not full-D), (ii) none within frozen seed window (a scoped negative, not uniform impossibility), (iii) invalid prefix reconstruction or unexpected full-D hit (audit immediately, do not infer cycle without independent proof).

No result in the experiment claims an integer cycle until *the full word* also satisfies D|rho, which is checked separately. Even a legal word matching the first B0 bits of an integer trajectory need not be integer admissible.
