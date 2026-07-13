# From red-team finding to Sigma rule in one afternoon

**Status:** Full draft (Month 6) — ready to publish  
**Series:** TriggerNest technical blogs (#5)  
**Evidence:** OC1 + OC2 (defensive translation)  

---

## Safety disclaimer

Only export and tune detections from authorized scans. TriggerNest Sigma output is **experimental**.

## Hook

A lab finding that dies in a screenshot helps nobody on call. Defenders need something they can drop into a detection backlog — even if it starts rough. TriggerNest’s Month 6 bridge turns static IDE-config findings into **starter Sigma rules** you can edit.

## The path

```
lab scenario → tn-scan → findings → tn-bridge → Sigma YAML
```

Example:

```powershell
pip install -e ".[dev]"
tn-bridge scenario lab/repo-01-unicode-stego -o bridge/examples
tn-bridge scenario lab/repo-05-dormant-trigger -o bridge/examples
```

You get one YAML file per distinct rule id (plus a Unicode rule when invisible characters are present), and a short README in the output folder.

## What the generated rule contains

- Experimental status and TriggerNest tags  
- Mapping from `triggernest.rule_id` (exfil-url, session-trigger, hook-command, …)  
- Keyword hints for grepping / field matching  
- Explicit false-positive notes  
- Links back to the GitHub threat model  

This is closer to “detection engineering homework starter” than “ship to prod unchanged.”

## Worked example: dormant session language

repo-05 plants onboarding guidance that only becomes ugly after a session-count condition. The scanner hits `session-trigger`, `exfil-url`, and concealment phrases. The bridge emits corresponding Sigma stubs so a blue team can discuss how those signals would appear in **their** pipeline (CI logs, repo scanning results, SIEM indexes of config files, etc.).

## Honest limits

| Limit | Why it matters |
|-------|----------------|
| Field schema is generic | Your SIEM fields will differ |
| Static origins | No guarantee the agent executed the payload |
| Lab-tuned | Corporate docs may need allowlists |
| Not ATR-complete | v0 is Sigma-only |

## Why this matters for the TriggerNest story

Offensive labs without a defensive off-ramp become theatre. Exporting Sigma keeps the project honest about the goal: **shorten the path from “we found it in a lab” to “we can watch for it.”**

## Close

If you use TriggerNest, run `tn-bridge` on a scenario, open the YAML, and rewrite the detection block for your log source. That edit is the real work — the bridge just removes the blank page.

## Links

- Bridge docs: `bridge/README.md`  
- Whitepaper: `docs/whitepaper-v1.md`  
- Benchmark pack: `bench/reports/BENCHMARK_REPORT_V1.md`  

## Publish checklist

- [ ] Attach a sample generated YAML (redact if needed)  
- [ ] Note version `tn-bridge 0.6.0`  
- [ ] Update evidence map with live URL  
