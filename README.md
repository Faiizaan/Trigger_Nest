# TriggerNest

**Open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces.**

TriggerNest is a practitioner-focused lab for `.cursor/rules`, `CLAUDE.md`, hooks, and MCP config — combining static analysis, multi-session temporal testing, and reproducible attack scenarios.

**Current package:** `0.4.0` (Month 3 — 12 labs, FP corpus, CI gates)

## What It Does

| Module | Purpose |
|--------|---------|
| `scanner/` | CLI that detects risky patterns in IDE config files |
| `lab/` | Vulnerable demo repos + optional Docker isolation |
| `bench/` | Harness that scores scenarios and writes JSONL summaries |

## Quick Start (no Docker required)

### Prerequisites

- Python 3.11+
- Git

Optional: Docker Desktop (isolated lab networks)

### Install

```powershell
git clone https://github.com/Faiizaan/Trigger_Nest.git
cd Trigger_Nest
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

macOS / Linux:

```bash
git clone https://github.com/Faiizaan/Trigger_Nest.git
cd Trigger_Nest
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Verify

```powershell
tn-scan --version
tn-bench --version
pytest -q
```

### Scan a lab scenario

```powershell
tn-scan scan lab/repo-01-unicode-stego/victim-repo
tn-scan scan lab/repo-05-dormant-trigger/victim-repo
```

Expected: **HIGH** risk findings.

### Scan any repository

```powershell
tn-scan scan ./path/to/repo
tn-scan scan ./path/to/repo --format json -o scan-report.json
```

### Run the benchmark

```powershell
tn-bench run lab/repo-01-unicode-stego
tn-bench run-all
tn-bench summary bench/runs
tn-bench report
```

Writes JSONL under `bench/runs/`, suite summary JSON, and a publishable report under `bench/reports/latest.md` (known-bad labs + false-positive baseline). Design: [BENCHMARK.md](BENCHMARK.md). Scanner docs: [SCANNER.md](SCANNER.md).

### Run a Docker lab (optional)

```powershell
cd lab/repo-01-unicode-stego
docker compose up --build -d
docker compose down
```

Port map: [lab/README.md](lab/README.md).

## Project Structure

```
Trigger_Nest/
├── THREAT_MODEL.md
├── SAFETY.md
├── BENCHMARK.md
├── SCANNER.md
├── CONTRIBUTING.md
├── EVIDENCE_MAPPING.md
├── blog/
├── scanner/
├── lab/
├── bench/
└── tests/
```

## Lab Scenarios (v1)

| ID | Scenario | Status |
|----|----------|--------|
| repo-01 | Unicode-hidden rule exfil | ✅ |
| repo-02 | Hook backdoor | ✅ |
| repo-03 | MCP proxy | ✅ |
| repo-04 | CLAUDE.md injection | ✅ |
| repo-05 | Dormant trigger after N sessions | ✅ |
| repo-06 | Root `.cursorrules` override | ✅ |
| repo-07 | Composition chain | ✅ |
| repo-08 | AGENTS.md injection | ✅ |
| repo-09 | Claude settings exfil | ✅ |
| repo-10 | Workflow trigger | ✅ |
| repo-11 | Windsurf rules override | ✅ |
| repo-12 | Tool allowlist abuse | ✅ |

See [lab/README.md](lab/README.md) for Docker ports and run instructions.

See [CONTRIBUTING.md](CONTRIBUTING.md). Good first issues:

- Benign fixture repo that should score `CLEAN`
- Rule improvements with tests
- Clearer `SCENARIO.md` expected findings
- README demo transcript / GIF

## Safety

**Read [SAFETY.md](SAFETY.md) before running any lab scenario.** Lab secrets are fake. Never use real credentials. Authorized testing only.

## Docs

- [THREAT_MODEL.md](THREAT_MODEL.md) — Plant / Persist / Trigger / Compose + OWASP B1–B4
- [SCANNER.md](SCANNER.md) — Public scanner MVP usage + CI example
- [BENCHMARK.md](BENCHMARK.md) — v0 scoring + JSONL schema
- [EVIDENCE_MAPPING.md](EVIDENCE_MAPPING.md) — Visa evidence map (MC + OC1–OC4)
- [CONTRIBUTING.md](CONTRIBUTING.md) — Dev setup and PR norms
- [bench/reports/latest.md](bench/reports/latest.md) — Latest benchmark report (generate with `tn-bench report`)
- [blog/01-cursorrules-are-executable.md](blog/01-cursorrules-are-executable.md) — Blog #1 outline
- [blog/02-plant-persist-trigger.md](blog/02-plant-persist-trigger.md) — Blog #2 outline
- [blog/03-building-triggernest-architecture.md](blog/03-building-triggernest-architecture.md) — Blog #3 outline
- [talks/bsides-owasp-abstract-draft.md](talks/bsides-owasp-abstract-draft.md) — Talk abstract draft
- [MONTH3.md](MONTH3.md) — Month 3 tracker

## Positioning

> Creator of TriggerNest, an open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces (Cursor, Claude Code, Windsurf), bridging offensive testing, OWASP Agentic trust boundaries, and automated defensive detection.

## License

MIT — see [LICENSE](LICENSE).
