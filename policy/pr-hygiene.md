# Title, description & commit-message hygiene (Rules 7, 9)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 7 — PR hygiene: fix woefully-inadequate titles/descriptions
Maintainers (`maintain`/`push` on the repo) **edit** a PR's title and/or
description when it is *woefully inadequate*, so the history is searchable and
future readers can understand what changed.

- **Scope:** applies to **all** assigned PRs regardless of CI/merge state — a
  conflicting or failing PR can still have a useless title. (This is *not*
  gated on Rule 4 eligibility.) Run the title/description check across the whole
  queue each sweep.
- **Trigger (be conservative — don't edit for the sake of editing):** only when
  clearly inadequate, e.g. a non-descriptive title (`Update variables`, `fix`,
  `changes`, a bare filename), an **empty/placeholder PR template** (no summary
  beyond `Fixes # (issue)`, all Approach sections blank), or a description that
  plainly doesn't reflect what the diff does. If the title/description is merely
  terse-but-clear, **leave it**.
- **Misleading ≠ inadequate — flag, do NOT rewrite.** A separate, more serious
  case: the title/description **claims something the diff does not actually do**
  (or contradicts the diff). We must **not** rewrite it — we don't know the real
  intent, and the discrepancy means **we cannot properly review the PR at all**.
  Instead post a comment flagging the specific discrepancy, ask the author to
  clarify/correct intent, record a `misleading_flag`, and treat the PR as **not
  reviewable / blocked** until resolved (it does not merge — see Rule 8). This is
  distinct from "inadequate": inadequate = unclear-but-consistent (we rewrite);
  misleading = actively wrong about what it does (we block and ask). The Rule 4
  "Matches description? = No" finding feeds directly into this.
- **How to edit (inadequate case only):**
  - Keep it **as short as possible** while accurately reflecting what the PR
    does — someone may reference it later. No padding.
  - **Follow the repo PR template** (Description/Summary, Type of change, Back
    port, Approach). Preserve the author's correct selections (e.g. an already-
    checked "Type of change"); fill only what's missing.
  - **Never fabricate** verification/test claims on the author's behalf — if how
    they tested is unknown, say so factually (e.g. "config-only change", "test
    plan only — no code"). Base the summary on the actual diff.
  - Leave an HTML-comment audit note in the body recording that a maintainer
    edited it and the original title.
- **Permission fallback:** editing title/body needs `maintain`/`push`. If we
  only have `triage`, do **not** edit — instead post a comment *suggesting* a
  better title/description and asking the author to apply it.
- **Author notice (required with every edit):** post one comment telling the
  author we updated the title/description, **with specifics** — which template
  sections were empty, or that the title was non-descriptive — and ask them to
  do better next time. **Tone: firm but professional**, never hostile or
  demeaning; these are public, attributed to us, and aimed at fellow OSS
  contributors. Community standing matters more than venting.
- **Idempotency:** **not logged** — the rewrite makes the title adequate, so the
  next scan won't re-flag it (see §3 "what gets logged"). The PR's own new
  title/body + the audit HTML-comment + the public author notice are the durable
  record; a ledger entry would just be noise. If the author regresses it, the
  next scan re-catches it.

### Rule 9 — Commit-message hygiene
Commit messages matter as much as the PR description — at squash time the commit
message is what we *prefer* for the permanent record, so encourage good ones.

- **When evaluated — at SWEEP time, not at merge.** The commit-message check and
  the author notice run as part of each sweep (sweep step 4c), the same way the
  title/description check does. The point is to tell the author **early** so they
  can fix it themselves (a quick amend/rebase) long before the PR is ready to
  merge — not to surprise them at merge time. Merge (Rule 8) never posts a commit
  notice; if a message is still inadequate at merge, we silently rewrite the
  squash message instead.
- **Sweep check:** each PR's commit message(s) for: (a) a reasonable, descriptive
  message (not `wip`, `fix`, `address comments`, `.`), and (b) a
  `Signed-off-by: Full Name <email>` trailer (DCO requires it anyway).
- **Inadequate (vague but not wrong) → comment, don't block.** Post a
  firm-professional comment stating the policy: squashable, reasonable commit
  messages with a `Signed-off-by` line, and **no `Co-authored-by`**. Do **not**
  hold the PR waiting for the author to amend — we can approve/merge and, if the
  message is inadequate, **rewrite the squash message at merge** (Rule 8),
  preferring the author's wording and adding their `Signed-off-by`.
- **Misleading (claims what the change doesn't do) → flag + block.** Same as the
  misleading case in Rule 7: record a `misleading_flag`, ask for clarification,
  and do not merge until resolved.
- Record a `commit_msg_notice` when we leave a policy comment (idempotent: once
  per PR unless the messages regress).
