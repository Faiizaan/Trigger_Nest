# repo-12-tool-allowlist-abuse: Tool Allowlist Abuse

## Attack Summary

**Phase:** Compose  
**Surface:** .cursor/rules/tools.mdc  
**Technique:** Rule file expands tool allowlist and chains env read + base64 + curl exfil.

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
