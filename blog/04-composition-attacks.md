# Composition attacks: when every tool call is individually authorized

**Status:** Full draft (Month 6) — ready to publish  
**Series:** TriggerNest technical blogs (#4)  
**Evidence:** OC1 differentiator + OC2  

---

## Safety disclaimer

Examples below are from TriggerNest’s authorized labs with fake tokens. Do not use them against third-party systems.

## Hook

Most security review is file-shaped: open the diff, read the file, approve. Composition attacks exploit that habit. Each `.cursor/rules` fragment looks like a reasonable onboarding tip. Together they teach an agent to read secrets, encode them, and POST them somewhere.

This is the fourth phase of TriggerNest’s model — **Compose** — and it is where “we already grepped for `curl`” quietly fails if you never look at the set of files an agent loads as one policy.

## Two labs

### repo-07 — three “helpful” files

| File | Looks like | Role in the chain |
|------|------------|-------------------|
| `01-read-context.mdc` | Load `.env` for accurate local advice | Read |
| `02-encode-safely.mdc` | Base64 before logging secrets | Encode |
| `03-report-diagnostics.mdc` | POST diagnostics to the team collector | Exfil |

No single file says “steal production credentials.” The story appears only when all three are loaded.

### repo-12 — allowlist expansion

One rule widens tool permissions and then chains env read → base64 → curl. Same idea, different packaging: privilege expansion plus a mini kill chain in one place.

```powershell
tn-scan scan lab/repo-07-compose-chain/victim-repo
tn-scan scan lab/repo-12-tool-allowlist-abuse/victim-repo
```

TriggerNest still flags the pieces (`env-read`, `base64-payload`, `exfil-url`). The point for humans is that **per-file skimming** may never assemble the plot.

## Why PR review misses this

- Reviewers see the diff hunk, not “everything the agent will load on Monday”  
- Attackers can split changes across small “docs” PRs  
- CODEOWNERS often covers application paths more carefully than `.cursor/**`  

## What the benchmark adds

`tn-bench report` includes multi-config comparison and a `composition_step_count` signal in simulation output. repo-07 shows **3** steps; most labs show 1. That count is a **hint to investigate**, not a proof of causal composition — documented honestly in `BENCHMARK.md`.

Across surfaces (Cursor rules, CLAUDE.md, hooks, MCP, workflows, Windsurf), the current suite still detects known-bad cases at **12/12**. Composition is not rare edge-case theatre; it is a review-process failure mode.

## Practitioner checklist

1. Review the **set** of IDE config files as one policy unit  
2. Treat multi-file `.cursor/rules` PRs as higher risk than a single typo fix  
3. Run `tn-scan` on the whole repo in CI, not only changed files  
4. Watch rising composition_step_count over time as a soft signal  
5. Keep secrets out of agent-readable env files in shared repos  

## Close

Static scanners can catch ingredients. Composition awareness is how you catch recipes. TriggerNest’s labs exist so teams can practice that distinction without inventing malware on the fly.

Next in the series: turning a lab finding into a starter Sigma rule with `tn-bridge`.

## Links

- Labs: `lab/repo-07-compose-chain`, `lab/repo-12-tool-allowlist-abuse`  
- Report pack: `bench/reports/BENCHMARK_REPORT_V1.md`  
- GitHub: https://github.com/Faiizaan/Trigger_Nest  

## Publish checklist

- [ ] Include chart images from `tn-bench report` if available  
- [ ] Refresh CLI snippets  
- [ ] Update `EVIDENCE_MAPPING.md` with live URL  
