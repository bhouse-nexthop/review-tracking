# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief below; the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post an approval until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Your decisions](#your-decisions) 42 (Approve 39 · Get another opinion 1 · Needs human decision 2) · [Approved, not merged yet](#approved-not-merged-yet) 6 · [People responded](#people-responded) 43 · [Held mechanical posts](#held-mechanical-posts) 98 (58 CI-fail · 1 conflict ping · 9 escalations · 30 `/azp run`s; plus 40 infra holds) · [Research](#research-on-your-request) 3

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review and waits on your "approve #N". Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11). SmartSwitch PRs are review only too (Rule 11b).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#29772](#pr-29772) | [gcu] Enable Monit refresh for BGP listener tests | zypgithub / NVIDIA / High | Yes | **Approve**: 2-line opt-in marker with precedent | nhe-NV approved; GitHub shows Approved and mergeable |
| [#29831](#pr-29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC / Microsoft / High | Yes (incl. multi-ASIC) | **Approve**: skip removal plus per-ASIC backup fix | **CI fails at head** (`kvmtest-t1-lag`); on the held [CI-fail list](#ci-fail-notices-58). No other reviews |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | Our comment asks for FPM coverage and which image produced the results; no reply. Companion #29067 fails DCO. No other reviews |
| [#27800](#pr-27800) | Add mgmt test for inode monit change | FengPan-Frank / Microsoft / High | Yes | **Approve** (with nits): the release-gate blocker is invalid under the branch-pairing rule | Our Request changes is dismissed and our correction is posted; no reply. kperumalbfn approved; GitHub shows Approved and mergeable |
| [#27908](#pr-27908) | [loganalyzer] Do not log ignore_regex | vitor-arista / Arista / High | Yes | **Approve**: one-line removal of a debug log; no behavior change | No reply; no other reviews |
| [#28043](#pr-28043) | Add Mellanox-SN6810 memory utilization configuration | xixuej / NVIDIA / High | Partial (JSON parsed; vendor HW) | **Approve**: one-HwSKU threshold following the sibling pattern | nhe-NV and lipxu approved; GitHub shows Approved |
| [#28328](#pr-28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | **Approve**: decisive static-route BGP-withdraw tests that KVM t0 CI runs | **Head moved since our review; needs re-review.** The author says `1057e01` fixes both our items. **EasyCLA fails**: the author hasn't signed the CLA; we asked, no reply |
| [#28822](#pr-28822) | [copp] Use a fresh Monit memory sample after CONFIG_DB restore | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | **Approve**: fresh Monit sample matches the root cause; every caller migrated | StormLiangMS posted AI findings after our review (180 s poll when the refresh time is unset; C locale for `date`; longer syslog teardowns). No author reply; no approvals |
| [#28872](#pr-28872) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: the multi-ASIC gate ran the re-enabled test green | wrideout-arista approved; GitHub shows Approved |
| [#28883](#pr-28883) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnoi_system_reboot.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: KVM-only skip removal; the cold-reboot case runs | kkosciuszkiewicz-arista approved; review still required |
| [#28886](#pr-28886) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_file.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: vs-only t2 skip removal; 3 repeat runs plus a green kvmtest-t2 run | Has the `chassis` label, but our review reads it as not chassis (vs t2 KVM conditional mark only). Whether Rule 11 applies is your call. No other reviews |
| [#28953](#pr-28953) | [vxlan]: Wait for the PortChannel to rejoin ECMP in test_underlay_portchannel_shutdown | wsycqyz / Microsoft / Expert | Yes (t1-lag-vpp) | **Approve**: polls for ECMP rejoin and hardens the next-hop parser; nits only | Bojun-Feng approved; review still required |
| [#28957](#pr-28957) | Stabilize VPP inner hashing ECMP balancing with more samples | mssonicbld / Microsoft (AI) / Expert | Yes (t0-vpp) | **Approve**: 20 to 40 samples at the same threshold | No other reviews |
| [#29051](#pr-29051) | [golden_config]: Skip dual-ToR MUX_CABLE fields unsupported by DUT YANG | yyynini / Microsoft / Expert | Partial (unit test not collected) | **Approve**: writes MUX_CABLE fields only when the DUT YANG has the leaf | lolyu and zjswhhh approved; GitHub shows Approved |
| [#29061](#pr-29061) | Fix bgmon for masic platforms | rawal01 / Nokia / High | Partial (single-ASIC only; + HW) | **Approve**: per-ASIC bgpmon calls match the per-namespace model; coordinate with #29832 (open) | No other reviews |
| [#29174](#pr-29174) | [gnmi] Reset start limit before CONFIG_DB VRF restoration | mssonicbld / Microsoft (AI) / Expert | Yes (+ KVM repro) | **Approve**: `systemctl reset-failed gnmi` before the restart | bpar9 approved; GitHub shows Approved |
| [#29180](#pr-29180) | [H6-128][snmp] Extend yes watchdog on high vCPU platforms and fix teardown | sanjair-git / Nokia / Expert | Partial (+ HW) | **Approve**: sizes the `yes` watchdog for >16 vCPUs and fixes teardown; one non-blocking Minor | No other reviews |
| [#29245](#pr-29245) | [bgp] Handle coalesced UPDATE messages in update timer tests | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: matches every BGPUpdate in coalesced segments | No other reviews |
| [#29285](#pr-29285) | [zmq] Bound gNMI client execution and report failures | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: bounds the gNMI client run and asserts its rc | No other reviews |
| [#29323](#pr-29323) | [show_techsupport] Fix test_techsupport_commands on SimX platforms | AntonHryshchuk / NVIDIA / Expert | Partial (vendor HW) | **Approve**: on SimX expects only `show platform summary`, matching sonic-utilities#2042 | congh-nvidia (same company) approved; review still required |
| [#29330](#pr-29330) | bgp: scope converged EOS cleanup in IPv6 NLRI test | bingwang-ms / Microsoft / Expert | No (+ HW pass) | **Approve**: VRF-scoped converged-EOS cleanup; physical LT2 pass including teardown | wenjwang-nv asked for a 202605 backport. 2 Copilot threads unanswered. No approvals |
| [#29490](#pr-29490) | [route] Guard static-route churn recording against log rotation | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: wraps the recording window in `DisableLogrotateCronContext` | **Conflicts with master.** No other reviews |
| [#29518](#pr-29518) | Wait for mux recovery before Y-cable fault injection | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor, dualtor-vpp) | **Approve**: waits for mux health using the teardown's own predicate | No other reviews |
| [#29530](#pr-29530) | gnmi: subscribe before triggering interface events | nhegde-microsoft / Microsoft / High | Yes | **Approve**: subscribe before triggering events; checked against product source | aaronber0614 approved; GitHub shows Approved and mergeable |
| [#28600](#pr-28600) | [copp]: Read UDLD fanout platform only on SONiC fanouts | gshemesh2 / NVIDIA / Medium | No (needs a fanout) | **Approve**: two-line reorder fixes a crash on non-SONiC fanouts | vivekverma-arista and RapaportOded approved; bingwang-ms's approval was dismissed by a push. Review still required |
| [#25514](#pr-25514) | [tacacs]: Fix ssh_run_command hang on large Paramiko SSH output | Verma-Anukul / Cisco / Medium | Yes (+ HW repro) | **Approve**: every round-1 finding fixed, with offline regressions | **Our round-1 Request changes still counts on GitHub** until we approve. yxieca dismissed his own Request changes and hasn't approved |
| [#29269](#pr-29269) | [qos] Preserve Mellanox schedulers during probe initialization | zypgithub / NVIDIA / High | Partial (UT; vendor HW) | **Approve**: root cause verified; the UT fails if the bug returns | lipxu approved at head; GitHub shows Approved and mergeable |
| [#29859](#pr-29859) | [qos] Convert the SPC4+ LossyQueue margin from cells to packets | zypgithub / NVIDIA / High | No (vendor HW) | **Approve**: correct units fix scoped to SPC4+ | No other reviews |
| [#29865](#pr-29865) | [dualtor] Run ICMP responder in test_bgp_block_loopback1 | lolyu / Microsoft / Expert | Yes (dualtor-vpp) | **Approve**: one-line fixture import following the documented contract | No other reviews |
| [#29867](#pr-29867) | [link_local] Wait for downlink router interfaces to be removed before VLAN config | lolyu / Microsoft / Expert | Yes (t1-lag-vpp, t0-vpp) | **Approve**: polls the real RIF signal; asks for product-race tracking in the comment | ashutosh-agrawal approved; GitHub shows Approved and mergeable |
| [#29925](#pr-29925) | [packet_trimming] Reload config after GCU tests to prevent warm reboot failures | xixuej / NVIDIA / High | No (+ HW, prose) | **Approve**: config reload in place of a rollback orchagent can't apply | No other reviews |
| [#27982](#pr-27982) | [pfcwd] Add timer validation tests | Bojun-Feng / unknown / Low | Yes | **Approve**: all four round-1 findings fixed | **Our round-1 Request changes still counts on GitHub** until we approve. No other reviews |
| [#29854](#pr-29854) | [dhcp_relay] Derive DHCP reply fields once in PTF setUp | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | **Approve**: behavior-preserving refactor | ashutosh-agrawal approved; GitHub shows Approved and mergeable |
| [#29881](#pr-29881) | [platform_tests/fwutil]: Skip BMC firmware on a switch with SONiC BMC | weiguo-nvidia / NVIDIA / Expert | No (vendor HW) | **Approve**: drops the BMC flavor when the BMC runs SONiC | fzjalfred and nikamirrr approved; GitHub shows Approved and mergeable |
| [#28867](#pr-28867) | [chassis] [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py | YatishSVC / Microsoft / High | No by design (skips itself on vs t2) | **Approve**: data-only removal of a vs-only skip | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28882](#pr-28882) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: the t2 checker ran it green | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28885](#pr-28885) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 job green at head plus 3 author repetitions | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28887](#pr-28887) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |
| [#28888](#pr-28888) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |
| [#28955](#pr-28955) | [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps | wsycqyz / Microsoft / Expert | No (Cisco fanout HW) | **Get another opinion**: non-Cisco rewrite of a Cisco fanout service; conflicts with Cisco's open #25307; needs a Cisco owner ack | Our review: Request changes; no reply. Order against #25307 is open. Accepting the HW evidence (`--topology-validated`) is your call |
| [#29002](#pr-29002) | Skip ARP L3 RX_DRP checks on broadcom-dnx; select frontend DUT per hwsku | rawal01 / Nokia / High | Partial/No | **Needs human decision**: the skip hides vendor DNX defect #17139 | Our Request changes is posted; no reply. abdosi approved |
| [#29779](#pr-29779) | [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping | ediwibowo-msft / Microsoft / High | Partial | **Needs human decision**: apply `--not-chassis`? | Our evidence request is posted; no reply. `chassis` label on |

## Approved, not merged yet

bhouse-nexthop has approved each of these at its current head. None is in the merge queue (it is empty).

**Waiting on named participants** (GitHub shows them clean; our rule needs these participants first):
- [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937): techsupport test checks `ssd.dump`. yxieca, liat-grozovik and dprital took part and haven't approved; asked 12-15. nhe-NV approved.
- [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591): SN6600 t0/t1 HWSKUs in the memory-utilization map. AharonMalkin (approval dismissed) and dprital haven't approved; asked 12-15. illia-kotvitskyi approved at an older head.
- [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797): wred tests clean up the SRv6 static route after each case (fixes #29796). AharonMalkin and rawal01 had their approvals dismissed by a later push and haven't re-approved; asked 12-15. mramezani95 and nhe-NV approved at head.

**Auto-merge on, GitHub reports BLOCKED:**
- [#28099](https://github.com/sonic-net/sonic-mgmt/pull/28099): VXLAN subinterface test writes CONFIG_DB per key. The branch is updated from master (head `bd22684`) so the required Semgrep check can run, and our approval is re-applied at that head. CI is running and Semgrep has no result yet. It queues itself once the required checks pass.

**Approved, nothing queued** (GitHub shows them clean; auto-merge is off):
- [#27819](https://github.com/sonic-net/sonic-mgmt/pull/27819): test plan for BMC graceful shutdown. Our approval is at head `b6f9097`. ediwibowo-msft and weiguo-nvidia commented and haven't approved; william8545 approved an older head.
- [#28397](https://github.com/sonic-net/sonic-mgmt/pull/28397): docs drop `ACL_ACTION|FLOW_OP` from switch_capabilities_facts. NextHop author (spandan-nexthop); Bojun-Feng and bpar9 approved. It has no ledger record.

## People responded

A person other than the author's bots responded after our hand-off and we haven't acted on it. Nothing here has been answered.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca's AI review lists blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). The author has been silent since 2025-08-05. Conflicting | Close (also on the [escalation list](#escalations-9)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author): still relevant; rebased; `delay_time` is honored before power-on. DCO fails on the head | Send the held [CI-fail notice](#ci-fail-notices-58) (DCO sign-off) |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author): "It would have really helped if you had not waited _ten months_." Not rebased; conflicting | A short human reply is your call |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408: database autorestart won't be supported, so the change isn't needed; asked the author to close. Conflicting | Close (also on the escalation list) |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | ytzur1 asked 12-15 whether we saw the logs added as evidence. rgarofano-arista said "passed" for 202605 with no detail. AntonHryshchuk approved; dprital asked us to approve. Head `6854ba1` is newer than our evidence request | Re-review against the new evidence |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD) role and vm topology updates | suvemula537 (author): still active; fixes folded in from #29710; master merged. CI fails at head (dualtor) | Send the held CI-fail notice; re-review once green (yejianquan's blockers are the bar) |
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server URL in mgmtIpv6Only setups | vitor-arista (author): "The changes here have been addressed." CI fails at head (multi-asic-t1) | Re-review once CI is green |
| [#27114](https://github.com/sonic-net/sonic-mgmt/pull/27114) | [hash_test] Increase sporadic-loss retry from 2 to 3 for NVGRE/VxLAN hash tests | gshemesh2 (author) answered all five points; the body now says the third attempt applies to every `HashTest` subclass. Asks us to update our review | Re-review |
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal (author): fixes in `a47b5a1` (cleanup registered before either ToR changes). CI fails at head (kvmtest-t0) | Re-review once CI is green |
| [#27466](https://github.com/sonic-net/sonic-mgmt/pull/27466) | [bgp] Get LLDP neighbor by nbrhosts membership | wenyiz2021 (author) points at `lldp/test_lldp_syncd.py`, which reads LLDP entries from APPL_DB, as another way to do it | Reply on the approach |
| [#27731](https://github.com/sonic-net/sonic-mgmt/pull/27731) | [conditional_mark]: Skip saitests folder for BMC as they are unit tests | vivekverma-arista left a Comment review with an empty body | Check for inline comments; likely nothing to do |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov (author): rebased, 131 Snappi unit tests pass, asks for review. CI fails at head | Send the held CI-fail notice; re-review once green |
| [#28000](https://github.com/sonic-net/sonic-mgmt/pull/28000) | [bgp/test_traffic_shift] Increase route recovery wait to 900s | zypgithub (author) reworded the body to drop the hold-timer claim, and reports a T1 run that still failed with the 900 s wait | Re-review; that failure questions the fix |
| [#28004](https://github.com/sonic-net/sonic-mgmt/pull/28004) | [generic_hash] Drop unsupported combos at collection from HASH_CAPABILITIES | echuawu (author) answered both comments, with long-running pass results for the first | Re-review |
| [#28056](https://github.com/sonic-net/sonic-mgmt/pull/28056) | Skip test_seq_idf_isolation on backendspinerouter | echuawu (author): the pytest summary shows the skip reason; regular t2 isn't supported yet | Re-review |
| [#28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu (author) asks for a better idea than updating the skip condition for every new platform | Reply with a suggestion |
| [#28188](https://github.com/sonic-net/sonic-mgmt/pull/28188) | [dualtor] Prevent neighbor relearning during standby removal | Ndancejic (author): at head `d8ae78b` both hardware cases passed on the 202605 image; logs show no packets reached the server | Re-review |
| [#28775](https://github.com/sonic-net/sonic-mgmt/pull/28775) | snappi: only clear macsec counters on MACsec test runs | vchennepalli (author): all five items addressed in `a2b0cae`, with before/after evidence. CI fails at head (dualtor-aa-vpp) | Re-review once CI is green |
| [#28929](https://github.com/sonic-net/sonic-mgmt/pull/28929) | Fix PortChannel member flap convergence in pc/test_po_voq.py | narasim-microsoft (author): addressed in `d38f99d`; all five cases passed on a Nokia IXR-7250E T2. CI fails at head (Pre_test Dependency Check) | Re-review. Chassis label: review only, never merge |
| [#28988](https://github.com/sonic-net/sonic-mgmt/pull/28988) | Add PTF as NTP server always | saiarcot895 (author): no matching physical or multi-server testbed; the rest comes in a follow-up PR | Decide whether to accept without hardware evidence |
| [#29035](https://github.com/sonic-net/sonic-mgmt/pull/29035) | Skip dualtor PTF autouse fixtures on the L3 EVPN MH topologies with ptf_emulated_lacp_hosts | shiviprakash (author) ran a probe module on a bgp-evpn-mh-lacp-dtor bed; all five guards fire. CI fails at head (dualtor, multi-asic-t1, t0-vpp) | Re-review once CI is green |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran (author) fixed the pre-commit lint errors (`a4a2fb6`). DCO fails at that head | Send the held CI-fail notice (DCO sign-off) |
| [#29071](https://github.com/sonic-net/sonic-mgmt/pull/29071) | [pfcwd] Account for additional detection confirmation poll in test_pfcwd_timer_accuracy.py | StormLiangMS posted a 202611 verification run: both timer checks passed; unrelated teardown errors remain | Re-review with the new evidence |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia (author): conflicts resolved; asks us to take another look. yxieca's blockers are addressed. Only the optional `dualtor-vpp` job fails | Re-review; drop the held CI-fail notice |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | jchanArista asks kenneth-arista (author) for a 2026-07 backport. CI fails (dualtor) | No action on the backport (author's and release managers' call). CI-fail notice is held |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao (author): our comments are fixed; asks for a re-review. Only the optional `dualtor-vpp` job fails | Re-review |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft (author): our findings fixed in `420998d` / `32775ba`; maintainers pinged. Copilot flags convergence timing. Conflicting; CI fails | Send the held CI-fail notice; re-review once rebased and green |
| [#29399](https://github.com/sonic-net/sonic-mgmt/pull/29399) | Fix SRV6 configuration update and removal tests on multi-ASIC devices | jchanArista (author): "Addressed. Passing run has a valid kusto id." | Re-review |
| [#29418](https://github.com/sonic-net/sonic-mgmt/pull/29418) | [minigraph]: Generate ToR VLANs in the owning ASIC sections | StormLiangMS lists items to fix before merge, starting with duplicate gateways for cross-ASIC split VLANs in `minigraph_dpg_asic.j2` | None for us; the author owes answers to both reviews |
| [#29430](https://github.com/sonic-net/sonic-mgmt/pull/29430) | [bgp] Run t0 BGP checks in the ASIC namespace on isolated topologies | YatishSVC (author) answered with a VS 4-ASIC t1 Elastictest run. jchanArista approved after a physical dual-ASIC 202605 run | Re-review |
| [#29432](https://github.com/sonic-net/sonic-mgmt/pull/29432) | [vlan] Run test_host_vlan in the VLAN's ASIC namespace on multi-ASIC DUTs | YatishSVC (author) ran head `c4927cf` on a 2-ASIC isolated VS bed; setup fails without the change | Re-review |
| [#29506](https://github.com/sonic-net/sonic-mgmt/pull/29506) | Add software-control transceiver tests | echuawu (author) posted results on a normal and a CPO platform | Re-review |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont (author): rebased; depends on #29515 (open), which should be reviewed first. CI fails | Review #29515 first, then re-review |
| [#29552](https://github.com/sonic-net/sonic-mgmt/pull/29552) | [fdb] Run FDB flush/aging/learning/move tests per ASIC on isolated topologies | YatishSVC (author) pushed `b198c7c` for our items | Re-review |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC (author) pushed `941afad` with isolated 2-ASIC VS results; a multi-ASIC hardware run is promised. CodeQL fails at head | Re-review after the hardware run |
| [#29579](https://github.com/sonic-net/sonic-mgmt/pull/29579) | [gnmi] Raise pygnmi receive limit for full COUNTERS_DB responses | donghaolicd asked the author to resolve comments. aftabarista (author) is fine with xwjiang-ms's #28401 landing instead and waits for his view | Decide between this and #28401 once xwjiang-ms answers |
| [#29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) | [transceiver] Add VDM Adv TC1 and S1 tests | pnakka28 (author): comment addressed and results updated; asks for a re-review | Re-review |
| [#29661](https://github.com/sonic-net/sonic-mgmt/pull/29661) | [route] Run static route and BGP ECMP tests on isolated multi-ASIC topologies | YatishSVC (author) pushed `5a5da08` with without/with runs on isolated 2-ASIC VS and single-ASIC t0 | Re-review |
| [#29669](https://github.com/sonic-net/sonic-mgmt/pull/29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao (author) merged master to clear the conflict and asks us to check. The push dismissed every approval, ours included. Pre_test Static Analysis fails (trailing whitespace in `pr_test_scripts.yaml`) | Ask for the whitespace fix; re-approve once CI is green |
| [#29674](https://github.com/sonic-net/sonic-mgmt/pull/29674) | [stress] Wait for CRM route counts to stabilize before capturing announced baseline | xixuej (author) posted before/after logs from `dualtor-aa-64-breakout` | Re-review |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | jchanArista approved after a physical dual-ASIC 202605 run. CI fails at head (dualtor) | Re-review once CI is green |
| [#29755](https://github.com/sonic-net/sonic-mgmt/pull/29755) | [parallel] Propagate pytest failures from child processes | ydumanskyi-arista requested changes: a worker's failure is still missed in another case | None for us; waiting on the author |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | YatishSVC approved. DCO and CI fail at head | No action on another reviewer's approval; CI-fail notice is held |

## Held mechanical posts

These are not sent. Each needs Brad's go-ahead. Settle these first:

- **(a) sweep.py bug (blocks all CI-fail notices):** the sweep lists [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) for a CI-fail notice. Its failure is an infra failure after our `/azp run`, and we already retracted that notice. Fix the tool before any CI-fail notice goes out.
- **(b) DCO failures:** on #20004, #29067 and #29124 the failing check is DCO (missing sign-off), on the current head. #20004 and #29067's authors pushed after our last notice. The notice should ask for a sign-off.
- **(c) Optional-only failures:** 11 PRs fail only an `[OPTIONAL]` job, so a CI-fail notice is likely wrong: #23280, #25227, #25534, #25692, #27559, #27900, #28891, #29103, #29299, #29807, #29821.
- **(d) #26752, possible wrong notice:** our "re-triggered CI, still failing" comment looks wrong (docs-only PR; Azure shows neutral). This is the same class as the #26530 retraction. A retraction is not posted; your call.
- **(e) `/azp run`s (30):**
  - 24 rule 2b no-CI runs. These clean PRs have no CI checks at all, and the rule posts one `/azp run` per head SHA: #18406, #18519, #18653, #18722, #18899, #19020, #19234, #19256, #19962, #20344, #20504, #21115, #21176, #21242, #21388, #21420, #21621, #21651, #21689, #21957, #21960, #22300, #22331, #22520. Most were last pushed in 2025. #18653, #18722, #21115 and #22300 already have someone else's approval.
  - 6 stale reruns: #24990 (rule 3, failing CI from 11-27, not retried) and #27504, #29142, #29143, #29144, #29147 (rule 2, clean with passing CI from 11-27). Our Request changes is open on the last five.

### CI-fail notices (58)

"Why" gives the date of the failing run.

| PR | Title | Author | Why | Note |
|----|-------|--------|-----|------|
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec | DCO fails on current head | The author rebased after our last notice (note b). Author replied; see [People responded](#people-responded) |
| [#22311](https://github.com/sonic-net/sonic-mgmt/pull/22311) | [infra] Run sanity checks in the parallel fixture manager | lolyu | fails after our `/azp run` (CI 12-11) |  |
| [#22711](https://github.com/sonic-net/sonic-mgmt/pull/22711) | Link Flap: Adding interface and drop counter checks for continuous link flap test. | rraghav-cisco | fails after our `/azp run` (CI 12-11) |  |
| [#22941](https://github.com/sonic-net/sonic-mgmt/pull/22941) | Add test for management VRF configuration and connectivity | vesuresh537 | fails after our `/azp run` (CI 12-10) |  |
| [#23280](https://github.com/sonic-net/sonic-mgmt/pull/23280) | Use sfp.get_power_override_support instead of hardcoded checks | arista-hpandya | fails after our `/azp run` (CI 12-11) | only the optional `dualtor-vpp` job fails (note c) |
| [#23946](https://github.com/sonic-net/sonic-mgmt/pull/23946) | [platform_tests]: Add breakout config_db validation and apply tests for TH5 SKUs | developfast | fails after our `/azp run` (CI 12-11) |  |
| [#24636](https://github.com/sonic-net/sonic-mgmt/pull/24636) | tests: common: Assign correct variables in get_common_supported_speeds | cpackham-atlnz | fails after our `/azp run` (CI 12-11) |  |
| [#24862](https://github.com/sonic-net/sonic-mgmt/pull/24862) | tests/dhcp_relay: add dhcp4relay negative PTF tests | cshivashgit | fails after our `/azp run` (CI 12-11) |  |
| [#24894](https://github.com/sonic-net/sonic-mgmt/pull/24894) | [gcu][dhcp-relay] Stabilize VLAN setup/teardown ordering to avoid orchagent route/refco... | Yogapriya-cisco | fails on current code (CI 12-10) |  |
| [#25088](https://github.com/sonic-net/sonic-mgmt/pull/25088) | Smartswitch: DPU: DASH VNET CRUD testcases | seveerap79 | fails after our `/azp run` (CI 12-10) |  |
| [#25117](https://github.com/sonic-net/sonic-mgmt/pull/25117) | Issue 24892: Infra for creating/deleting subinterface for testcases in 'sub_port_interf... | DeekshaBhandary | fails after our `/azp run` (CI 12-11) |  |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD)  role and vm topology updates | suvemula537 | fails on current code (CI 12-12) | Author asked for a re-review; see [People responded](#people-responded). Same author as #29710 |
| [#25227](https://github.com/sonic-net/sonic-mgmt/pull/25227) | [tests/common] Fix compare_crm_facts using wrong data source for righ… | saiashok0981 | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#25534](https://github.com/sonic-net/sonic-mgmt/pull/25534) | [bgp] Fix test_bgp_router_id router-id read for cSONiC neighbors | securely1g | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#25678](https://github.com/sonic-net/sonic-mgmt/pull/25678) | Add tests for SRv6 uA | sridhartalari | fails on current code (CI 12-12) |  |
| [#25692](https://github.com/sonic-net/sonic-mgmt/pull/25692) | Add ocs-mgmt.yml to provide host-specific variables for the svt inventory | lightsyou | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#25785](https://github.com/sonic-net/sonic-mgmt/pull/25785) | [dhcp_relay] Add DHCPv6 relay VRF tests | AnantKishorSharma | fails after our `/azp run` (CI 12-11) |  |
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server URL in mgmtIpv6Only setups | vitor-arista | fails after our `/azp run` (CI 12-12) | Author says our items are addressed; see [People responded](#people-responded) |
| [#25989](https://github.com/sonic-net/sonic-mgmt/pull/25989) | Removing hardcoded portions of IPs used in _set_routs_on_dut | albertovillarreal-keys | fails after our `/azp run` (CI 12-11) |  |
| [#26389](https://github.com/sonic-net/sonic-mgmt/pull/26389) | Add Juniper-QFX5241-64-OD/QD hwsku to Broadcom testbed variables in master | SaiYasaswiniP | fails after our `/azp run` (CI 12-11) |  |
| [#26476](https://github.com/sonic-net/sonic-mgmt/pull/26476) | tests/vlan: add static L2 forwarding tests (mac-learning, BUM flood, static FDB) | AnantKishorSharma | fails after our `/azp run` (CI 12-11) |  |
| [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) | master: Clean up conditional mark | wrideout-arista | fails after our `/azp run` (CI 12-12) | **Do not send (note a):** an infra failure we already retracted |
| [#26837](https://github.com/sonic-net/sonic-mgmt/pull/26837) | Fix EOS fanout speed parsing | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#26862](https://github.com/sonic-net/sonic-mgmt/pull/26862) | Increase timeout for zero routes after shutting down bgp on large topos | arista-nwolfe | fails after our `/azp run` (CI 12-11) |  |
| [#27244](https://github.com/sonic-net/sonic-mgmt/pull/27244) | Fix multi-hop reboot log analyzer initialization | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal | fails after our `/azp run` (CI 12-12) | Author pushed fixes; see [People responded](#people-responded) |
| [#27559](https://github.com/sonic-net/sonic-mgmt/pull/27559) | Stabilize VXLAN PTF packet collection | zypgithub | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#27766](https://github.com/sonic-net/sonic-mgmt/pull/27766) | [dualtor] Generalize mux.service start-limit recovery across shared fixtures | xwjiang-ms | fails after our `/azp run` (CI 12-11) | Edits the same line as merged #27413; may need a rebase |
| [#27811](https://github.com/sonic-net/sonic-mgmt/pull/27811) | [tunnel]: Add IP-in-IP and VXLAN tunnel object scale tests | zjswhhh | fails after our `/azp run` (CI 12-11) |  |
| [#27816](https://github.com/sonic-net/sonic-mgmt/pull/27816) | [dualtor]: Add IPv6 tunnel memory leak coverage | theasianpianist | fails after our `/azp run` (CI 12-11) |  |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov | fails on current code (CI 12-12) | Author asked for review; see [People responded](#people-responded) |
| [#27900](https://github.com/sonic-net/sonic-mgmt/pull/27900) | Fix dict_keys error under ansible-core 2.19+ | gshemesh2 | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#27955](https://github.com/sonic-net/sonic-mgmt/pull/27955) | [bgp] Resolve receive ports from configured topology | xwjiang-ms | fails on current code (CI 12-14) |  |
| [#28104](https://github.com/sonic-net/sonic-mgmt/pull/28104) | [snappi]SRv6 snake test initial commits | hubogee | fails after our `/azp run` (CI 12-10) |  |
| [#28236](https://github.com/sonic-net/sonic-mgmt/pull/28236) | Ensure threshold range binary search algorithm doesn't stop premature… | rgarofano-arista | fails after our `/azp run` (CI 12-11) |  |
| [#28891](https://github.com/sonic-net/sonic-mgmt/pull/28891) | [Mellanox]refractor pfc_gen to read directly from sysfs for specified interfaces | wenjwang-nv | fails after our `/azp run` (CI 12-11) | only the optional `dualtor-vpp` job fails (note c) |
| [#28954](https://github.com/sonic-net/sonic-mgmt/pull/28954) | [LogAnalyzer] Ignore VS management NIC reset false positives | mssonicbld | fails after our `/azp run` (CI 12-11) | Bot-authored (mssonicbld) |
| [#29035](https://github.com/sonic-net/sonic-mgmt/pull/29035) | Skip dualtor PTF autouse fixtures on the L3 EVPN MH topologies with ptf_emulated_lacp_hosts | shiviprakash | fails on current code (CI 12-12) | Author replied; see [People responded](#people-responded) |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran | DCO fails on current head | The author pushed after our last notice (note b). Author replied; see [People responded](#people-responded) |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia | fails on current code (CI 12-12) | Author asked for another look; see [People responded](#people-responded); only the optional `dualtor-vpp` job fails (note c) |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | amitpawar12 | DCO fails on current head | Note b |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | kenneth-arista | fails after our `/azp run` (CI 12-11) | jchanArista asked for a 2026-07 backport; see [People responded](#people-responded) |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao | fails on current code (CI 12-12) | only the optional `dualtor-vpp` job fails (note c); author replied, see [People responded](#people-responded) |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft | fails on current code (CI 12-12) | Author fixed our findings; also conflicting now. See [People responded](#people-responded) |
| [#29398](https://github.com/sonic-net/sonic-mgmt/pull/29398) | [vlan] test_vlan_ping: use one ASIC's VLAN and uplink on isolated topologies | YatishSVC | fails on current code (CI 12-12) |  |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont | fails on current code (CI 12-11) | Depends on open #29515; see [People responded](#people-responded) |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC | fails on current code (CI 12-14) | Author replied; see [People responded](#people-responded) |
| [#29590](https://github.com/sonic-net/sonic-mgmt/pull/29590) | Add bgp-evpn-mh-lacp-dtor topology for L3 EVPN multihoming (L3EvpnMH) | shiviprakash | fails on current code (CI 12-10) |  |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | YatishSVC | fails on current code (CI 12-12) | jchanArista approved; see [People responded](#people-responded) |
| [#29710](https://github.com/sonic-net/sonic-mgmt/pull/29710) | Pr 25223 updated cRPD files | suvemula537 | fails on current code (CI 12-12) | Same author as #25223 (cRPD files) |
| [#29753](https://github.com/sonic-net/sonic-mgmt/pull/29753) | [testbed] Add VS testbed with 2 isolated front-end ASICs | YatishSVC | fails on current code (CI 12-12) |  |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | jchanArista | fails on current code (CI 12-12) | YatishSVC approved; see [People responded](#people-responded) |
| [#29798](https://github.com/sonic-net/sonic-mgmt/pull/29798) | [loganalyzer] Ignore routine Ansible module invocation INFO logs matching .ERR in temporary filenames | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#29807](https://github.com/sonic-net/sonic-mgmt/pull/29807) | [gcu] Support isolated multi-ASIC topologies in VLAN, PortChannel and Loopback interface tests | YatishSVC | fails after our `/azp run` (CI 12-11) | only the optional `dualtor-vpp` job fails (note c) |
| [#29821](https://github.com/sonic-net/sonic-mgmt/pull/29821) | [loganalyzer] Ignore transient monit rsyslog zombie process error | Pterosaur | fails after our `/azp run` (CI 12-11) | only the optional `dualtor-vpp` job fails (note c) |
| [#29831](https://github.com/sonic-net/sonic-mgmt/pull/29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC | fails on current code (CI 12-12) | In [Your decisions](#your-decisions) as Approve |
| [#29846](https://github.com/sonic-net/sonic-mgmt/pull/29846) | [system] Support isolated multi-ASIC topologies in iface_namingmode, ssh, golden_config and auto_techsupport tests | YatishSVC | fails on current code (CI 12-12) |  |
| [#29853](https://github.com/sonic-net/sonic-mgmt/pull/29853) | Update alpine Docker tag to v3.25 (master) | app/renovate | fails on current code (CI 12-12) | Author is the Renovate bot: a notice to a bot does nothing; your call |

### Conflict pings (1)

| PR | Title | Author | Last CI | Note |
|----|-------|--------|---------|------|
| [#29483](https://github.com/sonic-net/sonic-mgmt/pull/29483) | [cSONiC] Support shared-prime BGP workflows | nhegde-microsoft | 2026-12-01 (pass) | Our Request changes is open |

### Escalations (9)

Conflicting for over 14 days after our ping. "Last author activity" is the author's latest commit, comment or review.

| PR | Title | Author | Last author activity | Suggestion |
|----|-------|--------|----------------------|------------|
| [#18108](https://github.com/sonic-net/sonic-mgmt/pull/18108) | Minor correction in tsa/tsb command output verification in test_ro_disk | ansrajpu-git | 2025-04-25 | Close: author silent 19 months (davidm-arista approved 06-10 pending a rebase that never came) |
| [#18620](https://github.com/sonic-net/sonic-mgmt/pull/18620) | Changes related noqa and pre-commit in tests/dhcp_relay | v-jessgeorge | 2025-06-27 | Close: stale lint churn |
| [#19067](https://github.com/sonic-net/sonic-mgmt/pull/19067) | Pre-commit errors fixed and Replaced noqa with noqa: in tests/s* except snappi | v-jessgeorge | 2025-06-23 | Close: stale lint churn |
| [#19374](https://github.com/sonic-net/sonic-mgmt/pull/19374) | Sonic-Mgmt cases for Unified TeamD | vrajeshe | 2026-03-23 | Close, inviting a rebase/reopen (CI also failing) |
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | honllum | 2025-08-05 | Close: yxieca's blocking review unanswered |
| [#20331](https://github.com/sonic-net/sonic-mgmt/pull/20331) | Fixing an issue in outer IPv6 VxLAN hash tests | mramezani95 | 2025-08-19 | Keep for now: ask prabhataravind (owner) whether the fix is still needed (202506 interest in 2025-08), else close |
| [#20841](https://github.com/sonic-net/sonic-mgmt/pull/20841) | PCBB Deadlock Snappi Test | rbpittman | 2026-06-10 | Close: silent 6 months, CI failing |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | qiluo-msft | 2025-12-29 | Close: owner said it isn't needed (2026-09-03) |
| [#21925](https://github.com/sonic-net/sonic-mgmt/pull/21925) | fix the issue with skip_yang usage Issue 21923 | aronovic | 2026-01-15 | Close: issue #21923 is already closed |

**Infrastructure holds (40):** PRs with a CI failure whose build timeline is unavailable (a build-infra problem). No author notice is planned until the pipeline recovers.

## Research on your request

- **Why approved PRs with auto-merge sit at BLOCKED.**
  - Cause: a required check has no result on heads pushed before that check became required. Both EasyCLA and Semgrep are required on master; EasyCLA most likely became required between 2026-09-08 and 2026-09-22. GitHub shows such a PR as BLOCKED with no failing check.
  - Qualified-approval coverage is not a merge gate: #29580 merged with only our approval.
  - Fix for a missing EasyCLA result: comment `/easycla`. Fix for a missing Semgrep run: update the branch from master. That push dismisses approvals, so the PR needs re-approval at the new head.
  - Open cases: #28099 is on a fresh head and waits for its Semgrep result (see [Approved, not merged yet](#approved-not-merged-yet)). #28328 has EasyCLA FAILURE because sridhartalari hasn't signed the CLA; `/easycla` can't fix that.
- **#29641 (EVPN multihoming PTF test plan) against our EVPN suites.** Full report: `~/.cache/review-tracking/975226037316/29641/evpn-suite-compare.md`.
  - No collisions with upstream #28581 (`tests/vxlan/`) or internal private-sonic-mgmt `tests/evpn/`: files, fixtures, CLI options, VLAN/VNI ranges and topologies are all distinct.
  - Internal private-sonic-mgmt master already has EVPN-MH tests (`tests/vxlan/test_vxlan_evpn_mh*.py`, not upstream). They cover most of the plan's cases (TC1/2, 5, 6, 8, 11, parts of 7, 10, 13); not TC9 (two of three uplinks lost) or TC12 (config reload).
  - MAC sync mode: the plan calls FPM "future", but FPM sync is on master (sonic-swss#4857, sonic-buildimage#29312). It is selectable and the default is still `kernel`; `L3EvpnMH` always uses FPM. Our private images refuse an ES in kernel mode, so #29067's default run can't work on them.
  - There are three copies of a MAC-sync-mode helper (#28581, #29067, internal); a shared `tests/common` helper would be better.
  - [Our comment on #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641#issuecomment-7737765476) asks for FPM coverage and which image produced the results, and offers to share #28581's helper.
- **`/tmp/from_t1.json` race (candidate issue).** `ARP_RESPONDER_DEFAULT_CONFIG` is written on the sonic-mgmt host and shared across concurrent runs; 6 test files use it. The `/tmp/arp_responder_acl.ready` marker is not affected: it lives on the PTF container, which is per testbed.

## Briefs

Same order as [Your decisions](#your-decisions).

<a id="pr-29772"></a>

### [PR #29772](https://github.com/sonic-net/sonic-mgmt/pull/29772) — [gcu] Enable Monit refresh for BGP listener tests
- **Author / affiliation / trust:** zypgithub / NVIDIA / High
- **➡ Recommendation:** **Approve.** Two-line opt-in with precedent in six other modules.
- **Type / complexity:** Test-infra improvement / Low, 2 files, +2/-0.
- **Summary:** Adds `pytest.mark.enable_monit_refresh` to `generic_config_updater/test_bgpl.py` and registers the marker in `pytest.ini` (which also silences the unknown-mark warning for the six existing users).
- **Reviews:** nhe-NV approved. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0 and t0-vpp; kvmtest green).
- **Posted (nit):** link a run that actually hit the stale-Monit failure.

[↑ back to your decisions](#your-decisions)

<a id="pr-29831"></a>

### [PR #29831](https://github.com/sonic-net/sonic-mgmt/pull/29831) — [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Both tests run on multi-ASIC in gating CI, and the per-ASIC backup fix is correct.
- **Type / complexity:** Test enablement plus fixture fix / Low, 2 files, +12/-6.
- **Summary:** Removes the `is_multi_asic` skip from `db_migrator/test_migrate_dns.py` and `dns/test_dns_resolv_conf.py`; backs up and restores per-ASIC `config_db{N}.json` around the minigraph reload.
- **Reviews:** Copilot bot only; six requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes, including `impacted-area-kvmtest-multi-asic-t1` (17 pass / 7 skip / 0 fail). CI fails at head on `kvmtest-t1-lag`.
- **Posted (non-blocking):** migrate_dns cases 01/04 use a flat golden config, not the namespaced multi-ASIC format; restore should use `range(num_asics())`; drop the Copilot trailer.
- **Note:** `test_dns_resolv_conf` is `topology("any")`, so it will reload physical multi-ASIC T2 linecards that skip it today. 202511 backport is for release managers.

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

<a id="pr-27800"></a>

### [PR #27800](https://github.com/sonic-net/sonic-mgmt/pull/27800) — Add mgmt test for inode monit change
- **Author / affiliation / trust:** FengPan-Frank / Microsoft / High
- **➡ Recommendation:** **Approve** (with nits). The synthesis verdict is Request changes for a missing release gate, but that gate is invalid under the branch-pairing rule: master tests run against master images, which carry buildimage#29276. Our Request changes is dismissed and our correction is posted.
- **Type / complexity:** New tests for a product feature (buildimage#29276, inode usage in monit) / Low, 1 file, +139/-0.
- **Summary:** Adds a 3-case config test and an alert/recovery test to `tests/monit/test_monit_status.py`, using a fixture that runs an isolated monit on a 16M loop-mounted ext4 image.
- **Reviews:** kperumalbfn approved at head; his >85% scenario ask is met by `test_monit_inode_usage_alert`. **Matches description:** Yes (body is mostly the empty template). **Conflicts / dups:** none. **Linked issues:** none (buildimage#29276 tracked only).
- **CI runs the test?** Yes (t0, t1-lag, multi-asic-t1-lag; KVM image is master). Not confirmed from Elastictest logs that the new cases ran rather than skipped.
- **Open nit:** the alert test checks a private monit with the test's own copy of the rule, so it proves monit semantics, not that SONiC's monit loaded the shipped checks.

[↑ back to your decisions](#your-decisions)

<a id="pr-27908"></a>

### [PR #27908](https://github.com/sonic-net/sonic-mgmt/pull/27908) — [loganalyzer] Do not log ignore_regex
- **Author / affiliation / trust:** vitor-arista / Arista / High
- **➡ Recommendation:** **Approve.** One-line removal of a debug log with no behavior change and no in-repo consumer.
- **Type / complexity:** Bug fix (logging nuisance) / Low, 1 file, +0/-1.
- **Summary:** Removes the `logging.debug('ignore_regex=...')` line from `LogAnalyzer.analyze()`; the dumped pattern union confuses the author's log tools. Matching is unchanged.
- **Reviews:** none besides ours. **Matches description:** Yes; the body says the dump happens on error, but the removed line ran on every `analyze()`. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes. `analyze()` runs under the autouse loganalyzer fixture in every KVM job.
- **Posted (nit, optional):** the description's trigger is narrower than the code.

[↑ back to your decisions](#your-decisions)

<a id="pr-28043"></a>

### [PR #28043](https://github.com/sonic-net/sonic-mgmt/pull/28043) — Add Mellanox-SN6810 memory utilization configuration
- **Author / affiliation / trust:** xixuej / NVIDIA / High
- **➡ Recommendation:** **Approve.** One real HwSKU, same form and values as SN5640/SN6600, two vendor approvals at head.
- **Type / complexity:** Bug fix (false-positive threshold on a new platform) / Low, 1 JSON file, +21/-0.
- **Summary:** Maps `ACS-SN6810_LD` to `Mellanox-SN6810` and raises the `frr_bgp` high threshold to 420 MB (steady state is 288 MB, which tripped the 256 MB default in #28035).
- **Reviews:** nhe-NV and lipxu approved at head. **Matches description:** Partial: a stray bullet describes SN4280, which the diff doesn't touch. **Conflicts / dups:** none. **Linked issues:** `Fixes #28035`; check it closed after merge.
- **CI runs the test?** Partial. KVM parses the JSON; no KVM testbed has this HwSKU. Vendor-own-hardware exception applies.
- **Posted (nit):** drop the stale SN4280 bullet.

[↑ back to your decisions](#your-decisions)

<a id="pr-28328"></a>

### [PR #28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) — Add tests to verify BGP Withdrawal of static route when associated interface is down
- **Author / affiliation / trust:** sridhartalari / Cisco / Low
- **➡ Recommendation:** **Approve** (at the reviewed head `4491221`). Decisive new coverage that KVM t0 CI runs.
- **Type / complexity:** New tests / Low-Med, 1 file, +144/-0.
- **Summary:** Two ipv4/ipv6 t0 tests in `route/test_static_route.py`: install a static route via a T1 PortChannel peer, shut the PortChannel, assert RIB removal and BGP withdrawal, then restore and assert re-advertisement.
- **Reviews:** none besides ours. **Matches description:** Yes for the body; the commit message described a "fix" to tests that don't exist on master. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (kvmtest-t0 and variants green at the reviewed head); the author reports 4/4 on a cisco-8000 T0 sim.
- **Posted:** Minor, reword the commit message; Nit, wait for the T1 BGP session after `no_shutdown` in the failure path.
- **Before deciding:** the head is `1057e01`, newer than our review; the author says it fixes both items. It needs a re-review. EasyCLA fails because the author hasn't signed the CLA; our comment asks them to sign, with no reply.

[↑ back to your decisions](#your-decisions)

<a id="pr-28822"></a>

### [PR #28822](https://github.com/sonic-net/sonic-mgmt/pull/28822) — [copp] Use a fresh Monit memory sample after CONFIG_DB restore
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Approve.** The fix matches the root cause, every caller of the removed API is migrated, and the timeout path skips the Monit comparison rather than masking.
- **Type / complexity:** Test-framework fix (harness false alarm) / Medium, 5 files, +73/-80; opt-in only.
- **Summary:** Marks four CoPP tests `enable_monit_refresh` and reworks the refresh: record the switch clock, `monit validate`, poll up to 180 s for a System sample stamped after the refresh, and on timeout return `""` (Monit comparison skipped). GCU and syslog callers move to `request_monit_refresh()`.
- **Reviews:** Copilot only (all threads addressed); StormLiangMS posted AI findings after our review (a 180 s poll when the refresh time is unset; pin the C locale for `date`; longer syslog teardowns). No author reply; no approvals. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (ADO only).
- **CI runs the test?** Partial. The tests run green in KVM, but the stale-sample bug can't reproduce there. Hardware run at this head: 720DT M0, 64/64 cases, 0 alarms, 0 timeouts, plus a forced-stale A/B (old 3/10 failures, head 0/20).
- **Merge-time:** drop the Copilot trailers from the squash message.

[↑ back to your decisions](#your-decisions)

<a id="pr-28872"></a>

### [PR #28872](https://github.com/sonic-net/sonic-mgmt/pull/28872) — [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnmi_countersdb.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Config-only skip removal; the required multi-ASIC t1 gate ran the test green.
- **Type / complexity:** Test re-enable / Low, 1 file, -5.
- **Summary:** Drops the `vs` + `t1-8-lag` skip for `gnmi/test_gnmi_countersdb.py` from `tests_mark_conditions_vs_t1_multiasic.yaml`.
- **Reviews:** wrideout-arista approved at head. **Matches description:** Yes; the body cites the wrong `pr_test_scripts.yaml` list, but selection is by topology marker so the claim holds. **Conflicts / dups:** none (#28882 is the t2 sibling). **Linked issues:** none.
- **CI runs the test?** Yes. `impacted_area_multi_asic_t1_elastictest` (4 ASICs) ran it: 20 pass / 7 skip / 0 fail.
- **Posted:** Minor, Copilot `Co-authored-by` trailer; Nit, wrong list named in the body.

[↑ back to your decisions](#your-decisions)

<a id="pr-28883"></a>

### [PR #28883](https://github.com/sonic-net/sonic-mgmt/pull/28883) — [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnoi_system_reboot.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Five-line KVM-only skip removal, validated by the source and a green multi-ASIC t1 run.
- **Type / complexity:** Test-coverage restore / Low, 1 file, -5.
- **Summary:** Removes the `vs` + `t1-8-lag` skip for `gnmi/test_gnoi_system_reboot.py`. Only the cold-reboot case runs; the author's four-ASIC run passed it.
- **Reviews:** kkosciuszkiewicz-arista approved at head. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (ADO only).
- **CI runs the test?** Yes (`impacted_area_multi_asic_t1_elastictest` green at head).
- **Merge-time:** Copilot `Co-authored-by` trailer and a handle-only Signed-off-by; fix in the squash message.

[↑ back to your decisions](#your-decisions)

<a id="pr-28886"></a>

### [PR #28886](https://github.com/sonic-net/sonic-mgmt/pull/28886) — [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_file.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Removes a vs-only t2 skip, backed by 3 repeat runs and a green kvmtest-t2 run.
- **Type / complexity:** Test enablement / Low, 1 file, -5.
- **Summary:** Drops the `vs` + `t2` flakiness skip for `gnmi/test_gnoi_file.py` added in #20124.
- **Reviews:** none besides ours; the conditional-mark owners haven't responded. **Matches description:** Yes. **Conflicts / dups:** trivial text conflict with sibling #28866. **Linked issues:** none (ADO only).
- **CI runs the test?** Yes (kvmtest-t2 green on the merge ref).
- **Posted (nits):** the author's repeat runs predate sonic-gnmi #851; #28866 conflict heads-up; Copilot trailer; two cases can't fail (pre-existing).
- **Your call:** it carries the `chassis` label, but our review reads it as not chassis (a vs t2 KVM conditional mark only). Whether Rule 11 applies is yours to decide.

[↑ back to your decisions](#your-decisions)

<a id="pr-28953"></a>

### [PR #28953](https://github.com/sonic-net/sonic-mgmt/pull/28953) — [vxlan]: Wait for the PortChannel to rejoin ECMP in test_underlay_portchannel_shutdown
- **Author / affiliation / trust:** wsycqyz / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Waits on the real readiness signal; CI runs the changed code.
- **Type / complexity:** Bug fix (test race) / Low, 2 files, +34/-5.
- **Summary:** After restarting the PortChannel members, polls `get_egress_interfaces()` for up to 300 s until the PC is back in every endpoint's ECMP set, and hardens the `show ip route` next-hop parser.
- **Reviews:** Bojun-Feng approved at head. **Matches description:** Yes; the body overstates the parser's role (master FRR prints inactive next hops without `*`). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t1-lag-vpp green at head).
- **Posted (nits):** fix the FRR example in the code comment; Copilot trailer.

[↑ back to your decisions](#your-decisions)

<a id="pr-28957"></a>

### [PR #28957](https://github.com/sonic-net/sonic-mgmt/pull/28957) — Stabilize VPP inner hashing ECMP balancing with more samples
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** More samples at the same threshold, so detection power goes up.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +4/-1.
- **Summary:** VPP non-thorough inner hashing goes from 20 to 40 samples; the 0.7 threshold, other ASICs and thorough mode are unchanged.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0-vpp gate green; the author's log shows 40 samples running).
- **Posted (optional):** `test_inner_hashing_lag.py` has the same 20/0.7 exposure.

[↑ back to your decisions](#your-decisions)

<a id="pr-29051"></a>

### [PR #29051](https://github.com/sonic-net/sonic-mgmt/pull/29051) — [golden_config]: Skip dual-ToR MUX_CABLE fields unsupported by DUT YANG
- **Author / affiliation / trust:** yyynini / Microsoft / Expert
- **➡ Recommendation:** **Approve.** No-op on master images; adds tolerance for older images whose YANG lacks the leaves.
- **Type / complexity:** Bug fix (deploy-mg) / Low, +24/-7 library plus a 156-line unit test.
- **Summary:** `generate_dualtor_golden_config_db()` writes `prober_type` / `neighbor_mode` only if `sonic-mux-cable.yang` on the DUT has the leaf, else warns and skips it.
- **Reviews:** lolyu and zjswhhh approved at head; lolyu's three non-blocking items (unit test not collected by CI, warning-only skip, YANG read per field) have no author reply. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. dualtor-aa-vpp and dualtor-vpp deploy-mg runs pass the leaf-present path; the unit test runs in no CI job.
- **Posted (nits):** nudge to answer lolyu; have the unit test name the fix it guards. Merge-time: strip Copilot trailers.

[↑ back to your decisions](#your-decisions)

<a id="pr-29061"></a>

### [PR #29061](https://github.com/sonic-net/sonic-mgmt/pull/29061) — Fix bgmon for masic platforms
- **Author / affiliation / trust:** rawal01 / Nokia / High
- **➡ Recommendation:** **Approve.** Per-ASIC bgpmon calls match the per-namespace BGP_MONITORS model; single-ASIC behavior is unchanged.
- **Type / complexity:** Bug fix (test only) / Low, 1 file, +12/-16.
- **Summary:** Scopes test_bgpmon's vtysh setup/teardown and the `BGP_MONITORS` delete to the selected frontend ASIC instead of all ASICs. On multi-ASIC the old v6 path is a hard vtysh error.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** Medium: open #29832 edits the same v6 hunk; #29061 is older and broader, so it should land first. **Linked issues:** none.
- **CI runs the test?** Partial: single-ASIC KVM only. The author's hardware v6 pass covers both changed call forms.
- **Posted:** Minor, cross-link #29832; Nit, say the old v6 path hard-fails and name the testbed.

[↑ back to your decisions](#your-decisions)

<a id="pr-29174"></a>

### [PR #29174](https://github.com/sonic-net/sonic-mgmt/pull/29174) — [gnmi] Reset start limit before CONFIG_DB VRF restoration
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** Minimal fix that follows the repo's reset-failed-before-restart pattern.
- **Type / complexity:** Bug fix (fixture lifecycle) / Low, 1 file, +2/-0.
- **Summary:** Adds `systemctl reset-failed gnmi` before the finalizer's restart; three restarts plus an earlier start hit gnmi's start limit (burst 3 in 1200 s).
- **Reviews:** bpar9 approved. **Matches description:** Yes. **Conflicts / dups:** none (#28858 touches the same file, other lines). **Linked issues:** none (ADO only).
- **CI runs the test?** Yes (t0, t1-lag, t0-vpp green). CI doesn't seed the extra start; the author's before/after VPP run covers the fix.
- **Posted:** no findings.

[↑ back to your decisions](#your-decisions)

<a id="pr-29180"></a>

### [PR #29180](https://github.com/sonic-net/sonic-mgmt/pull/29180) — [H6-128][snmp] Extend yes watchdog on high vCPU platforms and fix teardown
- **Author / affiliation / trust:** sanjair-git / Nokia / Expert
- **➡ Recommendation:** **Approve.** Correct diagnosis, hardware evidence, CI green; one Minor worth posting but not blocking.
- **Type / complexity:** Bug fix (test side) / Low, 1 file, +24/-7.
- **Summary:** Sizes the `yes` watchdog for >16 vCPUs (464 s at 32), cancels it first in teardown, and makes `killall yes` error-tolerant.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. KVM runs only the default branch; the author's H6-128 before/after run covers the >16 vCPU branch.
- **Posted:** Minor, the tolerant teardown lets an early watchdog produce a silent pass on ≤16 vCPU DUTs (add a "load still present" check); Nit, `max(default, formula)` would cover 9-16 vCPUs.

[↑ back to your decisions](#your-decisions)

<a id="pr-29245"></a>

### [PR #29245](https://github.com/sonic-net/sonic-mgmt/pull/29245) — [bgp] Handle coalesced UPDATE messages in update timer tests
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** Matches FRR's writev batching; never accepts what the old code rejected.
- **Type / complexity:** Bug fix (packet parsing) / Low, 1 file, +20/-12.
- **Summary:** Filters on `bgp.BGPUpdate in p` and walks every UPDATE layer in a segment, so a KEEPALIVE+UPDATE or announce+withdraw segment counts correctly.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0, t1-lag, multi-asic-t1, t2, VPP green). CI doesn't reliably coalesce; the author's offline replay covers that path.
- **Follow-up (not posted):** sibling filters in dualtor and suppress-fib tests make the same first-message assumption.

[↑ back to your decisions](#your-decisions)

<a id="pr-29285"></a>

### [PR #29285](https://github.com/sonic-net/sonic-mgmt/pull/29285) — [zmq] Bound gNMI client execution and report failures
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** `--timeout` only bounds Subscribe; this bounds the Set call and asserts its rc.
- **Type / complexity:** Bug fix (test robustness) / Trivial, 1 file, +4/-1.
- **Summary:** Wraps the PTF-side `py_gnmicli.py` Set in `timeout --kill-after=5s 60s` and asserts `rc == 0`.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0 and t1-lag green); the author's negative runs show rc 124 on a stall and rc 1 on refusal.
- **Posted (nits):** the same unbounded call exists in sibling gNMI helpers; the "GRPC error" check is now unreachable.

[↑ back to your decisions](#your-decisions)

<a id="pr-29323"></a>

### [PR #29323](https://github.com/sonic-net/sonic-mgmt/pull/29323) — [show_techsupport] Fix test_techsupport_commands on SimX platforms
- **Author / affiliation / trust:** AntonHryshchuk / NVIDIA / Expert
- **➡ Recommendation:** **Approve.** On SimX the test expects only `show platform summary`, matching sonic-utilities#2042.
- **Type / complexity:** Bug fix (test side) / Low, 2 files, +7/-0.
- **Summary:** Swaps in a SimX command list when the platform matches the same `.*(mlnx|nvidia).*simx.*` regex `generate_dump` uses.
- **Reviews:** congh-nvidia (same company) approved; StormLiangMS was asked and hasn't responded. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none; the bare `#2042` link resolves to the wrong repo.
- **CI runs the test?** Partial. KVM covers the unchanged non-SimX path; vendor-own-hardware exception covers SimX (author reports SN6600 SimX passes).
- **Posted (nits):** add a comment pointing at the product's SimX guard; fix the `#2042` link.

[↑ back to your decisions](#your-decisions)

<a id="pr-29330"></a>

### [PR #29330](https://github.com/sonic-net/sonic-mgmt/pull/29330) — bgp: scope converged EOS cleanup in IPv6 NLRI test
- **Author / affiliation / trust:** bingwang-ms / Microsoft / Expert
- **➡ Recommendation:** **Approve** (one Minor posted as a Comment). The teardown restructure is correct and the author has a physical pass including teardown.
- **Type / complexity:** Bug fix (test teardown) / Low-Med, 1 file, +86/-20.
- **Summary:** On converged cEOS peers, saves and re-pushes only the VRF BGP block, uses per-run peer-group and route-map names, deletes them in nested try/finally, and always runs DUT `config_reload`.
- **Reviews:** no approvals. Two Copilot threads on the peer-group delete scope have no author reply. wenjwang-nv asked for the 202605 backport box. **Matches description:** Partial: the "global scope" delete is re-scoped into the VRF by `EosHost.eos_config`. **Conflicts / dups:** none (#27070 touches other lines). **Linked issues:** none.
- **CI runs the test?** No (t2/lrh/urh; skipped on VS T2). Hardware evidence: TH6 LT2 pass in 2101 s, teardown included, on a module byte-identical to head.
- **Posted:** Minor, the peer-group delete at `:244` doesn't reach global scope on converged peers.

[↑ back to your decisions](#your-decisions)

<a id="pr-29490"></a>

### [PR #29490](https://github.com/sonic-net/sonic-mgmt/pull/29490) — [route] Guard static-route churn recording against log rotation
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** Reuses `DisableLogrotateCronContext` around the recording window; product mechanism checks out.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +23/-21 (mostly indentation).
- **Summary:** When logrotate rotates `swss.rec` between the byte-offset baseline and the read, the delta is empty and the test fails. The fix disables the logrotate cron for that window only.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** conflicts with master. **Linked issues:** none.
- **CI runs the test?** Yes (t0, t0-vpp, t1-lag-vpp green at head).
- **Posted:** no findings.

[↑ back to your decisions](#your-decisions)

<a id="pr-29518"></a>

### [PR #29518](https://github.com/sonic-net/sonic-mgmt/pull/29518) — Wait for mux recovery before Y-cable fault injection
- **Author / affiliation / trust:** mssonicbld / Microsoft (AI) / Expert
- **➡ Recommendation:** **Approve.** Gates on the same health predicate the teardown already enforces.
- **Type / complexity:** Bug fix (test ordering) / Low, 1 file, +6/-0.
- **Summary:** Before swapping in the faulty Y-cable driver, waits for every active-standby mux port on both ToRs to be healthy and consistent, using `_wait_for_mux_ports_healthy`.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (dualtor and dualtor-vpp green at head).
- **Follow-up (not posted):** the producer of the leaked state, `test_dualtor_linkmgrd_restart_mux_port_status.py` teardown, restarts the ICMP responder without waiting for health.

[↑ back to your decisions](#your-decisions)

<a id="pr-29530"></a>

### [PR #29530](https://github.com/sonic-net/sonic-mgmt/pull/29530) — gnmi: subscribe before triggering interface events
- **Author / affiliation / trust:** nhegde-microsoft / Microsoft / High
- **➡ Recommendation:** **Approve.** Subscribe-first ordering, checked against `events.cpp` in swss-common.
- **Type / complexity:** Bug fix (test ordering) / Low, 1 file, +1/-0.
- **Summary:** The if-state event test triggered shutdown/startup before subscribing and relied on eventd's cache, which only starts after a prior subscriber's deinit. It now subscribes first.
- **Reviews:** aaronber0614 approved at head. **Matches description:** Yes; the "Test result" section is stale. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0, t1-lag, multi-asic-t1 green); the author's cSONiC T1-LAG plan passed.
- **Posted (nits):** update the stale test-result text; the sign-off has no full name.

[↑ back to your decisions](#your-decisions)

<a id="pr-28600"></a>

### [PR #28600](https://github.com/sonic-net/sonic-mgmt/pull/28600) — [copp]: Read UDLD fanout platform only on SONiC fanouts
- **Author / affiliation / trust:** gshemesh2 / NVIDIA / Medium
- **➡ Recommendation:** **Approve.** Correct two-line reorder; behavior-preserving on SONiC fanouts.
- **Type / complexity:** Bug fix (test crash) / Low, 1 file, +3/-1.
- **Summary:** `test_policer[UDLD]` read `fanouthost.facts["platform"]` before checking the fanout OS, which raises on Onyx, EOS and other non-SONiC fanouts. The read moves after the `get_fanout_os() == 'sonic'` check.
- **Reviews:** vivekverma-arista and RapaportOded approved; bingwang-ms's approval was dismissed by the author's merge-commit push. **Matches description:** Partial: the body calls it a day-one issue (it's a regression from #27906) and says "skips" (they're xfails since #29443). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No; KVM has no fanouts. The SONiC path is unchanged by reading, and the non-SONiC path goes from a certain crash back to pre-#27906 behavior.
- **Posted (nit, optional):** fix the description.

[↑ back to your decisions](#your-decisions)

<a id="pr-25514"></a>

### [PR #25514](https://github.com/sonic-net/sonic-mgmt/pull/25514) — [tacacs]: Fix ssh_run_command hang on large Paramiko SSH output
- **Author / affiliation / trust:** Verma-Anukul / Cisco / Medium
- **➡ Recommendation:** **Approve.** Every round-1 finding is fixed and covered by an offline regression that fails if the bug returns; KVM CI is green.
- **Type / complexity:** Bug fix (test harness) / Low-Med, 2 files, +229/-14 (mostly the unit suite).
- **Summary:** `ssh_run_command` drains stdout/stderr non-blockingly in a 120 s deadline loop instead of blocking in `recv_exit_status()` with a full receive window; it fails with `pytest.fail` on timeout, returns `StringIO` streams, and `ssh_connect_remote_retry` raises `AuthenticationException` instead of returning None.
- **Reviews:** our round-1 Request changes still counts on GitHub; a Comment review doesn't clear it. yxieca dismissed his own Request changes after checking the head and hasn't approved. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** `Fixes #25512`; check it closed after merge.
- **CI runs the test?** Yes for the code path (KVM t0, t1-lag, t2, multi-asic-t1). The author's hardware repro (2300 extra rotated syslogs, 13/13) covers the large-output case.
- **Posted:** no findings.
- **Before merging:** approving replaces our Request changes. yxieca's approval is still outstanding (Rule 8 participant).

[↑ back to your decisions](#your-decisions)

<a id="pr-29269"></a>

### [PR #29269](https://github.com/sonic-net/sonic-mgmt/pull/29269) — [qos] Preserve Mellanox schedulers during probe initialization
- **Author / affiliation / trust:** zypgithub / NVIDIA / High
- **➡ Recommendation:** **Approve.** Root cause verified in the framework and buildimage qos templates; the unit test fails if the bug returns.
- **Type / complexity:** Bug fix (test framework) / Low, 2 files, +72/-6 (a 9-line guard plus a unit test).
- **Summary:** On Mellanox, `ProbingBase.runTest` skips the initial `sai_thrift_port_tx_enable`, so the first Hold saves the DUT's real QUEUE schedulers instead of `scheduler.0` / `scheduler.1` defaults that per-SKU-scheduler SKUs don't have.
- **Reviews:** lipxu approved at head (his consecutive-probe ask is met); nhe-NV's and wrideout-arista's approvals were dismissed by the push. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** #29087 related, stays open.
- **CI runs the test?** Partial. The probe UT stage passes; real scheduler behavior is hardware-only. Vendor-own-hardware exception applies.
- **Posted (Minor, non-blocking):** a `block_data_plane` scheduler left by a killed earlier run is now saved as "original"; ask how that case recovers.

[↑ back to your decisions](#your-decisions)

<a id="pr-29859"></a>

### [PR #29859](https://github.com/sonic-net/sonic-mgmt/pull/29859) — [qos] Convert the SPC4+ LossyQueue margin from cells to packets
- **Author / affiliation / trust:** zypgithub / NVIDIA / High
- **➡ Recommendation:** **Approve.** Matches the consumer's cells-per-packet formula, scoped to SPC4+ in NVIDIA's own generator.
- **Type / complexity:** Bug fix (units) / Low, 1 file, +6/-1.
- **Summary:** The SPC4+ LossyQueue `pkts_num_margin` is 2% of a cell count but used as a packet count; the PR converts it to packets, rounded up.
- **Reviews:** none besides ours; five requested reviewers pending. **Matches description:** Yes, but the body doesn't say the margin shrinks 5-7x. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No (Mellanox DUT only). Vendor-own-hardware exception applies.
- **Posted (Minor, non-blocking):** the margin drops to about 1/7 (SPC4/5) or 1/5 (SPC6) on a test tuned for stability in #19830; ask for repeat-run evidence and a line in the body.

[↑ back to your decisions](#your-decisions)

<a id="pr-29865"></a>

### [PR #29865](https://github.com/sonic-net/sonic-mgmt/pull/29865) — [dualtor] Run ICMP responder in test_bgp_block_loopback1
- **Author / affiliation / trust:** lolyu / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Follows the toggle fixture's documented contract and the pattern 23 other dualtor modules use.
- **Type / complexity:** Bug fix (fixture hygiene) / Low, 1 file, +1/-0.
- **Summary:** The module restarts linkmgrd via `toggle_all_simulator_ports_to_upper_tor` but never runs the ICMP responder, so linkmgrd's TX backoff reaches 51 s and poisons the next module. The PR imports the autouse `run_icmp_responder`.
- **Reviews:** Copilot only; no human reviewer. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (dualtor-vpp, dualtor-aa-vpp, dualtor green at head).
- **Posted (Minor, follow-up):** `test_standalone_tunnel_route.py` has the same gap. Merge-time: strip the Copilot trailer.

[↑ back to your decisions](#your-decisions)

<a id="pr-29867"></a>

### [PR #29867](https://github.com/sonic-net/sonic-mgmt/pull/29867) — [link_local] Wait for downlink router interfaces to be removed before VLAN config
- **Author / affiliation / trust:** lolyu / Microsoft / Expert
- **➡ Recommendation:** **Approve** (with a non-blocking ask). Polls the real readiness signal, is multi-ASIC aware, and can't newly fail.
- **Type / complexity:** Bug fix (test setup flake) / Low, 1 file, +25/-0.
- **Summary:** After removing downlink IPs, a re-learned neighbor can keep the RIF referenced so the port can't join the VLAN. The test polls `COUNTERS_RIF_NAME_MAP` per port and flushes neighbors until the RIF is gone (120 s).
- **Reviews:** ashutosh-agrawal approved (his two suggestions are non-blocking, no author reply). **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t1-lag-vpp, t0-vpp green). The flush branch only runs when the race hits; the author has a deterministic KVM repro.
- **Posted (Minor):** the flush masks two old product races; cite sonic-buildimage#25699 / #30009 in the comment and file a sonic-swss issue for the NeighOrch case.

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

<a id="pr-28955"></a>

### [PR #28955](https://github.com/sonic-net/sonic-mgmt/pull/28955) — [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps
- **Author / affiliation / trust:** wsycqyz / Microsoft / Expert
- **➡ Recommendation:** **Get another opinion.** A non-Cisco rewrite of Cisco's fanout service that relies on Leaba SDK behaviour only Cisco can check, and Cisco's open #25307 edits both files; one real grace-timer gap to fix too.
- **Type / complexity:** Bug fix + testbed (ansible) / Med-High, 3 files, +283/-105.
- **Summary:** Rewrites the Cisco fanout trap-clear script (clear, read back, settle, wait for CoPP LACP trap, deadline), switches the unit to `Type=simple` + `RemainAfterExit` for buildimage#28910, and gates the playbook on the unit result.
- **Reviews:** Copilot only (addressed); no human or Cisco review. **Matches description:** Yes. **Conflicts / dups:** High with Cisco's #25307 (same two files). **Linked issues:** none.
- **CI runs the test?** No (Cisco fanout only); author's hardware evidence across 5 images x 2 HwSKUs judged acceptable.
- **Posted (blocking, round 1 on `5b4b816`):** reset `copp_since` on swss restart (`py:254`); agree order with #25307; Cisco fanout owner ack; fix yml:128-137 comment; nits: fail fast on `dead`, stale comments, cross-repo link, Copilot trailers.
- **Before merging:** no human approval; record `--topology-validated` if you accept the evidence; drop Copilot trailers at squash.
- **Note:** verdict is Get another opinion, but the posted event is REQUEST_CHANGES.

[↑ back to your decisions](#your-decisions)

<a id="pr-29002"></a>

### [PR #29002](https://github.com/sonic-net/sonic-mgmt/pull/29002) — Skip ARP L3 RX_DRP checks on broadcom-dnx; select frontend DUT per hwsku
- **Author / affiliation / trust:** rawal01 / Nokia / High
- **➡ Recommendation:** **Needs human decision.** Our blocking Request-changes review (round 1, `06b7f36`) is posted. Whether to accept the skip is your call.
- **Type / complexity:** Bug fix (DUT selection) plus a test skip / Low, 1 file, +13/-2, but the skip covers 28 DNX platforms.
- **Summary:** Keeps the supervisor out of T2 runs (good), and unconditionally skips the two ARP RX_DRP cases on `broadcom-dnx`, citing "broadcast increments RX_DRP".
- **Why it's a decision:** the skip hides the exact defect the test exists to catch (#17139: ARP trapped while a copy is dropped). It's tracked only in private Broadcom CSPs (CS00012492651 for J2C+, CS00012458869 for Nexthop Q3D). The evidence is one J2C+ run, and the reason doesn't fit the unicast ARP-reply case.
- **Reviews:** abdosi approved but asked for a Broadcom CSP; the author filed it 12-08 and abdosi hasn't re-engaged. saravanan-nexthop posted the Q3D CSP explanation (no review state).
- **CI runs the test?** Partial/No. The DNX skip can't trigger in CI.
- **We asked for:** drop the skip, or at most a J2C+-only xfail in `tests_mark_conditions.yaml` tied to a public issue; pre-skip RX_DRP deltas re-run after #28941; use `is_broadcom_dnx_device()`.
- **Default if you agree:** fix rather than skip; keep the DUT-selection change.

[↑ back to your decisions](#your-decisions)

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

[↑ back to your decisions](#your-decisions)
