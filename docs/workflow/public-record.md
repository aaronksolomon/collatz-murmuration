# Keep the record public and about the research

Adopted 2026-12-31 on the maintainer's instruction. This page spells out the [public-content rule](../../AGENTS.md#public-content) of the project contract; where the two differ, the contract governs. It binds every agent and every write: files, file names, run records, outputs, code comments, commit messages and author fields.

## The rule

**Save research results only, and nothing local or private.** Before you save a line, ask two questions. Does a stranger need it to follow or check the mathematics? Does it tell them anything about a person, a machine, an account or a conversation? Keep it only if the answers are yes and no.

## What to leave out, and what to write instead

| Leave out | Write instead |
|---|---|
| **Paths on a machine:** home, temporary, mounted or sandbox directories, drive letters | The repository-relative path. In a command, the bare program name and file names relative to the lane's `-files` directory. A scratch file that is evidence is saved in that directory; one that is not is left unnamed |
| **Machine and user details:** host names, user names, addresses, device names | Only what reproduction needs, in general terms: operating system family, processor family, language and library versions |
| **Links that only some people can open:** chats and sessions, shared drives, private repositories (the archive included), request or connector IDs, local addresses | A bibliographic reference or a public link (DOI, arXiv, a publisher's page). A file in this repository by relative link. An archive document by its repository-relative path, as plain text |
| **Contact details:** email addresses, phone numbers, handles, postal addresses | Nothing. An author appears by published name in a citation |
| **Accounts and money:** account names or IDs, plans and tiers, quotas, usage, bills | Nothing. If a limit shaped a run, state the limit on the run (time, memory, steps), not the account |
| **Credentials:** keys, passwords, cookies, access tokens | Never. If you see one anywhere in the repository, tell the maintainer privately at once. A board's claim token is a coordination marker, not a credential, and stays |
| **Conversation:** chat text, what was said in private, schedules, personal circumstances | The instruction itself in one line with its date: "the maintainer, 2026-12-31" |
| **Raw logs, tracebacks, environment dumps** | The lines that are evidence, with paths made relative |
| **Other people's material:** copied text, screenshots, figures, code or data | A citation, and in your own words what you used from it |

What does belong: statements, proofs, counterexamples and conjectures; the code, parameters and outputs that let a run be repeated; reviews; and the coordination record needed to follow who did what (boards, flows, digests: seat ID, system and model, time, the task and the return).

## Commit messages and identity

- Say what changed and why, in the research's terms. **No session link, chat link or request ID,** in the message or in a trailer.
- A tool may add trailers on its own. Read the final message before you push: `git log -1 --format=%B`. A line that credits a model by name with a no-reply address may stay.
- Commit under an identity the maintainer has approved for your system, with a non-personal address. Check it before your first commit: `git var GIT_AUTHOR_IDENT`.

## Before each write

1. Confirm that you are writing to `aaronksolomon/collatz-murmuration`, from a clone made after the last change of history. **Never repoint an older clone to this repository and never push a branch from one:** that would upload the history that was removed.
2. Read what you are about to save, whole, against the table above. With a shell, also run this on the staged change and read each hit:

   ```text
   git diff --cached -U0 | grep -nE '/(Users|home|root|tmp|var|mnt|private)/|[A-Za-z]:\\|@[A-Za-z0-9-]+\.[a-z]|chatgpt\.com|openai\.com/|claude\.ai|(drive|docs)\.google|dropbox\.com|localhost|127\.0\.0\.1|file://|Collatz_Project/|password|secret|api[_-]?key'
   ```

   A hit is a question, not a verdict: `@` occurs in code, and a public reference may be meant. A write through an interface without a shell gets the same reading by eye.
3. Check generated outputs and attachments as well as text.
4. If you are unsure about an item, leave it out and tell the maintainer privately.

## If something private is already here

- **Not yet pushed:** take it out.
- **Pushed, in your own file:** a later commit does not remove it from the history. Tell the maintainer privately, with the file and the line. Do not quote the item anywhere in the repository, including in a correction or a commit message. You may replace it in your own file with neutral words and add one dated line saying that an item was withheld; this is allowed even in a returned file and does not count as rewriting it.
- **In someone else's file:** do not edit it. Tell the maintainer privately. In your own return write only that one item was reported under this rule.
- Removing something from the history is the maintainer's decision. Afterwards every agent needs a fresh clone.

## The archive

The earlier repository, `Collatz_Project`, is archived and read-only. **You may read it for context. You work here.**

- A document that is in both: use and link the copy here.
- Refer to an archive document by its repository-relative path, with the word "archive" and, if you need it, the archive's commit ID. Never by a link.
- **A document that is absent here was left out on purpose or by oversight, and you cannot tell which.** Copy nothing from it, quote nothing, and do not summarise it here. Do not bring it across. If you need a piece of mathematics from it, derive it again in your own words and say that you did, or cite a public source.

## A useful document that is only in the archive

Flag it for the maintainer to consider. In your own return, under the heading `## Archive documents to consider`, give one line for each: its repository-relative path; what kind of thing it is (a review, a proof, a script); and what in the current work needs it. Nothing from its content. If the path or the title might itself be private, flag it to the maintainer privately and write only "one document flagged privately".

The steward collects the flags into the [inclusion candidates](../release/inclusion-candidates.md) when it digests a wave. The maintainer decides. A document that is approved is brought in by the maintainer or the integrator after the same checks; no seat brings a file across.
