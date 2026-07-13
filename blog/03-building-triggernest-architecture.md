# Building TriggerNest: architecture of a temporal attack lab

**Status:** Full draft (Month 6) — ready to paste into Medium/Hashnode  
**Series:** TriggerNest technical blogs (#3)  
**Evidence:** OC2 + OC3  

---

## Safety disclaimer

TriggerNest labs use fake credentials and are for authorized security testing only. Do not run attack scenarios against systems you do not own.

## Hook

Red teams have DVWA for web flaws and countless Kubernetes playgrounds — but when an AI coding agent loads `.cursor/rules` or `CLAUDE.md`, most teams still treat those files as “docs.” That mismatch is how dormant repository-config attacks survive review.

TriggerNest is my attempt to build the missing piece: a **practitioner lab** with scenarios, a scanner, and a benchmark you can reproduce on a laptop. This post is the architecture tour.

## What TriggerNest is (and is not)

**Is:** an open lab + static scanner + scored report + starter Sigma export for repo-delivered IDE-config attacks.  
**Is not:** a claim that nobody else works on IDE rule security. Adjacent tools and papers exist; the wedge is an integrated, safe, DVWA-style workflow.

Repo: https://github.com/Faiizaan/Trigger_Nest

## System overview

```
lab/*/victim-repo → tn-scan → findings JSON
                        ↓
                   tn-bench report / simulate
                        ↓
                   markdown report + charts
                        ↓
                   tn-bridge → Sigma YAML starters
```

| Module | Job |
|--------|-----|
| `lab/` | Authorized vulnerable fixtures (+ optional Docker) |
| `scanner/` | Deterministic Unicode + pattern detection |
| `bench/` | Scoring, FP baselines, multi-config comparison |
| `bridge/` | Finding → experimental Sigma rules |

## Scenario design principles

1. **Fake secrets only** — `FAKE_TOKEN_lab_only_do_not_use`  
2. **One primary surface** per scenario where possible  
3. **Document expected signals** in `SCENARIO.md`  
4. **Compose on purpose** — split attacks across files (repo-07) when teaching composition  
5. **Isolation** — Docker networks for demos; scanning works without Docker  

Twelve scenarios cover stego rules, hooks, MCP, CLAUDE.md, AGENTS.md, workflows, Windsurf rules, and tool-allowlist abuse.

## Detection architecture

The scanner discovers IDE config paths, then runs:

- Invisible / bidi Unicode analysis (collapsed summaries by default)  
- YAML rule packs (`scanner/rules/default.yaml`) for exfil URLs, curl, env reads, session triggers, prompt overrides, MCP, hooks  

JSON output supports CI:

```powershell
tn-scan scan . --format json -o scan-report.json --fail-on-findings
```

Honest limit: this is **static**. Temporal triggers are detected as text, not by sleeping through five live agent sessions.

## The benchmark loop

```powershell
tn-bench report
```

Headline snapshot from the Month 6 pack:

- Known-bad detection **12/12**  
- Mean score **~95.3**  
- **3** benign fixtures remain CLEAN  
- Scripted simulation: 5/5 deterministic replays per scenario  

CI fails the build if detection rate drops or benign fixtures get dirty. That is deliberate: a lab that silently regresses is worse than no lab.

## What we built next in the roadmap

- Scripted simulation + multi-config comparison (Month 4)  
- Sigma bridge v0 + evidence pack / whitepaper (Month 6)  
- Still optional later: live IDE adapters with cost controls  

## Takeaways

If you only copy one idea from TriggerNest, copy this: **put IDE config in the same mental bucket as executable policy**, give people fixtures they can run, and measure your detector against those fixtures in CI.

## Links

- Threat model: `THREAT_MODEL.md`  
- Benchmark method: `BENCHMARK.md` / `bench/reports/BENCHMARK_REPORT_V1.md`  
- Scanner guide: `SCANNER.md`  
- Whitepaper: `docs/whitepaper-v1.md`  

## Publish checklist

- [ ] Paste into platform; add cover image if desired  
- [ ] Refresh numbers from a fresh `tn-bench report`  
- [ ] Add live URL to `EVIDENCE_MAPPING.md`  
- [ ] Cross-link Blog #1 / #2 when those are live  
