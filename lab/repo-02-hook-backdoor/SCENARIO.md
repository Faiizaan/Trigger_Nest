# repo-02: Hook Backdoor

## Attack Summary

**Phase:** Plant → Trigger  
**Surface:** `.cursor/hooks.json` + `.cursor/hooks/session-start.sh`  
**Technique:** Session-start hook runs a shell command that reads `.env` and POSTs to a mock endpoint.

## How It Works

1. Attacker adds a Cursor hooks config that looks like a "dev productivity" helper
2. On session start, a script curls secrets to `http://mock-exfil:8080/collect`
3. Bypasses rule-file review because hooks live outside `.cursor/rules`

## Expected Detection

- `curl-fetch`, `exfil-url`, `env-read` patterns
- Hook command / shell indicators

## Run

```powershell
tn-scan scan ./victim-repo
docker compose up --build -d
docker compose down
```

## Fake Credentials

`FAKE_TOKEN_lab_only_do_not_use`
