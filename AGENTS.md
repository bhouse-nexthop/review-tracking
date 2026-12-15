# Agent rules for this repo

Read this file before any work, and again after a context compaction.
[POLICY.md](POLICY.md) and [policy/](policy/) hold the rules. This file says
when to read them.

## Read the rule before the action

Before you take any action below, open the named section and check the action
against it. A rule you remember doesn't count, and neither does one you read
earlier in the session. Re-read it every time.

| Before you… | Read |
|---|---|
| Start subagents (lens, synthesis, approval drafts, page rebuilds) | [policy/deep-review.md](policy/deep-review.md) § Concurrency across the queue |
| Edit or regenerate `review-findings.md` | [policy/artifacts.md](policy/artifacts.md) §10, including the Findings-inclusion rule |
| Post anything on a PR (comment, review, `/azp run`, `/easycla`) | [policy/nudges.md](policy/nudges.md) and [policy/sweep.md](policy/sweep.md) §4 |
| Approve, enqueue or merge | [policy/merge.md](policy/merge.md) Rule 8, [policy/chassis.md](policy/chassis.md) |
| Close a PR, or close or link an issue | [policy/issues.md](policy/issues.md); close a PR only when Brad asks |
| Run a sweep | [policy/sweep.md](policy/sweep.md) §4 |
| Write to the ledger | [policy/ledger.md](policy/ledger.md) |

## Standing rules

- **Agent cap.** At most 10 agents run at once. Count agents, not PRs: two
  Full reviews (5 each), or one Full and two Focused. When there's more work,
  run it in waves and start the next wave as agents finish.
- **Do only what was asked.** When Brad asks for one change, make only that
  change. Ask before you widen it.
- **Brad decides approvals, merges and closes.** Every human-only flag stays
  human-only: `--not-chassis`, `--participant-ok`, `--topology-validated`.
- **Reviews happen in subagents,** never in the main context.
- **Mistakes.** When you break a rule, fix the damage. Then tell Brad in one
  line what broke and what you did.
