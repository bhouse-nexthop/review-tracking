# Deep-review findings — sonic-net/sonic-mgmt

**Everything that is waiting on Brad**, top to bottom: your open decisions, people who answered our hand-offs, mechanical posts the sweep wants to send, and the deep-review queue. Each decision row links to its brief (click, read, back, next). Full state and history live in `actions.jsonl` and git. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing; see the CI column). _"Approve" here is internal decision support for Brad. It is never posted, and approval is the human reviewer's call._

**Tally:** [Your decisions](#your-decisions) 19 open (Approve 16 · COI 1 · Needs human decision 2; 7 merged since yesterday) · [People responded](#people-responded-re-evaluate) 27 · [Planned posts](#planned-mechanical-posts-not-sent) 40 (28 CI-fail · 3 conflict · 9 escalate; plus 41 infra holds) · [Deep-review queue](#deep-review-queue-not-started) 121 (115 new · 6 re-review)

_2026-12-11 (dry-run refresh): **nothing has been posted since yesterday's pass.** This page comes from today's sweep dry run plus read-only GitHub checks. Every section below is waiting on Brad; no new `/azp run`, notice, ping, review or merge goes out until you decide._

## Your decisions

Yesterday's 26 decision rows, refreshed 2026-12-11 against GitHub. Yesterday's 7 re-review rows are folded into [People responded](#people-responded-re-evaluate) (marked _carried_). None of the 25 new re-evaluate PRs overlap these rows.

**Resolved since yesterday (7 merged, all at the head we reviewed):** #29743 (lolyu approved 12-11), #29347 (lolyu approved 12-11), #29825 (yyynini approved 12-11; lolyu corrected the linkmgrd text as we asked), #29829 (yyynini approved 12-11; superseded #29729 is still open), #28029 (StormLiangMS approved 12-11; superseded #29318 and #29319 are still open, see the [#29319 conflict ping](#conflict-pings-3)), #29034 (merged 12-10 20:12), #29286 (deerao02 approved 12-10; merged, so the `--not-chassis` question is moot).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | Since 12-10 |
|----|-------|----------------|---------------|------------------|-------------|
| [#29573](#pr-29573) | [GCU] Skip Redfish CACL checkpoint setup on non-BMC DUTs | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: mirrors existing BMC gate; no other reviewers | No change |
| [#29580](#pr-29580) | Make IPv6 subnet decap route setup idempotent | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: `route add` → `replace`; IPv4 twin left as follow-up | No change |
| [#29585](#pr-29585) | [acl] Wait for ARP responder readiness | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: reuses #29340 ready-file; one nit | No change |
| [#29772](#pr-29772) | [gcu] Enable Monit refresh for BGP listener tests | zypgithub / NVIDIA / High | Yes | **Approve**: 2-line opt-in marker with precedent | No change |
| [#29831](#pr-29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC / Microsoft / High | Yes (incl. multi-ASIC) | **Approve**: skip removal plus per-ASIC backup fix | No change |
| [#29774](#pr-29774) | [vpp] Enable management VRF tests on T0 and T1-LAG on sonic-vpp | dypet / Cisco / High | Yes | **Approve**: will conflict with #28772 on the Py3 fix | No change |
| [#27126](#pr-27126) | Ensure teardown on reload failure for setup_po2vlan fixture | ytzur1 / NVIDIA / High | Partial | **Approve**: rewrite squash message (drop "kill teamd") | No change |
| [#29582](#pr-29582) | Fix orchagent logrotate neighbor cleanup | mssonicbld / Microsoft (AI) / Expert | Partial | **Approve**: multi-ASIC line checked by analogy only | No change |
| [#29786](#pr-29786) | [crm] Move test_crm_nexthop_group routes off neighbor IPs | isiddeeq-cisco / Cisco / High | Partial (+ HW) | **Approve**: cisco-8000 before/after posted | No change |
| [#29605](#pr-29605) | [fdb]: Send test_fdb_mac_move ARPs to the VLAN MAC and pin mux on dualtor | yyynini / Microsoft / Expert | Partial (+ HW) | **Approve**: no findings; active-standby HW run | No change |
| [#29512](#pr-29512) | [link_flap] Ignore FRR Buffer data in cont link flap memory check | nferber1 / NVIDIA / Unproven | Partial (+ HW) | **Approve**: unbounded subtraction is a non-blocking Minor | No change |
| [#27181](#pr-27181) | [qos] Skip DPC backplane ports in traditional buffer test | prabhataravind / Microsoft / Expert | No (+ author rerun) | **Approve**: matches product DPC design; has `automerge` | No new activity; now also labelled `Qualified-approval`, so it may merge on its own |
| [#29648](#pr-29648) | [HFT] Test several object types in one profile | weiguo-nvidia / NVIDIA / Expert | No (vendor HW) | **Approve**: HW result now updated by author | Author replied 12-11: PR description updated with a pass on SN5640 at the current revision (68 counter series). Answers our pre-merge Minor; TAM mode not stated |
| [#29828](#pr-29828) | [watermark]: Restore queue blocking scheduler after each case | lolyu / Microsoft / Expert | No (+ HW) | **Approve** (pending a look at the delta): coordinate with #29603 | **Head moved** `b50f043` → `72acd60` (12-11 02:12). lolyu says all our items are addressed (range-keyed queues, one queue key, resilient restore, #29827 linked); no PG-watermark HW run yet. Copilot: "approval recommended" |
| [#25058](#pr-25058) | [HA][smartswitch] Make get_pending_operation_id() atomic | AkeelAli / unknown / Medium | No (text-only HW) | **Approve**: CI stale (07-07); 3 dismissed approvals need re-approval | No change |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | No change (companion #29067 has a [planned CI-fail notice](#ci-fail-notices-28)) |
| [#23283](#pr-23283) | test_qos_sai: prevent cascading failures after fixture error | darius-nexthop / NextHop / Medium | Partial (off-gate) | **Get another opinion (COI)**: StormLiangMS re-review pending | CI green after our 12-10 `/azp run` (now deep-review eligible); still no reviewer reply. Head `f1c9774` (11-03), past our June review SHA `9e12b82` |
| [#29002](#pr-29002) | Skip ARP L3 RX_DRP checks on broadcom-dnx | rawal01 / Nokia / High | Partial/No | **Needs human decision**: skip hides vendor DNX defect (#17139); our blocking review posted | No change |
| [#29779](#pr-29779) | [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping | ediwibowo-msft / Microsoft / High | Partial | **Needs human decision**: apply `--not-chassis`? (our evidence request posted) | No change; `chassis` label still on |

No new approvals from others on any open row. Heads moved past our reviewed SHA: #29828 only (plus #23283's known move since June).

## People responded (re-evaluate)

25 PRs from today's dry-run re-evaluate list plus 2 carried from yesterday's re-review rows (#20818, #27992); the other 5 carried rows were already on today's list. Facts are read from GitHub; no code was reviewed.

| PR | Title | What happened | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca, comment, 2026-07-08: AI review with blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). Author silent since 2025-08-05; still conflicting. _Carried._ | Close (also on the [escalation list](#escalations-9)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author), comment, 2026-12-11: still relevant; rebased, `delay_time` now honoured before power-on. | Waiting on author: CI fails on current code ([planned notice](#ci-fail-notices-28)) |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author), comment, 2026-12-10: "It would have really helped if you had not waited _ten months_." Not rebased; still conflicting. _Carried._ | Waiting on author. A short human reply is your call |
| [#20818](https://github.com/sonic-net/sonic-mgmt/pull/20818) | [cisco] tweak lossless drop tuning pkts value | dcaugher (author), comment, 2026-12-10: rebased, "Done." Our CI-fail notice followed the same day; nothing since. _Carried._ | Waiting on author (CI) |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408, comment, 2026-09-03: database autorestart won't be supported, so the enhancement isn't needed; asked author to close. Still conflicting. _Carried._ | Close (also on the escalation list) |
| [#24685](https://github.com/sonic-net/sonic-mgmt/pull/24685) | Modify test_sfp_util.py to run interfaces data commands in bulk | dprital, comment, 2026-08-05: asked AntonHryshchuk to review. Author pushed `07e92f0` 2026-12-10 (flake8 and KeyError fixes); now mergeable, workflows await maintainer approval. _Carried._ | Re-review once CI runs |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | rgarofano-arista, comment review, 2026-12-08: "passed" for 202605 but no word on what or how it was tested. Earlier: AntonHryshchuk approved 07-30; dprital asked us to approve 08-05. Head `6854ba1` (12-03) is past our evidence request at `ed204c2`. _Carried._ | Re-review (our evidence ask was answered 07-22) |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD) role and vm topology updates | suvemula537 (author), comment, 2026-12-10: still active; fixes folded in from #29711, master merged, now mergeable; ran `/azp run`. | Re-review once CI is green (yejianquan's 08-19 blockers are the bar) |
| [#26752](https://github.com/sonic-net/sonic-mgmt/pull/26752) | docs: add BGP EVPN multihoming Octans test plan for dTor | pbrisset, comment review, 2026-12-10: 6 open inline threads (missing functional requirements, use static ESI, no EVPN peering with T2, BGP timer values, kernel GC / MAC-vs-ARP ageing, read the latest HLD #2678). | Waiting on author; hold its deep review |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov (author), comment, 2026-12-10: rebased, conflict resolved, 131 Snappi unit tests pass, fresh CI running; asks for review. | Re-review once CI is green |
| [#27941](https://github.com/sonic-net/sonic-mgmt/pull/27941) | Handle residual MACsec traffic rate when checking flow stop | dlanov (author), comment, 2026-12-10: still active; #28329 overlaps, one issue left in the legacy path (`all()` on an empty list). Still conflicting. | Waiting on author (rebase) |
| [#27992](https://github.com/sonic-net/sonic-mgmt/pull/27992) | [snappi] Fix fabric counter checks for non-chassis DNX DUTs | vmittal-msft, changes requested, 2026-12-10: one P2 left (watchdog post-traffic checks skip the fabric context). Author pushed 4 commits to `dfea2b6` 12-10 21:45 and replied "Changes are made." _Carried._ | Waiting on vmittal-msft re-review and CI |
| [#28267](https://github.com/sonic-net/sonic-mgmt/pull/28267) | [gnmi]: Add AAA coverage for gNOI and native Set write authorization | hdwhdw, approve, 2026-12-10 (5 of 6 files qualified). Still conflicting. | Waiting on author (rebase) |
| [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) | Add tests to verify BGP Withdrawal of static route when associated interface is ... | sridhartalari (author), comment, 2026-12-11: "will fix the merge issues and let u know". | Waiting on author |
| [#28358](https://github.com/sonic-net/sonic-mgmt/pull/28358) | [bgp] Increase caclmgrd stabilization time on multi-ASIC systems | dlanov (author), comment, 2026-12-10: rebased, conflicts resolved, timings revalidated (10 s single-ASIC, 60 s multi-ASIC and chassis). | Re-review once CI is green |
| [#28675](https://github.com/sonic-net/sonic-mgmt/pull/28675) | [snappi][rocev2] TC10: Link failover / recovery on a leaf-spine | vikumarks (author), comment, 2026-12-11: all 5 of vmittal-msft's 11-30 findings addressed in `2d3b9c8`; recovery criteria are now hard asserts. | Re-review (already in the [deep-review queue](#deep-review-queue-not-started)) |
| [#29037](https://github.com/sonic-net/sonic-mgmt/pull/29037) | [fib]: Reduce FT2 ECMP and negative IP-in-IP sampling | deerao02, approve, 2026-12-10 (0 of 2 files qualified). | No action (needs a qualified approver) |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran (author), comment, 2026-12-10: fixed the pre-commit lint errors (`a4a2fb6`). | Check the planned CI-fail notice is about `a4a2fb6` before sending |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia (author), comment, 2026-12-11: conflicts resolved, asks us to take another look. yxieca's blockers were addressed 12-08. | Re-review once CI is green |
| [#29298](https://github.com/sonic-net/sonic-mgmt/pull/29298) | lldp: enable neighbor tests on LT2 | deerao02, approve, 2026-12-10. | No action |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft (author), comment, 2026-12-10: findings fixed in `420998d` / `32775ba`, maintainers pinged. Copilot flags convergence timing for a closer look. | Re-review once CI is green |
| [#29352](https://github.com/sonic-net/sonic-mgmt/pull/29352) | Fix github issue #29220 | echuawu (author), comment, 2026-12-10: the failing check is an optional PR checker and shouldn't block. Now conflicting. | Confirm the check is optional; the [planned conflict ping](#conflict-pings-3) still applies |
| [#29423](https://github.com/sonic-net/sonic-mgmt/pull/29423) | [topo] Add t1-d22u8s2 topology | congh-nvidia, comment review, 2026-12-11: inline note "The hwskus are changed to lossless." Still conflicting. | Waiting on author |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont (author), comment, 2026-12-10: rebased; depends on #29515 (open), which should be reviewed first. | Re-review after #29515 |
| [#29613](https://github.com/sonic-net/sonic-mgmt/pull/29613) | [DRAFT][Snappi][MACSEC] Modifying pfcwd runtime case to accomodate MACSEC feature | vmittal-msft, changes requested, 2026-12-10: PR unchanged since the 12-03 review; both P2 findings still apply. | Waiting on author |
| [#29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) | [transceiver] Add VDM Adv TC1 and S1 tests | az-pz, approve, 2026-12-11: re-approved at `6eba1eb`; Minor and Nit fixed. | Re-review (already in the deep-review queue) |
| [#29751](https://github.com/sonic-net/sonic-mgmt/pull/29751) | [DRAFT][Snappi][MACSEC] Modifying pfcwd burst storm case to accomodate MACSEC feature | vmittal-msft, changes requested, 2026-12-10: two P2s (completed traffic reported as timeout; incomplete bursts can pass). | Waiting on author |

## Planned mechanical posts (not sent)

From today's dry run. None of these has been posted.

### CI-fail notices (28)

23 failed after our `/azp run`; 5 failed on current code.

| PR | Title | Author | Why | Note |
|----|-------|--------|-----|------|
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec | failed on current code (2026-12-11) | Author rebased 12-11 07:29 (see [re-evaluate](#people-responded-re-evaluate)); confirm the failing run is on the new head |
| [#22311](https://github.com/sonic-net/sonic-mgmt/pull/22311) | [infra] Run sanity checks in the parallel fixture manager | lolyu | failed after our `/azp run` (2026-12-11) |  |
| [#22711](https://github.com/sonic-net/sonic-mgmt/pull/22711) | Link Flap: Adding interface and drop counter checks for continuous link flap test. | rraghav-cisco | failed after our `/azp run` (2026-12-11) |  |
| [#22941](https://github.com/sonic-net/sonic-mgmt/pull/22941) | Add test for management VRF configuration and connectivity | vesuresh537 | failed after our `/azp run` (2026-12-10) |  |
| [#23280](https://github.com/sonic-net/sonic-mgmt/pull/23280) | Use sfp.get_power_override_support instead of hardcoded checks | arista-hpandya | failed after our `/azp run` (2026-12-11) |  |
| [#23946](https://github.com/sonic-net/sonic-mgmt/pull/23946) | [platform_tests]: Add breakout config_db validation and apply tests for TH5 SKUs | developfast | failed after our `/azp run` (2026-12-11) |  |
| [#24636](https://github.com/sonic-net/sonic-mgmt/pull/24636) | tests: common: Assign correct variables in get_common_supported_speeds | cpackham-atlnz | failed after our `/azp run` (2026-12-11) |  |
| [#24862](https://github.com/sonic-net/sonic-mgmt/pull/24862) | tests/dhcp_relay: add dhcp4relay negative PTF tests | cshivashgit | failed after our `/azp run` (2026-12-11) |  |
| [#24894](https://github.com/sonic-net/sonic-mgmt/pull/24894) | [gcu][dhcp-relay] Stabilize VLAN setup/teardown ordering to avoid orchagent route/refco... | Yogapriya-cisco | failed on current code (2026-12-10) |  |
| [#25088](https://github.com/sonic-net/sonic-mgmt/pull/25088) | Smartswitch: DPU: DASH VNET CRUD testcases | seveerap79 | failed after our `/azp run` (2026-12-10) |  |
| [#25117](https://github.com/sonic-net/sonic-mgmt/pull/25117) | Issue 24892: Infra for creating/deleting subinterface for testcases in 'sub_port_interf... | DeekshaBhandary | failed after our `/azp run` (2026-12-11) |  |
| [#25227](https://github.com/sonic-net/sonic-mgmt/pull/25227) | [tests/common] Fix compare_crm_facts using wrong data source for righ… | saiashok0981 | failed after our `/azp run` (2026-12-11) |  |
| [#25534](https://github.com/sonic-net/sonic-mgmt/pull/25534) | [bgp] Fix test_bgp_router_id router-id read for cSONiC neighbors | securely1g | failed after our `/azp run` (2026-12-11) |  |
| [#25692](https://github.com/sonic-net/sonic-mgmt/pull/25692) | Add ocs-mgmt.yml to provide host-specific variables for the svt inventory | lightsyou | failed after our `/azp run` (2026-12-11) |  |
| [#25785](https://github.com/sonic-net/sonic-mgmt/pull/25785) | [dhcp_relay] Add DHCPv6 relay VRF tests | AnantKishorSharma | failed after our `/azp run` (2026-12-11) |  |
| [#25989](https://github.com/sonic-net/sonic-mgmt/pull/25989) | Removing hardcoded portions of IPs used in _set_routs_on_dut | albertovillarreal-keys | failed after our `/azp run` (2026-12-11) |  |
| [#26389](https://github.com/sonic-net/sonic-mgmt/pull/26389) | Add Juniper-QFX5241-64-OD/QD hwsku to Broadcom testbed variables in master | SaiYasaswiniP | failed after our `/azp run` (2026-12-11) |  |
| [#26476](https://github.com/sonic-net/sonic-mgmt/pull/26476) | tests/vlan: add static L2 forwarding tests (mac-learning, BUM flood, static FDB) | AnantKishorSharma | failed after our `/azp run` (2026-12-11) |  |
| [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) | master: Clean up conditional mark | wrideout-arista | failed after our `/azp run` (2026-12-10) | **Check first:** we retracted a wrong CI-fail notice here on 12-10 (infra failure) |
| [#26837](https://github.com/sonic-net/sonic-mgmt/pull/26837) | Fix EOS fanout speed parsing | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#26862](https://github.com/sonic-net/sonic-mgmt/pull/26862) | Increase timeout for zero routes after shutting down bgp on large topos | arista-nwolfe | failed after our `/azp run` (2026-12-11) |  |
| [#26970](https://github.com/sonic-net/sonic-mgmt/pull/26970) | [snappi] get_queue_scheduler_weight_dict: support VOQ compound QUEUE keys | YatishSVC | failed after our `/azp run` (2026-12-11) |  |
| [#27244](https://github.com/sonic-net/sonic-mgmt/pull/27244) | Fix multi-hop reboot log analyzer initialization | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#28104](https://github.com/sonic-net/sonic-mgmt/pull/28104) | [snappi]SRv6 snake test initial commits | hubogee | failed after our `/azp run` (2026-12-10) |  |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran | failed on current code (2026-12-10) | Author pushed a lint fix 12-10 19:37 (see re-evaluate); confirm the failure is on that head |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | amitpawar12 | failed after our `/azp run` (2026-12-10) | Same author as #27992, who correctly flagged the 12-09 infra outage |
| [#29590](https://github.com/sonic-net/sonic-mgmt/pull/29590) | Add bgp-evpn-mh-lacp-dtor topology for L3 EVPN multihoming (L3EvpnMH) | shiviprakash | failed on current code (2026-12-10) |  |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | jchanArista | failed on current code (2026-12-10) |  |

### Conflict pings (3)

| PR | Title | Author | Last CI | Note |
|----|-------|--------|---------|------|
| [#29319](https://github.com/sonic-net/sonic-mgmt/pull/29319) | Prevent unintended power API base collection in PDB tests | xwjiang-ms | 2026-12-10 (pending) | **Superseded by merged #28029** (as is #29318). Suggest asking the author to close both instead of a conflict ping |
| [#29352](https://github.com/sonic-net/sonic-mgmt/pull/29352) | Fix github issue #29220 | echuawu | 2026-11-30 (fail) | Author answered our CI notice 12-10 (see re-evaluate) |
| [#29483](https://github.com/sonic-net/sonic-mgmt/pull/29483) | [cSONiC] Support shared-prime BGP workflows | nhegde-microsoft | 2026-12-01 (pass) | |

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

**Infrastructure holds: 41** PRs with a CI failure whose build timeline is unavailable (build-infra problem); no author notice is planned until the pipeline recovers.

## Deep-review queue (not started)

121 eligible: 115 new plus 6 we reviewed before (listed first). "CI green" is the date of the last passing run in the dry run.

| PR | Title | Author | CI green (last run) | Note |
|----|-------|--------|---------------------|------|
| [#17940](https://github.com/sonic-net/sonic-mgmt/pull/17940) | [ansible]: Add generate hosts script | Pterosaur | 2026-12-11 | Re-review: we requested changes 06-16/07-10 at `74866cd`; head now `762f4b5` (07-31) |
| [#23283](https://github.com/sonic-net/sonic-mgmt/pull/23283) | test_qos_sai: prevent cascading failures after fixture error | darius-nexthop | 2026-12-11 | In [Your decisions](#pr-23283) (COI); CI green after our 12-10 `/azp run` |
| [#27040](https://github.com/sonic-net/sonic-mgmt/pull/27040) | [snappi][rocev2] TC3: DCQCN congestion control test for AI traffic | vikumarks | 2026-12-11 | Re-review: our 12-10 Request changes at `c539695`; author pushed `c7305f2` 12-11 |
| [#27207](https://github.com/sonic-net/sonic-mgmt/pull/27207) | [snappi][rocev2] TC4: Add RoCEv2 storage congestion data-plane test (PFC vs DCQCN) | vikumarks | 2026-12-11 | Re-review: our 12-10 Request changes at `a33f295`; author pushed `557639c` 12-11 |
| [#27819](https://github.com/sonic-net/sonic-mgmt/pull/27819) | [Test Plan]: Add test plan for BMC graceful shutdown | weiguo-nvidia | 2026-12-11 | Re-review: our 12-10 Request changes at `34d4f50`; author pushed `7d243d4` 12-11 |
| [#29669](https://github.com/sonic-net/sonic-mgmt/pull/29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao | 2026-12-10 | Re-review: our 12-10 Request changes at `51aaf72`; author pushed `0493d09` 12-10 |
| [#21243](https://github.com/sonic-net/sonic-mgmt/pull/21243) | Fix invalid_interval and invalid_password test cases in wol | veronica-arista | 2026-12-10 |  |
| [#21430](https://github.com/sonic-net/sonic-mgmt/pull/21430) | XFAIL few test cases in test_vrf.py::TestVrfDeletion having a known bug | peteranish | 2026-12-10 |  |
| [#21502](https://github.com/sonic-net/sonic-mgmt/pull/21502) | [AI - Snappi] FCS Error Handling Test | vikumarks | 2026-12-10 |  |
| [#21652](https://github.com/sonic-net/sonic-mgmt/pull/21652) | [arp] Cleanup leftover PTF IP in test_neighbor_mac to unbreak FDB MAC learning | Yogapriya-cisco | 2026-12-10 |  |
| [#22236](https://github.com/sonic-net/sonic-mgmt/pull/22236) | [Test Plan] [Smartswitch] Testplan for Smartswitch DPU Fastpath ICMP redirect feature | seveerap79 | 2026-12-10 |  |
| [#23103](https://github.com/sonic-net/sonic-mgmt/pull/23103) | [tests/everflow]: Fixed issue with Everflow on UpperSpine router | aakashtiwari2630-max | 2026-12-11 |  |
| [#23208](https://github.com/sonic-net/sonic-mgmt/pull/23208) | Fix VxLAN ECMP test cleanup and loganalyzer | rejithomas-arista | 2026-12-11 |  |
| [#23210](https://github.com/sonic-net/sonic-mgmt/pull/23210) | Wait for route programming after stress link flap test | rejithomas-arista | 2026-12-10 |  |
| [#23746](https://github.com/sonic-net/sonic-mgmt/pull/23746) | [snappi] New DWRR and WRED test cases | hubogee | 2026-12-10 |  |
| [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937) | Add test_techsupport_ssd_dump to check ssd.dump | fzjalfred | 2026-12-10 |  |
| [#24009](https://github.com/sonic-net/sonic-mgmt/pull/24009) | [tests/common]: Respect ansible_port in paramiko SSH connections | bhaishah | 2026-12-11 |  |
| [#24076](https://github.com/sonic-net/sonic-mgmt/pull/24076) | [test/lldp] Ignore transient BRCM FEC counter errors in LLDP flap tests | thisptr-sh | 2026-12-11 |  |
| [#24112](https://github.com/sonic-net/sonic-mgmt/pull/24112) | [upgrade_sonic][chassis]: reboot sup seperately | liamkearney-msft | 2026-12-11 |  |
| [#24331](https://github.com/sonic-net/sonic-mgmt/pull/24331) | [vrf] Support topologies with Ethernet links and no PortChannels | thisptr-sh | 2026-12-11 |  |
| [#24520](https://github.com/sonic-net/sonic-mgmt/pull/24520) | [Cisco] Fix watermark queue test for all ports | dcaugher | 2026-12-11 |  |
| [#24553](https://github.com/sonic-net/sonic-mgmt/pull/24553) | [Test gap] Verify flow counters increment with traffic in `test_route_flow_counter.py` | Javier-Tan | 2026-12-11 |  |
| [#24622](https://github.com/sonic-net/sonic-mgmt/pull/24622) | qos: use unfiltered port pool for qosParams in updateTestPortIdIp | XuChen-MSFT | 2026-12-11 |  |
| [#24656](https://github.com/sonic-net/sonic-mgmt/pull/24656) | Support range-based QUEUE config keys in qos_sai_base.py. | bchovva | 2026-12-11 |  |
| [#24842](https://github.com/sonic-net/sonic-mgmt/pull/24842) | Fix test_static_route_ecmp flaky failure due to async hardware forwarding after config ... | prhoskot | 2026-12-11 |  |
| [#24867](https://github.com/sonic-net/sonic-mgmt/pull/24867) | Check for dhcp-server before loading to config_db. | KarthikH1993 | 2026-12-11 |  |
| [#24996](https://github.com/sonic-net/sonic-mgmt/pull/24996) | [bgp] Wait for Zebra RIB convergence before asserting route counts in test_bgp_speaker | lipxu | 2026-12-11 |  |
| [#25162](https://github.com/sonic-net/sonic-mgmt/pull/25162) | Fix CRM ACL entry counter update | ytzur1 | 2026-12-11 |  |
| [#25171](https://github.com/sonic-net/sonic-mgmt/pull/25171) | bgp: fix test_bgp_vnet setup failure on topologies without a Vnet2 dynamic peer | nsoma26 | 2026-12-11 |  |
| [#25179](https://github.com/sonic-net/sonic-mgmt/pull/25179) | [HA][smartswitch] HA Add Stress/Scale Testing | AkeelAli | 2026-12-10 |  |
| [#25266](https://github.com/sonic-net/sonic-mgmt/pull/25266) | 25261: [EosHost] stale Ansible connection vars cause EOS auth failures and wrong VM in ... | KarthikH1993 | 2026-12-11 |  |
| [#25335](https://github.com/sonic-net/sonic-mgmt/pull/25335) | [Testplan]: Add ECN test plans for NUT testbed | r12f | 2026-12-10 |  |
| [#25367](https://github.com/sonic-net/sonic-mgmt/pull/25367) | [dns/static_dns]: Restart host rsyslog after teardown config_reload to clear stale imre... | sakshamkhurana21 | 2026-12-11 |  |
| [#25368](https://github.com/sonic-net/sonic-mgmt/pull/25368) | Fix edit of parameter skip_xcvrd_cmis_mgr for fanout | AntonHryshchuk | 2026-12-10 |  |
| [#25387](https://github.com/sonic-net/sonic-mgmt/pull/25387) | Fix test_bgp_speaker IPv6 nexthop ping6 failure due to NDP DAD race condition | prhoskot | 2026-12-11 |  |
| [#25461](https://github.com/sonic-net/sonic-mgmt/pull/25461) | [testplan] Add gNMI Telemetry Abstraction Layer test plan | thisptr-sh | 2026-12-10 |  |
| [#25464](https://github.com/sonic-net/sonic-mgmt/pull/25464) | [docs/snappi]: Add design for reusable Snappi stress test DUT-side telemetry | thisptr-sh | 2026-12-10 |  |
| [#25514](https://github.com/sonic-net/sonic-mgmt/pull/25514) | [tacacs]: Fix ssh_run_command hang on large Paramiko SSH output | Verma-Anukul | 2026-12-11 |  |
| [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591) | [memory utilization] Add SN6600 t0 and t1 HWSKUs to memory utilization dependence | AntonHryshchuk | 2026-12-11 |  |
| [#25696](https://github.com/sonic-net/sonic-mgmt/pull/25696) | pc/test_lag_2.py: Fix LACP rate timing race condition | bingwang-ms | 2026-12-11 |  |
| [#25718](https://github.com/sonic-net/sonic-mgmt/pull/25718) | Handle unsupported PFCWD stop GCU operations | xwjiang-ms | 2026-12-11 |  |
| [#25719](https://github.com/sonic-net/sonic-mgmt/pull/25719) | [pfcwd] Avoid EOS fanout shell for PFC storm hwsku lookup | xwjiang-ms | 2026-12-11 |  |
| [#25720](https://github.com/sonic-net/sonic-mgmt/pull/25720) | Fix test_service_warm_restart test hang on real hardware | rminnikanti | 2026-12-11 |  |
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server creation in mgmtIpv6Only setups | vitor-arista | 2026-12-11 |  |
| [#25896](https://github.com/sonic-net/sonic-mgmt/pull/25896) | [acl] Add tests for the POLICER_ACTION ACL rule action | AnantKishorSharma | 2026-12-11 |  |
| [#25914](https://github.com/sonic-net/sonic-mgmt/pull/25914) | Adding support to Delta PSU 322285 in test_sensors | gshemesh2 | 2026-12-11 |  |
| [#26099](https://github.com/sonic-net/sonic-mgmt/pull/26099) | [acl/tc]: Add SET_TC (TC_ACTION) ACL rule action tests | AnantKishorSharma | 2026-12-11 |  |
| [#26158](https://github.com/sonic-net/sonic-mgmt/pull/26158) | [bgp]: Move ping neighbor skip to conditional mark | StormLiangMS | 2026-12-11 |  |
| [#26320](https://github.com/sonic-net/sonic-mgmt/pull/26320) | Fix golden config reload on MX topology | xwjiang-ms | 2026-12-11 |  |
| [#26337](https://github.com/sonic-net/sonic-mgmt/pull/26337) | Add SRM test plan | akumarko | 2026-12-10 |  |
| [#26374](https://github.com/sonic-net/sonic-mgmt/pull/26374) | [SmartSwitch] Prevent false memory utilization failures on SmartSwitch techsupport tests | rameshraghupathy | 2026-12-11 |  |
| [#26382](https://github.com/sonic-net/sonic-mgmt/pull/26382) | [doc] HLD: GoBGP-based PTF route-injection speaker | deepak-singhal0408 | 2026-12-10 |  |
| [#26478](https://github.com/sonic-net/sonic-mgmt/pull/26478) | [dhcp_server][test] Verify grouped process alerts after CACL rebuild | Xichen96 | 2026-12-11 |  |
| [#26525](https://github.com/sonic-net/sonic-mgmt/pull/26525) | [dhcp_relay]: Model external and internal relay readiness | Xichen96 | 2026-12-11 |  |
| [#26562](https://github.com/sonic-net/sonic-mgmt/pull/26562) | [pc] Skip higher LAG ID test before PTF setup | xwjiang-ms | 2026-12-11 |  |
| [#26621](https://github.com/sonic-net/sonic-mgmt/pull/26621) | Fix pfc watchdog wrong configuration on cacl test on lossy only skus | AharonMalkin | 2026-12-11 |  |
| [#26699](https://github.com/sonic-net/sonic-mgmt/pull/26699) | Fix asymmetric lower-bound margin for wm_pg_shared_lossy on SPC4 and later | AharonMalkin | 2026-12-11 |  |
| [#26702](https://github.com/sonic-net/sonic-mgmt/pull/26702) | Fixing `SSLV3_ALERT_CERTIFICATE_EXPIRED` error happening during restapi tests | mramezani95 | 2026-12-11 |  |
| [#26734](https://github.com/sonic-net/sonic-mgmt/pull/26734) | [platform_api] add supervisor readiness check before waiting for port | rotem-zahavi-NV | 2026-12-11 |  |
| [#26752](https://github.com/sonic-net/sonic-mgmt/pull/26752) | docs: add BGP EVPN multihoming Octans test plan for dTor | shiviprakash | 2026-12-10 | pbrisset left 6 open inline threads 12-10 (see re-evaluate) |
| [#26758](https://github.com/sonic-net/sonic-mgmt/pull/26758) | Add VIAVI sonic-mgmt docker container solution | xhe-viavi | 2026-12-10 |  |
| [#26785](https://github.com/sonic-net/sonic-mgmt/pull/26785) | Ignore benign omrelp connection error in syslog tests | xwjiang-ms | 2026-12-11 |  |
| [#26787](https://github.com/sonic-net/sonic-mgmt/pull/26787) | Wait for sensord restart after supervisorctl | xwjiang-ms | 2026-12-11 |  |
| [#26788](https://github.com/sonic-net/sonic-mgmt/pull/26788) | [dualtor_io] Improve reboot disruption sampling | xwjiang-ms | 2026-12-11 |  |
| [#26789](https://github.com/sonic-net/sonic-mgmt/pull/26789) | Skip reboot blocking-mode test on SmartSwitch | xwjiang-ms | 2026-12-11 |  |
| [#26808](https://github.com/sonic-net/sonic-mgmt/pull/26808) | [route] Skip IPv4 static route config-reload test on IPv6-only topology | yxieca | 2026-12-11 |  |
| [#26829](https://github.com/sonic-net/sonic-mgmt/pull/26829) | spytest/tgen: Add VIAVI TestCenter Lab Server mode and multi-chassis support | xhe-viavi | 2026-12-10 |  |
| [#26856](https://github.com/sonic-net/sonic-mgmt/pull/26856) | [bgp] Restart PTF ExaBGP after DUT reboot in bgp suppress-fib test | bdfriedman | 2026-12-11 |  |
| [#26871](https://github.com/sonic-net/sonic-mgmt/pull/26871) | [bgp] Restore CONFIG_DB on failed setup in test_bgp_router_id | sakshamkhurana21 | 2026-12-11 |  |
| [#26889](https://github.com/sonic-net/sonic-mgmt/pull/26889) | [snappi] Match traffic generator link training to each DUT port | YatishSVC | 2026-12-11 |  |
| [#26923](https://github.com/sonic-net/sonic-mgmt/pull/26923) | [bgp]: Reset service start-rate counter before restart | srajarajendran | 2026-12-10 |  |
| [#26930](https://github.com/sonic-net/sonic-mgmt/pull/26930) | test_intf_fec: Add support for platform x86_64-nokia_ixr7220_h6_128-r0 | bingwang-ms | 2026-12-11 |  |
| [#26951](https://github.com/sonic-net/sonic-mgmt/pull/26951) | Fix AnsibleHostBase: set self.hostname first so real host-construction errors are not m... | xwjiang-ms | 2026-12-11 |  |
| [#26961](https://github.com/sonic-net/sonic-mgmt/pull/26961) | [drop_packets] Poll ACL drop counter instead of single fixed-interval read | YatishSVC | 2026-12-11 |  |
| [#27010](https://github.com/sonic-net/sonic-mgmt/pull/27010) | Use exact match in get_program_info to prevent false positives | nsoma26 | 2026-12-10 |  |
| [#27014](https://github.com/sonic-net/sonic-mgmt/pull/27014) | [vrf] Account for VRF\|default row in CONFIG_DB | nsoma26 | 2026-12-11 |  |
| [#27084](https://github.com/sonic-net/sonic-mgmt/pull/27084) | Fix YANG validation empty patch input | xwjiang-ms | 2026-12-11 |  |
| [#27098](https://github.com/sonic-net/sonic-mgmt/pull/27098) | [generic_config_updater] Ignore expected empty BGP prefix log | xwjiang-ms | 2026-12-11 |  |
| [#27114](https://github.com/sonic-net/sonic-mgmt/pull/27114) | [hash_test] Increase sporadic-loss retry from 2 to 3 for NVGRE/VxLAN hash tests | gshemesh2 | 2026-12-11 |  |
| [#27115](https://github.com/sonic-net/sonic-mgmt/pull/27115) | [dhcp_relay]: Wait for IPv6 relay readiness with uplinks down | Xichen96 | 2026-12-11 |  |
| [#27116](https://github.com/sonic-net/sonic-mgmt/pull/27116) | [dhcp_relay]: Restore IPv6 relay test state after failures | Xichen96 | 2026-12-11 |  |
| [#27121](https://github.com/sonic-net/sonic-mgmt/pull/27121) | [memory_utilization]: Skip absent containers/daemons quietly instead of warning | vvolam | 2026-12-11 |  |
| [#27145](https://github.com/sonic-net/sonic-mgmt/pull/27145) | [smartswitch]: Revalidate cached DPU NAT state | StormLiangMS | 2026-12-11 |  |
| [#27152](https://github.com/sonic-net/sonic-mgmt/pull/27152) | [tests/bgp] Set VNET VXLAN ttl_mode=pipe for Cisco-8000 platforms | mike-dubrovsky | 2026-12-11 |  |
| [#27184](https://github.com/sonic-net/sonic-mgmt/pull/27184) | [bgp] Cache EosHost.is_multiagent to avoid cEOS mgmt-SSH storm during BGP session flaps | YatishSVC | 2026-12-11 |  |
| [#27187](https://github.com/sonic-net/sonic-mgmt/pull/27187) | Fix TACACS authorization denial message check | xwjiang-ms | 2026-12-11 |  |
| [#27203](https://github.com/sonic-net/sonic-mgmt/pull/27203) | [snappi]: HLD for test to measure impact of PFCWD timers and route programming | amitpawar12 | 2026-12-10 |  |
| [#27214](https://github.com/sonic-net/sonic-mgmt/pull/27214) | [docs] Add EVPN VXLAN single-homing test plan | rraguraj | 2026-12-10 |  |
| [#27252](https://github.com/sonic-net/sonic-mgmt/pull/27252) | Skip srv6/test_srv6_static_config.py on Marvell Teralynx (SRv6 not supported) | NAVINAAAA | 2026-12-11 |  |
| [#27253](https://github.com/sonic-net/sonic-mgmt/pull/27253) | [bgp] Exclude supervisor no-op DUTs from prefix_list tests | xwjiang-ms | 2026-12-11 |  |
| [#27254](https://github.com/sonic-net/sonic-mgmt/pull/27254) | [route] Disable loganalyzer for basic static route tests | xwjiang-ms | 2026-12-11 |  |
| [#27277](https://github.com/sonic-net/sonic-mgmt/pull/27277) | [smartswitch] Add t1-d96u4 topology and Mellanox-SN4280-O4X96 HWSKU | fzjalfred | 2026-12-11 |  |
| [#27298](https://github.com/sonic-net/sonic-mgmt/pull/27298) | tests/autorestart: improve test_supervisor_listener_syslog_reconnects robustness | xq9mend | 2026-12-11 |  |
| [#27312](https://github.com/sonic-net/sonic-mgmt/pull/27312) | Fix GCU test_dhcp_relay transient orchagent errors in loganalyzer | Bharath-cisco | 2026-12-11 |  |
| [#27321](https://github.com/sonic-net/sonic-mgmt/pull/27321) | [copp] Fix libssl-dev install conflict with FIPS libssl3t64 on trixie | AntonHryshchuk | 2026-12-11 |  |
| [#27338](https://github.com/sonic-net/sonic-mgmt/pull/27338) | [vxlan] Skip v4-outer encap types for test_vxlan_ecmp and test_vxlan_crm on v6-only topos | AntonHryshchuk | 2026-12-11 |  |
| [#27373](https://github.com/sonic-net/sonic-mgmt/pull/27373) | [secure_boot]: Test unsigned kernel module rejection | elybarneams | 2026-12-11 |  |
| [#27437](https://github.com/sonic-net/sonic-mgmt/pull/27437) | [snmp] Skip recirculation RIF in error/discard interface selection | YatishSVC | 2026-12-11 |  |
| [#27443](https://github.com/sonic-net/sonic-mgmt/pull/27443) | BGP Unnumbered (peer-group) Test Plan | sravan0211-ux | 2026-12-10 |  |
| [#27496](https://github.com/sonic-net/sonic-mgmt/pull/27496) | Display bgp counters along with PTF capture for better debugging in case of failure | DeekshaBhandary | 2026-12-11 |  |
| [#27571](https://github.com/sonic-net/sonic-mgmt/pull/27571) | [snmp] Validate error/discard counters on member ports for PortChannel RIF | YatishSVC | 2026-12-11 |  |
| [#27664](https://github.com/sonic-net/sonic-mgmt/pull/27664) | Fix snappi ICMP test fixture import | xwjiang-ms | 2026-12-11 |  |
| [#27705](https://github.com/sonic-net/sonic-mgmt/pull/27705) | Fix autostate CMIS loganalyzer ignore | xwjiang-ms | 2026-12-11 |  |
| [#27731](https://github.com/sonic-net/sonic-mgmt/pull/27731) | [conditional_mark]: Skip saitests folder for BMC as they are unit tests | ediwibowo-msft | 2026-12-10 |  |
| [#28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu | 2026-12-10 |  |
| [#28215](https://github.com/sonic-net/sonic-mgmt/pull/28215) | Adding tests for transceiver link behavior | Sutter-Pinewave | 2026-12-10 |  |
| [#28405](https://github.com/sonic-net/sonic-mgmt/pull/28405) | [snappi][rocev2] TC6: Add RoCEv2 QP/rank fairness under DCQCN data-plane test | vikumarks | 2026-12-10 | We retracted a wrong CI-fail notice here on 12-10 |
| [#28426](https://github.com/sonic-net/sonic-mgmt/pull/28426) | [TestbedProcessing] Generate sonic_lab_pdu_links.csv and lab.yml from testbed-new.yaml | eyakubch | 2026-12-10 |  |
| [#28675](https://github.com/sonic-net/sonic-mgmt/pull/28675) | [snappi][rocev2] TC10: Link failover / recovery on a leaf-spine | vikumarks | 2026-12-11 | Author answered vmittal-msft's 5 findings 12-11 (see re-evaluate) |
| [#28865](https://github.com/sonic-net/sonic-mgmt/pull/28865) | [conditional_mark] Remove stale vs t2 skip for non-existent gnmi/test_fr.py | YatishSVC | 2026-12-10 |  |
| [#28879](https://github.com/sonic-net/sonic-mgmt/pull/28879) | Add dummy Azure Pipelines marker | mssonicbld | 2026-12-10 |  |
| [#28955](https://github.com/sonic-net/sonic-mgmt/pull/28955) | [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps | wsycqyz | 2026-12-10 |  |
| [#29094](https://github.com/sonic-net/sonic-mgmt/pull/29094) | [evpn-mh]: Add bridge-port protection test plan | prabhataravind | 2026-12-10 |  |
| [#29500](https://github.com/sonic-net/sonic-mgmt/pull/29500) | [platform_tests]: Restrict BMC API tests to BMC topology | ediwibowo-msft | 2026-12-10 |  |
| [#29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) | [transceiver] Add VDM Adv TC1 and S1 tests | pnakka28 | 2026-12-10 | az-pz re-approved 12-11 (see re-evaluate) |
| [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797) | [wred] Clean up SRv6 static route after each test case | xixuej | 2026-12-10 |  |
| [#29800](https://github.com/sonic-net/sonic-mgmt/pull/29800) | [memory_utilization] Raise monit memory_usage high threshold for Mellanox SN3800 | Pterosaur | 2026-12-10 |  |
| [#29801](https://github.com/sonic-net/sonic-mgmt/pull/29801) | [route]: Check staticroutebfd with a blackhole-only static route | yyynini | 2026-12-10 |  |
| [#29810](https://github.com/sonic-net/sonic-mgmt/pull/29810) | [Dualtor] Mark icmp_offload snappi test for tgen topo only | harjotsinghpawra | 2026-12-10 |  |
| [#29836](https://github.com/sonic-net/sonic-mgmt/pull/29836) | [ci/impacted_area]: Estimate new scripts' running time from other checkers | lolyu | 2026-12-10 |  |
| [#29850](https://github.com/sonic-net/sonic-mgmt/pull/29850) | [transceiver]: Verify boot-scoped CMIS startup adoption | az-pz | 2026-12-11 |  |

---

## Briefs

_Same order as the [Your decisions](#your-decisions) table, for the 19 rows still open. Every Approve PR below has a non-blocking brb Comment review (round 1) posted on 2026-12-10. Merged PRs' briefs are dropped; see git history._

<a id="pr-29573"></a>

### [PR #29573](https://github.com/sonic-net/sonic-mgmt/pull/29573) — [GCU] Skip Redfish CACL checkpoint setup on non-BMC DUTs
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** The skip mirrors the BMC gate already in the test body, so the set of skipped runs is unchanged. Not skip-to-green.
- **Type / complexity:** Bug fix (test applicability) / Low, 1 file, +7/-1.
- **Summary:** `setup_env` in `generic_config_updater/test_cacl.py` skips `test_cacl_redfish_feature_gating` on non-BMC DUTs before taking a checkpoint, avoiding a pointless checkpoint/rollback that exposed a flaky teardown read.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none seen. **Linked issues:** none.
- **CI runs the test?** Yes. KVM DUTs are non-BMC, so CI runs exactly the new branch; all checks green.
- **Posted (non-blocking):** the same flaky teardown still hits every other case: the CACL-table read after rollback has no `wait_until`, and `get_cacl_tables` ignores `show acl table` failures. Follow-up PR.

[↑ back to your decisions](#your-decisions)

<a id="pr-29580"></a>

### [PR #29580](https://github.com/sonic-net/sonic-mgmt/pull/29580) — Make IPv6 subnet decap route setup idempotent
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, strictly-better one-liner, demonstrated with a seeded stale route.
- **Type / complexity:** Bug fix (fixture robustness) / Low, 1 file, +1/-1.
- **Summary:** `setup_IPv6_SLB_connection` in `decap/test_subnet_decap.py` uses `ip -6 route replace` instead of `add`, so a stale /128 no longer fails with "File exists".
- **Reviews:** none. **Matches description:** Yes ("idempotent" slightly overstated). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t0, dualtor, t1-lag; `impacted-area-kvmtest-t0` green at head).
- **Posted (non-blocking):** the IPv4 twin (`:307`) has the same `route add` collision; the neighbouring `addr add` / `neigh add` and the missing `try/finally` can still leak state.

[↑ back to your decisions](#your-decisions)

<a id="pr-29585"></a>

### [PR #29585](https://github.com/sonic-net/sonic-mgmt/pull/29585) — [acl] Wait for ARP responder readiness
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, CI-exercised fix for a real startup race, reusing the merged #29340 readiness marker.
- **Type / complexity:** Bug fix (test flake) / Low, 1 fixture, +32/-25.
- **Summary:** `populate_vlan_arp_entries` in `acl/test_acl.py` starts `arp_responder` with `--ready-file`, waits up to 60 s for the marker before pinging, and moves teardown into `finally`.
- **Reviews:** none. **Matches description:** Yes, except the stale-state cleanup claim (see nit). **Conflicts / dups:** none (#29570 is the separate drop-counter variant). **Linked issues:** "Related: #29569" (closed); nothing closes.
- **CI runs the test?** Yes (t0, t1-lag, t0-vpp, t1-lag-vpp; traffic runs on t0-vpp).
- **Posted (nit):** `ptfhost.copy` / `ptfhost.template` (`:722-728`) sit before the `try:`, so a failure there skips the cleanup.

[↑ back to your decisions](#your-decisions)

<a id="pr-29772"></a>

### [PR #29772](https://github.com/sonic-net/sonic-mgmt/pull/29772) — [gcu] Enable Monit refresh for BGP listener tests
- **Author / affiliation / trust:** zypgithub / NVIDIA / High
- **➡ Recommendation:** **Approve.** Two-line opt-in with precedent in six other modules.
- **Type / complexity:** Test-infra improvement / Low, 2 files, +2/-0.
- **Summary:** Adds `pytest.mark.enable_monit_refresh` to `generic_config_updater/test_bgpl.py` and registers the marker in `pytest.ini` (which also silences the unknown-mark warning for the six existing users).
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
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
- **CI runs the test?** Yes, including `impacted-area-kvmtest-multi-asic-t1` (17 pass / 7 skip / 0 fail).
- **Posted (non-blocking):** migrate_dns cases 01/04 use a flat golden config, not the namespaced multi-ASIC format; restore should use `range(num_asics())`; drop the Copilot trailer.
- **Note:** `test_dns_resolv_conf` is `topology("any")`, so it will now reload physical multi-ASIC T2 linecards that used to skip. 202511 backport is for release managers.

[↑ back to your decisions](#your-decisions)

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

[↑ back to your decisions](#your-decisions)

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

[↑ back to your decisions](#your-decisions)

<a id="pr-29582"></a>

### [PR #29582](https://github.com/sonic-net/sonic-mgmt/pull/29582) — Fix orchagent logrotate neighbor cleanup
- **Author / affiliation / trust:** mssonicbld (Elastictest AI worker) / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Root cause confirmed against stock iproute2; removes a setup error without touching the assertion.
- **Type / complexity:** Bug fix (setup robustness) / Low, 1 file, +4/-1.
- **Summary:** `orch_logrotate_setup` in `syslog/test_logrotate.py` flushes the fake neighbor with `nud all` (a plain flush skips PERMANENT entries) and runs it in the `asic<N>` namespace on multi-ASIC.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. Single-ASIC path runs in t0/t1-lag (green) and the author ran a seeded A/B 5/5. The multi-ASIC line is unconfirmed in CI but copies the form used two lines later.
- **Posted (nit):** multi-ASIC branch hasn't run in CI.

[↑ back to your decisions](#your-decisions)

<a id="pr-29786"></a>

### [PR #29786](https://github.com/sonic-net/sonic-mgmt/pull/29786) — [crm] Move test_crm_nexthop_group routes off neighbor IPs
- **Author / affiliation / trust:** isiddeeq-cisco / Cisco / High
- **➡ Recommendation:** **Approve.** Trivial, symmetric fix; assertions unchanged.
- **Type / complexity:** Bug fix (test side) / Low, 1 file, +2/-2.
- **Summary:** `configure_nexthop_groups` in `crm/test_crm.py` puts the /32 routes on `3.x.y.z` instead of the neighbor's own `2.x.y.z`, avoiding the cisco-8000 route/neighbor key collision.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. KVM covers the templates; the cisco-8000 collision is covered by the author's before/after (2 failed + 5 errors → 5 passed).
- **Posted (nit):** `Signed-off-by` carries the GitHub handle, not a full name.

[↑ back to your decisions](#your-decisions)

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

[↑ back to your decisions](#your-decisions)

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

[↑ back to your decisions](#your-decisions)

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
- **Since 12-10:** now also labelled `Qualified-approval`; with `automerge` it can merge without further action.

[↑ back to your decisions](#your-decisions)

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
- **Since 12-10:** weiguo-nvidia replied 12-11 that the PR description now shows a pass on NVIDIA SN5640 at the current revision (all 68 counter series). This answers the Minor above; the TAM mode used is not stated.

[↑ back to your decisions](#your-decisions)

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
- **Since 12-10 (head moved):** we reviewed `b50f043`; head is now `72acd60` (12-11 02:12). lolyu says every item is addressed: #29827 linked (needed together only on active-standby dualtor), `_find_range_queue_scheduler()` fallback for range-keyed queues, queue key built once (one-line merge with #29603), per-queue restore that doesn't mask failures. Still no `test_pg_shared_watermark` HW run. Copilot: "approval recommended". The recommendation stands pending a look at the delta.

[↑ back to your decisions](#your-decisions)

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
- **Before merging:** it documents files that exist only in unmerged #29067. An EVPN SME glance would help, given an Unproven author.

[↑ back to your decisions](#your-decisions)

<a id="pr-23283"></a>

### [PR #23283](https://github.com/sonic-net/sonic-mgmt/pull/23283) — test_qos_sai: prevent cascading failures after fixture error
- **Author / affiliation / trust:** darius-nexthop / NextHop (our company, COI) / Medium
- **➡ Recommendation:** **Get another opinion (COI).** A cross-company approver is required regardless of code quality. Defer to the MSFT reviewers.
- **Type / complexity:** Bug fix (test-infra reliability) / Low-Med, now 4 files, +146/-0 (shared `tests/qos/conftest.py` hooks plus a unit test).
- **Summary:** When `testParameter` setup fails, later tests in that parameter set now report **XFAIL** (changed from SKIP in July to answer the triage concern) instead of ~130 ERRORs; the seed still ERRORs. Fixes #23282.
- **State (refreshed 2026-12-10):** still `CHANGES_REQUESTED` from StormLiangMS (renewed 2026-10-12). The author answered on 11-03 (XFAIL parsing fixed by rebase, intentional skips excluded, backport requests dropped) and replied to ZhaohuiS's inline thread and to rraghav-cisco's class-fixture question. No reviewer has responded since. We posted `/azp run` today (CI running).
- **CI runs the test?** Partial. The hooks fire only on a real fixture setup failure, which doesn't happen on VS.
- **Ask:** StormLiangMS / ZhaohuiS to re-review and dismiss or renew; no request from us.
- **Since 12-10:** CI is green after our `/azp run`, so the dry run lists it as deep-review eligible. No reviewer reply; head unchanged at `f1c9774` (11-03).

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
