# Personal statement draft — UK Global Talent (Exceptional Promise)

**Status:** Draft for editing — replace all `[brackets]` with your facts  
**Length target:** typically 1,000–1,500 words for the full statement (trim to programme guidance)

---

## Opening

I am applying under the **Exceptional Promise** route in Digital Technology. My work sits at the intersection of software engineering, cyber security, and AI-assisted development. I created **TriggerNest**, an open-source pentest laboratory and benchmark for **dormant repository-delivered attacks** against AI coding IDE configuration surfaces such as Cursor rules, Claude Code project files, hooks, and MCP configuration.

## Background

I completed an [MSc in Cyber Security / related, institution, year — e.g. London 2023] and have [N years] of professional experience as a [role: developer / security engineer / consultant]. That combination — building systems and attacking them — shaped TriggerNest: the project is designed for practitioners who need reproducible labs, not only academic proofs of concept.

## The problem

Organisations are adopting AI coding agents that automatically load instructions from the repository. Those files are treated like documentation, yet they function as **high-privilege policy** for the agent. Attackers can plant instructions that look benign in a pull request, persist across sessions, and trigger later — or compose several “helpful” rules into an exfiltration chain. Adjacent research and industry notes (for example work on IDE rule detection, AI supply-chain traps, and temporal backdoor literature) show the topic is active; what was missing for red teams was a **unified, safe, reproducible lab and benchmark** focused on repo-config kill chains.

## What I built

TriggerNest provides:

1. A **threat model** (Plant → Persist → Trigger → Compose) mapped to OWASP Agentic trust boundaries  
2. **Twelve** dockerizable lab scenarios with fake secrets only  
3. A public CLI scanner (`tn-scan`) with JSON reporting suitable for CI  
4. A **benchmark harness** (`tn-bench`) with known-bad scores, false-positive baselines, multi-config comparison, and scripted simulation  
5. A **starter bridge** from findings to example Sigma detection rules (`tn-bridge`)  
6. Documentation, a whitepaper, and a technical blog series aimed at practitioners and assessors

I designed the work to be **honest about limits**: v1 does not claim live multi-vendor agent fleets or zero false positives in the wild. It claims a reproducible baseline others can run, extend, and cite.

## Impact and recognition path

My evidence for Exceptional Promise centres on:

- **Innovation (OC1):** an integrated lab + benchmark for a concrete AI IDE supply-chain class  
- **Recognition beyond the job (OC2):** technical blogs, community materials, and a talk abstract aimed at BSides / OWASP audiences  
- **Technical contribution (OC3):** a maintained public repository with tests, CI quality gates, and measurable benchmark outputs  
- **Potential leadership (MC2):** expert recommendation letters once public artefacts are live, plus conference outreach

Metrics (refresh before submission): 12/12 known-bad detection in the published report, mean score ~95.3, three clean benign fixtures, and growing documentation.

## Why the UK

[2–4 sentences: ties to UK digital technology, prior London study, collaborators, intent to contribute to UK AppSec / AI security community.]

## Closing

TriggerNest is the clearest demonstration of how I work: identify a timely security gap, build something others can reproduce, measure it, and publish. I ask the endorsing body to consider this application on the basis of that public technical contribution and my potential to contribute further as a leader in digital technology.

---

## Notes to yourself before filing

- [ ] Insert real bio dates and employers (without confidential client detail)  
- [ ] Paste live blog and talk URLs  
- [ ] Align wording with recommendation letters  
- [ ] Remove any overclaim (“first ever”, “unpublished topic”)
