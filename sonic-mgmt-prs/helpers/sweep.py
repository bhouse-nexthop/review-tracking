#!/usr/bin/env python3
"""
Review-queue sweep tool (see ../../POLICY.md). Maintains the JSON system of record
(actions.jsonl); it does not write a human .md — the single human doc is
review-findings.md, regenerated separately (only PRs awaiting our action).

Fetches all open PRs where REVIEWER is a requested reviewer on REPO, classifies
each PR, and applies the ledger-gated rules:

  Rule 1  CONFLICTING                       -> conflict_ping  (once per episode)
  Rule 2  clean + stale CI (>2 wks)         -> azp_run        (once per episode)
  Rule 2b clean + no CI checks at all       -> azp_run        (once per head SHA)
  Rule 3  clean + failing CI, not retried   -> azp_run        (once per episode)
  Rule 4  clean + passing + fresh           -> deep_review    (once per head SHA)
  Rule 5  azp_run'd PR failed again         -> ci_fail_notify (once per episode)

DRY-RUN BY DEFAULT: prints the plan and never posts or mutates the ledger.
Pass --apply to post comments and append to actions.jsonl. Deep review (Rule 4)
is intentionally NOT automated here -- the tool only flags eligible PRs; the
review itself is driven separately (subagents) and recorded via --record-review.

Usage:
  ./sweep.py                       # dry-run: print the plan (no writes)
  ./sweep.py --apply               # post comments for rules 1,2,3,5; update ledger
  ./sweep.py --record-review 25012 # append a deep_review ledger entry for a PR

Requires: gh (authenticated), python3. No third-party deps.
"""
import argparse, json, subprocess, sys, os, datetime, re, time

REPO = os.environ.get("REVIEW_REPO", "sonic-net/sonic-mgmt")
REVIEWER = os.environ.get("REVIEW_REVIEWER", "bhouse-nexthop")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # the per-repo dir (sonic-mgmt-prs)
LEDGER = os.path.join(ROOT, "actions.jsonl")

STALE_DAYS = 14
TRIAGE_LABEL = os.environ.get("REVIEW_TRIAGE_LABEL", "triage-Nexthop")
DEFAULT_BRANCHES = ("master", "main")
# Rule 10 — any Ansible change (topology, testbed deploy, roles, modules): higher blast radius.
TOPO_FILE_RE = re.compile(r'^ansible/')
# Rule 11 — chassis-team-owned PRs (heuristic; confirm by reading the PR).
CHASSIS_RE = re.compile(r'chassis|supervisor(?!d|ctl)|line[-_ ]?card|(^|[^a-z0-9])voq([^a-z0-9]|$)|'
                        r'topo_t2|(^|[^a-z0-9])t2([^a-z0-9]|$)', re.I)
# Known generic hits that aren't chassis work: the platform-API `chassis` class every
# fixed switch implements, and supervisord (process manager) config.
CHASSIS_EXCLUDE_RE = re.compile(r'platform_api/|platform_tests/api/|supervisor(d|ctl)|update_supervisor', re.I)
# Rule 11b — SmartSwitch (DPU / DASH / HA) PRs: we may approve, never merge.
SMARTSWITCH_RE = re.compile(r'smart[-_ ]?switch|(^|[^a-z0-9])dpus?([^a-z0-9]|$)|'
                            r'(^|[^a-z0-9])dash([^a-z0-9]|$)|(^|/)ha/', re.I)
ESCALATE_DAYS = 14

PING_TMPL = ("Hi @{author}, this PR currently has merge conflicts with the target "
             "branch. Could you confirm whether it's still relevant/active? If so, "
             "please rebase and resolve the conflicts, and we'll review it. Thanks!")
FAIL_TMPL = ("Hi @{author}, we re-triggered CI on this PR and it's still failing. "
             "Could you take a look at the latest run and address the failures? "
             "Once CI is green we'll proceed with review. Thanks!")
CI_FIX_TMPL = ("Hi @{author}, CI is failing on this PR (it ran on the current commit), "
               "so a re-run won't help — could you take a look at the failures and fix "
               "them? Once CI is green we'll proceed with review. Thanks!")
AZP_BODY = "/azp run"
EASYCLA_BODY = "/easycla"
CLA_FAIL_TMPL = ("Hi @{author}, the EasyCLA check is failing on this PR, which means the "
                 "Linux Foundation CLA isn't signed for the commit author. The PR can't "
                 "merge until it passes. Please sign through the link in the EasyCLA "
                 "comment or check details, then comment `/easycla` to re-run the check. "
                 "If the commit email isn't the one tied to your CLA, amend the commits "
                 "to use it. Thanks!")
REBASE_FOR_CHECK_TMPL = ("Hi @{author}, the required {check} check has no result on this "
                         "PR's latest commit, and it can't be re-run from a comment. The PR "
                         "can't merge until it runs. Could you rebase onto master and push? "
                         "That starts {check} and the rest of CI on the new commit. Thanks!")
# Required status checks on master that are NOT in the PR-gate CI rollup's normal
# pass/fail: they were made required after many PRs' heads were pushed, so an old
# head simply has no result and GitHub keeps the PR BLOCKED (auto-merge turns on,
# the queue never takes it). We can't read org rulesets (needs admin:org), so this
# list is from observation (2026-12-15): EasyCLA missing on heads <= 2026-09-08,
# Semgrep missing on a 2026-09-22 head. Add a name here if a new one shows up.
REQUIRED_CHECKS = ("EasyCLA", "Semgrep")
# Rule 4 red flag — dead/fixed sleeps are racy; reply with the poll-until-ready fix.
SLEEP_FIX_MSG = ("This uses a fixed `{what}`, which is racy — it can be too short under "
                 "load (reintroducing the flake) and wastes time otherwise. Please gate it "
                 "on the actual readiness condition instead (e.g. `{fix}`). Happy to "
                 "re-review once it polls for readiness rather than sleeping. Thanks!")

AFFIL_SUFFIX = {"-nexthop": "NextHop", "-arista": "Arista", "-cisco": "Cisco",
                "-nvidia": "NVIDIA", "-nv": "NVIDIA", "-msft": "Microsoft",
                "-microsoft": "Microsoft", "-ms": "Microsoft", "-nokia": "Nokia",
                "-marvell": "Marvell"}


_TRANSIENT = ("Requires authentication", "HTTP 401", "rate limit",
              "secondary rate", "submitted too quickly", "HTTP 502", "HTTP 503")


def gh_json(args, retries=6):
    """Run gh and parse JSON. Retries transient auth/rate errors with backoff —
    GitHub's GraphQL (gh pr view) throttles/401s first under load."""
    for attempt in range(retries):
        out = subprocess.run(["gh"] + args, capture_output=True, text=True)
        if out.returncode == 0:
            return json.loads(out.stdout) if out.stdout.strip() else None
        if any(k in out.stderr for k in _TRANSIENT) and attempt < retries - 1:
            time.sleep(3 * (attempt + 1))
            continue
        sys.stderr.write(out.stderr)
        raise SystemExit(f"gh failed: {' '.join(args)}")


def today():
    return datetime.date.today().isoformat()


def now_ts():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def entry_ts(e):
    """Full-timestamp of a ledger entry; legacy date-only entries -> start of day."""
    return e.get("ts") or (e["date"] + "T00:00:00Z")


def load_ledger():
    rows = []
    if os.path.exists(LEDGER):
        for line in open(LEDGER):
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def append_ledger(entry):
    entry.setdefault("ts", now_ts())
    with open(LEDGER, "a") as f:
        f.write(json.dumps(entry) + "\n")


def affiliation(login, profile_company):
    c = (profile_company or "").lstrip("@").strip()
    if c:
        return c
    low = login.lower()
    for suf, name in AFFIL_SUFFIX.items():
        if low.endswith(suf):
            return name
    return "unknown"


CLOSE_KW = r'(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)'
_kw = re.compile(CLOSE_KW + r'\s*:?\s+(?:https?://github\.com/([\w.-]+/[\w.-]+)/issues/(\d+)'
                 r'|([\w.-]+/[\w.-]+)#(\d+)|#(\d+))', re.I)
_url = re.compile(r'https?://github\.com/([\w.-]+/[\w.-]+)/issues/(\d+)', re.I)
_cross = re.compile(r'\b([\w.-]+/[\w.-]+)#(\d+)\b')
_hash = re.compile(r'(?<![\w/])#(\d+)\b')


def extract_issue_refs(body, title):
    """Return {(repo,num): has_closing_keyword} from PR body+title."""
    text = (title or "") + "\n" + (body or "")
    refs = {}
    for m in _kw.finditer(text):
        if m.group(2):
            repo, num = m.group(1), m.group(2)
        elif m.group(4):
            repo, num = m.group(3), m.group(4)
        else:
            repo, num = REPO, m.group(5)
        refs[(repo.lower(), num)] = True
    for m in _url.finditer(text):
        refs.setdefault((m.group(1).lower(), m.group(2)), False)
    for m in _cross.finditer(text):
        refs.setdefault((m.group(1).lower(), m.group(2)), False)
    for m in _hash.finditer(text):
        refs.setdefault((REPO, m.group(1)), False)
    return refs


def ref_type_state(repo, num):
    """('issue'|'pr'|'missing', state) via API."""
    d = gh_json(["api", f"repos/{repo}/issues/{num}"]) if True else None
    if not d:
        return ("missing", "")
    return ("pr" if d.get("pull_request") else "issue", d.get("state", ""))


def close_candidates(refs, merged_to_default=True):
    """Resolve refs to a list of issues needing MANUAL close on merge.
    Returns (candidates, autoclosers, notes). Network: one API call per ref."""
    cands, autos, notes = [], [], []
    for (repo, num), kw in sorted(refs.items()):
        typ, state = ref_type_state(repo, num)
        tag = f"{repo}#{num}"
        if typ != "issue":
            notes.append(f"{tag} ({typ})")        # PR ref or missing -> track only
            continue
        same = (repo == REPO)
        if not kw:
            # No closing keyword -> a plain mention / tracking reference. NEVER close it.
            # This is the gating-issue / track-only case (e.g. an xfail gated on the
            # issue staying OPEN, or a "related:" pointer). Closing these on merge was a
            # bug that deactivated a just-merged xfail (2026-06-16: #24558/#24215).
            notes.append(f"{tag} [{state}] (mention — track-only, NOT closed)")
        elif same and merged_to_default:
            autos.append(tag)                       # closing keyword + default branch -> GitHub auto-closes
        else:
            # Closing keyword present, but GitHub won't auto-close on this merge
            # (cross-repo, or merged to a non-default branch) -> manual close candidate.
            reason = "cross-repo" if not same else "non-default branch"
            cands.append(f"{tag} [{state}] ({reason})")
    return cands, autos, notes


_affil_cache = {}
_author_map = None
AUTHOR_MAP_CSV = os.path.join(ROOT, "data", "author_org_map.csv")


def load_author_map():
    """SII author->org map (sonic-tsc); login(lowercase) -> org. 'null' filtered out.
    Refresh: gh api repos/sonic-net/sonic-tsc/contents/sii_author_map/author.csv
             --jq .content | base64 -d > data/author_org_map.csv"""
    global _author_map
    if _author_map is not None:
        return _author_map
    _author_map = {}
    if os.path.exists(AUTHOR_MAP_CSV):
        import csv
        with open(AUTHOR_MAP_CSV, newline="") as f:
            for row in csv.reader(f):
                if len(row) >= 3 and row[0] and row[2] and row[2] != "null":
                    _author_map[row[0].lower()] = row[2].strip()
    return _author_map


_orgnorm = None


def load_org_norm():
    global _orgnorm
    if _orgnorm is None:
        path = os.path.join(ROOT, "data", "org_normalization.json")
        _orgnorm = json.load(open(path)) if os.path.exists(path) else \
            {"legal_suffixes": [], "aliases": {}, "email_domains": {}}
    return _orgnorm


def canonical_org(name):
    """Normalize an org string for matching/dedup: lowercase, drop punctuation and
    legal suffixes, apply the alias map. '' if empty/unknown."""
    if not name or name.lower() == "unknown":
        return ""
    norm = load_org_norm()
    s = "".join(c if c.isalnum() else " " for c in name.lower())
    toks = [t for t in s.split() if t not in set(norm.get("legal_suffixes", []))]
    canon = " ".join(toks).strip()
    return norm.get("aliases", {}).get(canon, canon)


def affil_from_email(email):
    """Org from a corporate email domain (skips users.noreply); None if unknown."""
    if not email or "@" not in email:
        return None
    dom = email.rsplit("@", 1)[-1].lower().strip()
    if not dom or dom.endswith("users.noreply.github.com"):
        return None
    domains = load_org_norm().get("email_domains", {})
    if dom in domains:
        return domains[dom]
    # try parent domain (foo.bar.com -> bar.com)
    parts = dom.split(".")
    if len(parts) > 2:
        return domains.get(".".join(parts[-2:]))
    return None


def affil_of(login):
    """Resolve a login's affiliation (cached). Order: SII author->org map (authoritative
    but stale) -> profile company -> profile public-email domain -> login-suffix -> unknown.
    The author map is manually/annually maintained, so the email-domain fallback covers
    the long tail of authors not yet listed."""
    if not login:
        return "unknown"
    if login in _affil_cache:
        return _affil_cache[login]
    org = load_author_map().get(login.lower())
    if not org:
        d = gh_json(["api", f"users/{login}"]) or {}
        org = (d.get("company") and affiliation(login, d.get("company"))) or None
        if not org or org == "unknown":
            org = affil_from_email(d.get("email")) or affiliation(login, None)
    _affil_cache[login] = org or "unknown"
    return _affil_cache[login]


def is_nexthop(login, affil=None):
    a = (affil or affil_of(login) or "").lower()
    return "nexthop" in a or (login or "").lower().endswith("-nexthop")


_top_orgs = None
ORG_PREDICT_CSV = os.path.join(ROOT, "data", "sii_org_predict.csv")
MIN_COMPANY_SCORE = 1500.0


def load_top_companies():
    """Contributor orgs with sii_org_predict score > MIN_COMPANY_SCORE, EXCLUDING
    'Others'. Scores are aggregated by CANONICAL org name (so 'Dell' + 'Dell
    Technologies' merge into one, taking the max score). Returns a list of
    (canonical_org, rank) for the qualifying orgs, ranked by score."""
    global _top_orgs
    if _top_orgs is not None:
        return _top_orgs
    agg = {}
    if os.path.exists(ORG_PREDICT_CSV):
        import csv
        with open(ORG_PREDICT_CSV, newline="") as f:
            r = csv.reader(f)
            next(r, None)                                   # header: Organization,Score
            for row in r:
                if len(row) >= 2 and row[0].strip().lower() != "others":
                    try:
                        c = canonical_org(row[0])
                        agg[c] = max(agg.get(c, 0.0), float(row[1]))
                    except ValueError:
                        pass
    ranked = sorted(agg.items(), key=lambda x: -x[1])
    _top_orgs = [(c, i + 1) for i, (c, s) in enumerate(ranked) if s > MIN_COMPANY_SCORE]
    return _top_orgs


def top_company_rank(affil):
    """If the affiliation canonicalizes to a contributor company with score >
    MIN_COMPANY_SCORE, return its rank, else None."""
    ac = canonical_org(affil)
    if not ac:
        return None
    at = set(ac.split())
    for org, rank in load_top_companies():
        ot = set(org.split())
        if ot and (ot <= at or at <= ot):          # token-subset either way
            return rank
    return None


def author_merged_count(login):
    """Number of the author's MERGED PRs in the repo (capped at 100 for tiering)."""
    out = gh_json(["search", "prs", "--repo", REPO, "--author", login,
                   "--merged", "--limit", "100", "--json", "number"]) or []
    return len(out)


def author_trust(login):
    """Trust = primarily merged-PR history, with a one-level bump for a top-20 company.
    Returns (level, detail-dict). Never overrides hard gates (CI-coverage, COI, etc.)."""
    merged = author_merged_count(login)
    affil = affil_of(login)
    rank = top_company_rank(affil)
    top = rank is not None
    LADDER = ["Unproven", "Low", "Medium", "High", "Expert"]
    if merged >= 50:
        base = "Expert"
    elif merged >= 25:
        base = "High"
    elif merged >= 8:
        base = "Medium"
    elif merged >= 1:
        base = "Low"
    else:
        base = "Unproven"
    # secondary: one-level bump up the ladder for a top-20 company, BUT capped at
    # High — Expert is an individual-only achievement (merge history), never granted
    # by company. Unproven is never bumped (a top-company first-timer still proves it).
    level = base
    if top and base != "Unproven":
        i = min(LADDER.index(base) + 1, LADDER.index("High"))
        if i > LADDER.index(base):
            level = LADDER[i]
    return level, {"login": login, "merged_prs": merged, "affiliation": affil,
                   "top_company": top, "company_rank": rank, "base": base}


def has_write_access(login):
    """Best-effort: does this user have write/maintain/admin on the repo?"""
    d = gh_json(["api", f"repos/{REPO}/collaborators/{login}/permission"]) or {}
    return d.get("permission") in ("write", "maintain", "admin")


CI_PIPELINE_PREFIX = "Azure.sonic-mgmt"   # the real PR-test pipeline

# --- Infrastructure-failure detection (policy/nudges.md, "Infrastructure failures") ---
# A failing Azure run is classified from its public build timeline: if EVERY failed
# step's error matches a known infrastructure signature, the failure is not the
# author's and must never produce a ci_fail_notify. We hold, and re-run once only
# after the pipeline has demonstrably recovered on other PRs.
AZ_ORG = "https://dev.azure.com/mssonic/be1b070f-be15-4154-aade-b1d3bfb17054"
INFRA_SIGNATURES = re.compile(
    r"blocking all new self-hosted Azure DevOps pools|Agent Pool Validation|No agent found in pool|"
    r"lost communication with the server|agent .* did not respond|could not be assigned to an agent|"
    r"The operation was canceled|exceeded the maximum execution time|No space left on device|"
    r"Could not resolve host|TLS handshake timeout|Service Unavailable|HTTP 50[234]|"
    r"Elastictest.*(lock|allocat|testbed).*(fail|timeout|unavailable)|"
    r"Identity not found|Please run 'az login'|Failed to az login|403 Client Error: Site Disabled|"
    r"CELERY_TASK_TIMEOUT|ADD_TOPOLOGY_FAILED|failed in (PREPARE|LOCK)_TESTBED step", re.I)
# What a real failure leaves in a task log: an Elastictest test-case failure, a
# pre-commit hook failure, or a pytest summary line.
TEST_SIGNATURES = re.compile(r"RUN_TEST_CASE_FAILED|\.{3,}Failed\b|=+ .*\b\d+ failed\b")
INFRA_RECOVERY_BUILDS = 3      # this many consecutive healthy completed builds = recovered
LOG_TAIL_LINES = 400           # Elastictest and pre-commit print the cause at the end of the log
_tl_cache, _recovery_cache, _loglines_cache = {}, {}, {}


def _az_json(path):
    import urllib.request
    try:
        with urllib.request.urlopen(f"{AZ_ORG}/_apis/{path}", timeout=30) as r:
            return json.load(r)
    except Exception:
        return None


def _az_text(path):
    import urllib.request
    try:
        with urllib.request.urlopen(f"{AZ_ORG}/_apis/{path}", timeout=30) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def _log_tail(bid, log_id):
    """The last LOG_TAIL_LINES lines of one task log of a build, or None."""
    if bid not in _loglines_cache:
        lst = (_az_json(f"build/builds/{bid}/logs?api-version=7.0") or {}).get("value", [])
        _loglines_cache[bid] = {x.get("id"): x.get("lineCount") or 0 for x in lst}
    start = max(1, _loglines_cache[bid].get(log_id, 0) - LOG_TAIL_LINES + 1)
    return _az_text(f"build/builds/{bid}/logs/{log_id}?startLine={start}&api-version=7.0")


def _classify_record(bid, rec):
    """('INFRA'|'TEST'|'UNKNOWN', signature) for one failed timeline record. Elastictest
    issues only say "Bash exited with code ...", so the cause comes from the task log."""
    text = "\n".join(i.get("message", "") for i in rec.get("issues") or [])
    if not INFRA_SIGNATURES.search(text) and (rec.get("log") or {}).get("id") is not None:
        text += "\n" + (_log_tail(bid, rec["log"]["id"]) or "")
    for kind, sig in (("INFRA", INFRA_SIGNATURES), ("TEST", TEST_SIGNATURES)):
        m = sig.search(text)
        if m:
            line = text[text.rfind("\n", 0, m.start()) + 1:].split("\n", 1)[0]
            return (kind, re.sub(r"^\S+Z ", "", line.strip())[:120])
    return ("UNKNOWN", f"{rec.get('name', '')}: no known signature")


def classify_build(bid):
    """('INFRA'|'TEST'|'UNKNOWN', signature) for one Azure build, from its timeline and the
    failed tasks' logs. TEST needs a task with a real failure and no infra signature; INFRA
    needs every failed task to match one."""
    if bid in _tl_cache:
        return _tl_cache[bid]
    d = _az_json(f"build/builds/{bid}/timeline?api-version=7.0")
    if not d:
        res = ("UNKNOWN", "timeline unavailable")
    else:
        # Failed Jobs, Phases and Stages roll up their tasks; they carry their own issues
        # only when no task ran (e.g. no agent).
        recs = [r for r in d.get("records", []) if r.get("result") == "failed"
                and (r.get("type") == "Task" or r.get("issues"))]
        res = ("UNKNOWN", "no failed task in timeline")
        kinds = []
        for r in recs:
            k = _classify_record(bid, r)
            if k[0] == "TEST":
                res = k
                break
            kinds.append(k)
        else:
            if kinds and all(k[0] == "INFRA" for k in kinds):
                res = kinds[0]
            elif kinds:
                res = next(k for k in kinds if k[0] == "UNKNOWN")
    _tl_cache[bid] = res
    return res


def ci_failure_kind(checks):
    """(kind, build_id, signature) for the PR's failing Azure pipeline run. 'TEST' when the
    failure is real or comes from a non-Azure check such as CodeQL. 'DCO' when the DCO check
    is the only failure: that goes to the commit-message notice (Rule 9), not a CI notice."""
    # ACTION_REQUIRED counts only for DCO: on a fork PR's Actions run (Semgrep, CodeQL)
    # it means the run waits for a maintainer's "Approve and run", not that CI failed.
    failing = [c for c in checks or []
               if (c.get("conclusion") or c.get("state")) in ("FAILURE", "ERROR", "TIMED_OUT", "STARTUP_FAILURE")
               or ((c.get("conclusion") or c.get("state")) == "ACTION_REQUIRED"
                   and (c.get("name") or c.get("context")) == "DCO")]
    bids = sorted({m.group(1) for c in failing
                   for m in [re.search(r"buildId=(\d+)", c.get("detailsUrl") or c.get("targetUrl") or "")] if m})
    if not bids:
        if failing and all((c.get("name") or c.get("context")) == "DCO" for c in failing):
            return ("DCO", None, "only the DCO check fails")
        return ("TEST", None, "no failing Azure build")
    kinds = [(classify_build(b), b) for b in bids]
    if any(k[0] == "TEST" for k, _ in kinds):
        (k, sig), b = next(x for x in kinds if x[0][0] == "TEST")
        return ("TEST", b, sig)
    (k, sig), b = kinds[-1]
    return (k, b, sig)       # INFRA or UNKNOWN


def infra_recovered(bid):
    """True once the pipeline that hit the infra failure has run healthily on other PRs
    since: the most recent INFRA_RECOVERY_BUILDS completed builds of that definition
    (finished after this build) all succeeded or failed for TEST reasons."""
    b = _az_json(f"build/builds/{bid}?api-version=7.0") or {}
    defn, since = (b.get("definition") or {}).get("id"), b.get("finishTime")
    if not defn or not since:
        return False
    key = (defn, since[:13])
    if key not in _recovery_cache:
        lst = (_az_json(f"build/builds?definitions={defn}&statusFilter=completed&minTime={since}"
                        f"&queryOrder=finishTimeDescending&$top=15&api-version=7.0") or {}).get("value", [])
        recent = [x for x in lst if str(x.get("id")) != str(bid)][:INFRA_RECOVERY_BUILDS]
        ok = len(recent) >= INFRA_RECOVERY_BUILDS and all(
            x.get("result") == "succeeded" or classify_build(str(x["id"]))[0] == "TEST" for x in recent)
        _recovery_cache[key] = ok
    return _recovery_cache[key]


def ci_freshness_ts(checks):
    """When the real test pipeline last completed. Bot/meta checks (EasyCLA,
    check_label_auth, pre_cherry_pick…) re-run on label/comment events and must not
    make stale CI look fresh. Falls back to non-SKIPPED checks if no pipeline check."""
    pipe = [c.get("completedAt") or "" for c in checks or []
            if (c.get("name") or c.get("context") or "").startswith(CI_PIPELINE_PREFIX)]
    if not pipe:
        pipe = [c.get("completedAt") or "" for c in checks or []
                if c.get("conclusion") not in ("SKIPPED", "NEUTRAL")]
    return max(pipe, default="")


def ci_state(checks):
    """Return (state, last_completed_iso) — the timestamp is the PIPELINE's (see
    ci_freshness_ts), so 'stale CI' (Rule 2) means the tests themselves are stale."""
    if not checks:
        return ("none", "")
    last = ci_freshness_ts(checks)
    fail = pend = succ = 0
    for c in checks:
        st = c.get("state")           # StatusContext
        concl = c.get("conclusion")   # CheckRun
        status = c.get("status")
        if st:
            if st == "SUCCESS":
                succ += 1
            elif st in ("FAILURE", "ERROR"):
                fail += 1
            elif st in ("PENDING", "EXPECTED"):
                pend += 1
        else:
            if status and status != "COMPLETED":
                pend += 1
            elif concl in ("SUCCESS", "NEUTRAL", "SKIPPED"):
                succ += 1
            elif concl in ("FAILURE", "TIMED_OUT", "ACTION_REQUIRED", "STARTUP_FAILURE"):
                fail += 1
            elif concl == "CANCELLED":
                pass
            else:
                pend += 1
    if fail:
        return ("FAIL", last)
    if pend:
        return ("PENDING", last)
    if succ:
        return ("PASS", last)
    return ("none", last)


def last_fail_ts(checks):
    """completedAt of the most recent FAILING check, or '' — the 'episode' key for
    ci_fail_notify idempotency (policy/ledger.md §3: re-notify only on a *newer* failing run)."""
    last = ""
    for c in checks or []:
        st = c.get("state"); concl = c.get("conclusion")
        failed = (st in ("FAILURE", "ERROR")) or \
                 (not st and concl in ("FAILURE", "TIMED_OUT", "ACTION_REQUIRED", "STARTUP_FAILURE"))
        if failed:
            comp = c.get("completedAt") or c.get("startedAt") or ""
            if comp > last:
                last = comp
    return last


def scope_numbers():
    """Scope (POLICY §1): open non-draft PRs where REVIEWER is a requested reviewer,
    UNION those labelled triage-Nexthop. Nothing outside this set is ours to touch."""
    prs = gh_json(["pr", "list", "--repo", REPO, "--search",
                   f"review-requested:{REVIEWER} draft:false", "--state", "open",
                   "--json", "number", "--limit", "5000"]) or []
    # Drafts are out of scope entirely (POLICY §1): no nudges, reviews or reminders.
    prs += gh_json(["pr", "list", "--repo", REPO, "--label", TRIAGE_LABEL, "--search", "draft:false",
                    "--state", "open", "--json", "number", "--limit", "5000"]) or []   # uncapped (user decision 2026-12-10)
    return sorted({p["number"] for p in prs})


def fetch_prs():
    nums = scope_numbers()
    # trigger mergeable computation (lazy), then fetch full detail
    for n in nums:
        subprocess.run(["gh", "pr", "view", str(n), "--repo", REPO,
                        "--json", "mergeable"], capture_output=True, text=True)
    detail = []
    for n in nums:
        d = gh_json(["pr", "view", str(n), "--repo", REPO, "--json",
                     "number,title,author,mergeable,statusCheckRollup,reviews,"
                     "headRefOid,isDraft,body,baseRefName,updatedAt,labels,comments,commits"])
        detail.append(d)
    return detail


def resolved_mergeable(d):
    """GitHub computes `mergeable` lazily: the first query returns UNKNOWN and starts
    the computation. Re-poll a few times (§4 step 2) so the PR is classified this
    cycle instead of being skipped."""
    m = d.get("mergeable", "UNKNOWN")
    pr = d.get("number")
    tries = 0
    while m == "UNKNOWN" and pr and tries < 3:
        tries += 1
        time.sleep(3 * tries)
        m = (gh_json(["pr", "view", str(pr), "--repo", REPO, "--json", "mergeable"]) or {}).get("mergeable", "UNKNOWN")
    d["mergeable"] = m
    return m


AZP_REFUSED = "will not run the associated pipelines"


def azp_refused_since(pr, since_ts):
    """True if Azure Pipelines replied to a /azp run after since_ts by refusing it
    ("...because the pull request was updated after the run command was issued").
    Old PRs hit this when GitHub rebuilds the test-merge ref; a second /azp run works."""
    cs = gh_json(["api", f"repos/{REPO}/issues/{pr}/comments?per_page=100", "--jq",
                  '[.[]|select(.user.login=="azure-pipelines[bot]")|{created_at,body}]']) or []
    return any(c.get("created_at", "") > since_ts and AZP_REFUSED in (c.get("body") or "") for c in cs)


def days_since(iso_date):
    if not iso_date:
        return 10**6
    d = datetime.date.fromisoformat(iso_date[:10])
    return (datetime.date.today() - d).days


def required_check_gaps(checks):
    """Required checks (REQUIRED_CHECKS) with no SUCCESS result on the head:
    returns {name: state}, state = 'MISSING' or the check's conclusion/state."""
    seen = {}
    for c in checks or []:
        n = c.get("name") or c.get("context")
        if n in REQUIRED_CHECKS:
            st = (c.get("conclusion") or c.get("state") or "PENDING").upper()
            if seen.get(n) != "SUCCESS":
                seen[n] = st
    return {n: seen.get(n, "MISSING") for n in REQUIRED_CHECKS if seen.get(n) != "SUCCESS"}


_held_cache = {}


def held_runs(sha):
    """Actions runs on this head held at action_required. A fork PR's Semgrep/CodeQL
    runs wait for a maintainer's "Approve and run"; a rebase only makes a new held run."""
    if not sha:
        return []
    if sha not in _held_cache:
        runs = gh_json(["api", f"repos/{REPO}/actions/runs?head_sha={sha}&per_page=50"]) or {}
        _held_cache[sha] = [r for r in runs.get("workflow_runs", [])
                            if r.get("conclusion") == "action_required"]
    return _held_cache[sha]


def touches_github_dir(pr):
    """Paths under .github/ in the PR's diff. A fork PR that edits a workflow must not
    have its run approved unseen."""
    out = subprocess.run(["gh", "api", "--paginate",
                          f"repos/{REPO}/pulls/{pr}/files?per_page=100", "--jq", ".[].filename"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        return None  # unknown: treat as unsafe
    return [f for f in out.stdout.split() if f.startswith(".github/")]


def approve_held(pr, sha, held, ledger, apply):
    """Approve a fork PR's held Actions runs on this head (Brad, 2026-12-30).
    Returns "approved", or "held" when the diff touches .github/ (or the file list
    can't be read) and Brad must look first. Once per head either way."""
    if any(e["pr"] == pr and e["action"] == "workflow_approve" and e.get("sha") == sha
           for e in ledger):
        return "approved"
    gfiles = touches_github_dir(pr)
    if gfiles is None or gfiles:
        if apply and not any(e["pr"] == pr and e["action"] == "workflow_held"
                             and e.get("sha") == sha for e in ledger):
            append_ledger({"pr": pr, "action": "workflow_held", "date": today(), "sha": sha,
                           "detail": "touches " + (",".join(gfiles) if gfiles
                                                   else "unknown files")})
        return "held"
    if not apply:
        return False
    done = []
    for r in held:
        res = subprocess.run(["gh", "api", "-X", "POST",
                              f"repos/{REPO}/actions/runs/{r.get('id')}/approve"],
                             capture_output=True, text=True)
        if res.returncode == 0:
            done.append(str(r.get("id")))
        else:
            sys.stderr.write(f"#{pr}: approve run {r.get('id')} failed: {res.stderr}")
    if not done:
        return False
    append_ledger({"pr": pr, "action": "workflow_approve", "date": today(), "sha": sha,
                   "detail": ",".join(done)})
    return "approved"


def needs_rebase(gaps, sha=""):
    """True when a required check other than EasyCLA never ran on the head and the
    author's rebase would start it. Only a new head starts it, and that new head runs
    EasyCLA too (Brad, 2026-12-22). Not when the run is held for maintainer approval."""
    return (any(n != "EasyCLA" and st == "MISSING" for n, st in gaps.items())
            and not held_runs(sha))


def cla_fail_notify(pr, d, ledger, apply):
    """Ask the author to sign the CLA, once per PR (signing isn't per head).
    Returns True if the ask is on record."""
    if any_action(ledger, pr, "cla_fail_notify"):
        return True
    author = (d.get("author") or {}).get("login", "")
    # Automation accounts can't sign a CLA; their owners handle it.
    if (not apply or not author or (d.get("author") or {}).get("is_bot")
            or author.endswith("[bot]") or "elastictest" in author):
        return False
    url = post_comment(pr, CLA_FAIL_TMPL.format(author=author))
    if url:
        append_ledger({"pr": pr, "action": "cla_fail_notify", "date": today(),
                       "sha": d.get("headRefOid", ""), "detail": url})
    return bool(url)


def easycla_run(pr, sha, ledger, apply):
    """Post /easycla once per head. Returns True if it is on record."""
    if any(e["pr"] == pr and e["action"] == "easycla_run" and e.get("sha") == sha
           for e in ledger):
        return True
    if not apply:
        return False
    url = post_comment(pr, EASYCLA_BODY)
    if url:
        append_ledger({"pr": pr, "action": "easycla_run", "date": today(),
                       "sha": sha, "detail": url})
    return bool(url)


def rebase_for_check(pr, d, check, ledger, apply):
    """Ask the author to rebase when a required Actions check never ran on the head.
    Nothing re-runs it from a comment; only a new head does. Once per head."""
    sha = d.get("headRefOid", "")
    held = held_runs(sha)
    if not held and any(e["pr"] == pr and e["action"] == "rebase_ask" and e.get("sha") == sha
                        for e in ledger):
        return True
    if held:
        # Held for "Approve and run" (merge.md). No author comment. The sweep approves
        # the run unless the diff touches .github/; then Brad looks first (2026-12-30).
        return approve_held(pr, sha, held, ledger, apply)
    author = (d.get("author") or {}).get("login", "")
    if not apply or not author:
        return False
    url = post_comment(pr, REBASE_FOR_CHECK_TMPL.format(author=author, check=check))
    if url:
        append_ledger({"pr": pr, "action": "rebase_ask", "date": today(), "sha": sha,
                       "detail": f"{check} missing: {url}"})
    return bool(url)


def cla_sweep(prs, apply):
    """Required-check hygiene for the given PRs (the POLICY §1 queue if none): ask the
    author to sign when EasyCLA fails, post /easycla when it never ran on the head, and
    ask for a rebase when another required check never ran on the head. Named PRs
    outside the queue are skipped."""
    ledger = load_ledger()
    scope = set(scope_numbers())
    if not prs:
        prs = sorted(scope)
    for pr in [p for p in prs if p not in scope]:
        print(f"#{pr}: not in our queue (no review request, no {TRIAGE_LABEL} label) — skipped")
    prs = [p for p in prs if p in scope]
    for pr in prs:
        d = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json",
                     "author,headRefOid,statusCheckRollup,isDraft,mergeable"]) or {}
        who = f"#{pr} @{(d.get('author') or {}).get('login')}"
        gaps = required_check_gaps(d.get("statusCheckRollup"))
        for name, st in gaps.items():
            if name == "EasyCLA" and st in ("FAILURE", "ERROR", "ACTION_REQUIRED"):
                done = cla_fail_notify(pr, d, ledger, apply)
                print(f"{who}: EasyCLA {st} — "
                      + ("asked" if done else "would ask (dry-run)" if not apply else "skipped"))
            elif name == "EasyCLA" and st == "MISSING" and needs_rebase(gaps, d.get("headRefOid", "")):
                # The rebase (asked below, or by Rule 1's conflict ping) runs EasyCLA on
                # the new head, so /easycla now would be a second comment for nothing.
                print(f"{who}: EasyCLA missing — no /easycla, it runs on the rebase")
            elif name == "EasyCLA" and st == "MISSING":
                done = easycla_run(pr, d.get("headRefOid", ""), ledger, apply)
                print(f"{who}: EasyCLA missing — "
                      + ("/easycla posted" if done else "would post /easycla (dry-run)"))
            elif st == "MISSING":
                # A draft isn't ready to merge, and Rule 1's conflict ping already asks
                # a conflicting PR to rebase.
                if d.get("isDraft") or d.get("mergeable") == "CONFLICTING":
                    continue
                done = rebase_for_check(pr, d, name, ledger, apply)
                print(f"{who}: {name} missing — "
                      + ("held run approved (no comment)" if done == "approved"
                         else "run held, diff touches .github/ — Brad approves it" if done == "held"
                         else "rebase asked" if done else "would ask for a rebase or approve a held run (dry-run)"))


def fix_required_checks(pr, d, ledger, apply):
    """Merge-queue gate: report what blocks the required checks and apply the
    autonomous fix. Returns a list of blocker strings (empty = clear)."""
    miss = []
    sha = d.get("headRefOid", "")
    gaps = required_check_gaps(d.get("statusCheckRollup"))
    for name, st in gaps.items():
        if name == "EasyCLA" and st == "MISSING" and needs_rebase(gaps, sha):
            miss.append("EasyCLA never ran on this head — it runs on the rebase asked for below")
        elif name == "EasyCLA" and st == "MISSING":
            done = easycla_run(pr, sha, ledger, apply)
            miss.append("EasyCLA never ran on this head — " +
                        ("/easycla posted; re-run --merge once it reports SUCCESS"
                         if done else "post /easycla (pass --apply)"))
        elif name == "EasyCLA" and st in ("FAILURE", "ERROR", "ACTION_REQUIRED"):
            sent = cla_fail_notify(pr, d, ledger, apply)
            miss.append("EasyCLA FAILURE — the author hasn't signed the CLA; " +
                        ("author asked to sign (cla_fail_notify)" if sent
                         else "ask them to sign (pass --apply)"))
        elif st == "MISSING":
            sent = rebase_for_check(pr, d, name, ledger, apply)
            miss.append(f"{name} held run approved (fork PR); re-run --merge once it reports SUCCESS"
                        if sent == "approved" else
                        f"{name} run held and the diff touches .github/ — Brad checks it and "
                        "approves the run"
                        if sent == "held" else
                        f"{name} never ran on this head and can't be re-run from a comment — "
                        + ("author asked to rebase (rebase_ask)" if sent
                           else "ask the author to rebase (pass --apply)"))
        elif st in ("PENDING", "QUEUED", "IN_PROGRESS", "EXPECTED"):
            miss.append(f"{name} still running ({st})")
        else:
            miss.append(f"{name}={st}")
    return miss


def any_action(ledger, pr, action):
    return any(e["pr"] == pr and e["action"] == action for e in ledger)


def last_action_date(ledger, pr, action):
    ds = [e["date"] for e in ledger if e["pr"] == pr and e["action"] == action]
    return max(ds) if ds else None


def last_action_ts(ledger, pr, action):
    """Full timestamp of the most recent matching action, or None."""
    ts = [entry_ts(e) for e in ledger if e["pr"] == pr and e["action"] == action]
    return max(ts) if ts else None


def classify_and_plan(detail, ledger):
    """Return list of plan dicts: {pr, title, author, state, last_ci, decision, action, reason}."""
    plan = []
    for d in detail:
        pr = d["number"]
        author = (d.get("author") or {}).get("login", "?")
        merge = resolved_mergeable(d)
        state, last = ci_state(d.get("statusCheckRollup"))
        row = {"pr": pr, "title": d["title"], "author": author, "merge": merge,
               "ci": state, "last_ci": last[:10], "action": None, "reason": ""}

        base = d.get("baseRefName") or ""
        if base not in DEFAULT_BRANCHES:
            # Rule 12: a backport PR goes straight to that branch's release managers.
            if any_action(ledger, pr, "backport_route"):
                row["action"] = "none"
                row["reason"] = f"Rule 12: backport to {base}, routed to release managers"
            else:
                row["action"] = "backport_route"; row["base"] = base
                row["has_triage_label"] = any(l.get("name") == TRIAGE_LABEL
                                              for l in (d.get("labels") or []))
                row["reason"] = f"Rule 12: targets {base}, not master -> release managers"
        elif merge == "UNKNOWN":
            row["action"] = "skip"; row["reason"] = "mergeable UNKNOWN (re-poll)"
        elif merge == "CONFLICTING":
            if any_action(ledger, pr, "conflict_ping"):
                lp = last_action_date(ledger, pr, "conflict_ping")
                if days_since(lp) >= ESCALATE_DAYS:
                    row["action"] = "escalate"
                    row["reason"] = f"pinged {lp}, still conflicting >{ESCALATE_DAYS}d -> escalate to human"
                else:
                    row["action"] = "none"; row["reason"] = f"already pinged {lp}, within window"
            else:
                row["action"] = "conflict_ping"; row["reason"] = "Rule 1: new conflict"
        elif state == "FAIL":
            azp_ts = last_action_ts(ledger, pr, "azp_run")
            notify_ts = last_action_ts(ledger, pr, "ci_fail_notify")
            fail_ts = last_fail_ts(d.get("statusCheckRollup")) or last or ""
            # Episode idempotency (policy/ledger.md §3): re-notify only when a *newer* failing run
            # appeared AFTER our last notice. Same failing run we already flagged -> stay
            # silent no matter how many days pass — this is what prevents repeat nudges.
            already_notified = notify_ts and fail_ts <= notify_ts
            cmp_last = last or ""
            recent = days_since(last) <= STALE_DAYS          # failing run ran recently, on current code
            kind, fbid, fsig = ci_failure_kind(d.get("statusCheckRollup"))
            if azp_ts and azp_ts > cmp_last:
                # we re-ran after this failure; a newer run should be in flight -> wait
                row["action"] = "none"; row["reason"] = "re-run triggered; awaiting new result"
            elif kind == "DCO":
                row["action"] = "none"; row["reason"] = "only DCO fails — commit-message notice (Rule 9), no CI notice"
            elif kind != "TEST":
                # Infrastructure failure (or unclassifiable): never the author's problem.
                tag = f"infra-rerun:{fbid}"
                if any(e["pr"] == pr and e["action"] == "azp_run" and (e.get("detail") or "").startswith(tag)
                       for e in ledger):
                    row["action"] = "none"; row["reason"] = f"infra re-run already triggered for build {fbid}"
                elif fbid and infra_recovered(fbid):
                    row["action"] = "azp_run"; row["detail_tag"] = tag
                    row["reason"] = f"{kind} CI failure (build {fbid}: {fsig[:60]}) and pipeline has recovered -> re-run once"
                else:
                    row["action"] = "ci_infra_hold"; row["build"] = fbid
                    row["reason"] = f"{kind} CI failure (build {fbid}: {fsig[:60]}) — holding until infra recovers; no author notice"
            elif recent:
                # CI ran recently on the current code and failed -> re-running won't help;
                # ask the author to fix. (Covers Rule 5 'failed after our /azp run' AND a
                # fresh failure we didn't trigger, e.g. a just-rebased PR.)
                if already_notified:
                    row["action"] = "none"
                    row["reason"] = f"CI failing (recent) — already notified this run ({(notify_ts or '')[:10]}); no newer failing run"
                else:
                    row["action"] = "ci_fail_notify"
                    row["notify_kind"] = "post_azp" if azp_ts else "fresh"
                    row["reason"] = ("Rule 5: failed after our /azp run" if azp_ts
                                     else "recent CI failure on current code — ask author to fix (no point re-running)")
            elif azp_ts is None:
                # STALE failure (old run) we never retried -> one /azp run to rule out an
                # outdated/flaky failure before bothering the author.
                row["action"] = "azp_run"; row["reason"] = "Rule 3: clean + STALE failing CI, not yet retried"
            else:
                row["action"] = "none"; row["reason"] = "stale failure already re-triggered; awaiting result"
        elif state == "PASS":
            if days_since(last) > STALE_DAYS:
                azp_ts = last_action_ts(ledger, pr, "azp_run")
                if azp_ts and azp_ts > (last or ""):
                    row["action"] = "none"; row["reason"] = "Rule 2: already re-triggered this episode"
                else:
                    row["action"] = "azp_run"; row["reason"] = "Rule 2: clean+stale CI"
            else:
                # fresh & eligible
                sha = d.get("headRefOid", "")
                reviewed = any(e["pr"] == pr and e["action"] == "deep_review"
                               and e.get("sha", "") in ("", sha) for e in ledger)
                la = latest_action(pr, ledger)
                resp = (human_response_since(d, entry_ts(la))
                        if reviewed and la and la["action"] in HANDOFF else None)
                if resp:
                    # Someone answered our hand-off without pushing: re-review it.
                    # It's our job, not a row for Brad (Brad, 2026-12-15).
                    row["action"] = "deep_review"
                    row["reason"] = (f"Rule 4: RE-REVIEW — {resp[0]} {resp[1]} @ {resp[2][:16]} "
                                     f"after our {la['action']}")
                elif reviewed:
                    row["action"] = "none"; row["reason"] = "Rule 4: already deep-reviewed (current SHA)"
                else:
                    row["action"] = "deep_review"; row["reason"] = "Rule 4: ELIGIBLE for deep review"
        elif state == "PENDING":
            row["action"] = "none"; row["reason"] = "CI run in flight; wait"
        else:
            # Rule 2b: clean PR with no CI checks at all -> one /azp run per head SHA.
            # Without this the PR never enters Rules 2-5 and sits untouched forever.
            sha = d.get("headRefOid", "")
            tag = f"no-ci:{sha[:12]}"
            runs = [e for e in ledger if e["pr"] == pr and e["action"] == "azp_run"
                    and (e.get("sha") == sha or (e.get("detail") or "").startswith(tag))]
            retried = any("azp-retry" in (e.get("detail") or "") for e in runs)
            if runs and not retried and azp_refused_since(pr, max(e.get("ts", "") for e in runs)):
                # Azure refused the run (PR "updated" after the command); one retry per head.
                row["action"] = "azp_run"; row["detail_tag"] = f"{tag} azp-retry:"
                row["reason"] = "Rule 2b: Azure refused our /azp run; retry once"
            elif runs:
                row["action"] = "none"; row["reason"] = f"Rule 2b: no CI; /azp run already posted for {sha[:12]}"
            else:
                row["action"] = "azp_run"; row["detail_tag"] = tag
                row["reason"] = "Rule 2b: clean + no CI checks -> start a run"
        plan.append(row)
    return plan


POST_PACE_S = float(os.environ.get("REVIEW_POST_PACE_S", "8"))   # <=450/hr, under GitHub's 500/hr content cap
_last_post = [0.0]


def post_comment(pr, body):
    """Post an issue comment via REST, paced and retried on GitHub's secondary
    (content-creation) rate limit. Returns the comment URL, or None on failure
    (no ledger entry is then written, so the next sweep retries it)."""
    for attempt in range(5):
        wait = POST_PACE_S - (time.time() - _last_post[0])
        if wait > 0:
            time.sleep(wait)
        out = subprocess.run(["gh", "api", "--method", "POST",
                              f"repos/{REPO}/issues/{pr}/comments", "-f", f"body={body}",
                              "--jq", ".html_url"], capture_output=True, text=True)
        _last_post[0] = time.time()
        if out.returncode == 0:
            return out.stdout.strip()
        err = out.stderr
        if any(k in err for k in ("secondary rate", "submitted too quickly", "rate limit",
                                  "HTTP 403", "HTTP 429", "HTTP 502", "HTTP 503")):
            time.sleep(60 * (attempt + 1))              # back off hard; content limits are per-minute/hour
            continue
        sys.stderr.write(err)
        return None
    sys.stderr.write(f"#{pr}: giving up after rate-limit retries\n")
    return None


def release_managers(branch):
    """(team_slug, [member logins]) for sonic-net/release-manager-<branch>, bots dropped.
    Returns (slug, []) if the team doesn't exist or isn't visible."""
    slug = f"release-manager-{branch}"
    out = subprocess.run(["gh", "api", "--paginate", f"orgs/sonic-net/teams/{slug}/members",
                          "--jq", ".[].login"], capture_output=True, text=True)
    if out.returncode != 0:
        return slug, []
    return slug, [l for l in out.stdout.split() if l and not is_bot(l)]


def backport_route(row, apply):
    """Rule 12: request the branch's release-manager team, assign its members, and
    drop the triage-Nexthop label. No comment, no branch labels (Rule 8)."""
    pr, base = row["pr"], row["base"]
    slug, members = release_managers(base)
    if not members:
        print(f"  ESCALATE #{pr}: targets {base} but team sonic-net/{slug} is missing or not "
              "visible — route it by hand; triage label left in place")
        return
    steps = [f"request team {slug}", f"assign {', '.join(members[:10])}"]
    if row.get("has_triage_label"):
        steps.append(f"remove label {TRIAGE_LABEL}")
    if not apply:
        print(f"  WOULD backport_route #{pr} ({base}): " + "; ".join(steps))
        return
    def call(method, path, payload=None):
        r = subprocess.run(["gh", "api", "--method", method, path] +
                           (["--input", "-"] if payload is not None else []),
                           input=json.dumps(payload) if payload is not None else None,
                           capture_output=True, text=True)
        return r.returncode == 0, r.stderr.strip()
    ok_team, err_team = call("POST", f"repos/{REPO}/pulls/{pr}/requested_reviewers",
                             {"team_reviewers": [slug]})
    ok_asg, err_asg = call("POST", f"repos/{REPO}/issues/{pr}/assignees",
                           {"assignees": members[:10]})
    if not ok_asg:
        print(f"  FAILED backport_route #{pr}: assign: {err_asg} — label left in place")
        return
    if row.get("has_triage_label"):
        call("DELETE", f"repos/{REPO}/issues/{pr}/labels/{TRIAGE_LABEL}")
    note = "" if ok_team else f" (team review request failed: {err_team[:80]})"
    append_ledger({"pr": pr, "action": "backport_route", "date": today(),
                   "detail": f"{base}: {slug} -> {','.join(members[:10])}{note}"})
    print(f"  DID  backport_route #{pr} ({base}): " + "; ".join(steps) + note)


def execute(plan, apply):
    for row in plan:
        act = row["action"]
        if act == "backport_route":
            backport_route(row, apply)
            continue
        if act == "ci_infra_hold":
            # ledger-only, once per failing build; never a comment to the author
            if not any(e["pr"] == row["pr"] and e["action"] == "ci_infra_hold" and e.get("detail") == str(row.get("build"))
                       for e in load_ledger()):
                if apply:
                    append_ledger({"pr": row["pr"], "action": "ci_infra_hold", "date": today(), "detail": str(row.get("build"))})
                print(f"  {'DID ' if apply else 'WOULD'} ci_infra_hold  #{row['pr']}: {row['reason'][:90]}")
            continue
        if act in (None, "none", "skip", "escalate", "deep_review"):
            continue  # deep_review is recorded separately after the review runs
        if act in ("conflict_ping", "ci_fail_notify") and is_bot(row.get("author")):
            print(f"  SKIP  {act:14} #{row['pr']}: author {row.get('author')} is a bot; nobody to notify")
            continue
        ci_tmpl = FAIL_TMPL if row.get("notify_kind") == "post_azp" else CI_FIX_TMPL
        body = {"conflict_ping": PING_TMPL.format(author=row["author"]),
                "ci_fail_notify": ci_tmpl.format(author=row["author"]),
                "azp_run": AZP_BODY}[act]
        if not apply:
            print(f"  WOULD {act:14} #{row['pr']}: {body[:60]}")
            continue
        url = post_comment(row["pr"], body)
        if url:
            detail = f"{row['detail_tag']} {url}" if row.get("detail_tag") else url
            append_ledger({"pr": row["pr"], "action": act, "date": today(), "detail": detail})
            print(f"  DID  {act:14} #{row['pr']}: {url}")


WEAK_MSG = re.compile(r'^(wip|fix(es|ed)?|update|changes?|address(ed)? comments?|review comments?|'
                      r'minor|cleanup|\.+|tmp|temp|test)\.?$', re.I)


def pr_commits(pr):
    d = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json", "commits"]) or {}
    return d.get("commits", [])


def commit_signoff_author(commits):
    """(name, email) for the Signed-off-by, from the PR's commit author metadata."""
    for c in commits:
        for a in (c.get("authors") or []):
            if a.get("email") and a.get("name"):
                return a["name"], a["email"]
    return None, None


def dco_status(checks):
    """Authoritative sign-off signal: the repo's DCO check conclusion (or None)."""
    for c in checks or []:
        if (c.get("name") or c.get("context")) == "DCO":
            return c.get("conclusion") or c.get("state")
    return None


def compose_squash_message(d, commits):
    """Return (subject, body) for the squash commit, preferring the author's
    commit message, guaranteeing a Signed-off-by, and never a Co-authored-by."""
    # Subject = the PR title (the curated/maintainer-visible one — we fix bad titles
    # via Rule 7, and GitHub's own squash default uses it), NOT a stale commit headline.
    subject = d.get("title") or (commits[0].get("messageHeadline") if commits else "")
    if len(commits) == 1:
        body_src = commits[0].get("messageBody") or ""
    else:
        body_src = "\n".join(f"- {c.get('messageHeadline','')}" for c in commits)
    # strip any Co-authored-by lines and collect existing Signed-off-by lines
    body_lines, signoffs = [], []
    for ln in body_src.splitlines():
        if re.match(r'\s*Co-authored-by:', ln, re.I):
            continue
        if re.match(r'\s*Signed-off-by:', ln, re.I):
            signoffs.append(ln.strip())
            continue
        body_lines.append(ln)
    if not signoffs:
        name, email = commit_signoff_author(commits)
        if email:
            signoffs.append(f"Signed-off-by: {name} <{email}>")
    body = "\n".join(body_lines).strip()
    if signoffs:
        body = (body + "\n\n" + "\n".join(dict.fromkeys(signoffs))).strip()
    return subject, body


def pr_files(pr, expected=None):
    """Every changed path via REST (gh pr view --json files stops at 100). Fails
    closed: raises if fewer paths come back than the PR's changed_files count."""
    out = gh_json(["api", "--paginate", f"repos/{REPO}/pulls/{pr}/files?per_page=100"]) or []
    files = [f["filename"] for f in out]
    if expected is None:
        expected = (gh_json(["api", f"repos/{REPO}/pulls/{pr}"]) or {}).get("changed_files")
    if expected is not None and len(files) < expected:
        raise SystemExit(f"#{pr}: got {len(files)} of {expected} changed files — refusing to "
                         "evaluate gates on a partial file list")
    return files


def latest_review_states(reviews):
    """login(lowercase) -> latest non-COMMENTED review state, in submittedAt order."""
    latest = {}
    for rv in sorted(reviews or [], key=lambda r: r.get("submittedAt") or ""):
        who = ((rv.get("author") or {}).get("login") or "").lower()
        if who and rv.get("state") not in ("COMMENTED", "PENDING"):
            latest[who] = rv.get("state")
    return latest


def is_topology_pr(files):
    """Rule 10: paths under ansible/ the PR touches."""
    return [f for f in files if TOPO_FILE_RE.search(f)]


def is_chassis_pr(d, files):
    """Rule 11: reasons this looks like a chassis-team PR (empty list = not chassis)."""
    why = [f"label `{l['name']}`" for l in (d.get("labels") or [])
           if "chassis" in l.get("name", "").lower()]
    if CHASSIS_RE.search(d.get("title") or ""):
        why.append("title")
    why += [f"file {f}" for f in files
            if CHASSIS_RE.search(f) and not CHASSIS_EXCLUDE_RE.search(f)]
    return why


def is_smartswitch_pr(d, files):
    """Rule 11b: reasons this looks like a SmartSwitch PR (empty list = not SmartSwitch)."""
    why = [f"label `{l['name']}`" for l in (d.get("labels") or [])
           if SMARTSWITCH_RE.search(l.get("name", ""))]
    if SMARTSWITCH_RE.search(d.get("title") or ""):
        why.append("title")
    why += [f"file {f}" for f in files if SMARTSWITCH_RE.search(f)]
    return why


def is_bot_command(body):
    """A comment that is only a bot command (single line starting with '/')."""
    b = (body or "").strip()
    return bool(b) and b.startswith("/") and "\n" not in b


def _pr_patch(base, sha):
    """The PR's own change at <sha>: {file: its added/removed lines}, against
    the merge base with <base>. Merges from master don't change it."""
    cmp = gh_json(["api", f"repos/{REPO}/compare/{base}...{sha}"]) or {}
    out = {}
    for f in cmp.get("files") or []:
        body = "\n".join(l for l in (f.get("patch") or "").splitlines()
                         if l[:1] in "+-")   # the PR's own lines; context moves with master
        out[f.get("filename")] = (f.get("status"), body)
    return out


def push_dismissed_approvals(pr, d):
    """login -> True for a participant whose approval GitHub auto-dismissed on a push
    (no dismissal message) when the PR's own diff is unchanged since that approval,
    e.g. the author only merged master in. Such an approval still counts (Brad,
    2026-12-15, #28600)."""
    events = gh_json(["api", "--paginate", f"repos/{REPO}/issues/{pr}/events"]) or []
    dismissed = {}
    for e in events:
        if e.get("event") != "review_dismissed":
            continue
        dr = e.get("dismissed_review") or {}
        if (dr.get("state") or "").lower() == "approved" and not dr.get("dismissal_message"):
            dismissed[dr.get("review_id")] = True
    if not dismissed:
        return {}
    reviews = gh_json(["api", "--paginate", f"repos/{REPO}/pulls/{pr}/reviews"]) or []
    base = d.get("baseRefName") or "master"
    head = d.get("headRefOid") or ""
    head_patch, out = None, {}
    for rv in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        who = ((rv.get("user") or {}).get("login") or "").lower()
        if rv.get("state") in ("COMMENTED", "PENDING"):
            continue
        if rv.get("id") in dismissed and rv.get("commit_id"):
            if head_patch is None:
                head_patch = _pr_patch(base, head)
            out[who] = bool(head_patch) and _pr_patch(base, rv["commit_id"]) == head_patch
        else:
            out[who] = False
    return {w: True for w, ok in out.items() if ok}


SAME_SITTING_MIN = 15   # Rule 8.6: comments this soon after an approval belong to it


def _plus_minutes(ts, minutes):
    """ISO timestamp + minutes, same format; '' stays ''."""
    if not ts:
        return ts
    import datetime as _dt
    t = _dt.datetime.fromisoformat(ts.replace("Z", "+00:00")) + _dt.timedelta(minutes=minutes)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def unapproved_participants(pr, d, ledger=()):
    """Rule 8 precondition 6. Returns [(login, why)] for humans other than the author
    and us who reviewed or commented (incl. inline line comments) and either
    (a) whose latest review isn't APPROVED, or (b) who commented AFTER their latest
    APPROVED review (a late comment blocks until a human clears it with
    --participant-ok, logged as participant_cleared)."""
    author = ((d.get("author") or {}).get("login") or "").lower()
    latest = latest_review_states(d.get("reviews"))
    approved_at, last_said, bots = {}, {}, set()
    def said(login, when):
        if login and when and when > last_said.get(login, ""):
            last_said[login] = when
    for rv in (d.get("reviews") or []):
        who = ((rv.get("author") or {}).get("login") or "").lower()
        when = rv.get("submittedAt") or ""
        if rv.get("state") == "APPROVED":
            approved_at[who] = max(approved_at.get(who, ""), when)
        else:
            said(who, when)
        last_said.setdefault(who, "")
    for c in (d.get("comments") or []):
        if is_bot_command(c.get("body")):
            continue                     # "/azp run", "/easycla" etc. aren't participation
        said(((c.get("author") or {}).get("login") or "").lower(), c.get("createdAt") or "")
    inline = gh_json(["api", "--paginate", f"repos/{REPO}/pulls/{pr}/comments"]) or []
    for c in inline:
        u = c.get("user") or {}
        login = (u.get("login") or "").lower()
        last_said.setdefault(login, "")
        said(login, c.get("created_at") or "")
        if u.get("type") == "Bot":
            bots.add(login)
    cleared = {}
    for e in ledger:
        if e.get("pr") == pr and e.get("action") == "participant_cleared":
            who = (e.get("detail") or "").split(":")[0].strip().lower()
            cleared[who] = max(cleared.get(who, ""), e.get("ts", ""))
    out, push_ok = [], None
    for w in sorted(last_said):
        if not w or w in (author, REVIEWER.lower()) or w in bots or is_bot(w):
            continue
        if latest.get(w) == "DISMISSED":
            if push_ok is None:
                push_ok = push_dismissed_approvals(pr, d)
            if push_ok.get(w):
                # Approval auto-dismissed by a push that left the PR's diff unchanged.
                approved_at[w] = max(approved_at.get(w, ""),
                                     *[rv.get("submittedAt") or "" for rv in (d.get("reviews") or [])
                                       if ((rv.get("author") or {}).get("login") or "").lower() == w])
                latest = dict(latest, **{w: "APPROVED"})
        if latest.get(w) != "APPROVED":
            # A human can clear a participant whose comments aren't review
            # concerns (e.g. only a backport request); a later comment blocks again.
            if last_said[w] and last_said[w] <= cleared.get(w, ""):
                continue
            out.append((w, "not approved"))
        elif (last_said[w] > _plus_minutes(approved_at.get(w, ""), SAME_SITTING_MIN)
              and last_said[w] > cleared.get(w, "")):
            out.append((w, f"commented after approving ({last_said[w][:16]}) — human must clear"))
    return out


STATS_Q = """query($owner:String!,$name:String!,$after:String){repository(owner:$owner,name:$name){
  pullRequests(states:OPEN,first:50,after:$after){
  pageInfo{hasNextPage endCursor}
  nodes{number isDraft mergeable isInMergeQueue
    labels(first:20){nodes{name}}
    reviewRequests(first:30){nodes{requestedReviewer{... on User{login}}}}
    reviews(author:"%s",last:1){nodes{state}}
    commits(last:1){nodes{commit{statusCheckRollup{state}}}}}}}}"""


def stats_table():
    """Markdown statistics table for review-findings.md: live open-PR counts from
    GitHub plus action counts from the ledger. Current state only."""
    owner, name = REPO.split("/")
    q = STATS_Q % REVIEWER
    prs, after = [], None
    while True:
        args = ["api", "graphql", "-f", f"query={q}", "-f", f"owner={owner}", "-f", f"name={name}"]
        if after:
            args += ["-f", f"after={after}"]
        r = gh_json(args) or {}
        sr = (((r.get("data") or {}).get("repository") or {}).get("pullRequests") or {})
        prs += [n for n in (sr.get("nodes") or []) if n]
        pi = sr.get("pageInfo") or {}
        if not pi.get("hasNextPage"):
            break
        after = pi.get("endCursor")
    def ours(n):
        lab = {x["name"] for x in (n.get("labels") or {}).get("nodes", [])}
        req = {((x.get("requestedReviewer") or {}).get("login") or "").lower()
               for x in (n.get("reviewRequests") or {}).get("nodes", [])}
        return TRIAGE_LABEL in lab or REVIEWER.lower() in req
    def rollup(n):
        c = ((n.get("commits") or {}).get("nodes") or [{}])[0].get("commit") or {}
        return ((c.get("statusCheckRollup") or {}).get("state") or "NONE")
    def mystate(n):
        r = (n.get("reviews") or {}).get("nodes") or []
        return r[0]["state"] if r else None
    open_nums = {n["number"] for n in prs}
    # Universe: our queue plus any open PR we've reviewed.
    uni = [n for n in prs if ours(n) or mystate(n)]
    def state(n):
        """The single most relevant state, first match wins."""
        mine, ci = mystate(n), rollup(n)
        if n.get("isInMergeQueue"):
            return "In the merge queue"
        if mine == "APPROVED":
            return "Approved by us, merge held"
        if mine == "CHANGES_REQUESTED":
            return "Changes requested by us"
        if mine == "COMMENTED":
            return "Our latest review is a comment"
        if n.get("isDraft"):
            return "Draft, not reviewed"
        if n.get("mergeable") == "CONFLICTING":
            return "Merge conflict, not reviewed"
        if ci in ("FAILURE", "ERROR"):
            return "CI failing, not reviewed"
        if ci in ("PENDING", "EXPECTED"):
            return "CI running, not reviewed"
        if ci == "NONE":
            return "No CI run, not reviewed"
        return "Ready for review"
    order = ["In the merge queue", "Approved by us, merge held",
             "Our latest review is a comment", "Changes requested by us",
             "Ready for review", "CI running, not reviewed", "CI failing, not reviewed",
             "No CI run, not reviewed", "Merge conflict, not reviewed", "Draft, not reviewed"]
    from collections import Counter
    cnt = Counter(state(n) for n in uni)
    led = load_ledger()
    def led_count(action, open_only=True):
        return len({e["pr"] for e in led if e.get("action") == action
                    and (not open_only or e.get("pr") in open_nums)})
    out = [f"Our queue: open PRs with a review requested from us, the `{TRIAGE_LABEL}` "
           "label, or a review by us. Each PR counts once, in its first matching state, "
           "so the rows add up to the queue.", "",
           "| State | PRs |", "|---|---:|"]
    out += [f"| {k} | {cnt.get(k, 0)} |" for k in order]
    out += [f"| **In our queue** | **{len(uni)}** |", "",
            "Our actions on open PRs (a PR can have several):", "",
            "| Action | Open PRs |", "|---|---:|"]
    acts = [("Deep-reviewed", "deep_review"), ("`/azp run` posted", "azp_run"),
            ("CI-fail notice", "ci_fail_notify"), ("Conflict ping", "conflict_ping"),
            ("CI infra hold", "ci_infra_hold"), ("CLA-sign ask", "cla_fail_notify"),
            ("Participant ask", "participant_ask")]
    out += [f"| {a} | {led_count(k)} |" for a, k in acts]
    out += ["", f"Merged by us, all time: **{led_count('merge', open_only=False)}**."]
    return "\n".join(out)


def merge_pr(pr, apply, topology_validated=False, not_chassis=None, participant_ok=()):
    """Squash-merge (or rebase for large auditable PRs) after verifying preconditions."""
    d = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json",
                 "title,author,mergeable,reviewDecision,isDraft,statusCheckRollup,"
                 "additions,deletions,headRefName,baseRefName,reviews,comments,labels,"
                 "changedFiles,headRefOid"])
    if not d:
        raise SystemExit(f"PR #{pr} not found")
    # mergeable is lazy: re-poll a few times if UNKNOWN
    tries = 0
    while d.get("mergeable") == "UNKNOWN" and tries < 4:
        tries += 1
        d2 = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json", "mergeable"]) or {}
        d["mergeable"] = d2.get("mergeable", "UNKNOWN")
    ci, _ = ci_state(d.get("statusCheckRollup"))
    ledger = load_ledger()
    # Brad said "approve, don't merge": a merge_hold entry stops every merge path,
    # including the sweep's merge-pending retries.
    if any_action(ledger, pr, "merge_hold"):
        print(f"#{pr}: NOT merging — merge_hold (approve only, on Brad's instruction)")
        return
    miss = []
    if d.get("reviewDecision") != "APPROVED":
        miss.append(f"reviewDecision={d.get('reviewDecision')} (need human APPROVED)")
    if d.get("mergeable") != "MERGEABLE":
        miss.append(f"mergeable={d.get('mergeable')}")
    if ci != "PASS":
        miss.append(f"CI={ci}")
    if d.get("isDraft"):
        miss.append("draft")
    # Required checks the merge queue waits on (EasyCLA, Semgrep). Missing ones keep
    # the PR BLOCKED even with CI green and approvals in place.
    miss += fix_required_checks(pr, d, ledger, apply)
    if any(e["pr"] == pr and e["action"] == "misleading_flag" for e in ledger):
        miss.append("open misleading_flag (not reviewable)")
    # Cross-company (COI) gate: a NextHop-authored PR needs a non-NextHop approval
    author_login = (d.get("author") or {}).get("login", "")
    if is_nexthop(author_login):
        latest = latest_review_states(d.get("reviews"))
        approvers = [w for w, s in latest.items() if s == "APPROVED"]
        cross = [w for w in approvers if not is_nexthop(w)]
        if not cross:
            miss.append(f"NextHop-authored PR ({author_login}) lacks a non-NextHop "
                        f"approval (COI) — run: sweep.py --suggest-reviewers {pr}")
    files = pr_files(pr, d.get("changedFiles"))
    # Rule 11 — chassis PRs: review only, never merge (chassis team's call).
    if not_chassis and apply:
        append_ledger({"pr": pr, "action": "chassis_override", "date": today(),
                       "detail": not_chassis})
    overridden = not_chassis or any(e["pr"] == pr and e["action"] == "chassis_override"
                                    for e in ledger)
    chassis = [] if overridden else is_chassis_pr(d, files)
    if chassis:
        print(f"#{pr}: NOT merging — chassis-team PR (Rule 11: review, never merge): "
              f"{', '.join(chassis[:5])}  (human can clear with --not-chassis '<reason>')")
        if apply and we_approved(d) and not any_action(ledger, pr, "chassis_handoff"):
            append_ledger({"pr": pr, "action": "chassis_handoff", "date": today(),
                           "detail": "approved; merge left to the chassis team"})
        return
    # Rule 11b — SmartSwitch PRs: approve only, never merge (we are not authorized).
    smart = is_smartswitch_pr(d, files)
    if smart:
        print(f"#{pr}: NOT merging — SmartSwitch PR (Rule 11b: approve only, never merge): "
              f"{', '.join(smart[:5])}")
        if apply and we_approved(d) and not any_action(ledger, pr, "smartswitch_handoff"):
            append_ledger({"pr": pr, "action": "smartswitch_handoff", "date": today(),
                           "detail": "approved; merge left to the SmartSwitch maintainers"})
        return
    # Rule 8 precondition 6 — every other human participant must have approved.
    for who in (participant_ok or []):
        if apply:   # HUMAN-ONLY: a person read the late comment and judged it non-blocking
            e = {"pr": pr, "action": "participant_cleared", "date": today(),
                 "detail": f"{who.lower()}: late comment reviewed by human"}
            append_ledger(e); ledger.append(dict(e, ts=e.get("ts") or now_ts()))
        else:
            ledger = list(ledger) + [{"pr": pr, "action": "participant_cleared",
                                      "detail": who.lower(), "ts": now_ts()}]
    pending = unapproved_participants(pr, d, ledger)
    if pending:
        miss.append("participant gate (Rule 8.6): "
                    + ", ".join(f"@{w} ({why})" for w, why in pending))
    # Rule 10 — topology changes need recorded deploy+sanity evidence.
    topo = is_topology_pr(files)
    if topo and not topology_validated:
        miss.append(f"ansible/ files changed ({', '.join(topo[:3])}) — Rule 10 evidence "
                    "required; pass --topology-validated once recorded")
    if miss:
        print(f"#{pr}: NOT merging — preconditions unmet: {'; '.join(miss)}")
        return
    commits = pr_commits(pr)
    total = (d.get("additions", 0) or 0) + (d.get("deletions", 0) or 0)
    rebase = (total > 1000 and len(commits) > 1)
    method = "rebase" if rebase else "squash"
    subject, body = compose_squash_message(d, commits)
    print(f"#{pr}: merge method = {method}  (lines={total}, commits={len(commits)})")
    if rebase:
        print("  large + multi-commit: preserving commits (verify they're independently auditable)")
        print("  each commit keeps its own message + Signed-off-by")
    else:
        print(f"  squash subject: {subject}")
        print("  squash body:\n    " + body.replace("\n", "\n    "))
    if not apply:
        print("  (dry-run — pass --apply to merge)")
        return
    # Use the REST merge endpoint (PUT .../merge), not `gh pr merge` (GraphQL):
    # GraphQL mutations are the first to get throttled/401'd under load, while REST
    # stays available. Retry a few times for transient auth blips.
    # Pin the head we evaluated: GitHub returns 409 if the author pushed since.
    payload = {"merge_method": "rebase" if rebase else "squash", "sha": d["headRefOid"]}
    if not rebase:
        payload["commit_title"] = subject
        payload["commit_message"] = body
    merged = False
    for _ in range(6):
        out = subprocess.run(["gh", "api", "--method", "PUT",
                              f"repos/{REPO}/pulls/{pr}/merge", "--input", "-"],
                             input=json.dumps(payload), capture_output=True, text=True)
        if out.returncode == 0:
            merged = True
            break
        if "401" in out.stderr or "Requires authentication" in out.stderr:
            continue                                    # transient — retry
        if "merge queue" in out.stderr:
            # Branch requires the merge queue: enqueue instead. The queue's own
            # settings pick the method and message; our squash text is not used.
            q = subprocess.run(["gh", "pr", "merge", str(pr), "-R", REPO, "--squash",
                                "--match-head-commit", d["headRefOid"]],
                               capture_output=True, text=True)
            if q.returncode != 0:
                sys.stderr.write(q.stderr); raise SystemExit("enqueue failed")
            # gh enables auto-merge instead of enqueuing when GitHub still reports
            # the PR as BLOCKED (e.g. a required code-owner review). Say which.
            st = gh_json(["pr", "view", str(pr), "-R", REPO, "--json",
                          "mergeStateStatus,autoMergeRequest"]) or {}
            qd = gh_json(["api", "graphql", "-f", "query={repository(owner:\"%s\",name:\"%s\")"
                          "{pullRequest(number:%d){isInMergeQueue}}}" % (*REPO.split("/"), pr)]) or {}
            queued = (((qd.get("data") or {}).get("repository") or {}).get("pullRequest") or {}).get("isInMergeQueue")
            how = ("merge queue (queued)" if queued else
                   f"auto-merge enabled, not queued (mergeStateStatus={st.get('mergeStateStatus')})")
            if not queued:
                # Auto-merge on but not queued = GitHub still sees a gate. Name it.
                d3 = gh_json(["pr", "view", str(pr), "-R", REPO, "--json",
                              "statusCheckRollup"]) or {}
                gaps = required_check_gaps(d3.get("statusCheckRollup"))
                if gaps:
                    how += "; required checks without SUCCESS: " + ", ".join(
                        f"{n}={v}" for n, v in gaps.items())
            append_ledger({"pr": pr, "action": "merge", "date": today(), "sha": d["headRefOid"],
                           "detail": f"{how}: {subject}"})
            print(f"  {'QUEUED' if queued else 'AUTO-MERGE ON, NOT QUEUED'} (#{pr}): {how}. "
                  f"Run --close-issues {pr} once it lands.")
            return
        sys.stderr.write(out.stderr); raise SystemExit("merge failed")
    if not merged:
        print(f"  could not merge #{pr} (transient auth); will retry next sweep (pending-merge guard)")
        return
    append_ledger({"pr": pr, "action": "merge", "date": today(), "detail": f"{method}: {subject}"})
    print(f"  MERGED (#{pr}, {method}).")
    # close-on-merge for linked issues (Rule 6)
    close_issues_for_merged_pr(pr, apply=True)


def suggest_reviewers(pr):
    """List candidate external (non-NextHop) reviewers who recently contributed to
    the paths this PR touches — for the cross-company gate (Rule 8)."""
    d = gh_json(["pr", "view", str(pr), "--repo", REPO,
                 "--json", "files,author,title"]) or {}
    author = (d.get("author") or {}).get("login", "")
    files = [f["path"] for f in (d.get("files") or [])]
    # touched paths: the files themselves + their immediate dirs
    paths = set(files)
    for f in files:
        parts = f.split("/")
        for depth in (3, 2):                          # narrow then broader parent dir
            if len(parts) > depth:
                paths.add("/".join(parts[:depth]))
    print(f"# Suggested cross-company reviewers for #{pr} — {d.get('title','')}")
    print(f"# author: {author} ({affil_of(author)}); touched {len(files)} file(s)\n")
    tally = {}
    for p in sorted(paths):
        commits = gh_json(["api", f"repos/{REPO}/commits?path={p}&per_page=20"]) or []
        for c in commits:
            login = ((c.get("author") or {}) or {}).get("login")
            if login:
                tally[login] = tally.get(login, 0) + 1
    cands = []
    for login, cnt in tally.items():
        if login == author or is_bot(login):
            continue
        a = affil_of(login)
        if is_nexthop(login, a):
            continue
        cands.append((cnt, login, a))
    cands.sort(reverse=True)
    if not cands:
        print("(no non-NextHop recent contributors found in these paths)")
        return
    print(f"{'commits':>7}  {'login':22} {'affiliation':18} write-access?")
    for cnt, login, a in cands[:8]:
        wa = "yes" if has_write_access(login) else "?"
        print(f"{cnt:>7}  {login:22} {a:18} {wa}")
    print("\nRequest a review from one of the above (gh pr edit --add-reviewer <login>) "
          "or tag them in a comment.")


# --- Deep-review brief scaffolder (Rule 4) ------------------------------------
# Pre-fills every mechanically-derivable brief field so a deep review starts from
# fetched facts instead of ~6 hand-run gh queries per PR. The four JUDGMENT fields
# (matches-description, conflict/dup read, recommendation, reviewer notes) are left
# as TODO — those need a human/agent to read the diff. CI-runs-test is a heuristic
# (clearly marked) the reviewer must confirm.

LINKED_ISSUE_RE = re.compile(r'\b(?:fix(?:e[sd])?|close[sd]?|resolve[sd]?)\b[:\s]+#(\d+)', re.I)
BARE_ISSUE_RE = re.compile(r'(?<![\w/])#(\d+)\b')
TEST_FILE_RE = re.compile(r'(^|/)tests?/.*\.py$')
# Markers in added test code that mean the VS/KVM PR gate may NOT actually run the test.
CI_SKIP_MARKERS = [
    ("is_vs_device", "VS early-skip (hardware-only)"),
    ("skip_if_vs", "VS skip"),
    ("pytest.mark.skipif", "skipif gate"),
    ("pytest.mark.skip", "hard skip"),
    ("@pytest.mark.skip", "hard skip"),
    ("conditional_mark", "conditional_mark gate"),
    ("allure", "allure/manual-only"),
    ("pytest.mark.disable_loganalyzer", "(not a skip — note only)"),
]
# Topology markers the default PR gate (t0/t1) typically does NOT cover.
CI_TOPO_MARKERS = ["t2", "dualtor", "m0", "mx", "t0-backend", "t1-backend"]


def _linked_issues(body):
    """(auto_close[list], mentioned[list]) issue numbers parsed from the PR body."""
    body = body or ""
    auto = sorted(set(LINKED_ISSUE_RE.findall(body)), key=int)
    auto_set = set(auto)
    mentioned = sorted({n for n in BARE_ISSUE_RE.findall(body) if n not in auto_set}, key=int)
    return auto, mentioned


def _ci_runs_test_heuristic(pr, files):
    """Scan the diff's ADDED test-code lines for skip/topology markers. Returns
    (verdict, evidence[list]). Heuristic only — the reviewer confirms against the diff."""
    test_files = [f for f in files if TEST_FILE_RE.search(f)]
    if not test_files:
        return ("N-A / Review", ["no tests/*.py changed — infra/doc/fixture PR? confirm manually"])
    out = subprocess.run(["gh", "pr", "diff", str(pr), "--repo", REPO],
                         capture_output=True, text=True)
    diff = out.stdout if out.returncode == 0 else ""
    cur = None
    hard, topo, notes = [], [], []        # hard skip / topology-gate / informational
    for ln in diff.splitlines():
        if ln.startswith("+++ b/"):
            cur = ln[6:]
            continue
        if not ln.startswith("+") or ln.startswith("+++"):
            continue
        add = ln[1:]
        for marker, why in CI_SKIP_MARKERS:
            if marker in add:
                (notes if "not a skip" in why else hard).append(f"{cur}: `{marker}` — {why}")
        for t in CI_TOPO_MARKERS:
            if re.search(rf'topology\([^)]*["\']({re.escape(t)})["\']', add):
                topo.append(f"{cur}: topology `{t}` — confirm the PR gate runs this topology (default is t0/t1)")
    dedup = lambda xs: list(dict.fromkeys(xs))
    hard, topo, notes = dedup(hard), dedup(topo), dedup(notes)
    ev = hard + topo + notes
    if hard:
        return ("No / Partial (RED FLAG — confirm)", ev)
    if topo:
        return ("Partial — topology-gated (confirm)", ev)
    return ("Likely Yes (confirm)", [f"no skip/topology markers in added lines of {len(test_files)} test file(s)"] + notes)


def scaffold_review(pr, peer_files=None):
    """Print a deep-review brief skeleton with all mechanical fields pre-filled."""
    d = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json",
                 "title,author,body,additions,deletions,files,headRefOid,reviews,"
                 "labels,baseRefName,isDraft"]) or {}
    title = d.get("title", "")
    login = (d.get("author") or {}).get("login", "?")
    affil = affil_of(login)
    trust, _ = author_trust(login)
    files = [f["path"] for f in (d.get("files") or [])]
    add, dele = d.get("additions", 0), d.get("deletions", 0)
    sha = d.get("headRefOid", "")
    auto, mentioned = _linked_issues(d.get("body"))

    # review state per author (formal reviews) + inline line-comment threads
    rv_by = {}
    for rv in (d.get("reviews") or []):
        who = (rv.get("author") or {}).get("login", "?")
        rv_by.setdefault(who, []).append(rv.get("state", "?"))
    inline = gh_json(["api", f"repos/{REPO}/pulls/{pr}/comments", "--paginate"]) or []
    inline_h = [c for c in inline if not is_bot((c.get("user") or {}).get("login", ""))]

    verdict, evidence = _ci_runs_test_heuristic(pr, files)

    # conflict/dup signal against the other PRs in this sweep (shared file paths)
    overlap = []
    if peer_files:
        myset = set(files)
        for opr, ofiles in peer_files.items():
            if opr == pr:
                continue
            shared = myset & set(ofiles)
            if shared:
                overlap.append(f"#{opr} ({len(shared)} shared: {sorted(shared)[0]}…)")

    p = print
    p(f"\n<a id=\"pr-{pr}\"></a>")
    p(f"\n### [PR #{pr}](https://github.com/{REPO}/pull/{pr}) — {title}")
    p(f"- **Author / affiliation / trust:** {login} / {affil} / {trust}")
    p(f"- **Type:** _TODO (judgment — Bug fix | Feature | New test suite | mix)_")
    p(f"- **Complexity:** _TODO_ — {len(files)} file(s), +{add}/-{dele}"
      + (f"; draft" if d.get("isDraft") else ""))
    p(f"  - changed files: {files if len(files) <= 12 else files[:12] + ['…(+%d)' % (len(files)-12)]}")
    p(f"- **Description summary:** _TODO (read body)_")
    if rv_by:
        p(f"- **Existing reviews:** " + "; ".join(f"{w} {'/'.join(s)}" for w, s in rv_by.items()))
    else:
        p(f"- **Existing reviews:** none")
    if inline_h:
        p(f"- **Inline threads ({len(inline_h)}) — judge each addressed vs OPEN:**")
        for c in inline_h[:12]:
            who = (c.get("user") or {}).get("login", "?")
            path = c.get("path", "?"); body = " ".join((c.get("body") or "").split())[:120]
            p(f"    - {who} @ {path}:{c.get('line') or c.get('original_line') or '?'} ({c.get('created_at','')[:10]}): {body}")
        if len(inline_h) > 12:
            p(f"    - …(+{len(inline_h)-12} more — see `gh api repos/{REPO}/pulls/{pr}/comments`)")
    else:
        p(f"- **Inline threads:** none (non-bot)")
    p(f"- **Matches description?:** _TODO (read diff vs body)_")
    p(f"- **Conflict likelihood:** " + ("_TODO_ — overlaps: " + ", ".join(overlap) if overlap else "_TODO_ — no file overlap with peer PRs this sweep"))
    p(f"- **Duplication likelihood:** _TODO (none seen / suspected #…)_")
    p(f"- **CI actually runs the test? [HEURISTIC — confirm]:** {verdict}")
    for e in evidence:
        p(f"    - {e}")
    if auto or mentioned:
        p(f"- **Linked issue(s):** " + ", ".join(
            [f"#{n} (auto-close on merge — verify)" for n in auto]
            + [f"#{n} (mentioned — track-only unless it's an issue)" for n in mentioned]))
    else:
        p(f"- **Linked issue(s):** none parsed from body")
    p(f"- **Reviewer notes:** _TODO_")
    p(f"- **Suggested recommendation:** _TODO (Approve | Request changes | Get another opinion | Reject)_")
    p(f"- _head SHA: {sha} — record with_ `./sweep.py --record-review {pr} --review-detail \"<rec>\"`")


def scaffold_eligible():
    """Scaffold a brief for every PR the current plan flags deep_review-eligible."""
    detail = fetch_prs()
    ledger = load_ledger()
    plan = classify_and_plan(detail, ledger)
    elig = [r["pr"] for r in plan if r["action"] == "deep_review"]
    # fetch_prs() doesn't pull file lists; fetch them just for the eligible set so
    # the cross-PR conflict/dup signal is populated.
    peer_files = {}
    for pr in elig:
        fd = gh_json(["pr", "view", str(pr), "--repo", REPO, "--json", "files"]) or {}
        peer_files[pr] = [f["path"] for f in (fd.get("files") or [])]
    print(f"# Deep-review scaffolds — {len(elig)} eligible PR(s): {elig}")
    for pr in elig:
        scaffold_review(pr, peer_files)


COMMIT_MSG_NOTICE = (
    "Heads-up on commit-message hygiene: please make sure each commit has a "
    "clear, descriptive message and a `Signed-off-by: Full Name <email>` trailer "
    "(the DCO check requires the sign-off). On merge we squash and **prefer your "
    "commit message** as the permanent record, so a meaningful message helps "
    "everyone later. Please also avoid `Co-authored-by` lines. Fixing this now "
    "(a quick interactive rebase / amend) keeps things moving — thanks!")


def commit_hygiene_issues(commits, dco):
    """Return specific problems with a PR's commit messages, or [].
    Sign-off compliance comes from the repo's DCO check (authoritative), NOT from
    parsing commit bodies (gh under-reports trailers; merge commits lack signoff)."""
    problems = []
    weak = [c.get("messageHeadline", "") for c in commits
            if WEAK_MSG.match((c.get("messageHeadline") or "").strip())]
    if weak:
        problems.append(f"non-descriptive commit subject(s): {weak}")
    if dco == "FAILURE":
        problems.append("DCO check failing (missing/invalid Signed-off-by)")
    return problems


def commit_hygiene_sweep(pr_list, ledger, apply):
    """Per-sweep (Rule 9): post a one-time commit-message policy notice to PRs with
    weak/missing-signoff commit messages, so the author can fix it BEFORE merge."""
    posted = 0
    for d in pr_list:
        pr = d["number"]
        if any(e["pr"] == pr and e["action"] == "commit_msg_notice" for e in ledger):
            continue                                   # already notified (idempotent)
        problems = commit_hygiene_issues(pr_commits(pr), dco_status(d.get("statusCheckRollup")))
        if not problems:
            continue
        if not apply:
            print(f"  WOULD commit_msg_notice #{pr}: {'; '.join(problems)}")
            continue
        url = post_comment(pr, COMMIT_MSG_NOTICE)
        if url:
            append_ledger({"pr": pr, "action": "commit_msg_notice", "date": today(), "detail": url})
            posted += 1
            print(f"  DID  commit_msg_notice #{pr}: {url}")
    return posted


def report_commit_hygiene():
    """Flag PRs whose commit messages are weak or missing Signed-off-by (Rule 9)."""
    lst = gh_json(["pr", "list", "--repo", REPO, "--search",
                   f"review-requested:{REVIEWER}", "--state", "open",
                   "--json", "number,author,statusCheckRollup", "--limit", "200"]) or []
    print(f"# Commit-message hygiene — {REPO} (Rule 9)\n")
    for d in sorted(lst, key=lambda x: -x["number"]):
        problems = commit_hygiene_issues(pr_commits(d["number"]), dco_status(d.get("statusCheckRollup")))
        if problems:
            print(f"#{d['number']} ({(d.get('author') or {}).get('login','?')}) — {'; '.join(problems)}")


def report_issue_linkage():
    """Print, per PR, linked issues and which need a MANUAL close on merge."""
    detail = fetch_prs()
    print(f"# Issue linkage — {REPO} (Rule 6)\n")
    any_manual = False
    for d in sorted(detail, key=lambda x: -x["number"]):
        refs = extract_issue_refs(d.get("body"), d.get("title"))
        if not refs:
            continue
        default = (d.get("baseRefName") in ("master", "main"))
        cands, autos, notes = close_candidates(refs, merged_to_default=default)
        if not (cands or autos or notes):
            continue
        print(f"#{d['number']} {d['title'][:60]}")
        if autos:
            print(f"   auto-close on merge: {', '.join(autos)}")
        if cands:
            any_manual = True
            print(f"   ** MANUAL close on merge: {', '.join(cands)}")
        if notes:
            print(f"   refs (not issues / track-only): {', '.join(notes)}")
    if not any_manual:
        print("\nNo manual-close candidates among open PRs.")


def close_issues_for_merged_pr(pr, apply):
    """For a merged PR, close its manual-close issue candidates and log issue_close."""
    d = gh_json(["pr", "view", str(pr), "--repo", REPO,
                 "--json", "title,body,baseRefName,state,mergedAt"])
    if not d:
        raise SystemExit(f"PR #{pr} not found")
    if not d.get("mergedAt"):
        raise SystemExit(f"PR #{pr} is not merged ({d.get('state')}); refusing to close issues")
    d["labels"] = (gh_json(["pr", "view", str(pr), "--repo", REPO,
                            "--json", "labels"]) or {}).get("labels") or []
    if is_chassis_pr(d, pr_files(pr)):
        print(f"#{pr}: chassis-team PR — leaving its linked issues to the chassis team (Rule 11)")
        return
    refs = extract_issue_refs(d.get("body"), d.get("title"))
    default = (d.get("baseRefName") in ("master", "main"))
    cands, autos, notes = close_candidates(refs, merged_to_default=default)
    ledger = load_ledger()
    print(f"#{pr} merged. auto-close: {autos or 'none'} | manual: {cands or 'none'}"
          f"{' | track-only: ' + ', '.join(notes) if notes else ''}")
    for c in cands:
        ref = c.split()[0]                       # "owner/repo#num [state] (reason)"
        if any(e["pr"] == pr and e["action"] == "issue_close" and e.get("detail", "").startswith(ref)
               for e in ledger):
            print(f"   already closed {ref}; skip")
            continue
        repo, num = ref.rsplit("#", 1)
        msg = f"Resolved by {REPO}#{pr} (merged)."
        if not apply:
            print(f"   WOULD close {ref}: {msg}")
            continue
        out = subprocess.run(["gh", "issue", "close", num, "--repo", repo, "-c", msg],
                             capture_output=True, text=True)
        if out.returncode == 0:
            append_ledger({"pr": pr, "action": "issue_close", "date": today(), "detail": ref})
            print(f"   closed {ref}")
        else:
            sys.stderr.write(out.stderr)


TICKLER_DAYS = 14
HANDOFF = {"conflict_ping", "azp_run", "ci_fail_notify", "changes_requested",
           "evidence_request", "opinion_request", "escalate", "tickler",
           "participant_ask"}
# Only *subjective asks the author must act on* are tickled. conflict_ping and
# ci_fail_notify are deliberately EXCLUDED: they carry per-episode idempotency
# (Rule 1 "never auto-re-ping" a conflict — escalate to the human instead; Rule 5
# "one notify per failing episode"), so a "still conflicting / still failing"
# reminder would be exactly the duplicate nudge the policy forbids. Conflicts
# surface to the human via `escalate`; CI failures re-notify only on a newer run.
TICKLE = {"changes_requested", "evidence_request", "opinion_request"}

TICKLER_MSG = {
    "conflict_ping": "Following up — this PR still has merge conflicts. Could you rebase and resolve them so we can review? Thanks!",
    "ci_fail_notify": "Following up — CI is still failing here. Could you take a look at the latest run? Happy to proceed once it's green.",
    "changes_requested": "Following up on the requested changes — any update? Glad to re-review once they're addressed.",
    "evidence_request": "Following up — could you share evidence of a passing run on real hardware (this isn't covered by the VS CI)? Then we can proceed.",
    "opinion_request": "Friendly ping — when you have a moment, your review here would help us move this PR forward. Thanks!",
}


_repo_labels = None


def branch_requests(d):
    """Branch tokens with an open 'Request for <branch> branch' label on the PR."""
    reqs = []
    for lab in (d.get("labels") or []):
        m = re.match(r"Request for (.+?) [Bb]ranch$", lab.get("name", ""))
        if m:
            reqs.append(m.group(1))
    return reqs


def we_approved(d):
    """True if our reviewer's latest review on the PR is APPROVED."""
    latest = None
    for rv in (d.get("reviews") or []):
        if (rv.get("author") or {}).get("login") == REVIEWER:
            latest = rv.get("state")
    return latest == "APPROVED"


def latest_action(pr, ledger):
    acts = [e for e in ledger if e["pr"] == pr]
    # Same timestamp (deep_review + its hand-off are logged together): the later line wins.
    return max(enumerate(acts), key=lambda ie: (entry_ts(ie[1]), ie[0]))[1] if acts else None


BOTS = {"mssonicbld", "azure-pipelines", "github-actions",
        "github-advanced-security", "coderabbitai", "dependabot", "mssonicbld[bot]",
        # GraphQL drops the [bot] suffix; REST reports Copilot inline comments as "Copilot".
        "copilot", "copilot-pull-request-reviewer", "copilot-swe-agent",
        "microsoft-github-policy-service", "linux-foundation-easycla", "codecov",
        "azure-pipelines-wrapper", "renovate"}


def is_bot(login):
    """True for automation/self accounts that shouldn't count as a human response."""
    if not login:
        return True
    login = login.lower()
    # GraphQL reports GitHub App authors as "app/<name>" (e.g. app/renovate).
    return login.endswith("[bot]") or login.startswith("app/") or login in BOTS


def human_response_since(d, ts):
    """Latest genuine human response after `ts` — a non-self, non-bot issue comment
    or review submission. Returns (login, kind, when) or None.

    This replaces the old `updatedAt > ts` proxy, which counted our OWN comments,
    the `/azp run` we posted, and the CI bot's status updates as "responses" — a
    flood of false positives (30 flagged when only ~2 were real). We read the actual
    timeline instead. (Known gap: an inline line-comment added *outside* a formal
    review submission lives only in the pulls/N/comments API, not in `comments`/
    `reviews` here; those are rare and surface on the next sweep via updatedAt drift.)"""
    if not ts:
        return None
    # Legacy date-only ledger entries become a midnight sentinel via entry_ts(); we
    # can't order a SAME-day comment against an unknown-time action, so for those we
    # require a strictly-later day. Real (HH:MM:SS) timestamps compare exactly.
    imprecise = ts.endswith("T00:00:00Z")
    best = None
    def consider(login, kind, when):
        nonlocal best
        if not (login and login != REVIEWER and not is_bot(login) and when):
            return
        after = (when[:10] > ts[:10]) if imprecise else (when > ts)
        if after and (best is None or when > best[2]):
            best = (login, kind, when)
    for c in (d.get("comments") or []):
        consider((c.get("author") or {}).get("login", ""), "comment", c.get("createdAt", "") or "")
    for rv in (d.get("reviews") or []):
        consider((rv.get("author") or {}).get("login", ""),
                 "review:" + (rv.get("state") or "?"), rv.get("submittedAt", "") or "")
    return best


def responded_since(d, ts):
    """Bool wrapper: did a non-self, non-bot human respond after our hand-off `ts`?"""
    return human_response_since(d, ts) is not None


def author_pushed_since(d, ts):
    """True if the PR head advanced (author pushed a commit) after `ts`. A push is
    activity — the author is working the PR — so we must not tickle it as 'gone
    quiet'. Comment/review detection (human_response_since) misses this because a
    rebase/fix leaves no comment. Same imprecise-day rule as human_response_since
    for legacy date-only ledger timestamps."""
    if not ts:
        return False
    imprecise = ts.endswith("T00:00:00Z")
    for c in (d.get("commits") or []):
        when = c.get("committedDate", "") or ""
        if not when:
            continue
        if (when[:10] > ts[:10]) if imprecise else (when > ts):
            return True
    return False


def needs_our_action(d, ledger):
    """Findings-inclusion (§10): a PR belongs in review-findings.md iff we've
    deep-reviewed it, haven't approved it, and either we haven't acted since the
    review OR the author/reviewer has responded since our hand-off."""
    pr = d["number"]
    if we_approved(d):
        # Approved but still open = merge-pending (Rule 8): stays visible with its
        # blockers until the gates clear, except chassis PRs handed to their team.
        return not any_action(ledger, pr, "chassis_handoff")
    if not any(e["pr"] == pr and e["action"] == "deep_review" for e in ledger):
        return False                                    # not yet reviewed -> not in findings
    last = latest_action(pr, ledger)
    if last is None or last["action"] == "deep_review":
        return True                                     # reviewed, pending our decision
    if last["action"] in HANDOFF:
        return responded_since(d, entry_ts(last))       # back to us only if they responded
    return False


def tickler_pass(detail, ledger, apply):
    """Send a 2-week reminder on hand-offs still waiting (no response since), so
    requests to authors / recruited reviewers don't stall silently. Re-fires every
    TICKLER_DAYS until they respond. Measures the clock from the latest of the
    original ask and any prior tickler (so our own reminders don't count as a reply)."""
    today_d = datetime.date.today()
    for d in detail:
        pr = d["number"]
        acts = [e for e in ledger if e["pr"] == pr]
        asks = [e for e in acts if e["action"] in TICKLE]
        if not asks:
            continue
        ask = max(asks, key=entry_ts)
        ticks = [e for e in acts if e["action"] == "tickler"]
        last_touch = max([entry_ts(ask)] + [entry_ts(t) for t in ticks])
        if responded_since(d, last_touch) or author_pushed_since(d, last_touch):
            continue                                    # author responded or pushed -> re-evaluate, no tickle
        age = (today_d - datetime.date.fromisoformat(last_touch[:10])).days
        if age < TICKLER_DAYS:
            continue
        body = TICKLER_MSG[ask["action"]]
        if not apply:
            print(f"  WOULD tickler #{pr} (re {ask['action']}, {age}d waiting): {body[:50]}")
            continue
        url = post_comment(pr, body)
        if url:
            append_ledger({"pr": pr, "action": "tickler", "date": today(),
                           "detail": f"re:{ask['action']} {url}"})
            print(f"  DID  tickler #{pr} (re {ask['action']}, {age}d): {url}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="post comments + update ledger")
    ap.add_argument("--record-review", type=int, metavar="PR",
                    help="append a deep_review ledger entry for PR (after a review is done)")
    ap.add_argument("--review-detail", default="", help="detail string for --record-review")
    ap.add_argument("--issues", action="store_true",
                    help="report issue linkage + manual-close-on-merge candidates (uses API)")
    ap.add_argument("--cla-notify", type=int, nargs="*", metavar="PR",
                    help="required-check hygiene (given PRs, or the whole review queue; never outside it): CLA-sign ask, /easycla, "
                         "rebase ask for a required check that never ran")
    ap.add_argument("--close-issues", type=int, metavar="PR",
                    help="after MERGE: close the manual-close issue candidates for PR + log issue_close")
    ap.add_argument("--merge", type=int, metavar="PR",
                    help="squash-merge (rebase if large+auditable) PR after checking preconditions (Rule 8)")
    ap.add_argument("--participant-ok", metavar="LOGIN", action="append",
                    help="with --merge: HUMAN-ONLY — clear a participant's post-approval comment (Rule 8.6); logged")
    ap.add_argument("--not-chassis", metavar="REASON",
                    help="with --merge: HUMAN-ONLY override of a false-positive chassis flag (Rule 11); logged")
    ap.add_argument("--topology-validated", action="store_true",
                    help="with --merge: Rule 10 deploy+sanity evidence for a topology PR is recorded")
    ap.add_argument("--commits", action="store_true",
                    help="report commit-message hygiene across the queue (Rule 9)")
    ap.add_argument("--suggest-reviewers", type=int, metavar="PR",
                    help="list candidate non-NextHop reviewers for a NextHop PR (Rule 8 cross-company gate)")
    ap.add_argument("--trust", metavar="LOGIN",
                    help="compute an author's trust level (merge history + top-20 company)")
    ap.add_argument("--stats", action="store_true",
                    help="print the statistics table for review-findings.md (live + ledger)")
    ap.add_argument("--render-findings", action="store_true",
                    help="regenerate review-findings.md from data/decisions.json, data/escalations.json, the ledger and GitHub")
    ap.add_argument("--record-decision", nargs=2, metavar=("PR", "JSON"),
                    help="record a review's decision.json in data/decisions.json (the page's only judgment input)")
    ap.add_argument("--findings-list", action="store_true",
                    help="list PRs that currently belong in review-findings.md (awaiting our action)")
    ap.add_argument("--branch-eval", type=int, metavar="PR",
                    help="list a PR's backport branch requests (info only — never label; release managers own them, Rule 8)")
    ap.add_argument("--scaffold-review", type=int, metavar="PR",
                    help="print a deep-review brief skeleton for PR with all mechanical fields pre-filled (Rule 4)")
    ap.add_argument("--scaffold-eligible", action="store_true",
                    help="scaffold a brief for every deep_review-eligible PR in the current plan")
    args = ap.parse_args()

    if args.scaffold_eligible:
        scaffold_eligible()
        return
    if args.scaffold_review:
        scaffold_review(args.scaffold_review)
        return
    if args.branch_eval:
        d = gh_json(["pr", "view", str(args.branch_eval), "--repo", REPO, "--json", "labels,baseRefName"]) or {}
        reqs = branch_requests(d)
        print(f"#{args.branch_eval} (base {d.get('baseRefName')}) — backport branch requests:")
        if not reqs:
            print("  (none)")
        for tok in reqs:
            print(f"  {tok}: requested — check applicability for the approval-summary note only")
        print("  NEVER add/remove Approved/Reject/Request branch labels — release managers own them (Rule 8).")
        return
    if args.stats:
        print(stats_table())
        return
    if args.render_findings or args.record_decision:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import render_findings
        if args.record_decision:
            render_findings.record_decision(*args.record_decision)
        else:
            render_findings.render()
        return
    if args.findings_list:
        ledger = load_ledger()
        detail = fetch_prs()
        inc = [d["number"] for d in detail if needs_our_action(d, ledger)]
        print("PRs to include in review-findings.md (awaiting our action):")
        print(sorted(inc))
        return

    if args.trust:
        level, d = author_trust(args.trust)
        print(f"{args.trust}: TRUST={level}  (merged PRs={d['merged_prs']}, "
              f"affiliation={d['affiliation']}, top-company(score>1500)={d['top_company']}"
              f"{' rank #'+str(d['company_rank']) if d['company_rank'] else ''})")
        return

    if args.merge:
        merge_pr(args.merge, args.apply, topology_validated=args.topology_validated,
                 not_chassis=args.not_chassis, participant_ok=args.participant_ok)
        return
    if args.suggest_reviewers:
        suggest_reviewers(args.suggest_reviewers)
        return
    if args.commits:
        report_commit_hygiene()
        return
    if args.cla_notify is not None:
        cla_sweep(args.cla_notify, args.apply)
        return
    if args.close_issues:
        close_issues_for_merged_pr(args.close_issues, args.apply)
        return
    if args.issues:
        report_issue_linkage()
        return
    if args.record_review:
        # Capture the head SHA so re-review eligibility is per-commit: a later push
        # (new SHA) correctly re-flags the PR for deep review. Without this, a
        # SHA-less entry matches ANY sha and would suppress all future re-reviews.
        hd = gh_json(["pr", "view", str(args.record_review), "--repo", REPO,
                      "--json", "headRefOid"]) or {}
        entry = {"pr": args.record_review, "action": "deep_review",
                 "date": today(), "detail": args.review_detail}
        if hd.get("headRefOid"):
            entry["sha"] = hd["headRefOid"]
        append_ledger(entry)
        print(f"recorded deep_review for #{args.record_review} (sha {entry.get('sha','?')[:12]})")
        return

    ledger = load_ledger()
    detail = fetch_prs()
    plan = classify_and_plan(detail, ledger)

    print(f"# Sweep {today()} — {REPO} — reviewer:{REVIEWER} — {len(plan)} PRs "
          f"({'APPLY' if args.apply else 'DRY-RUN'})\n")
    from collections import Counter
    c = Counter(r["action"] for r in plan)
    print("plan:", dict(c), "\n")
    for r in sorted(plan, key=lambda x: x["action"] or ""):
        if r["action"] not in ("none", None):
            print(f"  [{r['action']:14}] #{r['pr']:5} {r['merge']:11} CI={r['ci']:7} "
                  f"last={r['last_ci'] or '—':10} — {r['reason']}")
    print()
    execute(plan, args.apply)
    if args.apply:
        # The page's escalation rows are the sweep's current escalate set (§10).
        import render_findings
        render_findings.save_escalations([r for r in plan if r["action"] == "escalate"])

    # Rule 9: commit-message hygiene runs as part of the sweep (NOT at merge), so
    # the author gets a chance to fix it before the PR is ready to merge.
    print("\ncommit-message hygiene (Rule 9):")
    commit_hygiene_sweep(detail, ledger, args.apply)

    # Tickler: 2-week reminders on hand-offs still waiting (no response since).
    print("\ntickler reminders (2-week, still-waiting hand-offs):")
    tickler_pass(detail, ledger, args.apply)

    # Re-evaluation: PRs where a genuine human (non-self, non-bot) responded after
    # our hand-off are back in our court. Annotated with who/what/when + our last
    # action, so the human knows WHY each is flagged (no bare number dump, no
    # updatedAt false-positive flood).
    reeval = []
    for d in detail:
        la = latest_action(d["number"], ledger)
        if not la or la["action"] not in HANDOFF:
            continue
        resp = human_response_since(d, entry_ts(la))
        if resp:
            reeval.append((d["number"], la["action"], resp))
    if reeval:
        print("\nre-evaluate (genuine human response since our hand-off):")
        for pr, last_act, (who, kind, when) in sorted(reeval):
            print(f"  #{pr:5} (after our {last_act}) — {who} {kind} @ {when[:16]}")

    # Rule 8 'approve => merge': any PR we've approved that is STILL OPEN is a pending
    # merge (a held/missed merge). Attempt it every sweep so we never miss one.
    pending_merge = [d["number"] for d in detail if we_approved(d)]
    if pending_merge:
        print(f"\napproved but still open (pending merge — attempting per Rule 8): {sorted(pending_merge)}")
        for n in sorted(pending_merge):
            try:
                merge_pr(n, args.apply)
            except SystemExit as e:     # one failing PR must not stop the others
                print(f"  #{n}: merge attempt aborted: {e}")

    if not args.apply:
        print("\n(dry-run — pass --apply to post comments/ticklers/merges)")

    print("\nThe full per-PR state is in actions.jsonl (system of record). The human "
          "doc is review-findings.md (regenerated separately — only PRs awaiting our action).")


if __name__ == "__main__":
    main()
