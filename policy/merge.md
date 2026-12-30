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
approve **and** merge it as one action, **provided every precondition below
(1–8) holds**. Those are hard gates: COI (4), every other participant approved (6),
not a chassis PR (7), Ansible evidence (8), plus green CI, mergeable and not draft.
If any gate blocks, the PR is **merge-pending**. It stays in `review-findings.md`
with its blockers listed, and the sweep retries the merge every cycle until the
gates clear. Merge-pending is the correct state, not a bug: **never weaken, bypass
or "satisfy by judgment" a gate to avoid leaving an approval unmerged.** That
means never passing `--topology-validated` without the evidence recorded, and never
deciding a participant's comment "looks addressed". Chassis PRs are the exception:
there, approval is the whole job and the merge is the chassis team's (Rule 11).
(Softer concerns, like CI not running the test, are weighed by the human when they
decide to approve. Once they instruct it and the gates hold, it merges.)

So: **the human decides to approve; the agent then executes approval + merge together**,
applying the rules below. (The mechanical hygiene actions — `conflict_ping`, `azp_run`, `easycla_run`, `cla_fail_notify`,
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
     Record the ask as `participant_ask` (detail = logins + head SHA). Ask **once
     per participant per head SHA**; a new push may justify one new ask. It's a
     hand-off: the PR returns to us when they respond.
     We never merge over another participant's silence, and never because their
     comment "looks addressed" to us.
     **An approval GitHub dismissed on a push still counts** when the PR's own
     diff (its added and removed lines against the merge base) is the same at
     the head as at the approved commit, e.g. the author only merged master in.
     Only an automatic dismissal qualifies; one dismissed by hand with a message
     doesn't (Brad, 2026-12-15, #28600). `sweep.py` checks this.
     **A comment after approving also blocks.** If a participant comments
     (top-level, inline, or a COMMENTED review) **more than 15 minutes after**
     their latest APPROVED review, the gate blocks until a **human** reads it and clears it with
     `sweep.py --merge <PR> --participant-ok <login>` (logged as
     `participant_cleared`; a later comment blocks again). The agent never
     clears it on its own judgment. Comments within 15 minutes of the approval
     belong to it ("LGTM", "retriggered CI") and don't block (Brad, 2026-12-15,
     #28600).
     **The same human clear covers a participant who never approved** when
     their comments aren't review concerns, e.g. only a backport request
     (Brad, 2026-12-15, #29330). The agent surfaces the case; only a human
     clears it.
  7. **Not a chassis PR** (Rule 11) — those are never merged by us.
  8. **Ansible/topology changes carry their extra evidence** (Rule 10).
  9. **Required checks pass on the head.** master's merge queue also waits on
     `EasyCLA` and `Semgrep` (`REQUIRED_CHECKS` in `sweep.py`). Both became required
     after many open PRs were pushed, so an old head has no result for them. CI
     looks green, approvals are in, and the PR still sits BLOCKED. See *Merge
     queue: check, fix, merge* below.
  The agent never merges on a third-party approval alone without these met; when
  in doubt, leave it for the human.
- **Merge queue: check, fix, merge.** master merges only through the merge
  queue. The REST merge returns 405; `sweep.py --merge <PR> --apply` then runs
  `gh pr merge --squash --match-head-commit <sha>`, which queues the PR when
  GitHub sees it as mergeable. If GitHub still sees a gate, the same command only
  turns on auto-merge and the PR waits (BLOCKED). Steps:
  1. **Check.** `sweep.py --merge <PR>` (dry run) lists every unmet gate,
     including required checks with no SUCCESS on the head. Confirm with
     `gh pr view <PR> --json mergeStateStatus,statusCheckRollup` and the queue
     (GraphQL `repository.mergeQueue(branch:"master").entries`, or
     `pullRequest.isInMergeQueue`).
  2. **Fix, by cause:**

     | Cause | Fix | Who |
     |---|---|---|
     | `EasyCLA` missing on the head | Comment `/easycla`; the check reports in about a minute. Ledger `easycla_run`, once per head. Every sweep posts it on every PR in our queue (§1: review requested or `triage-Nexthop`; `sweep.py --cla-notify --apply`), and `--merge --apply` does too. Skipped when another required check is also missing: the rebase ask goes out alone and EasyCLA runs on the new head (Brad, 2026-12-22). | Agent, autonomous (every sweep: Brad, 2026-12-21) |
     | `EasyCLA` FAILURE | The author hasn't signed the CLA. Ask them once per PR to sign and comment `/easycla` (ledger `cla_fail_notify`; `sweep.py --cla-notify [PR ...] --apply`, the whole queue when none given, never a PR outside it; skips automation accounts). They fix it. | Agent asks, autonomous; author signs |
     | `Semgrep` (or another required check) missing on the head | No comment re-runs it, and the old run can't be re-run once GitHub has expired it; only a new head starts it. Ask the author once per head to rebase onto master and push (ledger `rebase_ask`; `sweep.py --cla-notify`, run every sweep). Skip drafts, and conflicting PRs, which Rule 1 already asks to rebase. Brad may instead update the branch himself; either push dismisses approvals. | Agent asks, autonomous (Brad, 2026-12-21); re-approve once CI passes |
     | Required check still missing after a new head, and the PR is from a fork | GitHub holds Actions workflows (Semgrep, CodeQL) on fork PRs at `action_required` until a maintainer approves the run. Check `gh api "repos/sonic-net/sonic-mgmt/actions/runs?head_sha=<sha>"`. Confirm the diff touches nothing under `.github/`, then approve each held run (`POST .../actions/runs/<id>/approve`). Ledger `workflow_approve`. | Autonomous when the diff leaves `.github/` alone (Brad, 2026-12-30); otherwise Brad checks the diff and approves |
     | Head moved, approvals dismissed | Re-review the new head; re-approve only on Brad's instruction. | Brad |
     | Other Rule 8 gate | As that gate says. | As that gate says |

  3. **Merge.** Re-run `sweep.py --merge <PR> --apply` once the checks pass.
     Always enqueue through `sweep.py --merge`, never a raw `gh pr merge`: the
     tool re-checks every Rule 8 gate, including chassis (Rule 11), and a raw
     call skips them. Before enqueueing, check the ledger for a
     `chassis_handoff` or `smartswitch_handoff` on the PR. A
     PR that already has auto-merge on enters the queue by itself when the last
     check passes. One without auto-merge (or still not queued) needs the
     re-run. Confirm it shows in the queue; it is not "merging" until it does.
  4. **After it lands,** run `sweep.py --close-issues <PR>`.

  Qualified-approval coverage (the mssonicbld comment) is **not** a merge gate:
  #29580 merged on our approval alone. Don't wait on it.

- **Approve only, no merge.** When Brad says "approve but don't merge #N", record
  a `merge_hold` ledger entry with the approval. Every merge path, including the
  sweep's merge-pending retry, checks it and refuses. A note in the approval's
  detail text is not enough.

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
    noreply.github.com` fallback if none). Note in the brief that the commit was
    AI-authored.
  - Do not invent test/verification claims.
- **Rebase case:** each preserved commit keeps its own message + signoff; we
  don't rewrite individual commit messages (if one is inadequate, that's a
  Rule 9 comment, not a block).
- **Approvals are bare (Brad, 2026-12-15).** When Brad tells us to approve, post
  a plain GitHub APPROVE review with an empty body: no brb identity line, no
  summary, no rationale. A bot-style write-up on an approval makes it look like
  no human looked at the PR. The reasoning (PR type, whether CI ran the test, how
  we gained confidence, caveats) stays in the brief and `review-findings.md`; the
  brb review rounds before approval are the public record of what was checked.
- **Backport branch labels are the release managers' call — NEVER touch them.**
  SONiC tracks backports with `Request for <branch> branch` →
  `Approved for <branch> branch` / `Reject for <branch> branch` labels (the
  `mssonicbld` bot cherry-picks on the *Approved* ones at merge). Deciding which
  branches a change goes to belongs to the **release managers**, not to us. So we
  **never add, remove or change** an `Approved for …`, `Reject for …` or
  `Request for …` label, on any PR, for any reason: not on approval, not on
  merge, not because the author asked us to, and not when the backport looks
  obviously right. If an author asks us to approve a backport, point them to
  the release managers. Our only input is a one-line applicability note in a brb
  review, and only when the review actually found a problem. `sweep.py --branch-eval <PR>` lists the requested branches for that
  note. It never applies labels.
- **Remove from tracking once approved.** As soon as we approve a PR, it **drops
  out of `review-findings.md`** (the single human doc) — see §10. We don't keep
  stale "approved"/"merged" rows; GitHub's record, the ledger and
  git history preserve anything we'd ever need.
- **On merge:** run the close-on-merge step (Rule 6) for linked issues and
  record a `merge` ledger entry (detail = method + resulting commit/PR).
- **Tooling:** `sweep.py --merge <PR>` is dry-run by default (prints method +
  the exact squash message it would use); `--apply` executes after re-checking
  every precondition.
