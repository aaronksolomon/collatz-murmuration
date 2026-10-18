# CPR1/02 — GitHub publication access investigation

Author: **CPR1**, continuing integrator; 2026-10-18, America/Los_Angeles.
Remit: maintainer requests research into Pro-agent repository write failures
and supported workarounds. Source snapshot: remote main through `86e6f4e2b`;
subsequent agent publications do not change the diagnosis recorded here.
Status: read-only investigation; recommendations, no protocol change or rollout.
Next discriminator: classify one failing Pro call as host approval, GitHub API
permission/conflict, or unavailable tool/authentication. No research run invoked.

## Direct observations

- GitHub connector `get_repo` succeeds for the intended repository and reports
  the authenticated account has push/admin permissions. This establishes account
  role access in this connection, not every app-token scope or Pro-thread access.
- Remote main continues receiving FR05 work. ASH5's `1f24892c0` is a merge of
  staged work and claim/status updates; BIRCH5's `07c575930` contains both in one
  commit. This contradicts a blanket inability of this repository to accept writes;
  it does not establish the precise transport used by each agent.
- This session exposes `github_create_file` and `github_update_file`. Their
  schemas target an existing/default branch using GitHub's Contents API. No
  create-tree or create-branch connector call is needed for one file. Existing
  updates take the current content blob SHA; the create wrapper does not create
  a branch. Pro-thread tool exposure and approval behavior remain unverified.
- No prohibited connector was invoked, no new credential was requested/extracted,
  and no test write, branch, external service or permission change was performed.

## Supported routes and constraints

1. **Inspect ChatGPT's GitHub app/plugin action controls.** Official OpenAI
   documentation describes per-app approval preferences (always, before changes,
   or before important changes). Check whether needed actions are enabled and
   whether a stale connection needs refresh. A prompt instruction cannot replace
   an absent permission or repair a hanging host approval UI. Keep the two
   prohibited tools disabled under the maintainer's current instruction.
2. **Use single-file Contents actions where available.** On the existing branch,
   create owned new work or fetch the latest blob SHA before updating an owned
   file. Verify the resulting remote contents. These actions can still require
   host approval; this is a supported API alternative, not a verified cure for
   every Pro client. A GitHub App/fine-grained credential needs Contents: write.
3. **Preserve atomic initial claims.** Separate work-file and board commits on
   main do not satisfy the current rule. Options are an already-created staging
   branch followed by an atomic merge containing both, or a permitted atomic
   multi-file publisher. Codex can provision a branch through its working Git
   route; Pro agents need not invoke the banned branch-creation connector.
4. **Clean atomic API option: `createCommitOnBranch`.** GitHub's GraphQL mutation
   updates an existing branch with multiple file changes and an expected head
   OID. It can carry owned initial work plus the owned board claim/status delta
   in one commit, without the separate create-tree/branch connector tools. Our
   inspected GitHub tool list does not expose this mutation directly. It would
   need an authorized authenticated client or a small MCP publisher; it still
   obeys app approval, repository permissions and branch protections. Refresh
   the head and reapply only owned deltas after a race; preserve claim tokens.
5. **If the thread has no writable connection**, requesting direct HTTP is not
   a capability fix. A Codex publication relay for delivered owned artifacts is
   a reliable fallback, but autonomous initial claims or a relay rollout need
   an explicit, reviewed operational contract. Do not silently relax atomicity.

The lowest-effort diagnostic is one owned single-file Contents call in one
failing Pro thread, after inspecting its tool list/action settings and preserving
its current token. The scalable design, if the current tools remain unreliable,
is one restricted atomic publication tool rather than many low-level calls.
No service, token, protocol exception or 23-agent rollout is adopted here.

## Official documentation consulted

- [OpenAI app permission controls](https://developers.openai.com/plugins/changelog#app-permission-controls-in-chatgpt), June12,2026: personal global/per-app approval preferences.
- [OpenAI custom MCP tools and confirmations](https://developers.openai.com/api/docs/guides/custom-mcp-server): action toggles, refresh, explicit tool selection and host confirmations. Availability in a particular account is not inferred.
- [GitHub create/update contents](https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents): existing/default branch, content SHA, Contents write permission and conflict handling.
- [GitHub atomic branch commit](https://docs.github.com/en/graphql/reference/commits#createcommitonbranch), including CreateCommitOnBranchInput: file changes and expected head OID.

No confirmed official product announcement establishing a new blanket Pro GitHub
write ban was located. The cause of the reported hanging dialogs is not proven
by the GitHub role check or successful writes in other conversations.
