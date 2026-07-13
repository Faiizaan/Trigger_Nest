# Month 6 Tracker

Branch: `month6`  
Package target: `0.6.0`

## Goals

| # | Deliverable | Status |
|---|-------------|--------|
| 1 | Visa evidence pack folder | ✅ `evidence-pack/` |
| 2 | Final benchmark report pack | ✅ `bench/reports/BENCHMARK_REPORT_V1.md` |
| 3 | Whitepaper v1 (8–12 pages) | ✅ `docs/whitepaper-v1.md` |
| 4 | Blog #3 / #4 full drafts | ✅ `blog/03-…`, `blog/04-…` |
| 5 | Blog #5 draft + Sigma bridge v0 | ✅ `bridge/` + `blog/05-…` |
| 6 | Recommender briefs + talk submission pack | ✅ `evidence-pack/` + `talks/` |
| 7 | Extra labs | Skipped (12 labs already meet v1 target) |

## Commands

```powershell
pip install -e ".[dev]"
pytest -q
tn-bench report
tn-bridge scenario lab/repo-01-unicode-stego -o bridge/examples
```

## Honest limits

- Blogs are **drafts in-repo** — publishing to Medium/Hashnode is a manual step
- Letters require humans to send/sign
- Sigma rules are **starter detections**, not production-tuned SOC content
- No live multi-IDE agent fleet in this release
