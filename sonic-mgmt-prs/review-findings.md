# Deep-review findings — sonic-net/sonic-mgmt

**Everything that is waiting on Brad**, top to bottom: your open decisions, people who answered our hand-offs, mechanical posts the sweep wants to send, and the results of the deep-review passes (2026-12-11 and 2026-12-13). Each decision row links to its brief (click, read, back, next). Full state and history live in `actions.jsonl` and git. Recommendations weigh whether the diff matches the description, complexity, **author trust** (§8.1), and **whether CI actually runs the test** (a green check on a skipped test proves nothing; see the CI column). _"Approve" here is internal decision support for Brad. It is never posted, and approval is the human reviewer's call._

**Tally:** [Your decisions](#your-decisions) 72 open (Approve 65 · Get another opinion 3 · Reject 2 · Needs human decision 2) · [Deep-review results](#deep-review-results) 213 posted in three batches (163 Request changes · 50 Comment) · [People responded](#people-responded-re-evaluate) 29 · [Planned posts](#planned-mechanical-posts-not-sent) 77 held (65 CI-fail · 3 conflict · 9 escalate; plus 40 infra holds and 33 `/azp run`s: 24 no-CI, 9 stale reruns)

_2026-12-13 (third deep-review batch complete): the 12-13 dry run (626 open PRs) found **62 PRs** ready for deep review: 53 never reviewed, mostly PRs that went green after our `/azp run`s, and 9 re-reviews after new pushes (#25349, #25739, #27040, #27207, #28405, #28675, #28779, #29111, #29828). **All 62 are reviewed and posted** (35 Request changes, 27 Comment); see the [2026-12-13 batch](#2026-12-13-batch-62). The 27 Comments are internal Approves and are now in [Your decisions](#your-decisions), with two Get-another-opinion verdicts (#28779, #29856). Five of the new Approves are chassis PRs, review only, never merge: #28867, #28882, #28885, #28887, #28888. #29349 also has the `chassis` label, but the reviewers read it as not chassis work; clearing that is your call. Holds: #29644 must merge before #27040, #27207, #28405 and #28675; #28956 waits on buildimage#31405; #29119 waits on buildimage#30607. The planned mechanical posts are **still held** and nothing in them was sent. The CI-fail list grew from 35 to 65, and **#26530 is back on it, so the sweep.py bug (note a) is not fixed**._

_2026-12-11 (second deep-review batch complete): after the 121-PR pass, a later dry run found **30 more PRs** ready for deep review: 29 that went green after our 12-10 `/azp run`s, plus #29850 again (the author pushed after our morning review). **All 30 are reviewed and posted** (25 Request changes, 5 Comment); the 5 Comments are internal Approves and are now in [Your decisions](#your-decisions). That makes 151 reviews today. The planned mechanical posts are **still held** and nothing in them was sent; fix the sweep.py CI-fail bug (note a) first. After posting, the 30 were re-checked on GitHub: all open, no head moved, and the only reply is on #28099 (the author updated the description, which was our nit)._

_2026-12-12 update:_
- **#28833 re-evaluated** (asked out of band) and [round 2 posted](https://github.com/sonic-net/sonic-mgmt/pull/28833#pullrequestreview-6314113296), still Request changes. Point 1 (`--authenticate` on older images) is withdrawn. Point 2 is narrowed to the forms nothing has exercised yet: writes and reads inside the database and swss containers, the `info memory` swap, the neighbour-mac and ecn_wred rewrites, and the BGP module rewrite. One short VS session plus one BGP run covers them. Points 3 and 4 are resolved.
- **Two new review rules:**
  - *Branch pairing:* a sonic-mgmt branch tests only the same-named buildimage branch, so "breaks on older images" is never a finding on a master PR.
  - *Validated-pattern exception:* when a required API change is applied the same way at many sites, one passing check per form plus our own check of the rest is enough.
- **Audit of posted reviews against branch pairing:** 5 used the invalid argument and 4 are borderline. **Corrections posted 12-12:**
  - **#27800:** item 1 was its only blocker, so our Request changes is dismissed and it moved to [Your decisions](#your-decisions) as an Approve.
  - **#29427, #25896, #21430, #22433, #24656, #23210:** a correction comment withdraws the item. Our Request changes stays on the remaining points.
  - **#29034:** merged, left alone.
- **Audit of posted reviews against the validated-pattern rule:** 289 screened, 10 candidates, none needing a correction. The closest is #27466, a helper swap that fixes a race rather than a required API change, so it is out of scope.
  - Report: `~/.cache/review-tracking/975226037316/audit-branchpair/report.md`.

## Your decisions

The 18 open rows carried from 12-10, plus 20 new rows from the 12-11 first pass (Approve, Reject and Get another opinion verdicts), plus 5 Approve rows from the [second batch](#second-batch-30) (#27413, #27424, #27808, #28099, #28185; listed after #29836), plus #27800 (12-12), plus 26 Approve and 2 Get-another-opinion rows from the [2026-12-13 batch](#2026-12-13-batch-62) (Approves listed after #27800, the two Get-another-opinion rows after #28955). #29828 was re-reviewed 12-13 and its row is updated in place. The 12-11 rows were refreshed against GitHub on 12-11; they were not re-checked on 12-13 beyond what the 12-13 sweep shows (noted in the State column). New 12-13 rows have no brief; they link to the PR and the posted review, and the full reasoning is in each PR's `synthesis.md`.

**Two need a dismissal decision:** [#27819](#pr-27819) and [#29669](#pr-29669) were re-reviewed today as Approve (posted as Comment). Our 12-10 Request-changes review on each still stands; a Comment does not clear it, and GitHub still reports CHANGES_REQUESTED, so it blocks merge until you dismiss it (or approve).

**Moved out:** [#23283](#pr-23283) (COI, NextHop author) was re-reviewed today as Request changes (evidence request), so it now waits on the author and sits in the [results](#deep-review-results-2026-12-11); a cross-company approver is still required at merge.

**Resolved on 12-10/12-11 (7 merged, all at the head we reviewed):** #29743, #29347, #29825, #29829, #28029, #29034, #29286. See git history for their rows.

| PR | Title | Author / Trust | CI runs test? | ➡ Recommendation | State |
|----|-------|----------------|---------------|------------------|--------------------|
| [#29573](#pr-29573) | [GCU] Skip Redfish CACL checkpoint setup on non-BMC DUTs | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: mirrors existing BMC gate; no other reviewers | 12-13 sweep: CI passed but is stale (11-27/28), so a `/azp run` is in the held [planned posts](#planned-mechanical-posts-not-sent) |
| [#29580](#pr-29580) | Make IPv6 subnet decap route setup idempotent | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: `route add` → `replace`; IPv4 twin left as follow-up | 12-13 sweep: CI passed but is stale (11-27/28), so a `/azp run` is in the held [planned posts](#planned-mechanical-posts-not-sent) |
| [#29585](#pr-29585) | [acl] Wait for ARP responder readiness | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: reuses #29340 ready-file; one nit | No change |
| [#29772](#pr-29772) | [gcu] Enable Monit refresh for BGP listener tests | zypgithub / NVIDIA / High | Yes | **Approve**: 2-line opt-in marker with precedent | No change |
| [#29831](#pr-29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC / Microsoft / High | Yes (incl. multi-ASIC) | **Approve**: skip removal plus per-ASIC backup fix | **12-13 sweep: CI now fails on current code (12-12)**; on the held [CI-fail list](#ci-fail-notices-65) |
| [#29774](#pr-29774) | [vpp] Enable management VRF tests on T0 and T1-LAG on sonic-vpp | dypet / Cisco / High | Yes | **Approve**: will conflict with #28772 on the Py3 fix | No change |
| [#27126](#pr-27126) | Ensure teardown on reload failure for setup_po2vlan fixture | ytzur1 / NVIDIA / High | Partial | **Approve**: rewrite squash message (drop "kill teamd") | No change |
| [#29582](#pr-29582) | Fix orchagent logrotate neighbor cleanup | mssonicbld / Microsoft (AI) / Expert | Partial | **Approve**: multi-ASIC line checked by analogy only | 12-13 sweep: CI passed but is stale (11-27/28), so a `/azp run` is in the held [planned posts](#planned-mechanical-posts-not-sent) |
| [#29786](#pr-29786) | [crm] Move test_crm_nexthop_group routes off neighbor IPs | isiddeeq-cisco / Cisco / High | Partial (+ HW) | **Approve**: cisco-8000 before/after posted | No change |
| [#29605](#pr-29605) | [fdb]: Send test_fdb_mac_move ARPs to the VLAN MAC and pin mux on dualtor | yyynini / Microsoft / Expert | Partial (+ HW) | **Approve**: no findings; active-standby HW run | No change |
| [#29512](#pr-29512) | [link_flap] Ignore FRR Buffer data in cont link flap memory check | nferber1 / NVIDIA / Unproven | Partial (+ HW) | **Approve**: unbounded subtraction is a non-blocking Minor | No change |
| [#27181](#pr-27181) | [qos] Skip DPC backplane ports in traditional buffer test | prabhataravind / Microsoft / Expert | No (+ author rerun) | **Approve**: matches product DPC design; has `automerge` | No new activity; now also labelled `Qualified-approval`, so it may merge on its own |
| [#29648](#pr-29648) | [HFT] Test several object types in one profile | weiguo-nvidia / NVIDIA / Expert | No (vendor HW) | **Approve**: HW result now updated by author | Author replied 12-11: PR description updated with a pass on SN5640 at the current revision (68 counter series). Answers our pre-merge Minor; TAM mode not stated |
| [#29828](#pr-29828) | [watermark]: Restore queue blocking scheduler after each case | lolyu / Microsoft / Expert | No (+ HW) | **Approve**: round 2 at `72acd60`: all round-1 items fixed (range keys, one queue key, tolerant restore); no PG-watermark HW run; coordinate with #29603 and #29827 | 12-13: brb [Comment (r2)](https://github.com/sonic-net/sonic-mgmt/pull/29828#pullrequestreview-6317182042) posted at `72acd60` |
| [#25058](#pr-25058) | [HA][smartswitch] Make get_pending_operation_id() atomic | AkeelAli / unknown / Medium | No (text-only HW) | **Approve**: CI stale (07-07); 3 dismissed approvals need re-approval | No change |
| [#29641](#pr-29641) | [docs/testplan] Add EVPN multihoming PTF test plan | srajarajendran / unknown / Unproven | N-A (doc) | **Approve**: land with or after #29067 | No change (companion #29067 has a [planned CI-fail notice](#ci-fail-notices-65)) |
| [#27819](#pr-27819) | [Test Plan]: Add test plan for BMC graceful shutdown | weiguo-nvidia / Nvidia / Expert | N-A (doc) | **Approve**: Round-1 asks resolved; non-blocking: success cases should pin graceful_shutdown_timeout (upgrades keep 0) | **Your call: dismiss our 12-10 Request changes at `34d4f50`?** Today's round 2 is a Comment, which does not clear it; GitHub still shows CHANGES_REQUESTED, so it blocks merge |
| [#29669](#pr-29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao / Cisco / High | Yes | **Approve**: Hash-helper change reverted; six t0-vpp lines mirror t1-lag-vpp and passed gating t0-vpp run (0 fail) | **Your call: dismiss our 12-10 Request changes at `51aaf72`?** Today's round 2 is a Comment, which does not clear it; GitHub still shows CHANGES_REQUESTED, so it blocks merge |
| [#23937](#pr-23937) | Add test_techsupport_ssd_dump to check ssd.dump | fzjalfred / Nvidia / High | Partial (Mellanox HW only) | **Approve**: Correct Nvidia-on-Nvidia coverage, product facts check out; ssd_size > 0 check can't fail (non-blocking) | New 12-11: brb Comment posted (round 1); no reply yet. yxieca's RC is DISMISSED with no approval; yxieca, liat-grozovik, dprital still need to approve |
| [#25591](#pr-25591) | [memory utilization] Add SN6600 t0 and t1 HWSKUs to memory utilization dependence | AntonHryshchuk / Nvidia / Expert | No (vendor HW) | **Approve**: One-line own-vendor mapping of real SKUs to existing SN6600 thresholds; zebra two-tier note non-blocking | New 12-11: brb Comment posted (round 1); no reply yet. approval stale (illia-kotvitskyi on c849259); qualified approver needed on head |
| [#25914](#pr-25914) | Adding support to Delta PSU 322285 in test_sensors | gshemesh2 / NVIDIA / Medium | No (vendor HW) | **Approve**: Raw PMBus labels match what buildimage generates for an unlisted PN; vendor-own-HW exception covers CI gap | New 12-11: brb Comment posted (round 1); no reply yet |
| [#26158](#pr-26158) | [bgp]: Move ping neighbor skip to conditional mark | StormLiangMS / Microsoft / Expert | Partial (gate only) | **Approve**: Correct, minimal relocation of a long-standing skip to collection time; maintainer approved at head | New 12-11: brb Comment posted (round 1); no reply yet. mergeable_state blocked (likely CODEOWNERS wangxin/yxieca); squash must drop Copilot co-author and ADO URL |
| [#26699](#pr-26699) | Fix asymmetric lower-bound margin for wm_pg_shared_lossy on SPC4 and later | AharonMalkin / Nvidia / High | No (vendor HW) | **Approve**: Narrow vendor-owned tolerance mirroring accepted upper margin; non-blocking ask for observed shortfall data | New 12-11: brb Comment posted (round 1); no reply yet. check qualified approver for tests/qos/files/mellanox/ (bot: 0 of 1 files) |
| [#26808](#pr-26808) | [route] Skip IPv4 static route config-reload test on IPv6-only topology | yxieca / Microsoft / Expert | Partial (dual-stack t0 only) | **Approve**: Correct applicability skip (IPv4 test crashes on -v6- topos); _ipv6 companion keeps coverage; v6 branch unrun | New 12-11: brb Comment posted (round 1); no reply yet. Brad may choose to wait for a t0-isolated-v6 run first |
| [#27152](#pr-27152) | [tests/bgp] Set VNET VXLAN ttl_mode=pipe for Cisco-8000 platforms | mike-dubrovsky / Cisco / High | No (vendor HW) | **Approve**: cisco-8000-scoped, matches merged #26084; product support verified on master and 202605; vendor-HW exception | New 12-11: brb Comment posted (round 1); no reply yet. no other reviewers; maintainer/cross-company approval still needed; HW pass self-reported, no log |
| [#27184](#pr-27184) | [bgp] Cache EosHost.is_multiagent to avoid cEOS mgmt-SSH storm during BGP session flaps | YatishSVC / Microsoft / High | Yes (KVM bgp flap tests) | **Approve**: Minimal, correct memoization; failed probes retried; changed path exercised by KVM CI. Only nit: trailers | New 12-11: brb Comment posted (round 1); no reply yet. nilkamal-nexthop approval is on ae2e62a (comment-only change since); squash must add Signed-off-by, drop Copilot co-author |
| [#27253](#pr-27253) | [bgp] Exclude supervisor no-op DUTs from prefix_list tests | xwjiang-ms / Microsoft / Expert | Partial (False path only) | **Approve**: Correct, harmless guard mirroring the CLI's supervisor skip; changes selection on no in-tree platform | New 12-11: brb Comment posted (round 1); no reply yet. chassis heuristic will trip (Rule 11): human call whether chassis; drop Copilot co-author at squash |
| [#27298](#pr-27298) | tests/autorestart: improve test_supervisor_listener_syslog_reconnects robustness | xq9mend / unknown / Low | Yes | **Approve**: Correct one-assert tightening (listener PID unchanged) matching its Step 6 comment; CI green | New 12-11: brb Comment posted (round 1); no reply yet. squash message must come from PR body / commit 2 |
| [#27321](#pr-27321) | [copp] Fix libssl-dev install conflict with FIPS libssl3t64 on trixie | AntonHryshchuk / NVIDIA / Expert | Partial (+ HW) | **Approve**: Sound fallback hardening with HW logs for changed block; description overstates reach (INCLUDE_FIPS, #27726) | New 12-11: brb Comment posted (round 1); no reply yet. RapaportOded approval stale and same-company (NVIDIA); confirm prabhataravind independence; mssonicbld qualified-approval 0 of 1 |
| [#28865](#pr-28865) | [conditional_mark] Remove stale vs t2 skip for non-existent gnmi/test_fr.py | YatishSVC / Microsoft / High | N-A (config) | **Approve**: Dead conditional-mark key for a module that never existed; removal un-skips nothing | New 12-11: brb Comment posted (round 1); no reply yet. chassis PR (Rule 11): review only, never merge; adjacent-hunk conflict with #28884 |
| [#29797](#pr-29797) | [wred] Clean up SRv6 static route after each test case | xixuej / NVIDIA / High | No (HW evidence ok) | **Approve**: Correct, minimal finalizer; `config route del` mirrors the add; HW evidence covers both files | New 12-11: brb Comment posted (round 1); no reply yet. AharonMalkin and rawal01 reviews DISMISSED, need re-approval; tests/srv6/ lacks qualified approver |
| [#29801](#pr-29801) | [route]: Check staticroutebfd with a blackhole-only static route | yyynini / Microsoft / Expert | Yes (+ HW runs) | **Approve**: Decisive regression guard for staticroutebfd crash (#22344); fails pre-fix two ways; only doc nits | New 12-11: brb Comment posted (round 1); no reply yet. strip Copilot co-author at squash |
| [#29836](#pr-29836) | [ci/impacted_area]: Estimate new scripts' running time from other checkers | lolyu / Microsoft / Expert | Yes (own CI ran it) | **Approve**: Small, correct, validated on all 12 checkers in its own CI; latent skip-only near-0s estimate (non-blocking) | New 12-11: brb Comment posted (round 1); no reply yet. merge before dependent #29834 |
| [#27413](#pr-27413) | fix(dualtor): reset mux start limit before recovery | auspham / Microsoft / Expert | Partial (recovery branch unrun; + HW) | **Approve**: two-line `reset-failed` before `restart mux.service`, copying handling already in tor_failure_utils.py | New 12-11 (2nd batch): brb Comment posted (round 1); no reply yet. No approvals yet. **Overlap our review missed:** open #27766 (xwjiang-ms) rewrites the same `restart mux.service` line with a shared helper; land one, not both |
| [#27424](#pr-27424) | Fix is_bgp_route_synced to check bgpState for all BGP neighbors | AntonHryshchuk / Nvidia / Expert | Yes | **Approve**: correct, minimal stricter predicate; peers never meant to come up (BGPMON, admin-shut) would now time out (non-blocking) | New 12-11 (2nd batch): brb Comment posted (round 1); no reply yet. Two Nvidia approvals at head; 3 requested reviewers have not reviewed |
| [#27808](#pr-27808) | [route] Fix route consistency snapshot flake | LinJin23 / Microsoft / Medium | No for changed lines (voq/chassis-packet only; + chassis HW) | **Approve**: makes the ASIC_DB snapshot serial (unsafe shared ansible dispatcher); chassis HW run on 202511 | New 12-11 (2nd batch): brb Comment posted (round 1); no reply yet. chassis PR (Rule 11): review only, never merge. YatishSVC approved at head; 202511 backport needs #27574 first |
| [#28099](#pr-28099) | Fix destructive CONFIG_DB updates in VXLAN test | nitin-kalavala / Cisco / Unproven | No (vendor HW) | **Approve**: root cause and key-scoped fix check out against sonic-gnmi; vendor-HW exception; only a description nit | New 12-11 (2nd batch): brb Comment posted (round 1). Author replied 18:18: "Updated the PR description" (our nit). No approvals yet |
| [#28185](#pr-28185) | [generic_config_updater]: Give the apply-patch perf overhead term a safety margin | rimunagala / Microsoft / Low | Partial (+ HW) | **Approve**: correct, narrow flake fix; HW run shows the new path; description understates the loosening (non-blocking) | New 12-11 (2nd batch): brb Comment posted (round 1); no reply yet. GCU owners have not reviewed; fix the mangled squash message; `Fixes` auto-closes #24984 and #29379 |
| [#27800](https://github.com/sonic-net/sonic-mgmt/pull/27800) | Add mgmt test for inode monit change | FengPan-Frank / Microsoft / High | Yes | **Approve** (with nits): its only blocking item (release gate for older images) was invalid under the branch-pairing rule; remaining notes optional | 12-12: our Request changes dismissed and [correction posted](https://github.com/sonic-net/sonic-mgmt/pull/27800#issuecomment-7655823520); no reply yet |
| [#27908](https://github.com/sonic-net/sonic-mgmt/pull/27908) | [loganalyzer] Do not log ignore_regex | vitor-arista / Arista / High | Yes | **Approve**: One-line removal of a debug log in `LogAnalyzer.analyze()`; no behaviour change, no in-repo consumer | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27908#pullrequestreview-6316673080) posted |
| [#27928](https://github.com/sonic-net/sonic-mgmt/pull/27928) | [dualtor] Wait for NIC simulator RPC readiness after restart | Xichen96 / Microsoft / Expert | Yes (dualtor-aa-vpp; + HW) | **Approve**: Fixed 5 s sleep after the NIC simulator restart becomes a bounded RPC readiness poll, checked against the simulator contract; nits only | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27928#pullrequestreview-6316680769) posted |
| [#28043](https://github.com/sonic-net/sonic-mgmt/pull/28043) | Add Mellanox-SN6810 memory utilization configuration | xixuej / NVIDIA / High | Partial (JSON parsed; vendor HW) | **Approve**: One-HwSKU NVIDIA memory threshold (frr_bgp 420 MB) following the sibling pattern; two vendor approvals; stale SN4280 bullet is a nit | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28043#pullrequestreview-6316679346) posted |
| [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | **Approve**: Decisive static-route BGP-withdraw tests that KVM t0 CI runs; stale commit message to fix at squash | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28328#pullrequestreview-6316585017) posted |
| [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822) | [copp] Use a fresh Monit memory sample after CONFIG_DB restore | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | **Approve**: Fresh Monit sample after the refresh matches the root cause; every caller migrated; decisive HW A/B on the exact head | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28822#pullrequestreview-6316695450) posted |
| [#28867](https://github.com/sonic-net/sonic-mgmt/pull/28867) | [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py | YatishSVC / Microsoft / High | No by design (skips itself on vs t2) | **Approve**: Data-only removal of a vs-only skip; the test still guards itself. Chassis PR: review only, never merge | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28867#pullrequestreview-6316693794) posted. **chassis PR (Rule 11): review only, never merge** |
| [#28872](https://github.com/sonic-net/sonic-mgmt/pull/28872) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: Removes a vs multi-ASIC t1 skip; the required multi-ASIC gate ran the re-enabled test green (20 pass) | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28872#pullrequestreview-6316700441) posted |
| [#28882](https://github.com/sonic-net/sonic-mgmt/pull/28882) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: Removes a vs t2 skip; the t2 checker ran it green (21 pass, 14 skip). Chassis PR: review only, never merge | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28882#pullrequestreview-6316712484) posted. **chassis PR (Rule 11): review only, never merge** |
| [#28883](https://github.com/sonic-net/sonic-mgmt/pull/28883) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnoi_system_reboot.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | **Approve**: KVM-only skip removal; multi-ASIC t1 CI green and the cold-reboot case runs | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28883#pullrequestreview-6316714353) posted |
| [#28885](https://github.com/sonic-net/sonic-mgmt/pull/28885) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: Removes a vs t2 flakiness skip; t2 job green at head plus 3 author repetitions. Chassis PR: review only, never merge | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28885#pullrequestreview-6316723170) posted. **chassis PR (Rule 11): review only, never merge** |
| [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_file.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: Removes a vs-only t2 skip, backed by 3 repeat runs and a green kvmtest-t2 run | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28886#pullrequestreview-6316730258) posted |
| [#28887](https://github.com/sonic-net/sonic-mgmt/pull/28887) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: Removes a vs t2 skip; t2 CI ran it (17 pass, 13 skip). Chassis PR: review only, never merge | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28887#pullrequestreview-6317156109) posted. **chassis PR (Rule 11): review only, never merge** |
| [#28888](https://github.com/sonic-net/sonic-mgmt/pull/28888) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py | YatishSVC / Microsoft / High | Yes (vs t2) | **Approve**: Removes a vs t2 skip; t2 CI ran it (16 pass, 13 skip). Chassis PR: review only, never merge | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28888#pullrequestreview-6317157679) posted. **chassis PR (Rule 11): review only, never merge** |
| [#28953](https://github.com/sonic-net/sonic-mgmt/pull/28953) | [vxlan]: Wait for the PortChannel to rejoin ECMP in test_underlay_portchannel_shutdown | wsycqyz / Microsoft / Expert | Yes (t1-lag-vpp) | **Approve**: Polls for the PortChannel to rejoin ECMP and hardens the next-hop parser; CI runs it; nits only | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28953#pullrequestreview-6316602700) posted |
| [#28957](https://github.com/sonic-net/sonic-mgmt/pull/28957) | Stabilize VPP inner hashing ECMP balancing with more samples | mssonicbld / Microsoft (AI) / Expert | Yes (t0-vpp) | **Approve**: VPP-only inner-hash test goes from 20 to 40 samples at the same threshold; detection power goes up | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28957#pullrequestreview-6316598444) posted |
| [#29051](https://github.com/sonic-net/sonic-mgmt/pull/29051) | [golden_config]: Skip dual-ToR MUX_CABLE fields unsupported by DUT YANG | yyynini / Microsoft / Expert | Partial (unit test not collected) | **Approve**: Writes MUX_CABLE fields only when the DUT YANG has the leaf; no-op on master images; owner-approved; lolyu's items are non-blocking | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29051#pullrequestreview-6317165779) posted |
| [#29061](https://github.com/sonic-net/sonic-mgmt/pull/29061) | Fix bgmon for masic platforms | rawal01 / Nokia / High | Partial (single-ASIC only; + HW) | **Approve**: Per-ASIC bgpmon calls match the product's per-namespace model; HW evidence covers both call forms; coordinate with #29832 | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29061#pullrequestreview-6316606109) posted |
| [#29174](https://github.com/sonic-net/sonic-mgmt/pull/29174) | [gnmi] Reset start limit before CONFIG_DB VRF restoration | mssonicbld / Microsoft (AI) / Expert | Yes (+ KVM repro) | **Approve**: `systemctl reset-failed gnmi` before the restart avoids start-limit-hit; matches the repo pattern; CI green | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29174#pullrequestreview-6316610797) posted |
| [#29180](https://github.com/sonic-net/sonic-mgmt/pull/29180) | [H6-128][snmp] Extend yes watchdog on high vCPU platforms and fix teardown | sanjair-git / Nokia / Expert | Partial (+ HW) | **Approve**: Sizes the `yes` watchdog for >16 vCPUs and fixes teardown; Nokia HW before/after; one non-blocking Minor | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29180#pullrequestreview-6316614436) posted |
| [#29245](https://github.com/sonic-net/sonic-mgmt/pull/29245) | [bgp] Handle coalesced UPDATE messages in update timer tests | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: Matches every BGPUpdate in coalesced segments (FRR writev batching); never accepts what the old code rejected | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29245#pullrequestreview-6316616916) posted |
| [#29285](https://github.com/sonic-net/sonic-mgmt/pull/29285) | [zmq] Bound gNMI client execution and report failures | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: Bounds the gNMI client run and asserts its rc; CI plus the author's negative runs cover it | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29285#pullrequestreview-6316616123) posted |
| [#29323](https://github.com/sonic-net/sonic-mgmt/pull/29323) | [show_techsupport] Fix test_techsupport_commands on SimX platforms | AntonHryshchuk / NVIDIA / Expert | Partial (vendor HW) | **Approve**: On SimX, expects only `show platform summary`, matching sonic-utilities#2042; vendor-own HW pass; only approval is same-company | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29323#pullrequestreview-6316622708) posted |
| [#29330](https://github.com/sonic-net/sonic-mgmt/pull/29330) | bgp: scope converged EOS cleanup in IPv6 NLRI test | bingwang-ms / Microsoft / Expert | No (+ HW pass) | **Approve**: VRF-scoped converged-EOS cleanup with nested teardown; physical LT2 pass including teardown; one non-blocking Minor | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29330#pullrequestreview-6316631656) posted |
| [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490) | [route] Guard static-route churn recording against log rotation | mssonicbld / Microsoft (AI) / Expert | Yes | **Approve**: Wraps the recording window in `DisableLogrotateCronContext`; mechanism checked against buildimage; CI runs it on VS | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29490#pullrequestreview-6316634431) posted |
| [#29518](https://github.com/sonic-net/sonic-mgmt/pull/29518) | Wait for mux recovery before Y-cable fault injection | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor, dualtor-vpp) | **Approve**: Waits for mux health before fault injection, using the teardown's own predicate; no findings | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29518#pullrequestreview-6316635607) posted |
| [#29530](https://github.com/sonic-net/sonic-mgmt/pull/29530) | gnmi: subscribe before triggering interface events | nhegde-microsoft / Microsoft / High | Yes | **Approve**: Subscribe before triggering interface events; checked against product source; two nits | New 12-13: brb [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29530#pullrequestreview-6316647367) posted |
| [#28955](#pr-28955) | [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps | wsycqyz / Microsoft / Expert | No (Cisco fanout HW) | **Get another opinion**: Non-Cisco rewrite of Cisco fanout service; conflicts with Cisco's open #25307; needs Cisco owner ack | New 12-11: brb Request changes posted (round 1); no reply yet. synthesis says Get another opinion (Cisco fanout owner) but event is REQUEST_CHANGES; #25307 ordering unresolved; HW evidence judged acceptable (--topology-validated is Brad's call) |
| [#28779](https://github.com/sonic-net/sonic-mgmt/pull/28779) | pfc: use actual DSCP values for test flows in m2o fluctuating lossle… | vchennepalli / VIAVI Solutions / Low | No (snappi HW) | **Get another opinion**: Code correct and a no-op on the default map; the author has done every ask; only open item is whether YatishSVC accepts counter evidence in place of a passing run | New 12-13: brb [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/28779#pullrequestreview-6316667785) posted |
| [#29856](https://github.com/sonic-net/sonic-mgmt/pull/29856) | [attestz] Add OpenConfig EnrollZ/AttestZ TPM 2.0 remote attestation test | yxieca / Microsoft / Expert | No | **Get another opinion**: System under test is an out-of-tree agent from the author's personal repo; SONiC has no EnrollZ/AttestZ; maintainer and TPM-SME policy call | New 12-13: brb [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29856#pullrequestreview-6316663641) posted |
| [#26923](#pr-26923) | [bgp]: Reset service start-rate counter before restart | srajarajendran / Cisco / Unproven | N-A (empty diff) | **Reject**: Empty net diff: identical fix already merged in #26942; close as superseded | New 12-11: brb Comment posted (round 1); no reply yet. close as superseded by #26942 (Brad decision); EasyCLA not signed |
| [#28879](#pr-28879) | Add dummy Azure Pipelines marker | mssonicbld / unknown (automation) / Expert | N-A (doc, .md filtered) | **Reject**: Self-described dummy PR adding two orphan marker files; approved and auto-merge-qualified, should be closed | New 12-11: brb Request changes posted (round 1); no reply yet. Reject posted as REQUEST_CHANGES to hold auto-merge (Qualified-approval + 2 approvals); close is Brad's call |
| [#29002](#pr-29002) | Skip ARP L3 RX_DRP checks on broadcom-dnx | rawal01 / Nokia / High | Partial/No | **Needs human decision**: skip hides vendor DNX defect (#17139); our blocking review posted | No change |
| [#29779](#pr-29779) | [pdu_controller]: Decouple chassis PDU discovery from VLAN mapping | ediwibowo-msft / Microsoft / High | Partial | **Needs human decision**: apply `--not-chassis`? (our evidence request posted) | No change; `chassis` label still on |

Heads moved past our reviewed SHA: #29828 moved to `72acd60` on 12-11 and was re-reviewed there on 12-13 (round 2, still Approve). Heads were not re-checked for the other rows on 12-13.

## People responded (re-evaluate)

The 29 PRs on the 2026-12-13 dry-run re-evaluate list (a genuine human response since our hand-off). **Still held: nothing here has been answered or posted.** Facts are read from GitHub. Seven of these were also deep-reviewed in the 12-13 batch: #24685, #25998, #27928, #28328, #28358, #28898, #29808 (noted below). New since 12-11: #25998, #27928, #28600, #28608, #28898, #29184, #29269, #29808. Gone since 12-11: #26752, #28675 and #29643 (our 12-11 reviews came after their responses; #28675 was re-reviewed 12-13), #29298, and the two rows carried from 12-10: #20818 (no new response) and #27992 (now on the [CI-fail list](#ci-fail-notices-65)).

| PR | Title | What happened | Suggested next step |
|----|-------|---------------|---------------------|
| [#19873](https://github.com/sonic-net/sonic-mgmt/pull/19873) | Azure CI/nightly latest skip markers | yxieca, comment, 2026-07-08: AI review with blocking issues (VPP still skips the VxLAN TSA test the PR claims to enable). Author silent since 2025-08-05; still conflicting. _Carried._ | Close (also on the [escalation list](#escalations-9)) |
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec (author), comment, 2026-12-11: still relevant; rebased, `delay_time` now honoured before power-on. | Waiting on author. The 12-13 sweep has CI failing on current code at 12-12, after the rebase, so the [planned CI-fail notice](#ci-fail-notices-65) now looks valid; confirm the head first |
| [#20394](https://github.com/sonic-net/sonic-mgmt/pull/20394) | tests/snappi_tests: verify pfcwd not triggered on Cisco platform in absence of traffic | dcaugher (author), comment, 2026-12-10: "It would have really helped if you had not waited _ten months_." Not rebased; still conflicting. _Carried._ | Waiting on author. A short human reply is your call |
| [#21144](https://github.com/sonic-net/sonic-mgmt/pull/21144) | test_container_autorestart: ensure database container is covered | deepak-singhal0408, comment, 2026-09-03: database autorestart won't be supported, so the enhancement isn't needed; asked author to close. Still conflicting. _Carried._ | Close (also on the escalation list) |
| [#24685](https://github.com/sonic-net/sonic-mgmt/pull/24685) | Modify test_sfp_util.py to run interfaces data commands in bulk | dprital, comment, 2026-08-05: asked AntonHryshchuk to review. Author pushed `07e92f0` 2026-12-10 (flake8 and KeyError fixes); now mergeable, workflows await maintainer approval. _Carried._ | **Deep-reviewed 12-13:** [Request changes](https://github.com/sonic-net/sonic-mgmt/pull/24685#pullrequestreview-6316579595) (bulk lookup drops the ASIC namespace); waiting on author |
| [#24829](https://github.com/sonic-net/sonic-mgmt/pull/24829) | Fix: add port name for acl interface parsing | rgarofano-arista, comment review, 2026-12-08: "passed" for 202605 but no word on what or how it was tested. Earlier: AntonHryshchuk approved 07-30; dprital asked us to approve 08-05. Head `6854ba1` (12-03) is past our evidence request at `ed204c2`. _Carried._ | Re-review (our evidence ask was answered 07-22) |
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD) role and vm topology updates | suvemula537 (author), comment, 2026-12-10: still active; fixes folded in from #29711, master merged, now mergeable; ran `/azp run`. | Waiting on author: CI now fails on current code (12-12), so it is on the planned CI-fail list. Re-review once green (yejianquan's 08-19 blockers are the bar) |
| [#25998](https://github.com/sonic-net/sonic-mgmt/pull/25998) | Increase the zebra memory increasement threshold on ft2-64 topo | yaopingzhu-arista (author), comment, 2026-12-11: "Fixed DCO issue" (answers our CI-fail notice). | **Deep-reviewed 12-13:** [Request changes (evidence)](https://github.com/sonic-net/sonic-mgmt/pull/25998#pullrequestreview-6316578090); waiting on author |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov (author), comment, 2026-12-10: rebased, conflict resolved, 131 Snappi unit tests pass, fresh CI running; asks for review. | Waiting on author: the fresh CI fails on current code (12-12) and is on the planned CI-fail list. Re-review once green |
| [#27928](https://github.com/sonic-net/sonic-mgmt/pull/27928) | [dualtor] Wait for NIC simulator RPC readiness after restart | Xichen96 (author), comment, 2026-12-11: thanks for the `/azp run`, asks us to review. | **Deep-reviewed 12-13:** [Approve (posted as Comment)](https://github.com/sonic-net/sonic-mgmt/pull/27928#pullrequestreview-6316680769); now in [Your decisions](#your-decisions) |
| [#27941](https://github.com/sonic-net/sonic-mgmt/pull/27941) | Handle residual MACsec traffic rate when checking flow stop | dlanov (author), comment, 2026-12-10: still active; #28329 overlaps, one issue left in the legacy path (`all()` on an empty list). Still conflicting. | Waiting on author (rebase) |
| [#28267](https://github.com/sonic-net/sonic-mgmt/pull/28267) | [gnmi]: Add AAA coverage for gNOI and native Set write authorization | hdwhdw, approve, 2026-12-10 (5 of 6 files qualified). Still conflicting. | Waiting on author (rebase) |
| [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) | Add tests to verify BGP Withdrawal of static route when associated interface is ... | sridhartalari (author), comment, 2026-12-11: "will fix the merge issues and let u know". | **Deep-reviewed 12-13:** [Approve (posted as Comment)](https://github.com/sonic-net/sonic-mgmt/pull/28328#pullrequestreview-6316585017); now in [Your decisions](#your-decisions) |
| [#28358](https://github.com/sonic-net/sonic-mgmt/pull/28358) | [bgp] Increase caclmgrd stabilization time on multi-ASIC systems | dlanov (author), comment, 2026-12-10: rebased, conflicts resolved, timings revalidated (10 s single-ASIC, 60 s multi-ASIC and chassis). | **Deep-reviewed 12-13:** [Request changes (evidence)](https://github.com/sonic-net/sonic-mgmt/pull/28358#pullrequestreview-6316588503); waiting on author |
| [#28600](https://github.com/sonic-net/sonic-mgmt/pull/28600) | [copp]: Read UDLD fanout platform only on SONiC fanouts | vivekverma-arista, approve, 2026-12-12 (after our `/azp run`). Author gshemesh2. | No action (another reviewer's approval) |
| [#28608](https://github.com/sonic-net/sonic-mgmt/pull/28608) | Add standalone Ranking test framework | balajib-cisco, changes requested, 2026-12-12 (after our `/azp run`): wants a passing hardware or vSONiC run before merge, an HLD for the new infra and why it doesn't reuse sonic-mgmt, platform-specific service handling, and failure/recovery validation. Author Paidaxia. | Waiting on author |
| [#28898](https://github.com/sonic-net/sonic-mgmt/pull/28898) | [arp] Clean failed-neighbor state between dual-ToR tests | lolyu, comment, 2026-12-12: physical dualtor pass on an internal-202605 image (unpatched nightly failed 3 of 3; patched passed). | **Deep-reviewed 12-13** (the review weighed lolyu's run): [Request changes](https://github.com/sonic-net/sonic-mgmt/pull/28898#pullrequestreview-6316587078), the flake is fixed at master's pin by swss#5075; waiting on author |
| [#29037](https://github.com/sonic-net/sonic-mgmt/pull/29037) | [fib]: Reduce FT2 ECMP and negative IP-in-IP sampling | deerao02, approve, 2026-12-10 (0 of 2 files qualified). | No action on the approval (needs a qualified approver). CI now fails after our `/azp run`, so it is on the planned CI-fail list |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran (author), comment, 2026-12-10: fixed the pre-commit lint errors (`a4a2fb6`). | The planned CI-fail notice is now dated 12-12, after `a4a2fb6`, so it is probably about the new head; confirm before sending |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia (author), comment, 2026-12-11: conflicts resolved, asks us to take another look. yxieca's blockers were addressed 12-08. | Waiting on author: CI fails on current code (12-12) and is on the planned CI-fail list. Re-review once green |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | jchanArista, comment, 2026-12-11: asks kenneth-arista (author) for a 2026-07 backport. | No action from us (backport is the author's and release managers' call). CI fails after our `/azp run`; on the planned CI-fail list |
| [#29269](https://github.com/sonic-net/sonic-mgmt/pull/29269) | [qos] Preserve Mellanox schedulers during probe initialization | lipxu, approve, 2026-12-12 (after our `/azp run`; lipxu's 11-19 ask was to restore schedulers on success and failure and add a consecutive-probe test). Author zypgithub. | No action (another reviewer's approval) |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft (author), comment, 2026-12-10: findings fixed in `420998d` / `32775ba`, maintainers pinged. Copilot flags convergence timing for a closer look. | Waiting on author: CI fails on current code (12-12) and is on the planned CI-fail list. Re-review once green |
| [#29352](https://github.com/sonic-net/sonic-mgmt/pull/29352) | Fix github issue #29220 | echuawu (author), comment, 2026-12-10: the failing check is an optional PR checker and shouldn't block. Now conflicting. | Author says the failing check is an optional PR checker: confirm, and drop the CI-fail angle if so. The [planned conflict ping](#conflict-pings-3) still applies |
| [#29423](https://github.com/sonic-net/sonic-mgmt/pull/29423) | [topo] Add t1-d22u8s2 topology | congh-nvidia, comment review, 2026-12-11: inline note "The hwskus are changed to lossless." Still conflicting. | Waiting on author |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont (author), comment, 2026-12-10: rebased; depends on #29515 (open), which should be reviewed first. | Re-review after #29515. CI also fails on current code (12-11) and is on the planned CI-fail list |
| [#29613](https://github.com/sonic-net/sonic-mgmt/pull/29613) | [DRAFT][Snappi][MACSEC] Modifying pfcwd runtime case to accomodate MACSEC feature | vmittal-msft, changes requested, 2026-12-10: PR unchanged since the 12-03 review; both P2 findings still apply. | Waiting on author |
| [#29751](https://github.com/sonic-net/sonic-mgmt/pull/29751) | [DRAFT][Snappi][MACSEC] Modifying pfcwd burst storm case to accomodate MACSEC feature | vmittal-msft, changes requested, 2026-12-10: two P2s (completed traffic reported as timeout; incomplete bursts can pass). | Waiting on author |
| [#29808](https://github.com/sonic-net/sonic-mgmt/pull/29808) | [gcu] Skip multiasic_linkcrc PortChannel case when asic0 has no Up PortChannel | YatishSVC (author), comment, 2026-12-11: just `/azp run` (a bot command, not a reply). | **Deep-reviewed 12-13:** [Request changes](https://github.com/sonic-net/sonic-mgmt/pull/29808#pullrequestreview-6316649135) (skip also fires on down PortChannels); waiting on author |

## Planned mechanical posts (not sent)

From the 2026-12-13 dry run (plan: 65 CI-fail, 33 `/azp run`, 3 conflict, 9 escalate, 40 infra holds, 62 deep review). **Still held: none of these has been posted.** Fix or confirm these before anything goes out:

- **(a) sweep.py bug (blocks all CI-fail notices):** it would re-send the wrong CI-fail notice on [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530), an infra failure after our `/azp run` that we already retracted on 12-10. The later 12-11 run had dropped it, but **the 12-13 run lists #26530 again** (last CI 12-12), so the bug is not fixed. Fix the tool before any CI-fail notice is sent.
- **(b) #29319:** turn the conflict ping into a close request. Merged #28029 superseded it (and #29318).
- **(c) #20004 and #29067:** both authors pushed after the failing run. In the 12-13 run both last ran CI on 12-12, after those pushes, so the failures are probably on the new heads; confirm before notifying.
- **(d) #29352:** the author says the failing check is an optional PR checker; confirm before treating it as a CI failure.
- **(e) #26752 — possible wrong notice:** our 2026-12-10 "re-triggered CI, still failing" comment looks wrong (docs-only PR; Azure shows neutral) — same class as the #26530/#27992/#28405 retractions. Retraction not posted; your call.
- **(f) `/azp run`s (33 held):** 24 are rule 2b no-CI runs: these clean PRs have no CI checks at all, and the rule posts one `/azp run` per head SHA. Same 24 as 12-11: #18406, #18519, #18653, #18722, #18899, #19020, #19234, #19256, #19962, #20344, #20504, #21115, #21176, #21242, #21388, #21420, #21621, #21651, #21689, #21957, #21960, #22300, #22331, #22520. Most were last pushed in 2025; #18653, #18722, #21115 and #22300 already have an approval from someone else. The other 9 are stale reruns: #24990 (rule 3, stale failing CI from 11-27, not yet retried) and #27504, #29142, #29143, #29144, #29147, #29573, #29580, #29582 (rule 2, clean with stale passing CI from 11-27/28). #29573, #29580 and #29582 are Approves in [Your decisions](#your-decisions). Not posted.

### CI-fail notices (65)

From the 2026-12-13 dry run (35 on 12-11). 43 failed after our `/azp run`; 22 failed on current code. New since 12-11: 31, including **#26530, which is back (note a: do not send)**. #28822 dropped off: it went green and was deep-reviewed 12-13 as Approve. Several authors here also answered us; see [re-evaluate](#people-responded-re-evaluate).

| PR | Title | Author | Why | Note |
|----|-------|--------|-----|------|
| [#20004](https://github.com/sonic-net/sonic-mgmt/pull/20004) | Add the delay time between turning off and on the PSU. | vincentchiang-ec | failed on current code (2026-12-12) | Last run 12-12 is after the author's 12-11 rebase, so it is probably on the new head (note c); see [re-evaluate](#people-responded-re-evaluate) |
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
| [#25223](https://github.com/sonic-net/sonic-mgmt/pull/25223) | ansible: added juniper (cRPD)  role and vm topology updates | suvemula537 | failed on current code (2026-12-12) | Author asked for a re-review 12-10 (see re-evaluate); same author as #29710 |
| [#25227](https://github.com/sonic-net/sonic-mgmt/pull/25227) | [tests/common] Fix compare_crm_facts using wrong data source for righ… | saiashok0981 | failed after our `/azp run` (2026-12-11) |  |
| [#25534](https://github.com/sonic-net/sonic-mgmt/pull/25534) | [bgp] Fix test_bgp_router_id router-id read for cSONiC neighbors | securely1g | failed after our `/azp run` (2026-12-11) |  |
| [#25678](https://github.com/sonic-net/sonic-mgmt/pull/25678) | Add tests for SRv6 uA | sridhartalari | failed on current code (2026-12-12) |  |
| [#25692](https://github.com/sonic-net/sonic-mgmt/pull/25692) | Add ocs-mgmt.yml to provide host-specific variables for the svt inventory | lightsyou | failed after our `/azp run` (2026-12-11) |  |
| [#25785](https://github.com/sonic-net/sonic-mgmt/pull/25785) | [dhcp_relay] Add DHCPv6 relay VRF tests | AnantKishorSharma | failed after our `/azp run` (2026-12-11) |  |
| [#25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) | [gnmi] Fix CRL server URL in mgmtIpv6Only setups | vitor-arista | failed after our `/azp run` (2026-12-12) | We posted an evidence request 12-11 ([results](#pr-25788)) |
| [#25989](https://github.com/sonic-net/sonic-mgmt/pull/25989) | Removing hardcoded portions of IPs used in _set_routs_on_dut | albertovillarreal-keys | failed after our `/azp run` (2026-12-11) |  |
| [#26389](https://github.com/sonic-net/sonic-mgmt/pull/26389) | Add Juniper-QFX5241-64-OD/QD hwsku to Broadcom testbed variables in master | SaiYasaswiniP | failed after our `/azp run` (2026-12-11) |  |
| [#26476](https://github.com/sonic-net/sonic-mgmt/pull/26476) | tests/vlan: add static L2 forwarding tests (mac-learning, BUM flood, static FDB) | AnantKishorSharma | failed after our `/azp run` (2026-12-11) |  |
| [#26530](https://github.com/sonic-net/sonic-mgmt/pull/26530) | master: Clean up conditional mark | wrideout-arista | failed after our `/azp run` (2026-12-12) | **Do not send (note a):** the infra failure we retracted on 12-10 is back on the list |
| [#26837](https://github.com/sonic-net/sonic-mgmt/pull/26837) | Fix EOS fanout speed parsing | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#26862](https://github.com/sonic-net/sonic-mgmt/pull/26862) | Increase timeout for zero routes after shutting down bgp on large topos | arista-nwolfe | failed after our `/azp run` (2026-12-11) |  |
| [#26970](https://github.com/sonic-net/sonic-mgmt/pull/26970) | [snappi] get_queue_scheduler_weight_dict: support VOQ compound QUEUE keys | YatishSVC | failed after our `/azp run` (2026-12-11) |  |
| [#27244](https://github.com/sonic-net/sonic-mgmt/pull/27244) | Fix multi-hop reboot log analyzer initialization | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal | failed after our `/azp run` (2026-12-12) | We posted Request changes 12-11 ([second batch](#second-batch-30)) |
| [#27559](https://github.com/sonic-net/sonic-mgmt/pull/27559) | Stabilize VXLAN PTF packet collection | zypgithub | failed after our `/azp run` (2026-12-11) |  |
| [#27766](https://github.com/sonic-net/sonic-mgmt/pull/27766) | [dualtor] Generalize mux.service start-limit recovery across shared fixtures | xwjiang-ms | failed after our `/azp run` (2026-12-11) | Edits the same line as #27413 (in Your decisions) |
| [#27811](https://github.com/sonic-net/sonic-mgmt/pull/27811) | [tunnel]: Add IP-in-IP and VXLAN tunnel object scale tests | zjswhhh | failed after our `/azp run` (2026-12-11) |  |
| [#27816](https://github.com/sonic-net/sonic-mgmt/pull/27816) | [dualtor]: Add IPv6 tunnel memory leak coverage | theasianpianist | failed after our `/azp run` (2026-12-11) |  |
| [#27868](https://github.com/sonic-net/sonic-mgmt/pull/27868) | snappi: check fabric counters across DNX chassis | dlanov | failed on current code (2026-12-12) | Author rebased and asked for review 12-10 (see re-evaluate) |
| [#27900](https://github.com/sonic-net/sonic-mgmt/pull/27900) | Fix dict_keys error under ansible-core 2.19+ | gshemesh2 | failed after our `/azp run` (2026-12-11) |  |
| [#27955](https://github.com/sonic-net/sonic-mgmt/pull/27955) | [bgp] Resolve receive ports from configured topology | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#27992](https://github.com/sonic-net/sonic-mgmt/pull/27992) | [snappi] Fix fabric counter checks for non-chassis DNX DUTs and cards outside --host-pattern | amitpawar12 | failed after our `/azp run` (2026-12-12) | Author pushed `dfea2b6` 12-10 and said the changes are made; vmittal-msft re-review pending (see re-evaluate) |
| [#28048](https://github.com/sonic-net/sonic-mgmt/pull/28048) | Ignore syncd invalid SAI API query logs | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#28104](https://github.com/sonic-net/sonic-mgmt/pull/28104) | [snappi]SRv6 snake test initial commits | hubogee | failed after our `/azp run` (2026-12-10) |  |
| [#28236](https://github.com/sonic-net/sonic-mgmt/pull/28236) | Ensure threshold range binary search algorithm doesn't stop premature… | rgarofano-arista | failed after our `/azp run` (2026-12-11) |  |
| [#28891](https://github.com/sonic-net/sonic-mgmt/pull/28891) | [Mellanox]refractor pfc_gen to read directly from sysfs for specified interfaces | wenjwang-nv | failed after our `/azp run` (2026-12-11) |  |
| [#28954](https://github.com/sonic-net/sonic-mgmt/pull/28954) | [LogAnalyzer] Ignore VS management NIC reset false positives | mssonicbld | failed after our `/azp run` (2026-12-11) | Bot-authored (mssonicbld) |
| [#29035](https://github.com/sonic-net/sonic-mgmt/pull/29035) | Skip dualtor PTF autouse fixtures on the L3 EVPN MH topologies with ptf_emulated_lacp_hosts | shiviprakash | failed on current code (2026-12-12) |  |
| [#29037](https://github.com/sonic-net/sonic-mgmt/pull/29037) | [fib]: Reduce FT2 ECMP and negative IP-in-IP sampling | bingwang-ms | failed after our `/azp run` (2026-12-11) | deerao02 approved 12-10 (see re-evaluate) |
| [#29067](https://github.com/sonic-net/sonic-mgmt/pull/29067) | [evpn_mh]: sonic-mgmt eVPN MH Test Coverage | srajarajendran | failed on current code (2026-12-12) | Last run 12-12 is after the author's 12-10 lint push, so it is probably on the new head (note c); see re-evaluate |
| [#29082](https://github.com/sonic-net/sonic-mgmt/pull/29082) | [testbed]: Generate Generic HWSKU ports through standard deployment | xwjiang-ms | failed on current code (2026-12-12) |  |
| [#29103](https://github.com/sonic-net/sonic-mgmt/pull/29103) | [Test Case] Add BMC firmware upgrade tests | weiguo-nvidia | failed on current code (2026-12-12) | Author resolved conflicts and asked for another look 12-11 (see re-evaluate) |
| [#29124](https://github.com/sonic-net/sonic-mgmt/pull/29124) | [snappi][pfc] New testcase PFC storm ingress stall - change PFC quanta, and PFC pps | amitpawar12 | failed after our `/azp run` (2026-12-11) | Same author as #27992, who correctly flagged the 12-09 infra outage |
| [#29184](https://github.com/sonic-net/sonic-mgmt/pull/29184) | get_namespace_ids() incorrectly parsing CONFIG_DB dict | kenneth-arista | failed after our `/azp run` (2026-12-11) | jchanArista asked for a 2026-07 backport 12-11 (see re-evaluate) |
| [#29299](https://github.com/sonic-net/sonic-mgmt/pull/29299) | ansible: add custom_vm_mem_size/custom_vm_mem_swap_size for cEOS VM sizing | JibinBao | failed on current code (2026-12-12) |  |
| [#29309](https://github.com/sonic-net/sonic-mgmt/pull/29309) | Add SPC6+ service-port buffer coverage in qos tests | echuawu | failed after our `/azp run` (2026-12-11) |  |
| [#29343](https://github.com/sonic-net/sonic-mgmt/pull/29343) | [ospf][vpp] Enable existing OSPF and BFD tests on t0-vpp | nhegde-microsoft | failed on current code (2026-12-12) | Author fixed our findings 12-10 (see re-evaluate) |
| [#29398](https://github.com/sonic-net/sonic-mgmt/pull/29398) | [vlan] test_vlan_ping: use one ASIC's VLAN and uplink on isolated topologies | YatishSVC | failed on current code (2026-12-12) |  |
| [#29424](https://github.com/sonic-net/sonic-mgmt/pull/29424) | [pfcwd] Skip ports without PFC when building test ports | xixuej | failed after our `/azp run` (2026-12-11) |  |
| [#29516](https://github.com/sonic-net/sonic-mgmt/pull/29516) | [gnmi] Add tests for gNOI System.Traceroute | wumiaont | failed on current code (2026-12-11) | Depends on open #29515 (see re-evaluate) |
| [#29553](https://github.com/sonic-net/sonic-mgmt/pull/29553) | [vlan][fdb] Run the VLAN/portchannel test setup on one ASIC on isolated topologies | YatishSVC | failed on current code (2026-12-12) |  |
| [#29590](https://github.com/sonic-net/sonic-mgmt/pull/29590) | Add bgp-evpn-mh-lacp-dtor topology for L3 EVPN multihoming (L3EvpnMH) | shiviprakash | failed on current code (2026-12-10) |  |
| [#29689](https://github.com/sonic-net/sonic-mgmt/pull/29689) | [bgp] Run dual ASN, max route and route/neighbor learning tests on multi-ASIC DUTs | YatishSVC | failed on current code (2026-12-12) |  |
| [#29710](https://github.com/sonic-net/sonic-mgmt/pull/29710) | Pr 25223 updated cRPD files | suvemula537 | failed on current code (2026-12-12) | Same author as #25223 (cRPD files) |
| [#29753](https://github.com/sonic-net/sonic-mgmt/pull/29753) | [testbed] Add VS testbed with 2 isolated front-end ASICs | YatishSVC | failed on current code (2026-12-12) |  |
| [#29777](https://github.com/sonic-net/sonic-mgmt/pull/29777) | [common] Declare inter-ASIC forwarding as a topology capability | jchanArista | failed on current code (2026-12-12) |  |
| [#29798](https://github.com/sonic-net/sonic-mgmt/pull/29798) | [loganalyzer] Ignore routine Ansible module invocation INFO logs matching .ERR in temporary filenames | xwjiang-ms | failed after our `/azp run` (2026-12-11) |  |
| [#29807](https://github.com/sonic-net/sonic-mgmt/pull/29807) | [gcu] Support isolated multi-ASIC topologies in VLAN, PortChannel and Loopback interface tests | YatishSVC | failed after our `/azp run` (2026-12-11) |  |
| [#29821](https://github.com/sonic-net/sonic-mgmt/pull/29821) | [loganalyzer] Ignore transient monit rsyslog zombie process error | Pterosaur | failed after our `/azp run` (2026-12-11) |  |
| [#29831](https://github.com/sonic-net/sonic-mgmt/pull/29831) | [dns] Run dns_resolv_conf and migrate_dns tests on multi-ASIC DUTs | YatishSVC | failed on current code (2026-12-12) | **In [Your decisions](#your-decisions) as Approve**; CI now fails on current code |
| [#29846](https://github.com/sonic-net/sonic-mgmt/pull/29846) | [system] Support isolated multi-ASIC topologies in iface_namingmode, ssh, golden_config and auto_techsupport tests | YatishSVC | failed on current code (2026-12-12) |  |
| [#29853](https://github.com/sonic-net/sonic-mgmt/pull/29853) | Update alpine Docker tag to v3.25 (master) | app/renovate | failed on current code (2026-12-12) | Author is the Renovate bot: a notice to a bot does nothing, your call |

### Conflict pings (3)

| PR | Title | Author | Last CI | Note |
|----|-------|--------|---------|------|
| [#29319](https://github.com/sonic-net/sonic-mgmt/pull/29319) | Prevent unintended power API base collection in PDB tests | xwjiang-ms | 2026-12-11 (pass) | **Change to a close request** (note b): superseded by merged #28029, as is #29318 |
| [#29352](https://github.com/sonic-net/sonic-mgmt/pull/29352) | Fix github issue #29220 | echuawu | 2026-11-30 (fail) | Author answered our CI notice 12-10: says the failing check is optional (note d) |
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

**Infrastructure holds: 40** PRs with a CI failure whose build timeline is unavailable (build-infra problem); no author notice is planned until the pipeline recovers.

<a id="deep-review-results-2026-12-11"></a>

## Deep-review results

Three batches: the [2026-12-11 first pass](#2026-12-11-first-pass-121) (121), the [second batch](#second-batch-30) (30, 12-11) and the [2026-12-13 batch](#2026-12-13-batch-62) (62).

### 2026-12-11 first pass (121)

The whole queue is done: **121 deep reviews posted** today (115 new, 6 re-reviews: #17940, #23283, #27040, #27207, #27819, #29669), each as a brb review pinned to the head reviewed. 103 went out as Request changes and 18 as Comment. Every one is logged in `actions.jsonl`. GitHub re-checked 2026-12-11: all 121 still open, no head has moved, and no one has replied since our review. (Later that day #29850's author pushed; it was re-reviewed in the [second batch](#second-batch-30).)

Approve, Reject and Get-another-opinion rows are also in [Your decisions](#your-decisions). The Request-changes groups are waiting on their authors; nothing for you to do unless they answer. Each PR links to its brief.

### Approve (posted as Comment; your decision) (17)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#23937](#pr-23937) | Add test_techsupport_ssd_dump to check ssd.dump | fzjalfred / Nvidia / High | Partial (Mellanox HW only) | Approve | Comment (r1) | Correct Nvidia-on-Nvidia coverage, product facts check out; ssd_size > 0 check can't fail (non-blocking) |
| [#25591](#pr-25591) | [memory utilization] Add SN6600 t0 and t1 HWSKUs to memory utilization dependence | AntonHryshchuk / Nvidia / Expert | No (vendor HW) | Approve | Comment (r1) | One-line own-vendor mapping of real SKUs to existing SN6600 thresholds; zebra two-tier note non-blocking |
| [#25914](#pr-25914) | Adding support to Delta PSU 322285 in test_sensors | gshemesh2 / NVIDIA / Medium | No (vendor HW) | Approve | Comment (r1) | Raw PMBus labels match what buildimage generates for an unlisted PN; vendor-own-HW exception covers CI gap |
| [#26158](#pr-26158) | [bgp]: Move ping neighbor skip to conditional mark | StormLiangMS / Microsoft / Expert | Partial (gate only) | Approve | Comment (r1) | Correct, minimal relocation of a long-standing skip to collection time; maintainer approved at head |
| [#26699](#pr-26699) | Fix asymmetric lower-bound margin for wm_pg_shared_lossy on SPC4 and later | AharonMalkin / Nvidia / High | No (vendor HW) | Approve | Comment (r1) | Narrow vendor-owned tolerance mirroring accepted upper margin; non-blocking ask for observed shortfall data |
| [#26808](#pr-26808) | [route] Skip IPv4 static route config-reload test on IPv6-only topology | yxieca / Microsoft / Expert | Partial (dual-stack t0 only) | Approve | Comment (r1) | Correct applicability skip (IPv4 test crashes on -v6- topos); _ipv6 companion keeps coverage; v6 branch unrun |
| [#27152](#pr-27152) | [tests/bgp] Set VNET VXLAN ttl_mode=pipe for Cisco-8000 platforms | mike-dubrovsky / Cisco / High | No (vendor HW) | Approve | Comment (r1) | cisco-8000-scoped, matches merged #26084; product support verified on master and 202605; vendor-HW exception |
| [#27184](#pr-27184) | [bgp] Cache EosHost.is_multiagent to avoid cEOS mgmt-SSH storm during BGP session flaps | YatishSVC / Microsoft / High | Yes (KVM bgp flap tests) | Approve | Comment (r1) | Minimal, correct memoization; failed probes retried; changed path exercised by KVM CI. Only nit: trailers |
| [#27253](#pr-27253) | [bgp] Exclude supervisor no-op DUTs from prefix_list tests | xwjiang-ms / Microsoft / Expert | Partial (False path only) | Approve | Comment (r1) | Correct, harmless guard mirroring the CLI's supervisor skip; changes selection on no in-tree platform |
| [#27298](#pr-27298) | tests/autorestart: improve test_supervisor_listener_syslog_reconnects robustness | xq9mend / unknown / Low | Yes | Approve | Comment (r1) | Correct one-assert tightening (listener PID unchanged) matching its Step 6 comment; CI green |
| [#27321](#pr-27321) | [copp] Fix libssl-dev install conflict with FIPS libssl3t64 on trixie | AntonHryshchuk / NVIDIA / Expert | Partial (+ HW) | Approve | Comment (r1) | Sound fallback hardening with HW logs for changed block; description overstates reach (INCLUDE_FIPS, #27726) |
| [#27819](#pr-27819) | [Test Plan]: Add test plan for BMC graceful shutdown | weiguo-nvidia / Nvidia / Expert | N-A (doc) | Approve | Comment (r2) | Round-1 asks resolved; non-blocking: success cases should pin graceful_shutdown_timeout (upgrades keep 0) |
| [#28865](#pr-28865) | [conditional_mark] Remove stale vs t2 skip for non-existent gnmi/test_fr.py | YatishSVC / Microsoft / High | N-A (config) | Approve | Comment (r1) | Dead conditional-mark key for a module that never existed; removal un-skips nothing |
| [#29669](#pr-29669) | vpp: enable packet_trimming and test_cacl_application in t0-vpp | yue-fred-gao / Cisco / High | Yes | Approve | Comment (r2) | Hash-helper change reverted; six t0-vpp lines mirror t1-lag-vpp and passed gating t0-vpp run (0 fail) |
| [#29797](#pr-29797) | [wred] Clean up SRv6 static route after each test case | xixuej / NVIDIA / High | No (HW evidence ok) | Approve | Comment (r1) | Correct, minimal finalizer; `config route del` mirrors the add; HW evidence covers both files |
| [#29801](#pr-29801) | [route]: Check staticroutebfd with a blackhole-only static route | yyynini / Microsoft / Expert | Yes (+ HW runs) | Approve | Comment (r1) | Decisive regression guard for staticroutebfd crash (#22344); fails pre-fix two ways; only doc nits |
| [#29836](#pr-29836) | [ci/impacted_area]: Estimate new scripts' running time from other checkers | lolyu / Microsoft / Expert | Yes (own CI ran it) | Approve | Comment (r1) | Small, correct, validated on all 12 checkers in its own CI; latent skip-only near-0s estimate (non-blocking) |

### Get another opinion (your decision) (1)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#28955](#pr-28955) | [fanout]: Make Cisco fanout trap-clear service idempotent and verify the traps | wsycqyz / Microsoft / Expert | No (Cisco fanout HW) | Get another opinion | Request changes (r1) | Non-Cisco rewrite of Cisco fanout service; conflicts with Cisco's open #25307; needs Cisco owner ack |

### Reject (your decision) (2)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#26923](#pr-26923) | [bgp]: Reset service start-rate counter before restart | srajarajendran / Cisco / Unproven | N-A (empty diff) | Reject | Comment (r1) | Empty net diff: identical fix already merged in #26942; close as superseded |
| [#28879](#pr-28879) | Add dummy Azure Pipelines marker | mssonicbld / unknown (automation) / Expert | N-A (doc, .md filtered) | Reject | Request changes (r1) | Self-described dummy PR adding two orphan marker files; approved and auto-merge-qualified, should be closed |

### Request changes: evidence request (waiting on author) (27)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#21243](#pr-21243) | Fix invalid_interval and invalid_password test cases in wol | veronica-arista / Arista / High | No (mx/m0 only, skipped) | Request changes (evidence) | Request changes (r1) | Claimed failure not reproducible against upstream wol source on any branch; asks for failing log/image |
| [#23283](#pr-23283) | test_qos_sai: prevent cascading failures after fixture error | darius-nexthop / NextHop / Medium | Partial (happy path only) | Request changes (evidence) | Request changes (r1) | Failure path (seed ERROR, derivatives XFAIL) never run outside mocked unit tests that CI does not collect |
| [#24009](#pr-24009) | [tests/common]: Respect ansible_port in paramiko SSH connections | bhaishah / Cisco / Unproven | Partial (default path only) | Request changes (evidence) | Request changes (r1) | Undescribed proxy half: dead sock reused after reboot, IPv6 fallback hits IPv4, unbracketed -W; no HW run |
| [#24656](#pr-24656) | Support range-based QUEUE config keys in qos_sai_base.py. | bchovva / Marvell / Medium | Partial (range branch untested) | Request changes (evidence) | Request changes (r1) | Shared QoS base change; CI never runs the range-key branch, needs range-key HW log; misses multi-port keys |
| [#25171](#pr-25171) | bgp: fix test_bgp_vnet setup failure on topologies without a Vnet2 dynamic peer | nsoma26 / Cisco / Low | Partial (new branch uncovered) | Request changes (evidence) | Request changes (r1) | Guard clears setup error, but dynamic-peer tests still fail on t0-isolated-d32u32s2 (empty peer, no LAGs) |
| [#25266](#pr-25266) | 25261: [EosHost] stale Ansible connection vars cause EOS auth failures and wrong VM in parallel BGP tests | KarthikH1993 / unknown (Cisco?) / Low | Partial (cEOS; no HW) | Request changes (evidence) | Request changes (r1) | Both fixes look like no-ops (reset_connection closes nothing, deepcopy redundant); description mismatches diff |
| [#25368](#pr-25368) | Fix edit of parameter skip_xcvrd_cmis_mgr for fanout | AntonHryshchuk / Nvidia / Expert | No (fanout.yml not in CI) | Request changes (evidence) | Request changes (r1) | Fix is right, but the claimed master/202611 test never loads the edited files; needs fanout deploy log |
| [#25719](#pr-25719) | [pfcwd] Avoid EOS fanout shell for PFC storm hwsku lookup | xwjiang-ms / Microsoft / Expert | No (vs returns early) | Request changes (evidence) | Request changes (r1) | Removing the shell call likely just moves the Python-3.8 failure to the next stat/file/copy call on the fanout |
| [#25788](#pr-25788) | [gnmi] Fix CRL server creation in mgmtIpv6Only setups | vitor-arista / Arista / High | Partial (IPv4 mgmt only) | Request changes (evidence) | Request changes (r1) | Fix correct and low-risk, but the mgmt-IPv6-only path in shared tests/common code never runs in CI |
| [#26562](#pr-26562) | [pc] Skip higher LAG ID test before PTF setup | xwjiang-ms / Microsoft / Expert | Partial (T2 VOQ path not in CI) | Request changes (evidence) | Request changes (r1) | Correct lazy ptfadapter reorder, but only py_compile shown; CI can't reach the T2 VOQ path |
| [#26621](#pr-26621) | Fix pfc watchdog wrong configuration on cacl test on lossy only skus | AharonMalkin / Nvidia / High | Partial (branch unreached) | Request changes (evidence) | Request changes (r1) | New lossy-SKU branch never runs in CI (vlab not in LOSSY_ONLY_HWSKUS); no run, SKU or symptom shown |
| [#26734](#pr-26734) | [platform_api] add supervisor readiness check before waiting for port | rotem-zahavi-NV / NVIDIA / Unproven | Partial (happy path only) | Request changes (evidence) | Request changes (r1) | RUNNING poll returns ~1s after spawn (startsec typo); only the 10s->30s port wait fixes slow import; no HW log |
| [#26787](#pr-26787) | Wait for sensord restart after supervisorctl | xwjiang-ms / Microsoft / Expert | No (physical-only paths) | Request changes (evidence) | Request changes (r1) | Fix is correct (startsecs=0 race) but KVM never reaches either line; asks one physical-DUT pass |
| [#26788](#pr-26788) | [dualtor_io] Improve reboot disruption sampling | xwjiang-ms / Microsoft / Expert | No (skipped on vs) | Request changes (evidence) | Request changes (r1) | Validation pending; ~33.9 s reading at 5.6 s sampling implies ~22-34 s outage, so 0.01 s may still fail |
| [#26930](#pr-26930) | test_intf_fec: Add support for platform x86_64-nokia_ixr7220_h6_128-r0 | bingwang-ms / Microsoft / Expert | No (skipped on VS) | Request changes (evidence) | Request changes (r1) | No H6-128 hardware run and non-vendor author; substring also enables eight other IXR7220 platforms |
| [#26951](#pr-26951) | Fix AnsibleHostBase: set self.hostname first so real host-construction errors are not masked | xwjiang-ms / Microsoft / Expert | Partial (failure path untested) | Request changes (evidence) | Request changes (r1) | Harmless reorder, but no reachable path where it changes the reported ValueError; need traceback or unit test |
| [#27014](#pr-27014) | [vrf] Account for VRF\|default row in CONFIG_DB | nsoma26 / Cisco / Medium | No (file skipped; #21700) | Request changes (evidence) | Request changes (r1) | APPL_DB skip rests on a premise false upstream (vrfmgrd writes VRF_TABLE:default); never run on a testbed |
| [#27098](#pr-27098) | [generic_config_updater] Ignore expected empty BGP prefix log | xwjiang-ms / Microsoft / Expert | No (VS skip, loganalyzer off) | Request changes (evidence) | Request changes (r1) | Ignore now global but CI can't reach the fixture; need non-Cisco t1 HW run and the actual syslog line |
| [#27114](#pr-27114) | [hash_test] Increase sporadic-loss retry from 2 to 3 for NVGRE/VxLAN hash tests | gshemesh2 / Nvidia / Medium | No (PTF skipped on KVM) | Request changes (evidence) | Request changes (r1) | Cited RC76 failure is on 202605, which lacks #26083 retry; no master/202611 evidence tries=2 is insufficient |
| [#27252](#pr-27252) | Skip srv6/test_srv6_static_config.py on Marvell Teralynx (SRv6 not supported) | NAVINAAAA / unknown (personal gmail) / Unproven | No (Teralynx-only term) | Request changes (evidence) | Request changes (r1) | Skip rests on unevidenced 'no SRv6 on Teralynx'; asserts are control-plane only; need failing log |
| [#27277](#pr-27277) | [smartswitch] Add t1-d96u4 topology and Mellanox-SN4280-O4X96 HWSKU | fzjalfred / Nvidia / High | Partial (shared ansible paths not) | Request changes (evidence) | Request changes (r1) | Shared ansible changes (converger readdressing for 78+-peer cEOS topos, exabgp update) with no evidence |
| [#27338](#pr-27338) | [vxlan] Skip v4-outer encap types for test_vxlan_ecmp and test_vxlan_crm on v6-only topos | AntonHryshchuk / Nvidia / Expert | No (no v6-only topo) | Request changes (evidence) | Request changes (r1) | Correct skip, but v6-only branch never runs in CI; two sibling vxlan fixtures fail the same way |
| [#27437](#pr-27437) | [snmp] Skip recirculation RIF in error/discard interface selection | YatishSVC / Microsoft / High | Partial (new branch untaken) | Request changes (evidence) | Request changes (r1) | No HW pass for a branch CI never takes; stated root cause contradicts snmpagent source |
| [#27496](#pr-27496) | Display bgp counters along with PTF capture for better debugging in case of failure | DeekshaBhandary / unknown / Unproven | Partial (dump path never runs) | Request changes (evidence) | Request changes (r1) | Code is correct and harmless, but the failure-only dump path has never been shown to run; asks for one log |
| [#27705](#pr-27705) | Fix autostate CMIS loganalyzer ignore | xwjiang-ms / Microsoft / Expert | Partial (cisco-8000 branch unrun) | Request changes (evidence) | Request changes (r1) | Cisco-only ignore never runs in KVM; asks HW run or Cisco SME; real gap is stale common-ignore line 330 |
| [#29643](#pr-29643) | [transceiver] Add VDM Adv TC1 and S1 tests | pnakka28 / Microsoft / High | No (ptp topology only) | Request changes (evidence) | Request changes (r1) | Only HW run predates f7509a1, which moved every freshness watermark after the operation; re-run at head needed |
| [#29800](#pr-29800) | [memory_utilization] Raise monit memory_usage high threshold for Mellanox SN3800 | Pterosaur / Microsoft / Expert | No (VS HWSKU in CI) | Request changes (evidence) | Request changes (r1) | Correct 75% calibration matching 8 GB peers, but no real SN3800 run; only 0.8pp over observed 74.2% spike |

### Request changes: hold for another PR (waiting on author) (7)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#25896](#pr-25896) | [acl] Add tests for the POLICER_ACTION ACL rule action | AnantKishorSharma / HPE (Juniper) / Medium | No (12/13 skip on vs) | Request changes (hold) | Request changes (r1) | Config-reload case fails on master until buildimage#27859 (YANG leaf) lands; no module capability gate |
| [#26337](#pr-26337) | Add SRM test plan | akumarko / Capgemini / Unproven | N-A (doc) | Request changes (hold) | Request changes (r1) | Tested feature does not exist in buildimage and its HLD (SONiC#2374) is unmerged; hold until it lands |
| [#26758](#pr-26758) | Add VIAVI sonic-mgmt docker container solution | xhe-viavi / VIAVI Solutions / Unproven | N-A (container, not built) | Request changes (hold) | Request changes (r1) | Default STC 5.62 image can't load on master (version map 4.x only) until #26829 lands or is folded in |
| [#27040](#pr-27040) | [snappi][rocev2] TC3: DCQCN congestion control test for AI traffic | vikumarks / Keysight Technologies / Medium | No (IxNetwork HW) | Request changes (hold) | Request changes (r2) | NameErrors until #29644 merges; posted 12-pass run is not from this head (4095 vs 4094 cap); body unchanged |
| [#27116](#pr-27116) | [dhcp_relay]: Restore IPv6 relay test state after failures | Xichen96 / Microsoft / Expert | Partial (v6 skipped on vs) | Request changes (hold) | Request changes (r1) | Stacked on open #26531 and #27115; squash-merging now lands their changes under this title |
| [#28675](#pr-28675) | [snappi][rocev2] TC10: Link failover / recovery on a leaf-spine | vikumarks / Keysight / Medium | No (snappi HW; 4/4 HW passes) | Request changes (hold) | Request changes (r1) | Can't run on master until #29644 merges (helpers undefined, start_stop TypeError); fixed 5 s settle sleeps |
| [#29850](#pr-29850) | [transceiver]: Verify boot-scoped CMIS startup adoption | az-pz / Microsoft / High | No (PTP HW only) | Request changes (hold) | Request changes (r1); r2 in [second batch](#second-batch-30) | Consumes STATE_DB cmis_default_adopted_boot_id that only unmerged platform-daemons#1020 produces; no HW run |

### Request changes (waiting on author) (67)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#17940](#pr-17940) | [ansible]: Add generate hosts script | Pterosaur / Microsoft / Expert | No (tests never run) | Request changes | Request changes (r1) | Both default invocations fail: repo CSVs share 10.251.0.234 (rc=1) and stock /etc/hosts ::1 localhost aborts |
| [#21430](#pr-21430) | XFAIL few test cases in test_vrf.py::TestVrfDeletion having a known bug | peteranish / Marvell / Medium | No (module skipped on vs) | Request changes | Request changes (r1) | xfail hides a failure master already fixed in the test (#24864, #22389); backport those instead |
| [#21502](#pr-21502) | [AI - Snappi] FCS Error Handling Test | vikumarks / Keysight / Medium | No (Snappi HW) | Request changes | Request changes (r1) | sudo portstat -j after sonic-clear prints 'Last cached time' before JSON, so json.loads fails every case |
| [#21652](#pr-21652) | [arp] Cleanup leftover PTF IP in test_neighbor_mac to unbreak FDB MAC learning | Yogapriya-cisco / Cisco / Medium | Yes (t1-lag, t1-lag-vpp) | Request changes | Request changes (r1) | IP delete runs only on the pass path; asserts before yield skip it, so wrap setup in try/finally |
| [#22236](#pr-22236) | [Test Plan] [Smartswitch] Testplan for Smartswitch DPU Fastpath ICMP redirect feature | seveerap79 / AMD Pensando / Low | N-A (doc) | Request changes | Request changes (r1) | TC5 can't detect a wrongly accepted redirect and never defines 'invalid'; anders' 3 asks still open |
| [#23103](#pr-23103) | [tests/everflow]: Fixed issue with Everflow on UpperSpine router | aakashtiwari2630-max / Cisco / High | No (vendor HW) | Request changes | Request changes (r1) | Keys on UpperSpineRouter role, not single-DUT; changes TTL expectation for every vendor on 8223-only evidence |
| [#23208](#pr-23208) | Fix VxLAN ECMP test cleanup and loganalyzer | rejithomas-arista / Arista / Medium | Yes (t1-lag, t1-lag-vpp) | Request changes | Request changes (r1) | Teardown `config interface startup` fixes a down state nothing causes; ignore regex matches a removed log |
| [#23210](#pr-23210) | Wait for route programming after stress link flap test | rejithomas-arista / Arista / Medium | Yes | Request changes | Request changes (r1) | New route_check/monit waits fall through silently on timeout; should pytest_assert(wait_until(...)) |
| [#23746](#pr-23746) | [snappi] New DWRR and WRED test cases | hubogee / unknown / Unproven | No (snappi tgen, skipped) | Request changes | Request changes (r1) | WRED cases need scheduler weights stock qos_config.j2 never creates; KeyError before any traffic |
| [#24076](#pr-24076) | [test/lldp] Ignore transient BRCM FEC counter errors in LLDP flap tests | thisptr-sh / Microsoft / Expert | Partial (VS, no BRCM logs) | Request changes | Request changes (r1) | Pattern 3 is a vendor-agnostic port-counter NOT_SUPPORTED ignore; scope to Broadcom and anchor `: -2` |
| [#24112](#pr-24112) | [upgrade_sonic][chassis]: reboot sup seperately | liamkearney-msft / Microsoft / High | No (chassis playbook) | Request changes | Request changes (r1) | No run evidence for shared ansible playbook; documented no-testbed -l path aborts (testbed_facts undefined) |
| [#24331](#pr-24331) | [vrf] Support topologies with Ethernet links and no PortChannels | thisptr-sh / Microsoft / Expert | No (module skipped) | Request changes | Request changes (r1) | Dynamic BGP_NEIGHBOR VRF split disagrees with hardcoded PortChannel split: 6-VM t0-16 regression |
| [#24520](#pr-24520) | [Cisco] Fix watermark queue test for all ports | dcaugher / Cisco / High | No (cisco-8000 HW only) | Request changes | Request changes (r1) | Retry loop also retries lower-bound misses, masking real SAI watermark under-reporting |
| [#24553](#pr-24553) | [Test gap] Verify flow counters increment with traffic in `test_route_flow_counter.py` | Javier-Tan / unknown / Expert | No (skipped on vs/vpp) | Request changes | Request changes (r1) | Never runs in CI with no HW-pass log; new IndexError on t1-isolated-d128/d32 upstream-port pick |
| [#24622](#pr-24622) | qos: use unfiltered port pool for qosParams in updateTestPortIdIp | XuChen-MSFT / Microsoft / Expert | No (hdrm tests skip on VS) | Request changes | Request changes (r1) | Same-ASIC exclusion (qos_sai_base.py:820-823) rewrites valid hdrm ports everywhere; breaks dnx headroom tests |
| [#24842](#pr-24842) | Fix test_static_route_ecmp flaky failure due to async hardware forwarding after config reload | prhoskot / Cisco / Unproven | Partial (+ HW) | Request changes | Request changes (r1) | Shared static_route_context hunk adds a 300 s retry window to warm-reboot tests too; no HW evidence of the lag |
| [#24867](#pr-24867) | Check for dhcp-server before loading to config_db. | KarthikH1993 / not stated / Low | No (path never exercised) | Request changes | Request changes (r1) | Fix is right but new branch never ran (VS never sets has_sonic_dhcpv4_relay); sibling vrf template unfixed |
| [#24996](#pr-24996) | [bgp] Wait for Zebra RIB convergence before asserting route counts in test_bgp_speaker | lipxu / Microsoft / Expert | Yes (t0; race not on KVM) | Request changes | Request changes (r1) | Wait runs between memory baseline and teardown sample, so it can't fix the frr_zebra alarm it targets |
| [#25162](#pr-25162) | Fix CRM ACL entry counter update | ytzur1 / Nvidia / High | Yes (KVM green) | Request changes | Request changes (r1) | Superseded by #25824/#26459 on master/202605/202611; new 10 s hard wait pre-empts the 60/90 s bulk waits |
| [#25179](#pr-25179) | [HA][smartswitch] HA Add Stress/Scale Testing | AkeelAli / unknown / Medium | No (opt-in stress, HW) | Request changes | Request changes (r1) | set_dead_dash_ha_scope writes owner=dpu on switch-owned DPUs; teardown reloads one DPU; no traffic asserts |
| [#25335](#pr-25335) | [Testplan]: Add ECN test plans for NUT testbed | r12f / not stated / Expert | N-A (doc) | Request changes | Request changes (r1) | Plans rest on wrong SONiC facts (trim in WRED_PROFILE, color via DSCP_TO_FC_MAP, ECN counters) and ignore PFC |
| [#25367](#pr-25367) | [dns/static_dns]: Restart host rsyslog after teardown config_reload to clear stale imrelp clients | sakshamkhurana21 / Microsoft / High | Partial (master image, no repro) | Request changes | Request changes (r1) | Root cause false on master (buildimage#29208 already restarts rsyslog); 202605-only workaround, unproven |
| [#25387](#pr-25387) | Fix test_bgp_speaker IPv6 nexthop ping6 failure due to NDP DAD race condition | prhoskot / Cisco / Unproven | Yes (flake, intermittent) | Request changes | Request changes (r1) | New fixed time.sleep(3) for PTF DAD; use nodad or poll tentative state; root-cause comment is wrong |
| [#25461](#pr-25461) | [testplan] Add gNMI Telemetry Abstraction Layer test plan | thisptr-sh / Microsoft / Expert | N-A (doc) | Request changes | Request changes (r1) | Gap table misclassifies OVR/BPS/UTIL already in COUNTERS_DB; documents adapter only in unlinked open PR #25462 |
| [#25464](#pr-25464) | [docs/snappi]: Add design for reusable Snappi stress test DUT-side telemetry | thisptr-sh / Microsoft / Expert | N-A (doc) | Request changes | Request changes (r1) | Sign-off design doc names DUT CLI sources that fail or lack the fields; percentiles over cumulative counters |
| [#25514](#pr-25514) | [tacacs]: Fix ssh_run_command hang on large Paramiko SSH output | Verma-Anukul / Cisco / Medium | Yes (not large-output repro) | Request changes | Request changes (r1) | command_complete never waits for channel EOF, so output after exit-status is dropped (yxieca's open ask) |
| [#25696](#pr-25696) | pc/test_lag_2.py: Fix LACP rate timing race condition | bingwang-ms / Microsoft / Expert | Partial (KVM, not lt2 HW) | Request changes | Request changes (r1) | Body describes a wait_until poll, but head adds a fixed sleep(35); also a global command_timeout 60->120 bump |
| [#25718](#pr-25718) | Handle unsupported PFCWD stop GCU operations | xwjiang-ms / Microsoft / Expert | Partial (+ HW) | Request changes | Request changes (r1) | Exact hwsku match vs GCU's Broadcom substring: test_stop_pfcwd newly fails on 27 hwskus incl. NH-4010/4220 |
| [#25720](#pr-25720) | Fix test_service_warm_restart test hang on real hardware | rminnikanti / Marvell / High | No (KVM skips path) | Request changes | Request changes (r1) | Thread.ident snapshot races reboot_dut; warm/fast-reboot can skip examine_flow and pass with zero downtime |
| [#26099](#pr-26099) | [acl/tc]: Add SET_TC (TC_ACTION) ACL rule action tests | AnantKishorSharma / HPE (Juniper) / High | Partial (dataplane skips on vs) | Request changes | Request changes (r1) | Dataplane test fails on dualtor (no mux toggle); only HW proof predates merged swss#5163 |
| [#26320](#pr-26320) | Fix golden config reload on MX topology | xwjiang-ms / Microsoft / Expert | Partial (no MX in CI) | Request changes | Request changes (r1) | Likely superseded by #26372/#26850 (live FEATURE read after reload); close unless repro on post-fix image |
| [#26374](#pr-26374) | [SmartSwitch] Prevent false memory utilization failures on SmartSwitch techsupport tests | rameshraghupathy / Cisco / Low | No (vendor HW) | Request changes | Request changes (r1) | New HWSKU entry lacks cmd/memory_check; autouse fixture KeyErrors, every test on the SKU errors at setup |
| [#26382](#pr-26382) | [doc] HLD: GoBGP-based PTF route-injection speaker | deepak-singhal0408 / Microsoft / Expert | N-A (doc) | Request changes | Request changes (r1) | HLD stale vs master: says bgp_speaker default exabgp; ptf_bgp_speaker defaults to gobgp on T2-class |
| [#26478](#pr-26478) | [dhcp_server][test] Verify grouped process alerts after CACL rebuild | Xichen96 / Microsoft / Expert | No (mx; HW run) | Request changes | Request changes (r1) | Post-rebuild phase can't fail: no catch-all DROP on stock testbed and RELP rides ESTABLISHED conntrack |
| [#26525](#pr-26525) | [dhcp_relay]: Model external and internal relay readiness | Xichen96 / Microsoft / Expert | Partial (+ HW, 1 test) | Request changes | Request changes (r1) | Relay teardown `config save` now runs before DHCP-server cleanup, persisting test config into config_db.json |
| [#26702](#pr-26702) | Fixing `SSLV3_ALERT_CERTIFICATE_EXPIRED` error happening during restapi tests | mramezani95 / Microsoft / High | No (restapi skipped in CI) | Request changes | Request changes (r1) | New openssl ca index never reset: one aborted run makes every later restapi run fail at CA self-sign |
| [#26752](#pr-26752) | docs: add BGP EVPN multihoming Octans test plan for dTor | shiviprakash / Microsoft / Low | N-A (doc) | Request changes | Request changes (r1) | Cast-out/startup and reload expectations don't match product; EVPN peering model disputed by HLD author |
| [#26785](#pr-26785) | Ignore benign omrelp connection error in syslog tests | xwjiang-ms / Microsoft / Expert | Yes (fix not exercised) | Request changes | Request changes (r1) | Re-lands ignore reverted by #24856 for hiding an outage; superseded by narrower 10014 global ignore (#28568) |
| [#26789](#pr-26789) | Skip reboot blocking-mode test on SmartSwitch | xwjiang-ms / Microsoft / Expert | Partial (skip branch uncovered) | Request changes | Request changes (r1) | Skip-to-green: blocking mode works on SmartSwitch; stub handle_smart_switch/midplane DHCP like watchdogutil |
| [#26829](#pr-26829) | spytest/tgen: Add VIAVI TestCenter Lab Server mode and multi-chassis support | xhe-viavi / VIAVI Solutions / Unproven | No (spytest not in CI) | Request changes | Request changes (r1) | tg_stc_map.py is a rewrite, not an extraction; drops handle= mapping, breaking STC traffic start/stop |
| [#26856](#pr-26856) | [bgp] Restart PTF ExaBGP after DUT reboot in bgp suppress-fib test | bdfriedman / Cisco / Unproven | No (module skipped) | Request changes | Request changes (r1) | ExaBGP restart wipes all topology routes and nothing re-announces them, breaking every later test |
| [#26871](#pr-26871) | [bgp] Restore CONFIG_DB on failed setup in test_bgp_router_id | sakshamkhurana21 / Microsoft / High | Partial (happy path only) | Request changes | Request changes (r1) | Best-effort teardown turns a real BGP restart failure green; wedged path leaves FRR out of sync with CONFIG_DB |
| [#26889](#pr-26889) | [snappi] Match traffic generator link training to each DUT port | YatishSVC / Microsoft / High | No (tgen HW only) | Request changes | Request changes (r1) | Unit tests NameError after rebase (pytest_require unstubbed), per atul/abhishekk; no HW run at head |
| [#26961](#pr-26961) | [drop_packets] Poll ACL drop counter instead of single fixed-interval read | YatishSVC / Microsoft / High | No (HW evidence given) | Request changes | Request changes (r1) | Code correct; rlhui's 202511 question unanswered 2 months and tracking issue #27599 not linked |
| [#27010](#pr-27010) | Use exact match in get_program_info to prevent false positives | nsoma26 / Cisco / Medium | Partial (dhcp path not in KVM) | Request changes | Request changes (r1) | Exact match misses group:prog lines for bare names, breaking critical-process recovery for dhcp programs |
| [#27084](#pr-27084) | Fix YANG validation empty patch input | xwjiang-ms / Microsoft / Expert | Yes (happy path, KVM) | Request changes | Request changes (r1) | Hardcoded /home/admin path in fleet-wide autouse fixture; sibling /dev/stdin call in multi_asic.py unfixed |
| [#27115](#pr-27115) | [dhcp_relay]: Wait for IPv6 relay readiness with uplinks down | Xichen96 / Microsoft / Expert | No (skipped on vs, #26645) | Request changes | Request changes (r1) | Uplink restore in finally discards per-interface results; defers to StormLiangMS's open CHANGES_REQUESTED |
| [#27121](#pr-27121) | [memory_utilization]: Skip absent containers/daemons quietly instead of warning | vvolam / Microsoft / Expert | Partial (DPU path not on KVM) | Request changes | Request changes (r1) | `or` silences a container that vanishes mid-test; skip only if missing from both snapshots (prabhataravind) |
| [#27145](#pr-27145) | [smartswitch]: Revalidate cached DPU NAT state | StormLiangMS / Microsoft / Expert | No (HW evidence supplied) | Request changes | Request changes (r1) | New unit test fails to import on current master; competing approved #28629 deletes the changed function |
| [#27187](#pr-27187) | Fix TACACS authorization denial message check | xwjiang-ms / Microsoft / Expert | Yes (widened branch untested) | Request changes | Request changes (r1) | "not authorized" means no TACACS server reached; accepting it lets the failover test pass on total outage |
| [#27203](#pr-27203) | [snappi]: HLD for test to measure impact of PFCWD timers and route programming | amitpawar12 / Nokia / High | N-A (doc) | Request changes | Request changes (r1) | Scenarios 1-2 report PFCWD detect/restore but never assert, so pass with PFCWD broken; HW-mode unhandled |
| [#27207](#pr-27207) | [snappi][rocev2] TC4: Add RoCEv2 storage congestion data-plane test (PFC vs DCQCN) | vikumarks / Keysight Technologies / Medium | No (snappi HW) | Request changes | Request changes (r2) | NameErrors on master until undeclared dependency #29644 merges; HW log predates current head's Q2 change |
| [#27214](#pr-27214) | [docs] Add EVPN VXLAN single-homing test plan | rraguraj / Cisco / High | N-A (doc) | Request changes | Request changes (r1) | Pre-check skips when VTEPs aren't oper_up (skip-to-green); SAG cases target config upstream SONiC lacks |
| [#27254](#pr-27254) | [route] Disable loganalyzer for basic static route tests | xwjiang-ms / Microsoft / Expert | Partial (failure is dualtor HW) | Request changes | Request changes (r1) | Blanket disable_loganalyzer on baseline static-route tests for one benign message; use targeted ignore_regex |
| [#27312](#pr-27312) | Fix GCU test_dhcp_relay transient orchagent errors in loganalyzer | Bharath-cisco / Cisco / Medium | No (VS skip; HW 8102) | Request changes | Request changes (r1) | Polled STATE_DB key clears before IntfsOrch drops the VLAN ref count, so the race stays open |
| [#27373](#pr-27373) | [secure_boot]: Test unsigned kernel module rejection | elybarneams / Microsoft / Medium | No (t0 lane always skips) | Request changes | Request changes (r1) | Duplicates and add/add-conflicts with author's own #27301 (newer version); author must pick canonical PR |
| [#27443](#pr-27443) | BGP Unnumbered (peer-group) Test Plan | sravan0211-ux / unknown / Unproven | N-A (doc) | Request changes | Request changes (r1) | Plan configures via vtysh with private peer-group; wiped on bgp restart/reboot, so TC5, TC13-15 can't pass |
| [#27571](#pr-27571) | [snmp] Validate error/discard counters on member ports for PortChannel RIF | YatishSVC / Microsoft per brief (labels triage-Cisco/triage-Nexthop) / High | Partial (T2 max-topo not in CI) | Request changes | Request changes (r1) | Root cause contradicted by snmpagent source; change drops LAG counter check on every PortChannel-RIF topology |
| [#27664](#pr-27664) | Fix snappi ICMP test fixture import | xwjiang-ms / Microsoft / Expert | No (snappi HW) | Request changes | Request changes (r1) | Correct one-line fix but byte-identical duplicate of author's own #29321; one must be closed |
| [#27731](#pr-27731) | [conditional_mark]: Skip saitests folder for BMC as they are unit tests | ediwibowo-msft / Microsoft / High | N-A (config only) | Request changes | Request changes (r1) | Behavioural no-op: `saitests` and `saitests/` match identical nodeids; claimed BMC fix undemonstrated |
| [#28165](#pr-28165) | Skip snappi fast reboot tests on SPC4 and later platforms | echuawu / Nvidia / Expert | No (snappi, parent skip) | Request changes | Request changes (r1) | `asic_gen not in [spc1-3]` also skips unclassified shipping SPC1-3 SKUs; congh-nvidia's 202605-scope ask open |
| [#28215](#pr-28215) | Adding tests for transceiver link behavior | Sutter-Pinewave / Pinewave / Low | No (ptp, not in PR gate) | Request changes | Request changes (r1) | TC2/TC3 omit required port_peers (#28393), so both raise TypeError on master; CI doesn't run them |
| [#28405](#pr-28405) | [snappi][rocev2] TC6: Add RoCEv2 QP/rank fairness under DCQCN data-plane test | vikumarks / Keysight / Medium | No (snappi HW) | Request changes | Request changes (r1) | Teardown finalizer passes bad kwarg to start_stop (TypeError swallowed); dual_q3q4 fairness vacuous at 4 ports |
| [#28426](#pr-28426) | [TestbedProcessing] Generate sonic_lab_pdu_links.csv and lab.yml from testbed-new.yaml | eyakubch / Cisco / Medium | No (ansible tooling, Rule 10) | Request changes | Request changes (r1) | Missing pdu_links section truncates the tracked hand-kept PDU CSV to its header on the default run |
| [#29094](#pr-29094) | [evpn-mh]: Add bridge-port protection test plan | prabhataravind / Microsoft / Expert | N-A (doc) | Request changes | Request changes (r1) | admin_mode assertions contradict HLD/swss#5070 (stays AUTO); TC11 'SWSS restart' also restarts teamd/syncd/bgp |
| [#29500](#pr-29500) | [platform_tests]: Restrict BMC API tests to BMC topology | ediwibowo-msft / Microsoft / High | No (platform_tests/api skipped on vs) | Request changes | Request changes (r1) | topology('bmc') leaves test_bmc.py with no runnable topology; every case skips (skip-to-green) |
| [#29810](#pr-29810) | [Dualtor] Mark icmp_offload snappi test for tgen topo only | harjotsinghpawra / Cisco / High | No (tgen not in PR CI) | Request changes | Request changes (r1) | Now selected on every vendor's tgen nightly with no ICMP_OFFLOAD_CAPABLE gate; no real tgen pass shown |

### Second batch (30)

A later 2026-12-11 dry run found 30 more PRs ready for deep review: 29 that went green after our 12-10 `/azp run`s, plus a re-review of #29850 (the author pushed after our morning review). **All 30 are posted** as brb reviews pinned to the head reviewed: 25 Request changes, 5 Comment. Every one is logged in `actions.jsonl`, and the Posted column links to the review on GitHub. The 5 Approves are also in [Your decisions](#your-decisions) and have briefs; the Request-changes rows link to the PR (no brief).

Worth your judgement even though they wait on the author: [#27313](https://github.com/sonic-net/sonic-mgmt/pull/27313) (rate cut may hide a product throughput ceiling), [#28203](https://github.com/sonic-net/sonic-mgmt/pull/28203) (would auto-close unfixed #28135), and [#29850](#pr-29850) (hold until sonic-platform-daemons#1020 lands).

#### Approve (posted as Comment; your decision) (5)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#27413](#pr-27413) | fix(dualtor): reset mux start limit before recovery | auspham / Microsoft / Expert | Partial (recovery branch unrun; + HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27413#pullrequestreview-6304014519) | Correct two-line `reset-failed` copying tor_failure_utils.py; asks for a log showing the recovery path ran (non-blocking) |
| [#27424](#pr-27424) | Fix is_bgp_route_synced to check bgpState for all BGP neighbors | AntonHryshchuk / Nvidia / Expert | Yes (t0-vpp, t1-lag-vpp) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27424#pullrequestreview-6304037721) | Correct stricter predicate; BGPMON/admin-shut peers would now time out; multi-ASIC follow-up (non-blocking) |
| [#27808](#pr-27808) | [route] Fix route consistency snapshot flake | LinJin23 / Microsoft / Medium | No for changed lines (+ chassis HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27808#pullrequestreview-6303841896) | Serial snapshot removes unsafe shared-dispatcher threads; chassis PR, review only, never merge |
| [#28099](#pr-28099) | Fix destructive CONFIG_DB updates in VXLAN test | nitin-kalavala / Cisco / Unproven | No (vendor HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28099#pullrequestreview-6303898145) | Table-level gNMI update replaces the whole table; key-scoped writes fix it; description nit only |
| [#28185](#pr-28185) | [generic_config_updater]: Give the apply-patch perf overhead term a safety margin | rimunagala / Microsoft / Low | Partial (+ HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28185#pullrequestreview-6303932819) | Flake fix with HW run on the new path; description understates the loosening; three nits (non-blocking) |

#### Request changes: evidence request (waiting on author) (8)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#27365](https://github.com/sonic-net/sonic-mgmt/pull/27365) | [dualtor] Add simulator latency metrics | xwjiang-ms / Microsoft / Expert | Partial (KVM dualtor) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27365#pullrequestreview-6304028437) | Changes simulator code every dualtor testbed deploys; no add-topo + sanity evidence (nic-side logs only) |
| [#27490](https://github.com/sonic-net/sonic-mgmt/pull/27490) | as x86_64-micas_m2-w6950-128oc-r0 does not support l3 counters, fix it. | chrisma113 / Micas / Medium | No (skipped on VS) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27490#pullrequestreview-6303795496) | Backs bingwang-ms's open ask: fill in the template and show a passing test_drop_counters run on W6950 |
| [#27550](https://github.com/sonic-net/sonic-mgmt/pull/27550) | [Mellanox] Restore fan speed retry in sysfs checks | Sourabh-Kumar7 / Microsoft / High | No (KVM skip list) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27550#pullrequestreview-6303810178) | Logic correct by reading, but CI can't run it and the cited SN4700 run was "still running"; confirm the result |
| [#27741](https://github.com/sonic-net/sonic-mgmt/pull/27741) | [dualtor] Require ICMP responder for mux setup test | xwjiang-ms / Microsoft / Expert | Partial (dualtor-vpp optional) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27741#pullrequestreview-6303848780) | Target failure is hardware-only; asks one active-standby HW run of the module |
| [#27973](https://github.com/sonic-net/sonic-mgmt/pull/27973) | Disable memory utilization checks on CACL scale tests | gupurush / Cisco / High | Yes | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27973#pullrequestreview-6303872882) | An 11%→23% memory rise is too big for 150 iptables rules; asks for the failing log before disabling the check |
| [#28000](https://github.com/sonic-net/sonic-mgmt/pull/28000) | [bgp/test_traffic_shift] Increase route recovery wait to 900s | zypgithub / NVIDIA / High | Yes | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28000#pullrequestreview-6303883050) | Bigger wait masks BGP hold-timer flaps (a product failure); no log or platform data; linked issue names a different cause |
| [#28056](https://github.com/sonic-net/sonic-mgmt/pull/28056) | Skip test_seq_idf_isolation on backendspinerouter | echuawu / Nvidia / Expert | No (skipped on vs t2) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28056#pullrequestreview-6303892299) | Correct, low-risk skip, but CI never runs the module and the claimed runs have no log |
| [#28150](https://github.com/sonic-net/sonic-mgmt/pull/28150) | Set client_auth to none during applying GNMI certificate | illia-kotvitskyi / NVIDIA / High | No (DASH skipped on vs) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28150#pullrequestreview-6303923284) | Fix checks out against sonic-gnmi, but the DASH fixture never runs in CI; asks image + log on master and 202611 |

#### Request changes: hold for another PR (waiting on author) (1)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#29850](#pr-29850) | [transceiver]: Verify boot-scoped CMIS startup adoption | az-pz / Microsoft / High | No (PTP HW only) | Request changes (hold) | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/29850#pullrequestreview-6303954199) | **Your call (hold):** round-1 code asks fixed, but it still needs unmerged sonic-platform-daemons#1020 and a HW run on an image that has it; hold until the product lands |

#### Request changes (waiting on author) (16)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#27286](https://github.com/sonic-net/sonic-mgmt/pull/27286) | [dhcp_relay] Exercise sonic dhcp4relay on standby ToR | ashutosh-agrawal / Cisco / Medium | Partial (3 dual-ToR modules unrun) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27286#pullrequestreview-6304043595) | Refactor drops the always-disable cleanup, so a failed enable leaves `has_sonic_dhcpv4_relay` in config_db; asks a dual-ToR run |
| [#27313](https://github.com/sonic-net/sonic-mgmt/pull/27313) | fix(dhcp_relay): stabilize VPP stress packet counting | auspham / Microsoft / Expert | Partial (t0-vpp at 25 pps only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27313#pullrequestreview-6304004277) | **Your judgement:** cuts the VPP rate 1000→25 pps, just above sonic-relay-agent's measured ~23 pps; may hide a relay throughput ceiling, not a harness limit (isc passed at 1000, #27250) |
| [#27345](https://github.com/sonic-net/sonic-mgmt/pull/27345) | [snappi] Scope single-DUT snappi ports to the testbed's own chassis | YatishSVC / Microsoft / High | No (snappi skipped) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27345#pullrequestreview-6304008950) | Filters on the API-server IP, which the docs and reference testbed put on a different host; empties the port list and every snappi test skips |
| [#27466](https://github.com/sonic-net/sonic-mgmt/pull/27466) | [bgp] Get LLDP neighbor by nbrhosts membership | wenyiz2021 / Microsoft / Expert | Partial (3 of 4 skipped on VS T2) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27466#pullrequestreview-6303822169) | Wait predicate doesn't wait for `count`, so the post-reload race can still fail a step later; no HW run |
| [#27468](https://github.com/sonic-net/sonic-mgmt/pull/27468) | [everflow] Fix mirror tests on PortChannel (LAG) neighbors | YatishSVC / Microsoft / High | Partial (no traffic check on KVM) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27468#pullrequestreview-6303818443) | Multi-ASIC TypeError, wrong-namespace wait and a vacuous wait: unproven on single-ASIC, a regression on multi-ASIC |
| [#27581](https://github.com/sonic-net/sonic-mgmt/pull/27581) | iface_namingmode: Validate CMIS support before speed change | dlanov / unknown / Low | No (needs fanout) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27581#pullrequestreview-6303805490) | New guard never runs in CI and no HW run; needs both skip and non-skip paths on hardware |
| [#27711](https://github.com/sonic-net/sonic-mgmt/pull/27711) | [snappi/ecn]: Reliably stop capture before download in test_dequeue_ecn | ediwibowo-msft / Microsoft / High | No (tgen HW) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27711#pullrequestreview-6304121847) | Core premise (STOP without port_names leaves the port capturing) is contradicted by snappi-ixnetwork source; no HW evidence |
| [#27737](https://github.com/sonic-net/sonic-mgmt/pull/27737) | [fdb]: Make bulk learn validation independent of SAI batching | Sourabh-Kumar7 / Microsoft / High | Partial (batching is HW-only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27737#pullrequestreview-6303846188) | Bulk-learn fix is right, but it claims to fix #26295 without touching ping-pong; senthil's threads unanswered |
| [#27800](https://github.com/sonic-net/sonic-mgmt/pull/27800) | Add mgmt test for inode monit change | FengPan-Frank / Microsoft / High | Yes | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27800#pullrequestreview-6303838118) | ~~Needs a release gate~~ withdrawn 12-12 (branch-pairing rule); review dismissed, now in [Your decisions](#your-decisions) |
| [#27848](https://github.com/sonic-net/sonic-mgmt/pull/27848) | Ignore expected BMP memory checker syslog | xwjiang-ms / Microsoft / Expert | Yes (can't reproduce) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27848#pullrequestreview-6303851483) | `bmp`-anchored cgroup regex is dead on every branch (product logs the container ID); say which image failed |
| [#27961](https://github.com/sonic-net/sonic-mgmt/pull/27961) | egress_lossy_pool will not be used in th6 | chrisma113 / Micas / Low | No (skipped on vs) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27961#pullrequestreview-6303869468) | Skip removes real TH6 coverage instead of fixing the hardcoded pool name; bingwang-ms's thread open; no HW evidence |
| [#28022](https://github.com/sonic-net/sonic-mgmt/pull/28022) | Update qos/test_sched_strict_priority to use egress traffic rate to validate rate limiting | roeebar-arista / Arista / Medium | No (TH5/Q3D only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28022#pullrequestreview-6303903560) | Author agreed to re-raise the swallowed assertion but didn't; no TH5/Q3D pass log |
| [#28127](https://github.com/sonic-net/sonic-mgmt/pull/28127) | [bgp] Avoid redundant prefix count checks in update replication | dlanov / unaffiliated / Low | Partial (success path only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28127#pullrequestreview-6303906198) | Saving is plausible but there is no HW run, and the failure path quietly narrows the convergence deadline |
| [#28188](https://github.com/sonic-net/sonic-mgmt/pull/28188) | [dualtor] Prevent neighbor relearning during standby removal | Ndancejic / Microsoft / High | Partial (traffic skipped on VS) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28188#pullrequestreview-6303959479) | Only HW log is IPv6-only and predates the head; bot's 202605 ask open; stated root cause not shown |
| [#28203](https://github.com/sonic-net/sonic-mgmt/pull/28203) | Skip gnmi srv6 on non-backend topo | ysmanman / Arista / High | No (not in PR test list) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28203#pullrequestreview-6304068102) | **Your judgement:** `Fixes #28135` would auto-close a live SAI gap the PR doesn't fix; swaps the ASIC gates for a topology skip |
| [#28402](https://github.com/sonic-net/sonic-mgmt/pull/28402) | Fix incremental QoS buffer profile creation on lossy-only DUTs | xwjiang-ms / Microsoft / Expert | Partial (new branch unrun) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28402#pullrequestreview-6303963135) | New lossy-only fallback has never run in CI or on HW; asic-marker intent and the #25395 direction unsettled |

### 2026-12-13 batch (62)

The 12-13 dry run found 62 PRs ready for deep review: 53 never reviewed, mostly PRs that went green after our `/azp run`s, and 9 re-reviews after new pushes, marked r2 or r3 in the Posted column (#25349, #25739, #27040, #27207, #28405, #28675, #28779, #29111, #29828; earlier rounds are archived as `~/.cache/review-tracking/975226037316/<pr>-r-<sha7>/`). **All 62 are posted** as brb reviews pinned to the head reviewed: 35 Request changes, 27 Comment. Every one is logged in `actions.jsonl`, and the Posted column links to the review. The full reasoning is in `~/.cache/review-tracking/975226037316/<pr>/synthesis.md`; these rows have no brief. The Approve and Get-another-opinion rows are also in [Your decisions](#your-decisions).

Worth your judgement even though they wait on others: the **chassis** Approves (#28867, #28882, #28885, #28887, #28888: review only, never merge); **#29349** (`chassis` label, but read as not chassis work: clearing it is your call); the **#29644 merge-order hold** on #27040, #27207, #28405 and #28675; **#28956** (waits on buildimage#31405) and **#29119** (waits on buildimage#30607).

#### Approve (posted as Comment; your decision) (27)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#27908](https://github.com/sonic-net/sonic-mgmt/pull/27908) | [loganalyzer] Do not log ignore_regex | vitor-arista / Arista / High | Yes | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27908#pullrequestreview-6316673080) | One-line removal of a debug log in `LogAnalyzer.analyze()`; no behaviour change, no in-repo consumer |
| [#27928](https://github.com/sonic-net/sonic-mgmt/pull/27928) | [dualtor] Wait for NIC simulator RPC readiness after restart | Xichen96 / Microsoft / Expert | Yes (dualtor-aa-vpp; + HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27928#pullrequestreview-6316680769) | Fixed 5 s sleep after the NIC simulator restart becomes a bounded RPC readiness poll, checked against the simulator contract; nits only |
| [#28043](https://github.com/sonic-net/sonic-mgmt/pull/28043) | Add Mellanox-SN6810 memory utilization configuration | xixuej / NVIDIA / High | Partial (JSON parsed; vendor HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28043#pullrequestreview-6316679346) | One-HwSKU NVIDIA memory threshold (frr_bgp 420 MB) following the sibling pattern; two vendor approvals; stale SN4280 bullet is a nit |
| [#28328](https://github.com/sonic-net/sonic-mgmt/pull/28328) | Add tests to verify BGP Withdrawal of static route when associated interface is down | sridhartalari / Cisco / Low | Yes (t0; + sim run) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28328#pullrequestreview-6316585017) | Decisive static-route BGP-withdraw tests that KVM t0 CI runs; stale commit message to fix at squash |
| [#28822](https://github.com/sonic-net/sonic-mgmt/pull/28822) | [copp] Use a fresh Monit memory sample after CONFIG_DB restore | Xichen96 / Microsoft / Expert | Partial (+ HW at head) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28822#pullrequestreview-6316695450) | Fresh Monit sample after the refresh matches the root cause; every caller migrated; decisive HW A/B on the exact head |
| [#28867](https://github.com/sonic-net/sonic-mgmt/pull/28867) | [conditional_mark] Remove vs t2 skip for layer1/test_port_error.py | YatishSVC / Microsoft / High | No by design (skips itself on vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28867#pullrequestreview-6316693794) | Data-only removal of a vs-only skip; the test still guards itself. Chassis PR: review only, never merge |
| [#28872](https://github.com/sonic-net/sonic-mgmt/pull/28872) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28872#pullrequestreview-6316700441) | Removes a vs multi-ASIC t1 skip; the required multi-ASIC gate ran the re-enabled test green (20 pass) |
| [#28882](https://github.com/sonic-net/sonic-mgmt/pull/28882) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_countersdb.py | YatishSVC / Microsoft / High | Yes (vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28882#pullrequestreview-6316712484) | Removes a vs t2 skip; the t2 checker ran it green (21 pass, 14 skip). Chassis PR: review only, never merge |
| [#28883](https://github.com/sonic-net/sonic-mgmt/pull/28883) | [conditional_mark] Remove vs t1 multi-asic skip for gnmi/test_gnoi_system_reboot.py | YatishSVC / Microsoft / High | Yes (multi-ASIC t1) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28883#pullrequestreview-6316714353) | KVM-only skip removal; multi-ASIC t1 CI green and the cold-reboot case runs |
| [#28885](https://github.com/sonic-net/sonic-mgmt/pull/28885) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnmi_appldb.py | YatishSVC / Microsoft / High | Yes (vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28885#pullrequestreview-6316723170) | Removes a vs t2 flakiness skip; t2 job green at head plus 3 author repetitions. Chassis PR: review only, never merge |
| [#28886](https://github.com/sonic-net/sonic-mgmt/pull/28886) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_file.py | YatishSVC / Microsoft / High | Yes (vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28886#pullrequestreview-6316730258) | Removes a vs-only t2 skip, backed by 3 repeat runs and a green kvmtest-t2 run |
| [#28887](https://github.com/sonic-net/sonic-mgmt/pull/28887) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_os.py | YatishSVC / Microsoft / High | Yes (vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28887#pullrequestreview-6317156109) | Removes a vs t2 skip; t2 CI ran it (17 pass, 13 skip). Chassis PR: review only, never merge |
| [#28888](https://github.com/sonic-net/sonic-mgmt/pull/28888) | [conditional_mark] Remove vs t2 skip for gnmi/test_gnoi_system.py | YatishSVC / Microsoft / High | Yes (vs t2) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28888#pullrequestreview-6317157679) | Removes a vs t2 skip; t2 CI ran it (16 pass, 13 skip). Chassis PR: review only, never merge |
| [#28953](https://github.com/sonic-net/sonic-mgmt/pull/28953) | [vxlan]: Wait for the PortChannel to rejoin ECMP in test_underlay_portchannel_shutdown | wsycqyz / Microsoft / Expert | Yes (t1-lag-vpp) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28953#pullrequestreview-6316602700) | Polls for the PortChannel to rejoin ECMP and hardens the next-hop parser; CI runs it; nits only |
| [#28957](https://github.com/sonic-net/sonic-mgmt/pull/28957) | Stabilize VPP inner hashing ECMP balancing with more samples | mssonicbld / Microsoft (AI) / Expert | Yes (t0-vpp) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28957#pullrequestreview-6316598444) | VPP-only inner-hash test goes from 20 to 40 samples at the same threshold; detection power goes up |
| [#29051](https://github.com/sonic-net/sonic-mgmt/pull/29051) | [golden_config]: Skip dual-ToR MUX_CABLE fields unsupported by DUT YANG | yyynini / Microsoft / Expert | Partial (unit test not collected) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29051#pullrequestreview-6317165779) | Writes MUX_CABLE fields only when the DUT YANG has the leaf; no-op on master images; owner-approved; lolyu's items are non-blocking |
| [#29061](https://github.com/sonic-net/sonic-mgmt/pull/29061) | Fix bgmon for masic platforms | rawal01 / Nokia / High | Partial (single-ASIC only; + HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29061#pullrequestreview-6316606109) | Per-ASIC bgpmon calls match the product's per-namespace model; HW evidence covers both call forms; coordinate with #29832 |
| [#29174](https://github.com/sonic-net/sonic-mgmt/pull/29174) | [gnmi] Reset start limit before CONFIG_DB VRF restoration | mssonicbld / Microsoft (AI) / Expert | Yes (+ KVM repro) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29174#pullrequestreview-6316610797) | `systemctl reset-failed gnmi` before the restart avoids start-limit-hit; matches the repo pattern; CI green |
| [#29180](https://github.com/sonic-net/sonic-mgmt/pull/29180) | [H6-128][snmp] Extend yes watchdog on high vCPU platforms and fix teardown | sanjair-git / Nokia / Expert | Partial (+ HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29180#pullrequestreview-6316614436) | Sizes the `yes` watchdog for >16 vCPUs and fixes teardown; Nokia HW before/after; one non-blocking Minor |
| [#29245](https://github.com/sonic-net/sonic-mgmt/pull/29245) | [bgp] Handle coalesced UPDATE messages in update timer tests | mssonicbld / Microsoft (AI) / Expert | Yes | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29245#pullrequestreview-6316616916) | Matches every BGPUpdate in coalesced segments (FRR writev batching); never accepts what the old code rejected |
| [#29285](https://github.com/sonic-net/sonic-mgmt/pull/29285) | [zmq] Bound gNMI client execution and report failures | mssonicbld / Microsoft (AI) / Expert | Yes | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29285#pullrequestreview-6316616123) | Bounds the gNMI client run and asserts its rc; CI plus the author's negative runs cover it |
| [#29323](https://github.com/sonic-net/sonic-mgmt/pull/29323) | [show_techsupport] Fix test_techsupport_commands on SimX platforms | AntonHryshchuk / NVIDIA / Expert | Partial (vendor HW) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29323#pullrequestreview-6316622708) | On SimX, expects only `show platform summary`, matching sonic-utilities#2042; vendor-own HW pass; only approval is same-company |
| [#29330](https://github.com/sonic-net/sonic-mgmt/pull/29330) | bgp: scope converged EOS cleanup in IPv6 NLRI test | bingwang-ms / Microsoft / Expert | No (+ HW pass) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29330#pullrequestreview-6316631656) | VRF-scoped converged-EOS cleanup with nested teardown; physical LT2 pass including teardown; one non-blocking Minor |
| [#29490](https://github.com/sonic-net/sonic-mgmt/pull/29490) | [route] Guard static-route churn recording against log rotation | mssonicbld / Microsoft (AI) / Expert | Yes | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29490#pullrequestreview-6316634431) | Wraps the recording window in `DisableLogrotateCronContext`; mechanism checked against buildimage; CI runs it on VS |
| [#29518](https://github.com/sonic-net/sonic-mgmt/pull/29518) | Wait for mux recovery before Y-cable fault injection | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor, dualtor-vpp) | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29518#pullrequestreview-6316635607) | Waits for mux health before fault injection, using the teardown's own predicate; no findings |
| [#29530](https://github.com/sonic-net/sonic-mgmt/pull/29530) | gnmi: subscribe before triggering interface events | nhegde-microsoft / Microsoft / High | Yes | Approve | [Comment (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29530#pullrequestreview-6316647367) | Subscribe before triggering interface events; checked against product source; two nits |
| [#29828](https://github.com/sonic-net/sonic-mgmt/pull/29828) | [watermark]: Restore queue blocking scheduler after each watermark test case | lolyu / Microsoft / Expert | No (+ HW) | Approve | [Comment (r2)](https://github.com/sonic-net/sonic-mgmt/pull/29828#pullrequestreview-6317182042) | All round-1 items fixed (range keys, one queue key, tolerant restore); no PG-watermark HW run; coordinate with #29603 and #29827 |

#### Get another opinion (posted as Request changes; your decision) (2)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#28779](https://github.com/sonic-net/sonic-mgmt/pull/28779) | pfc: use actual DSCP values for test flows in m2o fluctuating lossle… | vchennepalli / VIAVI Solutions / Low | No (snappi HW) | Get another opinion | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/28779#pullrequestreview-6316667785) | Code correct and a no-op on the default map; the author has done every ask; only open item is whether YatishSVC accepts counter evidence in place of a passing run |
| [#29856](https://github.com/sonic-net/sonic-mgmt/pull/29856) | [attestz] Add OpenConfig EnrollZ/AttestZ TPM 2.0 remote attestation test | yxieca / Microsoft / Expert | No | Get another opinion | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29856#pullrequestreview-6316663641) | System under test is an out-of-tree agent from the author's personal repo; SONiC has no EnrollZ/AttestZ; maintainer and TPM-SME policy call |

#### Request changes: evidence request (waiting on author) (12)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#25349](https://github.com/sonic-net/sonic-mgmt/pull/25349) | [ip] Handle 'N/A' counter values in test_ip_packet (#25073) | yxieca / Microsoft / Expert | Partial (N/A branch never hit) | Request changes (evidence) | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/25349#pullrequestreview-6316662295) | Round-1 N/A→0 problem fixed, but still no HW run showing #25073 is fixed; description describes the reverted design |
| [#25998](https://github.com/sonic-net/sonic-mgmt/pull/25998) | Increase the zebra memory increasement threshold on ft2-64 topo | yaopingzhu-arista / Arista / Medium | Partial (no ft2 in CI) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/25998#pullrequestreview-6316578090) | No CI topology is ft2; asks measured zebra/bgpd memory from two ft2-64 runs and whether bgpd also needs 10% |
| [#27804](https://github.com/sonic-net/sonic-mgmt/pull/27804) | fix: prefer reachable IPv6 for DUT version queries | auspham / Microsoft / Expert | N-A (pipeline script, never run) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27804#pullrequestreview-6316581994) | IPv6 fallback in shared `get_dut_version.py` that no CI runs; asks one real-run log |
| [#28358](https://github.com/sonic-net/sonic-mgmt/pull/28358) | [bgp] Increase caclmgrd stabilization time on multi-ASIC systems | dlanov / unknown / Low | No (module skipped) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28358#pullrequestreview-6316588503) | Sleep bump undemonstrated: caclmgrd programs the host namespace first and the module looks unable to pass on multi-ASIC; dead sleep where a poll exists |
| [#28876](https://github.com/sonic-net/sonic-mgmt/pull/28876) | [ansible]: Avoid reserved backplane addresses in cEOS convergence | bingwang-ms / Microsoft / Expert | Partial (78-peer path unrun) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28876#pullrequestreview-6316725840) | Rule 10 ansible change; the LT2 pass was on an earlier revision; a one-line confirmation that it used `8982c04` closes it |
| [#29111](https://github.com/sonic-net/sonic-mgmt/pull/29111) | [redfish] Avoid redundant certificate cleanup after verified restoration | yxieca / Microsoft / Expert | No | Request changes (evidence) | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/29111#pullrequestreview-6317170918) | HW-evidence gate still unmet; chinmoy-nexthop's same question unanswered for 13 days |
| [#29304](https://github.com/sonic-net/sonic-mgmt/pull/29304) | Increase eth0 LLDP table wait timeout to cover tx-interval | fzjalfred / Nvidia / High | No for the changed line | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29304#pullrequestreview-6316619032) | Correct eth0 LLDP wait bump, but the edited branch never runs on KVM; asks a short physical-run log |
| [#29316](https://github.com/sonic-net/sonic-mgmt/pull/29316) | Assert asymmetric global trimming configuration succeeds | xwjiang-ms / Microsoft / Expert | No (packet_trimming skipped) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29316#pullrequestreview-6316623687) | CI never runs the file and the author says there is no HW run; the symmetric twin has the same ignored return |
| [#29325](https://github.com/sonic-net/sonic-mgmt/pull/29325) | Fix non-interactive fpmsyncd restarts in BGP port tests | xwjiang-ms / Microsoft / Expert | No (module skipped) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29325#pullrequestreview-6316629783) | CI skips the module and the author claims no HW pass; the sleep should become a poll |
| [#29326](https://github.com/sonic-net/sonic-mgmt/pull/29326) | Restore power after pytest failures in power-off reboot tests | xwjiang-ms / Microsoft / Expert | No (skips without a PDU) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29326#pullrequestreview-6316628162) | Correct `except` widening, but CI never reaches it and there is no HW run; backs wrideout-arista's open ask |
| [#29349](https://github.com/sonic-net/sonic-mgmt/pull/29349) | bgp: preserve LT2 traffic-shift reload prerequisites | bingwang-ms / Microsoft / Expert | No (+ 1 HW case) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29349#pullrequestreview-6316638636) | `lt2` marker turns on four cases with one HW-passed case and no CI. Carries the `chassis` label, but the reviewers read it as not chassis work: clearing that is your call |
| [#29521](https://github.com/sonic-net/sonic-mgmt/pull/29521) | [ipfwd] Skip BGP restart when VS skips link flap | nhegde-microsoft / Microsoft / High | Partial (VS branch only) | Request changes (evidence) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29521#pullrequestreview-6316650446) | Physical-DUT stop/toggle/restore moved into a new helper that no CI job or HW run covers |

#### Request changes: hold for another PR (waiting on author) (6)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#27040](https://github.com/sonic-net/sonic-mgmt/pull/27040) | [snappi][rocev2] TC3: DCQCN congestion control test for AI traffic | vikumarks / Keysight / Medium | No (snappi HW) | Request changes (hold) | [Request changes (r3)](https://github.com/sonic-net/sonic-mgmt/pull/27040#pullrequestreview-6316676688) | Committed lossy-queue list can't run on the validated SKU, so no HW run exists for this head; still needs #29644 to merge first |
| [#27207](https://github.com/sonic-net/sonic-mgmt/pull/27207) | [snappi][rocev2] TC4: Add RoCEv2 storage congestion data-plane test (PFC vs DCQCN) | vikumarks / Keysight / Medium | No (snappi HW) | Request changes (hold) | [Request changes (r3)](https://github.com/sonic-net/sonic-mgmt/pull/27207#pullrequestreview-6316678416) | Head hits KeyError on its own validation SKU (no TC2 on B-O128), so the pass log is from a local edit; needs #29644 to merge first |
| [#28405](https://github.com/sonic-net/sonic-mgmt/pull/28405) | [snappi][rocev2] TC6: Add RoCEv2 QP/rank fairness under DCQCN data-plane test | vikumarks / Keysight / Medium | No (snappi HW) | Request changes (hold) | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/28405#pullrequestreview-6316670069) | Round-1 items 2, 4 and 5 fixed; dual_q3q4 and the weighted cross-queue check are unvalidated; needs #29644 to merge first |
| [#28675](https://github.com/sonic-net/sonic-mgmt/pull/28675) | [snappi][rocev2] TC10: Link failover / recovery on a leaf-spine | vikumarks / Keysight / Medium | No (snappi HW; HW run at head) | Request changes (hold) | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/28675#pullrequestreview-6316688803) | Round-1 asks fixed and the HW run covers this head; waits on #29644 and vmittal-msft's loss-budget sign-off |
| [#28956](https://github.com/sonic-net/sonic-mgmt/pull/28956) | [dualtor][VPP] Allow two disruptions after BGP shutdown | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor-aa-vpp; intermittent) | Request changes (hold) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28956#pullrequestreview-6316600299) | Second gap is saivpp re-adding routes on ECMP shrink, fixed by sairedis#2243; hold until buildimage#31405 lands, not a permanent tolerance bump |
| [#29119](https://github.com/sonic-net/sonic-mgmt/pull/29119) | [isis]: Test IS-IS/SRv6 recovery from CONFIG_DB | gs1571 / Yandex / Unproven | No (fixture skips) | Request changes (hold) | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29119#pullrequestreview-6316617808) | Pins a CONFIG_DB contract that exists only in draft buildimage#30607; no pytest run has passed; hold until it lands |

#### Request changes (waiting on author) (15)

| PR | Title | Author / Trust | CI runs test? | Verdict | Posted | Top finding |
|----|-------|----------------|---------------|---------|--------|-------------|
| [#24685](https://github.com/sonic-net/sonic-mgmt/pull/24685) | Modify test_sfp_util.py to run interfaces data commands in bulk | IdanharelNV / NVIDIA / Unproven | No (xfailed on vs) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/24685#pullrequestreview-6316579595) | Bulk SFP-type lookup drops the ASIC namespace, so the LPM test silently skips on multi-ASIC; no CI or HW evidence |
| [#25739](https://github.com/sonic-net/sonic-mgmt/pull/25739) | [qos] Warn when docker start lldp fails on SONiC fanout teardown | hashcoder-deepanshi / unknown / Low | No (physical fanout) | Request changes | [Request changes (r2)](https://github.com/sonic-net/sonic-mgmt/pull/25739#pullrequestreview-6316653792) | Code is done, but the verification section still describes code that isn't in the PR and would land in the squash message; bpar9's ask is open |
| [#27982](https://github.com/sonic-net/sonic-mgmt/pull/27982) | [pfcwd] Add timer validation tests | Bojun-Feng / unknown / Low | Yes (t0, t1-lag) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/27982#pullrequestreview-6316585839) | Narrow the unrelated Mellanox xfail that masks the new test; make the 600/600 case check the timers were written |
| [#28271](https://github.com/sonic-net/sonic-mgmt/pull/28271) | LogAnalyzer fixes for reliability. | rraghav-cisco / Cisco / Expert | Partial (new paths unrun) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28271#pullrequestreview-6316692758) | wsycqyz's three open items confirmed; retry, rotation and `.gz` paths never shown running; undisclosed blocking `init` |
| [#28898](https://github.com/sonic-net/sonic-mgmt/pull/28898) | [arp] Clean failed-neighbor state between dual-ToR tests | mssonicbld / Microsoft (AI) / Expert | Yes (dualtor) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28898#pullrequestreview-6316587078) | Flake was swss#5074, already fixed by swss#5075 at master's pin; raw APPL_DB `del` blinds the test to a regression; repro on a post-fix image or close |
| [#28914](https://github.com/sonic-net/sonic-mgmt/pull/28914) | [snmp] Wait for Monit readiness before collecting interface facts | mssonicbld / Microsoft (AI) / Expert | Yes (not the repro) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28914#pullrequestreview-6316592257) | Backs az-pz: fix the counterpoll `skip_sanity` root cause or narrow the wait; full pre-sanity on every topology is too broad |
| [#28944](https://github.com/sonic-net/sonic-mgmt/pull/28944) | [cacl] Expect persistent BFD allow rules when present | mssonicbld / Microsoft (AI) / Expert | Yes (rule-absent branch) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28944#pullrequestreview-6316595529) | One-shot iptables snapshot reopens the async race the file polls around; backs yyynini's open suggestion |
| [#28966](https://github.com/sonic-net/sonic-mgmt/pull/28966) | [GCU] Wait for CACL tables after rollback | mssonicbld / Microsoft (AI) / Expert | Yes | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/28966#pullrequestreview-6316601058) | Stated race can't exist (`show acl table` reads CONFIG_DB); asks for the real cause and `pipefail` so acl-loader failures aren't hidden by the retry |
| [#29071](https://github.com/sonic-net/sonic-mgmt/pull/29071) | [pfcwd] Account for additional detection confirmation poll in test_pfcwd_timer_accuracy.py | roeebar-arista / Arista / Medium | No (returns early on VS) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29071#pullrequestreview-6316605135) | Arithmetic matches the product, but no CI or HW pass, and it misses Broadcom DUTs with Onyx fanouts |
| [#29097](https://github.com/sonic-net/sonic-mgmt/pull/29097) | Update pfcwd_burst storm with a low-traffic variant. | rraghav-cisco / Cisco / Expert | No (skip list; + HW) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29097#pullrequestreview-6316612056) | New low-traffic case can't catch the false-PFCWD regression: about 1 frame per run and PFCWD stats never asserted |
| [#29321](https://github.com/sonic-net/sonic-mgmt/pull/29321) | Register missing PFC fixture for ICMP offload tests | xwjiang-ms / Microsoft / Expert | No (snappi skipped on vs) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29321#pullrequestreview-6316629232) | Correct one-liner but a duplicate of the author's own #27664; backs our ask to close one |
| [#29451](https://github.com/sonic-net/sonic-mgmt/pull/29451) | Xfail test_perf_ntp_server on SN2700 A0 | sarah-gershuni / NVIDIA / Low | N-A (mark only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29451#pullrequestreview-6317173728) | xfail masks a sonic-mgmt test-budget bug whose fix (#28185) is open; the only HW run XPASSes |
| [#29784](https://github.com/sonic-net/sonic-mgmt/pull/29784) | [bgp] Derive IPv6 scale withdrawal limits from CRM capacity | aftabarista / unknown / Low | No | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29784#pullrequestreview-6317184242) | CRM-derived limit reads a 300 s-polled key that orchagent start deletes, opening a silent-skip path for every vendor; needs a master run |
| [#29806](https://github.com/sonic-net/sonic-mgmt/pull/29806) | [zmq] Wait for critical services, processes, and BGP after config reload in test_gnmi_zmq | xwjiang-ms / Microsoft / Expert | Yes (KVM) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29806#pullrequestreview-6316652688) | Adds an unconditional 120 s teardown sleep where `critical_services_fully_started` can be polled |
| [#29808](https://github.com/sonic-net/sonic-mgmt/pull/29808) | [gcu] Skip multiasic_linkcrc PortChannel case when asic0 has no Up PortChannel | YatishSVC / Microsoft / High | Partial (skip path HW only) | Request changes | [Request changes (r1)](https://github.com/sonic-net/sonic-mgmt/pull/29808#pullrequestreview-6316649135) | Skip also fires when asic0 PortChannels exist but are down, so it is partly skip-to-green; gate on CONFIG_DB `PORTCHANNEL\|*` |

---

## Briefs

_Same order as [Your decisions](#your-decisions) (the 43 rows that have briefs), then the first batch's Request-changes results (101). #27800, the 28 rows added from the 2026-12-13 batch, and second-batch Request-changes rows have no brief; their rows link to the PR and the posted review. The 12-10 Approve rows each have a non-blocking brb Comment review (round 1) from 12-10; every 2026-12-11 brief names its own posted round. Merged PRs' briefs are dropped; see git history._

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

<a id="pr-27819"></a>

### [PR #27819](https://github.com/sonic-net/sonic-mgmt/pull/27819) — [Test Plan]: Add test plan for BMC graceful shutdown
- **Author / affiliation / trust:** weiguo-nvidia / Nvidia / Expert
- **➡ Recommendation:** **Approve.** Both round-1 asks are resolved and the plan matches the product source; one Minor precondition gap and Nits remain.
- **Type / complexity:** New test plan (doc) / Low, 1 file, +225.
- **Summary:** 10-case plan for BMC-driven graceful shutdown of the switch host: success, forced and failure outcomes, leak preemption and blocking, `shutdown-timeout` bounds, forensics. Automation is in #28078.
- **Reviews:** our round-1 CHANGES_REQUESTED (34d4f50), both asks resolved; ediwibowo-msft COMMENTED, threads addressed; william8545 approved a stale commit; three reviews dismissed. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (#28078 is a PR).
- **CI runs the test?** N-A — doc only; HW evidence belongs on #28078.
- **Posted (non-blocking, round 2 on `7d243d4`):** pin `graceful_shutdown_timeout` in success cases (upgraded BMCs keep `0` → `timeout_zero`); TC3 `already_off` via Rack Manager `GRACEFUL_SHUT`; define TC5 "production value"; note where TC8 `POWER_CYCLE` and TC7 timing are covered.
- **Before merging:** confirm ediwibowo-msft's threads resolved; 202611/202608 backport boxes ticked but those branches lack #923 (release managers' call).
- **Note:** our round-1 CHANGES_REQUESTED still stands; a COMMENT doesn't clear it, so approve or dismiss it.

[↑ back to your decisions](#your-decisions)

<a id="pr-29669"></a>

### [PR #29669](https://github.com/sonic-net/sonic-mgmt/pull/29669) — vpp: enable packet_trimming and test_cacl_application in t0-vpp
- **Author / affiliation / trust:** yue-fred-gao / Cisco / High
- **➡ Recommendation:** **Approve.** The bundled hash-helper change is fully reverted; the six remaining YAML lines are product-backed, mirror t1-lag-vpp and passed a gating t0-vpp run.
- **Type / complexity:** CI test enablement / Low, 1 file, +6/-0.
- **Summary:** Adds `cacl/test_cacl_application.py` and the four `packet_trimming/*` modules to the `t0-vpp` list in `.azure-pipelines/pr_test_scripts.yaml`.
- **Reviews:** our round-1 CHANGES_REQUESTED (51aaf72), all items now moot; author confirmed the hash change was an unrelated experiment. **Matches description:** Yes. **Conflicts / dups:** none; merges cleanly. **Linked issues:** none (VPP skips tracked by sonic-buildimage#25789).
- **CI runs the test?** Yes — gating t0-vpp Elastictest run on head: 74 tests, 36 pass, 38 skip, 0 fail.
- **Posted (non-blocking, round 2 on `0493d09`):** all three round-1 items resolved; no new findings; squash with the first commit's message.
- **Before merging:** no human approval yet; use the first commit's message, drop "Remove trailing space".
- **Note:** our round-1 CHANGES_REQUESTED still stands; dismiss it or approve to clear it.

[↑ back to your decisions](#your-decisions)

<a id="pr-23937"></a>

### [PR #23937](https://github.com/sonic-net/sonic-mgmt/pull/23937) — Add test_techsupport_ssd_dump to check ssd.dump
- **Author / affiliation / trust:** fzjalfred / Nvidia / High
- **➡ Recommendation:** **Approve.** Every product fact checks out against buildimage, and the presence assertion is a real regression guard. What's left is non-blocking.
- **Type / complexity:** Test improvement / Low, 1 file, +17/-0.
- **Summary:** `validate_dump_file_content()` now asserts that `dump/ssd.dump` is present and non-empty on Mellanox DUTs that have `/dev/nvme*` and `generate_ssd_dump` (covers sonic-utilities#4508).
- **Reviews:** nhe-NV APPROVED at head. yxieca's RC was DISMISSED; its blocking items are resolved, but the title nit is still open. **Matches description:** Partial (title names a test function that doesn't exist; body says `/dev/nvme0`). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. KVM runs `test_techsupport`, but the Mellanox-gated block never runs there. The vendor-own-hardware exception applies (author reports an SN4280 pass).
- **Posted (non-blocking, round 1 on `70733d9`):** `ssd_size > 0` (`:456-457`) can't fail because status lines are always written, so assert on success-only output or drop the check; +1 to yxieca's title nit, and fix `/dev/nvme0` in the body.
- **Before merging:** yxieca (dismissed RC, no approval), liat-grozovik and dprital have not approved. The qualified-approval bot shows 0 of 1 folders.

[↑ back to your decisions](#your-decisions)

<a id="pr-25591"></a>

### [PR #25591](https://github.com/sonic-net/sonic-mgmt/pull/25591) — [memory utilization] Add SN6600 t0 and t1 HWSKUs to memory utilization dependence
- **Author / affiliation / trust:** AntonHryshchuk / Nvidia / Expert
- **➡ Recommendation:** **Approve.** One-line, own-vendor mapping of two real SKUs to the platform's existing thresholds; no blocking findings.
- **Type / complexity:** Test framework data change (threshold mapping) / Low, 1 file, +1/-1.
- **Summary:** Adds `Mellanox-SN6600_LD-P64O128C2` and `Mellanox-SN6600_LD-P128C2` to `HWSKU["Mellanox-SN6600"]` in `memory_utilization_dependence.json`, so they use SN6600 FRR thresholds instead of COMMON.
- **Reviews:** illia-kotvitskyi APPROVED on c849259 (stale); AharonMalkin DISMISSED; dprital merge ping unanswered. **Matches description:** Yes (zebra side effect undisclosed). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No; KVM HWSKUs never match. Vendor-own-hardware exception applies; author reports 202605/202611 passing, no logs.
- **Posted (non-blocking, round 1 on `26e4aa8`):** SN6600 `frr_zebra` block lacks `memory_increase_fail_threshold`, so zebra growth check becomes single-tier fail on these SKUs (intended?); `V320P48C2` missing and `V448P16C2` listed but nonexistent.
- **Before merging:** approval is stale and mergeable_state=blocked; a qualified approver must approve the head; both reviewers are Nvidia.

[↑ back to your decisions](#your-decisions)

<a id="pr-25914"></a>

### [PR #25914](https://github.com/sonic-net/sonic-mgmt/pull/25914) — Adding support to Delta PSU 322285 in test_sensors
- **Author / affiliation / trust:** gshemesh2 / NVIDIA / Medium
- **➡ Recommendation:** **Approve.** The raw labels are exactly what `psu_sensors_conf_updater` writes for a PN missing from `psu_sensors.json`. The schema matches the consumer, and two approvals are already in.
- **Type / complexity:** Test improvement (coverage gap) / Low, 1 file, +33/-0.
- **Summary:** Adds a `"322285"` Delta PSU entry to `sensors_utils/psu_data.yaml` with raw PMBus hwmon paths, so `test_sensors` passes on msn2700 DUTs that have this PSU.
- **Reviews:** AntonHryshchuk and bpar9 APPROVED at head; no threads. **Matches description:** Yes. **Conflicts / dups:** append conflict with #28211 (different PSU). **Linked issues:** none.
- **CI runs the test?** No. It's skipped on VS. The vendor-own-hardware exception applies (author states a pass on master and 202611; no `sensors` output posted).
- **Posted (non-blocking, round 1 on `bdf3719`):** is a buildimage label block for 322285 planned? Adding one would break this entry. Nit: the `Tested for 202605 branch` label has no 202605 result.
- **Before merging:** the qualified-approval bot shows 0/1 files.

[↑ back to your decisions](#your-decisions)

<a id="pr-26158"></a>

### [PR #26158](https://github.com/sonic-net/sonic-mgmt/pull/26158) — [bgp]: Move ping neighbor skip to conditional mark
- **Author / affiliation / trust:** StormLiangMS / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, minimal relocation of a skip present since #17266, already approved at head by a maintainer; remaining items are non-blocking.
- **Type / complexity:** Bug fix (test-infra skip relocation) / Low, 2 files, +6/-3.
- **Summary:** Replaces the in-body `enum_asic_index is None` skip in `bgp/test_ping_bgp_neighbor.py` with an `is_multi_asic==False` conditional mark, so fixtures no longer fail with `EOFError` on single-ASIC testbeds (#26208).
- **Reviews:** xwjiang-ms APPROVED at head; his thread (use a GitHub issue) addressed. **Matches description:** Yes (unstated per-DUT to per-testbed scope change). **Conflicts / dups:** none. **Linked issues:** `Fixes #26208` (open, auto-closes; reason link then points at a closed issue).
- **CI runs the test?** Partial. KVM runs the gate (green); the test body isn't in PR CI, unchanged by this PR.
- **Posted (non-blocking, round 1 on `7538e5d`):** gate now keyed on `duts[0]`, so mixed-ASIC T2 chassis lose or gain coverage (keep the in-body skip as backstop); reason "Only supported on multi-ASIC" is inaccurate, and `Fixes #26208` closes the cited tracking issue.
- **Before merging:** `mergeable_state` blocked, likely CODEOWNERS (wangxin/yxieca pinged, silent); squash drops `Co-authored-by: Copilot` and the ADO URL; verify #26208 closes.

[↑ back to your decisions](#your-decisions)

<a id="pr-26699"></a>

### [PR #26699](https://github.com/sonic-net/sonic-mgmt/pull/26699) — Fix asymmetric lower-bound margin for wm_pg_shared_lossy on SPC4 and later
- **Author / affiliation / trust:** AharonMalkin / Nvidia / High
- **➡ Recommendation:** **Approve.** Narrow, vendor-owned tolerance change that mirrors the upper-bound margin already accepted in #24342; consumer path verified end to end.
- **Type / complexity:** Bug fix (test tolerance) / Low, 1 file, +3/-0.
- **Summary:** Sets `pkts_num_margin_lower_bound` to `int(pkts_num_trig_egr_drp * 0.002)` for `wm_pg_shared_lossy` on SPC4+ in `qos/files/mellanox/qos_param_generator.py:313-315`, so watermark snapshots slightly below expected no longer fail.
- **Reviews:** AntonHryshchuk and bpar9 APPROVED on head; no threads. **Matches description:** Yes ("symmetric" approximate). **Conflicts / dups:** none; completes #24342. **Linked issues:** none.
- **CI runs the test?** No; Mellanox generator never runs on VS. Vendor-own-hardware exception applies.
- **Posted (non-blocking, round 1 on `9505082`):** add observed vs expected numbers; on SN5600 the new lower bound is ~680 cells (~97 packets), well beyond "a few cells".
- **Before merging:** bot reports 0 of 1 files with qualified approval; confirm an approver qualifies for `tests/qos/files/mellanox/`. Backport labels lack a tracking issue (release managers' call).

[↑ back to your decisions](#your-decisions)

<a id="pr-26808"></a>

### [PR #26808](https://github.com/sonic-net/sonic-mgmt/pull/26808) — [route] Skip IPv4 static route config-reload test on IPv6-only topology
- **Author / affiliation / trust:** yxieca / Microsoft / Expert
- **➡ Recommendation:** **Approve.** A correct applicability gate, not skip-to-green: the IPv4 test can't pass on v6-only topologies and the `_ipv6` companion keeps coverage.
- **Type / complexity:** Bug fix (test applicability) / Low, 1 file, +4/-0.
- **Summary:** Adds an `is_ipv6_only_topology(tbinfo)` skip to `test_static_route_removal_after_config_reload`, which otherwise crashes with `TypeError: len(None)` in `add_ipaddr` on `-v6-` topologies (#25841).
- **Reviews:** Copilot summary only. **Matches description:** Yes (body's "results pending" is stale). **Conflicts / dups:** #29661 touches the file, merges clean; earlier #25855 closed unmerged. **Linked issues:** `Fixes #25841` (open, auto-closes).
- **CI runs the test?** Partial. PR CI and the author's run are dual-stack `t0`, so the new skip branch never runs.
- **Posted (non-blocking, round 1 on `50f87cc`):** invite a `t0-isolated-v6-*` run showing SKIPPED + `_ipv6` PASSED; `test_static_route_blackhole_removal_after_config_reload` looks like the last unguarded IPv4-only sibling (inferred, not run).
- **Before merging:** verify #25841 closes; optionally wait for a v6 run.

[↑ back to your decisions](#your-decisions)

<a id="pr-27152"></a>

### [PR #27152](https://github.com/sonic-net/sonic-mgmt/pull/27152) — [tests/bgp] Set VNET VXLAN ttl_mode=pipe for Cisco-8000 platforms
- **Author / affiliation / trust:** mike-dubrovsky / Cisco / High
- **➡ Recommendation:** **Approve.** Scoped to cisco-8000, consistent with merged #26084, and every product fact checks out on master and 202605.
- **Type / complexity:** Bug fix (test-setup config) / Low, 2 files, +4/-2.
- **Summary:** Passes `asic_type` into `vnet_config_db.j2` and renders `"ttl_mode": "pipe"` on the VNET VXLAN tunnel on cisco-8000, matching the pipe-mode MuxTunnel0 so Cisco SAI doesn't reject mixed decap TTL modes.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none; closes the last unpatched sibling. **Linked issues:** none.
- **CI runs the test?** No (t0 module, cisco-8000-only branch); vendor-own-hardware exception applies; author reports a self-reported 8101-32FH dualtor-aa pass on 202605, no log.
- **Posted (non-blocking, round 1 on `decd957`):** no findings; lists what was checked (yang/vxlanorch/muxorch, template rendering, siblings) and notes the hardware run is the real evidence.
- **Before merging:** a maintainer/cross-company approval is still needed; 202605 backport is clean (product support present).

[↑ back to your decisions](#your-decisions)

<a id="pr-27184"></a>

### [PR #27184](https://github.com/sonic-net/sonic-mgmt/pull/27184) — [bgp] Cache EosHost.is_multiagent to avoid cEOS mgmt-SSH storm during BGP session flaps
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** Minimal, well-tested test-infra fix that keeps the Bgp/Rib selection logic unchanged, on a path KVM CI exercises.
- **Type / complexity:** Bug fix (test infra) / Low, 2 files, +60/-3.
- **Summary:** Memoizes `EosHost.is_multiagent()` in `common/devices/eos.py` (failed probes not cached), so `kill_bgpd`/`start_bgpd` no longer open an SSH login per call on large T2 testbeds; adds mock unit tests.
- **Reviews:** nilkamal-nexthop APPROVED at `ae2e62a`; its NIT thread addressed; arista-nwolfe pinged, no reply. **Matches description:** Yes (unit tests and init fix unmentioned). **Conflicts / dups:** Low (#25266 different hunks) / none. **Linked issues:** none.
- **CI runs the test?** Yes; `bgp/test_bgp_session_flap.py` and `test_bgp_gr_helper.py` in KVM go through the changed path. Unit tests not collected (repo convention).
- **Posted (non-blocking, round 1 on `0d4616e`):** no `Signed-off-by` on any commit and `Co-authored-by: Copilot`; fix via squash and mention unit tests and `__init__` fix in the message. Listed what brb checked.
- **Before merging:** squash with author sign-off, no Copilot co-author, note AI-assisted commits; re-confirming nilkamal's approval optional.

[↑ back to your decisions](#your-decisions)

<a id="pr-27253"></a>

### [PR #27253](https://github.com/sonic-net/sonic-mgmt/pull/27253) — [bgp] Exclude supervisor no-op DUTs from prefix_list tests
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct, harmless guard that mirrors the CLI exactly and loses no coverage; remaining items are description accuracy and a consistency nit.
- **Type / complexity:** Test improvement (hardening) / Low, 1 file, +25/-3.
- **Summary:** Adds `prefix_list_cli_skips_on_supervisor()` (`is_supervisor_node()` or `platform_env.conf` `supervisor=1`) and uses it in the three frontend-selecting fixtures in `bgp/test_prefix_list_suppress.py`.
- **Reviews:** none formal; author's own AI review addressed. **Matches description:** Partial (cited SN4280 failure was fixed by buildimage #28844/#29041). **Conflicts / dups:** Low; supersedes author's closed #26902. **Linked issues:** none.
- **CI runs the test?** Partial; KVM only takes the helper's False path; the True path is unreachable on any in-tree platform, so hardware evidence wouldn't change the verdict.
- **Posted (non-blocking, round 1 on `54be313`):** reword body as hardening or name the testbed where it differs; Nit: TC-N5 (`:1295-1298`) still gates on `has_chassisdb_conf()`; Nit: docstring `:104-105` overbroad.
- **Before merging:** Rule 11 chassis heuristic trips ("supervisor", t2); if chassis, review only, never merge; drop Copilot co-author at squash; 202605 backport box ticked without evidence (release managers).

[↑ back to your decisions](#your-decisions)

<a id="pr-27298"></a>

### [PR #27298](https://github.com/sonic-net/sonic-mgmt/pull/27298) — tests/autorestart: improve test_supervisor_listener_syslog_reconnects robustness
- **Author / affiliation / trust:** xq9mend / unknown / Low
- **➡ Recommendation:** **Approve.** Correct, harmless test-only tightening; the asserted product fact holds on buildimage master and CI runs it green.
- **Type / complexity:** Bug fix (test hardening) / Low, 1 file, +4/-4.
- **Summary:** Step 6 of `test_supervisor_listener_syslog_reconnects` now also asserts the proc-exit listener PID is unchanged while rsyslogd is stopped, so a silent supervisord restart fails the test.
- **Reviews:** none; requested reviewers silent. **Matches description:** Yes (title broad). **Conflicts / dups:** none. **Linked issues:** none (#27092 is a merged PR).
- **CI runs the test?** Yes (t0, t1-lag, t0-vpp, onboarding_t1_multi_asic; green on head; per-case PASS vs SKIP not confirmed).
- **Posted (non-blocking, round 1 on `cd42935`):** the listener stays idle during the Step 5-6 window, so the PID check is lighter coverage than described; take the squash message from the PR body or commit 2.
- **Before merging:** no requested-reviewer approval yet; avoid commit 1's stale message in the squash.

[↑ back to your decisions](#your-decisions)

<a id="pr-27321"></a>

### [PR #27321](https://github.com/sonic-net/sonic-mgmt/pull/27321) — [copp] Fix libssl-dev install conflict with FIPS libssl3t64 on trixie
- **Author / affiliation / trust:** AntonHryshchuk / NVIDIA / Expert
- **➡ Recommendation:** **Approve.** Correct, low-risk fallback hardening with hardware evidence for the changed block; remaining items are description accuracy and optional simplification.
- **Type / complexity:** Bug fix (test-infra helper) / Low, 1 file, +8/-3.
- **Summary:** In `_install_nano_bookworm`, probes syncd for a `+fips` `libssl3t64` and drops `libssl-dev` from install and purge when found (root cause buildimage #28860).
- **Reviews:** RapaportOded APPROVED (stale, same company); prabhataravind APPROVED at head. **Matches description:** Partial (trigger is default INCLUDE_FIPS; after #27726 amd64 takes the bundle path). **Conflicts / dups:** none. **Linked issues:** none (buildimage #28860 cited).
- **CI runs the test?** Partial. KVM passes but takes the bundle path; before/after HW logs predate #27726.
- **Posted (non-blocking, round 1 on `8b6335d`):** description should say INCLUDE_FIPS (all trixie DUTs); say which setups still hit the apt fallback; bookworm FIPS `libssl3` not probed; `libssl-dev` may be unnecessary altogether.
- **Before merging:** RapaportOded's approval is stale and same-company; confirm prabhataravind's independence; mssonicbld shows 0 of 1 qualified approvals.

[↑ back to your decisions](#your-decisions)

<a id="pr-28865"></a>

### [PR #28865](https://github.com/sonic-net/sonic-mgmt/pull/28865) — [conditional_mark] Remove stale vs t2 skip for non-existent gnmi/test_fr.py
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Approve.** The key never matched any test, so removal un-skips nothing; the YAML still parses and the description is accurate.
- **Type / complexity:** Bug fix (dead conditional-mark key) / Low, 1 file, +0/-5.
- **Summary:** Deletes the vs+t2 skip entry for `gnmi/test_fr.py` from `tests_mark_conditions_vs_t2.yaml`; the module never existed (key added blind in #20124).
- **Reviews:** Copilot only; conditional-mark owners pinged, no response. **Matches description:** Yes. **Conflicts / dups:** adjacent-hunk conflict with #28884; ~20 open PRs touch this yaml. **Linked issues:** none (internal ADO).
- **CI runs the test?** N-A — config only; all checks green incl. Markers Check and kvmtest-t2.
- **Posted (non-blocking, round 1 on `04a0284`):** no findings; heads-up on the #28884 rebase; optional follow-up for three other dead keys in the file.
- **Before merging:** drop `Co-authored-by: Copilot` trailer at squash; no human approval yet.
- **Note:** chassis PR (Rule 11): review only, never merge; merge belongs to the chassis team.

[↑ back to your decisions](#your-decisions)

<a id="pr-29797"></a>

### [PR #29797](https://github.com/sonic-net/sonic-mgmt/pull/29797) — [wred] Clean up SRv6 static route after each test case
- **Author / affiliation / trust:** xixuej / NVIDIA / High
- **➡ Recommendation:** **Approve.** Correct, complete teardown fix for the sonic-utilities #4451 duplicate-nexthop guard; the `del` mirrors the `add` and HW evidence covers both files.
- **Type / complexity:** Bug fix (test teardown) / Low, 2 files, +10/-0.
- **Summary:** Registers a `config route del` finalizer right after `config route add prefix fcbb:bbbb:2::/48` in `wred/test_wred_counters.py` and `srv6/test_srv6_qos.py`, so later SRv6 cases no longer fail with "Nexthop ... already exists".
- **Reviews:** mramezani95 APPROVED at head; AharonMalkin and rawal01 DISMISSED on the old head. **Matches description:** Partial (title/body cover only wred; srv6 half in commit message). **Conflicts / dups:** none. **Linked issues:** `Fixes #29796` (open, auto-closes).
- **CI runs the test?** No (wred skipped on vs, srv6_qos gated); HW: SN5640 srv6 run 1+3 errors before, 4 passed after; wred "202611: pass" without logs.
- **Posted (non-blocking, round 1 on `dcd761e`):** widen the title to `[wred][srv6]` and add the srv6 change and SN5640 result to the description.
- **Before merging:** AharonMalkin and rawal01 must re-approve on `dcd761e`; `tests/srv6/` needs a qualified approver; keep both Signed-off-by lines at squash.

[↑ back to your decisions](#your-decisions)

<a id="pr-29801"></a>

### [PR #29801](https://github.com/sonic-net/sonic-mgmt/pull/29801) — [route]: Check staticroutebfd with a blackhole-only static route
- **Author / affiliation / trust:** yyynini / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correctly guards a real, fixed `staticroutebfd` crash and would fail if it regressed; CI and hardware runs green; no open asks.
- **Type / complexity:** Test case improvement / Low, 1 file, +53/-6.
- **Summary:** Extends `test_static_route_blackhole_removal_after_config_reload` in `route/test_static_route.py` with a nexthop-less blackhole IPv6 route across save/reload, checking route presence, a stable `staticroutebfd` PID, and no Traceback in syslog.
- **Reviews:** Copilot only, no issues. **Matches description:** Yes (body's "switch role" reasoning slightly wrong). **Conflicts / dups:** Low / none. **Linked issues:** none (references buildimage #22347, track only).
- **CI runs the test?** Yes (KVM t0, t0-vpp, t0-csonic green); author cites Arista-7050CX3 and SN4600C passes.
- **Posted (non-blocking, round 1 on `582b3cc`):** docstring `:893-895` should cite sonic-buildimage#22344/#22347; body: `staticroutebfd` is absent only in unified FRR mode, not by role. Listed what brb checked.
- **Before merging:** strip `Co-authored-by: Copilot`, keep sign-off; note AI co-authored commit.

[↑ back to your decisions](#your-decisions)

<a id="pr-29836"></a>

### [PR #29836](https://github.com/sonic-net/sonic-mgmt/pull/29836) — [ci/impacted_area]: Estimate new scripts' running time from other checkers
- **Author / affiliation / trust:** lolyu / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Small and correct, and its own CI ran it across all 12 checkers. The one Minor is a latent under-estimate worth a follow-up.
- **Type / complexity:** Bug fix (CI sizing) + small feature / Low-Med, 2 files, +59/-19.
- **Summary:** `calculate_instance_number.py` divides by the number of baseline plans that actually ran each script. A script with no history on this checker takes the max average from other checkers, and 1800 s only as a last resort.
- **Reviews:** sakshamkhurana21 APPROVED at head; Copilot found no issues. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none closing (#29761 merged PR, #29834 dependent PR).
- **CI runs the test?** N-A (not a test), but build 1302819 ran the new query on all 12 checkers with sane counts (4-28).
- **Posted (non-blocking, round 1 on `0cc5f6b`):** the fallback keeps `skipped` rows (`:95`), so a skip-only script can be costed at under 1 s rather than 1800 s; exclude skips or add a floor. Nit: commit the stubbed-client cases as a unit test.
- **Before merging:** merge before the dependent #29834.

[↑ back to your decisions](#your-decisions)

<a id="pr-27413"></a>

### [PR #27413](https://github.com/sonic-net/sonic-mgmt/pull/27413) — fix(dualtor): reset mux start limit before recovery
- **Author / affiliation / trust:** auspham / Microsoft / Expert
- **➡ Recommendation:** **Approve.** Correct against the product unit file and copies existing in-repo handling; `reset-failed` is a no-op when the unit isn't failed, and the port-state assert after the restart still catches a broken mux.
- **Type / complexity:** Bug fix (test-infra robustness) / Low, 1 file, +2/-0.
- **Summary:** In `validate_active_active_dualtor_setup`, runs `systemctl reset-failed mux.service` before `systemctl restart mux.service` on the recovery path, so repeated fixture recoveries don't hit mux.service's start limit (3 starts per 1200 s) and fail every later test. Backport to 202605 requested.
- **Reviews:** none from humans. **Matches description:** Yes ("regression" is wrong: the limit dates from 2021). **Conflicts / dups:** our review saw none, but open #27766 (xwjiang-ms, in the CI-fail list) replaces this same line with a shared helper. **Linked issues:** none (internal ADO).
- **CI runs the test?** Partial: the KVM dualtor jobs run the fixture but return early on a healthy testbed, before the new line. The author cites a 202605 hardware validation run we can't read.
- **Posted (non-blocking, round 1 on `88f7869`):** Minor: paste the log lines showing the recovery path ran; Nit: "regression" should be "test infra gap".
- **Before merging:** no approvals yet (a Microsoft dualtor maintainer is the natural one); decide between this and #27766.

[↑ back to your decisions](#your-decisions)

<a id="pr-27424"></a>

### [PR #27424](https://github.com/sonic-net/sonic-mgmt/pull/27424) — Fix is_bgp_route_synced to check bgpState for all BGP neighbors
- **Author / affiliation / trust:** AntonHryshchuk / Nvidia / Expert
- **➡ Recommendation:** **Approve.** A correct, minimal, stricter predicate; all five callers want every peer Established before sending traffic, and the FRR field and value check out against source.
- **Type / complexity:** Bug fix (test helper) / Trivial, 1 file, +3/-0.
- **Summary:** `is_bgp_route_synced()` now returns False for any neighbor whose `bgpState` isn't `Established`, before the GR/EndOfRib checks, which were skipped when per-AFI GR data was missing.
- **Reviews:** congh-nvidia and dprital approved at head; Javier-Tan, cyw233 and yutongzhang-microsoft requested, not reviewed. **Matches description:** Yes (mechanism slightly misdescribed). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes: t0-vpp and t1-lag-vpp run `srv6/test_srv6_dataplane.py` and passed at head.
- **Posted (non-blocking, round 1 on `bd6dbd5`):** BGPMON and admin-shut peers would now make the wait time out on a lab DUT that has them; description wording; multi-ASIC follow-up (no `-n <asic>`, pre-existing).
- **Before merging:** both approvals are from the author's company (allowed); a cross-company approval is still worth having.

[↑ back to your decisions](#your-decisions)

<a id="pr-27808"></a>

### [PR #27808](https://github.com/sonic-net/sonic-mgmt/pull/27808) — [route] Fix route consistency snapshot flake
- **Author / affiliation / trust:** LinJin23 / Microsoft / Medium
- **➡ Recommendation:** **Approve.** Correct, minimal removal of an unsafe concurrent use of one shared ansible dispatcher, with chassis hardware evidence (Arista-7280DR3AM-36, 202511, function identical to master).
- **Type / complexity:** Bug fix (test-harness flake) / Low, 1 file, +6/-25.
- **Summary:** The per-ASIC ASIC_DB route snapshot ran in threads sharing one dispatcher; a worker hit `AnsibleConnectionFailure`, never signalled, and the main thread spun 60 s then raised `TimeoutError`. Now it runs serially and the real error surfaces.
- **Reviews:** YatishSVC approved at head (asks for backport ordering with #27574). **Matches description:** Yes. **Conflicts / dups:** none on master; the 202511 pick needs #27574 first. **Linked issues:** none.
- **CI runs the test?** No for the changed lines: only voq/chassis-packet reaches them, and no CI topology is chassis.
- **Posted (non-blocking, round 1 on `7133729`):** pre-existing Minor: the snapshot only exists on chassis, so the cross-DUT checks are empty elsewhere (follow-up); backport note on #27574.
- **Before merging:** confirm required checks are still green.
- **Note:** chassis PR (Rule 11): review only, never merge; merge belongs to the chassis team. (The changed code runs only on voq/chassis-packet; our synthesis had called it not chassis.)

[↑ back to your decisions](#your-decisions)

<a id="pr-28099"></a>

### [PR #28099](https://github.com/sonic-net/sonic-mgmt/pull/28099) — Fix destructive CONFIG_DB updates in VXLAN test
- **Author / affiliation / trust:** nitin-kalavala / Cisco / Unproven
- **➡ Recommendation:** **Approve.** The root cause and the fix check out against sonic-gnmi; the change is confined to Cisco-8000 hardware from a Cisco author, so the vendor-own-hardware exception covers the missing CI.
- **Type / complexity:** Bug fix (test fixture) / Low, 1 file, +50/-13.
- **Summary:** The VXLAN VNET BGP sub-interface test pushed six CONFIG_DB tables with table-level gNMI updates, which replace the whole table and leave dangling references on a populated T0. Now it writes key by key (table-level only when the table is empty).
- **Reviews:** none. **Matches description:** Yes (the body credits "Translib"; it's MixedDbClient/GCU). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No: cisco-8000 physical t0 only. Author reports a Cisco-8000 repro and fix.
- **Posted (non-blocking, round 1 on `d1e9c9a`):** no findings; FYI on the description wording. Author replied 12-11 18:18 that the description is updated.
- **Before merging:** no approvals yet.

[↑ back to your decisions](#your-decisions)

<a id="pr-28185"></a>

### [PR #28185](https://github.com/sonic-net/sonic-mgmt/pull/28185) — [generic_config_updater]: Give the apply-patch perf overhead term a safety margin
- **Author / affiliation / trust:** rimunagala / Microsoft / Low (assignee of #24984; well evidenced)
- **➡ Recommendation:** **Approve.** Correct, narrowly scoped flake fix with a hardware run showing the new path; all six assertions intact and real outliers still fail.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +42/-11.
- **Summary:** `test_apply_patch_perf` takes a second overhead sample (the calibration cleanup) and adds a margin to the overhead term, fixing near-0% overshoot flakes on vs and physical beds.
- **Reviews:** none; isabelmsft, yutongzhang-microsoft and xincunli-sonic requested. **Matches description:** Partial (the loosening is a bit larger than stated). **Conflicts / dups:** none. **Linked issues:** `Fixes` #24984 and #29379 (both auto-close; closing #24984 lifts the vs xfail).
- **CI runs the test?** Partial: KVM runs it under a non-strict xfail; before/after run on Mellanox-SN4700 shows the two-sample path.
- **Posted (non-blocking, round 1 on `068872c`):** description understates the loosening and the rc guard misses the likeliest slow path; Nits: unchecked calibrate rc, dead vs xfail entry, stale comment in test_dt2_addcluster.py.
- **Before merging:** GCU owner sign-off preferred; rewrite the squash message (Signed-off-by sits mid-body); after merge check #24984/#29379 closed and the vs xfail is gone.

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

<a id="pr-21243"></a>

### [PR #21243](https://github.com/sonic-net/sonic-mgmt/pull/21243) — Fix invalid_interval and invalid_password test cases in wol
- **Author / affiliation / trust:** veronica-arista / Arista / High
- **➡ Recommendation:** **Request changes (evidence).** Upstream `wol` on master, 202411 and 202505 already passes both cases unchanged, so the stated failure is undemonstrated and CI skips the module.
- **Type / complexity:** Bug fix (in practice a no-op test cleanup) / Low, 1 file, +2/-2.
- **Summary:** In `tests/wol/test_wol.py`, capitalises the expected `"Invalid password"` and changes `invalid_interval` from `count=2` to `count=5`. Asks for backports to 202411, msft-202412, msft-202503, 202505.
- **Reviews:** anders-nexthop APPROVED on head; yxieca DISMISSED; no threads. **Matches description:** Partial (diff matches; "test fails" rationale doesn't hold; commit message claims an `invalid_count` fix not in the diff). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No. `tests_mark_conditions.yaml` and `pytestmark` limit the module to mx/m0, so t0 CI skips it; no HW evidence.
- **Posted (blocking, round 1 on `cc28c1f`):** share the failing `wol` stderr/rc and image, or reword as cleanup; trim the commit message (`invalid_count`, "validated before" claims); add an mx/m0 run of `test_wol.py`.
- **Before merging:** yxieca's latest review is DISMISSED, not APPROVED, so the PR still waits on yxieca.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-23283"></a>

### [PR #23283](https://github.com/sonic-net/sonic-mgmt/pull/23283) — test_qos_sai: prevent cascading failures after fixture error
- **Author / affiliation / trust:** darius-nexthop / NextHop / Medium (COI: NextHop cannot self-approve)
- **➡ Recommendation:** **Request changes (evidence).** The failure path the PR exists for has never run outside mocked unit tests; StormLiangMS's CHANGES_REQUESTED and the XFAIL direction question remain open.
- **Type / complexity:** Bug fix (test framework / reporting) / Med, +146/-0.
- **Summary:** When a shared fixture fails on seed `TestQosSai::testParameter` (`fixture_seed` marker), the rest of that parameter set reports XFAIL naming the seed instead of 130+ cascaded ERRORs; the seed still ERRORs.
- **Reviews:** StormLiangMS CHANGES_REQUESTED (10-12), addressed in code, no re-review; ZhaohuiS thread pending; XuChen-MSFT/yxieca direction and rraghav-cisco design questions unanswered. **Matches description:** Yes. **Conflicts / dups:** Low / none. **Linked issues:** #23282 (Fixes; expected-behaviour text still says SKIPPED).
- **CI runs the test?** Partial; KVM runs only the no-failure path and no job collects `tests/qos/unit_tests/`.
- **Posted (blocking, round 1 on `f1c9774`):** real run with injected fault (seed ERROR, derivatives XFAIL, next set unaffected) plus a clean run; `pytester` test instead of mocks; marker text vs `TestQosSai` class-name gate; update #23282 to XFAIL; Nit on custom_markers skip pre-emption. Defers direction to SMEs.
- **Before merging:** StormLiangMS re-review needed; zero approvals; needs non-NextHop approval; rewrite squash message (stale SKIP wording, empty CI commit).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24009"></a>

### [PR #24009](https://github.com/sonic-net/sonic-mgmt/pull/24009) — [tests/common]: Respect ansible_port in paramiko SSH connections
- **Author / affiliation / trust:** bhaishah / Cisco / Unproven (first-time contributor)
- **➡ Recommendation:** **Request changes (evidence).** The `ansible_port` half is fine; the undescribed proxy half has several corroborated bugs in shared fixtures and no run through a proxied inventory.
- **Type / complexity:** Testbed/framework feature / Med, 6 files, +167/-23.
- **Summary:** Passes `ansible_port` into the paramiko SSH helpers and `creds_on_dut`; commit 2 (undescribed) adds ProxyCommand/ProxyJump `sock=` plumbing across dut_utils, duthost_utils, dut_monitor, `ansible/devutil` and ptftests.
- **Reviews:** no human reviews; requested reviewers silent. **Matches description:** Partial (commit 2 undescribed). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial — KVM inventory sets neither port nor proxy, so only the unchanged default path runs; evidence is an 8102 port-forward only.
- **Posted (blocking, round 1 on `fad457e`):** retitle + ProxyJump/ProxyCommand run; dut_monitor reuses dead sock after reboot and ignores `port`; IPv6 fallback re-targets IPv4 (`dut_utils.py:742`); `-W %h:%p` needs IPv6 brackets (`utilities.py:1440`); unguarded `_hostvars`; subprocess leaks; unused `sock=` hunks; unupdated siblings; Nit `shlex.join`.
- **Before merging:** EasyCLA "not signed" (2026-04-17), no clearance seen.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24656"></a>

### [PR #24656](https://github.com/sonic-net/sonic-mgmt/pull/24656) — Support range-based QUEUE config keys in qos_sai_base.py.
- **Author / affiliation / trust:** bchovva / Marvell / Medium
- **➡ Recommendation:** **Request changes (evidence).** Correct fix for the Marvell range-key break, but it edits shared QoS base infra and CI cannot run the new branch.
- **Type / complexity:** Bug fix + test improvement / Low, 1 file, +35/-1.
- **Summary:** Adds `_get_queue_config_key()` to `QosSaiBase`, matching per-queue (`|3`) or range (`|0-2`) `QUEUE` keys so `testQosSaiDwrrWeightChange` works on Teralynx d64p512t / dbmvtx9180.
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (`Fixes #` placeholder left).
- **CI runs the test?** Partial. VS `qos_config.j2` emits only per-queue keys, so the range branch never runs; no HW evidence, and the vendor-own-HW exception doesn't apply to shared infra.
- **Posted (blocking, round 1 on `ab23cd7`):** a passing range-key DUT log showing resolved `|0-2`/`|3-4` keys plus one per-queue-key run; handle comma-separated multi-port keys (Centec, Inventec SKUs), which now hit the new assert at `:580`; which 202505/202511 image needs the backport.
- **Before merging:** drop the `SONICDC-1448:` prefix from the squash message.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25171"></a>

### [PR #25171](https://github.com/sonic-net/sonic-mgmt/pull/25171) — bgp: fix test_bgp_vnet setup failure on topologies without a Vnet2 dynamic peer
- **Author / affiliation / trust:** nsoma26 / Cisco / Low
- **➡ Recommendation:** **Request changes (evidence).** The guard is correct for the setup error, but the dynamic-peer tests still fail deterministically on the target topologies.
- **Type / complexity:** Bug fix (test) / Low, 1 file, +18/-6.
- **Summary:** `setup_vnet_cfg` runs `neighbor BGPSLBPassive allowas-in 1` in Vnet2 only when an IPv4 `ARISTA03T1` neighbor exists, mirroring the `vnet_config_db.j2` guard (regression from #24074).
- **Reviews:** bpar9 approved at head (empty body). **Matches description:** Partial ("unblocks the module" overstated). **Conflicts / dups:** none. **Linked issues:** `Fixes #25167` would auto-close prematurely.
- **CI runs the test?** Partial — VS t0 has ARISTA03T1, so only the unchanged branch runs; the new branch has no coverage and no run is attached.
- **Posted (blocking, round 1 on `0aa4fe6`):** on t0-isolated-(v6-)d32u32s2 the peer stays `""` (`:177`) and no PortChannels bind uplinks into Vnet1/Vnet2; add an applicability skip or attach a full-module pass; use "Related to #25167".

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25266"></a>

### [PR #25266](https://github.com/sonic-net/sonic-mgmt/pull/25266) — 25261: [EosHost] stale Ansible connection vars cause EOS auth failures and wrong VM in parallel BGP tests
- **Author / affiliation / trust:** KarthikH1993 / unknown (Cisco testbed hints, unconfirmed) / Low
- **➡ Recommendation:** **Request changes (evidence).** Both "fixes" read as no-ops on source, yet every `eos_*` call pays an extra Ansible run; no hardware evidence on unmodified upstream.
- **Type / complexity:** Bug fix (shared test framework) / Med, 2 files, +36/-6.
- **Summary:** Clears connection extra_vars and runs `meta reset_connection` before every EosHost module call, adds EOS enable context, and deepcopies `parallel_run` kwargs.
- **Reviews:** bpar9 review dismissed; his WARNING-level thread addressed but unresolved. **Matches description:** No (`ansible_network_cli_persistent: False` not in diff; per-call reset undisclosed). **Conflicts / dups:** partial overlap with master's #23339 extra_vars fix. **Linked issues:** #25261 via malformed `Fixes # 25261`.
- **CI runs the test?** Partial. cEOS t1-lag green; the intermittent hardware-only failure is not reproduced. Traceback runs through out-of-tree `cisco_sim.py`.
- **Posted (blocking, round 1 on `38045dd`):** before/after HW runs on unmodified upstream; prove or drop the reset (`eos.py:299-304`); drop `parallel.py:222` deepcopy; fix description; #1941 -> #25261; fix `Fixes` syntax, ask about symptom C; `ansible_become_password` behaviour change.
- **Before merging:** no approving review; affiliation unknown, so the COI gate can't be evaluated.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25368"></a>

### [PR #25368](https://github.com/sonic-net/sonic-mgmt/pull/25368) — Fix edit of parameter skip_xcvrd_cmis_mgr for fanout
- **Author / affiliation / trust:** AntonHryshchuk / Nvidia / Expert
- **➡ Recommendation:** **Request changes (evidence).** The fix is correct and stops real JSON corruption. Rule 10 still needs a fanout deploy on an image that actually loads the edited files.
- **Type / complexity:** Bug fix (fanout deploy role) / Low, 3 files, +9/-6.
- **Summary:** The fanout `skip_xcvrd_cmis_mgr` lineinfile task in `fanout_sonic_{202311,202405,202505}.yml` now uses an anchored regex with `backrefs`, so the indent and trailing comma survive.
- **Reviews:** AharonMalkin and echuawu APPROVED at head; Xichen96 DISMISSED (their drop-202605 ask is addressed). The bot's merge-risk request for a deploy run is still open. **Matches description:** Yes (understates the old corruption). **Conflicts / dups:** none (#28139 is complementary). **Linked issues:** none.
- **CI runs the test?** No. No PR gate runs `fanout.yml`, and master/202611 images never reach these files (`fanout_sonic.yml:78-106`).
- **Posted (blocking, round 1 on `b173872`):** deploy output on a 202311 / 2024 / 202505 Mellanox fanout, the resulting JSON passing `json.tool` with `true,` kept, and pmon/xcvrd and interfaces up afterwards. Minor: the body should say the old task broke the JSON and that a missing key is now left untouched.
- **Before merging:** Xichen96 needs to approve (or a human `--participant-ok`). A maintainer should remove the stale `Tested for 202605 branch` label.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25719"></a>

### [PR #25719](https://github.com/sonic-net/sonic-mgmt/pull/25719) — [pfcwd] Avoid EOS fanout shell for PFC storm hwsku lookup
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** The remaining `stat`/`file`/`copy` calls in `deploy_pfc_gen()` use the same ssh/linux AnsiballZ path as the removed `shell`, so the fix is undemonstrated.
- **Type / complexity:** Bug fix (test infra, fanout side) / Low, 1 file, +6/-4.
- **Summary:** In `tests/common/helpers/pfc_storm.py`, replaces the EOS fanout `show version` shell call (fails on a Python 3.7.3 fanout) with inventory `peer_info['hwsku']`, adds `Arista-7060DX5`/`PX5` keys, and rewrites a `docker cp` f-string.
- **Reviews:** only a CodeQL thread (addressed); no human reviewer. **Matches description:** Yes at diff level; No at goal level (failure likely moves). **Conflicts / dups:** none. **Linked issues:** internal ADO PBI only.
- **CI runs the test?** No. `deploy_pfc_gen()` returns early for `vs`; only `py_compile` shown.
- **Posted (blocking, round 1 on `437f992`):** a passing `test_pfcwd_actions` run on the 3.7.3 EOS fanout, or explain why `stat`/`file`/`copy` succeed, or convert the rest of the deploy path. Non-blocking: log hwsku and resolved chip; `docker cp` churn and vestigial helper name.
- **Before merging:** squash must drop `Co-authored-by: Copilot`; 202605 backport request lacks tested-branch info.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25788"></a>

### [PR #25788](https://github.com/sonic-net/sonic-mgmt/pull/25788) — [gnmi] Fix CRL server creation in mgmtIpv6Only setups
- **Author / affiliation / trust:** vitor-arista / Arista / High
- **➡ Recommendation:** **Request changes (evidence).** The fix is correct and IPv4 behaviour is byte-identical, but the IPv6-only branch it fixes never runs in CI and this is shared infra.
- **Type / complexity:** Bug fix (test framework) / Low, 3 files, +5/-5.
- **Summary:** Makes `duthost` required in `create_revoked_cert_and_crl` (`common/helpers/gnmi_utils.py`) so the revoked cert's CRL URL uses `get_ptf_crl_server_ip()`, pointing at the PTF IPv6 address on mgmt-IPv6-only DUTs.
- **Reviews:** hdwhdw APPROVED on head; no open threads; buildbot's backport-evidence ask awaits results. **Matches description:** Yes (title says server bind; it's the CRL URL). **Conflicts / dups:** Low; partial overlap with merged #27825 (2 of 3 call sites). **Linked issues:** none.
- **CI runs the test?** Partial; KVM runs `gnmi/test_gnmi.py` on IPv4 mgmt only. No IPv6-only evidence.
- **Posted (blocking, round 1 on `5b978f5`):** passing `test_gnmi_authorize_failed_with_revoked_cert` log on an `is_mgmt_ipv6_only` testbed showing CRL fetch from the PTF v6 URL; non-blocking: reword squash title, note #27825 overlap, 202511 cherry-pick hunk needs dropping.
- **Before merging:** branch ~867 commits behind; consider an update so CI runs on a fresh base.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26562"></a>

### [PR #26562](https://github.com/sonic-net/sonic-mgmt/pull/26562) — [pc] Skip higher LAG ID test before PTF setup
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** Correct, minimal reorder, but the only verification is `py_compile` and CI cannot reach the lazily resolved T2 VOQ path.
- **Type / complexity:** Bug fix (fixture ordering) / Low, 1 file, +2/-1.
- **Summary:** `test_po_update_with_higher_lagids` gets `ptfadapter` via `request.getfixturevalue` after the T2 VOQ skip, so non-T2 testbeds skip without PTF setup (motivated by a 202605 dualtor nightly ERROR).
- **Reviews:** Copilot summary only. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (internal PBI 38951218).
- **CI runs the test?** Partial. KVM reaches the skip, but the T2 VOQ path is skipped on vs t2; no hardware run.
- **Posted (blocking, round 1 on `8b681f9`):** a T2 VOQ chassis run showing the test still passes, and a whole-module dualtor run showing SKIPPED not ERROR; heads-up that `test_po_update_io_no_loss` still requests `ptfadapter` eagerly.
- **Before merging:** 202605 backport checkbox set (release managers own labels).
- **Note:** chassis (Rule 11): review only unless a human clears it as generic fixture ordering (`--not-chassis`).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26621"></a>

### [PR #26621](https://github.com/sonic-net/sonic-mgmt/pull/26621) — Fix pfc watchdog wrong configuration on cacl test on lossy only skus
- **Author / affiliation / trust:** AharonMalkin / Nvidia / High
- **➡ Recommendation:** **Request changes (evidence).** Plausible fix copying existing precedent, but it only runs on lossy-only hardware CI never uses, and the body names no SKU, log or symptom.
- **Type / complexity:** Bug fix (test-side config) / Low, 1 file, +10/-1.
- **Summary:** `generic_config_updater/test_cacl.py` `restore_test_env` sets `default_pfcwd_status=disable` in `init_cfg.json` before minigraph reload on `LOSSY_ONLY_HWSKUS`, restoring it in `finally`.
- **Reviews:** AntonHryshchuk APPROVED on a pre-force-push SHA (stale, same company). **Matches description:** Yes (terse). **Conflicts / dups:** Low / none. **Linked issues:** none (backport tracking issue blank).
- **CI runs the test?** Partial; KVM green but `vlab` SKUs never take the new branch; Broadcom/Arista SKUs in the list, so vendor exception doesn't apply.
- **Posted (blocking, round 1 on `5551b59`):** lossy-SKU run (SKU, image, log) and the symptom without the fix (swss 222d59f5 may have removed it on master); question on golden-config override re-enabling pfcwd; Nit: move calls inside `try`; side question on three sibling tests.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26734"></a>

### [PR #26734](https://github.com/sonic-net/sonic-mgmt/pull/26734) — [platform_api] add supervisor readiness check before waiting for port
- **Author / affiliation / trust:** rotem-zahavi-NV (commit author Yael Tzur) / NVIDIA / Unproven
- **➡ Recommendation:** **Request changes (evidence).** Shared infra with only happy-path CI needs a hardware log, and the stated mechanism is wrong: the timeout bump is the real fix.
- **Type / complexity:** Bug fix (test framework helper) / Low, 1 file, +14/-1 (used by ~25 modules).
- **Summary:** `start_platform_api_server` polls `supervisorctl status` for RUNNING (30 s) and raises the port `wait_for` timeout from 10 s to 30 s.
- **Reviews:** AntonHryshchuk (NVIDIA, same company) approved at head; no threads. **Matches description:** Partial (RUNNING fires after `startsecs`, not after the import). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial — KVM `test_techsupport` hits the happy path; `platform_tests/api/*` skip on vs; no platform or log given.
- **Posted (blocking, round 1 on `7368011`):** the poll returns ~1 s after spawn (`startsec=0` at `:1226` is a typo); fix the comment/description or make the poll meaningful (fix `startsecs`, fail fast on FATAL, dump status on timeout); name the platform and attach a passing run log.
- **Before merging:** mssonicbld shows `/tests/common/platform/` lacks a qualified approver; requested reviewers silent.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26787"></a>

### [PR #26787](https://github.com/sonic-net/sonic-mgmt/pull/26787) — Wait for sensord restart after supervisorctl
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** The change is right (`startsecs=0` makes the 3 s sleep a real race), but KVM CI skips both changed paths and only `py_compile` was reported.
- **Type / complexity:** Bug fix (test flakiness) / Low, 1 file, +2/-2.
- **Summary:** Replaces two `time.sleep(3)` after `supervisorctl restart lm-sensors` in `platform_tests/test_platform_info.py:128,156` with `wait_until(30, 1, 0, ...check_sensord_status...)`, for a flaky SN2700 nightly.
- **Reviews:** Copilot named-predicate nit open (cosmetic); bot wants "Tested branch" info for the backport. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (internal PBI).
- **CI runs the test?** No; module is physical-only and `test_sensord.py` skips without `sensors.conf` on VS. No HW evidence.
- **Posted (blocking, round 1 on `1905f3b`):** one passing physical-DUT run (ideally the SN2700) of `daemon/test_sensord.py` plus a PSU test via `psu_test_setup_teardown`; that run also answers the bot's backport ask.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26788"></a>

### [PR #26788](https://github.com/sonic-net/sonic-mgmt/pull/26788) — [dualtor_io] Improve reboot disruption sampling
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** Validation is explicitly pending and CI skips the test. The PR's own numbers suggest the real outage is ≥~22 s, so 0.01 s sampling may still not get under 30 s.
- **Type / complexity:** Bug fix (test measurement) / Low, 1 file, +8/-1.
- **Summary:** Sets `send_interval=0.01` on the t1→server call in `test_active_tor_reboot_downstream_standby`, blaming a ~33.9 s reading on a 56-port testbed on 5.6 s per-server quantization.
- **Reviews:** Copilot's inline thread is addressed. No human reviewer. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (internal ADO only).
- **CI runs the test?** No. It's skipped on vs (`pr_test_skip_scripts.yaml`, `tests_mark_conditions.yaml`), and there's no hardware run.
- **Posted (blocking, round 1 on `ff39323`):** a passing run on the 56-port testbed with per-server `longest_disruption`, which also shows 0.01 s doesn't bring back the #10276 heartbeat loss; rework the `:111-117` comment that blames the whole gap on sampling. Nits: about 20 sibling calls keep 0.1 s (follow-up?); drop the `Co-authored-by: Copilot` trailers at squash.
- **Before merging:** zero approvals. The 202605 backport applies cleanly.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26930"></a>

### [PR #26930](https://github.com/sonic-net/sonic-mgmt/pull/26930) — test_intf_fec: Add support for platform x86_64-nokia_ixr7220_h6_128-r0
- **Author / affiliation / trust:** bingwang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** CI can't run this test and the vendor-own-HW exception doesn't apply (Nokia's LGTM was solicited), so a passing H6-128 run is needed.
- **Type / complexity:** Feature enhancement (test enablement) / Low, 1 file, +2/-1.
- **Summary:** Adds `"nokia_ixr7220"` to `SUPPORTED_PLATFORMS` in `platform_tests/test_intf_fec.py`. Verification was "reviewed the matching logic", no DUT run.
- **Reviews:** Pavan-Nokia and ekc-arista APPROVED; no threads. **Matches description:** Partial (substring enables all nine IXR7220 platforms; only the stats-counter test runs on Broadcom). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No. Module skipped on `vs`; no HW evidence.
- **Posted (blocking, round 1 on `15fcd73`):** passing `test_verify_fec_stats_counters` on H6-128 or an explicit Nokia request; narrow to `nokia_ixr7220_h6_128` or confirm family-wide scope (older SAIs may print `N/A`); nit: description should say only the stats test runs.
- **Before merging:** combined status was still `pending`; re-check.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26951"></a>

### [PR #26951](https://github.com/sonic-net/sonic-mgmt/pull/26951) — Fix AnsibleHostBase: set self.hostname first so real host-construction errors are not masked
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** Safe on the success path, but three lenses found no reachable path where it affects the reported `ValueError`; no caller keeps an object whose `__init__` raised.
- **Type / complexity:** Bug fix (test framework) / Low, 1 file, +6/-1.
- **Summary:** Moves `self.hostname = hostname` to the top of `AnsibleHostBase.__init__` (`base.py:138-143`), claiming it unmasks construction errors behind 807 nightly failures / 30 days.
- **Reviews:** CodeQL overwrite alert answered by author (harmless); author-posted Copilot review asked for a regression test, unanswered. **Matches description:** Partial (claimed effect unsupported). **Conflicts / dups:** none. **Linked issues:** none (ADO 38753996).
- **CI runs the test?** Partial. Success path runs in every KVM job; the targeted failure path runs nowhere.
- **Posted (blocking, round 1 on `393cb14`):** one full nightly traceback or a unit test reproducing the `ValueError` on master; make the new comment describe the real mechanism.
- **Before merging:** confirm the CodeQL thread is resolved.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27014"></a>

### [PR #27014](https://github.com/sonic-net/sonic-mgmt/pull/27014) — [vrf] Account for VRF|default row in CONFIG_DB
- **Author / affiliation / trust:** nsoma26 / Cisco / Medium
- **➡ Recommendation:** **Request changes (evidence).** The APPL_DB skip rests on a premise that is false on upstream master and removes coverage. The change has never run on a testbed.
- **Type / complexity:** Bug fix (test fix) / Low, 1 file, +10/-3.
- **Summary:** Skips `default` in the `test_vrf_in_appl_db` loop and drops the `+1` in the ASIC_DB VIRTUAL_ROUTER count when CONFIG_DB has a `VRF|default` row.
- **Reviews:** wsycqyz APPROVED at head with three notes (name the image, vrfmgrd not orchagent, a shared filter helper), none addressed. **Matches description:** Partial (premise not upstream; "verified" contradicted by the body). **Conflicts / dups:** none (#24864 related). **Linked issues:** `Fixes #` placeholder; #21700 is the relevant one.
- **CI runs the test?** No. `vrf/test_vrf.py` is skipped in PR CI and everywhere while #21700 is open. Body says not yet run.
- **Posted (blocking, round 1 on `0b39ab2`):** drop or scope the APPL_DB skip at `:738-742` (`vrfmgr.cpp:401-419` writes `VRF_TABLE:default`); name the image that creates `VRF|default`; a hardware `TestVrfCreateAndBind` pass with the skip overridden. Minor: cite #21700. Nit: sibling loops. The ASIC_DB change is noted as correct.
- **Before merging:** the qualified-approval check is 0/1.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27098"></a>

### [PR #27098](https://github.com/sonic-net/sonic-mgmt/pull/27098) — [generic_config_updater] Ignore expected empty BGP prefix log
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** CI can't reach the fixture and the ignore now applies to every vendor, so a non-Cisco hardware run and the actual syslog line are needed.
- **Type / complexity:** Bug fix (loganalyzer ignore) / Low, 1 file, +7/-3.
- **Summary:** `_ignore_allow_list_errlogs` in `test_bgp_prefix.py` now ignores bgpcfgd's "BGP ALLOWED 'SET' message with no prefixes specified" on all platforms; the Cisco default-community ignore stays HWSKU-gated.
- **Reviews:** none; author's own AI-review item addressed at head. **Matches description:** Partial (root cause "empty leaf-list path" doesn't hold; `remove_last_prefix` keeps v6). **Conflicts / dups:** none. **Linked issues:** none (ADO 39294847).
- **CI runs the test?** No. Skipped on VS (#18445) and KVM runs `--disable_loganalyzer`.
- **Posted (blocking, round 1 on `3149da9`):** passing `test_bgp_prefix_tc1_suite` run (both `community` params, loganalyzer on) on a non-Cisco t1; full syslog line to identify the emitting step and fix the description.
- **Before merging:** strip `Co-authored-by: Copilot` from the squash message.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27114"></a>

### [PR #27114](https://github.com/sonic-net/sonic-mgmt/pull/27114) — [hash_test] Increase sporadic-loss retry from 2 to 3 for NVGRE/VxLAN hash tests
- **Author / affiliation / trust:** gshemesh2 / Nvidia / Medium
- **➡ Recommendation:** **Request changes (evidence).** The cited failure is explained by 202605 lacking #26083; nothing shows two tries fail on master/202611, and a third try on the identical packet can mask a repeatable drop.
- **Type / complexity:** Bug fix (flake tolerance) / Low, 1 file, +2/-2 (shared HashTest base).
- **Summary:** Raises `retry_call` tries 2→3 in `HashTest.check_ipv4_route`/`check_ipv6_route` (`ptftests/py3/hash_test.py`), citing one-packet misses on 202605 RC76.
- **Reviews:** dprital APPROVED at head (empty body). **Matches description:** Partial (applies to all HashTest variants). **Conflicts / dups:** Low; #28224 semantic interaction / none. **Linked issues:** none.
- **CI runs the test?** No; PTF skipped on KVM non-vpp, `test_nvgre_hash` skipped on vs.
- **Posted (blocking, round 1 on `7569f4f`):** master/202611 log with two consecutive misses or pass rates at 2 vs 3; hardware results for `test_vxlan_hash`/`test_nvgre_hash`; drop counters/syslog behind "DUT clean"; 202605 fix is a backport of #26083; scope covers `test_hash`/IP-in-IP too.
- **Before merging:** qualified-approval bot 0/1; dprital not mapped; consider pinging dprital since our RC diverges.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27252"></a>

### [PR #27252](https://github.com/sonic-net/sonic-mgmt/pull/27252) — Skip srv6/test_srv6_static_config.py on Marvell Teralynx (SRv6 not supported)
- **Author / affiliation / trust:** NAVINAAAA / unknown (personal gmail) / Unproven
- **➡ Recommendation:** **Request changes (evidence).** The skip is legitimate only as an applicability gate, and nothing shows the failure is a SAI-level SRv6 rejection; EasyCLA is unsigned.
- **Type / complexity:** Test skip / Low, 1 file, +3/-2.
- **Summary:** Adds `asic_type in ['marvell-teralynx']` to the module-level skip for `srv6/test_srv6_static_config.py` and to the `test_uDT46_config` entry.
- **Reviews:** none (bots only). **Matches description:** Partial (`test_uDT46_config` is `asic('vs')`, so never ran on Teralynx). **Conflicts / dups:** none. **Linked issues:** #27792 (Fixes, auto-closes).
- **CI runs the test?** No. Term matches only Teralynx; no hardware log in PR or issue.
- **Posted (blocking, round 1 on `11bb9ec`):** paste the Teralynx failing output (orchagent MySID/SAI error) or Marvell owner confirmation; sign EasyCLA; fill backport tracking/failure-type fields; nits: uDT46 hunk is a no-op, tidy reason text.
- **Before merging:** EasyCLA must be signed.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27277"></a>

### [PR #27277](https://github.com/sonic-net/sonic-mgmt/pull/27277) — [smartswitch] Add t1-d96u4 topology and Mellanox-SN4280-O4X96 HWSKU
- **Author / affiliation / trust:** fzjalfred / Nvidia / High
- **➡ Recommendation:** **Request changes (evidence).** Shared `ansible/` changes alter addressing on every converged topology with 78+ peers and add an exabgp `update` to every deploy, with no add-topo or sanity evidence. The title also misstates scope.
- **Type / complexity:** Feature (HWSKU bring-up) + shared-infra fix + test timeouts / Med, 8 files, +65/-7.
- **Summary:** Registers O4X96 (SPC3 list, alias map), adds an nhipv4 /31 skip to the cEOS converger, runs `supervisorctl reread && update` on exabgp, scales three BGP timeouts, and skips multipath_relax on t1-d96u4. The topo file is already on master (#25903).
- **Reviews:** nhe-NV APPROVED (same company). liat-grozovik's CI question was answered with no reply; 7 requested reviewers silent. **Matches description:** Partial (no "VPP cleanup"; bbr timeout unlisted). **Conflicts / dups:** none. **Linked issues:** 16 refs, none closing.
- **CI runs the test?** Partial. Nothing deploys t1-d96u4, a 78+-peer converged topology, or an exabgp redeploy.
- **Posted (blocking, round 1 on `17ed8d0`):** add-topo + deploy-mg + sanity on t1-d96u4 and one large converged topology, plus an exabgp redeploy. Minors: retitle; the `update` motivation; add O4X96 to `mellanox_data.py` `SPC3_HWSKUS`; port the skip to `csonic_topo_converger.py`; the `test_bgp_session` route count is sampled too late. Nits; SmartSwitch question.
- **Before merging:** liat-grozovik hasn't approved; qualified approval 0/8 files. Backport labels need per-branch evidence.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27338"></a>

### [PR #27338](https://github.com/sonic-net/sonic-mgmt/pull/27338) — [vxlan] Skip v4-outer encap types for test_vxlan_ecmp and test_vxlan_crm on v6-only topos
- **Author / affiliation / trust:** AntonHryshchuk / Nvidia / Expert
- **➡ Recommendation:** **Request changes (evidence).** Legitimate, low-risk skip, but the new branch never runs in CI, evidence is a one-line claim, and two siblings are uncovered.
- **Type / complexity:** Bug fix (test applicability gate) / Low, 1 file, +4/-0.
- **Summary:** Module-scoped `fixture_setUp` in `vxlan/test_vxlan_ecmp.py` skips `v4_in_v4`/`v6_in_v4` when `is_ipv6_only_topology`, since `t1-isolated-v6-*` has no IPv4 peers; crm imports the same fixture.
- **Reviews:** illia-kotvitskyi APPROVED at head (same company). **Matches description:** Partial (siblings uncovered; underlay_ecmp silently covered). **Conflicts / dups:** Low / none. **Linked issues:** none.
- **CI runs the test?** No for the changed path; PR gate runs only non-v6 t1 topologies. Evidence text-only.
- **Posted (blocking, round 1 on `e106f96`):** log from a `t1-isolated-v6-*` testbed showing v4-outer skips and v6-outer pass; same guard in `test_vxlan_ecmp_switchover.py` (`:61`) and `test_vxlan_bfd_tsa.py` (`:91`) or a follow-up; non-blocking: fill 202611 backport fields.
- **Before merging:** needs an independent (non-Nvidia) approval.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27437"></a>

### [PR #27437](https://github.com/sonic-net/sonic-mgmt/pull/27437) — [snmp] Skip recirculation RIF in error/discard interface selection
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Request changes (evidence).** There's no hardware pass for a branch CI can't reach, and the stated root cause conflicts with product source, so the fix may be masking an SNMP/counter bug.
- **Type / complexity:** Bug fix (test-only) / Low, 1 file, +5/-0.
- **Summary:** `get_interfaces()` in `test_snmp_interfaces.py` skips `Ethernet-Rec*` and `Recirc` names, so PortChannel-only VOQ topologies stop picking `Ethernet-Rec0` (`KeyError: 'ifInDiscards'`).
- **Reviews:** saravanan-nexthop APPROVED at head; nothing open. **Matches description:** Partial (root cause contradicted; `Recirc` clause is dead). **Conflicts / dups:** rebase overlap with the author's #29670 / #27571. **Linked issues:** tracking #27594 is not linked.
- **CI runs the test?** Partial. KVM runs it, but no CI topology has an `Ethernet-Rec*` RIF, and VS t2 skips the file.
- **Posted (blocking, round 1 on `c0e6b3a`):** a hardware log showing `Selected interfaces:`; root cause vs snmpagent `mibs/__init__.py:293-306` (asks for image version, `snmpwalk`, COUNTERS hgetall) and reword the comment; the `Recirc` clause can't match; `Ethernet-IB` / `Ethernet-BP` gap, so use `^Ethernet\d+$`; add `Fixes #27594`.
- **Note:** if the `ifInDiscards` row is really missing on the image, that is a product bug worth its own issue.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27496"></a>

### [PR #27496](https://github.com/sonic-net/sonic-mgmt/pull/27496) — Display bgp counters along with PTF capture for better debugging in case of failure
- **Author / affiliation / trust:** DeekshaBhandary / unknown (labels triage-Arista, triage-Nexthop) / Unproven
- **➡ Recommendation:** **Request changes (evidence).** Statically sound against FRR, but CI never reaches the dump path and the body has no run evidence; this is the only ask.
- **Type / complexity:** Test improvement (failure diagnostics) / Low, 1 file, +31/-1.
- **Summary:** In `bgp/test_bgp_update_timer.py`, appends `show [ip|ipv6] bgp neighbors <ip>` output to the pcap-validation `pytest.fail` message, and clears per-neighbor `message-stats` each route iteration (undocumented).
- **Reviews:** bpar9 and anamehra APPROVED at head; vrajeshe "@bpar9 FYI" with no review; mssonicbld missing-test-info note unaddressed. **Matches description:** Mostly (per-iteration clear unmentioned). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. Clear helper runs green on t0/t1-lag/multi-asic/vpp; the dump only runs on failure; no HW evidence.
- **Posted (blocking, round 1 on `993348f`):** attach one log showing the counter dump (real or forced failure) and fill Tested branch/Test result; nit: mention the `clear bgp <ip> message-stats`, which also disables FRR duplicate-UPDATE suppression for the peer.
- **Before merging:** awaiting vrajeshe (commented, not approved); backport boxes ticked with no tracking issue.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27705"></a>

### [PR #27705](https://github.com/sonic-net/sonic-mgmt/pull/27705) — Fix autostate CMIS loganalyzer ignore
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** The ignore is correct and low-risk, but CI never runs the cisco-8000 branch and the vendor-own-hardware exception doesn't apply.
- **Type / complexity:** Bug fix (loganalyzer ignore) / Low, 1 file, +8/-0.
- **Summary:** Adds a cisco-8000-only ignore for `ERR pmon#CmisManagerTask: ... no suitable app for the port appl ...` to `vlan/test_autostate_disabled.py`'s loganalyzer fixture across all frontend DUTs, after a Cisco-8101 dualtor nightly failure.
- **Reviews:** none. **Matches description:** Yes ("expected transient" not supported by product source). **Conflicts / dups:** none. **Linked issues:** none (internal PBI).
- **CI runs the test?** Partial; in the t0 gate, but KVM is `vs` so the new branch never executes. Only `compileall` reported.
- **Posted (blocking, round 1 on `d139edf`):** one passing Cisco-8101 dualtor run with loganalyzer, or Cisco SME confirmation; suggest fixing stale `loganalyzer_common_ignore.txt:330` (old `pmon#xcvrd: ... CMIS:` format) instead; the ERR leaves the port in `CMIS_STATE_FAILED`, so it isn't transient.
- **Note:** if the author takes the common-ignore suggestion, the `ansible/` edit makes the next round a Full review (Rule 10).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29643"></a>

### [PR #29643](https://github.com/sonic-net/sonic-mgmt/pull/29643) — [transceiver] Add VDM Adv TC1 and S1 tests
- **Author / affiliation / trust:** pnakka28 / Microsoft / High
- **➡ Recommendation:** **Request changes (evidence).** The only hardware run predates `f7509a1`, which made every TC1/S1 case stricter, and CI doesn't run these tests.
- **Type / complexity:** New test suite + helper move / Med, 6 files, +525/-151 (mostly a verbatim move).
- **Summary:** Adds VDM Advanced TC1 (bulk subport admin down/up: VDM keeps publishing, recovers, flap +2) and Scenario S1 (VDM recovery after reboots, config reload, daemon restarts and `sfputil reset`). Moves the TC4 sampling helpers into `vdm_helpers.py`.
- **Reviews:** az-pz APPROVED on head (offline simulation, not hardware). All 7 Copilot / az-pz threads addressed. **Matches description:** Partial (the Test result is from `603697c`; doesn't say `recovery_time_sec` is now mandatory). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No. `tests/transceiver/` is ptp-topology only. Warm/fast reboot has never run on hardware.
- **Posted (blocking, round 1 on `6eba1eb`):** re-run `tests/transceiver/vdm/` on hardware at `6eba1eb` and update the Test result (warm/fast is a bonus). Nits: fixed sleep via `recover_wait_sec`, stale S1 step 4 in the plan, note that `recovery_time_sec` is mandatory, vague commit messages.
- **Before merging:** the qualified-approval bot shows 1 of 6 files, so a code-owner approval may still be needed.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29800"></a>

### [PR #29800](https://github.com/sonic-net/sonic-mgmt/pull/29800) — [memory_utilization] Raise monit memory_usage high threshold for Mellanox SN3800
- **Author / affiliation / trust:** Pterosaur / Microsoft / Expert
- **➡ Recommendation:** **Request changes (evidence).** Correct and consistent with the other 8 GB platforms, but CI never runs the SN3800 path and the author is not the hardware vendor.
- **Type / complexity:** Bug fix (threshold calibration) / Low, 1 file, +21/-1.
- **Summary:** Adds HWSKU group `Mellanox-SN3800` (ACS-MSN3800, Mellanox-SN3800-D112C8) and raises the monit `memory_usage` high threshold to 75% (increase check stays 10pp).
- **Reviews:** Copilot only. **Matches description:** Yes (title covers 2 of 7 SN3800 SKUs). **Conflicts / dups:** possible trivial conflict with #27504. **Linked issues:** none.
- **CI runs the test?** No. KVM uses a VS HWSKU; the body's result is a local simulation.
- **Posted (blocking, round 1 on `5dd31d0`):** a real SN3800 `test_pretest.py` pass, or the failing nightly plus a passing rerun; confirm 75% (0.8pp over the 74.2% spike) held across several nightlies; nit: add the other five SN3800 SKUs or narrow the title.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25896"></a>

### [PR #25896](https://github.com/sonic-net/sonic-mgmt/pull/25896) — [acl] Add tests for the POLICER_ACTION ACL rule action
- **Author / affiliation / trust:** AnantKishorSharma / HPE (Juniper) / Medium (ledger's "Cisco / High" is stale)
- **➡ Recommendation:** **Request changes (hold).** The config-reload case fails on master until buildimage#27859 (ACL_RULE YANG leaf) lands, and the suite errors rather than skips on images/platforms without POLICER_ACTION.
- **Type / complexity:** New test suite / Med-High, 4 files, +1234/-0.
- **Summary:** New t0 suite `tests/acl/policer/` with a custom `POLICER_L3` table type: 13 tests (15 cases) on policer compose, counters, shared OID lifecycle, CIR update, two-rate/byte mode, mirror sharing and config reload.
- **Reviews:** rdhegde (Marvell) DROP+POLICER and POLICER+MIRROR asks open, author silent since 07-22; CodeQL addressed; no approvals. **Matches description:** Partial (gating overstated; #27859 dependency undisclosed). **Conflicts / dups:** none. **Linked issues:** none (swss#4666 merged, buildimage#27859 open, SONiC#2423 HLD).
- **CI runs the test?** No; not in PR lists and 12/13 skip on vs. HW run (QFX5241, "202511") came from a privately patched image.
- **Posted (blocking, round 1 on `c46c1e8`):** hold/skip `test_policer_survives_config_reload` until #27859; module-level capability gate; `setup_meter_rules` races rule programming; dualtor toggle or skip; dead sleeps; re-add race in `release_on_removal`; fix description; defer to rdhegde. Nits: loose log regex, wrong comment.
- **Before merging:** no approvals; buildimage#27859 unmerged.
- **Note:** fix ledger affiliation to HPE (Juniper) / Medium and add the hpe.com domain mapping.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26337"></a>

### [PR #26337](https://github.com/sonic-net/sonic-mgmt/pull/26337) — Add SRM test plan
- **Author / affiliation / trust:** akumarko / Capgemini / Unproven (first PR)
- **➡ Recommendation:** **Request changes (hold).** Hold until HLD sonic-net/SONiC#2374 merges; the feature does not exist yet and several cases as written cannot all pass.
- **Type / complexity:** New test plan (docs only) / Low code, Med content, 1 file, +1382/-0.
- **Summary:** Adds `docs/testplan/srm-test-plan.md` for System Resource Monitoring (per-core CPU, RAM, storage utilization, history, thresholds, alarms, syslog).
- **Reviews:** none; requested reviewers silent. **Matches description:** Partial (rendered body empty, all inside HTML comments). **Conflicts / dups:** none; upstream HLD overlap with SONiC#2355. **Linked issues:** none.
- **CI runs the test?** N-A (not a test).
- **Posted (blocking, round 1 on `0db628d`):** hold on #2374 (+#2355); N/A-vs-default-threshold cases contradict; pin syslog strings, use LogAnalyzer; `>=` boundary, poll-until, pinned load; failure-path cleanup/restore; `stress-ng`/`sysbench` not on image; `config save` before reboot; `statvfs` not `df -h`; scope/runtime; no Markdown structure, stray `Insert at cursor`; make HLD link visible.
- **Note:** Rule 7 description rewrite / author notice pending.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26758"></a>

### [PR #26758](https://github.com/sonic-net/sonic-mgmt/pull/26758) — Add VIAVI sonic-mgmt docker container solution
- **Author / affiliation / trust:** xhe-viavi / VIAVI Solutions / Unproven
- **➡ Recommendation:** **Request changes (hold).** On master `stc_version_map` knows only 4.67/4.91, so the image's default STC 5.62 fails TGEN init; hold until #26829 lands or fold the map change in.
- **Type / complexity:** Feature (tester container + docs) / Low, 3 files, +140/-10.
- **Summary:** Adds `spytest/containers/viavi-ubuntu/` (Ubuntu 24.04, uv venv, STC installer baked in) and rewrites the containers README for VIAVI and Keysight.
- **Reviews:** none; SophiaDou (VIAVI) pinged wangxin. **Matches description:** Partial (3 files not 2; deps trimmed/repinned; installer still in a layer). **Conflicts / dups:** none; coupled to #26829. **Linked issues:** none.
- **CI runs the test?** N-A. No pipeline builds this image.
- **Posted (blocking, round 1 on `eaf5ee2`):** land #26829 first or fold in the 5.x map entries; pin `uv:latest` and cryptography; bind-mount the installer instead of COPY+rm; correct the description.
- **Note:** hold for #26829.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27040"></a>

### [PR #27040](https://github.com/sonic-net/sonic-mgmt/pull/27040) — [snappi][rocev2] TC3: DCQCN congestion control test for AI traffic
- **Author / affiliation / trust:** vikumarks / Keysight Technologies / Medium
- **➡ Recommendation:** **Request changes (hold).** Can't run on master until #29644 merges, the new hardware run doesn't match this head, and the description the author says was fixed is unchanged.
- **Type / complexity:** New test suite / Med, 1 file, +379/-0.
- **Summary:** RoCEv2 TC3 on snappi/IxNetwork: DCQCN under N:1 incast across ECN codepoint × scenario × endpoints, checking loss/NAK, ECN-CE, ACK/CNP counters, PFC tolerance and latency caps.
- **Reviews:** our round-1 CHANGES_REQUESTED (c539695); author replied and pushed; vmittal-msft's reduced-scope items unanswered. **Matches description:** No (body still old scope/results). **Conflicts / dups:** none. **Linked issues:** depends on open #29644.
- **CI runs the test?** No — needs IxNetwork + physical DUT; `import *` + `noqa F405` hides the missing symbol.
- **Posted (blocking, round 2 on `c7305f2`):** hold for #29644; re-run at head (cap should be 4094, not 4095) with exact HWSKU; update body and docstring `:36-37`; restrict modular-chassis gate (VOQ keys break cap lookup); PFC precondition; optional counterpoll wredqueue note; scope items stay with vmittal-msft.
- **Before merging:** vmittal-msft has not approved; no approvals on record.
- **Note:** hold until #29644 lands.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27116"></a>

### [PR #27116](https://github.com/sonic-net/sonic-mgmt/pull/27116) — [dhcp_relay]: Restore IPv6 relay test state after failures
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Request changes (hold).** It is stacked on open #26531 and #27115, so merge ordering is a hard gate. The IPv6 tests also lack CI and hardware coverage.
- **Type / complexity:** Bug fix (test cleanup robustness) / Low, 2 files, +51/-57 across the stack (own commit +23/-23).
- **Summary:** Wraps the uplink shutdown/flap in `try/finally` in both `test_dhcp_relay_after_link_flap` tests (v4 and v6), so a failed run no longer leaves uplinks down.
- **Reviews:** Copilot only. Its finally-masking item on the head is open; no human reviews. **Matches description:** Partial (title says IPv6, IPv4 also changes; the diff carries the prerequisites). **Conflicts / dups:** stacked on #26531 / #27115. **Linked issues:** none.
- **CI runs the test?** Partial. IPv4 runs on KVM t0. `test_dhcpv6_relay.py` is skipped on vs (#26645), and there's no hardware run of the link-flap tests at this head.
- **Posted (blocking, round 1 on `d14fb89`):** merge #26531 and #27115 first, then rebase to `d14fb890`; +1 to Copilot on asserts in `finally`; the IPv4 `start_with_uplinks_down` (`:502-525`) needs the same `try/finally`; a hardware pass of the v6 link-flap and uplinks-down tests; poll the bound sockets after `restart_dhcp_service` (#27115). Nit: title.
- **Before merging:** prerequisites first, then rebase and re-review. Drop the Copilot trailers at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-28675"></a>

### [PR #28675](https://github.com/sonic-net/sonic-mgmt/pull/28675) — [snappi][rocev2] TC10: Link failover / recovery on a leaf-spine
- **Author / affiliation / trust:** vikumarks / Keysight / Medium
- **➡ Recommendation:** **Request changes (hold).** It can't run on master until the open #29644 lands. The fixed settle sleeps make the hard restored-link-reuse assert timing-dependent.
- **Type / complexity:** New test suite (one test case) / Med, 1 file, +472.
- **Summary:** RoCEv2 TC10: cross-leaf traffic on 3 pairs. It shuts the busiest sender-leaf uplink mid-traffic and restores it, then asserts no drops, failover, per-flow floors, completion, latency caps and reuse of the restored link.
- **Reviews:** vmittal-msft's findings were answered 2026-12-11; #3 (NAK / loss budget) is only partly closed and needs a re-review. CodeQL thread addressed. **Matches description:** Partial (docstrings still say recovery is "observational"). **Conflicts / dups:** none; #28674 / #28676 share the #29644 gate. **Linked issues:** none.
- **CI runs the test?** No (snappi is hardware only). The author reports 4/4 hardware passes, apparently at head, against a pre-merge #29644.
- **Posted (blocking, round 1 on `2d3b9c8`):** hold for #29644, then rebase and re-check the helper signatures; replace the `SETTLE_SEC` sleeps (L239/L255) with `wait_until` on oper state. Minors: measured-time rates (L329-331), wait for oper up in `finally`, stale docstrings and body, defer to vmittal on NAK / `DROP_TOLERANCE_PCT`. Nit: a follow-up issue for the T2 scenario.
- **Before merging:** #29644 must merge first. vmittal-msft's re-review is pending; no approvals.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29850"></a>

### [PR #29850](https://github.com/sonic-net/sonic-mgmt/pull/29850) — [transceiver]: Verify boot-scoped CMIS startup adoption
- **Author / affiliation / trust:** az-pz (Ariz Zubair) / Microsoft / High
- **➡ Recommendation:** **Request changes (hold).** The new path consumes a STATE_DB field only the unmerged sonic-platform-daemons#1020 produces, and it has never run on hardware; hold until #1020 merges and is bumped.
- **Type / complexity:** Test improvement (shared verification helper) / Med, 5 files, +196/-5.
- **Summary:** `check_cmis_state` accepts all-`ConfigUndefined` lanes only when `cmis_state=READY` and `cmis_default_adopted_boot_id` matches the current boot_id; new `require_config_success` keeps OIR and disruptive firmware strict; adds 22 mock unit tests.
- **Reviews:** Copilot inline r4882021268 (stale port fails all candidates) open, unanswered; no human reviews. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none (tracks sonic-platform-daemons#1020).
- **CI runs the test?** No — suite is PTP-only and the new unit tests run in no pipeline; only a local `pytest --noconftest` run.
- **Posted (blocking, round 1 on `b535aa8`):** hold for #1020 and re-check the field contract; PTP hardware run on a #1020 image (adopted ports pass after restart/hitless FW, OIR still strict); +1 Copilot on `verification.py:488-497`; Nit: brittle `time.monotonic` mock.
- **Note:** also an evidence request; fails closed, so inert on today's images.
- **Round 2 (blocking, on `297aea7`, [second batch](#second-batch-30)):** round-1 code asks (stale peer, brittle clock mock) are fixed with new tests. Still holding: #1020 is unmerged, and the supplemental lab run predates the restructure and covers only cold boot and warm reboot. The author's own "Merge gate" paragraph commits to both; our review backs it.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-17940"></a>

### [PR #17940](https://github.com/sonic-net/sonic-mgmt/pull/17940) — [ansible]: Add generate hosts script
- **Author / affiliation / trust:** Pterosaur (Ze Gan) / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Two reproduced Major defects break the documented default invocation, and no CI runs the unit tests.
- **Type / complexity:** Feature (lab tooling + unit tests) / Med, 2 files, +770/-0.
- **Summary:** New `ansible/scripts/generate_hosts.py` merges mgmt IP/hostname pairs from `ansible/files/sonic_*_devices.csv` into a copy of a base hosts file, with validation, conflict rejection and atomic write; plus a 320-line unit test.
- **Reviews:** 22 inline threads, all fixed at head; stale CHANGES_REQUESTED from wangxin and StormLiangMS; davidm-arista's "why not DNS?" unresolved. **Matches description:** Partial (default invocations fail). **Conflicts / dups:** none; CSV parsing overlaps `device_inventory.py` (Nit). **Linked issues:** none.
- **CI runs the test?** No — the only pytest job is collect-only over `tests/`; `ansible/scripts/tests/` never runs. Last "21 passed" was at 6c9c858.
- **Posted (blocking, round 1 on `762f4b5`):** repo CSVs share 10.251.0.234 → rc=1 without `--override` (L357-375); stock `/etc/hosts` `::1 localhost` aborts (L327-338); pytest output + real run at head; exact-output and rejection-path tests; `--override` help overstates; file mode 644 vs `./generate_hosts.py`; settle davidm-arista's DNS question.
- **Before merging:** wangxin (2026-04-08) and StormLiangMS (2026-07-30) CHANGES_REQUESTED stand, stale but not dismissed.
- **Note:** our 2026-06-16 CHANGES_REQUESTED (14 items, all fixed) is superseded by this round.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-21430"></a>

### [PR #21430](https://github.com/sonic-net/sonic-mgmt/pull/21430) — XFAIL few test cases in test_vrf.py::TestVrfDeletion having a known bug
- **Author / affiliation / trust:** peteranish / Marvell / Medium
- **➡ Recommendation:** **Request changes.** The xfail hides a failure master already fixed test-side (#24864, #22389), is not scoped to 202505 (the only branch with the cited trigger), and nothing shows it still reproduces.
- **Type / complexity:** Test marking (xfail) / Low, 1 file, +12/-0.
- **Summary:** Adds two non-strict xfails for `TestVrfDeletion::{test_vrf1_fib_after_resotre,test_vrf1_neigh_after_restore}`, gated on #20210 and `'t0' in topo_name`; asks for 202505/202511 backports.
- **Reviews:** none; three requested reviewers silent. **Matches description:** Partial (xfail applies on every branch). **Conflicts / dups:** none; ~13 months behind master. **Linked issues:** #20210 (track only, stale-labelled).
- **CI runs the test?** No. `vrf/test_vrf.py` is skipped on vs; no hardware evidence.
- **Posted (blocking, round 1 on `9f4ae67`):** drop the xfail and backport #24864/#22389; entries are dead on master (module skipped under #21700); if kept, gate to `release in ['202505']`; recent HW run showing XFAIL not XPASS; use `topo_type in ['t0']`.
- **Note:** open question for Brad: whether VRF delete stalling under a live FRR BGP VRF is a product bug (not posted).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-21502"></a>

### [PR #21502](https://github.com/sonic-net/sonic-mgmt/pull/21502) — [AI - Snappi] FCS Error Handling Test
- **Author / affiliation / trust:** vikumarks / Keysight / Medium
- **➡ Recommendation:** **Request changes.** Source-verified Blocker: every case crashes parsing `portstat -j`; verifiers can pass vacuously; no hardware run.
- **Type / complexity:** New test suite / Med, 1 file, +601/-0.
- **Summary:** Adds `snappi_tests/dataplane/test_fcs.py`: three FCS scenarios (line-rate bad FCS, 1-to-1 isolation, mixed) × `zero`/`random` modes, implementing the merged FCS test plan; DUT must drop and count in `RX_ERR`.
- **Reviews:** yxieca dismissed; r12f's description ask addressed; bingwang-ms's hardware-run ask (10-22) open, unanswered. **Matches description:** Partial (silent subset of plan; `nut-single-dut` marker). **Conflicts / dups:** none (#20974 closed predecessor). **Linked issues:** none.
- **CI runs the test?** No; needs a physical IxNetwork chassis and `nut` testbed. No hardware evidence.
- **Posted (blocking, round 1 on `97eafe3`):** portstat "Last cached time" line breaks `json.loads` (`:575`); +1 hardware-run ask incl. `zero` mode; non-vacuous guards (`len(bad)>0`, no `unknown`, `Tx Frames>0`, ≥3 ports); marker `nut`; poll `RX_ERR` with `wait_until`; FCS-specific counter question; telemetry string columns / util denominator; note plan subset.
- **Before merging:** no approvals; 5 pending requested reviewers; rerun CI on a fresh merge (base ~6 months behind).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-21652"></a>

### [PR #21652](https://github.com/sonic-net/sonic-mgmt/pull/21652) — [arp] Cleanup leftover PTF IP in test_neighbor_mac to unbreak FDB MAC learning
- **Author / affiliation / trust:** Yogapriya-cisco / Cisco / Medium
- **➡ Recommendation:** **Request changes.** The cleanup is skipped exactly when setup fails, which is when the IP leaks; markx-arista's open try/finally ask is correct and unaddressed.
- **Type / complexity:** Bug fix (test hygiene) / Low, 1 file, +1/-0.
- **Summary:** Adds an `ip addr del` of 20.0.0.2/24 on PTF `eth0` after the fixture `yield` in `arp/test_neighbor_mac.py`, so the leftover IP no longer breaks `fdb/test_fdb_mac_learning.py::testARPCompleted`.
- **Reviews:** markx-arista CHANGES_REQUESTED on head, thread at L258 open, no author reply; vrajeshe only "Following". **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t1-lag and t1-lag-vpp gates, green at head); the cross-test collision itself is not reproduced in CI.
- **Posted (blocking, round 1 on `8df5e6e`):** wrap everything after `__configureNeighborIp` through `yield` in `try:`, do the delete in `finally:` with `module_ignore_errors=True`, as `fdb/test_fdb_mac_learning.py:306-330` already does.
- **Before merging:** markx-arista CHANGES_REQUESTED; vrajeshe never reviewed; combined status shows `pending` despite green check-runs; squash message needs rewriting.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-22236"></a>

### [PR #22236](https://github.com/sonic-net/sonic-mgmt/pull/22236) — [Test Plan] [Smartswitch] Testplan for Smartswitch DPU Fastpath ICMP redirect feature
- **Author / affiliation / trust:** seveerap79 / AMD Pensando / Low
- **➡ Recommendation:** **Request changes.** anders-nexthop's three inline asks are still unaddressed on the head, and TC5 is undefined and can't catch the bug it targets.
- **Type / complexity:** New test plan (docs only) / Low, 1 file, +155/-0.
- **Summary:** Adds `docs/testplan/dash/DASH-FastPath-testplan.md`: three ICMP-redirect flows, TC1-TC4 (PL, PL Redirect, ±NSG) and TC5 for invalid redirects. The implementation is the author's open #23456.
- **Reviews:** yxieca APPROVED (light; docs-only). Copilot threads open. anders-nexthop's L76 / L93 / L150 threads open. **Matches description:** Partial (empty template body; "all DASH testbeds" vs SmartSwitch). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (docs only); hardware evidence belongs to #23456.
- **Posted (blocking, round 1 on `20d514f`):** TC5 needs a data step checking the outer DIP didn't move, plus defined invalid variants; replace the stale L148 counter TODO with `SAI_ENI_STAT_LB_FAST_PATH_ICMP_IN_DROP_PACKETS`; scope L15 to SmartSwitch; +1 to anders's threads; fill in the PR body.
- **Before merging:** anders-nexthop must see the asks addressed and approve. Author inactive about 10 months (stale-PR risk).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-23103"></a>

### [PR #23103](https://github.com/sonic-net/sonic-mgmt/pull/23103) — [tests/everflow]: Fixed issue with Everflow on UpperSpine router
- **Author / affiliation / trust:** aakashtiwari2630-max / Cisco / High
- **➡ Recommendation:** **Request changes.** The expectation is plausible for single-DUT T2, but the predicate is a role proxy that shifts every vendor's UpperSpine expectation on Cisco-only evidence.
- **Type / complexity:** Bug fix (test expectation) / Low, 1 file, +5/-1.
- **Summary:** Reads `DEVICE_METADATA|localhost|type` and sets `ttl_dec = 0` for UpperSpineRouter so everflow stops expecting an outer ERSPAN TTL decrement on single-node T2 (Cisco 8223).
- **Reviews:** none formal; backport bot asks for tested-branch/result. **Matches description:** Partial (VOQ `dest_ports[0]` left at 1; per-call config_facts unstated). **Conflicts / dups:** semantic interaction with merged #25244 (`ttl_dec` reused for inner SMAC). **Linked issues:** none.
- **CI runs the test?** No — no t2 everflow in `pr_test_scripts.yaml`, KVM t2 DUT isn't UpperSpine; 8223 log has no pytest summary.
- **Posted (blocking, round 1 on `181f097`):** key on single-DUT (`len(duthosts) == 1`) or scope to UpperSpine + `switch_type != 'voq'` (`:1382-1387`); use cached `duthost.facts['router_type']`; Nit: 202511 backport fields; rebase and re-run after #25244.
- **Before merging:** no other approvals; non-Cisco UpperSpine behaviour needs an Arista/Nexthop owner if kept in scope.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-23208"></a>

### [PR #23208](https://github.com/sonic-net/sonic-mgmt/pull/23208) — Fix VxLAN ECMP test cleanup and loganalyzer
- **Author / affiliation / trust:** rejithomas-arista / Arista / Medium
- **➡ Recommendation:** **Request changes.** Both hunks are harmless no-ops on master but record false explanations: an interface-down state nothing causes, and an ERR log the product stopped emitting.
- **Type / complexity:** Bug fix (test) / Low, 1 file, +4/-0.
- **Summary:** Adds a loganalyzer ignore for syncd `hwif_to_tap_name: failed to find hostif info entry` and `sudo config interface startup` in the `fixture_setUp` teardown of `vxlan/test_vxlan_ecmp.py`, for VPP t1-lag.
- **Reviews:** ZhaohuiS APPROVED twice on head, repeating the PR's VNET-disassociation rationale; no threads. **Matches description:** Partial (diff matches; neither motivation holds). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Yes (t1-lag and t1-lag-vpp lanes, green at head).
- **Posted (blocking, round 1 on `3432b6c`):** drop the teardown startup (nothing shuts these T0 ports; `setup_vnet_intf` never applies `vnet_name`; startup only sets admin state) or show before/after evidence, and if kept fix the comment and sibling teardowns; drop the ignore (sairedis #1642 demoted, #2067 removed the message) or name the image needing it.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-23210"></a>

### [PR #23210](https://github.com/sonic-net/sonic-mgmt/pull/23210) — Wait for route programming after stress link flap test
- **Author / affiliation / trust:** rejithomas-arista / Arista / Medium
- **➡ Recommendation:** **Request changes.** The new waits fall through silently on timeout, so a real post-flap route mismatch is dropped and blamed on the next module.
- **Type / complexity:** Bug fix (test improvement) / Low, 1 file, +32/-0.
- **Summary:** Adds a teardown wait in `test_bgp_stress_link_flap.py`: poll `route_check.py` (20 x 15 s), then `monit status routeCheck` (12 x 30 s), so slow (VPP) route programming doesn't trip the next module's sanity.
- **Reviews:** none; requested reviewers silent. **Matches description:** Yes (silent timeouts unstated). **Conflicts / dups:** none; reimplements `wait_for_route_check_to_pass` (`tests/conftest.py:3214`). **Linked issues:** none.
- **CI runs the test?** Yes (t0, t1-lag, t1-lag-vpp; green at head), though the timeout/monit-wait paths likely never run on KVM.
- **Posted (blocking, round 1 on `8bf29fa`):** make both loops `pytest_assert(wait_until(...))` like the BGP wait at `:431`; at `:451` match monit status the way sanity does (`get_monit_services_status()`, accept `Status ok` / `Not monitored`).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-23746"></a>

### [PR #23746](https://github.com/sonic-net/sonic-mgmt/pull/23746) — [snappi] New DWRR and WRED test cases
- **Author / affiliation / trust:** hubogee (Hubert Gee) / unknown (gmail) / Unproven
- **➡ Recommendation:** **Request changes.** The suites can't pass on a product-generated QoS config, CI doesn't run them, and there is no hardware evidence at head.
- **Type / complexity:** New test suite / High, 3 files, +3515/-0.
- **Summary:** Adds `test_qos_dwrr.py`, `test_qos_dwrr_wred.py` (test-plan TCs 2.1-2.8) and a 2589-line `files/qos_priority_helper.py` for snappi DWRR/ECN-mark checks on 8x100G breakout.
- **Reviews:** kperumalbfn "why 1500B? test 9K" thread open, unanswered; 16 Copilot items open. **Matches description:** Partial ("WRED" is only ECN-counter consistency; linked plan #18460 unmerged, DWRR-only). **Conflicts / dups:** none; supersedes closed #20500/#20501. **Linked issues:** none (#16191 related).
- **CI runs the test?** No; snappi is skipped on VS. No hardware run at head; docstring cites a 2024-12 build.
- **Posted (blocking, round 1 on `98d5982`):** scheduler weights absent from stock config (KeyError); DWRR expected rate uses raw weight as Gbps; ECN checked on queues with no WRED profile; agree with kperumalbfn on MTU; attach passing run; `wait_for_arp` misread; `verify_dut_ports_up` can pass with ports down; cleanup scope/`chmod 777`/traffic stop; reload hits all DUTs; multi-ASIC and multi-DUT bugs; parser crashes on range queue keys.
- **Before merging:** no approvals; author silent since 2026-07-09 (stale path candidate).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24076"></a>

### [PR #24076](https://github.com/sonic-net/sonic-mgmt/pull/24076) — [test/lldp] Ignore transient BRCM FEC counter errors in LLDP flap tests
- **Author / affiliation / trust:** thisptr-sh / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Reinforces three open reviewer threads (multi-ASIC prefix, Broadcom scoping and anchoring of pattern 3) and adds master drift into a wider fixture.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +10/-0.
- **Summary:** Adds three loganalyzer ignores to `tests/lldp/test_lldp_syncd.py` for the Broadcom FEC-counter read error cascade that fails LLDP flap tests (~12%).
- **Reviews:** open inline threads from ZhaohuiS, anders-nexthop and Copilot, no author reply since 2026-04-20; yxieca DISMISSED and asked to resolve human comments. **Matches description:** Partial (fixture now also feeds a non-flap test on master). **Conflicts / dups:** merges cleanly; related to #23304, not a dup. **Linked issues:** none.
- **CI runs the test?** Partial. KVM runs the file but VS never emits `_brcm_sai_*` lines; no HW evidence.
- **Posted (blocking, round 1 on `e4b6944`):** gate pattern 3 on `asic_type == "broadcom"`; use `syncd\d*#syncd`; rebase and move into `ignore_flap_loganalyzer_exceptions`; anchor `: -2$`; paste a real syslog excerpt and a Broadcom flap-test pass.
- **Before merging:** no non-bot approvals (ZhaohuiS and anders-nexthop COMMENTED, yxieca DISMISSED).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24112"></a>

### [PR #24112](https://github.com/sonic-net/sonic-mgmt/pull/24112) — [upgrade_sonic][chassis]: reboot sup seperately
- **Author / affiliation / trust:** liamkearney-msft / Microsoft (chassis team) / High
- **➡ Recommendation:** **Request changes.** Shared `ansible/` playbook with no run evidence, a regression on the documented `-l devicename` path, and the sup reboot re-reboots linecards on Nokia with no LC wait.
- **Type / complexity:** Bug fix (infra/playbook) / Low LOC, Medium risk, 1 file, +34/-1.
- **Summary:** On chassis sonic2sonic upgrades, reboots linecards first, waits for SSH, then reboots the supervisor (found via `card_type: supervisor`).
- **Reviews:** Javier-Tan LGTM dismissed; yxieca downgraded his items to non-blocking, single-sup comment ask still open. **Matches description:** Partial (ONIE path unchanged, no-testbed path broken). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No. KVM never runs `upgrade_sonic.yml`; no deploy evidence.
- **Posted (blocking, round 1 on `d5253ef`):** chassis upgrade log + sanity and a single-DUT run; `loop: ... | default([])` at `:59`; LC SSH wait after the sup block (148-170); description scope line; readiness poll instead of blind 60 s pause; yxieca's single-sup comment.
- **Before merging:** zero approvals; yxieca engaged, never approved.
- **Note:** chassis PR (Rule 11): review only, never merge.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24331"></a>

### [PR #24331](https://github.com/sonic-net/sonic-mgmt/pull/24331) — [vrf] Support topologies with Ethernet links and no PortChannels
- **Author / affiliation / trust:** thisptr-sh / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** wsycqyz's open review (6-VM t0 regression, vacuous coverage, no hardware results) is correct and unaddressed after 38 days; brb reinforces it and adds two items.
- **Type / complexity:** Bug fix / test improvement / Med, 2 files, +70/-18 (shared t0 template).
- **Summary:** Makes `vrf/test_vrf.py` setup work on PortChannel-less t0 (t0-isolated-*): dynamic BGP_NEIGHBOR VRF split, routed-Ethernet INTERFACE binding via "peer = DUT IP + 1", Ethernet branch in FIB dst lookup.
- **Reviews:** wsycqyz CHANGES_REQUESTED (11-03) on current head, open; CodeQL thread addressed. **Matches description:** Partial ("standard t0 unaffected" false for 6-VM t0-16). **Conflicts / dups:** Low / none. **Linked issues:** none; #21700 governs (must not close).
- **CI runs the test?** No; module is in PR skip list and skipped everywhere while #21700 is open. No hardware results.
- **Posted (blocking, round 1 on `2879910`):** +1 wsycqyz; split mismatch also hits mixed `t0-d18u8s4` (`vrf_config_db.j2` L5-23 vs L73-93), use one `local_addr` map; `test_vrf.py` L129-131 warns instead of failing on unbound uplink; per-test HW results on t0-isolated and a PortChannel t0; link #21700 without closing keyword.
- **Before merging:** wsycqyz must approve; 6-VM regression fixed; PR may be stale.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24520"></a>

### [PR #24520](https://github.com/sonic-net/sonic-mgmt/pull/24520) — [Cisco] Fix watermark queue test for all ports
- **Author / affiliation / trust:** dcaugher / Cisco / High
- **➡ Recommendation:** **Request changes.** Retries also absorb lower-bound misses, which background traffic can't cause, so real SAI under-reporting passes silently.
- **Type / complexity:** Bug fix (test flake) / Med, 3 files, +190/-44.
- **Summary:** Reworks `QWatermarkAllPortTest` to clear, fill, read and verify per (port, queue) via a new `sai_thrift_clear_queue_watermarks`, with up to 3 retries; adds an unused `clear_queue_wm` fixture. Claims 2/20 → 20/20 on 8122.
- **Reviews:** CodeQL only (false positives, addressed); requested MSFT reviewers silent. **Matches description:** Partial (root-cause story wrong; dropped concurrent-retention coverage unstated). **Conflicts / dups:** none. **Linked issues:** #14334, #20844 (merged PRs, mention only).
- **CI runs the test?** No; cisco-8000 only. Vendor-own-hardware exception applies; A/B logs not attached.
- **Posted (blocking, round 1 on `d7a4bdf`):** retry only on `qwm > upper` (`sai_qos_tests.py:7348-7409`) and fix the negative `excess` log; drop `clear_queue_wm` (docstring false); check the SAI clear status; correct the description. Nits: fixed 0.1 s sleep, wrong "no I/O" comment.
- **Before merging:** no human reviewer has engaged.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24553"></a>

### [PR #24553](https://github.com/sonic-net/sonic-mgmt/pull/24553) — [Test gap] Verify flow counters increment with traffic in `test_route_flow_counter.py`
- **Author / affiliation / trust:** Javier-Tan / unknown / Expert
- **➡ Recommendation:** **Request changes.** The test has never run in CI and has no hardware-pass log. It also adds a new IndexError on `t1-isolated-*`.
- **Type / complexity:** Test improvement (test gap) / Low-Med, 1 file, +145/-11.
- **Summary:** Adds PTF traffic and packet-counter-increment assertions to both `TestRouteCounter` cases, and sets the flowcnt-route poll interval to 1000 ms.
- **Reviews:** yue-fred-gao APPROVED at head; Junchao-Mellanox's requested review hasn't happened. **Matches description:** Mostly (claims packet and byte, checks only packets; body reverses the assertion). **Conflicts / dups:** none. **Linked issues:** Fixes #24467 (doesn't un-skip VPP; vpp#229 still open).
- **CI runs the test?** No. It's skipped on vs/vpp (`is_route_flow_counter_supported`, `tests_mark_conditions.yaml`), and there's no hardware evidence.
- **Posted (blocking, round 1 on `858c814`):** hardware-pass log; `:59-62` should use `get_upstream_neigh_type(tbinfo)` and handle an empty port list; skip rather than assert at `:98-100`; assert bytes too, or narrow the docstrings. Nits: fix the `:35` parser helper, the hardcoded `1000` at `:285`, and the reversed body.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24622"></a>

### [PR #24622](https://github.com/sonic-net/sonic-mgmt/pull/24622) — qos: use unfiltered port pool for qosParams in updateTestPortIdIp
- **Author / affiliation / trust:** XuChen-MSFT / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The unfiltered-pool switch fixes the t0-118 failure, but the added same-ASIC exclusion rewrites valid hdrm ports on every platform and breaks dnx headroom paths.
- **Type / complexity:** Bug fix (regression from #23962) / Low, 1 file, +24/-6 (shared QoS infra, ~20 call sites).
- **Summary:** `updateTestPortIdIp` snapshots the unfiltered port pool for qosParams replacement and, on the same ASIC, also removes ports `dutConfig["testPorts"]` already uses.
- **Reviews:** ZhaohuiS dismissed; anders-nexthop open inline at `:822` (brb declines it); peterbailey-arista's 2026-05-22 objection unanswered; no approvals. **Matches description:** Partial (exclusion undescribed). **Conflicts / dups:** none. **Linked issues:** "Fixes #24001" is already closed; should be "Regression from #23962".
- **CI runs the test?** No — VS config has no `hdrm_pool_size`, so HeadroomPool tests skip; one TH2 HW pass, no log.
- **Posted (blocking, round 1 on `3c89017`):** drop the exclusion at `qos_sai_base.py:820-823`; if kept, single-speed + dnx HeadroomPoolSize runs; filtered-first with fallback and fix comment; decline `:822` suggestion; optional `qosParams=` at `test_qos_probe.py:510`; Nit on issue link.
- **Before merging:** `Co-authored-by: Copilot` trailer to fix at squash; 202511 cherry-pick won't apply cleanly.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24842"></a>

### [PR #24842](https://github.com/sonic-net/sonic-mgmt/pull/24842) — Fix test_static_route_ecmp flaky failure due to async hardware forwarding after config reload
- **Author / affiliation / trust:** prhoskot / Cisco / Unproven
- **➡ Recommendation:** **Request changes.** The shared-context hunk loosens warm-reboot tests beyond the stated scope, and with no root cause or hardware evidence a 5-minute grace window could hide a real programming delay.
- **Type / complexity:** Bug fix (test flakiness) / Low, 1 file, +29/-0.
- **Summary:** Adds a 300 s `wait_until` retry of `generate_and_verify_traffic` before the flow-counter check in `test_static_route.py`, attributing failures to post-reload forwarding lag.
- **Reviews:** KarthikH1993 APPROVED (empty body); vrajeshe (Cisco) FYI comment. **Matches description:** Partial (`static_route_context` hunk also hits 3 warmboot tests + config_reload_with_traffic). **Conflicts / dups:** none; #27128/#24760 blame same symptom on neighbor readiness. **Linked issues:** none.
- **CI runs the test?** Partial. In t0/t1-lag-vpp gates, but KVM never exercises the lag path; `_ipv6` variant skipped by #4930. HW evidence missing.
- **Posted (blocking, round 1 on `827c563`):** drop or scope the `:324-337` hunk; name platform/lag with a log of the poll absorbing it, explain the ipv6 run, prefer ASIC_DB wait; remove the `except Exception` catch-all; nits: delay 0, one shared helper.
- **Before merging:** vrajeshe commented without approving (precondition 6).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24867"></a>

### [PR #24867](https://github.com/sonic-net/sonic-mgmt/pull/24867) — Check for dhcp-server before loading to config_db.
- **Author / affiliation / trust:** KarthikH1993 / not stated (triage-Arista, triage-Nexthop labels) / Low
- **➡ Recommendation:** **Request changes.** The guard is correct, but there is no evidence the migrated-DUT path ran, the description over-claims, and an identical sibling bug is left behind.
- **Type / complexity:** Bug fix (test fixture template) / Low, 1 file, +5/-1.
- **Summary:** Makes `VLAN|Vlan1000.dhcp_servers` optional in `bgp/templates/vnet_config_db.j2` so `test_bgp_vnet.py` setup survives db_migrator moving it into `DHCPV4_RELAY`.
- **Reviews:** bpar9 APPROVED at head (empty body); author pings to bingwang-ms, lolyu, matthew-soulsby unanswered. **Matches description:** Partial (dhcpv6 and PTF changes claimed, not in diff). **Conflicts / dups:** Low / none. **Linked issues:** `Fixes # 39095` malformed, 404s.
- **CI runs the test?** No; module is t0 but listed only under `t1-lag-vpp`, and VS never sets `has_sonic_dhcpv4_relay`. No hardware evidence.
- **Posted (blocking, round 1 on `85d4aef`):** t0 run with `has_sonic_dhcpv4_relay=True` showing no `dhcp_servers`; same bug at `vrf/vrf_config_db.j2:89`; trim description/commit to the actual change or add dhcpv6 passthrough; fix issue link.
- **Before merging:** confirm whether the pinged maintainers need to approve.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-24996"></a>

### [PR #24996](https://github.com/sonic-net/sonic-mgmt/pull/24996) — [bgp] Wait for Zebra RIB convergence before asserting route counts in test_bgp_speaker
- **Author / affiliation / trust:** lipxu / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The wait sits mid-body, between the `memory_utilization` baseline and teardown sample, so it can't affect the alarm in the commit message; no run shows otherwise.
- **Type / complexity:** Bug fix (test flakiness) / Low, 1 file, +36/-0.
- **Summary:** Adds file-local `wait_for_rib_stable()` polling IPv4 `show ip route summary` totals (120 s cap), called after `is_all_neighbors_learned` in `bgp_speaker_announce_routes_common()`.
- **Reviews:** xixuej threads at :355 and :308 open; StormLiangMS COMMENTED, unaddressed; ZhaohuiS APPROVED before the analysis. **Matches description:** No (body says route-count race, commit says memory alarm). **Conflicts / dups:** none. **Linked issues:** internal ADO only.
- **CI runs the test?** Yes (t0, t1-lag-vpp, green), but KVM can't reproduce the hardware-timing race; no HW evidence.
- **Posted (blocking, round 1 on `17aab25`):** move the wait ahead of the baseline or show a run that clears the alarm; say which failure this fixes; v6 summary dropped (helper is a ~20 s sleep for v6); off-by-one poll count and silent timeout; docstring RIB vs FIB nit.
- **Before merging:** xixuej, StormLiangMS, nhe-NV, echuawu not approved; drop `Co-authored-by: Copilot` trailer in squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25162"></a>

### [PR #25162](https://github.com/sonic-net/sonic-mgmt/pull/25162) — Fix CRM ACL entry counter update
- **Author / affiliation / trust:** ytzur1 / Nvidia / High
- **➡ Recommendation:** **Request changes.** #25824 and #26459 already fix this on master, 202605 and 202611. The new 10 s hard wait would break bulk-prefill runs on slow platforms. Close unless it still reproduces on master.
- **Type / complexity:** Bug fix (CRM counter race) / Low, 1 file, +10/-3.
- **Summary:** After `acl-loader update full`, `apply_acl_config` waits up to 10 s for `crm_stats_acl_entry_used` to reach `entry_num` (or `+1` for bulk). Backport requested to 202605/202611.
- **Reviews:** AntonHryshchuk APPROVED (2026-07-30; doesn't address the overlap). No threads. **Matches description:** Yes, but stale against base. **Conflicts / dups:** High duplication (#25824, #26459); merges cleanly, so it would silently stack on the existing waits. **Linked issues:** none.
- **CI runs the test?** Yes (t0, t1-lag, vpp, multi-asic; KVM green), but KVM table sizes don't hit the bulk timing risk.
- **Posted (blocking, round 1 on `bb1d9ac`):** confirm a master repro or close; if kept, skip the inner wait for the bulk calls (`:1258`, `:1384`) or give it the caller's timeout and tolerance; `expected_used` omits `DEFAULT_RULE` (`len(entries) + 1`).
- **Note:** superseded. No master test evidence, and the 202605/202611 passes have no logs.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25179"></a>

### [PR #25179](https://github.com/sonic-net/sonic-mgmt/pull/25179) — [HA][smartswitch] HA Add Stress/Scale Testing
- **Author / affiliation / trust:** AkeelAli / unknown / Medium
- **➡ Recommendation:** **Request changes.** Wrong HA scope owner on switch-owned DPUs and a one-DPU teardown are real bugs; the "no drops" claim isn't asserted; CI never runs it.
- **Type / complexity:** New test suite / Med, 4 files, +1224/-1.
- **Summary:** Adds an opt-in Ixia-driven HA planned-shutdown stress test, a lab YAML, a test-plan doc, and two `tests/ha/conftest.py` options.
- **Reviews:** dypet and yue-fred-gao APPROVED on head (no bodies); CodeQL SSH-host-key thread addressed. **Matches description:** Partial (only HA-state asserts; traffic checked by hand at pdb pauses). **Conflicts / dups:** none; overlaps functionally with `test_ha_planned_shutdown.py`. **Linked issues:** none; doc depends on open PR #25058.
- **CI runs the test?** No. `stress_test` marker is opt-in and needs Ixia + fanout; no pass log attached.
- **Posted (blocking, round 1 on `3ff5b70`):** pass `ha_owner` to `set_dead_dash_ha_scope`; use `apply_dash_pl_pipeline_config()` and reload every DPU; assert Ixia counters or reword the claim; don't default to the MtFuji lab YAML (SSHes to `1.2.31.91`); attach a pass log. Minors: cleanup gaps, unchecked fanout rc, dead sleeps, hardcoded vdpu keys, file-wide `# flake8: noqa`, YAML overrides, TBD IxNetwork config.
- **Before merging:** squash message rewrite (20 commits, two unsigned merge commits).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25335"></a>

### [PR #25335](https://github.com/sonic-net/sonic-mgmt/pull/25335) — [Testplan]: Add ECN test plans for NUT testbed
- **Author / affiliation / trust:** r12f / not stated / Expert
- **➡ Recommendation:** **Request changes.** Several plan steps cannot work on a default SONiC image; fixing them now keeps implementations like #26266 from inheriting the errors.
- **Type / complexity:** New test plans (docs only) / Med, 4 files, +577/-0.
- **Summary:** Four snappi/NUT ECN plans under `docs/testplan/snappi/`: basic marking, marking accuracy (syncd-rpc egress blocking, kMin/kMax buckets), response time, and interference.
- **Reviews:** only the author's 3 self-review threads, all addressed. **Matches description:** Partial (body says 3 plans, diff has 4). **Conflicts / dups:** Low; partial overlap with open #17108 and existing `docs/testplan/ecn/`, unreferenced. **Linked issues:** none.
- **CI runs the test?** N-A (documentation only).
- **Posted (blocking, round 1 on `4462512`):** Major: trim is `BUFFER_PROFILE.packet_discard_action` + `SWITCH_TRIMMING`, not WRED; PFC/PFCWD unaddressed on lossless queues 3/4; `DSCP_TO_FC_MAP` is not color (needs policer); ECN counters are `show queue wredcounters`, off by default. Minor: cells vs bytes, response-time check can't fail, line-rate capture, multi-ASIC, egress blocking mechanism, relate to existing ECN plans. Nits: dead link, example values.
- **Before merging:** no approvals; docs excluded from pipeline triggers, confirm required checks; don't reuse "3 plans" commit wording in squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25367"></a>

### [PR #25367](https://github.com/sonic-net/sonic-mgmt/pull/25367) — [dns/static_dns]: Restart host rsyslog after teardown config_reload to clear stale imrelp clients
- **Author / affiliation / trust:** sakshamkhurana21 / Microsoft / High
- **➡ Recommendation:** **Request changes.** On master the line is a redundant restart; on 202605 it hides a generic `config reload` product bug in one fixture, and nothing shows it works.
- **Type / complexity:** Bug fix (test-side workaround for a product issue) / Low, 1 file, +3/-0.
- **Summary:** Adds `systemctl restart rsyslog` after the teardown `config_reload` in the module-scoped `static_dns_setup` fixture (`dns/static_dns/conftest.py:74-75`) to clear stale `omrelp` clients (librelp error 10014).
- **Reviews:** Copilot thread at `conftest.py:76` (no try/finally) open; requested reviewers silent. **Matches description:** Partial (root cause false on master since buildimage#29208). **Conflicts / dups:** none; product backport buildimage#31087 open with cherry-pick conflict. **Linked issues:** none.
- **CI runs the test?** Partial; KVM gate runs the line on a master image where the SIGHUP-only path no longer exists, so the fix isn't demonstrated.
- **Posted (blocking, round 1 on `6a15a10`):** correct root cause and cite #29208/#31087; add a removal comment at `:74`; explain what is static_dns-specific; attach a 202605 run with no 10014 signature; try/finally per Copilot; description nit.
- **Before merging:** no human maintainer review yet.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25387"></a>

### [PR #25387](https://github.com/sonic-net/sonic-mgmt/pull/25387) — Fix test_bgp_speaker IPv6 nexthop ping6 failure due to NDP DAD race condition
- **Author / affiliation / trust:** prhoskot / Cisco / Unproven
- **➡ Recommendation:** **Request changes.** A new fixed `time.sleep(3)` stands in for an observable DAD state, and the root-cause comment describes a mechanism the kernel doesn't produce.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +7/-0.
- **Summary:** After `ip -6 addr add` on PTF, sleeps 3 s for DAD, then flushes the DUT VLAN's IPv6 neighbors before the ping6 loop in `common_setup_teardown`.
- **Reviews:** bpar9 approved at head (empty body). **Matches description:** Yes for the code; root cause doubtful (DAD NS with `::` source creates no entry). **Conflicts / dups:** none. **Linked issues:** sonic-net/SONiC#2399 (comment only; track).
- **CI runs the test?** Yes (t0 KVM passed at head), but the flake is intermittent, so green shows no regression only.
- **Posted (blocking, round 1 on `24ea40c`):** replace the sleep at `:142` with `nodad` (preferred) or `wait_until` on no tentative addresses; correct the `:138-141` comment or attach `ip monitor neigh` evidence.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25461"></a>

### [PR #25461](https://github.com/sonic-net/sonic-mgmt/pull/25461) — [testplan] Add gNMI Telemetry Abstraction Layer test plan
- **Author / affiliation / trust:** thisptr-sh / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The gap table, the doc's whole deliverable, is wrong for 6 of 12 portstat fields, misstates clear semantics, and documents code not on master.
- **Type / complexity:** Documentation (gap analysis + migration plan, no test cases) / Low, 1 file, +196/-0.
- **Summary:** Maps `portstat`/queue/PFC CLI fields to COUNTERS_DB keys over gNMI, classifies each DONE/PARTIAL/PLANNED/NOT AVAILABLE, and plans an adapter in `tests/common/telemetry/adapters/`.
- **Reviews:** none. **Matches description:** Partial (presents the adapter as DONE; it lives only in unlinked open PR #25462). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (docs only).
- **Posted (blocking, round 1 on `5c9e32e`):** RX/TX_OVR are in COUNTERS_DB; BPS/UTIL are in `RATES:<oid>` (bytes/s), speed from STATE_DB, mention sonic-gnmi `SHOW/interface/counters`; `sonic-clear counters` is a CLI snapshot, so gNMI returns lifetime totals; link #25462 and land after/with it. Minors: RX_OK = UCAST + NON_UCAST; queuestat UC/MC/ALL and `PFC0..PFC7` names.
- **Before merging:** depends on open PR #25462; no approvals yet.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25464"></a>

### [PR #25464](https://github.com/sonic-net/sonic-mgmt/pull/25464) — [docs/snappi]: Add design for reusable Snappi stress test DUT-side telemetry
- **Author / affiliation / trust:** thisptr-sh / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The doc is a sign-off contract, but its §3.2 CLI sources fail or lack the named fields, and percentiles over cumulative counters defeat its trend goal.
- **Type / complexity:** Design doc / Low, 1 file, +260/-0.
- **Summary:** Proposes `SnappiStressPoller` / `SnappiStressCounters`, a timer-based DUT poller run during Snappi stress traffic feeding the TS and DB reporters, with a DB aggregation contract and a 4-phase rollout to 202611.
- **Reviews:** none. **Matches description:** Partial (pilot pseudocode missing, broken anchors, 30 s vs 60 s cadence). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (doc only).
- **Posted (blocking, round 1 on `05cedeb`):** fix §3.2 sources (`pfcstat -j`, ECN/WRED in `wredcounters`, fan/SSD fields in STATE_DB, PSU/watermark syntax) and §5 fixtures; deltas/rates for counters; Scope/Non-scope mix-up; cadence; anchors and pseudocode; rollout table gaps; `dut.unreachable` and `window` label; DB summary persistence.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25514"></a>

### [PR #25514](https://github.com/sonic-net/sonic-mgmt/pull/25514) — [tacacs]: Fix ssh_run_command hang on large Paramiko SSH output
- **Author / affiliation / trust:** Verma-Anukul / Cisco / Medium
- **➡ Recommendation:** **Request changes.** The hang fix is right, but completion can drop trailing output; yxieca's open review found this and brb confirms it from source.
- **Type / complexity:** Bug fix (test harness) / Low-Med, 1 file, +44/-14.
- **Summary:** `tacacs/utils.py` `ssh_run_command` drains stdout/stderr non-blockingly with a 120 s deadline instead of blocking on `recv_exit_status()`; returns `StringIO`; `ssh_connect_remote_retry` raises instead of returning None.
- **Reviews:** yxieca CHANGES_REQUESTED (10-27) on head, open, no author reply. **Matches description:** Yes. **Conflicts / dups:** Low / none. **Linked issues:** #25512 (body link malformed; commit has proper `Fixes`).
- **CI runs the test?** Yes for the code path (tacacs tests green on KVM); large-output repro not exercised; author reports 13/13 on hardware.
- **Posted (blocking, round 1 on `fe01a13`):** wait for `channel.eof_received`/closed (`utils.py:120-126`), else data is lost and `readlines()[0]` raises; raise on timeout instead of partial success; add exit-status-before-output regression; Minor: `wait_until` swallows exceptions; Nit: `Fixes #25512`.
- **Before merging:** yxieca must clear; check #25512 closes, close by hand if not.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25696"></a>

### [PR #25696](https://github.com/sonic-net/sonic-mgmt/pull/25696) — pc/test_lag_2.py: Fix LACP rate timing race condition
- **Author / affiliation / trust:** bingwang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The description describes a polling fix that isn't in the diff. The fixed 35 s sleep doesn't match the failure signature, and the global ansible timeout bump is out of scope.
- **Type / complexity:** Bug fix (test timing) + global ansible config / Low, 2 files, +9/-1.
- **Summary:** Adds an unconditional `time.sleep(35)` on the fast path in `__verify_lag_lacp_timing` (`test_lag_2.py:116-121`) and raises `command_timeout` 60→120 in `ansible/ansible.cfg`.
- **Reviews:** none; saiarcot895 was requested 5.5 months ago with no response. **Matches description:** No (stale body from before a force-push; the hardware PASS can't be tied to the head). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial. KVM t0/t1-lag is green, but it doesn't exercise the converged multi-VRF lt2 hardware case.
- **Posted (blocking, round 1 on `74bc304`):** make the body match the code and name the revision that passed; poll `partner_lacpdu_info.state & 0x2` with `wait_until` (a single ≤30 s delay can't fail the median-of-3 check); split out the global `command_timeout` bump or scope it per host. Minor: move any wait out of the per-member loop and off non-EOS neighbours.
- **Before merging:** zero approvals. No hardware evidence for the head. Strip the `Co-authored-by: Copilot` trailer at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25718"></a>

### [PR #25718](https://github.com/sonic-net/sonic-mgmt/pull/25718) — Handle unsupported PFCWD stop GCU operations
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The new guard regresses `test_stop_pfcwd` on Broadcom hwskus (ours included) because the test's ASIC matcher disagrees with GCU's, and the new failure branch has no hardware run.
- **Type / complexity:** Bug fix (test) / Low, 1 file, +16/-8.
- **Summary:** Copies `test_start_pfcwd`'s `is_valid_platform_and_version` guard into `test_stop_pfcwd` (expect success if supported, failure otherwise) and guards tmpfile cleanup in both tests.
- **Reviews:** yxieca COMMENTED; its tmpfile item is fixed, nits declined with reasoning; backport bot's tested-branch ask open. **Matches description:** Yes ("remove independent of add" is wrong). **Conflicts / dups:** none. **Linked issues:** none (internal ADO only).
- **CI runs the test?** Partial — KVM resolves to td2, so only the supported path runs; PR reports "Test result: N/A".
- **Posted (blocking, round 1 on `fc4217b`):** make `gu_utils.py:431` `_get_asic_name` use GCU's Broadcom substring match (NH-4010/4220, Arista-7060X6-64PE otherwise fail); passing 202511 T2 `test_stop_pfcwd[single|all]` run; assert the validator rejection text, not just rc != 0; Nit on description.
- **Before merging:** `Co-authored-by: Copilot` trailers to fix at squash; 202511/202605 `gu_utils` not inspected for the same bug.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-25720"></a>

### [PR #25720](https://github.com/sonic-net/sonic-mgmt/pull/25720) — Fix test_service_warm_restart test hang on real hardware
- **Author / affiliation / trust:** rminnikanti / Marvell / High
- **➡ Recommendation:** **Request changes.** The hang fix is right, but the `Thread.ident` snapshot races `reboot_dut`, so warm/fast-reboot can skip `examine_flow()` and pass with zero downtime; no hardware evidence.
- **Type / complexity:** Bug fix (shared PTF harness) / Med, 1 file, +47/-15.
- **Summary:** In `advanced-reboot.py`, adds thread-started events and skips join/data-plane examination when the IO threads never started, ending the service-warm-restart hang (#10362).
- **Reviews:** congh-nvidia APPROVED at head. **Matches description:** Partial ("warm/fast unchanged" only if threads start first). **Conflicts / dups:** same lines as #27118 (fails after timeout instead of skipping); draft #28701 would make premise stale. **Linked issues:** #10362 (Fixes, safe to close).
- **CI runs the test?** No. KVM takes the health-check path; changed code runs only on hardware.
- **Posted (blocking, round 1 on `56baab6`):** key skip on reboot type, not ident; fail on start timeout; restore or drop service-warm-restart data-plane measurement (asked vaibhavhd); reconcile with #27118; HW logs for service-warm-restart plus one warm/fast reboot.
- **Before merging:** maintainer must pick between this and #27118; `ansible/` file with no HW evidence.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26099"></a>

### [PR #26099](https://github.com/sonic-net/sonic-mgmt/pull/26099) — [acl/tc]: Add SET_TC (TC_ACTION) ACL rule action tests
- **Author / affiliation / trust:** AnantKishorSharma / HPE (Juniper) / High
- **➡ Recommendation:** **Request changes.** The dataplane test will fail on dualtor t0, and its only hardware validation ran against an implementation that never merged.
- **Type / complexity:** New test suite / Med, 3 files, +410/-0.
- **Summary:** New `tests/acl/tc/` with a custom TC_L3 table type: rule programmed with SET_TC (v4/v6), invalid TC values rejected, and matched traffic lands in UC3; capability-gated on STATE_DB.
- **Reviews:** none. **Matches description:** Partial (links unmerged swss#4726/buildimage#28193; shipped product is swss#5163/buildimage#31227). **Conflicts / dups:** partial overlap with #29495 (bingwang-ms). **Linked issues:** none.
- **CI runs the test?** Partial — impacted-area t0 KVM ran the file; dataplane case always skips on vs. July TH5 run predates the merged product.
- **Posted (blocking, round 1 on `56cbe14`):** handle dualtor (mux toggle + dualtor-aa sum) or skip; re-run on hardware with a #5163 image and relink; wait for `== "Inactive"`; assert `ctrl_fwd > 0`; replace fixed sleeps; exact match in `_acl_entry_tc_present`; scope loganalyzer ignore; Nits on table-type leak and #29495.
- **Before merging:** a sonic-mgmt maintainer approval is still needed.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26320"></a>

### [PR #26320](https://github.com/sonic-net/sonic-mgmt/pull/26320) — Fix golden config reload on MX topology
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Likely superseded: #26372 (master) / #26850 (202605) already read FEATURE state live after reload; the cited failures predate it.
- **Type / complexity:** Bug fix (test-side) / Low, 1 file, +5/-1.
- **Summary:** On MX, passes `safe_reload_ignored_dockers=["dhcp_server"]` in `test_rendered_golden_config_override` so a disabled dhcp_server isn't waited on as critical.
- **Reviews:** none (author's own AI-review comment only). **Matches description:** Partial (root cause misattributed; templates are `{}`). **Conflicts / dups:** superseded by #26372/#26850. **Linked issues:** none (ADO 38854974).
- **CI runs the test?** Partial. Test runs on t0/t1-lag, but no MX topology in CI, so the new branch never executes; no MX evidence.
- **Posted (blocking, round 1 on `a1121e0`):** confirm repro on an image with #26850 or close as superseded; if it reproduces, a passing MX run; fix the comment at `:132`.
- **Note:** expect close-as-superseded unless the author shows a post-fix repro.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26374"></a>

### [PR #26374](https://github.com/sonic-net/sonic-mgmt/pull/26374) — [SmartSwitch] Prevent false memory utilization failures on SmartSwitch techsupport tests
- **Author / affiliation / trust:** rameshraghupathy / Cisco / Low
- **➡ Recommendation:** **Request changes.** As written the entry breaks every test on the target HWSKU (`KeyError: 'cmd'` in the autouse fixture), so the posted PASSED run can't be from this head.
- **Type / complexity:** Bug fix (test-infra threshold) / Low, 1 file, +14/-0.
- **Summary:** Adds HWSKU group `Cisco-8102-SmartSwitch` (`Cisco-8102-28FH-DPU-O`) with a `free` override raising the memory-increase threshold from 20% to 30% in `memory_utilization_dependence.json`.
- **Reviews:** prabhataravind and anamehra APPROVED on head; prabhataravind's 202605 test-info ask (twice) unanswered. **Matches description:** Partial (applies to every test on the SKU, not just techsupport). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No; VS hwskus never hit this branch, which is why CI is green. Vendor exception fails (red flags).
- **Posted (blocking, round 1 on `9ab0e84`):** add `"cmd": "free -m"` and `"memory_check": "parse_free_output"` (`:387-399`); re-run from fixed head on 202511 and 202605; `used` excludes buff/cache, so back the page-cache rationale; retitle; confirm sibling 8102 SmartSwitch SKUs.
- **Before merging:** both approvals are on the broken head; bot reports 0 of 1 files with qualified approval.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26382"></a>

### [PR #26382](https://github.com/sonic-net/sonic-mgmt/pull/26382) — [doc] HLD: GoBGP-based PTF route-injection speaker
- **Author / affiliation / trust:** deepak-singhal0408 / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The HLD will serve as the reference for a speaker that already ships as the T2-class default, but its selector, default, knobs and change set don't match master.
- **Type / complexity:** Feature (test-infra HLD, docs only) / Med, 12 files (doc + 11 PNGs), +773.
- **Summary:** Design for replacing the PTF ExaBGP speaker with GoBGP behind an HTTP-compatible shim. The selector (#27878) and the default flip (#28122) have already merged.
- **Reviews:** forrestchu's L636 version-pin thread is effectively open (answered, but the doc is unchanged); a second review was DISMISSED. No approvals; 4 requested reviewers pending. **Matches description:** Partial (status table current, text stale). **Conflicts / dups:** none (design overlap with #28876). **Linked issues:** part of #26381 (must stay open).
- **CI runs the test?** N-A (docs only).
- **Posted (blocking, round 1 on `653f3a7`):** `ptf_bgp_speaker` defaults to gobgp; ExaBGP-hardwired consumers (`recover.py:169-208`, direct `ptfhost.exabgp` callers) need scoping; the "No-regression — DONE" gate never exercises GoBGP. Minors: "pinned" vs `releases/latest`, nonexistent `gobgp_shim_pool_size`, 5000-route batching, form-encoded body, overstated validation, missing outliers. Nits: `jq`, PR body.
- **Before merging:** no approvals. Strip the Copilot trailers at squash.
- **Note:** on master, `recover.py` `re_announce_routes()` is still ExaBGP-only while gobgp is the T2-class default, so sanity recovery likely fails there today. This may deserve its own issue. Not chassis by diff.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26478"></a>

### [PR #26478](https://github.com/sonic-net/sonic-mgmt/pull/26478) — [dhcp_server][test] Verify grouped process alerts after CACL rebuild
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The test passes but cannot catch the caclmgrd regression it is named for, and it adds a fixed 70 s sleep where the syslog line is pollable.
- **Type / complexity:** New test suite / Low–Med, 2 files, +174/-0.
- **Summary:** SIGKILLs the dhcp-server-ipv4 group and expects "not running" alerts in host syslog before and after `systemctl restart caclmgrd`; adds an opt-out marker to the autouse dhcp config cleanup fixture.
- **Reviews:** 8 old Copilot/GHAS threads, all moot; StormLiangMS +1/LGTM on a superseded head, dismissed. **Matches description:** Partial (post-rebuild claim unverified). **Conflicts / dups:** #26525 (same author) rewrites the same fixture. **Linked issues:** buildimage#27584 (closed, track-only).
- **CI runs the test?** No — mx only, no mx PR job; one HW pass on `SONiC.20260510.16`, likely a 202605 image.
- **Posted (blocking, round 1 on `2e1157a`):** make the post-rebuild phase able to fail (assert/create catch-all DROP, force a fresh RELP session); replace `time.sleep(70)` with `wait_until`; landing order vs #26525; state tested branch; drop redundant enabled-check; Nits on #29661→#30809 and registering the marker.
- **Before merging:** no approval on current head; StormLiangMS would need to re-approve.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26525"></a>

### [PR #26525](https://github.com/sonic-net/sonic-mgmt/pull/26525) — [dhcp_relay]: Model external and internal relay readiness
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Lost cleanup-before-restore ordering lets `config save` persist the test's DHCP_SERVER_IPV4* rows; MX evidence covers one test that never hits the new idle mode.
- **Type / complexity:** Bug fix (test infra) + partial revert of #27228 / Med, 3 files, +108/-94.
- **Summary:** Replaces #27228's `orchestrator` mode with explicit `isc`/`isc-internal`/`isc-internal-idle`/`sonic` readiness contracts in shared `dhcp_relay_utils.py`, derives teardown target from live state, and restores dhcp_server feature state. Absorbs #26658.
- **Reviews:** 6 Copilot threads, all answered; StormLiangMS's two blockers withdrawn/fixed, no formal review. **Matches description:** Partial (stale head/commit count, wrong backport paragraph). **Conflicts / dups:** draft #26526 stacked on it. **Linked issues:** `Fixes #27036` (already closed).
- **CI runs the test?** Partial. KVM covers `isc`/`sonic`/`v6`; MX-only paths aren't CI-run; HW evidence is `single_ip_tc1` only.
- **Posted (blocking, round 1 on `ff3be9b`):** clean tables before the save and save after disabling; full `tests/dhcp_server/` MX run; readiness wait after module-teardown restart; guard `isc-internal-idle` post-restart window; fix description.
- **Before merging:** no human approval; requested reviewers silent; 202605 evidence is from internal-202605.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26702"></a>

### [PR #26702](https://github.com/sonic-net/sonic-mgmt/pull/26702) — Fixing `SSLV3_ALERT_CERTIFICATE_EXPIRED` error happening during restapi tests
- **Author / affiliation / trust:** mramezani95 / Microsoft / High
- **➡ Recommendation:** **Request changes.** The root cause is right, but the new on-disk CA database causes a setup failure that perpetuates itself (reproduced locally). Hardware evidence covers one test on 202605 only.
- **Type / complexity:** Bug fix (test fixture) / Low-Med, 1 file, +63/-25.
- **Summary:** Backdates notBefore by 30 days on the restapi CA, server and client certs to absorb DUT clock skew. To do that it switches from `x509 -req` to `openssl ca` with a generated config, index and serial.
- **Reviews:** Copilot only. Its `%y` thread is addressed; its stale-index item is open. No human reviews. **Matches description:** Partial (undisclosed log-line change at `:185`; narrow evidence). **Conflicts / dups:** reinvents `tests/common/cert_utils.py::TlsCertificateGenerator`; #27407 is complementary. **Linked issues:** none (internal ADO only).
- **CI runs the test?** No. All three restapi modules are skipped in PR CI. The only evidence is one test on a 202605 image.
- **Posted (blocking, round 1 on `d363c1b`):** reset the CA state at `conftest.py:50` (rm the index and serial first, `unique_subject = no`, or a temp dir); add a master run of all of `restapi/`. Minor: use `TlsCertificateGenerator(backdate_days=...)` instead. Nit: disclose the `:185` log change.
- **Before merging:** no human approvals. The 202605 backport is requested (release managers own it).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26752"></a>

### [PR #26752](https://github.com/sonic-net/sonic-mgmt/pull/26752) — docs: add BGP EVPN multihoming Octans test plan for dTor
- **Author / affiliation / trust:** shiviprakash / Microsoft (commits `@microsoft.com`; brief said unknown) / Low
- **➡ Recommendation:** **Request changes.** Cast-out/startup and reload expectations don't match product source, so tests written to it would fail; the HLD author and tahmed-dev have open, unanswered asks.
- **Type / complexity:** New test plan (docs only) / Med, 1 doc +163 plus 4 PNGs.
- **Summary:** Test plan for L3 EVPN multihoming on a 2-node dual-ToR with T2 simulators: DS/US/SS-01..17 cases for link, LACP, BGP, reboot, reload, core isolation, mobility.
- **Reviews:** 76 inline; tahmed-dev 11-25 review mostly open; pbrisset (HLD author) 12-10 asks on head unanswered; prabhataravind 10-27 question open. **Matches description:** Partial (body describes old T1 flattened-ToR design, no HLD link). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (docs-filtered, neutral).
- **Posted (blocking, round 1 on `010a684`):** settle "via T2" vs leaf-to-leaf EVPN peering with pbrisset; no route-based cast-out in FRR/SONiC; ES/L2VPN EVPN config not rendered from CONFIG_DB; reinforce tahmed-dev and pbrisset asks; plus hold-time default, neigh/MAC hold timers, `L3EvpnMH` subtype, `type=dynamic`, port-isolation config, pre-commit and description fixes.
- **Before merging:** no approvals; cross-company, needs a non-Microsoft approver; HLD SONiC#2678 still open.
- **Note:** brb's 2026-12-10 "re-triggered CI and it's still failing" comment is likely wrong (docs-only, Azure neutral); consider a retraction like #26530/#27992/#28405.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26785"></a>

### [PR #26785](https://github.com/sonic-net/sonic-mgmt/pull/26785) — Ignore benign omrelp connection error in syslog tests
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Byte-identical re-land of an ignore reverted for hiding a real outage; master and 202605 already carry a narrower global ignore, so the only remaining effect is widening to all librelp codes.
- **Type / complexity:** Bug fix (loganalyzer ignore) / Trivial, 2 files, +2/-0.
- **Summary:** Adds `omrelp: could not connect ... librelp error \d+` to the ignore lists of `syslog/test_syslog.py` and `generic_config_updater/test_syslog.py`.
- **Reviews:** Copilot no findings; yxieca's "only from redfish docker?" (10-03) unanswered. **Matches description:** Diff yes, stated cause wrong (remote servers use omfwd). **Conflicts / dups:** High dup: re-land of #24574 (reverted by #24856), superseded by #28568 (+#28654 on 202605). **Linked issues:** none public; #28567 is the symptom issue.
- **CI runs the test?** Yes (KVM green), but the timing-dependent message is not shown to occur; no rerun on the Nokia-7215/202605 failure.
- **Posted (blocking, round 1 on `5e4a406`):** link #24856 and explain why its concern no longer applies; likely close as superseded, else quote the non-10014 code and narrow the regex; answer yxieca; fix omfwd/omrelp rationale; reference #28567. Backport to 202605 would be a no-op.
- **Note:** probable outcome is closure as superseded.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26789"></a>

### [PR #26789](https://github.com/sonic-net/sonic-mgmt/pull/26789) — Skip reboot blocking-mode test on SmartSwitch
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Skip-to-green: blocking mode runs the same path on SmartSwitch after DPU handling, so the test's mock is what falls short.
- **Type / complexity:** Bug fix (test harness, platform skip) / Low, 1 file, +8/-5.
- **Summary:** Renames the reboot-enabled helper and makes it return True on `is_smartswitch`, so both blocking-mode fixtures skip on SmartSwitch NPUs (SN4280 timed out at 90 s rebooting DPUs).
- **Reviews:** Copilot overview only. **Matches description:** Yes, but the skip also covers #27262's `test_reboot_blocks_until_configured_timeout` unmentioned. **Conflicts / dups:** none. **Linked issues:** none (private ADO).
- **CI runs the test?** Partial — KVM runs only the non-SmartSwitch path; post-fix hardware rerun "pending".
- **Posted (blocking, round 1 on `1cebfe5`):** stub `handle_smart_switch` and the midplane-DHCP line in `/usr/local/bin/reboot` like the watchdogutil sed (`:31-33`) instead of skipping; SmartSwitch HW log incl. #27262's case; or justify inapplicability in the body; optional `is_dpu`.
- **Before merging:** drop `Co-authored-by: Copilot` trailer at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26829"></a>

### [PR #26829](https://github.com/sonic-net/sonic-mgmt/pull/26829) — spytest/tgen: Add VIAVI TestCenter Lab Server mode and multi-chassis support
- **Author / affiliation / trust:** xhe-viavi / VIAVI Solutions / Unproven
- **➡ Recommendation:** **Request changes.** `tg_stc_map.py` is a rewrite presented as an extraction; it regresses existing STC callers (`handle=` start/stop, stop-all, `--skip-tgen`) and changes defaults with no hardware evidence.
- **Type / complexity:** Feature + STC call-path rewrite / High, 7 files, +2436/-158.
- **Summary:** Adds STC Lab Server mode, multi-chassis port addressing, 5.x version map, guarded env vars and a new 2147-line `tg_stc_map.py`.
- **Reviews:** none in ~4 months. **Matches description:** No (rewrite, undescribed getters/`clean_all` sync, Ixia not literally unaffected). **Conflicts / dups:** none; #26758 depends on it. **Linked issues:** none.
- **CI runs the test?** No. No PR gate runs spytest; no hardware logs.
- **Posted (blocking, round 1 on `1f3b652`):** restore `handle`->`stream_handle` (`:1634`); per-stream stop; run `trgen_pre_proc` guards; keep or gate changed defaults; logs for local/Lab Server/multi-chassis; 9 Minors (`clean_all` sync, unused getters, `5.60` float, out-of-tree workarounds, `ixiangpf` rebind, chassis ordering, `TCLLIBPATH`); nits; complete the truncated commit message.
- **Note:** bot-applied `chassis` label means TG chassis, not SONiC chassis; clearing it (`--not-chassis`) is Brad's call.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26856"></a>

### [PR #26856](https://github.com/sonic-net/sonic-mgmt/pull/26856) — [bgp] Restart PTF ExaBGP after DUT reboot in bgp suppress-fib test
- **Author / affiliation / trust:** bdfriedman / Cisco / Unproven
- **➡ Recommendation:** **Request changes.** Copies only half of `re_announce_routes()`, leaving the testbed with no topology routes; the root cause is undemonstrated and likely misdiagnosed.
- **Type / complexity:** Bug fix (test-side) / Low, 1 file, +29/-1 (touches shared PTF state).
- **Summary:** Restarts PTF `exabgpv4:*`/`exabgpv6:*` after the DUT reboot in `test_bgp_route_with_suppress`, then re-waits on DUT BGP sessions, to fix an intermittent "route is not in queued state" failure the author could not reproduce.
- **Reviews:** none. **Matches description:** Partial ("mirrors re_announce_routes()" is wrong). **Conflicts / dups:** Low / none; possibly the #26175 race. **Linked issues:** #26857 (Fixes, auto-closes).
- **CI runs the test?** No; module skipped on master while #26175 is open and the test skipped on VS (#14449). No hardware run.
- **Posted (blocking, round 1 on `c9d9ed7`):** Blocker: reuse `re_announce_routes()` (`test_bgp_suppress_fib.py:966-978`); ExaBGP peers with VMs not the DUT, show evidence or revisit root cause; post-restart wait checks wrong sessions, HTTP announce can race; hardware run of full module; Nit on docstring claim.
- **Note:** even if merged, it runs nowhere on master until #26175 closes.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26871"></a>

### [PR #26871](https://github.com/sonic-net/sonic-mgmt/pull/26871) — [bgp] Restore CONFIG_DB on failed setup in test_bgp_router_id
- **Author / affiliation / trust:** sakshamkhurana21 / Microsoft / High
- **➡ Recommendation:** **Request changes.** The try/finally leak fix is right, but best-effort teardown hides real BGP restart failures and the wedged path leaves bgpd on the test router-id while CONFIG_DB looks clean.
- **Type / complexity:** Bug fix (fixture robustness) / Low-Med, 1 file, +80/-28.
- **Summary:** Wraps setup+yield of the two router-id fixtures in try/finally to restore CONFIG_DB on setup failure, adds a module-scoped "wedged" breaker so later cases skip, and makes teardown BGP restarts best-effort. Motivated by 54 timed-out elastictest plans.
- **Reviews:** none. **Matches description:** Yes, but the Loopback0/sanity-reload rationale is wrong. **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial; KVM runs the happy path, the new failure-path code never triggers. Author's fault-injection repro covers only setup failure on single-ASIC VS.
- **Posted (blocking, round 1 on `6b23f04`):** raise on the normal post-`yield` teardown path (`setup_done` flag, `:239`, `:271`); restart bgp or config reload on the wedged path; correct the Loopback0 comments; asks whether an issue tracks the slow BGP restarts.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26889"></a>

### [PR #26889](https://github.com/sonic-net/sonic-mgmt/pull/26889) — [snappi] Match traffic generator link training to each DUT port
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Request changes.** atul's and abhishekk's open ask (rebase + `pytest_require` stub) leaves the only regression guard broken after merge. The head has no hardware evidence on shared snappi infra.
- **Type / complexity:** Bug fix + unit test / Med, 2 files, +252/-14.
- **Summary:** `snappi_dut_base_config` reads each peer port's CONFIG_DB `link_training` (per host and namespace; unset keeps the legacy default) and builds one Layer-1 config per LT value. Adds 10 unit-test cases.
- **Reviews:** atul-nexthop COMMENTED and abhishekk-nexthop commented (rebase + `pytest_require` stub, `pfc_queue_group_size` placement, teardown) — open. CodeQL thread addressed. **Matches description:** Partial (`snappi_multi_base_config` still hard-codes off). **Conflicts / dups:** semantic collision with #24905. **Linked issues:** none.
- **CI runs the test?** No. The code is tgen-hardware only and no CI job runs `tests/common/unit_tests`. The NH-5010 run predates the per-port rewrite.
- **Posted (blocking, round 1 on `9323bf2`):** rebase and stub `pytest_require`; a hardware pass at the rebased head with explicit and unset LT; fix `snappi_multi_base_config:1162` or narrow the body; call `pfc_queue_group_size` once before the L1 loop. Non-blocking: orchagent drops LT on incapable ports; coordinate with #24905; 12 vs 10 tests.
- **Before merging:** atul-nexthop, abhishekk-nexthop and saravanan-nexthop have engaged without approving. Drop the Copilot trailer at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-26961"></a>

### [PR #26961](https://github.com/sonic-net/sonic-mgmt/pull/26961) — [drop_packets] Poll ACL drop counter instead of single fixed-interval read
- **Author / affiliation / trust:** YatishSVC / Microsoft / High
- **➡ Recommendation:** **Request changes.** The code is correct and behaviour-preserving; only two small author-side asks block it: rlhui's unanswered 202511 question and the unlinked tracking issue.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +24/-12.
- **Summary:** `base_verification`'s ACL branch in `drop_packets/test_drop_counters.py` replaces `sleep(10)` + one read with `wait_until(60, 10, 10, ...)`, since 10 s equals the ACL flex-counter poll interval.
- **Reviews:** Javier-Tan, vinay-nexthop, arista-nwolfe, bpar9 APPROVED on head; rlhui's 10-05 question unanswered. **Matches description:** Yes. **Conflicts / dups:** Low / none. **Linked issues:** #27599 says "addressed in #26961" but isn't linked.
- **CI runs the test?** No (VS skips the counter check); hardware evidence provided (q3d min-topo, failing case passes).
- **Posted (blocking, round 1 on `6734167`):** answer rlhui on 202511; add `Fixes #27599`. Optional nits: comment wording (`:239-244`), over-count now waits 60 s before failing.
- **Before merging:** qualified-approval bot 0/1 files; needs a mapped `/tests/drop_packets/` approver or admin.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27010"></a>

### [PR #27010](https://github.com/sonic-net/sonic-mgmt/pull/27010) — Use exact match in get_program_info to prevent false positives
- **Author / affiliation / trust:** nsoma26 / Cisco (commit email; brief said unknown) / Medium
- **➡ Recommendation:** **Request changes.** Exact match breaks `ensure_process_is_running` for bare group-member names (dhcp-server `dhcpservd`/`kea-dhcp4`, `dhcp4relay`); a one-line `group:` tolerance fixes it.
- **Type / complexity:** Bug fix / Low, 2 files, +9/-2 (shared helper, ~25 call sites).
- **Summary:** `get_program_info` in `common/helpers/dut_utils.py` matches the supervisorctl first field exactly instead of substring `find()`; `test_route_consistency.py` gains a FATAL branch.
- **Reviews:** goandrei-arista APPROVED on 59fe8c0 (stale), merge-conflict ask addressed. **Matches description:** Partial (group semantics change and FATAL cause unstated). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** Partial; KVM green but no topology enables dhcp_server or the dhcpv4 relay, so the regressing path isn't exercised.
- **Posted (blocking, round 1 on `0e238ba`):** accept `fields[0].split(':', 1)[-1] == program_name` at `dut_utils.py:334` or prefix the group at `test_critical_process_monitoring.py:713`; FATAL message wording; a `test_critical_process_monitoring` run with dhcp enabled; FYI on two local substring copies.
- **Before merging:** approval needs re-ack on head; bot reports 0/2 files qualified.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27084"></a>

### [PR #27084](https://github.com/sonic-net/sonic-mgmt/pull/27084) — Fix YANG validation empty patch input
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Two cheap pre-merge Minors: use a username-neutral temp path, and fix the identical `/dev/stdin` call in `multi_asic.py`.
- **Type / complexity:** Bug fix (test infra) / Low, 1 file, +9/-4 (autouse module fixture, wide blast radius).
- **Summary:** `run_yang_validation` writes `[]` to `/home/admin/yang_validation_empty_patch.json` and runs `config apply-patch <file>` instead of piping into `/dev/stdin`, after empty-input failures on the 202605 Cisco-8101 dualtor nightly. Backport to 202605 requested.
- **Reviews:** goandrei-arista APPROVED at head; author's own Copilot review flagged the fixed path (unaddressed). **Matches description:** Yes ("Tested branch" boxes overclaim). **Conflicts / dups:** none. **Linked issues:** internal ADO only.
- **CI runs the test?** Yes for the happy path (autouse, 13 KVM jobs green); the intermittent empty-stdin case isn't reproducible in CI.
- **Posted (blocking, round 1 on `2e909b7`):** replace `/home/admin/...` with `mktemp` or `generate_tmpfile()` in one shell call; apply the same fix to `multi_asic.py:994` `yang_validate()`; nit: untick 202605 or attach the dualtor nightly run.
- **Before merging:** no qualified approver for `/tests/common/helpers/`; strip `Co-authored-by: Copilot` at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27115"></a>

### [PR #27115](https://github.com/sonic-net/sonic-mgmt/pull/27115) — [dhcp_relay]: Wait for IPv6 relay readiness with uplinks down
- **Author / affiliation / trust:** Xichen96 / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** StormLiangMS's CHANGES_REQUESTED on this head (discarded per-interface restore results) is open, and CI can't run the test; brb reinforces his ask rather than adding new ones.
- **Type / complexity:** Test case improvement / Low, 1 file, +12/-20.
- **Summary:** In `test_dhcp_relay_start_with_uplinks_down`, replaces manual restart plus `sleep(40)` with `restart_dhcp_service(['v6'])` and restores uplinks in a try/finally followed by `wait_all_bgp_up`.
- **Reviews:** StormLiangMS CHANGES_REQUESTED (narrowed 09-06 to the restore-result ask); author asked for preferred logic 09-07, no reply since. **Matches description:** Yes. **Conflicts / dups:** none; #26531 related. **Linked issues:** none.
- **CI runs the test?** No; module skipped on vs (#26645). Cited hardware passes were reused from an earlier selection, not this head.
- **Posted (blocking, round 1 on `22c0e1a`):** restore every uplink independently, record results, fail after `wait_all_bgp_up` only if no earlier error is in flight (`:661-664`); exact-head hardware pass; heads-up that 202605 needs a hand port.
- **Before merging:** StormLiangMS's blocking review must clear; strip Copilot co-author and session trailers.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27121"></a>

### [PR #27121](https://github.com/sonic-net/sonic-mgmt/pull/27121) — [memory_utilization]: Skip absent containers/daemons quietly instead of warning
- **Author / affiliation / trust:** vvolam / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** prabhataravind's open question is unanswered, and the `or` condition silences a container that disappears mid-test on any platform.
- **Type / complexity:** Bug fix (test-framework log noise) / Low, 2 files, +24/-2 (shared autouse plugin).
- **Summary:** In the memory_utilization teardown check, items missing from the parsed output are skipped at DEBUG instead of the zero-value WARNING (DPUs don't run snmp/lldp/radv/teamd); adds a README note.
- **Reviews:** prabhataravind inline at `:168` open (by-design vs exited daemon); Copilot `:173` open (same point); BuildBot wants a 202605 result. **Matches description:** Partial ("real anomalies remain visible" overclaims). **Conflicts / dups:** none. **Linked issues:** none (internal ADO).
- **CI runs the test?** Partial — KVM runs the plugin, not the DPU absent path; log-level only, pass/fail unchanged.
- **Posted (blocking, round 1 on `c30ef21`):** at `memory_utilization.py:171` skip quietly only when missing from both snapshots, warn naming the side otherwise; reply on prabhataravind's thread; Nits: README wording (FRR/free always report), Copilot trailer, 202605 result.
- **Before merging:** awaiting prabhataravind; no approvals; strip `Co-authored-by: Copilot` at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27145"></a>

### [PR #27145](https://github.com/sonic-net/sonic-mgmt/pull/27145) — [smartswitch]: Revalidate cached DPU NAT state
- **Author / affiliation / trust:** StormLiangMS / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The new unit test breaks on current master, and the fix must be reconciled with the competing, already-approved #28629.
- **Type / complexity:** Bug fix (test infra) / Low, 2 files, +194/-3.
- **Summary:** `is_enabled_nat_for_dpu` now probes `iptables -t nat` on a cached-true result and clears a stale cross-session cache; adds 5 unit tests. Fixes #27130.
- **Reviews:** vvolam APPROVED at head; his redundant-import nit (`unit_test_dut_utils.py:9`) open. **Matches description:** Yes. **Conflicts / dups:** High with #28629 (approved, deletes `is_enabled_nat_for_dpu`, opposite design, also covers mid-session reboots). **Linked issues:** `Fixes #27130` (open, auto-closes).
- **CI runs the test?** No (KVM, unit tests not run in CI); HW evidence supplied on 202605 image, predating buildimage#28596.
- **Posted (blocking, round 1 on `5735fde`):** unit-test stubs miss `line_watch.PortInUseException` and `CONSOLE_SSH_RARITAN_CONFIG`, so all 5 tests error silently; reconcile with #28629 (vvolam to pick). Non-blocking: rule check accepts any DPU DNAT rule; +1 vvolam's nit.
- **Before merging:** maintainers choose between this and #28629; drop `Co-authored-by: Copilot` at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27187"></a>

### [PR #27187](https://github.com/sonic-net/sonic-mgmt/pull/27187) — Fix TACACS authorization denial message check
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The "alternate wording" is the plugin's all-servers-unreachable result, so accepting it hides a failover or timing failure instead of fixing it.
- **Type / complexity:** Bug fix (test-only) / Low, 1 file, +6/-2.
- **Summary:** Widens two `cat /etc/passwd` checks in `tacacs/test_authorization.py` to accept `not authorized by TACACS+` alongside `authorize failed by TACACS+`, after a Cisco-8102 nightly failure. Requests a 202511 backport.
- **Reviews:** none (bots and the author's self-posted AI review only). **Matches description:** Partial (neither string is "newer"; second hunk unmentioned). **Conflicts / dups:** none. **Linked issues:** none (internal ADO).
- **CI runs the test?** Yes (in PR lists, green), but CI only exercises the "authorize failed" path.
- **Posted (blocking, round 1 on `5530f7e`):** keep only `authorize failed` at `:147-149` (`case -2` in `bash_tacplus.c` means no server reached); root-cause the miss (1 s `config tacacs timeout` at `:244`, or retry with `wait_until`); revert the unreachable `:310-312` hunk.
- **Before merging:** no human reviewer engaged; squash message has literal `\n\n` and a Copilot trailer.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27203"></a>

### [PR #27203](https://github.com/sonic-net/sonic-mgmt/pull/27203) — [snappi]: HLD for test to measure impact of PFCWD timers and route programming
- **Author / affiliation / trust:** amitpawar12 / Nokia / High
- **➡ Recommendation:** **Request changes.** The design's central PFCWD question has no failing assertion, and it waves off an observed detection miss. Both need settling before code is written against it.
- **Type / complexity:** New test suite (HLD, docs only) / Med, 1 file, +645/-0.
- **Summary:** Stage 1 of #27199: a snappi HLD that sweeps PFCWD poll, detect and restore timers while 30k BGP routes are programmed, across three storm/flap/convergence scenarios.
- **Reviews:** none; Nokia reviewers pinged 4 months ago without response. **Matches description:** Yes. **Conflicts / dups:** none. **Linked issues:** `Fixes #27199` would close the tracker at stage 1 of 2.
- **CI runs the test?** N-A (docs only). The stage-2 code will need a hardware pass.
- **Posted (blocking, round 1 on `4717b31`):** assert detect/restore and loss per row; per-row miss data, a control run and `PFCWD_POLL_STATS` for the "unreliable detection" note (L289-291); gate on `is_pfcwd_hw_recovery_enabled()`, because hardware-mode `pfcwd interval` exits 1. Minors: `Part of #27199`, poll ASIC_DB instead of a fixed 90 s, a restore finalizer, 5 s polling too coarse, nonexistent references, multi-ASIC, stripped dashes. Nits: `swss`, sign-off name.
- **Note:** the HLD records missed PFCWD detection under route load with no root cause. Misses on the 100/200 ms rows would point at a Broadcom/swss PFCWD bug, which may deserve its own issue.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27207"></a>

### [PR #27207](https://github.com/sonic-net/sonic-mgmt/pull/27207) — [snappi][rocev2] TC4: Add RoCEv2 storage congestion data-plane test (PFC vs DCQCN)
- **Author / affiliation / trust:** vikumarks / Keysight Technologies / Medium
- **➡ Recommendation:** **Request changes.** Every case NameErrors on master until #29644 lands, and the current head (which adds Q2) has never run on hardware.
- **Type / complexity:** New test / Med, 1 file, +423/-0.
- **Summary:** RoCEv2 TC4: N:1 storage-profile incast in pfc vs dcqcn mode across scenarios and endpoints, with hard ep1 checks on loss/NAK, ACK/CNP, ECN-CE, per-rank PFC, bandwidth and latency.
- **Reviews:** our round-1 CHANGES_REQUESTED (a33f295); author replied point-by-point; vmittal-msft items (MTU, ECN correlation, T2, ect_0) open. **Matches description:** Partial (body stale). **Conflicts / dups:** none; hard ordering on #29644. **Linked issues:** none.
- **CI runs the test?** No — snappi HW-only; F405 noqa hides undefined names. 8-pass log is from a33f295.
- **Posted (blocking, round 2 on `557639c`):** declare and merge after #29644; pass log for final head + #29644 (all 4 ep1 cases); fix latency docs (`:30-31`, `:275-276`); skip dcqcn on VOQ when caps underivable; assert `in_map` in PFC check (`:261-267`); update body; Nit on ECN note. Round-1 F4/F6/F8 resolved, F5 decline accepted.
- **Before merging:** #29644 (open, unreviewed) must merge first; vmittal-msft has not approved.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27214"></a>

### [PR #27214](https://github.com/sonic-net/sonic-mgmt/pull/27214) — [docs] Add EVPN VXLAN single-homing test plan
- **Author / affiliation / trust:** rraguraj / Cisco / High
- **➡ Recommendation:** **Request changes.** The pre-check would turn an EVPN/VTEP regression into an all-skipped green run, and the SAG cases target config upstream SONiC doesn't provide.
- **Type / complexity:** New test plan (docs) / Low as code (Med as design), 1 file, +644/-0.
- **Summary:** Adds `docs/testplan/vxlan/VxLAN-Single-Homing-Testplan.md`: 18 spytest TCs in 4 classes over `2l`/`2s2l`/`4s4l`. Automation is the author's open #29645.
- **Reviews:** none. **Matches description:** Partial (lists 3 textFSM templates; TC-13 needs a 4th). **Conflicts / dups:** none; #28581 overlaps in area, different framework. **Linked issues:** none.
- **CI runs the test?** N-A (docs). HW evidence becomes a requirement on #29645.
- **Posted (blocking, round 1 on `ee113fc`):** L191 pre-check must fail, not skip; SAG cases must match upstream (global `gateway_mac` + per-VLAN enable; MAC del/add refused while enabled); TC-13 can pass vacuously. Also: FRR config-mode prerequisite for TC-17/18, trigger-handling asserts, per-case restore, bounded waits, missing template; nits.
- **Before merging:** coordinate with #29645.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27254"></a>

### [PR #27254](https://github.com/sonic-net/sonic-mgmt/pull/27254) — [route] Disable loganalyzer for basic static route tests
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The message is benign, but a blanket loganalyzer disable on the two baseline static-route tests (all topologies) is too broad; the repo pattern is a targeted `ignore_regex`.
- **Type / complexity:** Bug fix (log-noise suppression) / Low, 1 file, +2/-0.
- **Summary:** Adds `@pytest.mark.disable_loganalyzer` to `test_static_route` and `test_static_route_ipv6` after a 202605 dualtor-aa nightly flagged `meta_sai_validate_route_entry ... doesn't exist`.
- **Reviews:** none; BuildBot's tested-branch/result ask open; author's own AI review already suggested a targeted ignore. **Matches description:** Yes on effect; "consistent with variants" rationale doesn't carry (those reload/reboot). **Conflicts / dups:** none. **Linked issues:** none (internal PBI).
- **CI runs the test?** Partial; both tests run in KVM t0, but the failure is dualtor-hardware only. Verification was `py_compile`.
- **Posted (blocking, round 1 on `af171d2`):** replace markers (`:541,569`) with an autouse fixture adding the regex per `duthost`, modelled on `fdb/test_fdb_mac_learning.py:21-31` (plus `Failed to remove route prefix` if needed); attach the nightly loganalyzer excerpt and a dualtor run.
- **Before merging:** no approvals; 202605 backport label set (applies cleanly).

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27312"></a>

### [PR #27312](https://github.com/sonic-net/sonic-mgmt/pull/27312) — Fix GCU test_dhcp_relay transient orchagent errors in loganalyzer
- **Author / affiliation / trust:** Bharath-cisco / Cisco / Medium
- **➡ Recommendation:** **Request changes.** The wait polls an intfmgrd-owned key that clears before orchagent drops the VLAN ref count, so the race is narrowed by latency, not closed; the timeout path leaks Vlan4001.
- **Type / complexity:** Bug fix (test flake) / Low, 1 file, +15/-3.
- **Summary:** In the `setup_and_teardown_no_servers_vlan` teardown of `dhcp_relay/test_dhcpv6_relay.py`, waits up to 30 s for `STATE_DB INTERFACE_TABLE|Vlan4001` to vanish before `config vlan del 4001`, to stop the `removeVlan: Failed to remove ref count` ERR.
- **Reviews:** none; two `@bpar9` pings from vrajeshe. **Matches description:** Partial (title names the GCU test, a different file). **Conflicts / dups:** none (#24894 related). **Linked issues:** `Fixes #27311` (open, auto-closes).
- **CI runs the test?** No. File skipped on `vs` (#26645). HW evidence: 3 runs on Cisco-8102-C64 (202605), but the probe returned 0 on its first poll every time.
- **Posted (blocking, round 1 on `57cc351`):** poll `COUNTERS_RIF_NAME_MAP` or ASIC_DB instead, or add a `removeVlan` loganalyzer ignore (`removeLag` precedent); always delete the VLAN and restart relay in `finally`; retitle.
- **Before merging:** no reviews at all.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27373"></a>

### [PR #27373](https://github.com/sonic-net/sonic-mgmt/pull/27373) — [secure_boot]: Test unsigned kernel module rejection
- **Author / affiliation / trust:** elybarneams / Microsoft (commit email; brief said unknown) / Medium
- **➡ Recommendation:** **Request changes.** Duplicates and conflicts with the author's open #27301, which has a better version of the same test; CI can only skip it and there's no real Secure Boot pass for this head.
- **Type / complexity:** New test case plus undescribed shared helpers / Med, 11 files, +452/-5.
- **Summary:** Adds `platform_tests/secure_boot/test_secure_boot.py` (strip a module's signature, `insmod`, expect rejection), gated by a new `require_secure_boot` helper, and lists it in the `t0` PR lane. Also adds ~200 lines of unused GRUB/console/image-selection helpers.
- **Reviews:** none; six requested reviewers silent. **Matches description:** Partial (helpers unmentioned; no platform gate; #27301 is more than "the test plan"). **Conflicts / dups:** High, add/add with #27301. **Linked issues:** #27301 (PR, track only).
- **CI runs the test?** No; stock KVM t0 boots a `no_sign` image, so it always skips. Cited pass used a feature-branch image, no log.
- **Posted (blocking, round 1 on `9298644`):** pick a canonical PR vs #27301; drop/move the `t0` entry; log of this head PASSED on an SB DUT; split out unused helpers (`read_timeout=` bug); filter on `modinfo -F signer`; gate on `secure_boot_image`/`sig_enforce`; drop taint string and dmesg fallback; consider `topology("any")`.
- **Before merging:** `chassis` label (Rule 11) means review only; content isn't chassis, only a human can clear it. Strip Copilot trailers.
- **Note:** supersede/close decision between this and #27301 is the author's to make.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27443"></a>

### [PR #27443](https://github.com/sonic-net/sonic-mgmt/pull/27443) — BGP Unnumbered (peer-group) Test Plan
- **Author / affiliation / trust:** sravan0211-ux / unknown / Unproven (first-time contributor)
- **➡ Recommendation:** **Request changes.** The configuration method makes TC5 and TC13-15 unpassable and tests a peer-group the product doesn't use; expected results need concrete bounds.
- **Type / complexity:** New test plan (doc) / Low, 1 file, +376/-0.
- **Summary:** 15-case plan for BGP unnumbered with an interface neighbor in a peer-group (restart, MD5, VRF, LAG, ECMP, BFD, reboots) on T0/T1/T2.
- **Reviews:** anarasimhan-upscale's 3 threads addressed; approved on `b9e0e38`. **Matches description:** Yes ("no dedicated coverage" overstated). **Conflicts / dups:** overlaps `tests/bgp/test_bgp_link_local.py`. **Linked issues:** none.
- **CI runs the test?** N-A — doc only; HW evidence applies to the implementation PRs.
- **Posted (blocking, round 1 on `b9e0e38`):** configure via CONFIG_DB `BGP_NEIGHBOR|<intf>` and assert `PEER_UNNUMBERED` (vtysh config is wiped on restart/reboot); give pass/fail numbers; scope warm/fast reboot topologies; reference `test_bgp_link_local.py`; EOS-side peer setup and cleanup; PTF traffic through the DUT in TC3; Nits.
- **Before merging:** anarasimhan-upscale approved; worth checking they agree with the reworked config path.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27571"></a>

### [PR #27571](https://github.com/sonic-net/sonic-mgmt/pull/27571) — [snmp] Validate error/discard counters on member ports for PortChannel RIF
- **Author / affiliation / trust:** YatishSVC / Microsoft per brief (labels triage-Cisco/triage-Nexthop) / High
- **➡ Recommendation:** **Request changes.** snmpagent source shows LAG ifIndexes are walked and counted, so the missing field is a product/platform defect to root-cause, and the change drops the LAG aggregation check everywhere.
- **Type / complexity:** Bug fix (test-side workaround) / Low, 1 file, +18/-2.
- **Summary:** For PortChannel RIFs, `test_snmp_interfaces.py` sums the four error/discard counters over member ports and returns early, to avoid `KeyError: 'ifInDiscards'` on a T2 max-topology box.
- **Reviews:** lakshmi-nexthop and bpar9 APPROVED without reasoning. **Matches description:** Partial (root cause and "only physical RIF" claim contradicted). **Conflicts / dups:** none; #27437 complementary. **Linked issues:** none.
- **CI runs the test?** Partial. New branch runs on t0/t1-lag KVM; the failing T2 platform is not covered; text before/after only.
- **Posted (blocking, round 1 on `3d15b17`):** root-cause the missing LAG counter (`rfc1213.py:264-267`, `:413-418`) and fix or raise against snmpagent; keep the LAG assertion, at most a scoped logged fallback; fix the false comment; add `Signed-off-by`.
- **Before merging:** qualified-approval bot 0/1; 202511 backport has no tested-branch evidence.
- **Note:** likely snmpagent/platform bug being masked by an oracle change; worth an snmpagent issue if the author confirms.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27664"></a>

### [PR #27664](https://github.com/sonic-net/sonic-mgmt/pull/27664) — Fix snappi ICMP test fixture import
- **Author / affiliation / trust:** xwjiang-ms / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** The fix is correct, but it duplicates the author's own #29321 byte for byte, and CI never runs snappi so a run link is needed.
- **Type / complexity:** Bug fix (fixture registration) / Low, 1 file, +1/-1.
- **Summary:** Imports `is_pfc_enabled` in `snappi_tests/test_orchagent_icmp_hw_offload.py:120` so `snappi_testbed_config` resolves; nightly fails with "fixture 'is_pfc_enabled' not found".
- **Reviews:** none. **Matches description:** Yes. **Conflicts / dups:** Low (#29386 adjacent); confirmed duplicate of #29321. **Linked issues:** none (private ADO only).
- **CI runs the test?** No; snappi is hardware-only; only pre-commit evidence.
- **Posted (blocking, round 1 on `5b27ae8`):** keep one of #27664/#29321 and close the other; one run link showing the three tests past setup; file isn't on 202605 (202611 has it); follow-up: `test_snappi.py:85-86` has the same latent bug.
- **Before merging:** resolve the duplicate; strip `Co-authored-by: Copilot`, keep sign-off.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-27731"></a>

### [PR #27731](https://github.com/sonic-net/sonic-mgmt/pull/27731) — [conditional_mark]: Skip saitests folder for BMC as they are unit tests
- **Author / affiliation / trust:** ediwibowo-msft / Microsoft / High
- **➡ Recommendation:** **Request changes.** The change has no behavioural effect: `saitests` and `saitests/` match the same nodeids, and nothing under `saitests/` is collected from `tests/`. The claimed BMC fix is undemonstrated.
- **Type / complexity:** Bug fix (claimed; in effect a cosmetic tidy-up) / Low, 1 file, +2/-2.
- **Summary:** Renames the `tests_mark_conditions.yaml` key `saitests` to `saitests/` and rewords the skip reason. The condition stays `"True"`.
- **Reviews:** sdszhang's inline thread at `:5003` ("attach a test result?") is open with no author reply. The bot's backport-info notice is unaddressed. **Matches description:** No (nothing BMC-scoped; behaviour unchanged). **Conflicts / dups:** none. **Linked issues:** none (placeholder).
- **CI runs the test?** N-A (no test code). The evidence that applies is proof of effect.
- **Posted (blocking, round 1 on `6abc57c`):** +1 to sdszhang — a BMC run showing saitests collected before and skipped after, or retitle as a tidy-up (collection errors would need `--ignore`); make the `:5005` reason topology-neutral, since the condition is `"True"`; fill in the 202608 backport info or untick it.
- **Before merging:** no approvals; conditional-mark owners haven't participated. Drop the Copilot trailer at squash.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-28165"></a>

### [PR #28165](https://github.com/sonic-net/sonic-mgmt/pull/28165) — Skip snappi fast reboot tests on SPC4 and later platforms
- **Author / affiliation / trust:** echuawu / Nvidia / Expert
- **➡ Recommendation:** **Request changes.** The deny-list condition skips shipping SPC1-3 SKUs the PR says still run, and a same-vendor maintainer's release-scope ask is unaddressed; reinforces rather than duplicates it.
- **Type / complexity:** Bug fix (test-applicability skip) / Low, 1 file, +6/-0.
- **Summary:** Adds a conditional-mark skip for `snappi_tests/reboot/test_fast_reboot.py` on Mellanox "SPC4 and above"; body is near-empty template.
- **Reviews:** congh-nvidia inline ask (scope to 202605) open, author deferred; nhe-NV APPROVED at head, pinged BYGX-wcr (no reply). **Matches description:** Partial (over-skips). **Conflicts / dups:** none. **Linked issues:** none; parent skip gated on open #27415, not referenced.
- **CI runs the test?** No. Snappi not in PR CI and the parent #27415 skip already covers the file everywhere.
- **Posted (blocking, round 1 on `dbed68c`):** `read_asic_name()` returns `"unknown"` for unlisted SKUs (e.g. `ACS-SN2201`, `Mellanox-SN3800-C64`), so use a positive platform match; +1 congh-nvidia's 202605 scoping or settle it and link a tracking issue; show the new reason firing on SPC4/5 and SPC1-3 still running.
- **Before merging:** congh-nvidia not approved; qualified-approval 0/1 files.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-28215"></a>

### [PR #28215](https://github.com/sonic-net/sonic-mgmt/pull/28215) — Adding tests for transceiver link behavior
- **Author / affiliation / trust:** Sutter-Pinewave / Pinewave / Low
- **➡ Recommendation:** **Request changes.** TC2 and TC3 can't run on master (missing required `port_peers`), and the only hardware evidence predates the BER rework and was not on master.
- **Type / complexity:** New test suite + shared helpers / Med, 7 files, +741/-5.
- **Summary:** Adds `tests/transceiver/system/link_behavior/` (TC1 bulk shutdown, TC2 bulk startup + SPRaV, TC3 Pre-FEC BER guard around a peer flap), BER helpers in `verification.py`, `peer_resolution.py` and plan edits.
- **Reviews:** az-pz CHANGES_REQUESTED 2026-11-25, all items open, no author reply or push since 10-26. **Matches description:** Partial. **Conflicts / dups:** none textual; duplicates `topology.resolve_remote_peer()`. **Linked issues:** none.
- **CI runs the test?** No. `topology("ptp")`, not in the PR gate.
- **Posted (blocking, round 1 on `33bb83f`):** reinforces az-pz: pass `port_peers` (`:187`, `:351`); rerun on master; use `resolve_remote_peer`; restore ports in TC1. Adds: fail not skip without baseline; `1e-8` BER ceiling too low for PAM4; BER guard only in TC3, gearbox note; description; nits.
- **Note:** az-pz's CHANGES_REQUESTED still stands and blocks merge.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-28405"></a>

### [PR #28405](https://github.com/sonic-net/sonic-mgmt/pull/28405) — [snappi][rocev2] TC6: Add RoCEv2 QP/rank fairness under DCQCN data-plane test
- **Author / affiliation / trust:** vikumarks / Keysight / Medium
- **➡ Recommendation:** **Request changes.** The dead finalizer and the n_ranks=1 gap need code fixes; hardware evidence for the reworked head is prose only; vmittal's coverage asks are open.
- **Type / complexity:** New test / Med, 1 file, +282/-0.
- **Summary:** Adds TC6 of the snappi RoCEv2 plan: N:1 incast with DCQCN (single_q3 / dual_q3q4 × ect_0 / ect_1), checking lossless delivery, low PFC, ECN-CE/CNP, ACK/CNP DUT correlation, cross-queue and within-queue fairness.
- **Reviews:** yxieca P2 and vmittal-msft items 1-5 addressed; vmittal's 4 GB-per-rank-pair and T2 placement asks open (author proposes deferring). **Matches description:** Partial (body/docstrings describe superseded head). **Conflicts / dups:** Low / none. **Linked issues:** none.
- **CI runs the test?** No; Snappi/Ixia hardware only. Results table predates the reworked oracle.
- **Posted (blocking, round 1 on `0e2724c`):** `:91` `wait_convergence` kwarg makes every cleanup raise TypeError (swallowed); assert `n_ranks >= 2` per queue or require more ports; per-case check summary at `0e2724c` with port count; stale docstrings/body; Nit: lab-DUT-specific DSCP/weight comments.
- **Before merging:** no approvals from yxieca or vmittal-msft.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-28426"></a>

### [PR #28426](https://github.com/sonic-net/sonic-mgmt/pull/28426) — [TestbedProcessing] Generate sonic_lab_pdu_links.csv and lab.yml from testbed-new.yaml
- **Author / affiliation / trust:** eyakubch / Cisco (commit email; brief said unknown) / Medium
- **➡ Recommendation:** **Request changes.** The unconditional PDU-CSV write wipes every lab's hand-kept PDU links on the next default run, and Rule 10 deploy-path evidence is missing.
- **Type / complexity:** Feature enhancement (testbed tooling) / Med, 2 files, +197/-3.
- **Summary:** `ansible/TestbedProcessing.py` gains optional `pdu_links` (written to `files/sonic_lab_pdu_links.csv`) and `lab_config` (line-edited into `group_vars/lab/lab.yml`, `safe_load`-checked) sections; README updated.
- **Reviews:** bpar9 CHANGES_REQUESTED on `af2c387`; both threads addressed in code, no re-review; author's ping unanswered. **Matches description:** Partial ("only extra output" understates the CSV truncation; "missing or empty" crashes on empty). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** No; nothing invokes the script. Only a generator-output diff offered.
- **Posted (blocking, round 1 on `8e0b9a7`):** skip `makeSonicLabPduLinks` when `pdu_links` is absent (`:1330`); conn_graph_facts/deploy-mg plus sanity run; handle empty keys/outlets; allow two devices per outlet. Suggestions: pytest for `makeLabYml`, `Protocol` gap note, sample examples.
- **Before merging:** bpar9 must re-review or dismiss; no approvals; don't pass `--topology-validated` without deploy evidence.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29094"></a>

### [PR #29094](https://github.com/sonic-net/sonic-mgmt/pull/29094) — [evpn-mh]: Add bridge-port protection test plan
- **Author / affiliation / trust:** prabhataravind / Microsoft / Expert
- **➡ Recommendation:** **Request changes.** Failure/recovery checks assert `admin_mode` changes the HLD says never happen, TC11's restart scope contradicts the plan, and the testbed and ingress path aren't defined well enough to run.
- **Type / complexity:** New test plan (docs only) / Low-Med, 1 file, +360/-0, 13 cases.
- **Summary:** `docs/testplan/evpn-mh/bridgeport-protection-testplan.md`: EVPN-MH bridge-port protection Phase 1 on a dual-dT0 testbed (policy CLI, overrides, link/LACP failure, WTR, restart, removal, hashing, scale).
- **Reviews:** tahmed-dev (11-11) 2 asks open, unanswered; 2 Copilot threads at head (L52, L77) open; no approvals. **Matches description:** Yes (prerequisites understated). **Conflicts / dups:** none. **Linked issues:** none.
- **CI runs the test?** N-A (docs only).
- **Posted (blocking, round 1 on `a070388`):** assert `protection_state`, not `admin_mode`; TC11 restart hits syncd/teamd/bgp (+1 tahmed-dev); drive BPP from CLI row, not vtysh; testbed not buildable from #26752; pin ingress to dT0 under test; add one-dT0-only case; Minors: list real prerequisites and merged HLD link, open item gates wrong TC, no `vni` field, CLI doesn't fill defaults, decisive pass criteria, TC13 PortChannel/ESI.
- **Before merging:** blocked on tahmed-dev; dependent product PRs still open.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29500"></a>

### [PR #29500](https://github.com/sonic-net/sonic-mgmt/pull/29500) — [platform_tests]: Restrict BMC API tests to BMC topology
- **Author / affiliation / trust:** ediwibowo-msft / Microsoft (sonic-net) / High
- **➡ Recommendation:** **Request changes.** Restricting to `bmc` makes the module run nowhere: switch hosts are deselected, and BMC testbeds already skip it twice. Reinforces Copilot's and rawal01's open asks.
- **Type / complexity:** Test-selection change presented as Bug fix / Low, 1 file, +1/-1.
- **Summary:** Changes `pytest.mark.topology('any')` to `topology('bmc')` at `platform_tests/api/test_bmc.py:27`. Validation was an AST check only.
- **Reviews:** Copilot inline (line 27) and rawal01 ("conflicts with your old PR #27259") open, unanswered. **Matches description:** Partial (motivation wrong; "runs nowhere" undisclosed). **Conflicts / dups:** semantically reverses the author's merged #26443 and #27259. **Linked issues:** none.
- **CI runs the test?** No; `platform_tests/api` is skipped on vs. No hardware evidence.
- **Posted (blocking, round 1 on `7f986a7`):** keep `topology('any')`; the tests check the switch host's view of its BMC (`chassis.get_bmc()`, `config bmc ...`), and `skip_if_no_bmc` plus the conditional mark already exclude BMC testbeds; explain the intent, and if it's running on the BMC itself, rework and remove both exclusions with a hardware run.
- **Note:** synthesis sees reverting and closing the PR as the likely outcome; strip the Copilot co-author trailer if it ever merges.

[↑ back to the results](#deep-review-results-2026-12-11)

<a id="pr-29810"></a>

### [PR #29810](https://github.com/sonic-net/sonic-mgmt/pull/29810) — [Dualtor] Mark icmp_offload snappi test for tgen topo only
- **Author / affiliation / trust:** harjotsinghpawra / Cisco / High
- **➡ Recommendation:** **Request changes.** The marker fix is right in principle, but it puts the test on every vendor's tgen nightly with no ICMP-offload capability gate and no evidence from a real tgen run.
- **Type / complexity:** Test fix (selection only) / Low, 1 file, +1/-1.
- **Summary:** Changes `topology('t0')` to `topology('tgen')` in `snappi_tests/test_orchagent_icmp_hw_offload.py:145`, since the test needs a traffic generator.
- **Reviews:** none. **Matches description:** Mostly ("no test logic changed" misses that the dual-ToR mocks become no-ops). **Conflicts / dups:** none. **Linked issues:** none (placeholder unfilled).
- **CI runs the test?** No; `tgen` isn't a PR topology. Only SKIPPED output from a non-tgen run is attached.
- **Posted (blocking, round 1 on `a5261d2`):** skip when STATE_DB `ICMP_OFFLOAD_CAPABLE` isn't `true` (otherwise sessions never come Up and other vendors' runs go red); paste a real tgen pytest summary (3 cases PASSED); drop or explain the no-op dual-ToR mocks, imports and docstring (`:146-147`, `:99-115`, `:11`).

[↑ back to the results](#deep-review-results-2026-12-11)
