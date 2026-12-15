# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief below; the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post an approval until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Your decisions](#your-decisions) 14 (Approve 11 · Get another opinion 1 · Needs human decision 2) · [Approved, not merged yet](#approved-not-merged-yet) 24 · [People responded](#people-responded) 43 · [Held mechanical posts](#held-mechanical-posts) 97 (57 CI-fail · 1 conflict ping · 9 escalations · 30 `/azp run`s; plus 40 infra holds) · [Research](#research-on-your-request) 3

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review and waits on your "approve #N". Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11). SmartSwitch PRs are review only too (Rule 11b).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | Our comment asks for FPM coverage and which image produced the results; no reply. Companion #29067 fails DCO. No other reviews |
| [#28328](#pr-28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | **Needs re-review before approval**: decisive static-route BGP-withdraw tests that KVM t0 CI runs | **Head moved since our review; needs re-review.** The author says `1057e01` fixes both our items. **EasyCLA fails**: the author hasn't signed the CLA; we asked, no reply |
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

bhouse-nexthop has approved each of these at its current head. Ten are in the merge queue; nine are held on the blocker named.

**Waiting on named participants** (GitHub shows them clean; our rule needs these participants first):
- [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937): techsupport test checks `ssd.dump`. yxieca, liat-grozovik and dprital took part and haven't approved; asked 12-15. nhe-NV approved.
- [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591): SN6600 t0/t1 HWSKUs in the memory-utilization map. AharonMalkin (approval dismissed) and dprital haven't approved; asked 12-15. illia-kotvitskyi approved at an older head.
- [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797): wred tests clean up the SRv6 static route after each case (fixes #29796). AharonMalkin and rawal01 had their approvals dismissed by a later push and haven't re-approved; asked 12-15. mramezani95 and nhe-NV approved at head.

**In the merge queue** (10):
- [#29061](https://github.com/sonic-net/sonic-mgmt/pull/29061): bgpmon on multi-ASIC platforms. Awaiting checks.
- [#29174](https://github.com/sonic-net/sonic-mgmt/pull/29174): gnmi resets the start limit before the CONFIG_DB VRF restore. Awaiting checks.
- [#29180](https://github.com/sonic-net/sonic-mgmt/pull/29180): snmp `yes` watchdog on high-vCPU platforms. Awaiting checks.
- [#29245](https://github.com/sonic-net/sonic-mgmt/pull/29245): BGP update timer tests handle coalesced UPDATE messages. Awaiting checks.
- [#29285](https://github.com/sonic-net/sonic-mgmt/pull/29285): zmq bounds the gNMI client run and reports failures. Awaiting checks.
- [#29323](https://github.com/sonic-net/sonic-mgmt/pull/29323): show_techsupport test on SimX platforms. Queued.
- [#29518](https://github.com/sonic-net/sonic-mgmt/pull/29518): mux recovery wait before Y-cable fault injection. Queued.
- [#29530](https://github.com/sonic-net/sonic-mgmt/pull/29530): gnmi subscribes before triggering interface events. Queued.
- [#29859](https://github.com/sonic-net/sonic-mgmt/pull/29859): SPC4+ LossyQueue margin in packets. Queued.
- [#29865](https://github.com/sonic-net/sonic-mgmt/pull/29865): ICMP responder in test_bgp_block_loopback1. Queued.

**Approved, merge held:**
- [#29831](https://github.com/sonic-net/sonic-mgmt/pull/29831): dns tests on multi-ASIC DUTs. CI fails at head on `kvmtest-t1-lag`; we posted `/azp run`.
- [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822): fresh Monit memory sample after CONFIG_DB restore. Waiting on StormLiangMS (Rule 8.6); we asked.
- [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886): remove the vs t2 skip for gnmi/test_gnoi_file.py. Chassis (Rule 11): we approve only; the chassis team merges.
- [#29330](https://github.com/sonic-net/sonic-mgmt/pull/29330): scoped converged EOS cleanup in the IPv6 NLRI test. Participant gate (Rule 8.6) on wenjwang-nv, whose only comment asks for a 202605 backport; awaiting Brad's decision whether to clear it with `--participant-ok`.
- [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490): static-route churn recording guarded against log rotation. Conflicts with master; we asked the author (mssonicbld) to rebase. A rebase dismisses our approval.
- [#28600](https://github.com/sonic-net/sonic-mgmt/pull/28600): UDLD fanout platform read only on SONiC fanouts. Awaiting bingwang-ms's re-approval (his approval was dismissed); we asked.
- [#25514](https://github.com/sonic-net/sonic-mgmt/pull/25514): tacacs `ssh_run_command` hang on large Paramiko output. Awaiting yxieca, who dismissed his change request and hasn't approved; we asked.
- [#29269](https://github.com/sonic-net/sonic-mgmt/pull/29269): qos keeps Mellanox schedulers during probe initialization. Awaiting nhe-NV and wrideout-arista re-approval (dismissed by a push); we asked.
- [#29867](https://github.com/sonic-net/sonic-mgmt/pull/29867): link_local waits for downlink router interfaces to be removed. Approved only, on Brad's instruction; the maintainers merge.

**Approved, nothing queued** (GitHub shows them clean; auto-merge is off):
- [#27819](https://github.com/sonic-net/sonic-mgmt/pull/27819): test plan for BMC graceful shutdown. Our approval is at head `b6f9097`. ediwibowo-msft and weiguo-nvidia commented and haven't approved; william8545 approved an older head.
- [#28397](https://github.com/sonic-net/sonic-mgmt/pull/28397): docs drop `ACL_ACTION|FLOW_OP` from switch_capabilities_facts. NextHop author (spandan-nexthop); Bojun-Feng and bpar9 approved. It has no ledger record.

## People responded

A person other than the author's bots responded after our hand-off and we haven't acted on it. Nothing here has been answered.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca's AI review lists blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). The author has been silent since 2025-08-05. Conflicting | Close (also on the [escalation list](#escalations-9)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author): still relevant; rebased; `delay_time` is honored before power-on. DCO fails on the head | Send the held [CI-fail notice](#ci-fail-notices-57) (DCO sign-off) |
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

### CI-fail notices (57)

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

<a id="pr-28328"></a>

### [PR #28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) — Add tests to verify BGP Withdrawal of static route when associated interface is down
- **Author / affiliation / trust:** sridhartalari / Cisco / Low
- **➡ Recommendation:** **Re-review the new head `1057e01` before approving** (our review is at `4491221`). Decisive new coverage that KVM t0 CI runs.
- **Type / complexity:** New tests / Low-Med, 1 file, +144/-0.
- **Summary:** Two ipv4/ipv6 t0 tests in `route/test_static_route.py`: install a static route via a T1 PortChannel peer, shut the PortChannel, assert RIB removal and BGP withdrawal, then restore and assert re-advertisement.
- **Reviews:** none besides ours. **Matches description:** Yes for the body; the commit message described a "fix" to tests that don't exist on master. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (kvmtest-t0 and variants green at the reviewed head); the author reports 4/4 on a cisco-8000 T0 sim.
- **Posted:** Minor, reword the commit message; Nit, wait for the T1 BGP session after `no_shutdown` in the failure path.
- **Before deciding:** the head is `1057e01`, newer than our review; the author says it fixes both items. It needs a re-review. EasyCLA fails because the author hasn't signed the CLA; our comment asks them to sign, with no reply.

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
