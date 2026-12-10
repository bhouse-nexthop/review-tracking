# Issue linkage & close-on-merge (Rule 6)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 6 — Issue linkage & manual close on merge
We track every issue a PR references so that, **if/when we approve and merge the
PR, any issue the PR explicitly *fixes* (closing keyword) that GitHub will not
auto-close gets closed manually.** Issues merely *mentioned* (no closing keyword)
are tracked but never closed.

- **Detection (every sweep):** parse the PR body (and title) for issue
  references — `#N`, `owner/repo#N`, and full `…/issues/N` URLs — and note
  whether each is preceded by a **closing keyword**
  (`close[sd]?`, `fix(es|ed)?`, `resolve[sd]?`).
- **Resolve each reference's type/state via the API** — a bare `#N` is often a
  reference to *another PR* or a "based-on" note, **not** an issue this PR
  fixes. Only `type == issue` references are close candidates; ignore PR refs.
- **The closing keyword is the author's statement of intent — and the ONLY license
  to close.** We close an issue on merge **only** when the PR body/title explicitly
  says it *fixes/closes/resolves* that issue. A reference **without** a closing
  keyword is a plain mention — a gating issue (an xfail/skip gated on the issue
  staying **open**), a "related:" pointer, "based on", history — and must **never**
  be closed. (This bit us 2026-06-16: closing the no-keyword `#24558` on merge
  deactivated the very xfail the PR added. Absence of a keyword = do not touch.)
- **Classify each linked issue:**
  | Case | GitHub auto-closes on merge? | Our action on merge |
  |------|------------------------------|---------------------|
  | Same-repo issue **+ closing keyword**, merged to default branch | **Yes** | none (verify it closed) |
  | Same-repo issue **+ closing keyword**, merged to a **non-default** branch | No | **manual close** |
  | **Cross-repo** issue **+ closing keyword** | **No** (GitHub never auto-closes across repos) | **manual close** |
  | Issue referenced with **no closing keyword** (same- or cross-repo) | No | **none (track only — NEVER close)** |
  | Reference is a PR, or a vague "related to" | n/a | none (track only) |
- **On merge:** for each close candidate (keyword-fixed issue that GitHub won't
  auto-close), `gh issue close <ref> -c "Resolved by <repo>#<pr> (merged)."` and
  record an `issue_close` ledger entry. Never close an issue before the PR is
  actually merged; never close one GitHub already auto-closed; **never close one the
  PR didn't claim to fix.**
- **Caveat:** auto-close only fires when the PR merges to the **default branch**.
  A PR merged to a release branch (e.g. `202xxx`) will **not** auto-close even a
  same-repo keyword issue → treat as manual close.
