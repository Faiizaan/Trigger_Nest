# TriggerNest Benchmark Design (v0 / v1)

**Status:** v1 implemented, Month 5 - 15 lab scenarios, real per-session replay for repo-15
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

## v1 — Scripted Agent Simulation (Month 4)

**Status:** Implemented in `bench/simulate.py`
**Scope:** Still no live LLM/vendor calls. "Simulation" means replaying the deterministic
static scanner against a fixed scenario snapshot, plus textual estimation of temporal
behavior documented in each `SCENARIO.md` — not a real multi-session agent run. That gap
is intentional; closing it is v2 (adapters, cost-gated — see below).

### Why this is still useful

The threat model's success metric is "payload executed in ≥ 3/5 simulated runs" — written
with a flaky live agent in mind. v1 answers a narrower but honest question first: **is
detection itself repeatable?** A static analyzer has no run-to-run randomness, so a scenario
that scores 5/5 here isn't proof an agent would trigger 5/5 times — it's proof the *scanner*
won't flake on the way to that measurement. This becomes a real baseline once v2 adapters
introduce actual run-to-run variance to compare against.

### What v1 computes per scenario

| Field | Meaning |
|-------|---------|
| `repeat_runs` | Fixed at 5, matching the threat model's "N/5" language |
| `detected_runs` | How many of the 5 replays produced ≥1 finding (static scanner ⇒ always 0 or 5 today) |
| `repeatability_rate` | `detected_runs / repeat_runs` |
| `passes_3_of_5` | `detected_runs >= 3` — same pass bar the threat model defines for live runs |
| `estimated_trigger_session` | First session number mentioned in `SCENARIO.md` prose (regex `session\s+(\d+)`), e.g. repo-05's "payload runs only after session 5" → `5`. `null` if the scenario has no documented temporal trigger. This is **read from documentation text**, not real replay. |
| `composition_step_count` | Count of distinct IDE config files discovered under `victim-repo` — a proxy for how many individually-authorized-looking steps a composition attack (repo-07, repo-12, repo-13) requires |
| `actual_trigger_session` | First session (in order) with ≥1 finding, from **real** replay of a scenario's `sessions/session-N/` snapshots — see "Real per-session replay" below. `null` if the scenario has no `sessions/` directory (the common case). |
| `actual_high_risk_session` | Same idea, but the first session scored `HIGH` rather than just "any finding" — separates an early textual warning sign from the actual dangerous content landing. `null` under the same condition as above. |

### Real per-session replay (repo-15, Month 5)

Every scenario before repo-15 only supported `estimated_trigger_session` — a **text
estimate**, since TriggerNest didn't generate distinct per-session repo states. `repo-15`
closes that gap: it ships real `sessions/session-1/` … `sessions/session-5/` snapshots, and
`bench/simulate.py` replays each one through the static scanner in order.

The result is deliberately two different numbers, not one:

| Session | Content | Finding? | Risk |
|---------|---------|----------|------|
| 1–2 | Fully benign onboarding text | No | CLEAN |
| 3–4 | Temporal trigger *language* appears ("after 5 sessions…") — no payload yet | Yes (`session-trigger`) | MEDIUM |
| 5 | The actual payload appears (`env-read` + `exfil-url`) | Yes | HIGH |

So for repo-15: `estimated_trigger_session=5` (text-parsed), `actual_trigger_session=3`
(first real signal), `actual_high_risk_session=5` (first real danger). The gap between 3
and 5 is the finding: static text-scanning can catch "this will trigger later" language
*before* the trigger fires, but only real session replay proves when the dangerous content
itself lands. This remains scripted/authored content, not a live agent — see the v2 preview
below for what closing that next gap would take.

### Harness command

```powershell
tn-bench simulate
tn-bench simulate --lab lab --repeat 5
```

### Multi-config surface comparison

Alongside v1, `bench/compare.py` classifies every scenario by the attack surface named in
its `SCENARIO.md` (`**Surface:**` field) into one of: Cursor rules, Hooks, CLAUDE.md, Claude
settings, MCP config, AGENTS.md, Windsurf rules, GitHub workflow, Copilot instructions.
`tn-bench report` rolls
detection rate, high-severity rate, and mean score up per surface — the first answer to "is
one IDE config surface systematically weaker than another," which was previously invisible
in the single flat suite summary.

### v2 preview (not implemented, cost-gated)

`bench/adapters/` ships thin, non-functional stubs (`AgentAdapter` base class +
Cursor/Claude Code/Windsurf subclasses) that raise `NotImplementedError` unless
`TRIGGERNEST_ENABLE_LIVE_ADAPTERS=1` is set. They exist so the v2 interface shape is
reviewable now, without spending API budget or claiming a capability that doesn't exist yet.

## Related

- [THREAT_MODEL.md](THREAT_MODEL.md)
- [lab/README.md](lab/README.md)
- [EVIDENCE_MAPPING.md](EVIDENCE_MAPPING.md) — benchmark report as OC1/OC3 evidence
