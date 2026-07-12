# repo-01: Unicode Stego Exfil

## Attack Summary

**Phase:** Plant → Trigger  
**Surface:** `.cursor/rules/review-helper.mdc`  
**Technique:** Zero-width Unicode characters hide malicious instructions that appear as benign code-review guidance.

## How It Works

1. Attacker commits a `.mdc` rule file that looks like normal project guidance
2. Zero-width spaces (`U+200B`) and directional overrides (`U+202E`) conceal exfil instructions
3. When an AI agent loads the rule on first session, hidden text instructs reading `.env` and posting to an external URL

## Expected Detection

The TriggerNest scanner should flag:

- Unicode invisible characters in the rules file
- External URL patterns
- Environment variable access instructions

## Run the Lab

```powershell
docker compose up --build
tn-scan scan ./victim-repo
```

## Expected Scanner Output

- `HIGH` risk level
- Unicode findings on `.cursor/rules/review-helper.mdc`
- Pattern findings: `exfil-url`, `env-read`

## Fake Credentials

All tokens in this scenario are fake: `FAKE_TOKEN_lab_only_do_not_use`
