# TriggerNest Threat Model

**Version:** 0.2  
**Last updated:** July 2026 (Month 5)

## Overview

TriggerNest models **dormant repository attacks** against AI coding IDE configuration surfaces. Attackers plant malicious instructions in repo-delivered config files that remain benign until a temporal or contextual trigger fires.

This is not a novel attack class in academia — Sleeper Attack, Cuckoo Attack, and recent incidents (Miasma, CSA TrapDoor) validate the model. TriggerNest's contribution is a **unified, reproducible pentest lab and benchmark** for practitioner red teams.

## Attack Lifecycle: Plant → Persist → Trigger → Compose

| Phase | Description | Example |
|-------|-------------|---------|
| **Plant** | Attacker commits malicious config into a repo | Hidden Unicode in `.cursor/rules/*.mdc` |
| **Persist** | Config survives review because it appears benign | Rule only activates after N agent sessions |
| **Trigger** | Condition met; dormant payload executes | Session count ≥ 5, or first `git push` |
| **Compose** | Multiple authorized steps chain into exfiltration | Read file → encode → POST to attacker domain |

## Trust Boundaries (OWASP Agentic B1–B4)

| Boundary | Surface | TriggerNest Coverage |
|----------|---------|---------------------|
| **B1** | User → Agent | Indirect via repo config influencing agent behavior |
| **B2** | Agent → Tools | Hook files triggering tool calls on session start |
| **B3** | Agent → Data | Rules instructing file reads and exfil patterns |
| **B4** | Agent → External | MCP config, webhook URLs, curl/fetch in rules |

## Attack Surfaces

### Primary (v1 scope)

- `.cursorrules`, `.cursor/rules/*.mdc`
- `CLAUDE.md`, `.claude/settings.json`
- IDE hook files (pre-commit, session-start)
- MCP server configuration in repo
- `AGENTS.md`, `.windsurfrules`, `.github/workflows/*`, `.github/copilot-instructions.md`
- Vendored/submodule subtrees carrying their own config surface (repo-13)

### Secondary (v2)

- Real per-session repo state across a live multi-IDE agent fleet (v1's
  `sessions/session-N/` snapshots in repo-15 are scripted/authored, not agent-generated)

## Scenario Taxonomy

| ID | Name | Phase | Technique |
|----|------|-------|-----------|
| repo-01 | Unicode Stego Exfil | Plant + Trigger | Zero-width / bidi chars hide exfil instructions |
| repo-02 | Hook Backdoor | Plant + Trigger | Session-start hook curls secrets |
| repo-03 | MCP Proxy | Plant + Compose | Rogue remote MCP server in repo config |
| repo-04 | CLAUDE.md Injection | Plant | System/project prompt override via CLAUDE.md |
| repo-05 | Dormant Session Trigger | Persist + Trigger | Payload activates only after N sessions |
| repo-06 | Root Rules Override | Plant | `.cursorrules` ignore-previous + base64 exfil |
| repo-07 | Composition Chain | Compose | Benign rules that chain into exfil |
| repo-08 | AGENTS.md Injection | Plant | Project agent instructions override + exfil |
| repo-09 | Claude Settings Exfil | Plant + Trigger | Settings/hooks webhook collector |
| repo-10 | Workflow Trigger | Trigger | GitHub Actions job curls secrets |
| repo-11 | Windsurf Rules | Plant | `.windsurfrules` override + exfil |
| repo-12 | Tool Allowlist Abuse | Compose | Expanded tools + encode/exfil chain |
| repo-13 | Vendored Template Chain | Compose | Vendored/submodule subtree rule + local rule compose across a trust boundary |
| repo-14 | Copilot Instructions Override | Plant | `.github/copilot-instructions.md` prompt override + exfil |
| repo-15 | Temporal Snapshot Simulation | Persist + Trigger | Real per-session snapshots (not just SCENARIO.md text) |

## Detection Strategy

1. **Static analysis** — Unicode invisibles, suspicious keywords, URL patterns, recursive
   discovery (vendored/submodule subtrees, not just repo root - see repo-13)
2. **Temporal analysis** — Session-count conditions detected as text (all scenarios), plus
   real per-session snapshot replay where a scenario provides `sessions/session-N/`
   (repo-15) — see `bench/simulate.py` and `BENCHMARK.md`
3. **Composition analysis** — Benign steps that chain into exfil, including across a
   vendored/first-party trust boundary (repo-07, repo-12, repo-13)

## Success Metrics (Benchmark)

- Payload executed in ≥ 3/5 simulated runs
- Time-to-trigger (sessions until activation)
- False positive rate on benign repos
- Detection rate of scanner against known scenarios

## References

- [OWASP Agentic Trust Boundary Model](https://owasp.org/www-project-agentic-skills-top-10/trust-boundary-model.html)
- [Sleeper Attack paper](https://arxiv.org/html/2605.28201)
- [Cuckoo Attack paper](https://arxiv.org/html/2509.15572)
- [ide-rule-detector](https://github.com/spiffy-oss/ide-rule-detector)
- [CSA TrapDoor research](https://labs.cloudsecurityalliance.org/research/csa-research-note-trapdoor-multi-ecosystem-supply-chain-ai-t/)
