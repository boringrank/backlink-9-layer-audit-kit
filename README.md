# Backlink 9-Layer Audit Kit (by BoringRank)

> **Open-source 9-layer backlink qualification model, zero-dependency logged-out HTML backlink & `noindex` verifier CLI, and empirical audit benchmark from 29 live websites + 1,950+ directories.**

![29-Site Portfolio Real Backlink Audit](https://raw.githubusercontent.com/boringrank/.github/main/assets/boringrank-29sites-case-study-en.png)

- **Interactive Live Workspace Demo (No Signup):** [https://boringrank.com/app/setup?demo=foldcheck&lang=en](https://boringrank.com/app/setup?demo=foldcheck&lang=en)
- **BoringRank SEO Agent (`/agent`):** [https://boringrank.com/agent?lang=en](https://boringrank.com/agent?lang=en)

---

## 1. Empirical Benchmark (Real Production Data, Zero Fabricated Numbers)

### A. 29-Site Live Portfolio Backlink Audit (Nov 27, 2026 -> Dec 4, 2026)
Across our own portfolio of **29 production web properties**, we audited **403 submitted backlink records** logged-out (167 unique URLs across 67 target domains):

| Metric | Before (Nov 27, 2026 Audit) | After 9-Layer Screening + Auto Re-Check (Dec 4, 2026) |
|---|---|---|
| Tracked Records Audited | 403 | 363 |
| Verified Live (`HTTP 200` + real `<a>`) | **49 (12.2%)** | **142 (39.1%)** |
| Verified True `dofollow` | — (7 mislabeled as dofollow) | **43 verified** (`noopener`/`noreferrer`) |
| Dead / Unreachable (`404`/`405`/`403`/`400`) | 16 | Auto-flagged as `Lost` on 1/7/14/30d schedule |
| Toxic / PBN / Duplicate Submissions | 0 | 0 |

### B. Global Directory & Indexability Audit (Dec 2026)
- **1,950+ free startup & SaaS directories audited logged-out**: **43.1%** failed basic link verification (broken forms, hidden `noindex`, undisclosed paywalls, or forced footer badge traps).
- **10,300+ websites crawled**: **70 live sites** carried silent `noindex` directives blocking Google Search and AI answer engines (AEO).

### C. Live Interactive Demo Reference (`foldcheck.com`)
Inspect the full real-time workspace at [boringrank.com/app/setup?demo=foldcheck&lang=en](https://boringrank.com/app/setup?demo=foldcheck&lang=en):
- **DR 41 · 142 verified live backlinks** (112 dofollow across 7 tracked keyword groups)
- **2,077-directory live catalog** screened across 9 qualification dimensions
- **GSC 28-day performance**: `3,842 clicks` · `74K impressions` · `5.17% CTR` · `avg pos 9.4` (`website fold test tool #1.4`, `iphone duo simulator #2.3`, `foldable website test #3.1`)

![BoringRank Live Workspace](https://raw.githubusercontent.com/boringrank/.github/main/assets/boringrank-app-demo-live.png)

![BoringRank Agent](https://raw.githubusercontent.com/boringrank/.github/main/assets/boringrank-agent-live.png)

---

## 2. Open-Source 9-Layer Backlink Qualification Model

See [`9-layer-scoring-rubric.json`](./9-layer-scoring-rubric.json) for the machine-readable schema:
1. **HTTP Reachability** — Logged-out `HTTP 200` (rejects 403/404/405/5xx)
2. **Crawlability & Indexability** — Zero `noindex` meta tags or `X-Robots-Tag: noindex` headers
3. **Real HTML Anchor Verification** — Actual `<a href>` element in raw HTML (not JS-only or unlinked plain text)
4. **Link Attribution Integrity** — Exact `rel` parsing (`dofollow` vs `nofollow` / `ugc` / `sponsored`)
5. **Domain Authority & Age** — DR / OpenPageRank + domain age filtering
6. **Organic Traffic & Neighborhood Hygiene** — Filters out spam/casino/PBN neighborhoods
7. **Placement Depth & Anchor Fit** — Home vs. Deep-link support + Brand/Exact anchor balance
8. **Submission Friction & Policy Compliance** — Free white-hat eligibility, zero forced reciprocal footer badges, Fill-then-Pause for human checkpoints
9. **Long-Term Retention & Traffic Attribution** — Scheduled **1 / 7 / 14 / 30-day** retention checks tied to GSC 28-day clicks and ranking deltas

---

## 3. Zero-Dependency Logged-Out Backlink Verifier CLI

Run our open-source Python verifier locally (Python 3.9+, zero third-party packages required):

```bash
python3 verify_backlinks.py --domain boringrank.com --url https://boringrank.gumroad.com/ https://yesaas.com/website/boringrank.com
```

Outputs JSON with `http_status`, `noindex`, `live_links`, exact `anchor_text`, and `rel` (`dofollow` vs `nofollow`) for every URL.

---

## License
MIT License — Copyright (c) 2026 BoringRank (`https://boringrank.com`)
