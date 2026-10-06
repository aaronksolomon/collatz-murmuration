# P2 conditional ancestry and certificate cost

Date: 2026-09-13. Preregistered before launch; laboratory 05 P2.

Reuse all saved H1-01 uniform roots, H2-01 long-run roots and H4-01 weight
panel inputs. Deduplicate within each panel. For each root report membership
in completed P0 libraries of lengths $4,8,12,16,20,24$; retain the concrete
selected map. The uniform panel estimates coverage conditional on $\mathscr S_{75}$;
the structured and stratified panels are separate controls, not pooled estimates.

Iterate the cutoff-24 map to a primitive representative with strictly decreasing
roots, at most 512 links. Verify every mapped word by actual forward steps.
Replay each distinct representative to its first lower-barrier failure or
1000 on the named large-row slope. Check inherited 75-bit legality. If its
failure is observed, verify the source/target failure-depth inequality after
subtracting the accumulated ancestry length. Never infer exclusion from
representative nonperiodicity or divisibility by three.

Persist full chains and representative states/observed parity, including roots
outside the original sample. Report coverage and primitive-target frequency,
representative overlap, chain length, failure-depth shifts, and unresolved
representatives separately. Sample representative distinctness does not estimate
global representative cardinality. Record screened-target counts separately;
representatives divisible by three remain available.

Limits: 180 seconds globally; input panels fixed, no new random roots; 512
ancestry links/root, 1000 trajectory steps/representative. Preserve capped
chains and do not call them primitive. Flush each input before scoring, each
chain and representative before the next input; progress every 256 inputs and
three-second heartbeat. P2 branches are in laboratory 05.

Launch: `screen -dmS dx-p2-01 /bin/zsh tools/run_dx_preimage_conditional.zsh`.
Output `working_data/direct_exclusion/DX-P2-01/`, sibling log; shared manifest.
