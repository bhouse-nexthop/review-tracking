# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief below; the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post an approval until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Statistics](#statistics) · [Your decisions](#your-decisions) 2 (Approve 2) · [Approved, not merged yet](#approved-not-merged-yet) 18 · [People responded](#people-responded) 9 · [Escalations](#escalations) 8 · [Research](#research-on-your-request) 3

## Statistics

Our queue: open PRs with a review requested from us, the `triage-Nexthop` label, or a review by us. Each PR counts once, in its first matching state, so the rows add up to the queue.

| State | PRs |
|---|---:|
| In the merge queue | 5 |
| Approved by us, merge held | 13 |
| Our latest review is a comment | 12 |
| Changes requested by us | 231 |
| Ready for review | 79 |
| CI running, not reviewed | 42 |
| CI failing, not reviewed | 198 |
| No CI run, not reviewed | 87 |
| Merge conflict, not reviewed | 4 |
| Draft, not reviewed | 137 |
| **In our queue** | **808** |

Our actions on open PRs (a PR can have several):

| Action | Open PRs |
|---|---:|
| Deep-reviewed | 251 |
| `/azp run` posted | 328 |
| CI-fail notice | 66 |
| Conflict ping | 192 |
| CI infra hold | 45 |
| CLA-sign ask | 15 |
| Participant ask | 8 |

Merged by us, all time: **72**.

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review and waits on your "approve #N". Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#29578](#pr-29578) | Increase maximum message sizes for the gNMI server | vitor-arista / Arista / High | Partial (+ HW, author) | **Approve, hold the merge** until sonic-buildimage#31155 (open) lands | donghaolicd and davidm-arista approved; GitHub shows Approved and mergeable. ronan-nexthop commented and hasn't approved. Has the `automerge` label |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | Our comment asks for FPM coverage and which image produced the results; no reply. Companion #29067 fails DCO. No other reviews |

## Approved, not merged yet

bhouse-nexthop has approved each of these at its current head. The merge queue holds #28885, #28886, #28887 and #28888. Auto-merge is off on all of them.

**Waiting on named participants** (our rule needs these participants first; none has replied):
- [#29669](https://github.com/sonic-net/sonic-mgmt/pull/29669): t0-vpp runs packet_trimming and test_cacl_application. The conflict-resolution push dismissed every approval; the diff is unchanged. aaronber0614 hasn't re-approved; asked 12-15. dypet re-approved. GitHub shows it clean.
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
- [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328): BGP withdrawal tests for a static route whose interface goes down. kvmtest t0 and t0-vpp are still running at head. Low-trust author: needs a cross-company approval.
- [#28885](https://github.com/sonic-net/sonic-mgmt/pull/28885): remove the vs t2 skip for gnmi/test_gnmi_appldb.py. Chassis; Brad's override lets us merge it (Rule 11 waived); in the merge queue awaiting checks.
- [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886): remove the vs t2 skip for gnmi/test_gnoi_file.py. Chassis; Brad's override lets us merge it (Rule 11 waived); in the merge queue awaiting checks.
- [#28887](https://github.com/sonic-net/sonic-mgmt/pull/28887): remove the vs t2 skip for gnmi/test_gnoi_os.py. Chassis; Brad's override lets us merge it (Rule 11 waived); in the merge queue awaiting checks.
- [#28888](https://github.com/sonic-net/sonic-mgmt/pull/28888): remove the vs t2 skip for gnmi/test_gnoi_system.py. Chassis; Brad's override lets us merge it (Rule 11 waived); queued.
- [#28882](https://github.com/sonic-net/sonic-mgmt/pull/28882): remove the vs t2 skip for gnmi/test_gnmi_countersdb.py. Chassis; Brad's override lets us merge it (Rule 11 waived). The merge queue dropped it when its checks timed out; GitHub shows it clean now.
- [#25058](https://github.com/sonic-net/sonic-mgmt/pull/25058): HA `get_pending_operation_id()` made atomic. SmartSwitch (Rule 11b): we approve only; the SmartSwitch maintainers merge. zjswhhh approved.

**Approved, nothing queued:**
- [#28397](https://github.com/sonic-net/sonic-mgmt/pull/28397): docs drop `ACL_ACTION|FLOW_OP` from switch_capabilities_facts. NextHop author (spandan-nexthop); Bojun-Feng and bpar9 approved. GitHub shows it clean. It has no ledger record and is outside the sweep's scope.

## People responded

A person other than us or a bot responded after our hand-off and we haven't acted on it. Responses that are only an `/azp run` are left out.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca's AI review lists blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). The author has been silent since 2025-08-05. Conflicting | Close (also on the [escalation list](#escalations)) |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author): "It would have really helped if you had not waited _ten months_." Not rebased; conflicting | A short human reply is your call |
| [#20430](https://github.com/sonic-net/sonic-mgmt/pull/20430) | Changes added not to overlap static MAC with dynamic MAC address | vrajeshe: no longer relevant; #21506 already fixes it, so close this one. vivekverma-arista approved | Close (your call) |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408: database autorestart won't be supported, so the change isn't needed; asked the author to close. CI fails | Close |
| [#27466](https://github.com/sonic-net/sonic-mgmt/pull/27466) | [bgp] Get LLDP neighbor by nbrhosts membership | wenyiz2021 (author) points at `lldp/test_lldp_syncd.py`, which reads LLDP entries from APPL_DB, as another way to do it | Reply on the approach |
| [#27941](https://github.com/sonic-net/sonic-mgmt/pull/27941) | Handle residual MACsec traffic rate when checking flow stop | dlanov (author): #28329 covers most of this. Asks whether to narrow this PR to the empty-flow-rows case or close it and open a focused PR | Reply: narrow or close |
| [#28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu (author) asks for a better idea than updating the skip condition for every new platform | Reply with a suggestion |
| [#28988](https://github.com/sonic-net/sonic-mgmt/pull/28988) | Add PTF as NTP server always | saiarcot895 (author): no matching physical or multi-server testbed; the rest comes in a follow-up PR | Decide whether to accept without hardware evidence |
| [#29579](https://github.com/sonic-net/sonic-mgmt/pull/29579) | [gnmi] Raise pygnmi receive limit for full COUNTERS_DB responses | aftabarista (author): xwjiang-ms hasn't answered about #28401, so he is going ahead with this PR; he answered our items and matches the 8 MiB server limit from sonic-buildimage#31155. vitor-arista approved | Decide between this and #28401 |

## Escalations

Conflicting for over 14 days after our ping. "Last author activity" is the author's latest commit, comment or review.

| PR | Title | Author | Last author activity | Suggestion |
|----|-------|--------|----------------------|------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | honllum | 2025-08-05 | Close: yxieca's blocking review unanswered. Also in [People responded](#people-responded) |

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
