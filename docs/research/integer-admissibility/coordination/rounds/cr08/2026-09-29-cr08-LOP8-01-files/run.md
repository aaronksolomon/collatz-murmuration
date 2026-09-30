# CR08 execution record

Owner: LOP8; [contribution](../2026-09-29-cr08-LOP8-01-work.md).
Created: 2026-09-29 08:33 -07:00. Status: shared analysis pool;
local CLI launch maintainer-verified; latest dispatch disposition below;
two CR08 Sol requests submitted: Sol01 rejected its effort value,
Sol02 completed successfully; delivered audit awaits independent mathematical
verification as recorded below.
This is the single preregistration/manifest for the CR08 external-call series.

## Domain, evidence and routing

Analytic research on the common positive coprime legal-bridge domain in
[CR08 direct](../cr08-direct.md), starting from baseline
`8b04fecf2bed281b9e354959fa9eb52bbe4325f3`. No API worker has numerical
execution or GitHub tools. There are no seeds or numerical enumeration phases.
Requested evidence is complete symbolic derivations, exact counterfamilies,
typed obstruction statements and exclusion coverage. All output is candidate
until independently reviewed. Favored/adverse/null and operational-failure
routing is specified in the direction's outcome tree.

## Resource limits

- Authorized maximum: 10 Sol calls and 2 Astra calls; literal max reasoning.
- Opening allocation: three Sol research calls. No automatic follow-up calls.
- Every paid submission, including a retry or smoke, counts toward its model
  ceiling. A pre-request failure is recorded separately and consumes no call.
- Explicit CLI option: `--no-max-tokens-limit`; registry maximum 128,000.
- Run-local conservative preflight ceilings: $4 per Sol, $10 per Astra;
  planned pilot at most $12, full authorized allocation at most $60 under
  these local ceilings. These are preflight upper bounds, not spending targets.
- The inspected registry gives, for 10,000 estimated input tokens, Sol $2.61
  and Astra $6.525 model-max preflight cost. Recompute for exact final inputs.
- Native retry behavior and provider timeouts must be checked before dispatch.
  Never silently resend a request with unknown completion/billing status.

## Interface preflight

Executable: `../tnh-scholar/.venv/bin/tnh-gen`.
Inspected tnh-scholar revision: `baaa218bd9ff94cae75030eb1ccfe50a0b342384`.
Exact requested IDs resolve to `gpt-5.6-sol` and `gpt-6-astra`.
Offline shaping passes `reasoning_effort=max`, `max_completion_tokens=128000`,
and omits unsupported temperature. No paid smoke has been submitted.
The CLI is a text-completion runner; its streaming flag is not implemented.
Use its JSONL status file plus an external heartbeat and detached `screen`
launcher. Record partial/failure honestly; reasoning text may be unavailable
until a provider response finishes.

## Inputs and review

Preparation in progress. The mathematical [context](context.md) is assembled
from canonical sections; role-specific final inputs and independent review
must be pinned before sending. Exact file hashes, character/word estimates,
selected source IDs and review disposition will be appended here.

## Runtime and outcomes

Not launched. Durable raw logs and responses will be local-only under
`working_data/cr08/`; reviewed relay copies and reproducible inputs belong in
the owned coordination artifacts. No raw output is implied to be available
through Git until explicitly published.

## Final preparation — 2026-09-29 08:42 -07:00

The run-local catalog now passes validation (`role: researcher` was required).
Credential presence was checked without printing values; the wrapper reads
only `OPENAI_API_KEY` from the current environment or sibling `.env`, disables
ambient dotenv loading, and uses the normal OpenAI endpoint. No key is saved
in tracked artifacts. No paid request has been sent at this checkpoint.

Native nested retries are disabled by a process-local shim, with an independent
transport guard allowing one completion POST per invocation. No sibling code
or shared configuration was edited. A connection failure is conservatively
charged once the transport journal reserves the request; receipt and
billing can remain unknown. Maximum read timeout is 3600 seconds, connect 10,
write 60, pool 10. This is not a wall-clock guarantee.

Runner: [code/run_call.py](code/run_call.py), SHA256
`1216622a7c1e03a7dc06dc39564b80e606169818cd828280c5abfec55f87c4c8`.
The [offline test](code/test_run_call.py) passed under the sibling interpreter:
success, 429, connection failure, empty content, preflight budget failure and
duplicate transport attempt. The first four submitted exactly one mocked
request, the budget failure zero; max effort/model maximum and credential
non-disclosure were checked. LOP8 independently reran the same two focused
tests successfully. No whole repository suite or numerical research ran.

| Input / worker | SHA256 | Size estimate |
|---|---|---|
| [sol01-input.md](sol01-input.md), CNS8 | `58ba36429529399ac800c89d0c1c7e4f5c6f4472d1f7b391924a0ccb7a63d531` | 74,326 characters; 7,914 whitespace words |
| [sol02-input.md](sol02-input.md), ADV8 | `4846556887cc96b115bcb25099d093d26773ea338a1533662b363de5ee8c2efa` | 74,431 characters; 7,918 whitespace words |
| [sol03-input.md](sol03-input.md), ARI8 | `2a75e35c850e1ad31e34f6a58e21bc4d0a85db6e1da33370afa12e13c7f32b52` | 74,256 characters; 7,881 whitespace words |

The shared context hash is
`d825f8c02cf2397d45c31071436b5383562c052e5a7feb977b514d42c65bb1e7`.
Its source-selection paragraph records exact IDs and inclusion scope. The
final assembled review belongs to [ARV8/01](../2026-09-29-cr08-ARV8-01-rev.md).
These are character/word counts, not tokenizer counts. The pricing registry
reports itself 99 days old; its preflight values are estimates, not verified
current billing. Actual returned usage and provider identities will be retained.

Detached command form (one call at a time allocated by the coordinator):

```bash
screen -dmS cr08_sol01 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-01-files/code/launch_call.zsh sol01 sol01-input.md gpt-5.6-sol
```

Use the corresponding `sol02`/`sol03` names for the other pilot invocations.
The wrapper runs the exact explicit-model/max/model-max CLI recorded above.
Startup logging: `working_data/cr08/launcher.log`. Each call owns a fresh
`working_data/cr08/calls/solNN/` directory with `stdout.log`, `stderr.log`,
`status.jsonl`, `requests.jsonl`, `output.md` and provider provenance when
produced. Both TNH and the wrapper emit four-second status heartbeats.
Inspect with `screen -ls` and the tail of each JSONL; terminal status, one
actual response and nonempty output establish workflow completion. A heartbeat
alone does not establish a successful call. Preserve all partials and failures.

## Launch decision — 2026-09-29 08:44 -07:00

ARV8 independently accepts all three final assembled inputs at the exact
link-repaired hashes above; its [final receipt](../2026-09-29-cr08-ARV8-01-rev.md#final-inputs)
governs readiness despite the preserved input's preparation-stage draft label.
LOP8 freezes the direction under the maintainer's explicit execution authority.
The first substantive Sol call doubles as the live interface test; the other
two are allocated only after early status inspection. No extra paid smoke.

## Approval-review block — 2026-09-29 08:47 -07:00

Preparation was published as commit
`1b4e0a7c719e08f02166dc071fbed9de7d071f54` on `origin/main`.
The automatic approval reviewer rejected the detached `sol01` launch before
process creation. Its stated reason was export of a private-repository research
packet to OpenAI without sufficiently specific payload/destination consent.
LOP8 checked that GitHub main contained the exact reviewed packet, confirmed
the repository is private, and retried the identical command with the user's
explicit named-model authorization and exact destination/payload description.
The reviewer again required explicit consent for that transfer. No alternate
execution path was attempted. The user was asked to approve CR08 research-input
transfer to `api.openai.com` within the previously authorized call ceiling.

No live worker started, no provider request was sent, no API usage or charge
was incurred, and no response artifact exists. Remaining allocation is still
10 Sol / 2 Astra. Offline mocked tests do not consume that allocation.
Do not dispatch dependent calls until the required transfer approval arrives.

## Tactical refinement R2 — 2026-09-29 08:50 -07:00

While transfer approval was pending, independent local source checks identified
a decisive pruning of the proposed heavy-family trigger. See
[ARV8/02](../2026-09-29-cr08-ARV8-02-rev.md) and the self-contained
[R2 addendum](pilot-r2-addendum.md): global mod-3 vacancy in the ordered sign
intervals already forces $F\ge h_*$ for $m_*\ge16$. This is a corollary
of existing machinery, not a new row exclusion. Heavy opposite-sign families
at lower density remain possible. The sharper opening attacks what typed
failure costs beyond this automatic baseline, with direct arithmetic protected.

Preserve all earlier frozen inputs. Only the following R2 inputs are selected
for actual dispatch, after their affected independent assembly review:

| Call | Selected revised input | SHA256 |
|---|---|---|
| sol01 / CNS8 | [sol01-input-r2.md](sol01-input-r2.md) | `893d4771c213086c2d294532dad89945537e33f595f2cc9c2b5e1a066758c64e` |
| sol02 / ADV8 | [sol02-input-r2.md](sol02-input-r2.md) | `6c61a8f279f53778d6b1fb3a8abf12bb67aa17ec41608d8a527dcd647f51e447` |
| sol03 / ARI8 | [sol03-input-r2.md](sol03-input-r2.md) | `6a02d3713c53d982c8ebc9509c37e5005e981dc9b89850a642bea1bf234d8ad6` |

These are respectively 78,533, 78,638 and 78,463 characters. They prepend
the R2 addendum to the unchanged reviewed base inputs. Updated launch form:

```bash
screen -dmS cr08_sol01 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-01-files/code/launch_call.zsh sol01 sol01-input-r2.md gpt-5.6-sol
```

As before, allocate the other two calls separately after the first live
interface check. Direction mission and resource ceilings are unchanged.

## Final readiness — 2026-09-29 08:53 -07:00

[INR8/01](../2026-09-29-cr08-INR8-01-rev.md) independently accepts the R2
corollary and all three exact revised assemblies, reusing ARV8/01 for the
unchanged base. INR8 did not coauthor this mathematics. No input changes
followed its reviewed hashes. Local links, control characters, math fences,
launch-shell syntax and scoped runner tests pass. The remaining blocker is
explicit user consent for the private-input transfer required by automatic
approval review. No worker is running; no call allocation has been consumed.

## Hybrid allocation amendment — 2026-09-29 13:56 -07:00

The maintainer proposes ten connected iteration-7 chat workers using one shared
pool and explicitly confirms **10 Sol plus up to 2 Astra**. This is the same
CR08 allocation, not an addition or reset. Provider submissions remain zero.
LOP8 alone owns dispatch and the coordinator board under the
[round-local amendment](../AGENTS.md). The
[hybrid brief](../2026-09-29-cr08-LOP8-02-prop.md) provides the worker loop.

Allocation is now driven by precise requests and findings from chat workers.
The prepared three-call R2 inputs remain immutable available material; their
earlier selected status is superseded and none is automatically scheduled.
A later request may reuse an unchanged input/review when it fits, or requires
a new reviewed self-contained input when its mathematics/selection changes.
Record each selected request, recipient, input identity, submission and return
here before treating any call as running or spent. One call may serve several
chat workers. Worker counts and provider-submission counts are distinct.

The existing private-payload transfer block remains unresolved. Confirming the
call ceiling is not recorded as that separate approval. No paid dispatch,
new research computation, background watcher or recurring job was started.

## Prelaunch contract repair — 2026-09-29 15:03 -07:00

The active [direct](../cr08-direct.md) owns the three-tier contract, replacing
the historical hybrid brief as onboarding. The maintainer specifies GPT-6
Astra / `ultra` for LOP8 at launch; actual session setting is to be recorded
at launch, not inferred from this selection. The tool-free API pool remains
ten Sol plus up to two Astra, all `max`, with zero provider submissions.
Chat and repo-connected Codex researchers occupy the same ten connected slots.
Start three alongside the active coordinator; expansion requires verified
claims, a substantive publication from each and an acknowledged peer handoff.
No researcher or API call is launched by this contract repair. The automatic
approval review's private-input transfer gate remains unresolved.

## Full-team launch option — 2026-09-29 15:50 -07:00

The maintainer explicitly asks to include `tnh-gen` and confirms that local
CLI launches have already been verified. LOP8 accepts this report; no repeat
launch check or paid smoke is needed. The [full-team receipt](../2026-09-29-cr08-LOP8-06-int.md)
includes this shared option within the same ten `gpt-5.6-sol` / two
`gpt-6-astra` ceiling, all at `max`, with `--no-max-tokens-limit`.
This is not an added allocation or an automatic selection of old pilot inputs.

Local executable availability and a particular outbound research payload's
authorization are distinct. The earlier automatic-review rejections concerned
the private packet transfer, not inability to start a CLI. Preserve that
history; the maintainer's local-launch confirmation is not a new provider
response or a verification that every future request avoids review. A selected
call must identify its exact reviewed input and destination, use the normal
execution path, and record any actual block. Do not route a denied transfer
through a different interface to bypass the denial.

No call is selected or submitted in this evaluation; the recorded CR08 count
remains zero and the full ten-Sol/two-Astra allocation remains available.
LOP8 will select high-value requests arising from the expanded team and reuse
unchanged input reviews only where the exact question and source selection fit.

## Sol01 audit preregistration — 2026-09-29 16:10 -07:00

The maintainer now explicitly authorizes LOP8 to execute `tnh-gen` runs as
warranted during active full-team coordination. Select one substantive call:
`sol01`, `gpt-5.6-sol`, reasoning `max`, `--no-max-tokens-limit`, registry
output maximum 128,000, run-local preflight ceiling $4. This consumes the
existing shared allocation only upon request reservation; no smoke or old
pilot input is scheduled. Historical transfer-review rejections remain
preserved above. Use the normal authorized path and record any actual denial.

Payload: [reviewed Sol01 audit input](../2026-09-29-cr08-LOP8-07-files/sol01-input.md),
SHA256 `fab5aeb2ada2ad14ee56f09f4efb96f52c35e0c454ee217531d2ad36585016ea`,
124,344 bytes / 124,210 characters, source cutoff
`abfec3573b581c87bd5d1bcce23d108e92baa48a`. The independent
[A1 assembly receipt](../2026-09-29-cr08-LOP8-07-files/reviews.md#a1--sol01-disconnected-assembly)
accepts these exact bytes. Destination:
`https://api.openai.com/v1/chat/completions`; no external tools or numerical
work are authorized. Retain the existing reviewed system catalog and runner.

Question/domain: adversarial audit of ORCA-SP0/R0 O4–O8 on the supplied
positive coprime large-row, conditional containment-minimal parent and
first-period transition-window hypotheses. Reconstruct support adjacency,
zero-gap forcing and first-disagreement typing; decide what survives zero
survivors/nonfiring and which exact premise is missing for exclusion. Scope
is analytic, not a numerical enumeration, so seeds/cases are inapplicable.
Later ORCA extensions are outside this frozen input.

Outcome tree: a sound useful restriction receives a candidate receipt and
independent proof check before reuse; a defect is relayed with its exact
premise/counterexample to ORCA/KITE; a correct but nonfiring result retains
that limitation and an exact next discriminator; null/empty/failed output
supplies no mathematical evidence. All outcomes are preserved, and none
triggers an automatic next call or retry.

Local token utility could not load its public tokenizer data in the restricted
environment and used its conservative character fallback: estimated 126,065
assembled input tokens, giving $3.190325 model-max preflight at the local
registry's configured rates. This is not a tokenizer measurement or current
billing claim. The existing registry is 99 days old; actual dispatch preflight
and returned usage govern the recorded outcome. The $4 ceiling remains fixed.

Detached command:

```bash
screen -dmS cr08_sol01 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-07-files/code/launch_sol01.zsh
```

The new launcher selects only the new input and reuses the existing guarded
runner (SHA256 `1216622a7c1e03a7dc06dc39564b80e606169818cd828280c5abfec55f87c4c8`),
Sol config (`26e24be4dd500f428d39880c52f0ac038b78d24a6c7e4f086f25d5cb08917750`)
and catalog (`e79d7f2c782f09faa3f6eb489610118c813c9d2b617cdfa1482ee326492cf338`).
Fresh output directory: `working_data/cr08/calls/sol01/`.
Preserve partials; inspect structured `requests.jsonl` and `status.jsonl` for
request count and completion. A launched process is not yet a submission.
No automatic retries; the existing one-request guard and timeouts apply.

Publish a durable compact attributed review receipt in coordination space and
preserve the full returned text as an owned artifact, linked to input and raw
hash. Keep private operational logs local. API agreement alone is not proof.
Pre-dispatch accounting: zero Sol / zero Astra submitted; ten Sol / two Astra
available. Exact launch disposition follows in an appended entry.

## Sol01 automatic-review rejection — 2026-09-29 16:17 -07:00

The exact detached command above was submitted to the normal execution tool
with the input hash, destination, model, effort and ceiling in its justification.
Automatic approval review rejected it before process creation: the non-public
research input requires specific input/destination consent, despite general
authorization for `tnh-gen` runs. No alternate execution path was attempted.
LOP8 asked the maintainer to approve this exact 124,344-byte Sol01 input and
the OpenAI completion endpoint, or keep this review local. Approval remains
pending. No provider request was reserved; counts remain zero Sol / zero Astra.
Local independent reviews and connected researchers continue unaffected.

## Exact transfer approval and Sol01 result — 2026-09-29 16:18 -07:00

The maintainer answered **"Approve this Sol01 input and destination"** to the
question naming the exact 124,344-byte input/hash, OpenAI completion endpoint,
model/effort and $4 ceiling. This resolves the preceding transfer-consent
block for that unchanged research packet. The same normal detached command
then launched successfully; no alternate route was used.

Durable local journal: `working_data/cr08/calls/sol01/requests.jsonl`.
Invocation started at `2026-09-29T23:18:47.544940+00:00`; one request was
reserved/sent at `23:18:49.512474+00:00`. Request body SHA256:
`4ae7e77508d77234f7d2afc3d6e00c52e6aa4ccec8fd3b7c9d7d7d79a1dc0641`.
Provider request ID: `req_b188b385e9d24c548cfb6ec6db67a9fa`.
The provider returned HTTP 400 at `23:18:50.977068+00:00`:
`reasoning_effort=max` is unsupported on this endpoint/model response;
advertised values were `none`, `low`, `medium`, `high`, `xhigh`.
The wrapper exited 3; no answer, response model identity or usage was returned.
This is an operational failure and supplies no mathematical evidence.
No charge is asserted either way from the absent usage field.

Conservative allocation accounting: **one Sol submitted, zero Astra;
nine Sol and two Astra remain.** Preserve the failed invocation and frozen
runner. There was no automatic retry.

## Selected compatibility retry — Sol02

LOP8 selects one corrective retry of the same approved audit/input/destination
using explicit `xhigh`, the highest effort advertised by the observed provider
error. This is a documented per-call interface compatibility exception to
the earlier literal `max` rule, not a change of model or research assignment.
The [official reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
describes model-dependent effort support; general documentation listing `max`
does not override the actual rejection seen on this request. No provider-wide
support conclusion or new model choice is inferred from that mismatch.

Use a new run-local runner/launcher and fresh `sol02` output directory.
Keep model-max 128,000 output, the $4 ceiling, one-request guard, no automatic
retry, existing Sol config/catalog and exact A1-reviewed input hash unchanged.
The current audit's destination/payload consent and CR08 allocation remain
in force; a second request will consume a second Sol slot. Final runner hash,
focused offline checks and command are recorded before dispatch below.

## Sol02 readiness — 2026-09-29

New [runner](../2026-09-29-cr08-LOP8-07-files/code/run_call.py) SHA256:
`3ea80eaa5d0de5d497dc9ee42406abdbfbe433b080e62b38c5fac5980a82cdab`.
[Launcher](../2026-09-29-cr08-LOP8-07-files/code/launch_sol02.zsh) SHA256:
`e5639739321f3e839f39b32f21cc19b446342474e2665d2dbab4dee88594761e`.
Input stays A1's exact approved `fab5aeb2...` hash, $4 Sol config and catalog
stay unchanged. The new runner binds explicit effort to CLI, request guard
and journal; all other reviewed controls are preserved.

The [offline tests](../2026-09-29-cr08-LOP8-07-files/code/test_run_call.py),
SHA256 `6027036da65ab185d2a8f054d85768fcac469db310c3b01d6249e8601ecef28e`,
pass three methods: both efforts across success/429/connection/empty/budget
outcomes, mismatched effort/model/endpoint/tools/token limit rejected before
transport, and duplicate submission blocked. Socket connections are forbidden
in these tests. LOP8 independently reran this focused test file successfully;
scoped Ruff and launcher syntax also pass. No paid smoke or full suite ran.

```bash
screen -dmS cr08_sol02 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-07-files/code/launch_sol02.zsh
```

The CLI passes `--model gpt-5.6-sol --reasoning xhigh --no-max-tokens-limit`.
Raw outputs belong in fresh `working_data/cr08/calls/sol02/`; no output from
Sol01 is overwritten. Inspect the structured journal for actual submission
and disposition; preserve and compactly relay any returned analysis.

Independent implementation review: `pilot_gate_audit` accepts the exact Sol02
runner/launcher hashes above, separately from author `ravn_pilot_review`.
The diff is confined to explicit selected effort, forwarding, transport equality
validation and journal attribution. Endpoint/model guards, no-retry policy,
fresh exclusive artifacts, fsynced request accounting, timeouts, heartbeat,
credential handling and model-max bounds are unchanged. The reviewer performed
no launch; LOP8 owns the independently rerun three-test result and dispatch.

## Sol02 running checkpoint — 2026-09-29 16:28 -07:00

Readiness was published on `main` in `bfbecb07`; the normal detached command
then launched with the existing exact-input consent. Invocation began at
`2026-09-29T23:27:16.028529+00:00`; its one request was reserved/sent at
`23:27:16.939375+00:00`. Requested model `gpt-5.6-sol`, effort `xhigh`,
maximum completion allowance 128,000. Request-body SHA256:
`6f3d11d9d6cf6f8b77729dd45bd7e61f8119637ef6bf48210b84d865374ff844`.
The input and runner hashes match readiness. Latest inspected event was a
heartbeat at `23:28:16.131839+00:00`; no terminal response or review exists yet.

Conservative count: **two Sol requests submitted, zero Astra;
eight Sol and two Astra remain.** Sol01 remains an operational failure;
Sol02 is pending. Do not infer mathematical success or billing from heartbeat.
Raw artifacts: `working_data/cr08/calls/sol02/`; detached session `cr08_sol02`.
There are no automatic retries or further selected calls.

Resume action: inspect this journal and status first. If terminal with a
nonempty answer, preserve exact answer bytes in the owned LOP8/07 artifacts,
record raw/output hashes and provider usage/identity, and create an attributed
compact receipt with independent review and scoped relay to ORCA/KITE.
If failed/empty, preserve the failure without mathematical conclusions;
allocate any next call explicitly. A response alone does not promote a claim.

## Sol02 completed and preserved — intake 2026-09-29 17:01 -07:00

The journal records HTTP 200 at `2026-09-29T23:32:29.859889+00:00`, followed
by exit code 0 at `23:32:29.883314+00:00`; elapsed 313.857 seconds.
Resolved model: `gpt-5.6-sol`; requested effort `xhigh`; finish reason `stop`.
Provider request ID `req_3325eaa7516b4636b88a3a9deb4178e1`;
response ID `chatcmpl-ETbWAuzvvru58UeIe6t8t7jxHjEpT`.
Reported usage: 42,002 prompt tokens, 22,484 completion tokens (17,407
reasoning), 64,486 total; zero cached-input tokens and 41,999 cache-write
tokens reported. These are provider usage, not an independently verified bill.

The nonempty output is preserved byte-for-byte as
[sol02-return.md](../2026-09-29-cr08-LOP8-07-files/sol02-return.md),
15,698 bytes, SHA256
`cca237b7fa2ede30e9d12946fefdc7ca3db970a6486f8c9c658496749d471b0b`.
The [compact A11 intake](../2026-09-29-cr08-LOP8-07-files/reviews.md#a11--sol02-audit-return-intake-independent-check-pending)
attributes its findings and keeps independent mathematical verification pending.
KITE7 receives that review assignment. Later ORCA claims were outside the input.

No API process from this call remains pending. Accounting is unchanged:
two Sol submissions (one rejected, one successful), zero Astra; **eight Sol
and two Astra remain**. No additional call or automatic retry is selected.

## Paid-call hold — 2026-09-29 17:32 -0700

Maintainer agrees to no further paid calls for the current work and offers
chat review capacity as needed. No new input selected or request dispatched.
Sol02's central audit corrections have now been independently checked by
KITE (A11 closure in the compact review record). Accounting unchanged:
two Sol submissions, zero Astra; eight Sol/two Astra remain, none pending.
Hold dispatch pending a new maintainer decision; the original allocation is
preserved, not consumed or enlarged by this hold.
