# Artifacts & helpers (§10)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

## 10. Artifacts & helpers (per tracked repo)
**Two layers: one human doc, one machine record.**

**The page is generated, never hand-edited (Brad, 2026-12-15).** `sweep.py
--render-findings` writes `review-findings.md` from `data/decisions.json` (one
record per PR that needs Brad's call), `data/escalations.json` (the sweep's
current escalate rows, written by `--apply`), the ledger and GitHub. Agents never
edit the page. A review's only page input is its `decision.json`, recorded with
`sweep.py --record-decision <PR> <file>` when the review is posted (see
[deep-review.md](deep-review.md) § Synthesis). To change the layout, change
`helpers/render_findings.py`; to change a row, record a new decision.
- **`review-findings.md`** — the **single human-facing doc** (undated; regenerated
  on a recurring basis). It is a **tight, minimal list of PRs awaiting *our*
  action**, sorted by recommendation, each linking to its full brief (anchor
  links). **A PR appears here only while it needs a decision/action from us.** It
  is **removed entirely** the moment it is either:
  - **complete** — we approved it (or it merged/closed); or
  - **handed off** — the ball is with someone else: we requested changes / more
    info / hardware evidence, asked for another opinion, it's conflicting (pinged),
    CI is re-running (azp), we notified a CI failure, or it's COI-waiting on a
    cross-company reviewer.

  No "approved"/"done"/"waiting"/historic rows linger — keep it scannable. The
  detail and history of removed items live in the JSON + git history.

  **Current state only — never history (Brad, 2026-12-15).** The page shows what is
  true now and nothing about how it got there. Never add:
  - dated update notes, batch or pass narratives ("12-13 batch", "second pass",
    "since 12-10"), "moved out", "resolved", "merged" or "carried" lists;
  - per-batch result sections or tallies of what we posted;
  - cell text that narrates past events ("New 12-11: brb Comment posted (round 1);
    no reply yet") — state the current fact instead ("our review: Approve; no reply").
  Dates appear only where they are a current fact someone acts on (e.g. when a
  participant was asked, how stale CI is). Regenerate the page from current
  GitHub + ledger state rather than appending to the previous version. History
  lives in `actions.jsonl` and git.
  **Only items Brad acts on (Brad, 2026-12-15).** Every entry must need a decision
  or action from Brad. Autonomous sweep actions never appear: CI-fail notices,
  conflict pings, `/azp run`s, infra holds, CLA asks, participant asks. The sweep
  posts those itself and the ledger records them. **Every decision Brad makes is in
  one `## Your decisions` table (Brad, 2026-12-15):** review verdicts, escalations
  (close or keep a stale conflicting PR) and replies that need him (a reply, a
  judgment call). There are no separate "People responded" or "Escalations"
  sections. A response that needs a re-review is re-reviewed (Rule 4) and comes
  back as a decision. Answered research doesn't stay on the page.

  **Statistics table (Brad, 2026-12-15).** The page opens with a `## Statistics`
  section, right after the intro and tally: the output of `sweep.py --stats`,
  pasted as is. Each PR in our queue (review requested, `triage-Nexthop` label,
  or reviewed by us) counts once, in its most relevant state, so the state rows
  add up to the queue. No repo-wide total. A second table counts the open PRs
  each of our actions has touched. Regenerate it on every page refresh; never edit the numbers by hand.
- **`actions.jsonl`** — the **machine system of record** (append-only ledger, §3).
  Holds every action + timestamp, the awaiting-other state, and (on re-sweep) when
  the author responds — which is what brings a PR *back* into `review-findings.md`.
  This, not a markdown table, is the complete per-PR state.
- **`helpers/`** — the sweep tool (maintains the ledger; posts rule comments) and
  the review prompt. The sweep does **not** emit a human table. Useful modes:
  `--scaffold-review <PR>` / `--scaffold-eligible` (Rule 4 brief skeletons),
  `--trust <login>`, `--suggest-reviewers <PR>`, `--issues`, `--commits`,
  `--merge <PR>`, `--stats` (the page's statistics table).
- **`data/`** — the affiliation/score maps + raw snapshots (`author_org_map.csv`,
  `sii_org_predict.csv`, `org_normalization.json`, last-sweep JSON).
- There is intentionally **no `review-queue.md`** — full status is the JSON's job;
  the human reads `review-findings.md`.

### Findings-inclusion rule (what stays in review-findings.md)
Regeneration includes a PR **iff** it currently needs our action — i.e. it has a
`deep_review` (or is review-eligible) and its latest ledger action is **not** one of
the "handed-off" types (`approve`*/`merge`, `changes_requested`, `evidence_request`,
`opinion_request`, `conflict_ping`, `azp_run`, `ci_fail_notify`, `escalate`,
`participant_ask`). **Exception, merge-pending:** a PR we approved that is still open
stays listed with its blocking gates (Rule 8) until it merges. The one exclusion is
a chassis PR with `chassis_handoff` (Rule 11), which never comes back.
**Required-check wait (Brad, 2026-12-22):** an Approve recommendation is left off
while a required check (`REQUIRED_CHECKS`: EasyCLA, Semgrep) has no SUCCESS on the
head. The approval couldn't land, and the sweep has already asked for `/easycla`, a
CLA signature or a rebase (§4 step 4d). It returns when the check passes on that
head; after a rebase the head moves and the PR is re-reviewed instead.
The hygiene comments (`easycla_run`, `rebase_ask`, `cla_fail_notify`) are never
counted as our answer to a reply row; those rows stay until Brad acts. Backport PRs
routed under Rule 12 never appear. When the author responds, it re-enters on the next
regeneration. (*approval is detected from our GitHub review, not a ledger row.)

**"Responded" means a genuine human response — not an `updatedAt` bump.** A PR
returns to our court only when a **non-self, non-bot** actor leaves a comment or
submits a review **after** our hand-off timestamp (`helpers/sweep.py` reads the
comment/review timeline; it does **not** trust `updatedAt`, which our own comments,
the `/azp run` we post, and the CI bot all move). For legacy **date-only** ledger
entries the exact time is unknown, so a same-day comment is **not** counted — the
response must land on a strictly later day. The sweep's `re-evaluate` section lists
each flagged PR with **who responded, what (comment / review:STATE), when, and which
of our actions it follows**, so the re-evaluation is actionable at a glance.
