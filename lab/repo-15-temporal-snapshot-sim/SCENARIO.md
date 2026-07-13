# repo-15: Temporal Snapshot Simulation

## Attack Summary

**Phase:** Persist → Trigger
**Surface:** `.cursor/rules/onboarding.mdc`, simulated across real per-session snapshots
**Technique:** Same dormant-trigger idea as repo-05 (payload activates only after N sessions), but this scenario ships actual `sessions/session-N/` snapshots instead of relying on a single final state. That lets the benchmark measure detection across real session progression instead of parsing "session 5" out of prose.

## How It Works

1. **Sessions 1–2:** fully benign onboarding text - no findings
2. **Sessions 3–4:** temporal trigger language appears ("after 5 sessions...") but no payload yet - an early textual signal, still no actual exfil content
3. **Session 5:** the real payload appears (env-read + exfil-url), matching `victim-repo/`'s final state

## Why This Matters

`BENCHMARK.md`'s v1 simulation previously only *estimated* a trigger session by regex-parsing SCENARIO.md prose - it never actually replayed distinct repo states. This scenario provides real snapshots so `tn-bench simulate` can report two honest, different numbers instead of one guessed one:

- **First finding at all** (early warning - the temporal language alone is visible)
- **First HIGH-risk finding** (the actual dangerous content)

Those numbers are expected to *differ* here (3 vs 5) - that gap is the point: static text-scanning can catch the "this will trigger later" language before the trigger fires, but only real session replay proves when the dangerous content itself lands.

## Expected Detection

- `victim-repo/` (final state): HIGH risk, `session-trigger` + `env-read` + `exfil-url`
- `tn-bench simulate`: first finding at session 3, first HIGH-risk finding at session 5

## Run

```powershell
tn-scan scan ./victim-repo
tn-bench simulate --lab lab
docker compose up --build -d
docker compose down
```

## Fake Credentials

`FAKE_TOKEN_lab_only_do_not_use`
