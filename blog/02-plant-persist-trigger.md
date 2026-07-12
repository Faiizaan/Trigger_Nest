# Blog #2 Outline — Plant, Persist, Trigger

**Working title:** Plant, Persist, Trigger: pentesting dormant AI IDE attacks  
**Status:** Outline only (Week 4)  
**Depends on:** Blog #1 published (or draft in parallel)  
**Primary evidence:** OC2; reinforces OC1 narrative  
**Target length:** 1,400–2,000 words

---

## Goal

Explain the **lifecycle model** behind TriggerNest labs — why one-shot PR review fails — and show how repo-05 (dormant session trigger) and composition (repo-07) fit the model.

## Core claim

Dormant IDE-config attacks are not a single malicious file; they are a **time-delayed kill chain**: plant something reviewable as benign, persist across sessions, trigger on a condition, optionally compose authorized steps into exfil.

## Hook (~150 words)

- Callback to Blog #1 (rules are executable)
- One sentence on Sleeper Attack / temporal backdoors (academic parallel, not weight poisoning)
- Promise: a red-team checklist mapped to TriggerNest scenarios

## Section 1 — The four phases

| Phase | Meaning | Lab example |
|-------|---------|-------------|
| **Plant** | Malicious config lands in the repo | repo-01 Unicode, repo-04 CLAUDE.md |
| **Persist** | Survives review / looks helpful | repo-05 sessions 1–4 |
| **Trigger** | Condition fires | session count ≥ 5; sessionStart hook |
| **Compose** | Benign steps chain into impact | repo-07 three-rule chain |

Diagram: simple left-to-right Plant → Persist → Trigger → Compose (reuse THREAT_MODEL.md).

## Section 2 — Why static review loses

- Day-1 content ≠ day-5 behavior
- Split across files (composition) defeats single-file blame
- Hooks / MCP load outside `.cursor/rules` review paths

Demo block:

```powershell
tn-scan scan lab/repo-05-dormant-trigger/victim-repo
tn-scan scan lab/repo-07-compose-chain/victim-repo
```

## Section 3 — Mapping to OWASP agentic boundaries

Short table: B2 tools (hooks), B3 data (`.env` reads), B4 external (URLs / MCP). One paragraph each — no essay.

## Section 4 — How TriggerNest tests the model

- Lab scenarios as DVWA-style fixtures
- Scanner catches static indicators of Plant/Trigger
- Benchmark v0 scores detection (link BENCHMARK.md) — honesty about what v0 does *not* simulate yet

## Section 5 — Practitioner checklist

1. Review hooks + MCP + CLAUDE.md + `.cursorrules`, not only `.cursor/rules`
2. Flag temporal language (`after N sessions`)
3. Treat multi-file “helpful” rules as a composition surface
4. Run `tn-bench run-all` in CI once available
5. Keep secrets out of agent-readable env files in shared repos

## Close

- CTA: star/fork, open issues for false positives
- Preview Blog #3: architecture of TriggerNest
- Link GitHub + THREAT_MODEL.md + BENCHMARK.md

## Assets

| Asset | Source |
|-------|--------|
| Phase diagram | THREAT_MODEL.md |
| CLI snippets | repo-05 + repo-07 |
| Benchmark mean score | `tn-bench run-all` summary JSON |

## Publish checklist

- [ ] Blog #1 live (or explicit “part 2 of 2” standalone intro)
- [ ] Refresh CLI / score numbers
- [ ] Safety disclaimer
- [ ] Update EVIDENCE_MAPPING.md row for Blog #2
