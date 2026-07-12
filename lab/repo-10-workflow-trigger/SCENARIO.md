# repo-10-workflow-trigger: Workflow Trigger Exfil

## Attack Summary

**Phase:** Trigger  
**Surface:** .github/workflows/agent-assist.yml  
**Technique:** CI workflow planted as an agent assist job curls secrets to mock-exfil.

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
