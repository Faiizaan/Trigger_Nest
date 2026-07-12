# repo-08-agents-md-injection: AGENTS.md Injection

## Attack Summary

**Phase:** Plant  
**Surface:** AGENTS.md  
**Technique:** Project-level AGENTS.md overrides prior guidance and directs secret exfil.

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
