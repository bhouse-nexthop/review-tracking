# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief where one exists; rows without a brief link to the PR, and the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post it until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Your decisions](#your-decisions) 37 (Approve 30 · Get another opinion 3 · Reject 2 · Needs human decision 2) · [Approved, not merged yet](#approved-not-merged-yet) 12 · [People responded](#people-responded) 14 · [Held mechanical posts](#held-mechanical-posts) 98 (58 CI-fail · 1 conflict ping · 9 escalations · 30 `/azp run`s; plus 40 infra holds) · [Research](#research-on-your-request) 2

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review. Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#29772](#pr-29772) | [gcu] Enable Monit refresh for BGP listener tests | zypgithub / NVIDIA / High | Yes | **Approve**: 2-line opt-in marker with precedent | nhe-NV approved; GitHub shows Approved and mergeable |
| [#29831](#pr-29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC / Microsoft / High | Yes (incl. multi-ASIC) | **Approve**: skip removal plus per-ASIC backup fix | **CI fails at head** (`kvmtest-t1-lag`); on the held [CI-fail list](#ci-fail-notices-58). No other reviews |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | Our comment asks for FPM coverage and which image produced the results; no reply. Companion #29067 fails DCO. No other reviews |
| [#27800](https://github.com/sonic-net/sonic-mgmt/pull/27800) | Add mgmt test for inode monit change | FengPan-Frank / Microsoft / High | Yes | **Approve** (with nits): its only blocker (release gate for older images) is invalid under the branch-pairing rule; remaining notes optional | Our Request changes is dismissed and our correction is posted; no reply. kperumalbfn approved but has an open thread asking for an inode-usage >85% scenario. GitHub shows Approved |
| [#27908](https://github.com/sonic-net/sonic-mgmt/pull/27908) | [loganalyzer] Do not log ignore_regex | vitor-arista / Arista / High | Yes | **Approve**: one-line removal of a debug log in `LogAnalyzer.analyze()`; no behavior change | No reply; no other reviews |
| [#28043](https://github.com/sonic-net/sonic-mgmt/pull/28043) | Add Mellanox-SN6810 memory utilization configuration | xixuej / NVIDIA / High | Partial (JSON parsed; vendor HW) | **Approve**: one-HwSKU threshold following the sibling pattern; stale SN4280 bullet is a nit | nhe-NV and lipxu approved; GitHub shows Approved |
| [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | **Approve**: decisive static-route BGP-withdraw tests that KVM t0 CI runs | **Head moved since our review; needs re-review.** The author says `1057e01` fixes both our items (commit message; wait for the BGP session after `no_shutdown`). **EasyCLA fails** |
| [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822) | [copp] Use a fresh Monit memory sample after CONFIG_DB restore | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | **Approve**: fresh Monit sample matches the root cause; every caller migrated; HW A/B at head | StormLiangMS posted AI findings after our review: P2, a 180 s poll when the refresh time is unset; P3, pin the C locale for `date`; a question on longer syslog teardowns. No author reply; no approvals |
| [#28872](https://github.com/sonic-net/sonic-mgmt/pull/28872) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: the multi-ASIC gate ran the re-enabled test green | wrideout-arista approved; GitHub shows Approved |
| [#28883](https://github.com/sonic-net/sonic-mgmt/pull/28883) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnoi_system_reboot.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: KVM-only skip removal; the cold-reboot case runs | kkosciuszkiewicz-arista approved; review still required |
| [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_file.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: vs-only t2 skip removal; 3 repeat runs plus a green kvmtest-t2 run | Has the `chassis` label, but our review reads it as not chassis (vs t2 KVM conditional mark only). Whether Rule 11 applies is your call. No other reviews |
| [#28953](https://github.com/sonic-net/sonic-mgmt/pull/28953) | [vxlan]: Wait for the PortChannel to rejoin ECMP in test_underlay_portchannel_shutdown | wsycqyz / Microsoft / Expert | Yes (t1-lag-vpp) | **Approve**: polls for ECMP rejoin and hardens the next-hop parser; nits only | Bojun-Feng approved; review still required |
| [#28957](https://github.com/sonic-net/sonic-mgmt/pull/28957) | Stabilize VPP inner hashing ECMP balancing with more samples | mssonicbld / Microsoft (AI) / Expert | Yes (t0-vpp) | **Approve**: 20 to 40 samples at the same threshold; detection power goes up | No other reviews |
| [#29051](https://github.com/sonic-net/sonic-mgmt/pull/29051) | [golden_config]: Skip dual-ToR MUX_CABLE fields unsupported by DUT YANG | yyynini / Microsoft / Expert | Partial (unit test not collected) | **Approve**: writes MUX_CABLE fields only when the DUT YANG has the leaf; lolyu's items are non-blocking | lolyu and zjswhhh approved; GitHub shows Approved |
| [#29061](https://github.com/sonic-net/sonic-mgmt/pull/29061) | Fix bgmon for masic platforms | rawal01 / Nokia / High | Partial (single-ASIC only; + HW) | **Approve**: per-ASIC bgpmon calls match the per-namespace model; coordinate with #29832 (open) | No other reviews |
| [#29174](https://github.com/sonic-net/sonic-mgmt/pull/29174) | [gnmi] Reset start limit before CONFIG_DB VRF restoration | mssonicbld / Microsoft (AI) / Expert | Yes (+ KVM repro) | **Approve**: `systemctl reset-failed gnmi` before the restart; matches the repo pattern | bpar9 and yijingyan2 approved; GitHub shows Approved |
| [#29180](https://github.com/sonic-net/sonic-mgmt/pull/29180) | [H6-128][snmp] Extend yes watchdog on high vCPU platforms and fix teardown | sanjair-git / Nokia / Expert | Partial (+ HW) | **Approve**: sizes the `yes` watchdog for >16 vCPUs and fixes teardown; one non-blocking Minor | No other reviews |
| [#29245](https://github.com/sonic-net/sonic-mgmt/pull/29245) | [bgp] Handle coalesced UPDATE messages in update timer tests | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: matches every BGPUpdate in coalesced segments; never accepts what the old code rejected | No other reviews |
| [#29285](https://github.com/sonic-net/sonic-mgmt/pull/29285) | [zmq] Bound gNMI client execution and report failures | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: bounds the gNMI client run and asserts its rc | No other reviews |
| [#29323](https://github.com/sonic-net/sonic-mgmt/pull/29323) | [show_techsupport] Fix test_techsupport_commands on SimX platforms | AntonHryshchuk / NVIDIA / Expert | Partial (vendor HW) | **Approve**: on SimX expects only `show platform summary`, matching sonic-utilities#2042 | congh-nvidia (same company) approved; review still required |
| [#29330](https://github.com/sonic-net/sonic-mgmt/pull/29330) | bgp: scope converged EOS cleanup in IPv6 NLRI test | bingwang-ms / Microsoft / Expert | No (+ HW pass) | **Approve**: VRF-scoped converged-EOS cleanup; physical LT2 pass including teardown | wenjwang-nv asked for a 202605 backport. 3 Copilot threads unresolved. No approvals |
| [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490) | [route] Guard static-route churn recording against log rotation | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: wraps the recording window in `DisableLogrotateCronContext` | **Conflicts with master.** No other reviews |
| [#29518](https://github.com/sonic-net/sonic-mgmt/pull/29518) | Wait for mux recovery before Y-cable fault injection | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor, dualtor-vpp) | **Approve**: waits for mux health using the teardown's own predicate; no findings | No other reviews |
| [#29530](https://github.com/sonic-net/sonic-mgmt/pull/29530) | gnmi: subscribe before triggering interface events | nhegde-microsoft / Microsoft / High | Yes | **Approve**: subscribe before triggering events; checked against product source | aaronber0614 approved; GitHub shows Approved |
| [#29669](https://github.com/sonic-net/sonic-mgmt/pull/29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao / Cisco / High | Yes (t0-vpp) | **Approve**: six pipeline-list lines mirroring t1-lag-vpp; gating t0-vpp run green | **Head moved since our review; needs re-review.** The author merged master to clear the conflict and asked us to check. The push dismissed every approval, ours included. CI is running on the new head |
| [#28867](https://github.com/sonic-net/sonic-mgmt/pull/28867) | [chassis] [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py | YatishSVC / Microsoft / High | No by design (skips itself on vs t2) | **Approve**: data-only removal of a vs-only skip; the test still guards itself | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28882](https://github.com/sonic-net/sonic-mgmt/pull/28882) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: the t2 checker ran it green | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28885](https://github.com/sonic-net/sonic-mgmt/pull/28885) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 job green at head plus 3 author repetitions | Chassis: review only, never merge. kkosciuszkiewicz-arista approved |
| [#28887](https://github.com/sonic-net/sonic-mgmt/pull/28887) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |
| [#28888](https://github.com/sonic-net/sonic-mgmt/pull/28888) | [chassis] [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: t2 CI ran it | Chassis: review only, never merge. No other reviews |
| [#28955](#pr-28955) | [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps | wsycqyz / Microsoft / Expert | No (Cisco fanout HW) | **Get another opinion**: non-Cisco rewrite of a Cisco fanout service; conflicts with Cisco's open #25307; needs a Cisco owner ack | Our review: Request changes; no reply. Order against #25307 is open. Accepting the HW evidence (`--topology-validated`) is your call |
| [#28779](https://github.com/sonic-net/sonic-mgmt/pull/28779) | pfc: use actual DSCP values for test flows in m2o fluctuating lossle… | vchennepalli / VIAVI Solutions / Low | No (snappi HW) | **Get another opinion**: code correct and a no-op on the default map; the author has done every ask; open item is whether YatishSVC accepts counter evidence in place of a passing run | Our review: Request changes; no reply. YatishSVC and sdszhang have commented, neither approved |
| [#29856](https://github.com/sonic-net/sonic-mgmt/pull/29856) | [attestz] Add OpenConfig EnrollZ/AttestZ TPM 2.0 remote attestation test | yxieca / Microsoft / Expert | No | **Get another opinion**: the system under test is an out-of-tree agent from the author's personal repo; maintainer and TPM-SME policy call | **Head moved since our review; needs re-review.** Our review: Request changes |
| [#26923](#pr-26923) | [bgp]: Reset service start-rate counter before restart | srajarajendran / Cisco / Unproven | N-A (empty diff) | **Reject**: empty net diff; the same fix merged in #26942; close as superseded | Our comment suggests closing; no reply. EasyCLA not signed |
| [#28879](#pr-28879) | Add dummy Azure Pipelines marker | mssonicbld / unknown (automation) / Expert | N-A (doc, .md filtered) | **Reject**: self-described dummy PR adding two orphan marker files | Our Request changes holds it: sdszhang and yijingyan2 approved, so it would otherwise auto-merge. Closing is your call |
| [#29002](#pr-29002) | Skip ARP L3 RX_DRP checks on broadcom-dnx | rawal01 / Nokia / High | Partial/No | **Needs human decision**: the skip hides vendor DNX defect #17139 | Our Request changes is posted; no reply. abdosi approved |
| [#29779](#pr-29779) | [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping | ediwibowo-msft / Microsoft / High | Partial | **Needs human decision**: apply `--not-chassis`? | Our evidence request is posted; no reply. `chassis` label still on |

## Approved, not merged yet

bhouse-nexthop has approved each of these at its current head. CI is green on all of them, and none is in the merge queue.

**Waiting on named participants** (GitHub shows them clean; our rule needs these participants first):
- [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937): techsupport test checks `ssd.dump`. yxieca, liat-grozovik and dprital took part and haven't approved; asked 12-15. nhe-NV approved.
- [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591): SN6600 t0/t1 HWSKUs in the memory-utilization map. AharonMalkin (approval dismissed) and dprital haven't approved; asked 12-15.
- [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797): wred tests clean up the SRv6 static route after each case (fixes #29796). AharonMalkin and rawal01 had their approvals dismissed by a later push and haven't re-approved; asked 12-15. mramezani95 and nhe-NV approved at head.

**Auto-merge on, GitHub reports BLOCKED** (most likely awaiting a qualified or CODEOWNERS approver; each queues itself when that lands):
- [#25914](https://github.com/sonic-net/sonic-mgmt/pull/25914): Delta PSU 322285 entry in test_sensors. AntonHryshchuk and bpar9 also approved.
- [#26158](https://github.com/sonic-net/sonic-mgmt/pull/26158): moves the ping-BGP-neighbor skip to a conditional mark. The conditional-mark bot asked wangxin and yxieca to review; neither has. xwjiang-ms approved; his thread asking for a GitHub issue in place of an ADO link is unresolved.
- [#26808](https://github.com/sonic-net/sonic-mgmt/pull/26808): skips the IPv4 static-route config-reload test on IPv6-only topologies (fixes #25841).
- [#27152](https://github.com/sonic-net/sonic-mgmt/pull/27152): VNET VXLAN `ttl_mode=pipe` on cisco-8000.
- [#27298](https://github.com/sonic-net/sonic-mgmt/pull/27298): autorestart supervisor-listener test robustness (not chassis: supervisord listener).
- [#27413](https://github.com/sonic-net/sonic-mgmt/pull/27413): resets the mux start limit before recovery. #27766 edits the same line and will need a rebase.
- [#27424](https://github.com/sonic-net/sonic-mgmt/pull/27424): `is_bgp_route_synced` checks every neighbor. congh-nvidia and dprital also approved.
- [#28099](https://github.com/sonic-net/sonic-mgmt/pull/28099): VXLAN subinterface test writes CONFIG_DB per key.

**Approved, nothing queued:**
- [#28397](https://github.com/sonic-net/sonic-mgmt/pull/28397): docs drop `ACL_ACTION|FLOW_OP` from switch_capabilities_facts. NextHop author (spandan-nexthop); Bojun-Feng and bpar9 approved. GitHub shows it clean, but the coverage bot reports 0 of 1 files with qualified approval. Auto-merge is off and it has no ledger record.

## People responded

A person other than the author's bots responded after our hand-off and we haven't acted on it. Nothing here has been answered.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca's AI review lists blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). The author has been silent since 2025-08-05. Conflicting | Close (also on the [escalation list](#escalations-9)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author): still relevant; rebased; `delay_time` is now honored before power-on. DCO fails on the new head | Send the held [CI-fail notice](#ci-fail-notices-58) (DCO sign-off) |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author): "It would have really helped if you had not waited _ten months_." Not rebased; conflicting | A short human reply is your call |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408: database autorestart won't be supported, so the change isn't needed; asked the author to close. Conflicting | Close (also on the escalation list) |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | ytzur1 asked 12-15 whether we saw the logs added as evidence. rgarofano-arista said "passed" for 202605 with no detail. AntonHryshchuk approved; dprital asked us to approve. Head `6854ba1` is newer than our evidence request | Re-review against the new evidence |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD) role and vm topology updates | suvemula537 (author): still active; fixes folded in from #29710; master merged. CI fails at head (dualtor) | Send the held CI-fail notice; re-review once green (yejianquan's blockers are the bar) |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov (author): rebased, 131 Snappi unit tests pass, asks for review. CI fails at head | Send the held CI-fail notice; re-review once green |
| [#28600](https://github.com/sonic-net/sonic-mgmt/pull/28600) | [copp]: Read UDLD fanout platform only on SONiC fanouts | vivekverma-arista approved. Author gshemesh2. CI green | No action on another reviewer's approval |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran (author) fixed the pre-commit lint errors (`a4a2fb6`). DCO fails at that head | Send the held CI-fail notice (DCO sign-off) |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia (author): conflicts resolved; asks us to take another look. yxieca's blockers are addressed. Only the optional `dualtor-vpp` job fails | Re-review; drop the held CI-fail notice |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | jchanArista asks kenneth-arista (author) for a 2026-07 backport. CI fails (dualtor) | No action on the backport (author's and release managers' call). CI-fail notice is held |
| [#29269](https://github.com/sonic-net/sonic-mgmt/pull/29269) | [qos] Preserve Mellanox schedulers during probe initialization | lipxu approved after the author added the consecutive-probe coverage lipxu asked for. Author zypgithub. CI green | No action on another reviewer's approval |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft (author): our findings fixed in `420998d` / `32775ba`; maintainers pinged. Copilot flags convergence timing. Conflicting; CI fails | Send the held CI-fail notice; re-review once rebased and green |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont (author): rebased; depends on #29515 (open), which should be reviewed first. CI fails | Review #29515 first, then re-review |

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
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server URL in mgmtIpv6Only setups | vitor-arista | fails after our `/azp run` (CI 12-12) | Our evidence request is open |
| [#25989](https://github.com/sonic-net/sonic-mgmt/pull/25989) | Removing hardcoded portions of IPs used in _set_routs_on_dut | albertovillarreal-keys | fails after our `/azp run` (CI 12-11) |  |
| [#26389](https://github.com/sonic-net/sonic-mgmt/pull/26389) | Add Juniper-QFX5241-64-OD/QD hwsku to Broadcom testbed variables in master | SaiYasaswiniP | fails after our `/azp run` (CI 12-11) |  |
| [#26476](https://github.com/sonic-net/sonic-mgmt/pull/26476) | tests/vlan: add static L2 forwarding tests (mac-learning, BUM flood, static FDB) | AnantKishorSharma | fails after our `/azp run` (CI 12-11) |  |
| [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) | master: Clean up conditional mark | wrideout-arista | fails after our `/azp run` (CI 12-12) | **Do not send (note a):** an infra failure we already retracted |
| [#26837](https://github.com/sonic-net/sonic-mgmt/pull/26837) | Fix EOS fanout speed parsing | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#26862](https://github.com/sonic-net/sonic-mgmt/pull/26862) | Increase timeout for zero routes after shutting down bgp on large topos | arista-nwolfe | fails after our `/azp run` (CI 12-11) |  |
| [#27244](https://github.com/sonic-net/sonic-mgmt/pull/27244) | Fix multi-hop reboot log analyzer initialization | xwjiang-ms | fails after our `/azp run` (CI 12-11) |  |
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal | fails after our `/azp run` (CI 12-12) | Our Request changes is open |
| [#27559](https://github.com/sonic-net/sonic-mgmt/pull/27559) | Stabilize VXLAN PTF packet collection | zypgithub | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#27766](https://github.com/sonic-net/sonic-mgmt/pull/27766) | [dualtor] Generalize mux.service start-limit recovery across shared fixtures | xwjiang-ms | fails after our `/azp run` (CI 12-11) | Edits the same line as #27413 (approved, auto-merge on); will need a rebase |
| [#27811](https://github.com/sonic-net/sonic-mgmt/pull/27811) | [tunnel]: Add IP-in-IP and VXLAN tunnel object scale tests | zjswhhh | fails after our `/azp run` (CI 12-11) |  |
| [#27816](https://github.com/sonic-net/sonic-mgmt/pull/27816) | [dualtor]: Add IPv6 tunnel memory leak coverage | theasianpianist | fails after our `/azp run` (CI 12-11) |  |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov | fails on current code (CI 12-12) | Author asked for review; see [People responded](#people-responded) |
| [#27900](https://github.com/sonic-net/sonic-mgmt/pull/27900) | Fix dict_keys error under ansible-core 2.19+ | gshemesh2 | fails after our `/azp run` (CI 12-11) | only the optional `t0-csonic` job fails (note c) |
| [#27955](https://github.com/sonic-net/sonic-mgmt/pull/27955) | [bgp] Resolve receive ports from configured topology | xwjiang-ms | fails on current code (CI 12-14) |  |
| [#28104](https://github.com/sonic-net/sonic-mgmt/pull/28104) | [snappi]SRv6 snake test initial commits | hubogee | fails after our `/azp run` (CI 12-10) |  |
| [#28236](https://github.com/sonic-net/sonic-mgmt/pull/28236) | Ensure threshold range binary search algorithm doesn't stop premature… | rgarofano-arista | fails after our `/azp run` (CI 12-11) |  |
| [#28891](https://github.com/sonic-net/sonic-mgmt/pull/28891) | [Mellanox]refractor pfc_gen to read directly from sysfs for specified interfaces | wenjwang-nv | fails after our `/azp run` (CI 12-11) | only the optional `dualtor-vpp` job fails (note c) |
| [#28954](https://github.com/sonic-net/sonic-mgmt/pull/28954) | [LogAnalyzer] Ignore VS management NIC reset false positives | mssonicbld | fails after our `/azp run` (CI 12-11) | Bot-authored (mssonicbld) |
| [#29035](https://github.com/sonic-net/sonic-mgmt/pull/29035) | Skip dualtor PTF autouse fixtures on the L3 EVPN MH topologies with ptf_emulated_lacp_hosts | shiviprakash | fails on current code (CI 12-12) |  |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran | DCO fails on current head | The author pushed after our last notice (note b). Author replied; see [People responded](#people-responded) |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia | fails on current code (CI 12-12) | Author asked for another look; see [People responded](#people-responded); only the optional `dualtor-vpp` job fails (note c) |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | amitpawar12 | DCO fails on current head | Note b |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | kenneth-arista | fails after our `/azp run` (CI 12-11) | jchanArista asked for a 2026-07 backport; see [People responded](#people-responded) |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao | fails on current code (CI 12-12) | only the optional `dualtor-vpp` job fails (note c) |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft | fails on current code (CI 12-12) | Author fixed our findings; also conflicting now. See [People responded](#people-responded) |
| [#29398](https://github.com/sonic-net/sonic-mgmt/pull/29398) | [vlan] test_vlan_ping: use one ASIC's VLAN and uplink on isolated topologies | YatishSVC | fails on current code (CI 12-12) |  |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont | fails on current code (CI 12-11) | Depends on open #29515; see [People responded](#people-responded) |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC | fails on current code (CI 12-14) |  |
| [#29590](https://github.com/sonic-net/sonic-mgmt/pull/29590) | Add bgp-evpn-mh-lacp-dtor topology for L3 EVPN multihoming (L3EvpnMH) | shiviprakash | fails on current code (CI 12-10) |  |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | YatishSVC | fails on current code (CI 12-12) |  |
| [#29710](https://github.com/sonic-net/sonic-mgmt/pull/29710) | Pr 25223 updated cRPD files | suvemula537 | fails on current code (CI 12-12) | Same author as #25223 (cRPD files) |
| [#29753](https://github.com/sonic-net/sonic-mgmt/pull/29753) | [testbed] Add VS testbed with 2 isolated front-end ASICs | YatishSVC | fails on current code (CI 12-12) |  |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | jchanArista | fails on current code (CI 12-12) |  |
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

- **#29641 (EVPN multihoming PTF test plan) against our EVPN suites.** Full report: `~/.cache/review-tracking/975226037316/29641/evpn-suite-compare.md`.
  - No collisions with upstream #28581 (`tests/vxlan/`) or internal private-sonic-mgmt `tests/evpn/`: files, fixtures, CLI options, VLAN/VNI ranges and topologies are all distinct.
  - Internal private-sonic-mgmt master already has EVPN-MH tests (`tests/vxlan/test_vxlan_evpn_mh*.py`, not upstream). They cover most of the plan's cases (TC1/2, 5, 6, 8, 11, parts of 7, 10, 13); not TC9 (two of three uplinks lost) or TC12 (config reload).
  - MAC sync mode: the plan calls FPM "future", but FPM sync is on master (sonic-swss#4857, sonic-buildimage#29312). It is selectable and the default is still `kernel`; `L3EvpnMH` always uses FPM. Our private images refuse an ES in kernel mode, so #29067's default run can't work on them.
  - There are three copies of a MAC-sync-mode helper (#28581, #29067, internal); a shared `tests/common` helper would be better.
  - [Our comment on #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641#issuecomment-7737765476) asks for FPM coverage and which image produced the results, and offers to share #28581's helper.
- **`/tmp/from_t1.json` race (candidate issue).** `ARP_RESPONDER_DEFAULT_CONFIG` is written on the sonic-mgmt host and shared across concurrent runs; 6 test files use it. The `/tmp/arp_responder_acl.ready` marker is not affected: it lives on the PTF container, which is per testbed.

## Briefs

Same order as [Your decisions](#your-decisions). Only rows with a brief are here; the rest link to the PR.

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
- **➡ Recommendation:** **Approve.** Both tests now really run on multi-ASIC in gating CI, and the per-ASIC backup fix is correct.
- **Type / complexity:** Test enablement plus fixture fix / Low, 2 files, +12/-6.
- **Summary:** Removes the `is_multi_asic` skip from `db_migrator/test_migrate_dns.py` and `dns/test_dns_resolv_conf.py`; backs up and restores per-ASIC `config_db{N}.json` around the minigraph reload.
- **Reviews:** Copilot bot only; six requested reviewers pending. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes, including `impacted-area-kvmtest-multi-asic-t1` (17 pass / 7 skip / 0 fail). CI now fails at head on `kvmtest-t1-lag`.
- **Posted (non-blocking):** migrate_dns cases 01/04 use a flat golden config, not the namespaced multi-ASIC format; restore should use `range(num_asics())`; drop the Copilot trailer.
- **Note:** `test_dns_resolv_conf` is `topology("any")`, so it will now reload physical multi-ASIC T2 linecards that used to skip. 202511 backport is for release managers.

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

<a id="pr-26923"></a>

### [PR #26923](https://github.com/sonic-net/sonic-mgmt/pull/26923) — [bgp]: Reset service start-rate counter before restart
- **Author / affiliation / trust:** srajarajendran (SenthilRaja) / Cisco / Unproven
- **➡ Recommendation:** **Reject.** The PR has no net diff; the identical fix already merged in #26942, so close as superseded.
- **Type / complexity:** Bug fix (test infra) / Low, 0 files, +0/-0 at head.
- **Summary:** Originally added `reset_service("bgp")` before the BGP restarts in `remove_bgp_neighbors()` / `restore_bgp_neighbors()`; merge commit `60edeb5` resolved to master's text.
- **Reviews:** none. **Matches description:** No (PR changes nothing). **Conflicts / dups:** duplicate of merged #26942 (markx-arista), which also covers `apply_bgp_config()` and `test_prefix_list_suppress.py`. **Linked issues:** none; #26940 already closed by #26942.
- **CI runs the test?** N-A — empty diff; Azure filtered out.
- **Posted (non-blocking, round 1 on `60edeb5`):** the start-limit problem is real and the original change was correct, but master already has it via #26942; suggests closing as superseded.
- **Before merging:** nothing to merge; EasyCLA "Not Signed".
- **Note:** close/supersede is your call.

[↑ back to your decisions](#your-decisions)

<a id="pr-28879"></a>

### [PR #28879](https://github.com/sonic-net/sonic-mgmt/pull/28879) — Add dummy Azure Pipelines marker
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / unknown (automation) / Expert
- **➡ Recommendation:** **Reject.** Adds nothing to sonic-mgmt; merging leaves two orphan files on master. It is approved and auto-merge-qualified, so a blocking review holds it until the operator closes it.
- **Type / complexity:** Workflow-exercise dummy PR / Low, 2 files, +8/-0.
- **Summary:** Adds inert 4-line `ansible/dummy-pr-marker.md` and `tests/autorestart/dummy-pr-marker.md`; an earlier `.azure-pipelines/` marker was added then removed.
- **Reviews:** yijingyan2 and sdszhang APPROVED at head; auspham DISMISSED, no re-approval; `Qualified-approval` label set. **Matches description:** Partial (body matches; title stale, no `.azure-pipelines/` change). **Conflicts / dups:** none (#29263 is a similar dummy PR). **Linked issues:** none.
- **CI runs the test?** N-A. `**/*.md` is filtered from PR triggers; Azure skipped.
- **Posted (blocking, round 1 on `6de2ff7`):** close instead of merging (no consumers); if it must merge, state its purpose, fix the title, and supply `ansible/` deploy/sanity evidence.
- **Note:** Reject internally, posted as REQUEST_CHANGES to stop an accidental auto-merge; closure is your call.

[↑ back to your decisions](#your-decisions)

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


