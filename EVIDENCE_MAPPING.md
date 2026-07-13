# TriggerNest — UK Global Talent Visa Evidence Mapping

**Track:** Exceptional Promise (Digital Technology)  
**Last updated:** July 2026  
**Repo:** https://github.com/Faiizaan/Trigger_Nest

Use this sheet to build toward the evidence pack — not after the fact. Map each public output to **MC** (mandatory) and optional criteria **OC1–OC4**.

## Criteria snapshot

| Code | What assessors look for | TriggerNest angle |
|------|-------------------------|-------------------|
| **MC2** | Recognition as a potential leader (last 5 years) | Expert letters + community traction referencing this work |
| **OC1** | Innovation | First unified practitioner lab + benchmark for repo-config dormant IDE attacks |
| **OC2** | Recognition beyond the job | Blog series, talks, OWASP/community engagement |
| **OC3** | Significant technical contribution | Open-source repo with adoption metrics |
| **OC4** | (Optional) Academic / exceptional contribution | Short whitepaper + supervisor or London expert endorsement |

## Evidence item map (target pack)

| # | Evidence item | Status | Primary criteria | Notes / metrics to capture |
|---|---------------|--------|------------------|----------------------------|
| 1 | Public GitHub repo (TriggerNest) | ✅ Live | OC1, OC3 | Stars, forks, clones, issues, PRs from others |
| 2 | THREAT_MODEL.md + OWASP B1–B4 mapping | ✅ In repo | OC1, OC3 | Cite in blogs and letters |
| 3 | Scanner MVP (`tn-scan`) | ✅ Public MVP (JSON + CI docs) | OC1, OC3 | See SCANNER.md |
| 4 | Lab scenarios (repo-01–15) | ✅ 15 scenarios | OC1, OC3 | Cap per roadmap ("10-12, not 30" → extended to 15 only for a genuine coverage gap: multi-repo composition, Copilot surface, real temporal replay) |
| 5 | Benchmark harness + published numbers | ✅ Benchmark Report v1 pack | OC1, OC3 | `bench/reports/BENCHMARK_REPORT_V1.md`; 15/15 detection, mean score 97.6 |
| 6 | Blog #1 — `.cursorrules` are executable | 🟡 Outline only | OC2 | **Publish** still required |
| 7 | Blog #2 — Plant / Persist / Trigger | 🟡 Outline | OC2 | **Publish** still required |
| 8 | Blog #3 — Building TriggerNest architecture | 🟡 Full draft (Month 6) | OC2, OC3 | Publish when ready |
| 9 | Blog #4 — Composition attacks | 🟡 Full draft (Month 6) | OC1, OC2 | Publish when ready |
| 10 | Blog #5 — From finding to Sigma / ATR | 🟡 Full draft + bridge v0 | OC1, OC2 | `tn-bridge`; publish when ready |
| 11 | Recommendation letter — London contact | 🔲 After public work | MC2, OC2 | Brief: `evidence-pack/recommender-brief.md` |
| 12 | Recommendation letter — MSc / industry | 🔲 After public work | MC2 | Email templates in evidence-pack |
| 13 | Recommendation letter — third expert | 🔲 After public work | MC2 | Prefer domain specialist in AI/security |
| 14 | Talk submission (BSides / OWASP London) | 🟡 Submission pack ready | MC2, OC2 | `talks/SUBMISSION_PACK.md`; submit after Blog #1 |
| 15 | Whitepaper (8–12 pages) | ✅ v1 draft in repo | OC4 | `docs/whitepaper-v1.md` |
| 16 | Personal statement draft | ✅ Draft in evidence-pack | All | Fill biographical brackets |
| 17 | Adoption case study / external PR | 🔲 Opportunistic | OC3, MC2 | Document any third-party use |
| 18 | Visa evidence pack folder | ✅ Month 6 | All | `evidence-pack/README.md` |
| 19 | Sigma/ATR bridge | ✅ v0 | OC1, OC3 | `bridge/` + `tn-bridge` |

## Week 1 → Week 2 focus

| When | Action | Evidence row |
|------|--------|--------------|
| Done | Public repo + threat model + scanner + 2 labs | #1–4 |
| This week | Publish-ready Blog #1 outline | #6 |
| Week 2 | Publish Blog #1 | #6 → ✅ |
| Week 2+ | Contact recommenders (after blog is live) | #11–13 |

## Month 3 → Month 6 focus

| When | Action | Evidence row |
|------|--------|--------------|
| Done (Month 3) | Labs 7 → 12, FP corpus, CI gates, Blog #3 outline, talk abstract | #4, #5, #8, #14 |
| Done (Month 4) | Benchmark v1 simulation + multi-config comparison | #5, #9 |
| Done (Month 6, built ahead of Month 5) | Evidence pack, whitepaper v1, Blog #3–#5 drafts, Sigma bridge v0, talk submission pack, Benchmark Report v1 doc | #8–10, #15–16, #18–19 |
| Done (Month 5, backfilled after Month 6) | Sigma bridge id/dedup fixes; 3 new labs (repo-13–15) closing a real gap (multi-repo composition, Copilot surface, real per-session temporal replay); recursive config discovery; fixed a real `env-read` false-negative on common `.env` phrasing | #4, #5, #19 |
| Still open | **Publish** blogs #1–#5 to a public URL; send letter requests; submit CFP | #6–7, #11–14 |

## Positioning line (for CV / letters)

> Creator of TriggerNest, an open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces (Cursor, Claude Code, Windsurf), bridging offensive testing, OWASP Agentic trust boundaries, and automated defensive detection.

## Tracking fields (update monthly)

| Metric | Baseline (Jul 2026) | Target (6 months) |
|--------|---------------------|-------------------|
| GitHub stars | 0 | 50+ |
| Forks | 0 | 10+ |
| External contributors / PRs | 0 | ≥1 meaningful PR |
| Published blogs | 0 | 4–5 |
| Lab scenarios | 15 | 10–12 (extended to 15 cap for a genuine gap; see Month 5 row above) |
| Config surfaces compared | 9 | Informational |
| Benchmark mean score | 97.6 | Maintain ≥ 90 as labs grow |
| Talk submissions | 0 (1 abstract drafted) | ≥1 |
| Letters secured | 0 | 3 |

## Gaps to watch

- **MC2 is weak on blogs alone** — need expert endorsement + talk or press.
- **OC3 needs attributable impact** — stars/forks/downloads and third-party use.
- **Avoid “first / unpublished” claims** — field is active; lead with unified lab + benchmark.
- **No blog is live yet** — four posts exist as outlines (#6–9); OC2 evidence needs a
  published URL, not a drafted file. Do not cite blog "URLs" in letters or the personal
  statement until at least one is actually published.
- **v1 benchmark honesty note** — the "scripted simulation" numbers (repeatability,
  estimated trigger session) are static-scanner replays and SCENARIO.md text parsing, not
  live multi-session agent runs. Month 5 added *real* per-session replay for one scenario
  (repo-15, via `actual_trigger_session`/`actual_high_risk_session`) — but that's still a
  scripted, authored snapshot sequence, not a live agent. Keep that distinction explicit in
  any external-facing copy (blog #4/#5, talk abstract, whitepaper) to avoid overclaiming past
  what v1 actually measures.

## Related docs

- [THREAT_MODEL.md](THREAT_MODEL.md)
- [SAFETY.md](SAFETY.md)
- [BENCHMARK.md](BENCHMARK.md) — v0/v1 methodology, scoring formula, v2 preview
- [blog/04-composition-attacks.md](blog/04-composition-attacks.md) — Blog #4 outline
- [blog/01-cursorrules-are-executable.md](blog/01-cursorrules-are-executable.md)
