# Policy change log (§11)

Part of the review-tracking policy — see [POLICY.md](POLICY.md) for scope, definitions and the index.

- **2026-06-10** — initial policy. Rules 1–4 established during the first
  sonic-mgmt sweep; Rule 5 (post-`/azp run` follow-up) and the action-ledger
  idempotency model added the same day. Rule 6 (issue linkage & manual
  close-on-merge, incl. cross-repo / missing-keyword detection) added the same
  day. Rule 7 (fix woefully-inadequate PR titles/descriptions + firm-professional
  author notice; applies to the whole queue, not just review-ready PRs) added the
  same day. Rule 8 (squash-by-default merge, rebase exception for large auditable
  PRs, prefer author commit message, author Signed-off-by, never Co-authored-by,
  agent merges after human approval) and Rule 9 (commit-message hygiene) added the
  same day, plus the misleading-vs-inadequate distinction (misleading title /
  description / commit message → flag & block, never silently rewrite). Added the
  Rule 4 **CI-coverage** check (does the VS PR-gate actually run the test, or is it
  skipped → green check ≠ validated → deeper review), the **not-CI-testable →
  require hardware-pass evidence** rule with the **vendor-own-hardware exception**,
  and the **approval summary comment** (Rule 8: record type + whether CI ran/passed
  the test + rationale on every approval). Also: DCO-based signoff detection,
  Rule 5 re-notify cooldown. Added the SII author→org map as affiliation source #1
  (§8), and the **author-trust metric** (§8.1: 5 levels Expert/High/Medium/Low/
  Unproven; primary = merged-PR history, secondary = major-company (score>1500) bump
  capped at High; Expert is individual-only). **Consolidated to a single human doc:**
  `review-findings.md` (undated, minimal — only PRs awaiting our action; removed when
  complete or handed-off) backed by `actions.jsonl`; `review-queue.md` removed.
  Affiliation now also uses email-domain resolution + org-name canonicalization/dedup.
- **2026-06-11** — second sweep + tooling iteration. (1) **Re-evaluate accuracy:**
  replaced the `updatedAt > our-action` proxy (which counted our own comments, the
  `/azp run` we posted, and CI-bot status as "responses" — 30 flagged when only 3
  were real) with timeline-based detection of a genuine non-self/non-bot comment or
  review; same-day responses to date-only ledger entries are excluded as
  unorderable; the `re-evaluate` report now annotates who/what/when + the action it
  follows. (2) **Deep-review scaffolder:** `--scaffold-review <PR>` /
  `--scaffold-eligible` pre-fill all mechanical brief fields (trust, files/LOC,
  formal + inline review threads, linked issues, peer-PR overlap, CI-runs-the-test
  heuristic), leaving only judgment fields as `_TODO_`. (3) **Commit & push is now a
  mandatory sweep step (§4.7):** every change to the ledger/findings/tool/data/docs
  is committed and pushed — the working tree is never left dirty.
- **2026-06-16** — third sweep + two clarifications. (1) **Approval is human-initiated
  (Rule 8 + §1 Boundaries rewritten):** the agent NEVER decides to approve/merge on its
  own, however ready a PR looks. "Approve ⇒ merge — one step" was being misread as
  "the agent may approve, and if it does it also merges"; its actual meaning is *once a
  **human** instructs an approval, execute approval **and** merge together (never
  approve-and-leave)*. The agent's per-cycle deliverable is `review-findings.md` +
  ledger (commit/push), then stop; the human reads it and explicitly says which PRs to
  approve. Mechanical hygiene nudges (conflict ping, `/azp run`, CI-fail / commit-msg
  notices) stay autonomous — they surface state, never a positive verdict. (2)
  **`ci_fail_notify` idempotency fix (POLICY §3 compliance):** re-notify now keys off
  the latest *failing-run* timestamp (`last_fail_ts`) instead of a 3-day wall-clock
  cooldown, which had re-nudged authors about the **same** failing run once 3 days
  passed. Removed the unused `NOTIFY_COOLDOWN_DAYS`. (3) **Rule 6 close-on-merge
  bug (policy + tool):** the classification table said a same-repo reference with
  **no closing keyword** is a "manual close," and cross-repo "(keyword or not)" — so
  merging closed issues the PR never claimed to fix. On #24217 this closed the
  gating issue `#24558` (+ tracking `#24215`), deactivating the just-merged xfail.
  Fixed: the **closing keyword is the only license to close** — no-keyword mentions
  are track-only and never closed; only keyword-fixed issues GitHub won't auto-close
  (cross-repo, or non-default branch) are manual-close candidates. Reopened
  #24558/#24215 and scrubbed the 5 spurious `issue_close` ledger entries.
- **2026-07-10** — fourth sweep (first refresh since 06-16; 28 PRs) + a tickler
  fix. **Tickler now respects the per-episode idempotency of Rules 1 & 5:**
  `conflict_ping` and `ci_fail_notify` were removed from the tickle set. Re-pinging
  a still-conflicting PR ("still has merge conflicts") is exactly the auto-re-ping
  Rule 1 forbids — conflicts surface to the human via `escalate`, not another
  author ping; and re-nudging a still-failing CI run duplicates the notice Rule 5
  caps at one per failing episode. Left tickling only the *subjective asks the
  author must act on* — `changes_requested` / `evidence_request` /
  `opinion_request`. **Also added author-push awareness:** `tickler_pass` now
  suppresses a reminder when the author pushed a commit after our last touch (not
  just when they commented/reviewed) — `responded_since` reads only the
  comment/review timeline, so a silent rebase/fix would otherwise get nagged
  instead of re-evaluated (this correctly re-surfaced #17940, whose author had
  pushed a fix with no comment). Net effect this sweep: tickler burst 15→2.
- **2026-12-10** — four rule changes plus a scope change. (1) **Every other participant
  has to approve before a merge (Rule 8, precondition 6):** if anyone besides the author
  and us has reviewed or commented, their latest review must be APPROVED before we
  merge. An APPROVE from someone else doesn't cover them. (2) **Topology files get
  their own stricter ruleset (Rule 10):** always deep-reviewed, no vendor or trust
  shortcut, a usage check when an existing topology changes, and deploy-plus-sanity
  evidence before a merge. `--merge` refuses without `--topology-validated`.
  (3) **Chassis PRs belong to the chassis team (Rule 11):** we review them and may
  approve them on human instruction, but we never merge them or close their issues.
  `--merge` refuses them. (4) **Skipping a test is not a fix (Rule 4 red flag):** a
  skip or xfail added to turn a failing test green gets a blocking request to fix the
  test instead. Genuine applicability gates are still allowed. (5) **Scope (§1):** the
  sweep also takes in every open PR labelled `triage-Nexthop`, which routes the PR to
  NextHop, whether or not we were requested as a reviewer.
- **2026-12-10 (later)** — **Rule 10 widened to all of `ansible/`.** The stricter
  topology ruleset now covers any Ansible change (roles, playbooks, modules,
  templates, vars), not only topology definitions, because all of it deploys or
  configures testbeds shared by every test. `TOPO_FILE_RE` is now `^ansible/`.
- **2026-12-10 (later)** — **Rule 4: product-source legitimacy + general sonic-mgmt
  review rules**, carried over from the `review-sonic-pr` skill (sonic-mgmt profile,
  completeness and decisive tests, blast radius, platform and runtime, intent, signal
  rules). Every product fact a test relies on (CLI output, CONFIG_DB/STATE_DB shape,
  syslog strings, defaults, hwsku names) is checked in upstream
  `sonic-net/sonic-buildimage` at the submodule commit buildimage **pins** for the
  PR's branch. A test adapting to a product change waits until that change is merged
  and bumped. A "fix the test" PR over a real product regression is pushed back.
  Also added: the decisive-test lens, asserting the thing itself rather than
  something adjacent, linking the fix, topology-marker fit, failure-path cleanup,
  multi-ASIC awareness, the call-site sweep for shared fixtures and conftest, and a
  list of what is not worth posting.
- **2026-12-10 (later)** — **Policy split into per-area files + research agents.**
  `POLICY.md` is now the entry point (scope, definitions, index), and each area
  has its own file under `policy/` (ledger, sweep, nudges, deep-review,
  review-checklist, issues, pr-hygiene, merge, ansible-topology, chassis,
  affiliation-trust, artifacts). The change log moved to `CHANGELOG.md`. All §
  and rule numbers are unchanged, and the content moved verbatim apart from new
  headings in `review-checklist.md`. **Deep reviews now fan out to research
  subagents** (`deep-review.md`, adapted from `review-sonic-pr`): Inline/Focused/
  Full tiers sized by what the diff touches (`ansible/` and shared infra are
  always Full); `intent`/`tests`/`product`/`impact`/`threads` lenses; a shared
  brief written once and composed invariant-first; session-scoped worktrees;
  agents read-only on GitHub, using REST rather than GraphQL; findings returned
  with verified-clean and could-not-verify lists; the orchestrator synthesizes
  and posts. Targeted research agents are used for single heavy questions
  (xfail issue liveness, backport parity, reviewer search, product facts at a
  pin).
- **2026-12-10 (later)** — **Get buildimage via `ng git clone … --ref <branch>
  --submodules`** (local git proxy, parallel; fastest). One clone per review under the
  session root, at the PR's base branch, so every submodule sits at that branch's pin.
  Agents use worktrees of it. Older local checkouts are no longer the reference.
- **2026-12-10 (later)** — **Backport labels belong to the release managers (Rule 8).**
  We never add, remove or change `Request for` / `Approved for` / `Reject for <branch>
  branch` labels on any PR, even on approval or when the author asks. This reverses the
  old "flip the label on approval" step. The approval summary carries at most a
  one-line applicability note when the review found a problem. `--branch-eval` is now
  information-only, and the label-lookup helpers were removed.
- **2026-12-10 (later)** — **`sweep.py` gate hardening from an adversarial review.**
  - **Bots:** Copilot, policy and CLA bots are recognised by login and by REST
    `user.type=Bot`, with logins lowercased, so they no longer block the
    participant-approval gate.
  - **Changed files:** the full list is now fetched via paginated REST
    (`gh pr view --json files` stops at 100). The gates fail closed on a partial
    list.
  - **Chassis issue guard:** `--close-issues` now sees labels.
  - **Merge pinning:** the merge is pinned to the evaluated head SHA, so GitHub
    returns 409 if the author pushed since.
  - **`CHASSIS_RE`:** now catches `voq_*` and "line card", and no longer matches
    `supervisord`.
  - **COI gate:** reuses the sorted latest-review logic.
  - **Pending-merge loop:** survives a single PR failing.
- **2026-12-10 (later)** — **Rule 12: backports go to the release managers.** A PR
  in our queue whose base isn't `master`/`main` is checked first in the decision
  order. The sweep requests a review from `sonic-net/release-manager-<branch>`,
  assigns its members, removes `triage-Nexthop`, and records `backport_route` once.
  It posts no comment and touches no branch labels. If the branch has no visible
  team, it escalates to the human. The PR then leaves our queue.
- **2026-12-10 (later)** — **Fixes from the adversarial policy review.**
  - **Rule 8:** "approve ⇒ merge" now lists every hard gate. A blocked approval
    is **merge-pending**: it stays in `review-findings.md` and is retried each
    sweep. Gates are never bypassed to avoid approve-and-leave.
  - **New ledger type `participant_ask`:** a hand-off, once per participant per
    head SHA.
  - **Rule 11:**
    - The generic platform-API `chassis` class and supervisord are excluded
      (`CHASSIS_EXCLUDE_RE`).
    - A human-only `--not-chassis "<reason>"` override is logged as
      `chassis_override`.
    - A `chassis_handoff` entry keeps approved chassis PRs out of the findings
      doc for good.
    - Rule 11 takes precedence over `triage-Nexthop`.
    - Removed "macsec on chassis".
  - **Deep review:**
    - `$ROOT` is defined (per PR, per session).
    - The `product` agent checks the buildimage commit rather than the PR head.
    - The agent budget is counted per agent.
    - Hardware evidence and affiliation-aware reviewing are assigned to lenses.
    - Fixed a dangling section reference.
  - **Checklist:** only submodule paths return a pin SHA. In-tree components
    (`sonic-yang-models`, `sonic-frr`) are read from buildimage at the branch.
- **2026-12-10 (later)** — **Four decisions from the user.**
  1. **`triage-Nexthop` is uncapped:** every rule, including the autonomous
     nudges, applies to all ~740 labelled PRs with no per-sweep cap. The fetch is
     paginated (`--limit 5000`) instead of silently stopping at 200.
  2. **Skip/xfail for a product bug tracked in another repo:** a **human judgement
     call, strongly discouraged**. The agent still requests a fix, escalates with
     the facts, never recommends Approve, and records any human decision in the
     approval summary.
  3. **Rule 10 has no exceptions:** brand-new `ansible/` files and verified
     backports also need deploy + sanity evidence (the latter on the target
     branch).
  4. **A comment after approving blocks the participant gate** until a human
     clears it (`--participant-ok <login>`, logged as `participant_cleared`).
- **2026-12-10 (later)** — **The orchestrator never reviews; subagents always do.**
  Every review, at every size, runs in a subagent. The orchestrator never reads
  diffs, file contents, thread bodies or product source, which keeps its context
  clean across large sweeps. The old "Inline, no agents" tier is now **Single**:
  one combined-lens agent, and small PRs may be batched into one agent. Briefs go
  to `$ROOT/brief.md` and are passed as paths. The recommendation is made from
  agent reports alone, and gaps go back to an agent.
- **2026-12-10 (later)** — **Draft PRs are skipped entirely** (§1). Before this
  change they were only blocked at merge, so the sweep would have nudged the 111
  draft `triage-Nexthop` PRs. They're now excluded at the fetch (`draft:false`),
  leaving 632 labelled PRs.
- **2026-12-10 (later)** — **Two `sweep.py` fixes found by the first deep-review batch.**
  1. **CI freshness used the latest completion of *any* check,** so bot/meta checks
     (EasyCLA, `check_label_auth`, `pre_cherry_pick`) that re-run on label or comment
     events made months-old CI look fresh. PRs were then sent to deep review instead
     of `/azp run` (#25058: pipeline last ran 2026-07-07, looked fresh from 2026-12-04
     bot checks). Freshness now comes only from the `Azure.sonic-mgmt` pipeline
     checks (`ci_freshness_ts`).
  2. **The participant gate counted bot-command comments** (`/easycla`, `/azp run`)
     as participation. Single-line `/…` comments are now ignored.
- **2026-12-10 (later)** — **Every deep review is posted as brb (Brad's Review Bot),
  including "no findings"** (Rule 4 posting rules):
  - **Identity:** each review opens with the identity line
    (`**brb** (Brad's Review Bot) — round N on <head>, against origin/master <base>`).
  - **Review type:** a blocking ask is posted as `REQUEST_CHANGES`; anything else
    is a `COMMENT` review with the findings or a short "checked, nothing found"
    note.
  - **Suggested approvals are never posted:** no `APPROVE` event, no
    LGTM/approve wording. They stay internal. Real approvals still need Brad's
    explicit instruction (Rule 8).
  - **Pinning and ledger:** each review is pinned to the reviewed head SHA. New
    ledger type `review_comment` (not a hand-off). The Rule 8 approval-summary
    comment also carries the brb line.
- **2026-12-10 (later)** — **CI failures are checked for infrastructure causes before
  anyone is notified** (`policy/nudges.md`). Prompted by the Dec 2026 Azure outage:
  "Microsoft is blocking all new self-hosted Azure DevOps pools" failed the
  Agent Pool Validation step of every PR run, so authors were being told to fix
  failures they didn't cause (3 of 7 notices in this sweep).
  - **Classification:** each failing Azure build is classified from its public
    timeline as INFRA, TEST or UNKNOWN (`classify_build`, `INFRA_SIGNATURES`).
  - **INFRA and UNKNOWN:** no author notice. The sweep records `ci_infra_hold`.
  - **Re-run after recovery:** a single `/azp run` (`infra-rerun:<build>`) once
    the same pipeline's 3 most recent later builds are all healthy
    (`infra_recovered`).
- **2026-12-11** — Rule 2b: a clean PR with **no CI checks at all** gets one
  `/azp run` per head SHA (ledger detail `no-ci:<sha12>`). Before this, such PRs
  matched none of Rules 2–5 and were never touched (22 open `triage-Nexthop` PRs).
- **2026-12-12** — Branch pairing (review-checklist.md § Legitimacy against the
  product source): a sonic-mgmt branch tests only the sonic-buildimage branch of
  the same name, so "breaks on older/release images" is never a valid finding
  on a master PR. Raised in error on #28833 round 1.
- **2026-12-12** — Validated-pattern exception (review-checklist.md § Hardware
  evidence; also Rule 10): for a required API change applied across many call
  sites, if a passing test validates each distinct form and we verify the
  unexercised sites follow the same form, those sites are not raised. Only
  hunks that deviate from the pattern need evidence. Prompted by #28833.
- **2026-12-15** — Rule 11b: SmartSwitch PRs (DPU, DASH, SmartSwitch HA) are approve-only; we are not authorized to merge them. `sweep.py --merge` refuses them and logs `smartswitch_handoff`. Also: `--merge --apply` enqueues in the merge queue when the branch requires it.
- **2026-12-15** — §10: `review-findings.md` is current state only. No dated notes, batch narratives, merged/resolved lists or past-event cell text; regenerate it from current state each time.
- **2026-12-15** — Rule 8: an approval Brad asks for is a bare APPROVE review with an empty body. No brb identity line and no approval summary: a bot write-up on Brad's own approval makes it look like no human looked. The reasoning stays in the brief and `review-findings.md`.
- **2026-12-15** — Rule 8.6: an approval GitHub auto-dismissed on a push still counts when the PR's own diff is unchanged since it (e.g. a merge from master). No `participant_ask` for those.
- **2026-12-15** — Rule 8.6: comments a participant posts within 15 minutes of their approval belong to it and do not block the merge.
- **2026-12-15** — §10: every decision Brad makes is in one "Your decisions" table, escalations and replies included. No "People responded", "Escalations" or research sections.
- **2026-12-15** — §10: `review-findings.md` is generated by `sweep.py --render-findings` from recorded decisions, escalations, the ledger and GitHub. Agents never edit it; a review records `decision.json` with `--record-decision`.
- **2026-12-16** — Rule 4 posting: Request changes only for a Blocker, a Major or a gate. A pre-merge-only finding (Minor or Nit) goes out as a COMMENT review.
- **2026-12-16** — Rule 4 posting: when a re-review posts as COMMENT, our earlier Request changes reviews still in effect are dismissed in the same step (`review_dismissed`).
- **2026-12-21** — Rule 4 posting, temporary: every brb review posts as a COMMENT, never Request changes. A blocking round is still logged as a hand-off, and approval is still withheld until its asks are met.
- **2026-12-21** — Rule 4 posting, temporary: a standing Request changes from us is dismissed once the PR's own diff changes since the reviewed commit. Merges from master and no push at all leave it standing. Applied to 77 reviews.
- **2026-12-21** — Rule 4 posting: a re-check where the author hasn't acted is recorded, not re-posted; no brb post on a head Brad already approved.
- **2026-12-21** — Rule 4 posting: "the author acted" also needs a non-merge commit since our review; a conflict-resolving master merge alone shifted #25998's diff and its block was dismissed in error, then restored.
- **2026-12-21** — required-check hygiene runs every sweep (Brad): a missing EasyCLA gets `/easycla` on every PR in our queue (review requested or `triage-Nexthop`; never outside it), not only at merge time, and a missing Semgrep (or other required Actions check) gets a once-per-head rebase ask (`rebase_ask`), since no comment re-runs it. Drafts and conflicting PRs are skipped.
- **2026-12-22** — a PR missing both EasyCLA and Semgrep (or another required check) gets only the rebase ask, with no `/easycla`: EasyCLA runs on the rebased head (Brad).
- **2026-12-22** — the findings page leaves off an Approve recommendation while EasyCLA or Semgrep has no SUCCESS on the head; it returns when the check passes (Brad).
- **2026-12-30** — CI-failure classifier reads the failed task's log (Elastictest timelines say only "Bash exited"); new infra signatures (az login, Site Disabled, ADD_TOPOLOGY_FAILED, CELERY_TASK_TIMEOUT); no TEST without a test-failure signal; DCO-only failures get no CI notice. Six wrong CI notices from the 12-30 sweep were corrected on the PRs.
- **2026-12-30** — no rebase ask when the missing required run is held at action_required (fork PR awaiting "Approve and run"); the sweep logs `workflow_held` for Brad instead. 24 wrong rebase asks were corrected on the PRs.
- **2026-12-30** — the sweep approves a fork PR's held Semgrep/CodeQL runs itself (`workflow_approve`) when the diff touches nothing under `.github/`; a PR that does stays `workflow_held` for Brad (Brad).
