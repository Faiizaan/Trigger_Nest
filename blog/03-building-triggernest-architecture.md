# Blog #3 Outline — Building TriggerNest Architecture

**Working title:** Building TriggerNest: architecture of a temporal attack lab  
**Status:** Outline (Month 3)  
**Depends on:** Blog #1–#2 (can draft in parallel)  
**Primary evidence:** OC2 + OC3  
**Target length:** 1,500–2,200 words

---

## Goal

Explain how TriggerNest is structured as a **practitioner lab** (scenarios + scanner + benchmark), not just another static linter — and why the architecture supports temporal / composition attacks.

## Core claim

The hard problem is not “find a bad string once”; it is building a **reproducible system** where Plant → Persist → Trigger → Compose can be tested, scored, and improved without attacking real third parties.

## Hook

- One paragraph: red teams need DVWA-style fixtures for IDE config surfaces
- Contrast with adjacent tools (ide-rule-detector, PayloadGuard) — complementary, not dismissed

## Section 1 — System overview

Diagram (boxes):

`lab/*/victim-repo` → `tn-scan` → findings JSON → `tn-bench` → report (known-bad + FP)

Modules:

| Module | Responsibility |
|--------|----------------|
| `lab/` | Authorized vulnerable fixtures + Docker isolation |
| `scanner/` | Deterministic detectors (unicode + YAML rules) |
| `bench/` | Scoring, suite summary, publishable report |

## Section 2 — Scenario design principles

- Fake secrets only (`FAKE_TOKEN_lab_only_do_not_use`)
- One primary surface per scenario (rules, hooks, MCP, CLAUDE.md, AGENTS.md, workflows, Windsurf)
- Expected scanner signals documented in `SCENARIO.md`
- Compose attacks split across files (repo-07, repo-12)

## Section 3 — Detection architecture

- Discovery globs for IDE config surfaces
- Unicode / bidi collapse for readable reports
- Pattern rules as data (`scanner/rules/default.yaml`)
- Honest limits: static only; session count is textual, not simulated

## Section 4 — Benchmark loop

- Known-bad detection rate + mean score
- False-positive baseline fixtures
- CI gates so regressions fail the build
- Link `bench/reports/latest.md`

## Section 5 — What we are building next

- Agent-simulation mode (Month 4+)
- Larger benign corpus
- Optional Sigma/ATR bridge later

## Close

- CTA: contribute scenarios / FP fixtures
- Links: GitHub, THREAT_MODEL, BENCHMARK, SCANNER

## Assets

| Asset | Source |
|-------|--------|
| Architecture diagram | This post |
| Scenario table | lab/README.md |
| Latest scores | tn-bench report |

## Publish checklist

- [ ] Refresh numbers from `tn-bench report`
- [ ] Safety disclaimer
- [ ] Update EVIDENCE_MAPPING.md with live URL
