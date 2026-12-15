# Chassis PRs (Rule 11)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 11 — Chassis PRs belong to the chassis team: review, never merge
Chassis-related PRs (and their linked issues) are owned by the chassis team.

- **What counts:** a PR that touches chassis/VOQ/T2 code or tests (paths or
  titles matching `chassis`, `supervisor`, `linecard`/`line card`, `voq`, or `t2`
  topologies such as `topo_t2*` and `topology("t2")`), or that carries a chassis
  label, or that the chassis team already owns per its reviewers. `sweep.py`
  flags these with `CHASSIS_RE`, minus `CHASSIS_EXCLUDE_RE` for known generic
  hits: the platform-API `chassis` class that every fixed switch implements
  (`tests/common/helpers/platform_api/`, `tests/platform_tests/api/`) and
  `supervisord`/`update_supervisor`.
- **The flag is a heuristic; reading decides.** If reading the PR shows it isn't
  chassis work (e.g. "chassis" means the platform-API object on a pizza box), a
  human can clear it with `sweep.py --merge <PR> --not-chassis "<reason>"`. That
  records a `chassis_override` ledger entry, and later merges of that PR skip the
  chassis gate. The agent never passes `--not-chassis` on its own judgment.
- **Precedence:** Rule 11 beats `triage-Nexthop`. A labelled chassis PR is still
  the chassis team's: we review it and never merge it.
- **We may:** deep-review, post review comments, request changes, and run the
  autonomous hygiene nudges (conflict ping, `/azp run`, CI-fail, commit-message).
  If a human tells us to approve one, we post the APPROVE review and the approval
  summary comment.
- **We never merge it** — not even with every precondition met. "Approve ⇒ merge"
  (Rule 8) does **not** apply: approval is our review verdict, and the merge is
  the chassis team's call. Say so in the approval summary ("merge left to the
  chassis team"). `sweep.py --merge` refuses chassis PRs.
- **We don't close their linked issues** (Rule 6) — that's the chassis team's call.
- In `review-findings.md`, tag these rows **[chassis]**. Once we've approved one,
  the merge refusal records `chassis_handoff`, which keeps it out of the findings
  doc and the merge-pending retry for good. A chassis PR we requested changes on
  follows the normal hand-off rules.

### Rule 11b — SmartSwitch PRs: approve, never merge
We are not authorized to merge SmartSwitch PRs (DPU, DASH, SmartSwitch HA).

- **What counts:** a title, label or file path matching `smartswitch` /
  `smart_switch`, `dpu`, `dash`, or an `ha/` directory (`tests/ha/`,
  `tests/common/ha/`). `sweep.py` flags these with `SMARTSWITCH_RE`.
- **We may** do everything Rule 11 allows: review, request changes, nudges, and,
  when a human says to, post the APPROVE review with the approval summary. Say in
  the summary that the merge is left to the SmartSwitch maintainers.
- **We never merge it.** `sweep.py --merge` refuses it and, once we've approved,
  records `smartswitch_handoff`, which keeps it out of the merge-pending retry.
  There is no override flag; if the heuristic misfires, a human merges by hand.
