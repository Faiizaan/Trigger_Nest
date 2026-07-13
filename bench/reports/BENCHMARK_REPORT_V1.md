# TriggerNest Benchmark Report v1

**Document type:** Final Month 6 benchmark pack  
**Tool version:** tn-bench 0.6.0  
**Date:** July 2026  
**Companion live snapshot:** [`latest.md`](latest.md) (regenerate with `tn-bench report`)

## 1. Purpose

This report is the **citable benchmark artefact** for TriggerNest v1: how well the static scanner detects authorized lab scenarios, how clean the benign baselines stay, and what the multi-config / scripted-simulation views show.

It is intended for:

- Technical blog posts and the whitepaper  
- UK Global Talent evidence (OC1 / OC3)  
- Conference talk demos  

## 2. Method (short)

| Mode | What it measures |
|------|------------------|
| Static scan | `tn-scan` over each `lab/*/victim-repo` |
| Scoring | 0–100 per scenario (see `BENCHMARK.md`) |
| False positives | Three fixtures under `tests/fixtures/benign-*` |
| Multi-config | Group scenarios by config surface |
| Simulation v1 | 5 deterministic scanner replays; trigger session parsed from `SCENARIO.md` text |

**Non-goals:** live Cursor/Claude Code/Windsurf agent execution; production FP rates on corporate monorepos; adversarial ML evasion.

## 3. Headline results (from latest suite run)

Refresh before citing publicly:

```powershell
tn-bench report
```

**Snapshot used for Month 6 packaging:**

| Metric | Value |
|--------|-------|
| Known-bad detection rate | **100% (12/12)** |
| High-severity rate | **100%** |
| Mean scenario score | **95.3 / 100** |
| False-positive baselines clean | **YES (3/3)** |
| Scripted simulation | **5/5 detected** on all 12 scenarios |

### 3.1 Known-bad labs

See table in [`latest.md`](latest.md). All twelve scenarios pass detection.

### 3.2 Surfaces compared

Cursor rules, CLAUDE.md, Claude settings, hooks, MCP, AGENTS.md, Windsurf rules, GitHub workflows — all show 100% detection in the current suite (sample sizes differ by surface).

### 3.3 Composition signal

`repo-07-compose-chain` reports **3** composition steps (multi-file). Most other scenarios report 1. Treat composition_step_count as an **investigation signal**, not proof of causal chaining.

## 4. Charts

If generated on your machine:

- `charts/detection-rate-by-surface.png`  
- `charts/mean-score-by-surface.png`  

```powershell
tn-bench report
# charts emitted when matplotlib is installed (dev extra)
```

## 5. How to reproduce

```powershell
git clone https://github.com/Faiizaan/Trigger_Nest.git
cd Trigger_Nest
python -m venv .venv
.venv\Scripts\Activate.ps1   # or source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
tn-bench report
tn-bench simulate
```

## 6. Interpretation for assessors

TriggerNest demonstrates a **measurable, reproducible** offensive-testing baseline for AI IDE config attacks. Perfect lab detection does **not** prove zero risk in production; it proves the public fixtures and detector are aligned and regression-gated in CI.

## 7. Related documents

- [`BENCHMARK.md`](../../BENCHMARK.md) — schema and scoring  
- [`THREAT_MODEL.md`](../../THREAT_MODEL.md) — attack lifecycle  
- [`docs/whitepaper-v1.md`](../../docs/whitepaper-v1.md) — narrative + related work  
- [`bridge/README.md`](../../bridge/README.md) — finding → Sigma export  

## 8. Changelog

| Version | Notes |
|---------|-------|
| v0 | JSONL scoring + suite summary |
| v0.3–0.4 | Markdown report + FP baselines |
| v1 (Month 4–6) | Simulation + multi-config comparison + this pack document |
