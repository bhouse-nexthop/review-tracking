# Review findings — sonic-net/sonic-mgmt

This page lists the sonic-net/sonic-mgmt PRs that are waiting on Brad, as they stand now. PRs waiting on an author or another party are not listed. Each decision row links to its brief below; the full reasoning is in that PR's `synthesis.md`. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing). _"Approve" is internal decision support. We never post an approval until Brad says "approve #N"._ History lives in `actions.jsonl` and git.

**Tally:** [Statistics](#statistics) · [Your decisions](#your-decisions) 6 (Approve 5, Reject 1) · [Approved, not merged yet](#approved-not-merged-yet) 9 · [People responded](#people-responded) 27 · [Escalations](#escalations) 7 · [Research](#research-on-your-request) 3

## Statistics

Our queue: open PRs with a review requested from us, the `triage-Nexthop` label, or a review by us. Each PR counts once, in its first matching state, so the rows add up to the queue.

| State | PRs |
|---|---:|
| In the merge queue | 0 |
| Approved by us, merge held | 10 |
| Our latest review is a comment | 18 |
| Changes requested by us | 248 |
| Ready for review | 24 |
| CI running, not reviewed | 45 |
| CI failing, not reviewed | 143 |
| No CI run, not reviewed | 0 |
| Merge conflict, not reviewed | 179 |
| Draft, not reviewed | 137 |
| **In our queue** | **804** |

Our actions on open PRs (a PR can have several):

| Action | Open PRs |
|---|---:|
| Deep-reviewed | 266 |
| `/azp run` posted | 333 |
| CI-fail notice | 120 |
| Conflict ping | 203 |
| CI infra hold | 47 |
| CLA-sign ask | 14 |
| Participant ask | 6 |

Merged by us, all time: **75**.

## Your decisions

"Our review" is the brb review on GitHub. An Approve verdict is posted as a Comment review and waits on your "approve #N". Unless a row says otherwise, the head is the one we reviewed and CI is green. [chassis] marks a chassis PR: review only, never merge (Rule 11).

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|-------|
| [#13040](#pr-13040) | Create CPU_Punt_Path_Qos_Test_plan.md Testplan and add to /sdn_tests/testplans | saiilla / Google / Medium | N-A (doc) | **Approve** | Our comment lists three doc items; no reply. No other reviews. Azure reports neutral (doc only) |
| [#13149](#pr-13149) | Stress latency test plan | saiilla / Google / Medium | N-A (doc) | **Approve** | ayelrod (maintainer) approved at head. Pre-commit still flags trailing whitespace. Our comment lists four doc items; no reply |
| [#21388](#pr-21388) | Add port speed change test plan | okaravasi / Nokia / High | N-A (doc) | **Approve** | yxieca's review is dismissed, not approved, so the participant gate is open. Our comment lists four doc items; no reply. PR body is the empty template |
| [#27858](#pr-27858) | [chassis] Skip fan and PSU platform tests on SN6600_LD | ytzur1 / NVIDIA / High | N-A (skip entries; vendor's own HW) | **Approve** | illia-kotvitskyi and Pterosaur approved at head. The `chassis` label is on a fixed-form switch; merging needs your `--not-chassis` |
| [#29578](#pr-29578) | Increase maximum message sizes for the gNMI server | vitor-arista / Arista / High | Partial (+ HW, author) | **Approve, hold the merge** until sonic-buildimage#31155 (open) lands | donghaolicd and davidm-arista approved; GitHub shows Approved and mergeable. ronan-nexthop commented and hasn't approved. Has the `automerge` label |
| [#12278](#pr-12278) | Correcting a small typo in README.md doc | sammy3110 / Celestica / Unproven | N-A (doc) | **Reject**: the same fix is already on master | Our comment says it's superseded; no reply. Closing is your call |

## Approved, not merged yet

bhouse-nexthop has approved each of these at its current head. None is in the merge queue.

**Waiting on named participants** (our rule needs these participants first; none has replied):
- [#23937](https://github.com/sonic-net/sonic-mgmt/pull/23937): techsupport test checks `ssd.dump`. yxieca, liat-grozovik and dprital took part and haven't approved; asked 12-15. nhe-NV approved. GitHub shows it clean.
- [#25591](https://github.com/sonic-net/sonic-mgmt/pull/25591): SN6600 t0/t1 HWSKUs in the memory-utilization map. AharonMalkin (approval dismissed) and dprital haven't approved; asked 12-15. illia-kotvitskyi approved at an older head. **It also conflicts with master.**
- [#29797](https://github.com/sonic-net/sonic-mgmt/pull/29797): wred tests clean up the SRv6 static route after each case (fixes #29796). AharonMalkin and rawal01 had their approvals dismissed by a later push and haven't re-approved; asked 12-15. mramezani95 and nhe-NV approved at head. GitHub shows it clean.
- [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822): fresh Monit memory sample after CONFIG_DB restore. StormLiangMS posted AI-review findings and hasn't approved; asked 12-15. GitHub shows it clean.
- [#25514](https://github.com/sonic-net/sonic-mgmt/pull/25514): tacacs `ssh_run_command` hang on large Paramiko output. yxieca dismissed his change request and hasn't approved; asked 12-15. GitHub shows it clean.
- [#29269](https://github.com/sonic-net/sonic-mgmt/pull/29269): qos keeps Mellanox schedulers during probe initialization. nhe-NV's and wrideout-arista's approvals were dismissed by a push; asked 12-15. lipxu approved at head. GitHub shows it clean.
- [#27819](https://github.com/sonic-net/sonic-mgmt/pull/27819): test plan for BMC graceful shutdown. ediwibowo-msft, nhe-NV, oleksandrivantsiv and yxieca took part and haven't approved; **not asked yet**. william8545 approved an older head. GitHub shows it clean.

**Other blockers:**
- [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490): static-route churn recording guarded against log rotation. Conflicts with master; the author is mssonicbld. A rebase dismisses our approval.
- [#25058](https://github.com/sonic-net/sonic-mgmt/pull/25058): HA `get_pending_operation_id()` made atomic. SmartSwitch (Rule 11b): we approve only; the SmartSwitch maintainers merge. zjswhhh approved. GitHub shows it clean.

## People responded

A person other than us or a bot responded after our hand-off and we haven't acted on it. Responses that are only an `/azp run` are left out. "Re-review" means the author answered our items; a re-review turns the row into a decision.

| PR | Title | Who said what | Suggested next step |
|----|-------|---------------|---------------------|
| [#25998](https://github.com/sonic-net/sonic-mgmt/pull/25998) | [chassis] Increase the zebra memory increasement threshold on ft2-64 topo | yaopingzhu-arista (author) resolved the conflict. Our change request is on an older head | Re-review |
| [#26752](https://github.com/sonic-net/sonic-mgmt/pull/26752) | docs: add BGP EVPN multihoming Octans test plan for dTor | shiviprakash (author) submitted a review with no text. Head unchanged since our change request | Check his thread replies |
| [#27466](https://github.com/sonic-net/sonic-mgmt/pull/27466) | [bgp] Get LLDP neighbor by nbrhosts membership | wenyiz2021 (author) points at `lldp/test_lldp_syncd.py`, which reads LLDP entries from APPL_DB, as another way to do it | Reply on the approach |
| [#27731](https://github.com/sonic-net/sonic-mgmt/pull/27731) | [conditional_mark]: Skip saitests folder for BMC as they are unit tests | vivekverma-arista agrees with our inline item: the skip should key on `bmc-dual-mgmt` or `bmc-shared-mgmt`. No author change | None from us; the author owes the fix |
| [#27992](https://github.com/sonic-net/sonic-mgmt/pull/27992) | [chassis] [snappi] Fix fabric counter checks for non-chassis DNX DUTs and cards outside --host-pattern | sdszhang asked vmittal-msft to re-review. Head unchanged since our change request | None from us |
| [#28000](https://github.com/sonic-net/sonic-mgmt/pull/28000) | [bgp/test_traffic_shift] Increase route recovery wait to 900s | zypgithub (author) reworded the description. A T1 run still failed with the 900 s wait; he says the evidence doesn't show the longer wait is a full fix | Decide: narrow, or ask to close |
| [#28004](https://github.com/sonic-net/sonic-mgmt/pull/28004) | [generic_hash] Drop unsupported combos at collection from HASH_CAPABILITIES | echuawu (author) answered items 1-5 (long-run passes; wants MSFT to judge removing the t0/t1 xfail) and asks us to explain items 6-8 | Reply on items 6-8 |
| [#28056](https://github.com/sonic-net/sonic-mgmt/pull/28056) | Skip test_seq_idf_isolation on backendspinerouter | echuawu (author) posted the BackEndSpineRouter skip line; regular t2 isn't supported, so no run there | Re-review |
| [#28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu (author) asks for a better idea than updating the skip condition for every new platform | Reply with a suggestion |
| [#28188](https://github.com/sonic-net/sonic-mgmt/pull/28188) | [dualtor] Prevent neighbor relearning during standby removal | Ndancejic (author) posted hardware logs: both cases pass at head on the 202605 image | Re-review |
| [#28779](https://github.com/sonic-net/sonic-mgmt/pull/28779) | pfc: use actual DSCP values for test flows in m2o fluctuating lossless | YatishSVC approved at head. Head unchanged since our change request | None from us; our request stands |
| [#28988](https://github.com/sonic-net/sonic-mgmt/pull/28988) | Add PTF as NTP server always | saiarcot895 (author): no matching physical or multi-server testbed; the rest comes in a follow-up PR | Decide whether to accept without hardware evidence |
| [#29071](https://github.com/sonic-net/sonic-mgmt/pull/29071) | [pfcwd] Account for additional detection confirmation poll in test_pfcwd_timer_accuracy.py | StormLiangMS: on matching Arista-7260CX3 hardware both timer checks passed; the run failed on unrelated loganalyzer teardown errors | Re-review |
| [#29094](https://github.com/sonic-net/sonic-mgmt/pull/29094) | [evpn-mh]: Add bridge-port protection test plan | pbrisset left 8+ inline asks (peer-PE VTEP checks, recovery cases, three ESIs, flap loops) | None from us; the author owes answers |
| [#29399](https://github.com/sonic-net/sonic-mgmt/pull/29399) | Fix SRV6 configuration update and removal tests on multi-ASIC devices | jchanArista (author) added a passing multi-ASIC run. vvolam approved | Re-review |
| [#29430](https://github.com/sonic-net/sonic-mgmt/pull/29430) | [bgp] Run t0 BGP checks in the ASIC namespace on isolated topologies | YatishSVC (author): VS multi-ASIC t1 can't exercise the test. jchanArista approved after a pass on a dual-ASIC 202605 box | Re-review |
| [#29432](https://github.com/sonic-net/sonic-mgmt/pull/29432) | [vlan] Run test_host_vlan in the VLAN's ASIC namespace on multi-ASIC DUTs | YatishSVC (author): passes per ASIC on a 2-ASIC VS testbed; no hardware run yet | Re-review |
| [#29506](https://github.com/sonic-net/sonic-mgmt/pull/29506) | Add software-control transceiver tests | echuawu (author) posted results on a normal and a CPO platform | Re-review |
| [#29552](https://github.com/sonic-net/sonic-mgmt/pull/29552) | [fdb] Run FDB flush/aging/learning/move tests per ASIC on isolated topologies | YatishSVC (author) pushed fixes for our items, rebased, and re-ran the tests | Re-review |
| [#29579](https://github.com/sonic-net/sonic-mgmt/pull/29579) | [gnmi] Raise pygnmi receive limit for full COUNTERS_DB responses | aftabarista (author): xwjiang-ms hasn't answered about #28401, so he is going ahead with this PR; he answered our items and matches the 8 MiB server limit from sonic-buildimage#31155. vitor-arista approved | Decide between this and #28401 |
| [#29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) | [transceiver] Add VDM Adv TC1 and S1 tests | pnakka28 (author) updated the description with the latest results and asks for a re-review | Re-review |
| [#29661](https://github.com/sonic-net/sonic-mgmt/pull/29661) | [route] Run static route and BGP ECMP tests on isolated multi-ASIC topologies | YatishSVC (author) pushed fixes, re-ran with and without the change, and rebased | Re-review |
| [#29672](https://github.com/sonic-net/sonic-mgmt/pull/29672) | Relax TH5 IPv4 IP-in-IP protocol hash tolerance in t1-isolated-d448u15-lag | markx-arista (author): Kusto ID for the passing run updated | Re-review |
| [#29674](https://github.com/sonic-net/sonic-mgmt/pull/29674) | [stress] Wait for CRM route counts to stabilize before capturing announced baseline | xixuej (author) posted before and after logs on `dualtor-aa-64-breakout` | Re-review |
| [#29753](https://github.com/sonic-net/sonic-mgmt/pull/29753) | [testbed] Add VS testbed with 2 isolated front-end ASICs | YatishSVC (author) now depends on sonic-buildimage#31465 and #29418, dropped the `minigraph_dpg_asic.j2` change, and re-ran deploy and BGP | Re-review |
| [#29755](https://github.com/sonic-net/sonic-mgmt/pull/29755) | [parallel] Propagate pytest failures from child processes | ydumanskyi-arista requested changes: a worker that fails late is still missed | None from us; the author owes the fix |
| [#29856](https://github.com/sonic-net/sonic-mgmt/pull/29856) | [attestz] Add OpenConfig EnrollZ/AttestZ TPM 2.0 remote attestation test | yxieca (author) updated items 2 and 3; a live KVM `swtpm` run passes both tests | Re-review |

## Escalations

Conflicting for over 14 days after our ping. "Last author activity" is the author's latest commit, comment or review.

| PR | Title | Author | Last author activity | Suggestion |
|----|-------|--------|----------------------|------------|
| [#18108](https://github.com/sonic-net/sonic-mgmt/pull/18108) | Minor correction in tsa/tsb command output verification in test_ro_disk.py | ansrajpu-git | 2025-04-25 | Close |
| [#18620](https://github.com/sonic-net/sonic-mgmt/pull/18620) | Changes related noqa and pre-commit in tests/dhcp_relay | v-jessgeorge | 2025-06-27 | Close |
| [#19067](https://github.com/sonic-net/sonic-mgmt/pull/19067) | Pre-commit errors fixed and Replaced noqa with noqa: in tests/s* except tests/snappi_tests with 20 files | v-jessgeorge | 2025-06-23 | Close |
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | honllum | 2025-08-05 | Close: yxieca's blocking review unanswered |
| [#20331](https://github.com/sonic-net/sonic-mgmt/pull/20331) | Fixing an issue in outer IPv6 VxLAN hash tests | mramezani95 | 2025-08-19 | Close |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | qiluo-msft | 2025-12-29 | Close: deepak-singhal0408 says database autorestart won't be supported |
| [#21925](https://github.com/sonic-net/sonic-mgmt/pull/21925) | fix the issue with skip_yang usage Issue 21923 | aronovic | 2026-01-15 | Close |

## Research on your request

- **Why approved PRs with auto-merge sit at BLOCKED.**
  - Cause: a required check has no result on heads pushed before that check became required. Both EasyCLA and Semgrep are required on master; EasyCLA most likely became required between 2026-09-08 and 2026-09-22. GitHub shows such a PR as BLOCKED with no failing check.
  - Qualified-approval coverage is not a merge gate: #29580 merged with only our approval.
  - Fix for a missing EasyCLA result: comment `/easycla`.
  - Fix for a missing Semgrep run: update the branch from master. On a fork PR, GitHub then holds the Semgrep and CodeQL workflows at `action_required` until a maintainer approves each run. Our approval stayed on the new head.
  - EasyCLA FAILURE means the author hasn't signed the CLA; `/easycla` can't fix that. Each sweep asks those authors once to sign.
  - The full steps are in `policy/merge.md` ("Merge queue: check, fix, merge").
- **[#29641](https://github.com/sonic-net/sonic-mgmt/pull/29641) (EVPN multihoming PTF test plan) against our EVPN suites.** Full report: `~/.cache/review-tracking/975226037316/29641/evpn-suite-compare.md`.
  - No collisions with upstream #28581 (`tests/vxlan/`) or internal private-sonic-mgmt `tests/evpn/`: files, fixtures, CLI options, VLAN/VNI ranges and topologies are all distinct.
  - Internal private-sonic-mgmt master already has EVPN-MH tests (`tests/vxlan/test_vxlan_evpn_mh*.py`, not upstream). They cover most of the plan's cases (TC1/2, 5, 6, 8, 11, parts of 7, 10, 13); not TC9 (two of three uplinks lost) or TC12 (config reload).
  - MAC sync mode: the plan calls FPM "future", but FPM sync is on master (sonic-swss#4857, sonic-buildimage#29312). It is selectable and the default is still `kernel`; `L3EvpnMH` always uses FPM. Our private images refuse an ES in kernel mode, so #29067's default run can't work on them.
  - There are three copies of a MAC-sync-mode helper (#28581, #29067, internal); a shared `tests/common` helper would be better.
  - [Our comment on #29641](https://github.com/sonic-net/sonic-mgmt/pull/29641#issuecomment-7737765476) asks for FPM coverage and which image produced the results, and offers to share #28581's helper.
- **`/tmp/from_t1.json` race (candidate issue).** `ARP_RESPONDER_DEFAULT_CONFIG` is written on the sonic-mgmt host and shared across concurrent runs; 6 test files use it. The `/tmp/arp_responder_acl.ready` marker is not affected: it lives on the PTF container, which is per testbed.

## Briefs

Same order as [Your decisions](#your-decisions).

<a id="pr-13040"></a>

### [PR #13040](https://github.com/sonic-net/sonic-mgmt/pull/13040) — Create CPU_Punt_Path_Qos_Test_plan.md Testplan and add to /sdn_tests/testplans
- **Author / affiliation / trust:** saiilla / Google / Medium
- **➡ Recommendation:** **Approve.** The five cases and gNMI paths match the shipped sonic-pins CPU QoS tests (`tests/qos/cpu_qos_test.cc`); what's left is small doc errors.
- **Type / complexity:** New test plan (PINS/Ondatra doc) / Low, 1 file, +155.
- **Summary:** Test plan for CPU punt path QoS: no punts in pristine state, per-entry ACL counters, DSCP-to-CPU-queue mapping, punt-flow and CPU-queue rate limits, using gNMI and P4RT.
- **Reviews:** none besides ours. **Matches description:** Yes; the file lands in `sdn_tests/tests/` beside the Watchport plan, not the titled path. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (doc).
- **Posted (Comment):** Minor, line 109 cross-reference points at cases 3 and 4 from inside case 3; Minor, lines 82-83 repeat "Step 2"; Nit, empty `##` heading at line 119.
- **Before merging:** nothing beyond your approval. gNMI QoS path support outside the PINS stack is left to the Google author.

[↑ back to your decisions](#your-decisions)

<a id="pr-13149"></a>

### [PR #13149](https://github.com/sonic-net/sonic-mgmt/pull/13149) — Stress latency test plan
- **Author / affiliation / trust:** saiilla / Google / Medium
- **➡ Recommendation:** **Approve.** The plan matches the merged gNMI stress tests, and its maintainer approved at head.
- **Type / complexity:** New test plan (PINS/Ondatra doc) / Low.
- **Summary:** gNMI stress plan (bursts, multi-client, broken client, long run) plus end-to-end latency measurement, with covered paths per subscription mode.
- **Reviews:** ayelrod approved at head; 19 of 21 of his inline asks are done. Open: a "gNMI" typo and a question to vamsipunati on upstreaming the latency feature. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (doc).
- **Posted (Comment):** Minor, trailing whitespace at lines 3 and 17 (pre-commit fails); Minor, the subtree list at lines 60-82 is wider than the merged test and upstream models; Minor, the latency fixture, DB and dashboard at lines 137-143 don't exist; Nit, "NMI" at line 27.
- **Before merging:** the pre-commit whitespace failure is fixed.

[↑ back to your decisions](#your-decisions)

<a id="pr-21388"></a>

### [PR #21388](https://github.com/sonic-net/sonic-mgmt/pull/21388) — Add port speed change test plan
- **Author / affiliation / trust:** okaravasi / Nokia / High
- **➡ Recommendation:** **Approve.** It describes the test already on master (#21882) accurately; the rest is doc cleanup.
- **Type / complexity:** Test plan (doc) / Low.
- **Summary:** Adds case 4 (GCU port speed upgrade and downgrade on multi-ASIC T2) to the add-cluster-with-GCU test plan, with example JSON patches.
- **Reviews:** yxieca's review ("no issues found") is dismissed; he noted his agent doesn't approve doc-only PRs. **Matches description:** Yes by title; the body is the empty template. **Conflicts / dups:** master edited the same file (#27366) but it merges clean. **Linked issues:** none.
- **CI runs the test?** N-A (doc).
- **Posted (Comment):** Minor, setup duplicated at lines 199-206 and 208-215; Minor, the table list at lines 176-184 doesn't match the example patches; Nit, "random" speed where the test picks the nearest; Nit, no link to #21882.
- **Before merging:** participant gate, since yxieca's review is dismissed, not approved (Rule 8.6).

[↑ back to your decisions](#your-decisions)

<a id="pr-27858"></a>

### [PR #27858](https://github.com/sonic-net/sonic-mgmt/pull/27858) — [chassis] Skip fan and PSU platform tests on SN6600_LD
- **Author / affiliation / trust:** ytzur1 / NVIDIA / High
- **➡ Recommendation:** **Approve.** SN6600_LD's `platform.json` on master has no fans, fan drawers or PSUs; PDB and leak tests still cover it.
- **Type / complexity:** Conditional-mark applicability skip / Low, 1 file, +20/-7.
- **Summary:** Skips the fan, fan-drawer, PSU and PSU-fan platform API tests and `show platform fan/psustatus` on the liquid-cooled SN6600_LD.
- **Reviews:** illia-kotvitskyi and Pterosaur approved at head; Pterosaur's question on liquid-cooling tests was answered. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (skip entries only). NVIDIA's own hardware; the author reports passes on master, 202605 and 202611. CI green at head.
- **Posted (Comment):** no findings.
- **Before merging:** the `chassis` label (Rule 11) blocks our merge unless you clear it with `--not-chassis`; it's a fixed-form switch, not chassis work.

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

<a id="pr-12278"></a>

### [PR #12278](https://github.com/sonic-net/sonic-mgmt/pull/12278) — Correcting a small typo in README.md doc
- **Author / affiliation / trust:** sammy3110 / Celestica / Unproven
- **➡ Recommendation:** **Reject.** The same one-line fix landed on master in `db60b238e5`; merging would be empty.
- **Type / complexity:** Doc typo fix / Low.
- **Summary:** Fixes `test_peporting` to `test_reporting` in `docs/README.md`.
- **Reviews:** none besides ours. **Matches description:** Yes. **Conflicts / dups:** duplicate of master's `db60b238e5`. **Linked issues:** none.
- **CI runs the test?** N-A (doc).
- **Posted (Comment):** the PR is superseded; closing is the clean path.
- **Before merging:** nothing to merge. Closing is your call.

[↑ back to your decisions](#your-decisions)
