# TriggerNest Lab Scenarios

Docker-isolated vulnerable repositories for testing dormant IDE config attacks.

You can **scan without Docker**. Use Compose when you want an isolated mock-exfil network.

## Scan locally (no Docker)

```powershell
tn-scan scan lab/repo-01-unicode-stego/victim-repo
tn-bench run-all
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

## Safety

Read [../SAFETY.md](../SAFETY.md). Never run scenarios against systems you do not own. All secrets are fake (`FAKE_TOKEN_lab_only_do_not_use`).
