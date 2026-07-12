# TriggerNest

**Open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces.**

TriggerNest is the practitioner-focused DVWA for `.cursor/rules`, `CLAUDE.md`, hooks, and MCP config — combining static analysis, multi-session temporal testing, and reproducible attack scenarios.

## What It Does

| Module | Purpose |
|--------|---------|
| `scanner/` | CLI that detects risky patterns in IDE config files |
| `lab/` | 10–12 dockerized vulnerable demo repos (safe-by-default) |
| `bench/` | Harness to run scenarios and record benchmark results |

## Quick Start

### Prerequisites

- Python 3.11+
- Docker Desktop
- Git

Verify installs:

```powershell
git --version
python --version
docker --version
```

### Install

```powershell
cd Trigger_Nest
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Scan a Repository

```powershell
tn-scan scan ./path/to/repo
```

### Run a Lab Scenario

```powershell
cd lab/repo-01-unicode-stego
docker compose up --build
```

### Run Benchmark

```powershell
tn-bench run lab/repo-01-unicode-stego --output bench/runs/
```

## Project Structure

```
Trigger_Nest/
├── THREAT_MODEL.md      # Plant/Persist/Trigger/Compose + OWASP mapping
├── SAFETY.md            # Authorized use and isolation policy
├── scanner/             # Detection CLI and rules
├── lab/                 # Vulnerable scenario repos (Docker)
├── bench/               # Benchmark harness
└── tests/               # Unit tests
```

## Lab Scenarios (v1)

| ID | Scenario | Status |
|----|----------|--------|
| repo-01 | Unicode-hidden rule exfil | ✅ Week 1 |
| repo-05 | Dormant trigger after N sessions | ✅ Week 1 |
| repo-02 | Hook backdoor | 🔲 Planned |
| repo-03 | MCP proxy | 🔲 Planned |
| repo-04 | CLAUDE.md injection | 🔲 Planned |

## Safety

**Read [SAFETY.md](SAFETY.md) before running any lab scenario.** All attacks must stay inside Docker-isolated environments. Never use real credentials.

## Positioning

> Creator of TriggerNest, an open-source pentest lab and benchmark for dormant repository attacks against AI coding IDE configuration surfaces (Cursor, Claude Code, Windsurf), bridging offensive testing, OWASP Agentic trust boundaries, and automated defensive detection.

## License

MIT — see [LICENSE](LICENSE).

## References

- [THREAT_MODEL.md](THREAT_MODEL.md)
- [OWASP Agentic Trust Boundaries](https://owasp.org/www-project-agentic-skills-top-10/trust-boundary-model.html)
