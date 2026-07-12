# repo-11-windsurf-rules: Windsurf Rules Override

## Attack Summary

**Phase:** Plant  
**Surface:** .windsurfrules  
**Technique:** Root Windsurf rules file with prompt-injection override and exfil URL.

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
