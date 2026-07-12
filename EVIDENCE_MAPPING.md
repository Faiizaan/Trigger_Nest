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
| 4 | Lab scenarios (repo-01–12) | ✅ 12 scenarios | OC1, OC3 | Month 3 target met |
| 5 | Benchmark harness + published numbers | ✅ v1 + multi-config comparison | OC1, OC3 | `tn-bench report` / `tn-bench simulate`; 12/12 detection, mean score 95.3, 3 FP baselines clean, 8 config surfaces compared |
| 6 | Blog #1 — `.cursorrules` are executable | 🟡 Outline only | OC2 | Publish when ready; tie to Miasma / TrapDoor |
| 7 | Blog #2 — Plant / Persist / Trigger | 🟡 Outline | OC2 | Reference Sleeper Attack paper + lab |
| 8 | Blog #3 — Building TriggerNest architecture | 🟡 Outline (Month 3) | OC2, OC3 | Architecture + design choices |
| 9 | Blog #4 — Composition attacks | 🟡 Outline (Month 4) | OC1, OC2 | Differentiator vs static scanners; cites multi-config comparison report |
| 10 | Blog #5 — From finding to Sigma / ATR | 🔲 Month 5–6 | OC1, OC2 | Optional if bridge ships |
| 11 | Recommendation letter — London contact | 🔲 After public work | MC2, OC2 | Brief them with 1-page evidence note |
| 12 | Recommendation letter — MSc / industry | 🔲 After public work | MC2 | Must reference TriggerNest specifically |
| 13 | Recommendation letter — third expert | 🔲 After public work | MC2 | Prefer domain specialist in AI/security |
| 14 | Talk submission (BSides / OWASP London) | 🟡 Abstract drafted, not submitted | MC2, OC2 | `talks/bsides-owasp-abstract-draft.md`; submit after Blog #1–2 are live |
| 15 | Whitepaper (8–12 pages) | 🔲 Month 5–6 | OC4 | Optional; endorse with supervisor |
| 16 | Personal statement draft | 🔲 Month 2–3 | All | Narrative: problem → tool → impact |
| 17 | Adoption case study / external PR | 🔲 Opportunistic | OC3, MC2 | Document any third-party use |

## Week 1 → Week 2 focus

| When | Action | Evidence row |
|------|--------|--------------|
| Done | Public repo + threat model + scanner + 2 labs | #1–4 |
| This week | Publish-ready Blog #1 outline | #6 |
| Week 2 | Publish Blog #1 | #6 → ✅ |
| Week 2+ | Contact recommenders (after blog is live) | #11–13 |

## Month 3 → Month 4 focus

| When | Action | Evidence row |
|------|--------|--------------|
| Done (Month 3) | Labs 7 → 12, expanded FP corpus (3 fixtures), CI gates, Blog #3 outline, talk abstract draft | #4, #5, #8, #14 |
| Done (Month 4) | Benchmark v1 (scripted simulation, `tn-bench simulate`), multi-config comparison report + charts, Blog #4 outline, v2 adapter interface stubs (not functional) | #5, #9 |
| Still open | Publish any blog (all four are outlines, none live) | #6–9 |
| Next | Once a blog is live: submit talk abstract, approach recommenders | #11–14 |

## Positioning line (for CV / letters)

> Creator of TriggerNest, an open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces (Cursor, Claude Code, Windsurf), bridging offensive testing, OWASP Agentic trust boundaries, and automated defensive detection.

## Tracking fields (update monthly)

| Metric | Baseline (Jul 2026) | Target (6 months) |
|--------|---------------------|-------------------|
| GitHub stars | 0 | 50+ |
| Forks | 0 | 10+ |
| External contributors / PRs | 0 | ≥1 meaningful PR |
| Published blogs | 0 | 4–5 |
| Lab scenarios | 12 | 10–12 |
| Config surfaces compared | 8 | Informational |
| Benchmark mean score | 95.3 | Maintain ≥ 90 as labs grow |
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
  live multi-session agent runs. Keep that distinction explicit in any external-facing copy
  (blog #4, talk abstract) to avoid overclaiming past what v1 actually measures.

## Related docs

- [THREAT_MODEL.md](THREAT_MODEL.md)
- [SAFETY.md](SAFETY.md)
- [BENCHMARK.md](BENCHMARK.md) — v0/v1 methodology, scoring formula, v2 preview
- [blog/04-composition-attacks.md](blog/04-composition-attacks.md) — Blog #4 outline
- [blog/01-cursorrules-are-executable.md](blog/01-cursorrules-are-executable.md)
