# Backport PRs (Rule 12)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 12 — A PR that doesn't target master goes straight to the release managers

A PR whose **base branch is not `master`/`main`** (a release branch such as
`202505` or `202511`) is a backport, and backports belong to that branch's
**release managers**, the GitHub team `sonic-net/release-manager-<branch>`.
We don't triage, review or merge it.

- **Trigger:** checked **first** in the decision order (`policy/sweep.md`), before
  conflicts, CI or review: any PR in our queue (requested-reviewer or
  `triage-Nexthop`) with `baseRefName` not in `master`/`main`.
- **Action (`backport_route`, once per PR, idempotent via the ledger):**
  1. Request a review from the team `sonic-net/release-manager-<branch>`.
  2. Assign the team's members (bots dropped; GitHub allows at most 10).
  3. **Remove the `triage-Nexthop` label** if present. NextHop doesn't own it.
  4. Record `backport_route` in the ledger (branch, team, assignees).
  No comment is posted. **Never touch backport branch labels** (`Request for` /
  `Approved for` / `Reject for`, see Rule 8). Those are the release managers'.
- **No team for the branch** (404 or not visible, e.g. an EOL branch): **escalate**
  to the human and leave the label in place. Don't guess at owners.
- **Afterwards:** the PR leaves our queue. It's no longer labelled, and
  `review-findings.md` excludes it. If we're still a requested reviewer, the sweep
  reports it as `none — routed`. We take no further action unless a human asks.
- **This isn't the backport *label* flow.** A `master` PR carrying
  `Request for <branch>` labels is a normal PR for us. Those labels are the release
  managers' to act on at merge time (Rule 8).
- **Tooling:** `sweep.py` (dry-run prints `WOULD backport_route …`; `--apply` routes).
  The members come from `gh api orgs/sonic-net/teams/release-manager-<branch>/members`,
  which needs sonic-net org visibility.
