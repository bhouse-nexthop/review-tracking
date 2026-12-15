# Ansible / topology changes (Rule 10)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

### Rule 10 — Ansible / topology changes: stricter review (higher blast radius)
An Ansible change is riskier than a test change: `ansible/` is what deploys
testbeds, defines topologies, and configures DUTs and VMs, so a mistake there breaks
many tests on many testbeds at once — and the PR-gate CI deploys only a few
topologies, so a green check says little.

- **What counts:** **any** change under `ansible/` — topology definitions
  (`ansible/vars/topo_*.yml`), testbed definitions, roles, playbooks, modules
  (`ansible/library/**`), plugins, templates, `group_vars`/`host_vars`, and
  `testbed-cli.sh`. `sweep.py` flags every such PR (`TOPO_FILE_RE = ^ansible/`).
- **Always a deep review**, whatever the size — never a skim, never "trivial".
- **No vendor-own-hardware or trust shortcut.** The Rule 4 vendor-own-hardware
  exception and a High/Expert author trust level do **not** waive anything here.
  **The only exception to the evidence requirement is the validated-pattern
  exception** ([review-checklist.md](review-checklist.md) § Hardware evidence):
  a required API change applied the same way at every site, where a passing
  test covers each distinct form and we verified the rest follow it. Brand-new
  files (even ones nothing references yet) and verified backports still need
  evidence.
- **Modifying something shared → check who uses it.** For a topology, list the
  testbeds and tests keyed on it (grep `topo_name`/`topology(...)`/conditional
  marks) and judge whether the VM/port/VLAN/IP layout they depend on changes. For
  a role, playbook, module or template, find every playbook, test fixture and
  topology that invokes it and check the change is safe for all of them, not just
  the author's case. A layout change to a shared topology, or a behavior change
  to a widely-used role/module, is **Get another opinion** at minimum, with its
  owners recruited.
- **Evidence required before merge:** proof the affected deploy/config path
  actually works — `add-topo`/`deploy-mg` (or the changed playbook) succeeding on
  a real or KVM testbed — **and** a passing sanity run after it. If CI exercised
  that exact path and topology, name the job instead. Without it, post a blocking
  `evidence_request`.
- **Backports of Ansible changes** follow the same bar: deploy + sanity
  evidence **on the target branch**. The Rule 4 verified-backport exception does
  **not** apply to `ansible/`. (In practice, Rule 12 routes backports to the
  release managers before review.)
- **Merge:** `sweep.py --merge` refuses any PR touching `ansible/` unless
  `--topology-validated` is passed, which the agent only passes once the evidence
  above is recorded in the brief and ledger.
