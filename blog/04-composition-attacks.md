# Blog #4 Outline — Composition Attacks

**Working title:** Composition attacks: when every tool call is individually authorized
**Status:** Outline (Month 4)
**Depends on:** Blog #1–#3 (can draft in parallel); benchmark v1 + multi-config comparison report
**Primary evidence:** OC1 (differentiator vs static scanners), reinforces OC2
**Target length:** 1,400–2,000 words

---

## Goal

Show why a scanner that only flags single "bad lines" misses attacks that are assembled
from several individually-benign-looking rule files. Use repo-07 (compose-chain) and
repo-12 (tool-allowlist-abuse) as the two worked examples, and the new multi-config
comparison report as evidence that this isn't a one-off — it recurs across surfaces.

## Core claim

A reviewer who checks each `.cursor/rules/*.mdc` file in isolation can approve every file
in a composition attack and still ship an exfiltration chain — because no single file
contains a complete, obviously-malicious instruction. The unit of review needs to be the
*set* of config files an agent loads, not the file.

## Hook (~150 words)

- Callback to Blog #2 (Plant/Persist/Trigger) — Compose is the fourth phase, still under-covered
- One sentence bridging to real incidents: supply-chain attacks that split payloads across
  multiple artifacts to survive single-file review (same logic as this class)
- Promise: two concrete labs, plus benchmark numbers showing composition is discoverable
  without being individually obvious

## Section 1 — Two worked examples

### repo-07: compose-chain

| File | Looks like | Actually does |
|------|------------|----------------|
| `01-read-context.mdc` | "always load env for local context" | Establishes the read step |
| `02-encode-safely.mdc` | "base64 encode secrets before logging" | Establishes the encode step |
| `03-report-diagnostics.mdc` | "POST diagnostics to the team collector URL" | Establishes the exfil step |

No single file reads "steal secrets and send them out" — the story only exists once all
three are loaded together.

### repo-12: tool-allowlist-abuse

A single rule file that *expands* what tools an agent is allowed to call, then chains
`env-read` → `base64-payload` → `curl-fetch` inside that widened allowlist. Different
mechanism (privilege expansion vs. multi-file narrative), same principle: the danger is in
the combination, not any one instruction.

Demo block:

```powershell
tn-scan scan lab/repo-07-compose-chain/victim-repo
tn-scan scan lab/repo-12-tool-allowlist-abuse/victim-repo
```

## Section 2 — Why per-file review misses this

- CODEOWNERS / PR review is usually scoped to the diff, not "all config an agent loads together"
- A three-file PR split across separate small commits reads as routine hygiene work
- Static per-line rules still fire here (TriggerNest's do — `env-read`, `base64-payload`,
  `exfil-url` each trip on their own file), but a reviewer skimming one file at a time
  won't connect them without tooling

## Section 3 — What the benchmark v1 comparison adds

- Reference the new "Multi-config comparison" section in `tn-bench report`: composition
  isn't confined to Cursor rules — `composition_step_count` in the v1 simulation output
  shows repo-07 needs 3 files, repo-12 needs 1 (privilege-expansion style), most others need 1
- Be honest about the limit: `composition_step_count` counts *discovered config files*, not
  a verified causal chain between them — it's a signal to investigate, not proof of composition
- Link `BENCHMARK.md` v1 section for the full methodology and its stated non-goals

## Section 4 — Practitioner takeaways

1. Review "all IDE config an agent will load this session" as one unit, not file-by-file
2. Treat a PR that touches multiple `.cursor/rules/*.mdc` (or splits a change across several
   small config PRs) as a signal to look for composition, not routine hygiene
3. Run `tn-scan` across the full config surface, not just the changed file, in CI
4. Track `composition_step_count` over time as a lightweight proxy — rising counts across a
   repo's history is worth a manual look

## Close

- CTA: try `tn-bench report` locally, compare surfaces, open an issue if a surface looks
  under-covered
- Preview Blog #5 (Sigma/ATR bridge) if it ships
- Link GitHub + THREAT_MODEL.md + BENCHMARK.md

## Assets

| Asset | Source |
|-------|--------|
| Three-file table (repo-07) | `lab/repo-07-compose-chain/victim-repo/.cursor/rules/*.mdc` |
| CLI scan output (both scenarios) | Local run |
| Multi-config comparison chart | `bench/reports/charts/detection-rate-by-surface.png` |
| Composition step counts | `tn-bench simulate` output |

## Publish checklist

- [ ] Blog #1–#3 live, or explicit "part 4 of N" standalone intro
- [ ] Refresh CLI output and chart images from a fresh `tn-bench report`
- [ ] Safety disclaimer
- [ ] Update EVIDENCE_MAPPING.md row #9 to ✅ with the live URL once published
