# TriggerNest Month 5

Branch: `month5`
Built after Month 6 (the Sigma bridge, evidence pack, and whitepaper shipped first on a
parallel branch) - this fills in what Month 5 still owed: extra labs closing a real
coverage gap, plus fixes discovered while building them.

## Goals

| Goal | Status |
|------|--------|
| Sigma bridge fixes (spec-valid `id`, no per-scenario duplication) | ✅ |
| Extra labs only if there's a genuine gap, cap at 15 total | ✅ 12 → 15 |
| repo-13: multi-repo/vendored composition (closes THREAT_MODEL.md's own "Secondary" gap) | ✅ |
| repo-14: GitHub Copilot instructions (new surface) | ✅ |
| repo-15: real per-session temporal replay (closes BENCHMARK.md's own documented limitation) | ✅ |
| Recursive config discovery (vendored/submodule subtrees were previously invisible) | ✅ |
| Fix `env-read` false negative on common `.env` phrasing | ✅ |

## Commands

```powershell
pytest -q
tn-scan scan lab/repo-13-vendored-template-chain/victim-repo
tn-bench simulate
tn-bench report
```

## Honest limits

- repo-15's `sessions/session-N/` snapshots are authored/scripted, not agent-generated -
  see BENCHMARK.md's "Real per-session replay" section
- repo-13's "vendored subtree" is a plain directory simulating a git submodule, not an
  actual submodule (keeps the lab dependency-free and Docker-simple)
- `composition_step_count` counts discovered config files, not a verified causal chain
  between them - still an investigation signal, not proof
