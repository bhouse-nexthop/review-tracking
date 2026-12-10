# Chassis PRs (Rule 11)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 11 — Chassis PRs belong to the chassis team: review, never merge
Chassis-related PRs (and their linked issues) are owned by the chassis team.

- **What counts:** a PR that touches chassis/VOQ/T2 code or tests — paths or
  titles matching `chassis`, `supervisor`, `linecard`/`line_card`, `voq`,
  `t2` topologies (`topo_t2*`, `topology("t2")`), `macsec` on chassis — or that
  carries a chassis label, or that the chassis team already owns per its
  reviewers. `sweep.py` flags these (`CHASSIS_RE`); confirm by reading it, since
  a passing mention of "chassis" in a shared helper doesn't make it theirs.
- **We may:** deep-review, post review comments, request changes, and run the
  autonomous hygiene nudges (conflict ping, `/azp run`, CI-fail, commit-message).
  If a human tells us to approve one, we post the APPROVE review and the approval
  summary comment.
- **We never merge it** — not even with every precondition met. "Approve ⇒ merge"
  (Rule 8) does **not** apply: approval is our review verdict, and the merge is
  the chassis team's call. Say so in the approval summary ("merge left to the
  chassis team"). `sweep.py --merge` refuses chassis PRs.
- **We don't close their linked issues** (Rule 6) — that's the chassis team's call.
- In `review-findings.md`, tag these rows **[chassis]** and drop them once we've
  posted our review (approve or request changes) — the rest is theirs.
