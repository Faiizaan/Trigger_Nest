# TriggerNest

**Open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces.**

TriggerNest is a practitioner-focused lab for `.cursor/rules`, `CLAUDE.md`, hooks, and MCP config — combining static analysis, multi-session temporal testing, and reproducible attack scenarios.

## What It Does

| Module | Purpose |
|--------|---------|
| `scanner/` | CLI that detects risky patterns in IDE config files |
| `lab/` | Vulnerable demo repos (scan locally now; Docker labs later) |
| `bench/` | Harness to run scenarios and record benchmark results |

## Quick Start (no Docker required)

### Prerequisites

- Python 3.11+
- Git

Optional later: Docker Desktop (isolated lab networks, Week 2+)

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

### Scan a lab scenario (local files)

```powershell
tn-scan scan lab/repo-01-unicode-stego/victim-repo
tn-scan scan lab/repo-05-dormant-trigger/victim-repo
```

Expected: **HIGH** risk findings (Unicode / exfil / session-trigger patterns).

### Scan any repository

```powershell
tn-scan scan ./path/to/repo
```

### Run the benchmark

```powershell
tn-bench run lab/repo-01-unicode-stego
tn-bench run-all
```

Results are appended under `bench/runs/` as JSONL.

### Run a Docker lab (optional)

```powershell
cd lab/repo-01-unicode-stego
docker compose up --build -d
docker compose down
```

Full port map: [lab/README.md](lab/README.md).

## Docker labs (optional)

Each scenario under `lab/` has its own Compose file (victim + mock-exfil).

## Project Structure

```
Trigger_Nest/
├── THREAT_MODEL.md
├── SAFETY.md
├── EVIDENCE_MAPPING.md  # UK Global Talent evidence map
├── blog/                # Blog outlines and drafts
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

See [lab/README.md](lab/README.md) for Docker ports and run instructions.

## Safety

**Read [SAFETY.md](SAFETY.md) before running any lab scenario.** Lab secrets are fake. Never use real credentials. Authorized testing only.

## Docs

- [THREAT_MODEL.md](THREAT_MODEL.md) — Plant / Persist / Trigger / Compose + OWASP B1–B4
- [EVIDENCE_MAPPING.md](EVIDENCE_MAPPING.md) — Visa evidence map (MC + OC1–OC4)
- [blog/01-cursorrules-are-executable.md](blog/01-cursorrules-are-executable.md) — Blog #1 outline

## Positioning

> Creator of TriggerNest, an open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces (Cursor, Claude Code, Windsurf), bridging offensive testing, OWASP Agentic trust boundaries, and automated defensive detection.

## License

MIT — see [LICENSE](LICENSE).
