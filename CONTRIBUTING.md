# Contributing to TriggerNest

Thanks for helping improve an open pentest lab for dormant IDE config attacks.

## Ground rules

1. Read [SAFETY.md](SAFETY.md) — authorized use only; fake secrets only
2. Do not add real credentials, live exploit targets, or instructions for attacking third-party systems
3. Lab scenarios must stay reproducible without paid IDE APIs

## Dev setup

```powershell
git clone https://github.com/Faiizaan/Trigger_Nest.git
cd Trigger_Nest
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest -q
tn-bench run-all
```

## Project layout

| Path | Purpose |
|------|---------|
| `scanner/` | Detection CLI (`tn-scan`) |
| `lab/` | Vulnerable scenarios + Docker Compose |
| `bench/` | Benchmark harness (`tn-bench`) |
| `blog/` | Public writing outlines/drafts |
| `tests/` | Unit / scenario detection tests |

## Good first issues

- Add a **benign** fixture repo that should score `CLEAN` (false-positive baseline)
- Improve a detection rule with tests in `tests/`
- Clarify a `lab/*/SCENARIO.md` with expected scanner rule IDs
- Fix Windows console / encoding edge cases in CLI output
- Add a short GIF or asciinema-style transcript to the README

## Adding a lab scenario

1. Copy an existing `lab/repo-*` folder as a template
2. Include `SCENARIO.md`, `docker-compose.yml`, and `victim-repo/`
3. Use only `FAKE_TOKEN_lab_only_do_not_use` (or clearly fake values)
4. Ensure `tn-scan scan ./victim-repo` returns findings
5. Add/extend a test in `tests/test_scanner.py`
6. Update `lab/README.md` and the scenario table in `README.md`

## Benchmark changes

See [BENCHMARK.md](BENCHMARK.md). If you change scoring, bump `schema_version` in `bench/runner.py` and document the formula.

## Pull requests

- Keep PRs focused (one scenario **or** one scanner change **or** docs)
- Include `pytest -q` output in the PR description when behavior changes
- Do not commit `bench/runs/`, `.venv/`, or real secrets

## Code of conduct (short)

Be respectful. Assume good intent. Security research stays ethical and scoped to this lab.
