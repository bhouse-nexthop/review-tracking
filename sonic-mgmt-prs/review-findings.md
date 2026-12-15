# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief below; the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post an approval until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Statistics](#statistics) · [Your decisions](#your-decisions) 13 (Approve 13) · [Approved, not merged yet](#approved-not-merged-yet) 14 · [People responded](#people-responded) 60 · [Held mechanical posts](#held-mechanical-posts) 102 (33 CI-fail · 25 conflict pings · 8 escalations · 36 `/azp run`s; plus 30 infra holds) · [Research](#research-on-your-request) 3

## Statistics

| Metric | Count | Scope |
|---|---:|---|
| Open PRs in sonic-mgmt | 1670 |  |
| In our queue | 799 | review requested from us or `triage-Nexthop` label (the sweep's set) |
| Draft | 139 | in our queue |
| Approved by us, open | 21 | our latest review |
| Changes requested by us, open | 230 | our latest review |
| Commented by us, open | 9 | includes approve suggestions awaiting your call |
| Not reviewed by us yet | 547 | in our queue |
| In the merge queue | 0 |  |
| CI failing | 261 | in our queue |
| CI pending | 19 | in our queue |
| No CI run | 179 | in our queue |
| Merge conflicts | 247 | in our queue; GitHub computes this lazily, so it can undercount |
| `/azp run` posted, open | 307 | PRs with at least one |
| CI-fail notices, open | 66 | PRs |
| Conflict pings, open | 192 | PRs |
| CI infra holds, open | 45 | PRs |
| CLA-sign asks, open | 15 | PRs |
| Deep-reviewed, open | 254 | PRs |
| Merged by us | 64 | all time, from the ledger |

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review and waits on your "approve #N". Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#29669](#pr-29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao / Cisco / High | Yes (t0-vpp) | **Approve**: same diff you approved; please re-approve | The author's conflict-resolution push dismissed every approval, yours included. No approval on GitHub now |
| [#29578](#pr-29578) | Increase maximum message sizes for the gNMI server | vitor-arista / Arista / High | Partial (+ HW, author) | **Approve, hold the merge** until sonic-buildimage#31155 (open) lands | donghaolicd and davidm-arista approved; GitHub shows Approved and mergeable. ronan-nexthop commented and hasn't approved. Has the `automerge` label |
| [#28328](#pr-28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | **Approve**: both round-1 items fixed; decisive static-route BGP-withdraw tests | kvmtest jobs (t0, t0-vpp, t1-lag-vpp, t0-csonic) still running at head. EasyCLA passes. No other reviews |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | Our comment asks for FPM coverage and which image produced the results; no reply. Companion #29067 fails DCO. No other reviews |
| [#29925](#pr-29925) | [packet_trimming] Reload config after GCU tests to prevent warm reboot failures | xixuej / NVIDIA / High | No (+ HW, prose) | **Approve**: config reload in place of a rollback orchagent can't apply | No other reviews |
| [#27982](#pr-27982) | [pfcwd] Add timer validation tests | Bojun-Feng / unknown / Low | Yes | **Approve**: all four round-1 findings fixed | **Our round-1 Request changes still counts on GitHub** until we approve. No other reviews |
| [#29854](#pr-29854) | [dhcp_relay] Derive DHCP reply fields once in PTF setUp | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | **Approve**: behavior-preserving refactor | ashutosh-agrawal approved; GitHub shows Approved and mergeable |
| [#29881](#pr-29881) | [platform_tests/fwutil]: Skip BMC firmware on a switch with SONiC BMC | weiguo-nvidia / NVIDIA / Expert | No (vendor HW) | **Approve**: drops the BMC flavor when the BMC runs SONiC | fzjalfred and nikamirrr approved; GitHub shows Approved and mergeable |
| [#28867](#pr-28867) | [chassis] [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py | YatishSVC / Microsoft / High | No by design (skips itself on vs t2) | **Approve**: data-only removal of a vs-only skip | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28882](#pr-28882) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: the t2 checker ran it green | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28885](#pr-28885) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 job green at head plus 3 author repetitions | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28887](#pr-28887) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |
| [#28888](#pr-28888) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |

## Approved, not merged yet

bhouse-nexthop has approved each of these at its current head. The merge queue is empty. Auto-merge is off on all of them.

**Waiting on named participants** (our rule needs these participants first; none has replied):
- [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937): techsupport test checks `ssd.dump`. yxieca, liat-grozovik and dprital took part and haven't approved; asked 12-15. nhe-NV approved. GitHub shows it clean.
- [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591): SN6600 t0/t1 HWSKUs in the memory-utilization map. AharonMalkin (approval dismissed) and dprital haven't approved; asked 12-15. illia-kotvitskyi approved at an older head. **It also conflicts with master.**
- [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797): wred tests clean up the SRv6 static route after each case (fixes #29796). AharonMalkin and rawal01 had their approvals dismissed by a later push and haven't re-approved; asked 12-15. mramezani95 and nhe-NV approved at head.
- [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822): fresh Monit memory sample after CONFIG_DB restore. StormLiangMS posted AI-review findings and hasn't approved; asked 12-15.
- [#28600](https://github.com/sonic-net/sonic-mgmt/pull/28600): UDLD fanout platform read only on SONiC fanouts. bingwang-ms's approval was dismissed by a push; asked 12-15 to re-approve. vivekverma-arista and RapaportOded approved.
- [#25514](https://github.com/sonic-net/sonic-mgmt/pull/25514): tacacs `ssh_run_command` hang on large Paramiko output. yxieca dismissed his change request and hasn't approved; asked 12-15.
- [#29269](https://github.com/sonic-net/sonic-mgmt/pull/29269): qos keeps Mellanox schedulers during probe initialization. nhe-NV's and wrideout-arista's approvals were dismissed by a push; asked 12-15. lipxu approved.
- [#27819](https://github.com/sonic-net/sonic-mgmt/pull/27819): test plan for BMC graceful shutdown. ediwibowo-msft, nhe-NV, oleksandrivantsiv and yxieca took part and haven't approved (three dismissed); **not asked yet**. william8545 approved an older head.

**Other blockers:**
- [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490): static-route churn recording guarded against log rotation. Conflicts with master; we asked the author (mssonicbld) to rebase. A rebase dismisses our approval.
- [#29867](https://github.com/sonic-net/sonic-mgmt/pull/29867): link_local waits for downlink router interfaces to be removed. Approve only, on Brad's instruction; the maintainers merge. GitHub shows it clean; ashutosh-agrawal approved.
- [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886): remove the vs t2 skip for gnmi/test_gnoi_file.py. Chassis (Rule 11): we approve only; the chassis team merges.
- [#28865](https://github.com/sonic-net/sonic-mgmt/pull/28865): remove a stale vs t2 skip for a gnmi test file that no longer exists. Chassis (Rule 11): we approve only; the chassis team merges.
- [#25058](https://github.com/sonic-net/sonic-mgmt/pull/25058): HA `get_pending_operation_id()` made atomic. SmartSwitch (Rule 11b): we approve only; the SmartSwitch maintainers merge. zjswhhh approved.

**Approved, nothing queued:**
- [#28397](https://github.com/sonic-net/sonic-mgmt/pull/28397): docs drop `ACL_ACTION|FLOW_OP` from switch_capabilities_facts. NextHop author (spandan-nexthop); Bojun-Feng and bpar9 approved. GitHub shows it clean. It has no ledger record and is outside the sweep's scope.

## People responded

A person other than us or a bot responded after our hand-off and we haven't acted on it. Responses that are only an `/azp run` are left out.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca's AI review lists blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). The author has been silent since 2025-08-05. Conflicting | Close (also on the [escalation list](#escalations-8)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author): still relevant; rebased; `delay_time` is honored before power-on. DCO fails at head | Send the held [CI-fail notice](#ci-fail-notices-33) (DCO sign-off) |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author): "It would have really helped if you had not waited _ten months_." Not rebased; conflicting | A short human reply is your call |
| [#20430](https://github.com/sonic-net/sonic-mgmt/pull/20430) | Changes added not to overlap static MAC with dynamic MAC address | vrajeshe: no longer relevant; #21506 already fixes it, so close this one. vivekverma-arista approved | Close (your call) |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408: database autorestart won't be supported, so the change isn't needed; asked the author to close. CI fails | Close |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | ytzur1 asked 12-15 whether we saw the logs added as evidence. rgarofano-arista said "passed" for 202605 with no detail. AntonHryshchuk approved; dprital asked us to approve. Head `6854ba1` is newer than our evidence request | Re-review against the new evidence |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD) role and vm topology updates | suvemula537 (author): still active; fixes folded in from #29710; master merged. CI fails at head. `chassis` label | Re-review once CI is green (yejianquan's blockers are the bar). Chassis: review only |
| [#25349](https://github.com/sonic-net/sonic-mgmt/pull/25349) | [ip] Handle 'N/A' counter values in test_ip_packet (#25073) | yxieca (author) fixed our round-3 nit in `5dd50b1` (contextual error when no complete counter snapshot arrives). CI is running at head | Re-review once CI is green |
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server URL in mgmtIpv6Only setups | vitor-arista (author): "The changes here have been addressed." CI fails at head | Re-review once CI is green |
| [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) | master: Clean up conditional mark | wrideout-arista (author) acknowledged our correction of the infra CI-fail notice; his inline replies say he is restoring entries and fixing them. CI fails at head. `chassis` label | None for us; chassis: review only |
| [#26738](https://github.com/sonic-net/sonic-mgmt/pull/26738) | [gnmi] Wait for functional gNMI readiness in apply_cert_config(), not just the listening port | Verma-Anukul (author) pushed `8c5ed6f`: the PR keeps only what master still needs, reuses `wait_for_gnmi_server()`, and adds the tests we asked for. CI fails at head | Re-review once CI is green |
| [#27114](https://github.com/sonic-net/sonic-mgmt/pull/27114) | [hash_test] Increase sporadic-loss retry from 2 to 3 for NVGRE/VxLAN hash tests | gshemesh2 (author) answered all five points; the body now says the third attempt applies to every `HashTest` subclass. Asks us to update our review | Re-review |
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal (author): fixes in `a47b5a1` (cleanup registered before either ToR changes). CI fails at head | Re-review once CI is green |
| [#27466](https://github.com/sonic-net/sonic-mgmt/pull/27466) | [bgp] Get LLDP neighbor by nbrhosts membership | wenyiz2021 (author) points at `lldp/test_lldp_syncd.py`, which reads LLDP entries from APPL_DB, as another way to do it | Reply on the approach |
| [#27731](https://github.com/sonic-net/sonic-mgmt/pull/27731) | [conditional_mark]: Skip saitests folder for BMC as they are unit tests | vivekverma-arista agrees with our comment: the entry only changes a reason string and should be conditioned on `bmc-dual-mgmt` / `bmc-shared-mgmt` | None for us; the author owes the change |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov (author): rebased, 131 Snappi unit tests pass, asks for review. CI fails at head. `chassis` label | Re-review once CI is green. Chassis: review only |
| [#27900](https://github.com/sonic-net/sonic-mgmt/pull/27900) | Fix dict_keys error under ansible-core 2.19+ | gshemesh2 (author) tells kkosciuszkiewicz-arista the scope stays one file; only the optional `t0-csonic` job fails | None for us |
| [#27941](https://github.com/sonic-net/sonic-mgmt/pull/27941) | Handle residual MACsec traffic rate when checking flow stop | dlanov (author): #28329 covers most of this. Asks whether to narrow this PR to the empty-flow-rows case or close it and open a focused PR | Reply: narrow or close |
| [#28000](https://github.com/sonic-net/sonic-mgmt/pull/28000) | [bgp/test_traffic_shift] Increase route recovery wait to 900s | zypgithub (author) reworded the body to drop the hold-timer claim, and reports a T1 run that still failed with the 900 s wait | Re-review; that failure questions the fix |
| [#28004](https://github.com/sonic-net/sonic-mgmt/pull/28004) | [generic_hash] Drop unsupported combos at collection from HASH_CAPABILITIES | echuawu (author) answered both comments, with long-running pass results for the first | Re-review |
| [#28056](https://github.com/sonic-net/sonic-mgmt/pull/28056) | Skip test_seq_idf_isolation on backendspinerouter | echuawu (author): the pytest summary shows the skip reason; regular t2 isn't supported yet | Re-review |
| [#28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu (author) asks for a better idea than updating the skip condition for every new platform | Reply with a suggestion |
| [#28188](https://github.com/sonic-net/sonic-mgmt/pull/28188) | [dualtor] Prevent neighbor relearning during standby removal | Ndancejic (author): at head `d8ae78b` both hardware cases passed on the 202605 image; logs show no packets reached the server | Re-review |
| [#28267](https://github.com/sonic-net/sonic-mgmt/pull/28267) | [gnmi]: Add AAA coverage for gNOI and native Set write authorization | hdwhdw approved. CI fails at head | No action on another reviewer's approval |
| [#28608](https://github.com/sonic-net/sonic-mgmt/pull/28608) | Add standalone Ranking test framework | balajib-cisco requested changes: attach a hardware or vSONiC run, plus documentation asks | None for us; waiting on the author |
| [#28775](https://github.com/sonic-net/sonic-mgmt/pull/28775) | snappi: only clear macsec counters on MACsec test runs | vchennepalli (author): all five items addressed in `a2b0cae`, with before/after evidence. CI fails at head (dualtor-aa-vpp) | Re-review once CI is green |
| [#28779](https://github.com/sonic-net/sonic-mgmt/pull/28779) | pfc: use actual DSCP values for test flows in m2o fluctuating lossless | YatishSVC approved. Our Request changes is open | No action on another reviewer's approval |
| [#28929](https://github.com/sonic-net/sonic-mgmt/pull/28929) | Fix PortChannel member flap convergence in pc/test_po_voq.py | narasim-microsoft (author): addressed in `d38f99d`; all five cases passed on a Nokia IXR-7250E T2. CI fails at head | Re-review. Chassis label: review only, never merge |
| [#28988](https://github.com/sonic-net/sonic-mgmt/pull/28988) | Add PTF as NTP server always | saiarcot895 (author): no matching physical or multi-server testbed; the rest comes in a follow-up PR | Decide whether to accept without hardware evidence |
| [#29035](https://github.com/sonic-net/sonic-mgmt/pull/29035) | Skip dualtor PTF autouse fixtures on the L3 EVPN MH topologies with ptf_emulated_lacp_hosts | shiviprakash (author) ran a probe module on a bgp-evpn-mh-lacp-dtor bed; all five guards fire. CI fails at head | Re-review once CI is green |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran (author) fixed the pre-commit lint errors (`a4a2fb6`). DCO fails at that head | Send the held CI-fail notice (DCO sign-off) |
| [#29071](https://github.com/sonic-net/sonic-mgmt/pull/29071) | [pfcwd] Account for additional detection confirmation poll in test_pfcwd_timer_accuracy.py | StormLiangMS posted a 202611 verification run: both timer checks passed; unrelated loganalyzer teardown errors remain | Re-review with the new evidence |
| [#29094](https://github.com/sonic-net/sonic-mgmt/pull/29094) | [evpn-mh]: Add bridge-port protection test plan | pbrisset reviewed: asks for peer-PE VTEP checks and a cleanup case after tests 4 and 5 | None for us; the author owes answers |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia (author): conflicts resolved; asks us to take another look. Only the optional `dualtor-vpp` job fails | Re-review; drop the held CI-fail notice |
| [#29111](https://github.com/sonic-net/sonic-mgmt/pull/29111) | [redfish] Avoid redundant certificate cleanup after verified restoration | yxieca (author) fixed our round-3 Major (cert permissions under `umask 0002`) in `da24669`. CI is running at head | Re-review once CI is green |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | sdszhang posted AI-review notes (VOQ watchdog fixture, background-traffic validation, per-priority stall checks). DCO fails at head | None for us; the CI-fail notice (DCO) is held |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | jchanArista asks kenneth-arista (author) for a 2026-07 backport. CI fails (dualtor) | No action on the backport (author's and release managers' call). CI-fail notice is held |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao (author): our comments are fixed; asks for a re-review. Only the optional `dualtor-vpp` job fails | Re-review |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft (author) rebased to `155d715` and answered the review threads. He says the PR can't land until sonic-sairedis#2244 reaches the t0-vpp CI image. CI is running | Re-review after sonic-sairedis#2244 lands |
| [#29399](https://github.com/sonic-net/sonic-mgmt/pull/29399) | Fix SRV6 configuration update and removal tests on multi-ASIC devices | jchanArista (author): "Addressed. Passing run has a valid kusto id." | Re-review |
| [#29418](https://github.com/sonic-net/sonic-mgmt/pull/29418) | [minigraph]: Generate ToR VLANs in the owning ASIC sections | StormLiangMS lists items to fix before merge, starting with duplicate gateways for cross-ASIC split VLANs in `minigraph_dpg_asic.j2` | None for us; the author owes answers to both reviews |
| [#29423](https://github.com/sonic-net/sonic-mgmt/pull/29423) | [topo] Add t1-d22u8s2 topology | congh-nvidia: the HWSKUs are changed to lossless (answering another reviewer). CI fails at head | None for us |
| [#29427](https://github.com/sonic-net/sonic-mgmt/pull/29427) | add dhcpv4 suboption 152 when server_vrf is set | TheodoraLet (author) posted the pytest summary we asked for. ashutosh-agrawal asks to consolidate with #26315 and expect suboption 152 on master. CI fails at head | Re-review once CI is green |
| [#29430](https://github.com/sonic-net/sonic-mgmt/pull/29430) | [bgp] Run t0 BGP checks in the ASIC namespace on isolated topologies | YatishSVC (author) answered with a VS 4-ASIC t1 Elastictest run. jchanArista approved after a physical dual-ASIC 202605 run | Re-review |
| [#29432](https://github.com/sonic-net/sonic-mgmt/pull/29432) | [vlan] Run test_host_vlan in the VLAN's ASIC namespace on multi-ASIC DUTs | YatishSVC (author) ran head `c4927cf` on a 2-ASIC isolated VS bed; setup fails without the change | Re-review |
| [#29506](https://github.com/sonic-net/sonic-mgmt/pull/29506) | Add software-control transceiver tests | echuawu (author) posted results on a normal and a CPO platform | Re-review |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont (author): rebased; depends on #29515 (open), which should be reviewed first. CI fails | Review #29515 first, then re-review |
| [#29552](https://github.com/sonic-net/sonic-mgmt/pull/29552) | [fdb] Run FDB flush/aging/learning/move tests per ASIC on isolated topologies | YatishSVC (author) pushed `b198c7c` for our items. Conflicting | Re-review after a rebase (conflict ping held) |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC (author) pushed `941afad` with isolated 2-ASIC VS results; a multi-ASIC hardware run is promised. CodeQL fails at head | Re-review after the hardware run |
| [#29579](https://github.com/sonic-net/sonic-mgmt/pull/29579) | [gnmi] Raise pygnmi receive limit for full COUNTERS_DB responses | donghaolicd asked the author to resolve comments. aftabarista (author) is fine with xwjiang-ms's #28401 landing instead and waits for his view | Decide between this and #28401 once xwjiang-ms answers |
| [#29613](https://github.com/sonic-net/sonic-mgmt/pull/29613) | [DRAFT][Snappi][MACSEC] Modifying pfcwd runtime case to accomodate MACSEC feature | vmittal-msft requested changes; both earlier findings still apply. CI fails | None for us; waiting on the author |
| [#29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) | [transceiver] Add VDM Adv TC1 and S1 tests | pnakka28 (author): comment addressed and results updated; asks for a re-review | Re-review |
| [#29661](https://github.com/sonic-net/sonic-mgmt/pull/29661) | [route] Run static route and BGP ECMP tests on isolated multi-ASIC topologies | YatishSVC (author) pushed `5a5da08` with without/with runs on isolated 2-ASIC VS and single-ASIC t0. Conflicting | Re-review after a rebase (conflict ping held) |
| [#29672](https://github.com/sonic-net/sonic-mgmt/pull/29672) | Relax TH5 IPv4 IP-in-IP protocol hash tolerance in t1-isolated-d448u15-lag | markx-arista (author): "Kusto ID updated", answering our hardware-evidence gate. CI is running | Re-review |
| [#29674](https://github.com/sonic-net/sonic-mgmt/pull/29674) | [stress] Wait for CRM route counts to stabilize before capturing announced baseline | xixuej (author) posted before/after logs from `dualtor-aa-64-breakout` | Re-review |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | jchanArista approved after a physical dual-ASIC 202605 run. CI fails at head (dualtor) | Re-review once CI is green |
| [#29751](https://github.com/sonic-net/sonic-mgmt/pull/29751) | [DRAFT][Snappi][MACSEC] Modifying pfcwd burst storm case to accomodate MACSEC feature | vmittal-msft requested changes: completed traffic can report as a timeout, and incomplete bursts can pass | None for us; waiting on the author |
| [#29755](https://github.com/sonic-net/sonic-mgmt/pull/29755) | [parallel] Propagate pytest failures from child processes | ydumanskyi-arista requested changes: a worker's failure is still missed in another case | None for us; waiting on the author |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | YatishSVC approved. DCO and CI fail at head | No action on another reviewer's approval; CI-fail notice is held |
| [#29856](https://github.com/sonic-net/sonic-mgmt/pull/29856) | [attestz] Add OpenConfig EnrollZ/AttestZ TPM 2.0 remote attestation test | yxieca (author): a live KVM `swtpm` run at `3b30d19` passes both cases (our items 2 and 3) | Re-review |

## Held mechanical posts

These are not sent. Each needs Brad's go-ahead. Settle these first:

- **(a) DCO failures:** on #20004, #29067 and #29124 the only failing check is DCO (missing sign-off) on the current head; the notice should ask for a sign-off. DCO also fails, with other jobs, on #22941, #23946, #29618 and #29777.
- **(b) Optional-only failures:** #29103, #29299, #29807 and #29821 fail only an `[OPTIONAL]` job, so a CI-fail notice is likely wrong.
- **(c) #25678:** no check fails at head now; CI is re-running, so the notice is likely moot.
- **(d) #26752, possible wrong notice:** our "re-triggered CI, still failing" comment looks wrong (docs-only PR; Azure shows neutral). A retraction is not posted; your call.
- **(e) `/azp run`s (36):**
  - 24 rule 2b no-CI runs. These clean PRs have no CI checks at all, and the rule posts one `/azp run` per head SHA: #12040, #12240, #12874, #13015, #13130, #13792, #14259, #15221, #15264, #16526, #16793, #16830, #17267, #17379, #18131, #19020, #19256, #20344, #21115, #21242, #21420, #21651, #21689, #22300. Most were last pushed in 2024 or 2025. #12874, #16830, #18131, #21115, #21689 and #22300 already have someone else's approval.
  - 11 stale reruns (rule 2, clean with passing CI from 06-21 to 11-30): #13000, #16676, #28936, #29142, #29143, #29144, #29146, #29147, #29418, #29532, #29607. Our Request changes is open on #28936, #29142, #29143, #29144, #29146, #29147, #29418, #29532 and #29607.
  - 1 rule 3 rerun: #29613 (failing CI from 11-30, not retried; vmittal-msft's Request changes is open).

### CI-fail notices (33)

"Why" gives the date of the failing run.

| PR | Title | Author | Why | Note |
|----|-------|--------|-----|------|
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec | DCO fails on current head | DCO only (note a). Author replied; see [People responded](#people-responded) |
| [#22311](https://github.com/sonic-net/sonic-mgmt/pull/22311) | [infra] Run sanity checks in the parallel fixture manager | lolyu | fails after our `/azp run` (CI 12-11) |  |
| [#22941](https://github.com/sonic-net/sonic-mgmt/pull/22941) | Add test for management VRF configuration and connectivity | vesuresh537 | fails after our `/azp run` (CI 12-10) | DCO also fails |
| [#23946](https://github.com/sonic-net/sonic-mgmt/pull/23946) | [platform_tests]: Add breakout config_db validation and apply tests for TH5 SKUs | developfast | fails after our `/azp run` (CI 12-11) | DCO also fails |
| [#24862](https://github.com/sonic-net/sonic-mgmt/pull/24862) | tests/dhcp_relay: add dhcp4relay negative PTF tests | cshivashgit | fails after our `/azp run` (CI 12-11) |  |
| [#24894](https://github.com/sonic-net/sonic-mgmt/pull/24894) | [gcu][dhcp-relay] Stabilize VLAN setup/teardown ordering to avoid orchagent route/refcount errors | Yogapriya-cisco | fails on current code (CI 12-10) |  |
| [#25678](https://github.com/sonic-net/sonic-mgmt/pull/25678) | Add tests for SRv6 uA | sridhartalari | fails on current code (CI 12-12) | No failing check at head now; CI is re-running (note c) |
| [#28775](https://github.com/sonic-net/sonic-mgmt/pull/28775) | snappi: only clear macsec counters on MACsec test runs | vchennepalli | fails on current code (CI 12-15) | Author pushed fixes; see [People responded](#people-responded) |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran | DCO fails on current head | DCO only (note a). Author replied; see [People responded](#people-responded) |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia | fails on current code (CI 12-14) | Only the optional `dualtor-vpp` job fails (note b). Author asked for another look; see [People responded](#people-responded) |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | amitpawar12 | DCO fails on current head | DCO only (note a). sdszhang reviewed; see [People responded](#people-responded) |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | kenneth-arista | fails after our `/azp run` (CI 12-11) | jchanArista asked for a backport; see [People responded](#people-responded) |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao | fails on current code (CI 12-14) | Only the optional `dualtor-vpp` job fails (note b). Author asked for a re-review; see [People responded](#people-responded) |
| [#29398](https://github.com/sonic-net/sonic-mgmt/pull/29398) | [vlan] test_vlan_ping: use one ASIC's VLAN and uplink on isolated topologies | YatishSVC | fails on current code (CI 12-12) |  |
| [#29427](https://github.com/sonic-net/sonic-mgmt/pull/29427) | add dhcpv4 suboption 152 when server_vrf is set | TheodoraLet | fails on current code (CI 12-14) | Author posted the pytest summary we asked for; see [People responded](#people-responded) |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont | fails on current code (CI 12-11) | Depends on open #29515; see [People responded](#people-responded) |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC | fails on current code (CI 12-14) | Only CodeQL fails. Author replied; see [People responded](#people-responded) |
| [#29618](https://github.com/sonic-net/sonic-mgmt/pull/29618) | [qos] Stop PTF probes from running past their timeout | sarah-gershuni | fails on current code (CI 12-15) | DCO also fails |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | YatishSVC | fails on current code (CI 12-12) | jchanArista approved; see [People responded](#people-responded) |
| [#29710](https://github.com/sonic-net/sonic-mgmt/pull/29710) | Pr 25223 updated cRPD files | suvemula537 | fails on current code (CI 12-12) | Same author as #25223 (cRPD files) |
| [#29753](https://github.com/sonic-net/sonic-mgmt/pull/29753) | [testbed] Add VS testbed with 2 isolated front-end ASICs | YatishSVC | fails on current code (CI 12-12) |  |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | jchanArista | fails on current code (CI 12-12) | DCO also fails. YatishSVC approved; see [People responded](#people-responded) |
| [#29798](https://github.com/sonic-net/sonic-mgmt/pull/29798) | [loganalyzer] Ignore routine Ansible module invocation INFO logs matching .ERR in temporary filenames | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#29807](https://github.com/sonic-net/sonic-mgmt/pull/29807) | [gcu] Support isolated multi-ASIC topologies in VLAN, PortChannel and Loopback interface tests | YatishSVC | fails after our `/azp run` (CI 12-11) | Only the optional `dualtor-vpp` job fails (note b) |
| [#29821](https://github.com/sonic-net/sonic-mgmt/pull/29821) | [loganalyzer] Ignore transient monit rsyslog zombie process error | Pterosaur | fails after our `/azp run` (CI 12-11) | Only the optional `dualtor-vpp` job fails (note b) |
| [#29846](https://github.com/sonic-net/sonic-mgmt/pull/29846) | [system] Support isolated multi-ASIC topologies in iface_namingmode, ssh, golden_config and auto_techsupport tests | YatishSVC | fails on current code (CI 12-12) |  |
| [#29853](https://github.com/sonic-net/sonic-mgmt/pull/29853) | Update alpine Docker tag to v3.25 (master) | renovate | fails on current code (CI 12-12) | Author is the Renovate bot: a notice to a bot does nothing; your call |
| [#29858](https://github.com/sonic-net/sonic-mgmt/pull/29858) | [attestz] Add docker-sonic-attestz test-infra service container & KVM test | yxieca | fails on current code (CI 12-13) |  |
| [#29868](https://github.com/sonic-net/sonic-mgmt/pull/29868) | Add links_status_up and links_status_down to OnyxHost | MahagnaManar | fails on current code (CI 12-13) |  |
| [#29903](https://github.com/sonic-net/sonic-mgmt/pull/29903) | [bmc] Unify Switch-Host reboot verification with boot IDs and optional cause checks | yxieca | fails on current code (CI 12-15) |  |
| [#29907](https://github.com/sonic-net/sonic-mgmt/pull/29907) | [snappi][pfc] Add --snappi_macsec support for PFC no-congestion throughput and port congestion tests | amitpawar12 | fails on current code (CI 12-15) |  |
| [#29911](https://github.com/sonic-net/sonic-mgmt/pull/29911) | [tests][ip] Add IPv6 ND Router Advertisement dataplane tests | aakashtiwari2630-max | fails on current code (CI 12-15) |  |
| [#29921](https://github.com/sonic-net/sonic-mgmt/pull/29921) | Fix 1-based SFP index assumption in get_port_indexes_with_flat_memory | xwjiang-ms | fails on current code (CI 12-15) |  |

### Conflict pings (25)

| PR | Title | Author | Last CI | Note |
|----|-------|--------|---------|------|
| [#12555](https://github.com/sonic-net/sonic-mgmt/pull/12555) | GNMI container conditional selection | maunnikr-cisco | — |  |
| [#12666](https://github.com/sonic-net/sonic-mgmt/pull/12666) | Cisco: Adding the required conditional marking for Mtfuji platform | keerodem | — |  |
| [#12777](https://github.com/sonic-net/sonic-mgmt/pull/12777) | fix function parse_service_status_and_critical_process didn't get critical process correctly | w1nda | — |  |
| [#13110](https://github.com/sonic-net/sonic-mgmt/pull/13110) | Reuse already-installed images when doing an upgrade | saiarcot895 | — |  |
| [#13726](https://github.com/sonic-net/sonic-mgmt/pull/13726) | Update test_bgp_scalability.py with 256k_ipv4_v6 and 64k_ipv4_v6 test… | vesuresh537 | — |  |
| [#14288](https://github.com/sonic-net/sonic-mgmt/pull/14288) | Add ECN profile before test case running. | chaoskao | — |  |
| [#15084](https://github.com/sonic-net/sonic-mgmt/pull/15084) | Replace redis-cli with sonic-db-cli for the test cases could be run for image with or without ENABLE_MULTIDB=y | Pan-XT | — |  |
| [#15846](https://github.com/sonic-net/sonic-mgmt/pull/15846) | sonic-mgmt: add sr-te policy test case | LARLSN | — |  |
| [#16051](https://github.com/sonic-net/sonic-mgmt/pull/16051) | [T2] [chassis] change default wait time for links to come up for T2 | wenyiz2021 | — |  |
| [#16675](https://github.com/sonic-net/sonic-mgmt/pull/16675) | Platform API test cases for sensors implementing SensorBase | spilkey-cisco | 2026-06-15 (fail) |  |
| [#17513](https://github.com/sonic-net/sonic-mgmt/pull/17513) | Revert "Skip vxlan bfd tsa testcase4/5/6 due to issue#15728" | kperumalbfn | — |  |
| [#17719](https://github.com/sonic-net/sonic-mgmt/pull/17719) | Add support for frr_bmp separate feature switch overwrite | FengPan-Frank | — |  |
| [#17832](https://github.com/sonic-net/sonic-mgmt/pull/17832) | not4review | FengPan-Frank | — | Titled "not4review" |
| [#17835](https://github.com/sonic-net/sonic-mgmt/pull/17835) | [sdn_tests] pins_ondatra script execution changes | pmuthu-hcl | — |  |
| [#17865](https://github.com/sonic-net/sonic-mgmt/pull/17865) | [mvrf] fix mvrf tests | Xichen96 | — |  |
| [#18110](https://github.com/sonic-net/sonic-mgmt/pull/18110) | [fanout] add fanout deployment for cisco 8101 2024 | Xichen96 | — |  |
| [#22711](https://github.com/sonic-net/sonic-mgmt/pull/22711) | Link Flap: Adding interface and drop counter checks for continuous link flap test. | rraghav-cisco | 2026-12-11 (fail) | yxieca requested changes |
| [#23567](https://github.com/sonic-net/sonic-mgmt/pull/23567) | [testbed] Make remove-topo resilient to missing or mismatched DUT VMs (#23525) | yxieca | 2026-11-27 (fail) | Author pushed 12-15 |
| [#29325](https://github.com/sonic-net/sonic-mgmt/pull/29325) | Fix non-interactive fpmsyncd restarts in BGP port tests | xwjiang-ms | 2026-12-11 (pass) | Our Request changes is open |
| [#29483](https://github.com/sonic-net/sonic-mgmt/pull/29483) | [cSONiC] Support shared-prime BGP workflows | nhegde-microsoft | 2026-12-01 (pass) | Our Request changes is open |
| [#29552](https://github.com/sonic-net/sonic-mgmt/pull/29552) | [fdb] Run FDB flush/aging/learning/move tests per ASIC on isolated topologies | YatishSVC | 2026-12-14 (pass) | Our Request changes is open. Author pushed fixes; see [People responded](#people-responded) |
| [#29590](https://github.com/sonic-net/sonic-mgmt/pull/29590) | Add bgp-evpn-mh-lacp-dtor topology for L3 EVPN multihoming (L3EvpnMH) | shiviprakash | 2026-12-10 (fail) | Our Request changes is open |
| [#29661](https://github.com/sonic-net/sonic-mgmt/pull/29661) | [route] Run static route and BGP ECMP tests on isolated multi-ASIC topologies | YatishSVC | 2026-12-15 (pass) | Our Request changes is open. Author pushed fixes; see [People responded](#people-responded) |
| [#29832](https://github.com/sonic-net/sonic-mgmt/pull/29832) | [bgp][route] Fix bgpmon and route_flap on isolated multi-ASIC topologies | YatishSVC | 2026-12-12 (pass) | Our Request changes is open |
| [#29919](https://github.com/sonic-net/sonic-mgmt/pull/29919) | [watermark] Restore queue schedulers between traffic types and IP versions | xixuej | 2026-12-15 (pass) |  |

### Escalations (8)

Conflicting for over 14 days after our ping. "Last author activity" is the author's latest commit, comment or review.

| PR | Title | Author | Last author activity | Suggestion |
|----|-------|--------|----------------------|------------|
| [#18108](https://github.com/sonic-net/sonic-mgmt/pull/18108) | Minor correction in tsa/tsb command output verification in test_ro_disk.py | ansrajpu-git | 2025-04-25 | Close: author silent 19 months (davidm-arista approved 06-10 pending a rebase that never came) |
| [#18620](https://github.com/sonic-net/sonic-mgmt/pull/18620) | Changes related noqa and pre-commit in tests/dhcp_relay | v-jessgeorge | 2025-06-27 | Close: stale lint churn |
| [#19067](https://github.com/sonic-net/sonic-mgmt/pull/19067) | Pre-commit errors fixed and Replaced noqa with noqa: in tests/s* except tests/snappi_tests with 20 files | v-jessgeorge | 2025-06-23 | Close: stale lint churn |
| [#19374](https://github.com/sonic-net/sonic-mgmt/pull/19374) | Sonic-Mgmt cases for Unified TeamD | vrajeshe | 2026-03-23 | Close, inviting a rebase/reopen (CI also failing) |
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | honllum | 2025-08-05 | Close: yxieca's blocking review unanswered. Also in [People responded](#people-responded) |
| [#20331](https://github.com/sonic-net/sonic-mgmt/pull/20331) | Fixing an issue in outer IPv6 VxLAN hash tests | mramezani95 | 2025-08-19 | Keep for now: ask prabhataravind (owner) whether the fix is still needed (202506 interest in 2025-08), else close |
| [#20841](https://github.com/sonic-net/sonic-mgmt/pull/20841) | PCBB Deadlock Snappi Test | rbpittman | 2026-06-10 | Close: silent 6 months, CI failing |
| [#21925](https://github.com/sonic-net/sonic-mgmt/pull/21925) | fix the issue with skip_yang usage Issue 21923 | aronovic | 2026-01-15 | Close: issue #21923 is already closed |

**Infrastructure holds (30):** PRs with a CI failure whose build timeline is unavailable (a build-infra problem). No author notice is planned until the pipeline recovers.

## Research on your request

- **Why approved PRs with auto-merge sit at BLOCKED.**
  - Cause: a required check has no result on heads pushed before that check became required. Both EasyCLA and Semgrep are required on master; EasyCLA most likely became required between 2026-09-08 and 2026-09-22. GitHub shows such a PR as BLOCKED with no failing check.
  - Qualified-approval coverage is not a merge gate: #29580 merged with only our approval.
  - Fix for a missing EasyCLA result: comment `/easycla`.
  - Fix for a missing Semgrep run: update the branch from master. On a fork PR, GitHub then holds the Semgrep and CodeQL workflows at `action_required` until a maintainer approves each run. Our approval stayed on the new head.
  - EasyCLA FAILURE means the author hasn't signed the CLA; `/easycla` can't fix that. Each sweep asks those authors once to sign.
  - The full steps are in `policy/merge.md` ("Merge queue: check, fix, merge").
- **#29641 (EVPN multihoming PTF test plan) against our EVPN suites.** Full report: `~/.cache/review-tracking/975226037316/29641/evpn-suite-compare.md`.
  - No collisions with upstream #28581 (`tests/vxlan/`) or internal private-sonic-mgmt `tests/evpn/`: files, fixtures, CLI options, VLAN/VNI ranges and topologies are all distinct.
  - Internal private-sonic-mgmt master already has EVPN-MH tests (`tests/vxlan/test_vxlan_evpn_mh*.py`, not upstream). They cover most of the plan's cases (TC1/2, 5, 6, 8, 11, parts of 7, 10, 13); not TC9 (two of three uplinks lost) or TC12 (config reload).
  - MAC sync mode: the plan calls FPM "future", but FPM sync is on master (sonic-swss#4857, sonic-buildimage#29312). It is selectable and the default is still `kernel`; `L3EvpnMH` always uses FPM. Our private images refuse an ES in kernel mode, so #29067's default run can't work on them.
  - There are three copies of a MAC-sync-mode helper (#28581, #29067, internal); a shared `tests/common` helper would be better.
  - [Our comment on #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641#issuecomment-7737765476) asks for FPM coverage and which image produced the results, and offers to share #28581's helper.
- **`/tmp/from_t1.json` race (candidate issue).** `ARP_RESPONDER_DEFAULT_CONFIG` is written on the sonic-mgmt host and shared across concurrent runs; 6 test files use it. The `/tmp/arp_responder_acl.ready` marker is not affected: it lives on the PTF container, which is per testbed.

## Briefs

Same order as [Your decisions](#your-decisions).

<a id="pr-29669"></a>

### [PR #29669](https://github.com/sonic-net/sonic-mgmt/pull/29669) — vpp: enable packet_trimming and test_cacl_application in t0-vpp
- **Author / affiliation / trust:** yue-fred-gao / Cisco / High
- **➡ Recommendation:** **Approve.** The diff is identical to the head you, dypet and aaronber0614 approved; the push only resolved a merge conflict, and the gating t0-vpp run is green on the new head.
- **Type / complexity:** CI test enablement (pipeline list only) / Low, 1 file, +6/-0.
- **Summary:** Adds `cacl/test_cacl_application.py` and the four `packet_trimming/*` modules to the `t0-vpp` list in `.azure-pipelines/pr_test_scripts.yaml`, mirroring `t1-lag-vpp`.
- **Reviews:** all three approvals (yours, dypet, aaronber0614) were dismissed by the conflict-resolution push; no approval on GitHub now. No open human threads. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none; deferred VPP cases are tracked by sonic-buildimage#25789 in existing marks.
- **CI runs the test?** Yes. The gating t0-vpp Elastictest run at `291a9e0` lists all 5 modules: 22 pass, 33 skip, 0 fail. VPP SAI trimming supports symmetric mode only; the other cases skip on existing marks.
- **Posted:** a Comment review with no findings.
- **Before merging:** needs a fresh approval at `291a9e0`. Squash with "Enable packet_trimming and test_cacl_application in t0-vpp" plus the sign-off (the head commit is "Remove trailing space" and the branch has a merge commit).

[↑ back to your decisions](#your-decisions)

<a id="pr-29578"></a>

### [PR #29578](https://github.com/sonic-net/sonic-mgmt/pull/29578) — Increase maximum message sizes for the gNMI server
- **Author / affiliation / trust:** vitor-arista / Arista / High
- **➡ Recommendation:** **Approve, and hold the merge until sonic-buildimage#31155 lands.** The change is correct, but merged first the gNMI suite runs a server configured unlike the shipped one, and the code comment's parity claim is false until then.
- **Type / complexity:** Bug fix (test infra) / Trivial, +3 lines in `apply_cert_config`.
- **Summary:** `gnmi/test_gnmi.py` fails on `t0-isolated-v6-d32u32s2` because COUNTERS_DB responses exceed the 4 MiB default send limit. The fixture now starts the gNMI server with 8 MiB send/recv limits. Pairs with sonic-buildimage#31155 (product, open) and #29579 (pygnmi client limit, open).
- **Reviews:** donghaolicd and davidm-arista approved at head (davidm-arista shares the author's company). ronan-nexthop commented twice and never approved; his per-test opt-in thread is answered and he replied "no problem with this so". **Matches description:** Yes. **Conflicts / dups:** none; #29579 is the client-side counterpart. **Linked issues:** none.
- **CI runs the test?** Partial. KVM t0 and t1-lag run `gnmi/test_gnmi*.py` green at head, so the server starts with the new flags; CI can't reach the >4 MiB case. The author reports an Arista-7060X6 pass on master and 202605, and a failure without the change.
- **Posted (Comment):** Minor, `helper.py:73-75` says the flags match `gnmi-native.sh`, which holds only once sonic-buildimage#31155 merges; Nit, SmartSwitch gets 32 MiB from `gnmi-native.sh`.
- **Before merging:** sonic-buildimage#31155 merged (in-tree, no submodule bump needed). Participant gate: ronan-nexthop's approval, or `--participant-ok ronan-nexthop` if you judge his thread settled. GitHub already shows Approved and mergeable, with the `automerge` label on.

[↑ back to your decisions](#your-decisions)

<a id="pr-28328"></a>

### [PR #28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) — Add tests to verify BGP Withdrawal of static route when associated interface is down
- **Author / affiliation / trust:** sridhartalari / Cisco / Low
- **➡ Recommendation:** **Approve.** Both round-1 items are fixed at `a6b6af6`, neither lens found anything new, and KVM t0 CI runs the tests.
- **Type / complexity:** New tests / Low-Med, 1 file, +158/-0.
- **Summary:** Two ipv4/ipv6 t0 tests in `route/test_static_route.py` (direct and recursive): install a static route via a T1 PortChannel peer, shut the PortChannel, assert RIB removal and BGP withdrawal, then restore and assert reinstall and re-advertisement.
- **Reviews:** none besides ours; requested reviewers prsunny, wenyiz2021, xwjiang-ms and prabhataravind haven't engaged. **Matches description:** Yes; the commit message now describes the new tests. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes. `route/test_static_route.py` is in the t0 PR test lists. The kvmtest jobs (t0, t0-vpp, t1-lag-vpp, t0-csonic) are still running at head; the same tree passed them at `1057e01`. The author reports 4/4 on a cisco-8000 T0 sim.
- **Posted (Comment):** round-1 items fixed (commit message reworded; the failure path waits for the T1 BGP session after `no_shutdown`); no new findings.
- **Before merging:** green kvmtest at head. EasyCLA and DCO pass. Low-trust author: needs a cross-company approval.

[↑ back to your decisions](#your-decisions)

<a id="pr-29641"></a>

### [PR #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641) — [docs/testplan] Add EVPN multihoming PTF test plan
- **Author / affiliation / trust:** srajarajendran / unknown / Unproven (agent-authored body)
- **➡ Recommendation:** **Approve**, sequenced with or after #29067.
- **Type / complexity:** New test plan (docs) / Low, 1 file, +389.
- **Summary:** Test plan for 13 all-active EVPN-MH PTF cases on `dualtor-aa`; automation is in companion PR #29067 (open).
- **Reviews:** none; four requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** #29067 mentioned, track only.
- **CI runs the test?** N-A (not a test).
- **Posted:** no findings (CLI, `EVPN_ETHERNET_SEGMENT` handling, topology and all 13 case names checked).
- **Our comment:** asks for FPM coverage and which image produced the results; offers #28581's helper (see [Research](#research-on-your-request)).
- **Before merging:** it documents files that exist only in unmerged #29067. An EVPN SME glance would help, given an Unproven author.

[↑ back to your decisions](#your-decisions)

<a id="pr-29925"></a>

### [PR #29925](https://github.com/sonic-net/sonic-mgmt/pull/29925) — [packet_trimming] Reload config after GCU tests to prevent warm reboot failures
- **Author / affiliation / trust:** xixuej / NVIDIA / High
- **➡ Recommendation:** **Approve.** Reaches the root cause and reuses the existing packet-trimming teardown call.
- **Type / complexity:** Bug fix (test teardown) / Low, 3 files, +15/-57.
- **Summary:** GCU rollback can't remove `SWITCH_TRIMMING` from the ASIC, so the next warm reboot tried to restore trim size 128, which Spectrum-6 rejects. Teardown now does `config_reload(safe_reload=True, ...)` instead of checkpoint/rollback.
- **Reviews:** none besides ours; five requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** `Fixes #29924`; auto-closes on merge.
- **CI runs the test?** No (skipped on vs and vpp). The author reports a 202611 hardware pass followed by `test_warm_reboot` (prose, no log), and the reload call matches `packet_trimming/conftest.py:310`.
- **Posted:** no findings.

[↑ back to your decisions](#your-decisions)

<a id="pr-27982"></a>

### [PR #27982](https://github.com/sonic-net/sonic-mgmt/pull/27982) — [pfcwd] Add timer validation tests
- **Author / affiliation / trust:** Bojun-Feng / unknown / Low
- **➡ Recommendation:** **Approve.** All four round-1 findings are fixed and verified in code; no new issue.
- **Type / complexity:** New test / Low, 2 files, +68/-1.
- **Summary:** `test_pfcwd_start_timer_validation` covers sonic-utilities#4898: detection or restoration below POLL_INTERVAL is rejected with CONFIG_DB unchanged in every namespace; 600/600 is accepted on every port. Also narrows the Mellanox #21466 xfail to `test_pfcwd_show_stat`.
- **Reviews:** our round-1 Request changes still counts on GitHub; a Comment review doesn't clear it. No other reviews. **Matches description:** Yes; the xfail narrowing isn't in the body. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0, t1-lag; VS runs software PFCWD).
- **Posted (nit, optional):** mention the xfail narrowing in the body.
- **Before merging:** approving replaces our Request changes.

[↑ back to your decisions](#your-decisions)

<a id="pr-29854"></a>

### [PR #29854](https://github.com/sonic-net/sonic-mgmt/pull/29854) — [dhcp_relay] Derive DHCP reply fields once in PTF setUp
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Behavior-preserving refactor with hardware evidence at the reviewed head.
- **Type / complexity:** Test refactor / Low, 1 file, +34/-103.
- **Summary:** The PTF DHCP relay test computes `relay_giaddr` and `server_id` once in `setUp`, builds OFFER and ACK through one helper, and drops a reply-side assertion that only checked test-built packets.
- **Reviews:** ashutosh-agrawal (author of #28272) approved at head. **Matches description:** Yes. **Conflicts / dups:** text conflict with the author's own draft #26315 only. **Linked issues:** none.
- **CI runs the test?** Partial. KVM t0 and dualtor run `test_dhcp_relay.py`; the author's physical run at head (m0, t0, dualtor-aa) covers `test_dhcpv4_relay.py`.
- **Merge-time:** strip the Copilot trailers; the sign-off is handle-only.

[↑ back to your decisions](#your-decisions)

<a id="pr-29881"></a>

### [PR #29881](https://github.com/sonic-net/sonic-mgmt/pull/29881) — [platform_tests/fwutil]: Skip BMC firmware on a switch with SONiC BMC
- **Author / affiliation / trust:** weiguo-nvidia / NVIDIA / Expert
- **➡ Recommendation:** **Approve.** Small applicability fix that matches product behavior at master's pin.
- **Type / complexity:** Bug fix (test harness) / Low.
- **Summary:** Adds `get_bmc_os` / `is_sonic_bmc_os` (wrapping `show platform bmc os`) and drops the BMC flavor entry when the BMC runs SONiC, so fwutil stops trying an OpenBMC SSH login (#29880).
- **Reviews:** fzjalfred and nikamirrr approved at head. **Matches description:** Yes. **Conflicts / dups:** #29219 (same author) adds a byte-identical `bmc.py` hunk; merges cleanly either order. **Linked issues:** `Fixes #29880`; check it closed after merge.
- **CI runs the test?** No (fwutil tests skip on non-Mellanox). Vendor-own-hardware exception applies (SN6600_LD).
- **Posted (nits):** `get_bmc_os` asserts on rc=1 on non-switch-host DUTs (return None instead); `master` is unticked under "Tested branch".

[↑ back to your decisions](#your-decisions)

<a id="pr-28867"></a>

### [PR #28867](https://github.com/sonic-net/sonic-mgmt/pull/28867) — [chassis] [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Data-only removal of a vs-only skip; the test still guards itself. Chassis: review only, never merge (Rule 11).
- **Type / complexity:** Test-infra cleanup / Low, 1 file, -5.
- **Summary:** Deletes the `vs` + `t2` entry for `layer1/test_port_error.py` from the vs t2 mark file; on vs t2 the test now collects and skips itself (no PTP topo, no supported platform).
- **Reviews:** kkosciuszkiewicz-arista approved at head. **Matches description:** Yes; the body says coverage means collection. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No, by design: it skips itself on vs t2. kvmtest-t2 is green.
- **Posted (nit):** Copilot `Co-authored-by` trailer.

[↑ back to your decisions](#your-decisions)

<a id="pr-28882"></a>

### [PR #28882](https://github.com/sonic-net/sonic-mgmt/pull/28882) — [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** vs-only skip removal; the t2 checker runs it green. Chassis: review only, never merge (Rule 11).
- **Type / complexity:** Test enablement / Low, 1 file, -5.
- **Summary:** Removes the `vs` + `t2` skip for `gnmi/test_gnmi_countersdb.py`.
- **Reviews:** kkosciuszkiewicz-arista approved. **Matches description:** Yes, except the buffer-queue half of one case can't run on VOQ linecards. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes. kvmtest-t2 ran it: 21 pass / 14 skip / 0 fail.
- **Posted (non-gating):** Minor, `test_gnmi_queue_buffer_cnt` parses VOQ BUFFER_QUEUE keys wrong (pre-existing); Minor, Copilot trailer.

[↑ back to your decisions](#your-decisions)

<a id="pr-28885"></a>

### [PR #28885](https://github.com/sonic-net/sonic-mgmt/pull/28885) — [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Removes a flakiness skip with no root cause; t2 CI green at head plus 3 author repetitions. Chassis: review only, never merge (Rule 11).
- **Type / complexity:** Test enablement / Low, 1 file, -5.
- **Summary:** Removes the `gnmi/test_gnmi_appldb.py` vs t2 skip from #20124; the test now uses the managed-TLS fixture from #28298.
- **Reviews:** kkosciuszkiewicz-arista approved at head. **Matches description:** Yes. **Conflicts / dups:** trivial text conflict with sibling #28884. **Linked issues:** none.
- **CI runs the test?** Yes (kvmtest-t2 selected and ran it, 0 failures).
- **Posted (FYI):** #28884 conflict heads-up.

[↑ back to your decisions](#your-decisions)

<a id="pr-28887"></a>

### [PR #28887](https://github.com/sonic-net/sonic-mgmt/pull/28887) — [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Minimal skip removal; t2 CI runs it green, and the author's 3x run answers the original flakiness reason. Chassis: review only, never merge (Rule 11).
- **Type / complexity:** Test enablement / Low, 1 file, -5.
- **Summary:** Removes the `gnmi/test_gnoi_os.py` vs t2 skip from #20124.
- **Reviews:** none besides ours; the conditional-mark owners haven't responded. **Matches description:** Yes. **Conflicts / dups:** trivial text conflict with sibling #28888. **Linked issues:** none (ADO only).
- **CI runs the test?** Yes (kvmtest-t2: 17 pass / 13 skip / 0 fail).
- **Posted (nits):** Copilot trailer; #28888 conflict heads-up.

[↑ back to your decisions](#your-decisions)

<a id="pr-28888"></a>

### [PR #28888](https://github.com/sonic-net/sonic-mgmt/pull/28888) — [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Correctly scoped skip removal with t2 CI coverage and repeat-run evidence. Chassis: review only, never merge (Rule 11).
- **Type / complexity:** Test enablement / Low, 1 file, -5.
- **Summary:** Removes the `gnmi/test_gnoi_system.py` vs t2 skip from #20124.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** trivial text conflicts with siblings #28887 and #28889. **Linked issues:** none (ADO only).
- **CI runs the test?** Yes (kvmtest-t2: 16 pass / 13 skip / 0 fail).
- **Posted (nits):** sibling conflict heads-up; Copilot trailer.

[↑ back to your decisions](#your-decisions)
