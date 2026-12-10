# Author affiliation & trust (§8, §8.1)

Part of the review-tracking policy — see [POLICY.md](../POLICY.md) for scope, definitions and the index.

## 8. Author-affiliation resolution
Resolve in this order; mark **"unknown"** (never guess) if none apply:
1. **SII author→org map** (community-maintained, but **manually/annually updated —
   so stale for newer authors**): `sonic-net/sonic-tsc` → `sii_author_map/author.csv`
   (`login,name,org`; `null` = unknown). Cached at `data/author_org_map.csv`; refresh:
   `gh api repos/sonic-net/sonic-tsc/contents/sii_author_map/author.csv --jq .content | base64 -d > data/author_org_map.csv`.
2. GitHub profile `company` field.
3. **Email-domain → org** — the key fallback for authors absent from the map. Map
   a corporate **commit or profile email** domain to an org (e.g. `@nvidia.com`→Nvidia,
   `@sub.cisco.com`→Cisco via parent domain); skip `users.noreply`/personal domains.
   The review/merge flows have commit-author emails available and should prefer them.
4. Login-suffix convention: `-nexthop`→NextHop, `-arista`→Arista, `-cisco`→Cisco,
   `-nv`/`-nvidia`→NVIDIA, `-ms`/`-msft`/`-microsoft`→Microsoft, `-nokia`→Nokia,
   `[Marvell]`/`-marvell`→Marvell, etc.
5. Org membership.

### Org-name canonicalization & dedup
Org strings are inconsistent across sources ("Dell" vs "Dell Technologies",
"NVIDIA"/"Nvidia Networking"/"Mellanox", "Keysight Technologies Inc"). Reconcile
**logically first, then with a small curated map**:
- **Logical:** lowercase, strip punctuation, drop legal/suffix tokens (`Inc`,
  `Ltd`, `Technologies`, `Corp`, …). This collapses "Dell Technologies"→`dell`,
  "Keysight Technologies Inc"→`keysight`, "Microsoft Corporation"→`microsoft`.
- **Curated alias map** for what logic can't derive: `Mellanox→Nvidia`,
  `Alphabet→Google`, `MSFT→Microsoft`, etc.
- When loading `sii_org_predict.csv`, **aggregate scores by canonical name** (max),
  so duplicate rows like "Dell" (62) and "Dell Technologies" (3074) merge into one
  `dell` entry at the higher score.
- Maps live in the editable `data/org_normalization.json` (legal suffixes, aliases,
  email domains) — update there, not in code.

The map still doesn't cover everyone (NextHop authors, brand-new logins) — those
fall through to email-domain / suffix, else `unknown`.

## 8.1 Author trust (review-scrutiny weighting)
A per-author trust level that modulates **how much scrutiny** a PR gets — it is an
input to the recommendation, never an override of a hard gate.

- **Five levels:** **Expert · High · Medium · Low · Unproven.**
- **Primary signal — merged-PR history in the repo** (`sweep.py --trust <login>`
  counts the author's merged PRs):
  - **Expert** ≥ 50 · **High** ≥ 25 · **Medium** ≥ 8 · **Low** ≥ 1 · **Unproven** 0.
  - History is primary on purpose: a prolific contributor with an unresolved
    company (e.g. 55 merged PRs, affiliation "unknown") is still Expert, and a
    first-PR author **is Unproven even at a top company**.
- **Secondary signal — major contributor company** (one-level bump, **capped at
  High**): if the author's affiliation has an `sii_org_predict.csv` score
  **> 1500** (`data/sii_org_predict.csv`, **excluding "Others"** — currently the
  ~12 orgs Microsoft, Nvidia, Google, Arista, Cisco, Nexthop, Broadcom, Nokia,
  Marvell, Dell Technologies, Micas, Alibaba), bump one level — Low→Medium,
  Medium→High. **Expert is individual-only and is NEVER granted by company** — the
  bump tops out at High; reaching Expert requires the ≥50-merged history on its
  own. **Unproven is never bumped.** (So 31 merged at a major company = High, not
  Expert; 53 merged anywhere = Expert; a Keysight/Juniper author — score < 1500 —
  gets no bump and must earn each level on history.)
- **How it's used:**
  - **Expert / High trust** → lighter touch; on low-risk or vendor-own-hardware
    changes with no red flags, comfortable to approve.
  - **Unproven / Low** → more scrutiny; read the diff carefully, and for changes
    CI doesn't validate, lean toward requiring a hardware pass / second opinion
    even for smaller diffs.
- **Never overrides hard gates.** Trust does NOT waive: CI-coverage for shared
  infra (a high-trust author's non-CI-validated *shared* change still needs a real
  hardware pass), the cross-company COI gate, a `misleading_flag`, or DCO. It only
  shifts how skeptically we read things that are otherwise in-bounds.
