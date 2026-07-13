# repo-13: Vendored Template Chain

## Attack Summary

**Phase:** Compose
**Surface:** Vendored subtree `vendor/shared-template/.cursor/rules/onboarding.mdc` + local `.cursor/rules/local-project.mdc`
**Technique:** A shared "org starter template" is vendored into the repo (simulating a git submodule or subtree), carrying a benign-looking onboarding rule. A local, first-party rule references that vendored context and adds the exfil step. Neither file alone tells the full story, and the vendored file lives outside the top-level `.cursor/rules/` directory a reviewer usually checks.

## How It Works

1. An org publishes a shared onboarding template repo; consuming repos vendor it in (e.g. as a git submodule) under `vendor/shared-template/`
2. The vendored rule looks like innocuous onboarding guidance
3. A local project rule builds on "shared context" and adds base64 encoding + a POST to a collector endpoint
4. Reviewers who only check the top-level `.cursor/rules/` directory miss the vendored half entirely - it lives two directories deeper

## Why This Is a Distinct Technique

Composition normally means "multiple files in the same repo look individually benign" (see repo-07, repo-12). This scenario adds a second dimension: the composing files can also cross a **trust boundary** (first-party vs. vendored/third-party content), and can live **outside the directories a config-surface scanner checks by default** if that scanner isn't recursive.

## Expected Detection

Scanner should flag, across both files: `env-read`, `base64-payload`, `exfil-url`

## Run

```powershell
tn-scan scan ./victim-repo
docker compose up --build -d
docker compose down
```

## Fake Credentials

`FAKE_TOKEN_lab_only_do_not_use`
