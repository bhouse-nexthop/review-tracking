# Review-tracking policy & procedure

A repeatable, **context-aware** procedure for triaging open PRs where a given
GitHub user is a requested reviewer, or that carry the `triage-Nexthop` label. It sweeps the review queue, takes the
right action for each PR's state, **records every action it takes**, and uses
that record so it never repeats an action (no duplicate "you have merge
conflicts" pings, no repeated `/azp run`).

This file is the entry point of the canonical policy: scope, definitions, and an
index of the per-area files under [`policy/`](policy/). Per-tracked-repo data,
generated tables, and helpers live under that repo's subdirectory (e.g.
`sonic-mgmt-prs/`).

**Read this file, then the area files for the work at hand.** A sweep needs
`sweep.md`, `ledger.md` and `nudges.md`; a deep review needs `deep-review.md` and
`review-checklist.md` (plus `ansible-topology.md` / `chassis.md` when they apply);
a merge needs `merge.md` and `issues.md`. A PR that doesn't target master stops
at `backports.md`.

---

## 1. Scope

- **Input:** the union of two sets of open PRs on a target repo (first tracked
  target: `sonic-net/sonic-mgmt`, reviewer `bhouse-nexthop`):
  1. PRs where a configured GitHub login is a *requested reviewer*;
  2. PRs carrying the **`triage-Nexthop`** label. That label means the PR has been
     routed to NextHop to own, so it belongs in our queue whether or not anyone
     on our side was requested as a reviewer.
  Every rule applies to both sets identically (the label grants ownership, not
  an exemption from any gate). That includes the autonomous nudges, on **every**
  labelled PR (~740 of ~1,735 open in Dec 2026, applied by the repo's
  `assign_triage_labels` workflow), with **no per-sweep cap**. This is a deliberate
  decision (2026-12-10). The fetch is paginated, so nothing is silently dropped.
- **Draft PRs are skipped entirely**, in both sets: no nudges, reviews, reminders
  or routing until the author marks the PR ready. They're excluded at the fetch
  (`draft:false`), so they never reach the decision order.
- **Goal:** keep the queue moving — get stuck PRs unstuck (conflicts, stale
  CI), surface failures to authors, and deep-review the PRs that are actually
  ready, while never spamming authors with repeated identical nudges.
- **Boundaries:** the agent **never decides to approve or merge a PR on its own.**
  Deep-review briefs and `review-findings.md` recommendations are decision support
  for the human reviewer — including an "Approve — ready" recommendation, which is a
  suggestion, not an action. A human must explicitly instruct each approval; the agent
  then approves **and** merges as one step (Rule 8). Each cycle the agent's job is to
  refresh the findings doc + ledger, commit, push, and stop. **Updating the web
  page (`review-findings.md`, pushed) is always the last step of any task** —
  see [policy/sweep.md](policy/sweep.md) §4 step 6. (The mechanical hygiene
  nudges — conflict pings, `/azp run`, CI-fail and commit-message notices — stay
  autonomous; they surface state and never render a positive verdict.)
- **Team ownership:** chassis PRs belong to the chassis team — we may review them
  but never merge them (Rule 11).

---

## 2. Definitions

| Term | Meaning |
|------|---------|
| **Clean** | `mergeable == MERGEABLE` (no merge conflicts with the base branch). |
| **Conflicting** | `mergeable == CONFLICTING`. |
| **Last CI** | The max `completedAt` across the PR's status-check rollup. |
| **Stale CI** | Last CI run is **> 2 weeks** before the sweep date. |
| **Fresh / eligible** | Clean **and** latest CI = PASS **and** last CI within 2 weeks. Only these get deep-reviewed (Rule 4). |
| **Action ledger** | Append-only record of every action we take per PR (see §3). The source of truth for "what have we already done?" |
| **Episode** | A continuous span in one state. A new `/azp run` is allowed only in a *new* CI episode (a fresh run has completed since our last one); a new conflict ping only in a *new* conflict episode. |

---

## Index — where each section and rule lives

Section (§) and rule numbers are stable: the ledger, PR comments, commit messages
and `sweep.py` all cite them. They are kept as-is in the files below.

| § / Rule | Area | File |
|---|---|---|
| §1–2 | Scope, boundaries, definitions | this file |
| §3 | Action ledger (idempotency) | [policy/ledger.md](policy/ledger.md) |
| §4, §6, §7, §9 | Sweep procedure, decision order, PR lifecycle, mergeability, `/azp run` | [policy/sweep.md](policy/sweep.md) |
| Rules 1, 2, 2b, 3, 5 | Autonomous nudges: conflicts, stale/failing/missing CI, post-`/azp` follow-up | [policy/nudges.md](policy/nudges.md) |
| Rule 4 (part 1) | Deep review: trigger, scaffold, brief fields, research agents | [policy/deep-review.md](policy/deep-review.md) |
| Rule 4 (part 2) | What to check: product-source legitimacy, sonic-mgmt rules, hardware evidence, red flags | [policy/review-checklist.md](policy/review-checklist.md) |
| Rule 6 | Issue linkage & close-on-merge | [policy/issues.md](policy/issues.md) |
| Rules 7, 9 | Title/description & commit-message hygiene | [policy/pr-hygiene.md](policy/pr-hygiene.md) |
| Rule 8 | Approval & merge (incl. participant-approval and COI gates) | [policy/merge.md](policy/merge.md) |
| Rule 10 | Ansible / topology changes | [policy/ansible-topology.md](policy/ansible-topology.md) |
| Rule 11 | Chassis PRs (chassis team owns; review, never merge) | [policy/chassis.md](policy/chassis.md) |
| Rule 11b | SmartSwitch PRs (DPU, DASH, HA; approve, never merge) | [policy/chassis.md](policy/chassis.md) |
| Rule 12 | Backport PRs (base ≠ master) → release managers; drop `triage-Nexthop` | [policy/backports.md](policy/backports.md) |
| §8, §8.1 | Author affiliation & trust | [policy/affiliation-trust.md](policy/affiliation-trust.md) |
| §10 | Artifacts, helpers, findings-inclusion rule | [policy/artifacts.md](policy/artifacts.md) |
| §11 | Change log | [CHANGELOG.md](CHANGELOG.md) |

**Changing the policy:** edit the area file, add a dated entry to
[CHANGELOG.md](CHANGELOG.md), and commit + push (§4.7). A new rule gets the next
number and a row in this index.
