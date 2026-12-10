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
- **Future enhancement (not yet implemented):** before notifying, pull the
  failing job logs and match against known sonic-mgmt **spurious-failure
  patterns**; if the failure matches a known flake, `/azp run` again (within a
  retry cap) instead of bothering the author, and only notify on a
  non-spurious / persistent failure.
