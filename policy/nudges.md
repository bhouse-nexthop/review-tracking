# Autonomous nudges: conflicts & CI (Rules 1, 2, 3, 5)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 1 — Conflicting → ping the author (once per episode)
- **Trigger:** `CONFLICTING` and no `conflict_ping` in the current conflict
  episode.
- **Action:** comment asking the author to confirm relevance and rebase; record
  `conflict_ping`. Re-running CI is pointless until they rebase, so we do *not*
  `/azp run` a conflicting PR.
- **Template:**
  > Hi @{author}, this PR currently has merge conflicts with the target branch.
  > Could you confirm whether it's still relevant/active? If so, please rebase
  > and resolve the conflicts, and we'll review it. Thanks!
- **No repeats:** if already pinged and still conflicting, stay silent until the
  escalation window (14 days of author silence) elapses, then `escalate` to the
  human — never auto-re-ping.

### Rule 2 — Clean + stale CI → force a fresh run (once per episode)
- **Trigger:** `MERGEABLE`, last CI > 2 weeks old, and no `azp_run` after the
  current Last-CI timestamp.
- **Action:** post `/azp run`; record `azp_run`.

### Rule 2b — Clean + no CI checks → start a run (once per head SHA)
- **Trigger:** `MERGEABLE`, the PR has **no CI checks at all**, and no `azp_run`
  tagged `no-ci:<head sha>` exists.
- **Why:** with no checks the PR matches none of Rules 2–5, so it would sit
  untouched forever (seen 2026-12-11: 22 such PRs, most last pushed in 2025).
- **Action:** post `/azp run`; record `azp_run` with detail `no-ci:<sha12> <url>`.
  Next sweep it resolves to PENDING, Rule 3/5 or Rule 4 like any other PR.
- **One retry when Azure refuses.** On old PRs Azure Pipelines often replies "will
  not run the associated pipelines, because the pull request was updated after the
  run command was issued", even though nothing changed (GitHub rebuilt the
  test-merge ref). A second `/azp run` starts the pipeline. The sweep checks for
  that reply and retries once per head (`azp_run` detail `... azp-retry: <url>`).
- **No repeats otherwise:** if CI still doesn't appear on the same head, stay
  silent; a new push (new SHA) allows one more.
- **UNKNOWN mergeability isn't a skip.** GitHub computes `mergeable` lazily; the
  sweep re-polls a PR that reads UNKNOWN before classifying it (§4 step 2), so
  old PRs aren't left out of Rule 2b.

### Rule 3 — Clean + failing CI → re-run ONLY if the failure is stale; else ask to fix
- **Trigger:** `MERGEABLE`, CI = FAIL.
- **Recency matters — don't re-run a fresh failure.** If CI **ran recently on the
  current code** (within the staleness window — e.g. a just-rebased PR whose CI ran
  today and failed), a `/azp run` is pointless: the code is genuinely failing and a
  re-run on the same commit won't change that. **Ask the author to fix the failures**
  (`ci_fail_notify`, "fix CI" wording) — do **not** re-run.
- **Only re-run a STALE failure:** if the failing run is **old** (older than the
  staleness window) and we haven't retried it, post `/azp run` once — an outdated
  failure may be a flake or already fixed upstream, and a fresh run confirms the
  real state. Record `azp_run`; next sweep it resolves to Rule 4 (green) or Rule 5.
- This is what stops the "they rebased, CI ran today and failed → pointlessly
  re-running" loop; a fresh failure goes straight to a fix request.

### Rule 5 — Post-`/azp run` follow-up (failure path) → notify the author
- **Trigger:** a PR we previously `/azp run` (Rule 2 or 3) comes back **FAIL**
  on the fresh run, and no `ci_fail_notify` exists for this failing episode.
- **Action:** comment notifying the author that CI failed after a re-run and
  asking them to investigate; record `ci_fail_notify`.
- **A `ci_fail_notify` is a plain comment, NOT a formal blocking review** — the
  failing CI check is *already* blocking and visible to every reviewer, so a
  formal Request-changes review would be redundant. (This is the exception to the
  "post requests as a formal blocking review" rule, which applies to our
  *subjective* asks — changes / hardware-evidence / another-opinion — that aren't
  otherwise visibly blocking.) Applies to both the post-`/azp run` failure and the
  fresh-failure "please fix CI" case (Rule 3).
- **Template:**
  > Hi @{author}, we re-triggered CI on this PR and it's still failing. Could
  > you take a look at the latest run and address the failures? Once CI is green
  > we'll proceed with review. Thanks!
- **Success path** (the other outcome of a re-run): if the PR comes back clean +
  passing + fresh, it simply becomes eligible and flows into Rule 4 on the same
  or next sweep — no separate action needed.
- **No repeats:** one notify per failing episode; re-notify only on a *newer*
  failing run.
- **Infrastructure failures are never the author's problem** (see below). The
  CI-fail notice is only sent for a failure classified as a real test failure.

### Infrastructure failures: check before notifying; re-run only after recovery
Before any `ci_fail_notify` (Rules 3 and 5), classify the PR's failing Azure run.
This is mechanical, from the build's **public timeline**
(`dev.azure.com/mssonic/<project>/_apis/build/builds/<id>/timeline`, `buildId`
taken from the failing check's `detailsUrl`):

- **INFRA:** *every* failed step's error matches a known infrastructure
  signature (`INFRA_SIGNATURES` in `sweep.py`), for example "Microsoft is
  blocking all new self-hosted Azure DevOps pools" / "Agent Pool Validation"
  (the Dec 2026 outage), no agent found, agent lost communication, cancelled
  operation, out of disk, DNS/TLS/5xx errors, or Elastictest testbed lock or
  allocation failures. Add new signatures as they're seen.
- **UNKNOWN:** the timeline can't be read (expired or inaccessible build), or no
  failed step shows a known infra or test signature. Treated like INFRA: no
  author notice.
- **TEST:** some failed step shows a real failure (`TEST_SIGNATURES`: an
  Elastictest `RUN_TEST_CASE_FAILED`, a pre-commit hook failure, a pytest
  "N failed" line) and no infra signature, or a non-Azure check such as CodeQL
  fails. Only this sends the CI-fail notice.
- **Read the task log, not just the timeline.** Elastictest steps report only
  "Bash exited with code 1" in the timeline; the cause (az login "Identity not
  found", "403 Site Disabled", `ADD_TOPOLOGY_FAILED`, `CELERY_TASK_TIMEOUT`) is
  in the failed task's log, so the classifier reads its last lines (2026-12-30:
  six wrong notices went out before this).
- **DCO only:** when the only failing check is DCO, there is no CI notice; the
  sign-off is the commit-message notice's job (Rule 9). A fork PR's Actions run
  at `action_required` is waiting for a maintainer, not failing.

For INFRA or UNKNOWN:
1. **No comment to the author.** Record `ci_infra_hold` (detail = build id), once
   per failing build.
2. **Re-run once, only after the infrastructure has recovered.** "Recovered"
   means the same pipeline's **3 most recent completed builds after the failed
   one** (on any PR) all succeeded or failed for TEST reasons, with no infra
   signature (`infra_recovered()`). Then post a single `/azp run`, logged as
   `azp_run` with detail `infra-rerun:<build>`. This allowance is separate from
   the Rule 2/3 once-per-episode re-run, and is once per failing build.
3. If the re-run also fails on infrastructure, the cycle repeats for the new
   build. If it fails on a real test failure, the normal Rule 3/5 notice applies.
