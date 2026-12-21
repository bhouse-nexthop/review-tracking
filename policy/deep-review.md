# Deep review: process, brief & research agents (Rule 4, part 1)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 4 — Fresh PR → deep review
- **Trigger:** `MERGEABLE`, CI = PASS, fresh (within 2 weeks), and no
  `deep_review` for the current head SHA. **Also re-review** when a human
  responded after our hand-off on the same head (a reply, a review, an answer
  to our ask). That's our job, not a row for Brad (Brad, 2026-12-15): the
  sweep marks it `deep_review` with reason "RE-REVIEW", and it goes through the
  normal pipeline without asking.
- **Action:** produce a **review brief** (one per PR) and record `deep_review`.
  Present briefs to the human; do not approve.
- **Start from the scaffold.** `helpers/sweep.py --scaffold-review <PR>` (or
  `--scaffold-eligible` for the whole eligible set) prints a brief skeleton with
  every mechanically-derivable field pre-filled — author/affiliation/trust,
  file/LOC/complexity, formal reviews, **inline threads** (so you don't hand-run
  the `pulls/<n>/comments` query), parsed linked issues, peer-PR file overlap, and
  a **CI-runs-the-test heuristic** (scans the added diff for `is_vs_device`/
  `skipif`/`conditional_mark`/topology gates). The four judgment fields
  (matches-description, conflict/dup read, reviewer notes, recommendation) and the
  CI verdict are left as `_TODO_` for you to fill **after reading the diff** — the
  heuristic is a starting flag, never the final answer.
- **Read the INLINE review comments, not just the review state.** A review can be
  recorded as `COMMENTED` while its **inline/line comments are substantive change
  requests** (a maintainer often comments rather than formally "Request changes").
  Always pull the line comments **and** the review bodies — `gh api
  repos/<repo>/pulls/<n>/comments` (inline) and `.../pulls/<n>/reviews` (bodies) —
  read each, and judge **whether it's been addressed or is still open** (look for a
  later commit / "done" reply / the code now matching the ask). **Never approve
  over an unresolved substantive review comment from a maintainer/SME** — defer to
  them; the PR stays with the author until those are resolved. (E.g. #24649: lolyu
  has open inline asks — drop the mock fixtures / run on a real dualtor testbed,
  use the toggle marks, add port-counter steps — plus a CodeQL uninitialized-var
  flag; that's not an Approve.)
- **Brief fields:** (1) description summary; (2) existing reviews/comments — incl.
  the inline threads above, each marked addressed vs open;
  (3) author affiliation + **trust level** (see §8 / §8.1); (4) type — Bug fix / Feature enhancement /
  New test suite / mix; (5) complexity — Low/Med/High; (6) matches description?
  — Yes/Partial/No + note; (7) conflict likelihood vs other open PRs (name
  overlaps); (8) duplication likelihood (name suspected dup or "none seen");
  (9) **linked issue(s)** and their close-on-merge disposition (see Rule 6);
  (9b) **CI actually exercises the test?** — does the VS/KVM PR-gate CI really
  *run* the added/changed test, or is it **skipped** (hardware-only, `is_vs_device`
  early-skip, platform/ASIC gating, a topology marker the CI doesn't cover such as
  `t2`/dualtor, a `conditional_mark` skip, `skipif`, or manual/allure-only)? Report
  **Yes / No / Partial / N-A (not a test)**. **If No/Partial, that is a red flag:**
  the green check did *not* validate the test logic, so the PR needs deeper manual
  review (read the test as if untested) and the recommendation should lean to
  **Get another opinion** (or request a hardware run / proof of a real pass).
  (10) a one-line reviewer flag; and (11) an **overall recommendation** —
  one of **Approve** / **Request changes** / **Get another opinion** /
  **Reject** — with a short rationale. The recommendation is a *suggestion* for
  the human reviewer (who still makes the call); use **Get another opinion**
  when it turns on domain expertise we lack or touches shared infra broadly,
  and **Reject** only when the change is wrong/harmful or duplicates/forecloses
  a better approach.
  - **"Get another opinion" is never a silent bucket.** If we recommend it, we must
    **post our review notes on the PR** (the specific concern + the exact question we
    want a second opinion on) **and** either **recruit the relevant reviewer/SME**
    (@-mention or add-reviewer) or **defer to an existing engaged reviewer** (name
    them + summarize their open items). Never park a PR as "needs another opinion"
    without the author/community seeing *why* and *who* we're asking. Record
    `opinion_request`. (Same anti-silent-state principle as the hardware-evidence and
    change requests — and if an existing reviewer already has open inline comments,
    that's a change-request to address them, not a fresh opinion ask.)
  - **When the recommendation is to post a request** (Request changes, evidence
    request, or another-opinion ask), the brief MUST include a concrete
    **"Requested changes (to post)"** block — the specific, itemized asks written
    as what we will actually comment, not a terse one-line summary. The
    review-findings entry should read like the comment we're about to send (file/
    function/line specifics, the exact fixes), so there's no gap between the doc
    and what the author receives. The index "Why" stays terse; the brief carries
    the full request.
  - **Temporary override: every brb review posts as `event=COMMENT` (Brad,
    2026-12-21, until he lifts it).** A formal Request changes ruffles feathers.
    Synthesis still decides whether the round blocks the merge (Blocker, Major or
    gate) and writes `post.event` as before; `REQUEST_CHANGES` there now means
    "blocking", and `post.sh` sends it to GitHub as a COMMENT. A blocking round
    still logs `changes_requested` / `evidence_request` / `opinion_request` (a
    hand-off, so the PR waits on the author), and we still withhold approval
    until the asks are met. Wherever these rules say "Request changes", read
    "a blocking COMMENT review". The bullets below describe the rule this
    overrides.
    - **A standing Request changes from us is dismissed once the author acts
      (Brad, 2026-12-21).** "Acted" means the PR's own diff (its added and
      removed lines against the merge base, as Rule 8.6 compares them) differs
      from the commit we reviewed **and** the author pushed a commit of their
      own (not only a merge from master). A merge that resolves conflicts can
      shift the diff without any author action (#25998, 2026-12-21). A merge
      from master, a rebase with no change, or no push at all is no action: the
      block stays. Message: "The PR has
      changed since this review, so it no longer blocks. brb will look at the new
      head." Log `review_dismissed`, then re-review the head as usual.
    - **No repeat post when the author hasn't acted (2026-12-21).** A re-check
      whose result is "the author hasn't answered and nothing changed" is
      recorded (`--record-review`), not posted: a second copy of the same asks is
      noise. The existing block stays. Likewise, no brb post on a head Brad has
      already approved.
  - **Post requests as a formal, blocking "Request changes" review — not a plain
    comment.** A change request, hardware-evidence request, or other-opinion ask
    is submitted as a GitHub **Request changes** review so it is **blocking** and
    must be **intentionally addressed or dismissed** by a reviewer — a plain
    comment can be scrolled past and missed. Submit via the REST reviews endpoint
    (`POST /repos/<repo>/pulls/<n>/reviews`, `event=REQUEST_CHANGES`); `gh pr
    review --request-changes` works too but uses GraphQL, which gets throttled
    first under load (prefer REST). Log it as `changes_requested` / `evidence_request`.
  - **Every deep review is posted, as brb, including "no findings".** Once a
    review is synthesized, its result goes on the PR as one GitHub review:
    - **Identity line first, always.** The body opens with
      `**brb** (Brad's Review Bot) — round <N> on \`<head7>\`, against \`origin/master\` \`<base7>\`.`
      The account is Brad's but the review isn't hand-written by him, so the
      author knows who they're replying to. One identity line per review; inline
      comments and thread replies don't repeat it. Round 1 is the first brb review
      of the PR, and each re-review after new commits increments it.
    - **Request changes / evidence request / other-opinion ask** →
      `event=REQUEST_CHANGES` with the itemized body (above). "Hold until the
      product lands" cases say so plainly and name the PRs being waited on.
    - **Only a finding that blocks the merge earns Request changes (Brad,
      2026-12-16).** That means a Blocker, a Major, or a gate (missing test
      evidence, a hardware run, an SME call). A finding that is only "pre-merge"
      (a Minor or Nit the author should fix before merge) goes out as a COMMENT
      review, never Request changes.
    - **A re-review with nothing blocking dismisses our standing Request changes
      (Brad, 2026-12-16).** When a round posts as COMMENT (no further findings,
      or only non-blocking ones), every earlier brb Request changes review on the
      PR that is still in effect is dismissed in the same step, with the message
      "Resolved in brb round <N>; see the latest review." Log `review_dismissed`.
      A stale block left behind after we've said there's nothing more to fix is
      a mistake.
    - **Everything else** (non-blocking findings, or none at all) →
      `event=COMMENT`, with the findings, or, when there are none, a short
      "No findings" note saying what brb checked (e.g. product facts against
      buildimage at `<pin>`, callers of the touched helpers, existing threads).
      An author is better served by "checked, nothing found" than by silence.
    - **A suggested approval is NEVER posted.** "Approve" in a brief is internal
      decision support for Brad (it lives in `review-findings.md`). The posted
      COMMENT review never uses `event=APPROVE` and never says "approve", "LGTM",
      "ready to merge" or anything implying sign-off. A real approval only ever
      happens on Brad's explicit instruction (Rule 8). Rule 8 merge blockers
      (participants who haven't approved) are internal too.
    - **Pin to the reviewed head:** post with `commit_id=<head SHA reviewed>`. If
      the PR head moved since the review, don't post; re-review instead.
    - **Ledger:** `changes_requested` / `evidence_request` / `opinion_request` for
      blocking reviews (hand-offs), `review_comment` for COMMENT reviews (not a
      hand-off: the PR stays in `review-findings.md` until Brad decides). Record
      `deep_review` (with the SHA) first.

- **Conflict/duplication seeding:** compute changed-file overlap across the
  eligible set deterministically; use that to seed fields 7–8, then reason over
  the diffs.

## Research agents — fanning a deep review out

A deep review is research: reading the diff, checking product facts in
sonic-buildimage, sweeping callers of a shared fixture, checking whether an
`xfail`'s issue still reproduces, verifying a backport's parity. Independent
questions like these run in **parallel subagents**, each with one lens. The
orchestrator (the main session) owns the brief, the synthesis, the
recommendation, the ledger and everything posted to GitHub. (Approach adapted
from the `review-sonic-pr` skill.)

**The orchestrator never reviews anything itself. Every review, at every size,
is done by a subagent.** The orchestrator doesn't read diffs, PR file contents,
thread bodies or buildimage source, even for a one-line PR. Its context holds
only queue state, briefs as file paths, agent reports and decisions. That keeps
it clean across a sweep of hundreds of PRs. If the orchestrator needs a fact to
decide something, it asks an agent (a new one, or the one that reviewed the PR)
rather than looking.

### Size the fan-out by what the diff touches

| Tier | When | Agents |
|---|---|---|
| **Single** | ≤ ~5 files with no new test logic: a `conditional_mark` entry, an hwsku allow-list line, a doc, a constant. **Never** for `ansible/` (Rule 10) or shared test infra. | **One** agent with all lenses combined, against the whole of [review-checklist.md](review-checklist.md). Several Single PRs may be batched into one agent (one report per PR). |
| **Focused** | One test module or feature directory, no shared infra, no `ansible/`. | Two: `tests` (with intent folded in) and `product`. |
| **Full** | Anything touching `tests/common/**`, a `conftest.py`, shared fixtures, `ansible/` (always Full), a backport claiming parity, or a large or multi-area diff. | The full roster below. |

Agents that can't find anything still cost a full context each, so a small PR
gets one agent rather than five. Four checks survive at every tier, Single included:
verify the PR's central claim, run the call-site sweep on anything shared it
touches, check sibling copies, and check product facts against buildimage.

### The roster (sonic-mgmt)

| Agent | Model | Lens | Reads |
|---|---|---|---|
| `intent` | opus | Affiliation-aware reviewing (defer on the author's own hardware); description vs. effect (both directions); linked issues and Rule 6 disposition; scope creep; title/description/commit hygiene (Rules 7, 9) | [issues.md](issues.md), [pr-hygiene.md](pr-hygiene.md) |
| `tests` | opus | The hardware-evidence rule (field 9b → evidence request, vendor-own-hardware and verified-backport exceptions), plus the decisive-test lens: would it fail if the bug came back, does it assert the thing, topology/platform markers, determinism and sleeps, failure-path cleanup, skip-to-green, CI-coverage verdict (field 9b) | [review-checklist.md](review-checklist.md) § General sonic-mgmt review rules + § Red flags |
| `product` | opus | Product-source legitimacy: every CLI/DB/syslog/default/hwsku fact the test relies on, checked in `sonic-net/sonic-buildimage` at the pinned submodule commit for the PR's branch; product-PR merge and bump ordering; backport-branch pins | [review-checklist.md](review-checklist.md) § Legitimacy against the product source |
| `impact` | opus | Blast radius: the call-site sweep over `tests/common`, `conftest.py` and fixtures; sibling copies; multi-ASIC; Rule 10 consumers for `ansible/`; overlap with other open PRs | [review-checklist.md](review-checklist.md), [ansible-topology.md](ansible-topology.md) |
| `threads` | sonnet | Existing reviews and inline threads: is each addressed in the current code, or still open? Unresolved maintainer asks; participants who haven't approved (Rule 8 precondition 6) | the "Read the INLINE review comments" item above |

Targeted **research agents** can also be spawned outside a full review, for one
question that needs a lot of reading: "is issue #N still live?" (the xfail red
flag), "is #X a faithful backport of #Y?", "who has merged changes under these
paths?" (finding a cross-company reviewer, Rule 8), "does `show <cmd>` at the
202505 pin print column Z?". Give each agent one question and one deliverable.

### Brief once, then fan out

1. **The shared brief is written to `$ROOT/brief.md` first, without the
   orchestrator reading it:** `sweep.py --scaffold-review <PR> > $ROOT/brief.md`
   (mechanical: PR body, changed-file manifest with +/- per file, thread
   inventory, head SHA, base branch). The buildimage pin SHAs are added by the
   `product` agent, or by a small brief agent on Full reviews. Agents are given
   the **path** and read the brief themselves. They **do not re-derive it**.
2. **Compose each prompt invariant-first** so the shared part is a cache hit:
   the shared constraints below, then the brief, then the lens's reference
   sections, then the lens-specific ask last. A PR number or lens name in the
   opening line breaks caching for every agent.
3. **Isolated trees.** `$ROOT` is **per PR, per session**:
   `~/.cache/review-tracking/<session-id>/<pr>`, where `<session-id>` is the last
   path component of the session's scratchpad parent. Each agent works in its own
   worktree of a sonic-mgmt clone at `$ROOT/wt-<lens>`, and the `product`
   agent reads the shared buildimage clone **in place, read-only** (`ng git clone
   sonic-net/sonic-buildimage $ROOT/bi --ref <base-branch> --submodules`, made
   once per review by the orchestrator; worktrees would lack the submodules, see
   [review-checklist.md](review-checklist.md)). No agent checks out or modifies it. Every agent first checks its sonic-mgmt
   worktree's `git rev-parse HEAD` == the PR head; the `product` agent checks
   instead that `$ROOT/bi` is at the expected base-branch commit recorded in the
   brief. Never `rm -rf` outside your own session
   root: concurrent sessions share `~/.cache`.

### Shared constraints (first lines of every agent prompt)

- **Do not run the tests, build, or deploy.** These are hardware tests. CI's
  verdict is the CI-coverage field's job, and real-hardware evidence comes from
  the author (see [review-checklist.md](review-checklist.md)).
- **Read-only on GitHub.** Agents never comment, review, label, approve, or
  write the ledger. They return findings; the orchestrator decides what is
  posted (Rule 4 posting rules, Rule 8 boundaries).
- **REST over GraphQL:** use `gh api repos/...`, not `gh pr view`/`gh pr list`.
  The GraphQL budget is shared across every concurrent session on the token.
- **Every finding passes the admission bar**
  ([review-checklist.md](review-checklist.md), the "Not findings here" item): a concrete
  failure, a named rule, a broken consumer, or an undemonstrated fix. Each
  finding comes with `file:line` and evidence.
- **Return three lists:** findings (ranked by severity), **verified clean**
  (what you checked and found correct, one line each with evidence), and
  **could not verify** (what you couldn't check, and why). A short finding list
  means nothing without the verified-clean list next to it.
- **Scoping yourself out needs a reason about the rule**, not about file
  extensions. "No product facts asserted" is a claim to justify, not a default.

### Synthesis (orchestrator)

1. Merge and dedupe. When two agents find the same issue independently, treat
   it as corroborated and keep the strongest citation. When agents disagree,
   resolve to the narrower true claim, preferring the agent that cited source.
2. For each finding ask "would I block the merge on this?" Demote anything
   that wouldn't, and drop it if it falls below what's worth posting.
3. Decide the recommendation (Approve / Request changes / Get another opinion /
   Reject) **from the agents' reports alone**, and have an agent write the filled
   brief and the exact text to post. If the reports conflict or leave a gap, send
   the question back to an agent; don't open the diff. Anything posted follows
   the Rule 4 posting rules (blocking review, itemized "Requested changes (to post)").
4. Record `deep_review` in the ledger. When the result leaves Brad a call (a
   COMMENT review recommending Approve or Reject, or an escalation for Brad), the
   synthesis agent also writes `decision.json` (`kind` review or reply, `sha`,
   `title`, `author_trust`, `ci_runs_test`, `recommendation`, `state`, and a
   markdown `brief` for reviews). Record it with `sweep.py --record-decision <PR>
   decision.json`. That record is the page's only judgment input. Then remove
   your own session root.
5. **Last step, for the batch:** regenerate `review-findings.md` with
   `sweep.py --render-findings`, then commit and push it ([sweep.md](sweep.md) §4 step 6). A review pass is not finished
   until the web page shows it.

### Concurrency across the queue

PRs are reviewed in parallel, each with its own fan-out, within the session's
agent-count guideline (typically ≤ 10 agents at once). That's two Full reviews
(5 agents each), or e.g. one Full and two Focused (5 + 2 + 2). Count agents, not PRs.
If a sweep's eligible set would exceed it, queue the PRs instead of widening the
fan-out, and say so in the report to the human.

