# Sweep procedure & PR lifecycle (§4, §6, §7, §9)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

## 4. Sweep procedure (run each cycle)

1. **Fetch** all requested-reviewer PRs **and** all `triage-Nexthop`-labelled PRs (§1) + per-PR CI status, reviews, mergeable,
   changed files, head SHA.
2. **Resolve mergeability.** GitHub computes `mergeable` lazily — the first
   query often returns `UNKNOWN`. Query once to trigger computation, then
   re-poll until every PR resolves to `MERGEABLE`/`CONFLICTING`. (See §7.)
3. **Load the ledger** (`actions.jsonl`).
4. **Classify** each PR and apply the first matching rule below, **gated by the
   ledger** (§3). Append any action taken to the ledger.
4b. **Title/description hygiene (Rule 7):** independently of the rule above,
   check **every** PR's title/description and edit the woefully-inadequate ones.
   This is not gated on CI/merge state.
4c. **Commit-message hygiene (Rule 9):** check **every** PR's commit messages and
   post the one-time policy notice to any with weak/missing-signoff messages, so
   the author can fix it before the PR is merge-ready. Not gated on CI/merge
   state; idempotent via `commit_msg_notice`.
4d. **Required-check hygiene:** run `sweep.py --cla-notify --apply` (every PR
   in our queue, §1; never a PR outside it). Not gated on CI/merge state. For each required check (`REQUIRED_CHECKS`)
   with no SUCCESS on the head:
   - EasyCLA fails: ask the author once per PR to sign the CLA and comment
     `/easycla` (`cla_fail_notify`).
   - EasyCLA missing: post `/easycla` once per head (`easycla_run`) (Brad, 2026-12-21).
     Not when another required check is also missing: the rebase runs EasyCLA
     on the new head, so the rebase ask is the only comment (Brad, 2026-12-22).
   - Semgrep or another required check missing: ask the author once per head to
     rebase onto master and push (`rebase_ask`), since no comment re-runs it.
     Skips drafts and conflicting PRs (Brad, 2026-12-21). **Not when the run is
     held:** a fork PR's Semgrep/CodeQL run at `action_required` waits for a
     maintainer's "Approve and run", and a rebase only creates a new held run. The
     sweep approves each held run on the head (`workflow_approve`, no comment) when
     the diff touches nothing under `.github/` (Brad, 2026-12-30). When it does, or
     the file list can't be read, log `workflow_held` and list it for Brad, who
     checks the diff and approves the run ([merge.md](merge.md)). 24 wrong asks
     were corrected on 2026-12-30.
   See "Merge queue: check, fix, merge" in [merge.md](merge.md).
5. **Commit & push — always, every cycle.** Any change this repo makes to its own
   tracked files — `actions.jsonl` (the ledger), `review-findings.md`, the
   `helpers/` tool, `data/` snapshots, or these docs — **must be committed and
   pushed** before the cycle is considered done. The ledger is the system of
   record and is worthless if it lives only in an uncommitted working tree: commit
   it so the idempotency state survives, and push so it's durable and shared. This
   applies to **every** change, not just sweeps — if you edit the tool or the
   policy, commit and push that too. Never leave the working tree dirty at the end
   of a task.
6. **Last step, always: update the web page.** Brad reads `review-findings.md` on
   GitHub in a browser; it is his working view, so a stale page hides the work.
   As the final step of **every** task that changes PR state or our view of it
   (a sweep, a deep-review batch, re-reviews, corrections, approvals, merges),
   regenerate `review-findings.md` with `sweep.py --render-findings` (minimal — only PRs awaiting our action, per
   the §10 inclusion rule, sorted by recommendation with anchor links, current
   state only, no dated or history notes), then commit and push it. Verify each listed PR's state
   (open / draft / merged) from GitHub when regenerating. The task is not done
   until the pushed page matches the ledger.
7. **Report** to the human, after the page is pushed: new actions taken,
   escalations, the current awaiting-our-action set, and the page's commit.

### Decision order per PR

```
if base branch not master/main:      -> Rule 12 (route to release managers, once; then no-op)
elif CONFLICTING:                    -> Rule 1 (ping author, once per episode; else escalate)
elif CI == FAIL:
    if we previously azp_run'd this failing episode: -> Rule 5 (notify author of failure)
    else:                            -> Rule 3 (azp_run once)
elif CI == PASS and stale:           -> Rule 2 (azp_run once)
elif CI == PASS and fresh:           -> Rule 4 (deep review, if not already reviewed)
elif CI == PENDING:                  -> no-op (a run is in flight; wait for next sweep)
else (no CI checks at all):          -> Rule 2b (azp_run once per head SHA)
```

## 6. State transitions (lifecycle of one PR)

```
                         ┌─────────────┐
                         │ CONFLICTING │──ping(once)──▶ wait │ silent 14d ▶ ESCALATE
                         └─────────────┘
   (author rebases) ───────────▼
                         ┌─────────────┐  stale/old-fail   ┌──────────┐
                         │   CLEAN     │───── /azp run ────▶│ PENDING  │
                         └─────────────┘    (once/episode) └────┬─────┘
                              ▲                                  │
                   green again│                    ┌─────────────┴─────────────┐
                              │                    ▼                           ▼
                         ┌─────────┐          CI PASS+fresh                 CI FAIL
                         │ELIGIBLE │◀───────────────                   notify author (once)
                         └────┬────┘                                        │
                              │ deep review (once/SHA)                      ▼
                              ▼                                        wait for author
                         REVIEW BRIEF ──▶ human triage / approval
```

Idempotency is enforced at every arrow by the ledger (§3).

---

## 7. Mergeability caveat
GitHub computes `mergeable` lazily — the first API query usually returns
`UNKNOWN`. Trigger computation with one pass of queries, then re-poll until
every PR resolves to `MERGEABLE`/`CONFLICTING`. Never act on `UNKNOWN`.

## 9. The `/azp run` command
Plain **`/azp run`** queues a *new* run of **all** repo pipelines (new run
number, picks up current YAML/config) — a full re-run. This is what we want.
The GitHub "Re-run failed checks" UI button only retries failed checks against
the *old* run and is **not** equivalent. `/azp run` is also the repo convention
(`mssonicbld` posts it). It is permission-gated (Azure DevOps) and its response
only renders if the repo uses the Azure Pipelines GitHub App — if a comment has
no effect, the commenter may lack trigger rights.
