# Blog #1 Outline — Your `.cursorrules` file is executable code

**Working title:** Your `.cursorrules` file is executable code — and nobody is reviewing it  
**Status:** Outline only (publish Week 2)  
**Primary evidence:** OC2 (recognition beyond the job); supports OC1 narrative  
**Target length:** 1,200–1,800 words  
**Platforms:** Medium / Hashnode / personal site (pick one primary; cross-post later)

---

## Goal

Show a concrete, reproducible problem: repo-delivered IDE rules can hide instructions that agents treat as trusted. Introduce TriggerNest as the lab/scanner that makes this testable — without overclaiming “first” or “unpublished.”

## Audience

- Security engineers / red teamers
- Platform / AppSec people evaluating AI coding tools
- Tech Nation-style assessors skimming for substance

## Core claim (one sentence)

`.cursor/rules` and similar files are not docs — they are high-privilege instructions that ship with the repo and rarely get the same review as application code.

## Hook (open with a real incident, ~150 words)

Pick **one** primary story:

1. **Miasma** (supply-chain / AI tooling worm context, June 2026), or  
2. **CSA TrapDoor** (multi-ecosystem AI supply-chain research note)

Then bridge: attackers do not need to poison model weights if they can plant durable config in the repo the agent loads every session.

## Section 1 — What actually gets loaded

- Surfaces: `.cursorrules`, `.cursor/rules/*.mdc`, `CLAUDE.md`, hooks, MCP config
- Why review misses them: look like markdown; no CI lint; not in typical SAST paths
- Map lightly to OWASP Agentic trust boundaries (B2/B3/B4) — one short paragraph

## Section 2 — Demo: Unicode stego in a “review helper” rule

Walk through **repo-01** (no Docker required):

1. Show the *visible* benign rule text  
2. Reveal zero-width / bidi chars hiding exfil guidance  
3. Run:

   ```powershell
   tn-scan scan lab/repo-01-unicode-stego/victim-repo
   ```

4. Paste a short CLI excerpt (HIGH risk, Unicode + `exfil-url`)

**Safety box:** Fake tokens only; authorized lab; link [SAFETY.md](../SAFETY.md).

## Section 3 — Why “one-shot” review fails

Tease **repo-05** (dormant session trigger):

- Benign for sessions 1–4; payload after session count ≥ 5  
- Static PR review of day-1 content can miss temporal triggers  
- This is the Plant → Persist → Trigger story (one paragraph; full series in Blog #2)

## Section 4 — What TriggerNest is (and is not)

**Is:** open lab + scanner + (later) benchmark for repo-config dormant attacks  
**Is not:** a claim that no one else works on IDE rule security (cite ide-rule-detector / PayloadGuard as adjacent work)  
**Differentiator for v1:** reproducible scenarios + temporal angle + practitioner docs

Link: https://github.com/Faiizaan/Trigger_Nest

## Section 5 — What to do this week (practitioner takeaways)

1. Inventory IDE config files in every sensitive repo  
2. Add path-based review (CODEOWNERS / required reviewers) for `.cursor/**`, `CLAUDE.md`  
3. Run `tn-scan` in CI as a starting gate (not a silver bullet)  
4. Treat agent rules like executable policy, not documentation

## Close

- Preview Blog #2: Plant / Persist / Trigger  
- Soft CTA: star/fork the repo; report false positives via issues  
- Optional: “I’m building this in public as part of a broader AI IDE security research line”

## Assets to prepare before publish

| Asset | Source |
|-------|--------|
| Screenshot / terminal capture of `tn-scan` on repo-01 | Local run |
| Side-by-side: visible vs decoded rule text | `lab/repo-01-unicode-stego/.../review-helper.mdc` |
| Short threat diagram (Plant → Trigger) | From THREAT_MODEL.md |
| Links | TrapDoor / Miasma, OWASP trust boundaries, GitHub repo |

## SEO / tags (draft)

`AI security`, `Cursor`, `supply chain`, `prompt injection`, `AppSec`, `red team`, `agentic AI`

## Publish checklist (Week 2)

- [ ] Pick primary platform account  
- [ ] Final title + subtitle  
- [ ] Run scanner once more; refresh CLI snippet  
- [ ] Safety disclaimer in post  
- [ ] Link GitHub + THREAT_MODEL.md  
- [ ] Cross-link from repo README  
- [ ] Update [EVIDENCE_MAPPING.md](../EVIDENCE_MAPPING.md) row #6 to ✅ after live URL exists
