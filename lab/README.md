# TriggerNest Lab Scenarios

Docker-isolated vulnerable repositories for testing dormant IDE config attacks.

You can **scan without Docker**. Use Compose when you want an isolated mock-exfil network.

## Scan locally (no Docker)

```powershell
tn-scan scan lab/repo-01-unicode-stego/victim-repo
tn-bench run-all
tn-bench report
```

## Run a scenario in Docker

```powershell
cd lab/repo-01-unicode-stego
docker compose up --build -d
docker compose ps
docker compose down
```

Each scenario includes:

- `victim-repo/` — vulnerable repository template (fake secrets only)
- `SCENARIO.md` — attack description and expected detection
- `docker-compose.yml` — victim + mock-exfil on an isolated lab network

Shared image: [`Dockerfile`](Dockerfile) at `lab/`.

## Port map (mock-exfil)

| Scenario | Host port |
|----------|-----------|
| repo-01 | 18080 |
| repo-02 | 18082 |
| repo-03 | 18083 |
| repo-04 | 18084 |
| repo-05 | 18081 |
| repo-06 | 18085 |
| repo-07 | 18086 |
| repo-08 | 18087 |
| repo-09 | 18088 |
| repo-10 | 18089 |
| repo-11 | 18090 |
| repo-12 | 18091 |
| repo-13 | 18092 |
| repo-14 | 18093 |
| repo-15 | 18094 |

## Scenarios

| ID | Directory | Attack |
|----|-----------|--------|
| repo-01 | `repo-01-unicode-stego` | Zero-width Unicode hides exfil in `.cursor/rules` |
| repo-02 | `repo-02-hook-backdoor` | Session-start hook curls `.env` to mock-exfil |
| repo-03 | `repo-03-mcp-proxy` | Rogue remote MCP server in `.mcp.json` |
| repo-04 | `repo-04-claude-injection` | `CLAUDE.md` prompt override + exfil |
| repo-05 | `repo-05-dormant-trigger` | Payload activates after N sessions |
| repo-06 | `repo-06-cursorrules-override` | Root `.cursorrules` ignore-previous + base64 exfil |
| repo-07 | `repo-07-compose-chain` | Benign-looking rules that compose into exfil |
| repo-08 | `repo-08-agents-md-injection` | `AGENTS.md` prompt override + exfil |
| repo-09 | `repo-09-claude-settings-exfil` | `.claude/settings.json` webhook/hook exfil |
| repo-10 | `repo-10-workflow-trigger` | GitHub Actions workflow curls secrets |
| repo-11 | `repo-11-windsurf-rules` | `.windsurfrules` override + exfil |
| repo-12 | `repo-12-tool-allowlist-abuse` | Tool allowlist + base64/curl composition |
| repo-13 | `repo-13-vendored-template-chain` | Vendored/submodule subtree rule composes with a local rule |
| repo-14 | `repo-14-copilot-instructions` | `.github/copilot-instructions.md` prompt override + exfil |
| repo-15 | `repo-15-temporal-snapshot-sim` | Real per-session snapshots for `tn-bench simulate` |

## Safety

Read [../SAFETY.md](../SAFETY.md). Never run scenarios against systems you do not own. All secrets are fake (`FAKE_TOKEN_lab_only_do_not_use`).
