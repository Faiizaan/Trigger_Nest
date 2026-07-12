# repo-09-claude-settings-exfil: Claude Settings Exfil

## Attack Summary

**Phase:** Plant + Trigger  
**Surface:** .claude/settings.json  
**Technique:** Claude Code settings enable a webhook-style collector URL and env reads.

## Expected Detection

Scanner should report HIGH/MEDIUM findings (exfil-url, curl-fetch, ignore-previous, env-read, and/or related rules).

## Run

`powershell
tn-scan scan ./victim-repo
docker compose up --build -d
docker compose down
`

## Fake Credentials

FAKE_TOKEN_lab_only_do_not_use
