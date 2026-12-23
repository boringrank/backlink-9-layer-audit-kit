# Backlink 9-Layer Audit Kit (by BoringRank)

> Open-source scoring rubric and dependency-free CLI for checking public HTML, outbound links and `noindex` directives.

- **Interactive Live Workspace Demo (No Signup):** [https://boringrank.com/app/setup?demo=foldcheck&lang=en](https://boringrank.com/app/setup?demo=foldcheck&lang=en)
- **BoringRank SEO Agent (`/agent`):** [https://boringrank.com/agent?lang=en](https://boringrank.com/agent?lang=en)

---

## 1. Backlink verification study

On December 4, 2026, BoringRank checked **363 source URL and target site pairs** while signed out. We found a matching link in **131 checks** (90 classified as dofollow and 41 as nofollow). In 207 checks the page loaded without a matching link in the returned HTML. The other 25 checks returned errors or failed.

Those 363 checks included **142 records previously marked live**. We found the link again in 125 cases. In 13 cases the page loaded but the link was missing from the HTML. Two pages returned 404 and two checks were inconclusive. JavaScript and redirects can affect the result, so a missing match needs a browser check.

[Read the study and counting rules](https://boringrank.com/cases) · [Check a public listing](https://boringrank.com/backlink-check)

These results describe one sample on one date. They do not measure a 30-day retention rate, search index coverage or a ranking improvement.

### Workspace example

*The FoldCheck workspace shows example data for the walkthrough.*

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
