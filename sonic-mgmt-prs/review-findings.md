# Deep-review findings — sonic-net/sonic-mgmt

**PRs awaiting our action**, sorted by recommendation. Each PR links to its brief (click, read, back, next). A PR leaves this doc once it is **approved or merged**, or **handed back to the author** (changes, info or evidence requested, conflicting, COI-waiting). Full state and history live in `actions.jsonl` and git. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing; see the CI column). _"Approve" here is internal decision support for Brad. It is never posted, and approval is the human reviewer's call._

**Tally (33):** Approve 23 · Approve with nits 0 · Get another opinion (COI) 1 · Needs human decision 2 · Re-review pending 7

_2026-12-10 sweep: full `--apply` run with the new infrastructure-failure rule: 63 `/azp run`, 52 CI-fail notices, 44 infrastructure failures held, 12 conflict pings, 2 ticklers, 1 backport route. Deep reviews over the whole eligible queue, all posted as brb (97 Request changes and 24 Comment in the ledger; suggested approvals are never posted). Corrections posted on #26530, #27992 and #28405, retracting wrong CI-fail notices. #29698 (Comment review posted today) has since merged and is dropped._

## Recommendations

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation |
|----|-------|----------------|---------------|------------------|
| [#29573](#pr-29573) | [GCU] Skip Redfish CACL checkpoint setup on non-BMC DUTs | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: mirrors existing BMC gate; no other reviewers |
| [#29580](#pr-29580) | Make IPv6 subnet decap route setup idempotent | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: `route add` → `replace`; IPv4 twin left as follow-up |
| [#29585](#pr-29585) | [acl] Wait for ARP responder readiness | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: reuses #29340 ready-file; one nit |
| [#29743](#pr-29743) | [vpp] Enable test_stress_routes on sonic-vpp | dypet / Cisco / High | Yes | **Approve**: data-only; yue-fred-gao approved; `.azure-pipelines/` needs code-owner |
| [#29772](#pr-29772) | [gcu] Enable Monit refresh for BGP listener tests | zypgithub / NVIDIA / High | Yes | **Approve**: 2-line opt-in marker with precedent |
| [#29831](#pr-29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC / Microsoft / High | Yes (incl. multi-ASIC) | **Approve**: skip removal plus per-ASIC backup fix |
| [#29347](#pr-29347) | [vpp] Enable T0 SONiC-VPP BGP tests | dypet / Cisco / High | Yes | **Approve**: two cross-company approvals; description omits 7 removed marks |
| [#29774](#pr-29774) | [vpp] Enable management VRF tests on T0 and T1-LAG on sonic-vpp | dypet / Cisco / High | Yes | **Approve**: will conflict with #28772 on the Py3 fix |
| [#27126](#pr-27126) | Ensure teardown on reload failure for setup_po2vlan fixture | ytzur1 / NVIDIA / High | Partial | **Approve**: rewrite squash message (drop "kill teamd") |
| [#29582](#pr-29582) | Fix orchagent logrotate neighbor cleanup | mssonicbld / Microsoft (AI) / Expert | Partial | **Approve**: multi-ASIC line checked by analogy only |
| [#29786](#pr-29786) | [crm] Move test_crm_nexthop_group routes off neighbor IPs | isiddeeq-cisco / Cisco / High | Partial (+ HW) | **Approve**: cisco-8000 before/after posted |
| [#29605](#pr-29605) | [fdb]: Send test_fdb_mac_move ARPs to the VLAN MAC and pin mux on dualtor | yyynini / Microsoft / Expert | Partial (+ HW) | **Approve**: no findings; active-standby HW run |
| [#29512](#pr-29512) | [link_flap] Ignore FRR Buffer data in cont link flap memory check | nferber1 / NVIDIA / Unproven | Partial (+ HW) | **Approve**: unbounded subtraction is a non-blocking Minor |
| [#29825](#pr-29825) | [qos][dualtor] Fix freeze_mux_for_qos teardown order | lolyu / Microsoft / Expert | Partial (+ HW) | **Approve**: dualtor-aa HW run; description misattributes linkmgrd cause |
| [#29829](#pr-29829) | [copp]: Skip test_trap_neighbor_miss on dualtor topologies | lolyu / Microsoft / Expert | Partial (+ HW) | **Approve**: restores skip lost in #28359; supersedes open #29729 |
| [#28029](#pr-28029) | Fix shared PDB/PSU API base collection | xwjiang-ms / Microsoft / Expert | No (collection fix) | **Approve**: both reviewers approved; close #29318/#29319 |
| [#27181](#pr-27181) | [qos] Skip DPC backplane ports in traditional buffer test | prabhataravind / Microsoft / Expert | No (+ author rerun) | **Approve**: matches product DPC design; has `automerge` |
| [#29648](#pr-29648) | [HFT] Test several object types in one profile | weiguo-nvidia / NVIDIA / Expert | No (vendor HW) | **Approve**: HW result is from previous revision |
| [#29828](#pr-29828) | [watermark]: Restore queue blocking scheduler after each case | lolyu / Microsoft / Expert | No (+ HW) | **Approve**: coordinate landing order with #29603 |
| [#25058](#pr-25058) | [HA][smartswitch] Make get_pending_operation_id() atomic | AkeelAli / unknown / Medium | No (text-only HW) | **Approve**: CI stale (07-07); 3 dismissed approvals need re-approval |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 |
| [#29034](#pr-29034) | MGMT T2 Virtual Switch: write the chassis app db address to correct location | peterbailey-arista / Arista / High | Yes (T2 KVM) | **Approve**: chassis, review only, never merge |
| [#29286](#pr-29286) | crm: enable available-resource tests on LT2 | bingwang-ms / Microsoft / Expert | No (+ HW) | **Approve**: `chassis` label looks false ("lt2"); `--not-chassis` is your call |
| [#23283](#pr-23283) | test_qos_sai: prevent cascading failures after fixture error | darius-nexthop / NextHop / Medium | Partial (off-gate) | **Get another opinion (COI)**: StormLiangMS re-review pending; NextHop can't self-approve |
| [#29002](#pr-29002) | Skip ARP L3 RX_DRP checks on broadcom-dnx | rawal01 / Nokia / High | Partial/No | **Needs human decision**: skip hides vendor DNX defect (#17139); our blocking review posted |
| [#29779](#pr-29779) | [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping | ediwibowo-msft / Microsoft / High | Partial | **Needs human decision**: apply `--not-chassis`? (our evidence request posted) |
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | honllum | — | **Re-review pending**: yxieca posted an AI review with blocking issues 2026-07-08, after our 06-10 conflict ping |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | snappi_tests: verify pfcwd not triggered on Cisco in absence of traffic | dcaugher | — | **Re-review pending**: author replied 2026-12-10 to today's conflict ping (unhappy at the wait); not rebased yet, still conflicting |
| [#20818](https://github.com/sonic-net/sonic-mgmt/pull/20818) | [cisco] tweak lossless drop tuning pkts value | dcaugher | — | **Re-review pending**: author rebased and replied "Done." 2026-12-10; CI then failed on the new head (CI-fail notice posted) |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | qiluo-msft | — | **Re-review pending**: deepak-singhal0408 said 2026-09-03 the enhancement is no longer needed (likely close) |
| [#24685](https://github.com/sonic-net/sonic-mgmt/pull/24685) | Modify test_sfp_util.py to run interfaces data commands in bulk | IdanharelNV | — | **Re-review pending**: dprital asked AntonHryshchuk to review 2026-08-05; no longer conflicting (now `blocked`) |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | ytzur1 | — | **Re-review pending**: author posted the raw minigraph we asked for 2026-07-22; AntonHryshchuk approved 07-30; dprital asked us to approve 08-05; rgarofano-arista asked how it was tested 2026-12-08 |
| [#27992](https://github.com/sonic-net/sonic-mgmt/pull/27992) | [snappi] Fix fabric counter checks for non-chassis DNX DUTs | amitpawar12 | — | **Re-review pending**: author correctly said 2026-12-10 the CI failure was infrastructure; we posted a correction and re-ran CI today. Author also says vmittal-msft's findings are addressed (12-09) |

---

## Briefs

_Same order as the table. Every Approve PR below has a non-blocking brb Comment review (round 1) posted at the current head on 2026-12-10. Re-review rows have no brief._

<a id="pr-29573"></a>

### [PR #29573](https://github.com/sonic-net/sonic-mgmt/pull/29573) — [GCU] Skip Redfish CACL checkpoint setup on non-BMC DUTs
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** The skip mirrors the BMC gate already in the test body, so the set of skipped runs is unchanged. Not skip-to-green.
- **Type / complexity:** Bug fix (test applicability) / Low, 1 file, +7/-1.
- **Summary:** `setup_env` in `generic_config_updater/test_cacl.py` skips `test_cacl_redfish_feature_gating` on non-BMC DUTs before taking a checkpoint, avoiding a pointless checkpoint/rollback that exposed a flaky teardown read.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none seen. **Linked issues:** none.
- **CI runs the test?** Yes. KVM DUTs are non-BMC, so CI runs exactly the new branch; all checks green.
- **Posted (non-blocking):** the same flaky teardown still hits every other case: the CACL-table read after rollback has no `wait_until`, and `get_cacl_tables` ignores `show acl table` failures. Follow-up PR.

[↑ back to recommendations](#recommendations)

<a id="pr-29580"></a>

### [PR #29580](https://github.com/sonic-net/sonic-mgmt/pull/29580) — Make IPv6 subnet decap route setup idempotent
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, strictly-better one-liner, demonstrated with a seeded stale route.
- **Type / complexity:** Bug fix (fixture robustness) / Low, 1 file, +1/-1.
- **Summary:** `setup_IPv6_SLB_connection` in `decap/test_subnet_decap.py` uses `ip -6 route replace` instead of `add`, so a stale /128 no longer fails with "File exists".
- **Reviews:** none. **Matches description:** Yes ("idempotent" slightly overstated). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0, dualtor, t1-lag; `impacted-area-kvmtest-t0` green at head).
- **Posted (non-blocking):** the IPv4 twin (`:307`) has the same `route add` collision; the neighbouring `addr add` / `neigh add` and the missing `try/finally` can still leak state.

[↑ back to recommendations](#recommendations)

<a id="pr-29585"></a>

### [PR #29585](https://github.com/sonic-net/sonic-mgmt/pull/29585) — [acl] Wait for ARP responder readiness
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, CI-exercised fix for a real startup race, reusing the merged #29340 readiness marker.
- **Type / complexity:** Bug fix (test flake) / Low, 1 fixture, +32/-25.
- **Summary:** `populate_vlan_arp_entries` in `acl/test_acl.py` starts `arp_responder` with `--ready-file`, waits up to 60 s for the marker before pinging, and moves teardown into `finally`.
- **Reviews:** none. **Matches description:** Yes, except the stale-state cleanup claim (see nit). **Conflicts / dups:** none (#29570 is the separate drop-counter variant). **Linked issues:** "Related: #29569" (closed); nothing closes.
- **CI runs the test?** Yes (t0, t1-lag, t0-vpp, t1-lag-vpp; traffic runs on t0-vpp).
- **Posted (nit):** `ptfhost.copy` / `ptfhost.template` (`:722-728`) sit before the `try:`, so a failure there skips the cleanup.

[↑ back to recommendations](#recommendations)

<a id="pr-29743"></a>

### [PR #29743](https://github.com/sonic-net/sonic-mgmt/pull/29743) — [vpp] Enable test_stress_routes on sonic-vpp
- **Author / affiliation / trust:** dypet / Cisco (VPP contributor) / High
- **➡ Recommendation:** **Approve.** Data-only, correct, CI green with the test collected on both VPP jobs.
- **Type / complexity:** Test enablement / Low, 2 files, +2/-11.
- **Summary:** Removes the VPP skip of `stress/test_stress_routes.py` and adds it to the `t0-vpp` and `t1-lag-vpp` PR lists.
- **Reviews:** yue-fred-gao APPROVED at head. No inline threads. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (build 1299742 lists it for both VPP jobs; both green). CRM asserts run on VPP, so not skip-to-green.
- **Posted:** no findings; noted it adds about 11-13 min to each VPP PR job.
- **Before merging:** `.azure-pipelines/pr_test_scripts.yaml` has no qualified approver yet (needs a code owner).

[↑ back to recommendations](#recommendations)

<a id="pr-29772"></a>

### [PR #29772](https://github.com/sonic-net/sonic-mgmt/pull/29772) — [gcu] Enable Monit refresh for BGP listener tests
- **Author / affiliation / trust:** zypgithub / NVIDIA / High
- **➡ Recommendation:** **Approve.** Two-line opt-in with precedent in six other modules.
- **Type / complexity:** Test-infra improvement / Low, 2 files, +2/-0.
- **Summary:** Adds `pytest.mark.enable_monit_refresh` to `generic_config_updater/test_bgpl.py` and registers the marker in `pytest.ini` (which also silences the unknown-mark warning for the six existing users).
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0 and t0-vpp; kvmtest green).
- **Posted (nit):** link a run that actually hit the stale-Monit failure.

[↑ back to recommendations](#recommendations)

<a id="pr-29831"></a>

### [PR #29831](https://github.com/sonic-net/sonic-mgmt/pull/29831) — [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Both tests now really run on multi-ASIC in gating CI, and the per-ASIC backup fix is correct.
- **Type / complexity:** Test enablement plus fixture fix / Low, 2 files, +12/-6.
- **Summary:** Removes the `is_multi_asic` skip from `db_migrator/test_migrate_dns.py` and `dns/test_dns_resolv_conf.py`; backs up and restores per-ASIC `config_db{N}.json` around the minigraph reload.
- **Reviews:** Copilot bot only; six requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes, including `impacted-area-kvmtest-multi-asic-t1` (17 pass / 7 skip / 0 fail).
- **Posted (non-blocking):** migrate_dns cases 01/04 use a flat golden config, not the namespaced multi-ASIC format; restore should use `range(num_asics())`; drop the Copilot trailer.
- **Note:** `test_dns_resolv_conf` is `topology("any")`, so it will now reload physical multi-ASIC T2 linecards that used to skip. 202511 backport is for release managers.

[↑ back to recommendations](#recommendations)

<a id="pr-29347"></a>

### [PR #29347](https://github.com/sonic-net/sonic-mgmt/pull/29347) — [vpp] Enable T0 SONiC-VPP BGP tests
- **Author / affiliation / trust:** dypet / Cisco / High
- **➡ Recommendation:** **Approve.** Product facts check out, CI ran every enabled case green, and all reviewer asks are addressed.
- **Type / complexity:** Test enablement plus bug fix (shared `tests/common/devices/eos.py`) / Low-Med, 6 files, +26/-67.
- **Summary:** Enables 10 more BGP modules on t0-vpp, adjusts VPP marks and the speaker byte-count expectation, and fixes the converged-cEOS loopback rewrite in `eos.py`.
- **Reviews:** yue-fred-gao (12-04) and vitor-arista (Arista, 12-08) APPROVED at head; both of yue-fred-gao's threads addressed. Author pinged lolyu to merge.
- **Matches description:** Partial. Commit 5093209 also removes 7 VPP marks and a guard UT, which widens t1-lag-vpp too; the body doesn't say so. **Conflicts / dups:** none. **Linked issues:** none close; #27487 should be closed separately.
- **CI runs the test?** Yes (t0-vpp and t1-lag-vpp plans clean; eos.py path exercised).
- **Posted (non-blocking):** describe the removed marks; show the suppress_fib perf/stress cases don't flake in the t1-lag-vpp gate; four small nits.
- **Before merging:** qualified-approval bot shows 2/6 files still need a code-owner approval.

[↑ back to recommendations](#recommendations)

<a id="pr-29774"></a>

### [PR #29774](https://github.com/sonic-net/sonic-mgmt/pull/29774) — [vpp] Enable management VRF tests on T0 and T1-LAG on sonic-vpp
- **Author / affiliation / trust:** dypet / Cisco / High (VPP is the author's own platform)
- **➡ Recommendation:** **Approve.** Correct, CI covers exactly the targets it enables, non-VPP behaviour unchanged.
- **Type / complexity:** Test enablement plus Py3 bug fix / Low, 4 files, +16/-27.
- **Summary:** Enables `mvrf/test_mgmtvrf.py` on t0-vpp and t1-lag-vpp, fixes `bytes(str)` in the PTF HTTP helper, drops redundant NTP fixtures, keeps warm/fast reboot skipped on VPP.
- **Reviews:** none (conditional-mark bot pinged StormLiangMS / wangxin / yxieca; no reply). **Matches description:** Yes.
- **Conflicts / dups:** #28772 (open) makes the same `temp_http_server.py` fix and rewrites much of the test; whichever lands second rebases. **Linked issues:** #3589 is the skip gate, never close.
- **CI runs the test?** Yes (build 1300926: 21 pass / 7 skip / 0 fail on each VPP job).
- **Posted (non-blocking):** existing `test_ntp` check can't fail under chrony (follow-up); reword the fast-reboot skip reason.

[↑ back to recommendations](#recommendations)

<a id="pr-27126"></a>

### [PR #27126](https://github.com/sonic-net/sonic-mgmt/pull/27126) — Ensure teardown on reload failure for setup_po2vlan fixture
- **Author / affiliation / trust:** ytzur1 / NVIDIA / High
- **➡ Recommendation:** **Approve.** Minimal cleanup guarantee in a shared fixture; success path unchanged, reload failures still reported.
- **Type / complexity:** Bug fix (teardown hardening) / Low, 1 file, +5/-3.
- **Summary:** In `tests/common/helpers/portchannel_to_vlan.py`, wraps the teardown `config_reload` in `try/finally` so `ptf_teardown` still runs if the reload raises.
- **Reviews:** RapaportOded (NVIDIA) APPROVED at head. **Matches description:** Yes (it says "teamd", but the PTF LAG is a kernel bond). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. All four consumers run in t0 CI (normal path); the failure branch can't be exercised, and the author ran an internal failure-injection test.
- **Posted (non-blocking):** the default squash message would record a "kill teamd" step that commit 2 reverted; fix the wording.
- **Before merging:** rewrite the squash message; qualified-approval bot shows 0/1 files covered.

[↑ back to recommendations](#recommendations)

<a id="pr-29582"></a>

### [PR #29582](https://github.com/sonic-net/sonic-mgmt/pull/29582) — Fix orchagent logrotate neighbor cleanup
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Root cause confirmed against stock iproute2; removes a setup error without touching the assertion.
- **Type / complexity:** Bug fix (setup robustness) / Low, 1 file, +4/-1.
- **Summary:** `orch_logrotate_setup` in `syslog/test_logrotate.py` flushes the fake neighbor with `nud all` (a plain flush skips PERMANENT entries) and runs it in the `asic<N>` namespace on multi-ASIC.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. Single-ASIC path runs in t0/t1-lag (green) and the author ran a seeded A/B 5/5. The multi-ASIC line is unconfirmed in CI but copies the form used two lines later.
- **Posted (nit):** multi-ASIC branch hasn't run in CI.

[↑ back to recommendations](#recommendations)

<a id="pr-29786"></a>

### [PR #29786](https://github.com/sonic-net/sonic-mgmt/pull/29786) — [crm] Move test_crm_nexthop_group routes off neighbor IPs
- **Author / affiliation / trust:** isiddeeq-cisco / Cisco / High
- **➡ Recommendation:** **Approve.** Trivial, symmetric fix; assertions unchanged.
- **Type / complexity:** Bug fix (test side) / Low, 1 file, +2/-2.
- **Summary:** `configure_nexthop_groups` in `crm/test_crm.py` puts the /32 routes on `3.x.y.z` instead of the neighbor's own `2.x.y.z`, avoiding the cisco-8000 route/neighbor key collision.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. KVM covers the templates; the cisco-8000 collision is covered by the author's before/after (2 failed + 5 errors → 5 passed).
- **Posted (nit):** `Signed-off-by` carries the GitHub handle, not a full name.

[↑ back to recommendations](#recommendations)

<a id="pr-29605"></a>

### [PR #29605](https://github.com/sonic-net/sonic-mgmt/pull/29605) — [fdb]: Send test_fdb_mac_move ARPs to the VLAN MAC and pin mux on dualtor
- **Author / affiliation / trust:** yyynini / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Every claim verified against source; HW evidence covers the path CI can't reach.
- **Type / complexity:** Bug fix (test only) / Low, 1 file, +11/-5.
- **Summary:** Sends the ARP flood to the VLAN MAC (on dualtor that's the RIF MAC, not `router_mac`), uses the same enumerated DUT throughout, and pins the mux on active-standby.
- **Reviews:** Copilot bot only; its two inline asks for active-standby results are answered by the 12-03 body edit. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. t0 and dualtor-aa-vpp in CI; active-standby toggle covered by the author's Cisco 8101 run (fanout FDB 87,576 → 12,096).
- **Posted:** no findings; optional follow-up for the same pattern in `fdb/test_fdb.py:275`.
- **Before merging:** strip `Co-authored-by` / `Copilot-Session` trailers. 202605 backport is for release managers.

[↑ back to recommendations](#recommendations)

<a id="pr-29512"></a>

### [PR #29512](https://github.com/sonic-net/sonic-mgmt/pull/29512) — [link_flap] Ignore FRR Buffer data in cont link flap memory check
- **Author / affiliation / trust:** nferber1 / NVIDIA / Unproven
- **➡ Recommendation:** **Approve.** Premise and parsing verified against FRR source at the pin; HW evidence supplied.
- **Type / complexity:** Bug fix (test measurement) / Low, 1 file, +19/-4.
- **Summary:** Subtracts FRR's `Buffer data` total (inflated 33-37 MiB by routeCheck's `show ip route json`) from each zebra/bgpd memory sample.
- **Reviews:** AharonMalkin (NVIDIA) APPROVED at head. **Matches description:** Yes (the body's numbers don't add up). **Conflicts / dups:** none.
- **Linked issues:** `Fixes #29629` (open, same repo); confirm it auto-closes after merge.
- **CI runs the test?** Partial. The parser runs against real FRR output in KVM; the race itself only on HW (202611 run with route_check looping).
- **Posted (non-blocking):** subtraction is unbounded and could also mask a real zserv backlog; description numbers; same pattern in the memory_utilization plugin.

[↑ back to recommendations](#recommendations)

<a id="pr-29825"></a>

### [PR #29825](https://github.com/sonic-net/sonic-mgmt/pull/29825) — [qos][dualtor] Fix freeze_mux_for_qos teardown order relative to dut_disable_ipv6
- **Author / affiliation / trust:** lolyu / Microsoft (dualtor owner) / Expert
- **➡ Recommendation:** **Approve.** Minimal ordering fix enforced by the fixture dependency graph, with physical dualtor-aa evidence.
- **Type / complexity:** Bug fix (shared QoS fixture) / Low, 1 file, +13/-5.
- **Summary:** Makes `freeze_mux_for_qos` module-scoped and orders it against `dut_disable_ipv6` so mux auto mode is restored after IPv6 comes back, and runs `config save -y` after `mode auto all` so `manual` isn't persisted.
- **Reviews:** Copilot bot only. **Matches description:** Code yes; the root-cause text (linkmgrd needs `::/0`) is wrong against linkmgrd source. **Conflicts / dups:** none. **Linked issues:** none (#28059, #29604 are PRs).
- **CI runs the test?** Partial. KVM resolves the fixture graph; mux recovery covered by an Arista-7050CX3 dualtor-aa run (202605, fixtures identical on master).
- **Posted (non-blocking):** correct the linkmgrd explanation; drop the Copilot trailer.

[↑ back to recommendations](#recommendations)

<a id="pr-29829"></a>

### [PR #29829](https://github.com/sonic-net/sonic-mgmt/pull/29829) — [copp]: Skip test_trap_neighbor_miss on dualtor topologies
- **Author / affiliation / trust:** lolyu / Microsoft (dualtor owner) / Expert
- **➡ Recommendation:** **Approve.** Restores the dualtor skip that #28359 removed; on dualtor, unresolved neighbors are tunnelled to the peer by design, so this is an applicability gate, not a mask.
- **Type / complexity:** Bug fix (test applicability) / Low, 1 file, +2/-1.
- **Summary:** Adds `'dualtor' in topo_name` as a skip condition for `test_trap_neighbor_miss` in `tests_mark_conditions.yaml`.
- **Reviews:** Copilot bot only. **Matches description:** Yes. **Linked issues:** none.
- **Conflicts / dups:** **overlaps open #29729** (xixuej), which edits the same hunk to skip only `dualtor-aa`. This PR is the broader, correct fix; #29729 should be closed as superseded once this lands.
- **CI runs the test?** Partial. CI confirms single-ToR t0 still runs; the author's physical dualtor run shows 4/4 skipped with the new reason.
- **Posted (non-blocking):** coordination note on #29729.
- **Before merging:** drop the Copilot trailer.

[↑ back to recommendations](#recommendations)

<a id="pr-28029"></a>

### [PR #28029](https://github.com/sonic-net/sonic-mgmt/pull/28029) — Fix shared PDB/PSU API base collection
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct and complete rename; removes 14 stray failing tests on HW runs.
- **Type / complexity:** Bug fix (collection) / Low, 4 files, +14/-14.
- **Summary:** Renames `TestPowerApi` to `PowerApiTestBase` so pytest stops collecting the imported base class a second time in `test_pdb.py` and `test_psu.py`.
- **Reviews:** caleb-nexthop and liamkearney-msft APPROVED at head; caleb's inline ask (fix test_psu.py too) addressed. **Matches description:** Yes. **Linked issues:** none (ADO only).
- **Conflicts / dups:** supersedes the author's own open #29318 and #29319 (PDB-only partial fixes).
- **CI runs the test?** No (`platform_tests/api` skipped on VS), but the effect is settled statically by pytest's `Test*` rule.
- **Posted (non-blocking):** 202611 has the same bug; close #29318/#29319.
- **Before merging:** strip the `Co-authored-by: Copilot` trailer; qualified-approval bot shows 0/4 files.

[↑ back to recommendations](#recommendations)

<a id="pr-27181"></a>

### [PR #27181](https://github.com/sonic-net/sonic-mgmt/pull/27181) — [qos] Skip DPC backplane ports in traditional buffer test
- **Author / affiliation / trust:** prabhataravind / Microsoft (SmartSwitch owner) / Expert
- **➡ Recommendation:** **Approve.** Minimal applicability gate that matches product design (DPC ports get no lossless PG), and still asserts that.
- **Type / complexity:** Bug fix / Low, 1 file, +6/-1.
- **Summary:** `test_buffer_pg` keeps admin-up DPC-role ports out of the "expect a lossless PG" branch.
- **Reviews:** bingwang-ms APPROVED at head (12-09). **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No (KVM skips non-mellanox/broadcom); the author reports a SmartSwitch rerun pass, accepted on owner trust plus product-source confirmation.
- **Posted (nits):** key on `pfc_enable` rather than `role`; commit lacks body and sign-off.
- **Note:** carries `automerge`, so it may merge on its own once gates clear.

[↑ back to recommendations](#recommendations)

<a id="pr-29648"></a>

### [PR #29648](https://github.com/sonic-net/sonic-mgmt/pull/29648) — [HFT] Test several object types in one profile
- **Author / affiliation / trust:** weiguo-nvidia / NVIDIA / Expert
- **➡ Recommendation:** **Approve.** Product facts verified; the only maintainer thread is addressed; vendor-own-hardware exception covers the missing CI.
- **Type / complexity:** Feature enhancement (new test case plus test plan) / Low, 2 files, +103/-1.
- **Summary:** Adds `test_hft_full_counters`, which puts PORT, QUEUE, PG and BUFFER_POOL objects into one HFT profile and checks per-object series in InfluxDB.
- **Reviews:** Pterosaur and nhe-NV APPROVED at head; Pterosaur's inline ask addressed. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No (HFT runs only on SN5600/SN5640/7060X6); vendor-own-hardware exception applies.
- **Posted (non-blocking):** the HW result is from the previous revision `ba9f63ac`; the current one newly runs on SINGLE-mode DUTs with no run shown.
- **Before merging:** docs-owner coverage for `docs/testplan/HFT-test-plan.md` (author's ask to mihirpat1 / StormLiangMS unanswered).

[↑ back to recommendations](#recommendations)

<a id="pr-29828"></a>

### [PR #29828](https://github.com/sonic-net/sonic-mgmt/pull/29828) — [watermark]: Restore queue blocking scheduler after each watermark test case
- **Author / affiliation / trust:** lolyu / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Fixes the root cause (UC7 starved across cases) with before/after HW evidence.
- **Type / complexity:** Bug fix (test infra) / Low, 1 file, +62/-24.
- **Summary:** Applies the pir=1 blocking scheduler per case in `run_watermark_test()`, snapshots and restores each queue's scheduler in `finally`, and rolls back partial applies.
- **Reviews:** Copilot only; its two inline threads addressed. **Matches description:** Yes (companion #29827 not linked). **Linked issues:** none.
- **Conflicts / dups:** **Medium.** Open #29603 edits the same loop for VOQ queue keys; whichever lands second must keep the new restore paths on the VOQ key.
- **CI runs the test?** No (`tests/watermark` skipped on VS). Arista-7050CX3 dualtor run: 8/8 vs 2/8 before. No run shown for `test_pg_shared_watermark`.
- **Posted (non-blocking):** link #29827 and say if both must land together; range-keyed QUEUE SKUs; build the queue key once; a PG-watermark run; restore loop stops at first failure; stale docstring.
- **Before merging:** coordinate with #29603; strip Copilot trailers.

[↑ back to recommendations](#recommendations)

<a id="pr-25058"></a>

### [PR #25058](https://github.com/sonic-net/sonic-mgmt/pull/25058) — [HA][smartswitch] Make get_pending_operation_id() atomic
- **Author / affiliation / trust:** AkeelAli / unknown / Medium
- **➡ Recommendation:** **Approve.** Small, correct fix by product-source inspection (hamgrd writes both fields in one HSET, so one HMGET is consistent).
- **Type / complexity:** Bug fix (race in a test helper) / Low, 1 file, +23/-15.
- **Summary:** Replaces two separate `HGET`s in `tests/ha/ha_utils.py` with one `HMGET` so ids and types can't be mismatched mid-update.
- **Reviews:** a flake8 push dismissed four approvals; zjswhhh re-approved at head (GitHub shows APPROVED). yxieca top-level comment only. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No (`ha/` skipped on VS). The author posted text-only HW results (10-iteration stress, 202511 regression 55/57 pass); whether that's enough is your call.
- **Posted (non-blocking):** the same race remains in `test_ha_npu_process_crash.py:338-346`; CI is stale.
- **Before merging:** CI is from 2026-07-07, so re-run; nnelluri-cisco, bpar9 and yue-fred-gao need to re-approve (only a cosmetic commit since).

[↑ back to recommendations](#recommendations)

<a id="pr-29641"></a>

### [PR #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641) — [docs/testplan] Add EVPN multihoming PTF test plan
- **Author / affiliation / trust:** srajarajendran / unknown / Unproven (agent-authored body)
- **➡ Recommendation:** **Approve**, sequenced with or after #29067.
- **Type / complexity:** New test plan (docs) / Low, 1 file, +389.
- **Summary:** Test plan for 13 all-active EVPN-MH PTF cases on `dualtor-aa`; automation is in companion PR #29067 (open).
- **Reviews:** none; four requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** #29067 mentioned, track only.
- **CI runs the test?** N-A (not a test).
- **Posted:** no findings (CLI, `EVPN_ETHERNET_SEGMENT` handling, topology and all 13 case names checked).
- **Before merging:** it documents files that exist only in unmerged #29067. An EVPN SME glance would help, given an Unproven author.

[↑ back to recommendations](#recommendations)

<a id="pr-29034"></a>

### [PR #29034](https://github.com/sonic-net/sonic-mgmt/pull/29034) — MGMT T2 Virtual Switch: write the chassis app db address to correct location
- **Author / affiliation / trust:** peterbailey-arista / Arista / High
- **➡ Recommendation:** **Approve** (chassis: review only, never merge; Rule 11).
- **Type / complexity:** Testbed fix / Low, 1 file, +4/-3.
- **Summary:** `ansible/setup_vs_chassis.sh` writes the chassis DB address to `/etc/sonic/chassisdb_address` instead of `chassisdb.conf`, matching buildimage #30540 (merged 12-02). Fixes #29033.
- **Reviews:** mlok-nokia and LinJin23 APPROVED at head; LinJin23's conditions (#30540 merged, T2 KVM green) met. **Matches description:** Diff yes; the "how verified" text cites closed #28797.
- **Conflicts / dups:** none. **Linked issues:** #29033 auto-closes on merge (chassis issue; don't close it ourselves).
- **CI runs the test?** Yes. `impacted-area-kvmtest-t2` passed at head on 12-07 (798 pass / 0 fail).
- **Posted (non-blocking):** only works on images with #30540, so don't cherry-pick without it; refresh the stale verification text.

[↑ back to recommendations](#recommendations)

<a id="pr-29286"></a>

### [PR #29286](https://github.com/sonic-net/sonic-mgmt/pull/29286) — crm: enable available-resource tests on LT2
- **Author / affiliation / trust:** bingwang-ms / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Trivial marker widening backed by the author's disclosed TH6 hardware pass.
- **Type / complexity:** Test enablement / Low, 1 file, +1/-1.
- **Summary:** Adds `lt2` to the topology marker of `crm/test_crm_available.py`.
- **Reviews:** Copilot bot only. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No (no LT2 job). The author reports 1 passed on physical Broadcom TH6 LT2 (no log attached).
- **Posted:** no findings; asked for a log link if handy.
- **Your call:** the `chassis` label probably comes from "t2" in "lt2"; LT2 is a fixed-box role. Clear it with `--not-chassis` if you agree; until then merge belongs to the chassis team. Drop the Copilot trailer at squash.

[↑ back to recommendations](#recommendations)

<a id="pr-23283"></a>

### [PR #23283](https://github.com/sonic-net/sonic-mgmt/pull/23283) — test_qos_sai: prevent cascading failures after fixture error
- **Author / affiliation / trust:** darius-nexthop / NextHop (our company, COI) / Medium
- **➡ Recommendation:** **Get another opinion (COI).** A cross-company approver is required regardless of code quality. Defer to the MSFT reviewers.
- **Type / complexity:** Bug fix (test-infra reliability) / Low-Med, now 4 files, +146/-0 (shared `tests/qos/conftest.py` hooks plus a unit test).
- **Summary:** When `testParameter` setup fails, later tests in that parameter set now report **XFAIL** (changed from SKIP in July to answer the triage concern) instead of ~130 ERRORs; the seed still ERRORs. Fixes #23282.
- **State (refreshed 2026-12-10):** still `CHANGES_REQUESTED` from StormLiangMS (renewed 2026-10-12). The author answered on 11-03 (XFAIL parsing fixed by rebase, intentional skips excluded, backport requests dropped) and replied to ZhaohuiS's inline thread and to rraghav-cisco's class-fixture question. No reviewer has responded since. We posted `/azp run` today (CI running).
- **CI runs the test?** Partial. The hooks fire only on a real fixture setup failure, which doesn't happen on VS.
- **Ask:** StormLiangMS / ZhaohuiS to re-review and dismiss or renew; no request from us.

[↑ back to recommendations](#recommendations)

<a id="pr-29002"></a>

### [PR #29002](https://github.com/sonic-net/sonic-mgmt/pull/29002) — Skip ARP L3 RX_DRP checks on broadcom-dnx; select frontend DUT per hwsku
- **Author / affiliation / trust:** rawal01 / Nokia / High
- **➡ Recommendation:** **Needs human decision.** Our blocking Request-changes review (round 1, `06b7f36`) is posted. Whether to accept the skip is your call.
- **Type / complexity:** Bug fix (DUT selection) plus a test skip / Low, 1 file, +13/-2, but the skip covers 28 DNX platforms.
- **Summary:** Keeps the supervisor out of T2 runs (good), and unconditionally skips the two ARP RX_DRP cases on `broadcom-dnx`, citing "broadcast increments RX_DRP".
- **Why it's a decision:** the skip hides the exact defect the test exists to catch (#17139: ARP trapped while a copy is dropped). It's tracked only in private Broadcom CSPs (CS00012492651 for J2C+, CS00012458869 for Nexthop Q3D). The evidence is one J2C+ run, and the reason doesn't fit the unicast ARP-reply case.
- **Reviews:** abdosi APPROVED 11-11 but asked for a Broadcom CSP; the author filed it 12-08 and abdosi hasn't re-engaged. saravanan-nexthop posted the Q3D CSP explanation (no review state).
- **CI runs the test?** Partial/No. The DNX skip can't trigger in CI.
- **We asked for:** drop the skip, or at most a J2C+-only xfail in `tests_mark_conditions.yaml` tied to a public issue; pre-skip RX_DRP deltas re-run after #28941; use `is_broadcom_dnx_device()`.
- **Default if you agree:** fix rather than skip; keep the DUT-selection change.

[↑ back to recommendations](#recommendations)

<a id="pr-29779"></a>

### [PR #29779](https://github.com/sonic-net/sonic-mgmt/pull/29779) — [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping
- **Author / affiliation / trust:** ediwibowo-msft / Microsoft / High
- **➡ Recommendation:** **Needs human decision** on the chassis flag. Our blocking evidence request (round 1, `f7c6d97`) is posted.
- **Type / complexity:** Bug fix plus testbed change / Low-Med, 7 files, +200/-5 (shared `ansible/` graph code, default-off).
- **Summary:** Adds an opt-in `skip_vlan_mapping` to `conn_graph_facts` / `LabGraph.build_results` / `get_graph_facts`, used only by the PDU lookup, after a BMC run failed to find `Ethernet128` on an Arista 7060XE7 paired host.
- **Your call:** the title and label say "chassis", but it looks like a fixed-form BMC testbed (no chassis, VOQ, T2, supervisor or linecard code). If you agree: `sweep.py --merge 29779 --not-chassis "BMC paired-host PDU lookup on a fixed 7060XE7; 'chassis' means the switch box"`. Unknown: who applied the label; if the chassis team did it deliberately, Rule 11 stands.
- **Reviews:** Copilot bot only. **Conflicts / dups:** none.
- **CI runs the test?** Partial. Default path green in KVM; the new path and its 9 unit tests run in no CI job; no HW run.
- **We asked for:** the failing run's sonic-mgmt commit (#28721 already maps `Ethernet128` for this SKU on master, so the bug may be fixed already); a real BMC run at this head (Rule 10); clearer "switch-host" wording.

[↑ back to recommendations](#recommendations)
