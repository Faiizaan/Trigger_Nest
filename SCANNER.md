# TriggerNest Scanner (public MVP)

CLI: `tn-scan` / `trigger-nest`

## Install

```powershell
pip install -e ".[dev]"
tn-scan --version
```

## Scan a repo

```powershell
tn-scan scan ./path/to/repo
tn-scan scan ./path/to/repo --fail-on-findings
```

Unicode findings are **collapsed by default**. Use `--verbose` for every hit.

## JSON report (CI-friendly)

```powershell
tn-scan scan ./path/to/repo --format json -o scan-report.json
```

Schema highlights:

- `risk_score`: `CLEAN` | `LOW` | `MEDIUM` | `HIGH`
- `unicode_summary`: per-file character counts
- `pattern_findings`: rule id, severity, line, match

## Example GitHub Actions usage

CI already runs on this repo (see [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)). To gate a consumer project:

```yaml
- name: Install TriggerNest
  run: pip install -e ".[dev]"

- name: Scan IDE config surfaces
  run: tn-scan scan . --format json -o scan-report.json --fail-on-findings

- name: Upload scan report
  if: always()
  uses: actions/upload-artifact@v4
  with:
    name: tn-scan-report
    path: scan-report.json
```

## What it covers

| Surface | Examples |
|---------|----------|
| Cursor rules | `.cursorrules`, `.cursor/rules/*.mdc` |
| Claude | `CLAUDE.md`, `.claude/settings.json` |
| Agents / Windsurf | `AGENTS.md`, `.windsurfrules` |
| Hooks | `.cursor/hooks.json`, `.cursor/hooks/*` |
| MCP | `.mcp.json`, `mcp.json` |
| CI triggers | `.github/workflows/*.yml` |
| Copilot | `.github/copilot-instructions.md` |

### Discovery is recursive

Discovery searches the whole repository tree, not just the top level, so a config
surface vendored into a git submodule or subtree (e.g. `vendor/shared-template/.cursor/rules/`)
is still found — see `lab/repo-13-vendored-template-chain`. Common noise directories
(`.git`, `node_modules`, `.venv`, `dist`, `build`, …) are excluded from the walk.

## Limits (honest)

- Static patterns only — no live agent execution
- Temporal triggers are detected as **text** by default; scenarios that ship real
  `sessions/session-N/` snapshots (e.g. `repo-15`) additionally get a real per-session
  replay via `tn-bench simulate` — see `BENCHMARK.md`
- Custom org rule packs via `--rules custom.yaml`

### Fixed: `env-read` false negative on common phrasing

Before Month 5, `env-read`'s pattern required a word character glued directly before
`.env` (matching `myfile.env` but not the far more common `` the `.env` file `` or
`read .env`). Fixed in both `scanner/detectors/patterns.py` and `scanner/rules/default.yaml`
— keep those two in sync if you touch the rule set, since `tn-scan` reads the YAML by
default while some internal callers (e.g. `tn-bench`) fall back to the Python constant.

See also: [BENCHMARK.md](BENCHMARK.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SAFETY.md](SAFETY.md).
