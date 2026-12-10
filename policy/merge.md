# Approval & merge (Rule 8)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 8 — Merge & squash procedure

**The agent NEVER decides to approve a PR on its own. A human must explicitly tell
the agent to approve a specific PR.** The agent's deliverable each cycle is the
updated `review-findings.md` (recommendations) + the ledger — committed and pushed —
and then it **stops**. An "Approve" / "Approve — ready" recommendation in that doc is
**decision support, not an instruction to act**: it tells the human reviewer the PR
looks ready, so they can read it and decide. No matter how ready a PR looks (our
change-request satisfied, an independent maintainer already approved, CI green), the
agent does **not** post the approval until a human says "approve #NNNN." This is the
single most important boundary in this policy — do not cross it.

**Approve ⇒ merge — they are one step.** This governs what happens *once a human has
told us to approve* a PR: we don't merely file the APPROVE review and walk away — we
approve **and** merge it as one action (preconditions permitting). Never
approve-and-leave; a human-directed approval we didn't merge is a bug. The merge is
still blocked by the cross-company COI gate: a **NextHop-authored PR with no approval
from a different company** must not be merged (nor approved-to-completion) — it stays
**Blocked (COI)** until a non-NextHop reviewer approves. A NextHop PR that **does**
have a cross-company approval merges like any other. (Everything else — CI not running
the test, etc. — is weighed by the human when they decide to approve; once they
instruct it, it merges.)

So: **the human decides to approve; the agent then executes approval + merge together**,
applying the rules below. (The mechanical hygiene actions — `conflict_ping`, `azp_run`,
`ci_fail_notify`, commit-message and title/description fixes — remain autonomous; they
only nudge authors and surface state, they never render a positive verdict.)

- **Preconditions (ALL required before the agent merges):**
  1. **Human-directed approval** — a human has explicitly told us to approve this
     PR (see the top of this rule), and `reviewDecision == APPROVED` (not a bot, and
     never the agent self-deciding). The agent only posts the APPROVE review on that
     instruction; approval is always a human decision.
  2. CI green (latest = PASS), `mergeable == MERGEABLE`, not a draft.
  3. **No open `misleading_flag`** and no unresolved blocking review on the PR
     (a misleading/unclear description means it isn't reviewable → don't merge).
  4. **Cross-company gate (conflict of interest):** if the PR **author is from
     our own company (NextHop)**, the approvals must include **at least one
     approval from a different company**. We **never** merge a NextHop-authored
     PR on NextHop-only approvals. Resolve affiliation per §8; NextHop = profile
     company "NextHop", a `-nexthop` login, or an `@nexthop.ai` email.
  5. Linked issues noted for close-on-merge (Rule 6).
  6. **Every other human participant has approved.** If anyone besides the PR
     author and us has engaged on the PR — a review of any state, an inline/line
     comment, or a top-level comment (bots excluded) — that person's **latest
     review must be APPROVED** before we merge. A reviewer who only commented has
     not signed off; a later APPROVE from someone else does not cover them. Until
     each one approves, the PR is **Blocked (awaiting <login>)**: ask them
     directly whether their concerns are resolved and whether they'll approve.
     We never merge over another participant's silence, and never because their
     comment "looks addressed" to us.
  7. **Not a chassis PR** (Rule 11) — those are never merged by us.
  8. **Ansible/topology changes carry their extra evidence** (Rule 10).
  The agent never merges on a third-party approval alone without these met; when
  in doubt, leave it for the human.
- **Finding a cross-company reviewer (for our own PRs).** When a NextHop-authored
  PR lacks a non-NextHop approval, don't just wait — proactively line up a
  suitable external reviewer: someone who has **previously contributed to / has
  approval rights in the same area** (the files/paths this PR touches). Request
  their review (add them as a reviewer or tag them in a comment), or surface the
  candidates to the human. `sweep.py --suggest-reviewers <PR>` lists candidates
  (recent non-NextHop contributors to the touched paths, with a best-effort
  write-access check). This keeps our own PRs honest and unblocks them legitimately.
- **Method — squash by default.** Use squash-merge for essentially everything.
  - **Exception → rebase-and-merge:** only when the PR is **large (>1000 lines
    total)** **and** its commits are **individually, independently auditable**
    (each a coherent, separately-reviewable change). Then rebase-and-merge to
    preserve those commits on a linear history. If it's big but the commits are
    messy/WIP, still squash. When unsure, squash.
- **Squash commit message:**
  - **Prefer the author's commit message.** If the PR's commit message is
    reasonable, use it (subject from the PR title or the commit headline; body
    from the author's commit body). Only rewrite it if it's inadequate
    (Rule 9) — keep it short and accurate, never fabricate.
  - **`Signed-off-by` is required (DCO-gated repo).** Ensure the message ends
    with `Signed-off-by: <Author Name> <author git-commit email>` taken from the
    PR commit author metadata (fall back to the GitHub display name only if the
    commit email is a `users.noreply` address). If the author's signoff is
    already present, keep it; don't duplicate.
  - **NEVER add a `Co-authored-by` line.** Strip any that GitHub would auto-add —
    **including `Co-authored-by: Copilot`/bot trailers on AI-authored commits.** When
    a commit is bot/AI-authored (author email is a Copilot/bot `users.noreply`), the
    PR author is the accountable human: drop the bot co-author line and carry the PR
    author's `Signed-off-by` (their commit email, or the GitHub `<id>+<login>@users.
    noreply.github.com` fallback if none). Note in the approval summary that the
    commit was AI-authored.
  - Do not invent test/verification claims.
- **Rebase case:** each preserved commit keeps its own message + signoff; we
  don't rewrite individual commit messages (if one is inadequate, that's a
  Rule 9 comment, not a block).
- **Approval summary comment (required whenever we approve).** When we approve a
  PR, post a short comment recording **how we reached that conclusion**, so the
  rationale is on the public record and others can see what our approval did (and
  didn't) rest on. Include:
  1. **PR type** — bug fix / feature / new test / test improvement / backport / doc.
  1b. **Backport branches** — for each `Request for <branch>` label, which we
     approved (flipped to `Approved for <branch>`) vs rejected, and why.
  2. **Did CI actually run the test and pass?** — the crucial item. If **yes**,
     say so and name the job/topology (e.g. "exercised on the t1-lag-vpp PR-gate
     job"). If CI does **not** exercise the test (Rule 4 field 9b — hardware-only,
     skipped topology, etc.), **say that explicitly** and state how we gained
     confidence instead (depth of code review, the author's hardware run, etc.).
  3. A one-line rationale (e.g. "simple None-guard bug fix", "adds isolated new
     test coverage") and any caveats.
  Keep it brief. This is what makes an approval auditable and stops a misleading
  green check from being mistaken for validation. (The summary lives on the PR;
  GitHub records the approval — no ledger entry needed.)
- **Backport branch labels — evaluate the request and flip it on approval.** SONiC
  uses `Request for <branch> branch` (backport requested) → `Approved for <branch>
  branch` (a maintainer OK'd it; the `mssonicbld` cherry-pick bot acts on the
  *Approved* labels at merge) or `Reject for <branch> branch`. **When we approve a
  PR, for each `Request for <branch>` label:**
  1. **Evaluate validity** — is `<branch>` an active/supported release branch, does
     the change actually apply there (the bug/code path exists; it's an appropriate
     bug/test fix for a stable branch, not a feature into a frozen one), and is the
     author's backport intent reasonable?
  2. **Valid →** add the matching `Approved for <branch> branch` label so the bot
     cherry-picks on merge. **Invalid →** add `Reject for <branch> branch` and say
     why (branch EOL, change doesn't apply, not backport-appropriate).
  3. Record the per-branch decisions in the approval summary comment.
  Don't approve a backport branch we haven't actually vetted. `sweep.py --branch-eval
  <PR>` lists the requested branches and the exact label names to apply;
  `gh pr edit <PR> --add-label '<label>'` applies them.
- **Remove from tracking once approved.** As soon as we approve a PR, it **drops
  out of `review-findings.md`** (the single human doc) — see §10. We don't keep
  stale "approved"/"merged" rows; the approval summary comment, GitHub's record, and
  git history preserve anything we'd ever need.
- **On merge:** run the close-on-merge step (Rule 6) for linked issues and
  record a `merge` ledger entry (detail = method + resulting commit/PR).
- **Tooling:** `sweep.py --merge <PR>` is dry-run by default (prints method +
  the exact squash message it would use); `--apply` executes after re-checking
  every precondition.
