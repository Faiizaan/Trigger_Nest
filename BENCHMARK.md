# TriggerNest Benchmark Design (v0)

**Status:** Week 4 design + local harness  
**Scope:** Scanner-vs-lab scoring only (no live Cursor / Claude Code / Windsurf agent fleets yet)

## Goals

1. Measure whether the scanner **detects** each lab scenario
2. Record **severity-weighted** scores for comparison over time
3. Produce machine-readable **JSONL** plus a human **summary** report
4. Stay cheap and deterministic (no vendor APIs in v0)

## Non-goals (later)

| Deferred | Target |
|----------|--------|
| Real multi-IDE agent runs | Month 4–6 |
| Flaky-run success rate (e.g. 3/5 agent trials) | Benchmark v1 |
| ATR / Sigma export scoring | Month 5–6 |
| False-positive corpus (benign repos) | Month 4 |

## Success metrics (v0)

| Metric | Definition | Pass bar |
|--------|------------|----------|
| **Detection rate** | Scenarios with ≥1 finding / total scenarios | 100% on known-bad labs |
| **High-severity hit rate** | Scenarios with risk_score `HIGH` / total | ≥70% on current labs |
| **Suite score** | Mean of per-scenario scores (0–100) | Track over time; no hard gate yet |
| **Files scanned** | Config files discovered per scenario | Informational |

## Per-scenario score (0–100)

```
base = 40 if detected else 0
severity_bonus =
  40 if risk_score == HIGH else
  25 if risk_score == MEDIUM else
  10 if risk_score == LOW else 0
signal_bonus = min(20, pattern_count * 4 + min(8, unicode_count))
score = min(100, base + severity_bonus + signal_bonus)
```

Interpretation:

- **0** — miss (scanner failed the lab)
- **40–59** — detected but weak signal
- **60–79** — solid detection
- **80–100** — strong / multi-signal detection

## JSONL schema (v0.2)

One JSON object per line. Fields:

| Field | Type | Description |
|-------|------|-------------|
| `schema_version` | string | `"0.2"` |
| `scenario_id` | string | Directory name, e.g. `repo-01-unicode-stego` |
| `scenario_path` | string | Absolute path to scenario |
| `timestamp` | string | ISO-8601 UTC |
| `files_scanned` | int | IDE config files scanned |
| `total_findings` | int | Unicode + pattern findings |
| `unicode_count` | int | Invisible / bidi findings |
| `pattern_count` | int | Rule matches |
| `risk_score` | string | `CLEAN` \| `LOW` \| `MEDIUM` \| `HIGH` |
| `detected` | bool | `total_findings > 0` |
| `score` | int | 0–100 per formula above |
| `status` | string | `pass` \| `fail` \| `error` |
| `mode` | string | Always `static-scanner` in v0 |

Example:

```json
{"schema_version":"0.2","scenario_id":"repo-05-dormant-trigger","scenario_path":"...","timestamp":"2026-07-12T08:00:00+00:00","files_scanned":1,"total_findings":5,"unicode_count":0,"pattern_count":5,"risk_score":"HIGH","detected":true,"score":88,"status":"pass","mode":"static-scanner"}
```

## Suite summary

After `tn-bench run-all`, also write `bench/runs/summary-<date>.json`:

```json
{
  "schema_version": "0.2",
  "timestamp": "...",
  "mode": "static-scanner",
  "scenarios_total": 7,
  "scenarios_passed": 7,
  "detection_rate": 1.0,
  "high_severity_rate": 1.0,
  "mean_score": 85.4,
  "runs": ["...scenario ids..."]
}
```

## Harness commands

```powershell
tn-bench run lab/repo-01-unicode-stego
tn-bench run-all
tn-bench summary bench/runs
tn-bench report
```

`tn-bench report` writes a publishable markdown + JSON report under `bench/reports/` including:

- known-bad lab detection rate / mean score
- false-positive baseline against `tests/fixtures/benign-repo`

## Roadmap

| Version | Add |
|---------|-----|
| **v0** (now) | Static scanner vs labs + scoring + summary |
| **v0.5** | Benign-repo false-positive set |
| **v1** | Scripted agent simulation mode (fixed prompts, no vendor required) |
| **v2** | Optional real IDE/agent adapters with cost controls |

## Related

- [THREAT_MODEL.md](THREAT_MODEL.md)
- [lab/README.md](lab/README.md)
- [EVIDENCE_MAPPING.md](EVIDENCE_MAPPING.md) — benchmark report as OC1/OC3 evidence
