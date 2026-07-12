# TriggerNest Lab Scenarios

Docker-isolated vulnerable repositories for testing dormant IDE config attacks.

## Running a Scenario

```powershell
cd lab/repo-01-unicode-stego
docker compose up --build
```

Each scenario includes:

- `victim-repo/` — the vulnerable repository template
- `SCENARIO.md` — attack description and expected outcomes
- `docker-compose.yml` — isolated lab network

## Scenarios

| ID | Directory | Attack |
|----|-----------|--------|
| repo-01 | `repo-01-unicode-stego` | Zero-width Unicode hides exfil instructions in `.cursor/rules` |
| repo-05 | `repo-05-dormant-trigger` | Payload activates only after N agent sessions |

## Safety

Read [../SAFETY.md](../SAFETY.md). Never run scenarios outside Docker. All secrets are fake.
