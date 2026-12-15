# Deep review: what to check (Rule 4, part 2)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

## Verify, don't punt

- **Verify, don't punt — do the investigative work.** During review, **actually
  check** anything determinable from the code/repo rather than leaving it as a
  "verify X" note: does a referenced helper/symbol exist *and is it imported*; is a
  cited source PR actually merged; does a dependency exist on the target branch;
  does a claimed code path exist. Resolve it in the brief (e.g. "✓ `get_bbr_default_state`
  is defined in `bgp_bbr_helpers.py` and imported at line 21 — fine"). Only defer
  things genuinely undeterminable by us (real-hardware behavior, author intent).
  An open "verify …" note that we *could* have checked is a review gap.
## Legitimacy against the product source

- **Legitimacy against the product source (sonic-buildimage + submodules).**
  sonic-mgmt tests a product that lives somewhere else, so a test can only be as
  right as its picture of that product. For everything the PR **asserts or
  depends on** about the switch, confirm it in the product source, at the
  revision the test actually runs against:
  - **Which source.** Upstream `sonic-net/sonic-buildimage` and its submodules
    are the authority for `sonic-net/sonic-mgmt`. Our private forks and the
    `nexthop-ai/*` mirrors are **not** the authority.
  - **Get the tree with `ng git clone`, all submodules, at the PR's base
    branch.** It pulls through the local Nexthop git proxy in parallel. This is
    the fastest route, faster than initializing submodules one at a time in an
    existing checkout or fetching from GitHub:
    ```bash
    ng git clone sonic-net/sonic-buildimage "$ROOT/bi" --ref <base-branch> --submodules
    ```
    `<base-branch>` is the sonic-mgmt PR's base (`master`, `202411`, `202505`,
    …). `--ref` + `--submodules` checks out every submodule at the commit that
    branch **pins**. That pin, not the submodule's own `master`, is what ships,
    so it is the revision to check facts against. For a backport, clone (or
    `--ref`) the target branch as well. `$ROOT` is the review's session-scoped
    root ([deep-review.md](deep-review.md) § Brief once, then fan out). Clone
    once per review. Agents **read it in place**: it is read-only for reviews,
    and `git worktree add` would not populate the submodules. Delete it with the
    rest of `$ROOT` when the review ends. Don't trust an older local
    checkout such as `~/git/sonic-buildimage*`: a stale tree gives confidently
    wrong answers.
  - **One fact, no clone:** for a single lookup in a **submodule**,
    `gh api repos/sonic-net/sonic-buildimage/contents/src/<component>?ref=<branch> --jq .sha`
    gives the pin (the response has `type=submodule`); then read the file at that
    SHA from `sonic-net/<component>`. **In-tree** components (`src/sonic-yang-models`,
    `src/sonic-frr` around its `frr/` submodule, `src/sonic-py-common`, …) have no pin: read
    them from sonic-buildimage itself at `?ref=<branch>`. For those paths the call
    returns a directory listing (an array), not a SHA.
  - **Where things live:** CLI commands and their output → `src/sonic-utilities`
    (`show/`, `config/`, `scripts/`); CONFIG_DB tables and fields →
    `src/sonic-yang-models` (`yang-models/sonic-<feature>.yang`,
    `doc/Configuration.md`); orchagent/APPL_DB/STATE_DB behavior →
    `src/sonic-swss`; platform APIs → `src/sonic-platform-common` and
    `src/sonic-platform-daemons`; container contents → `dockers/` and `rules/`;
    platforms and hwskus → `device/<vendor>/<hwsku>/`; routing → `src/sonic-frr`
    (a pinned upstream checkout plus `patch/series`, so check the patches too).
  - **What to check:**
    1. **Every product fact the test relies on exists:** the CLI command and the
       exact output columns or strings it parses, the CONFIG_DB/STATE_DB table,
       key shape and field names, the syslog string it greps for, the default
       value it expects, and the hwsku/platform names in any allow-list.
    2. **A test that changes its expectation** (new output, new default, new
       key) because the product changed: find the product PR that made the
       change. It must be **merged** and **present at buildimage's pin** for
       the PR's branch. A merged submodule PR whose buildimage bump hasn't
       landed yet means the test fails on every image built today. That is an
       ordering `gate`: the product change merges and bumps first, then the test.
    3. **Backports:** check the product fact at the *target* branch's pin, not
       master's. A test backported ahead of its product backport fails on that
       branch. (This complements the verified-backport check below, which
       covers test-side dependencies.)
    4. **"Fixes the test" PRs:** decide whether the test was wrong or the
       product is broken. If the product regressed, adjusting the test to the
       new behavior hides a product bug (this is the skip-to-green red flag
       under another name). Ask for the product fix instead.
  - **Branch pairing: never raise "breaks on older/release images".**
    *(User decision, 2026-12-12.)* A sonic-mgmt branch tests only the
    sonic-buildimage branch of the same name: sonic-mgmt `master` runs only
    against buildimage `master` images, sonic-mgmt `202605` only against
    buildimage `202605`, and so on. So a master PR that depends on a product
    feature present at buildimage master's pin is **correct**. "This fails on
    202605/202511 images that lack X" is **not a valid finding** for a master
    PR. Never raise it, not even as a Minor or Nit, and not because the PR
    might be backported later: a backport is a separate PR, reviewed against
    its own branch's pin (item 3 above), and backport decisions belong to the
    release managers. The only valid version question for a master PR is
    item 2: is the product change merged and present at **master's** pin?
  - **The converse: request changes on a master PR that only adds tolerance
    for older images.** *(User decision, 2026-12-15, #29051.)* If the change is
    a no-op at buildimage master's pin and exists only so master sonic-mgmt
    runs on an older image (a capability probe, a version gate, a skip "if the
    DUT's YANG lacks X"), recommend **Request changes**: say plainly it isn't a
    good idea, because the DUT should run the matching image. Don't close the
    PR. A working fix and owner approvals don't change the verdict.
  - Record what you checked in the brief's "verified" line: the file, the
    buildimage branch and the pin SHA. A stated negative ("no such column in
    `show interfaces status` at 202505 pin `abc123`") is a finding with evidence
    and is not open to argument.
## General sonic-mgmt review rules

- **General sonic-mgmt review rules** (adapted from the `review-sonic-pr` skill's
  sonic-mgmt profile; in this repo **the tests are the product**):
  - **Would the test fail if the bug came back?** This is the primary lens. For a
    test added for a fix, check it actually reaches the fixed code path and
    asserts its effect. The ways it silently doesn't: it drives a helper instead
    of the real CLI/daemon path; the setup already satisfies the fix, so the
    assertion holds without it; it asserts at the wrong layer (config loads, but
    the bug was in the orchagent); or the fixture/topology lacks the shape the
    bug needs. A test that would pass against the unfixed image is a finding at
    the severity of the bug it fails to cover, not a "test gap" nit.
  - **It asserts the thing, not something next to it.** For example, a CLI
    exiting 0 or a table being non-empty, when the behavior under test is what
    the output or table *contains*. A new case with no assertion that can fail
    is a smoke test presented as a regression test.
  - **A test for a specific fix names the fix** (issue or PR link in a comment or
    docstring), so a later reader knows what it guards.
  - **Topology and platform markers match what the case needs.** Marked for one
    topology, it runs nowhere else (under-run). Marked `any` but assuming a
    `t1` shape, it fails on the others. Cross-check `topology(...)` and
    conditional marks against what the test body really uses.
  - **Deterministic:** no ordering assumptions on unordered CLI/Redis output,
    no dependence on another case's leftovers (dead sleeps: see the red flag
    below).
  - **Cleans up on the failure path too.** A case that leaves config behind
    when an assertion fails poisons every case after it in the run. Teardown
    belongs in a fixture finalizer or `try/finally`, not after the asserts.
  - **Multi-ASIC and chassis aware where the surrounding code is.** A new
    helper that runs a command without `-n <namespace>`/`asichost`, in a file
    whose siblings all handle namespaces, sees only one ASIC. Chassis PRs
    themselves are Rule 11.
  - **Shared code → run the call-site sweep.** A change to `tests/common/**`, a
    `conftest.py`, or a fixture can alter hundreds of cases. Grep every caller
    and judge each one (does it still work?) rather than trusting the PR's own
    test. Likewise, a one-line fix to copied code has siblings: grep for the
    other copies (often one per vendor or per topology) and ask why they weren't
    touched.
  - **Description matches the effect, in both directions.** Derive what the
    diff changes and check that the PR body says so, beyond the headline.
    Unstated effects (a changed shared fixture, a widened skip) are the ones
    that matter.
  - **Duration:** these run on real hardware on a schedule. A case that adds
    minutes needs to be worth them. Ask when a loop or parametrization blows
    up the runtime.
  - **Not findings here (signal discipline):** Python style a formatter would
    decide, style that matches upstream's surrounding code, missing docstrings or
    type hints, and verbose logging (on hardware the log is the only evidence).
    Every comment we post must name a concrete failure, a rule it breaks, a
    consumer it breaks, or an unproven fix. "Could be cleaner" is not posted.

## Hardware evidence when CI can't run the test

- **Not CI-testable → require hardware-pass evidence, UNLESS it's vendor-scoped
  to the author's own hardware.** When CI does not exercise the change (field 9b
  = No/Partial), the default is to **ask the author for evidence of a passing run
  on real hardware** before we approve/merge — we don't merge an unvalidated test
  on a green check alone.
  - **Vendor-own-hardware exception (no evidence required):** trust a change when
    it is **confined entirely to the author's own vendor hardware** — i.e. **(a)**
    the blast radius touches only that vendor's gear (no shared infra, no other
    vendor's behavior), **(b)** the author is from that vendor (or the vendor
    explicitly requested it), and **(c)** review surfaces no red flags. This
    covers both *adding the vendor's hardware to an existing test's allow-list*
    (e.g. Juniper → TH5 so an existing test runs) **and** *a new/modified test
    scoped only to that vendor's hardware*. We should trust vendors modifying
    things that only affect their own equipment, absent review red flags.
  - **Verified-backport exception (no evidence required).** A PR that claims to be
    a backport of an already-merged PR can skip the hardware pass **once we verify
    the claim** — never take "it's a backport" on faith. Verify all of:
    **(a)** the cited source PR actually exists and is **MERGED**;
    **(b)** this PR is genuinely that change (file/diff parity — a cherry-pick of
    the same edits, not something else hiding under a backport label);
    **(c)** it does **not** rely on functionality introduced only in a newer
    version — everything it depends on (helpers, APIs, fixtures) must already exist
    on the **target** branch, or the backport is invalid.
    If all hold, the change was already reviewed+validated on master, so we approve
    + merge without a fresh hardware run. If any fails (source not merged, diff
    diverges, or it pulls in newer-only functionality), treat it as a normal change
    (needs evidence / deeper review). Record the verification in the approval
    summary. *(Example: #18701 — verified backport of merged #17641; same 3 files;
    `get_skip_mod_list`/`skip_absent_psu` already present on 202411 → no HW pass.)*
  - **Validated-pattern exception (no per-site evidence required).**
    *(User decision, 2026-12-12.)* When a PR applies a **required API/interface
    change** across many call sites (e.g. a new CLI flag, socket, auth or
    connector argument the product now needs), do **not** ask for a run of every
    call site. Instead:
    **(a)** confirm a passing test (CI, or the author's attached run) validates
    the change **in general**, meaning at least one call site of each distinct
    transformation form runs and passes;
    **(b)** for every site no test reached, **verify yourself from the diff**
    that it follows the **same** form exactly (same flag, same quoting, same
    privilege/`become`, same error handling);
    **(c)** only a hunk that does **not** follow the pattern needs evidence or a
    finding: a logic, error-handling, ordering or behaviour change, or a new form
    nothing covers.
    If (a) and (b) hold, unexercised sites are **not** raised, at any severity.
    Record the pattern → covering test → sites-verified mapping in the brief.
    This also applies to Rule 10 `ansible/` changes
    ([ansible-topology.md](ansible-topology.md)).
  - **Does NOT qualify:** changes to shared test infra, common libraries, or
    behavior that affects other vendors' platforms — even from a vendor — still
    need a real hardware pass (or another validation path) before merge.
## Red flags

- **Red flag — dead sleeps are a hack, not a fix.** Any *fixed, unconditional*
  delay the PR adds — Ansible `pause`, `time.sleep(...)`, shell `sleep`, or a
  hardcoded `delay`/timeout that isn't gated on a condition — is a race condition
  waiting to happen (too short on a slow/loaded system, wasted time on a fast one).
  **Always push back** with the concrete poll-until-ready alternative:
  - *Ansible:* replace `pause` with `command/shell … register: r, until: <ready
    cond>, retries: N, delay: S` — or simply add `until/retries/delay` to the very
    operation that was flaking — or `wait_for` for a real port/file/log signal.
  - *Python/pytest:* replace `time.sleep` with the repo's `wait_until(timeout,
    interval, 0, <predicate>)` helper (poll the actual readiness condition).
  - **Scope:** complain about sleeps the PR *adds or touches* (don't block an
    unrelated PR over a pre-existing one). A new dead sleep → `changes_requested`
    with the suggested fix.
  - **Valid exception — no clean readiness signal.** When there is genuinely *no*
    observable condition to poll (e.g. scheduling a forced reboot / SysRq, or
    waiting on an external side-effect with no queryable state), a bounded fixed
    delay is an acceptable, legitimate choice — **not** a hack. Don't push back on
    those; just confirm it's bounded and ideally commented explaining why no
    readiness check exists. Only flag sleeps where a real readiness signal *does*
    exist and is being ignored (the chrony/`chronyc` case, a service/port/file/log
    that could be polled, etc.). Example of the exception: #24545's pre-scheduled
    SysRq-before-forced-reboot delay — there's nothing to poll before you crash the
    box, and two maintainers accepted it; leave it.
  - **Reply template:** "This uses a fixed `<pause/sleep N>`, which is racy — it
    can be too short under load and wastes time otherwise. Please gate it on the
    actual readiness condition instead, e.g. `<until/retries or wait_until>`. Happy
    to re-review once it polls for readiness rather than sleeping."
- **Red flag — skipping a test is not a fix; fix the test.** A PR that adds a
  `skip`, `skipif`, `xfail`, `conditional_mark` skip/xfail entry, an
  `is_vs_device`/platform early-return, or otherwise stops a test from running
  in order to make a **failing or flaky** test go green is hiding the problem,
  not solving it. **Request changes** (blocking): ask the author to fix the
  test (or the product bug it exposes) instead, and name the root cause if the
  review shows it. Don't recommend Approve on a skip-to-green PR, however small.
  - **Not a skip-to-green (fine):** an *applicability* gate — the test genuinely
    does not apply to that platform/topology/ASIC because the feature isn't
    supported there (e.g. a feature test restricted to the ASICs that implement
    the feature). The test: would the test *pass* on that target if the bug were
    fixed? If yes, it's masking a failure → push back. If the feature simply
    doesn't exist there, the gate is legitimate.
  - **Product bug tracked elsewhere → a human decides, and we strongly
    discourage it.** If the author argues the failure is a genuine product bug
    outside sonic-mgmt (e.g. in sonic-swss), tracked by a live issue there, the
    agent does **not** decide. It still posts the blocking request to fix
    instead, then **escalates to the human** with the facts: the product bug,
    the issue and whether it still reproduces (next red flag), and what the
    skip/xfail hides. The default answer is still "fix it". The agent never
    recommends Approve on such a PR. Only an explicit human decision lets one
    through, and the approval summary records that decision.
  - **Removing a skip/xfail** (re-enabling a test) is welcome; review it as a
    normal change.
  - **Reply template:** "This skips/xfails `<test>` on `<target>` rather than
    fixing it, which hides the failure and any future regression there. Please
    fix the underlying issue (`<root cause if known>`) so the test passes, rather
    than skipping it. If the test genuinely doesn't apply to `<target>` (feature
    not supported), please say so in the description and we'll treat it as an
    applicability gate."
- **Red flag — `xfail`/`skip` justified by an external issue: verify the issue is
  genuinely still live.** These are the facts the human needs for the escalation
  above (a product bug tracked in another repo). A PR that marks a test `xfail`/`skip` "due to issue #N"
  is only valid while #N actually reproduces. Don't take a nominally-**open**
  issue at face value — a long-stale issue with little recent community traffic
  (for a bug that, if real, would affect many) is a strong signal it may already be
  resolved. Masking a now-passing test with an `xfail` **hides future regressions**.
  Tells that it's stale: the PR/CI shows the cases **XPASS** (pass despite the
  xfail), the issue has been quiet for a long time, or the fix landed upstream.
  When in doubt, **ask the author (blocking) to confirm it still reproduces** — a
  recent run showing a consistent XFAIL (not XPASS) — or to drop the xfail. Same
  spirit as the conflict/relevance check, applied to issue-justified masking.
## Affiliation-aware reviewing

- **Affiliation-aware reviewing:** defer to the author's company on facts about
  that company's **own** hardware/platform/products. Do not raise questions an
  author from that vendor is authoritative on — e.g. don't ask a Juniper
  engineer registering a Juniper hwsku to "confirm the chip generation," or a
  Nokia engineer about Nokia platform specifics. **Still** review framework /
  cross-cutting / shared-infra / correctness concerns regardless of author
  (e.g. a change to `tests/common/*`, a fixture used by everyone, or logic that
  affects other vendors' platforms is fair game no matter who wrote it). The
  test: is the flagged item a fact internal to the author's own product (defer)
  or a shared-infra / cross-vendor / code-correctness concern (review)?
