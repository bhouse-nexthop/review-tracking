# Action ledger (§3)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

## 3. The action ledger (context-awareness)

Every action is appended to `<repo>/actions.jsonl`, one JSON object per line:

```json
{"pr": 24416, "action": "conflict_ping", "date": "2026-06-10", "detail": "<comment url>"}
{"pr": 24802, "action": "azp_run",       "date": "2026-06-10", "detail": "<comment url>"}
{"pr": 25012, "action": "deep_review",   "date": "2026-06-10", "detail": "review-findings-2026-06-10.md"}
{"pr": 21144, "action": "ci_fail_notify","date": "2026-06-24", "detail": "<comment url>"}
```

Action types: `conflict_ping`, `azp_run`, `easycla_run` (`/easycla` re-trigger), `branch_update` (update-branch from master on Brad's instruction), `cla_fail_notify` (ask the author to sign the CLA, once per PR), `rebase_ask` (ask the author to rebase because a required check never ran on the head, once per head; not a hand-off, but an Approve recommendation stays off the findings page while the check is missing, see artifacts.md § Findings-inclusion rule), `workflow_approve` (approve a fork PR's held Actions runs on the head when the diff leaves `.github/` alone; once per head), `workflow_held` (a held run whose diff touches `.github/`, or whose file list couldn't be read; no comment, listed for Brad; once per head), `merge_hold` (approve only, never merge, on Brad's instruction), `ci_fail_notify`, `deep_review`,
`escalate`, `issue_close`, `misleading_flag`, `commit_msg_notice`, `merge`,
`changes_requested`, `evidence_request`, `opinion_request`, `participant_ask` /
`participant_cleared` (Rule 8 precondition 6), `chassis_handoff` / `chassis_override` (Rule 11), `smartswitch_handoff` (Rule 11b), `pr_close` (closing a PR on Brad's explicit instruction only),
`backport_route` (Rule 12), `ci_infra_hold` (infra CI failure held, no author
notice; nudges.md), `review_comment` (a posted non-blocking brb review;
not a hand-off), `correction` (a posted note retracting an earlier bot
comment that was wrong, e.g. a `ci_fail_notify` on an infra failure; not a
hand-off), `review_dismissed` (our own earlier Request changes review, dismissed
when a later brb round posts as COMMENT; not a hand-off). (Approval is recorded
on GitHub, not the ledger.) The "handed-off" subset — `changes_requested`,
`evidence_request`, `opinion_request`, `conflict_ping`, `azp_run`, `ci_fail_notify`,
`escalate`, `merge`, `participant_ask` — removes a PR from `review-findings.md` until the author
responds (§10).

**What gets logged — the principle:** log an action **only if its triggering
condition persists after we act**, so the ledger can stop us repeating it.
Conflicts, stale/failing CI, weak commit messages, and misleading descriptions
all persist until the author (or a merge) resolves them — so those actions are
logged. A **title/description rewrite removes its own trigger** (the title is now
adequate; the next scan won't re-flag it), so it is **not** logged — tracking it
would only add noise. If an author later regresses a title we fixed, the next
scan simply catches it again and we re-fix — no ledger needed.

**Golden rule — check the ledger before acting.** No rule fires for a PR if an
equivalent action already exists for the current episode. This is what stops
repeated pings and repeated `/azp run`. Concretely:

- **`conflict_ping`** — only if the PR is conflicting *and* there is no
  `conflict_ping` since the PR last entered the conflicting state. If it was
  pinged, conflicts persist, and the author has been silent past the
  **escalation window (14 days)**, do **not** re-ping — emit `escalate`
  (surface to the human) instead.
- **`azp_run`** — only if no `azp_run` exists whose date is *after* the current
  Last-CI timestamp. I.e. re-run only once per CI episode: if we already
  triggered a run and a new run has since completed, that episode is closed.
- **`ci_fail_notify`** — only once per failing CI episode (keyed off the
  failing run's `completedAt`); re-notify only when a *newer* failing run
  appears.
- **`deep_review`** — only if the PR has had no `deep_review`, **or** the PR
  head SHA changed since the last review (substantive new commits warrant a
  re-review). Trivial rebases don't.
- **`issue_close`** — only after the PR is merged, only for issues that won't
  auto-close (see Rule 6), and only once per (PR, issue) pair.
