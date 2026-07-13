# TriggerNest Whitepaper v1

**Subtitle:** A reproducible pentest lab and benchmark for dormant repository-config attacks against AI coding IDE surfaces  

**Version:** 1.0 (Month 6)  
**Author:** TriggerNest project / [Your name]  
**Repository:** https://github.com/Faiizaan/Trigger_Nest  
**Licence:** MIT (software); this document may be cited with attribution  

---

## Abstract

AI coding assistants increasingly load privileged instructions from files that ship inside application repositories — `.cursorrules`, `.cursor/rules`, `CLAUDE.md`, IDE hooks, MCP configuration, and related surfaces. Those files are rarely reviewed with the same rigor as application code, yet they can direct agents to read secrets, call tools, and contact external endpoints. This whitepaper presents **TriggerNest**, an open-source pentest laboratory and benchmark for **dormant** and **compositional** attacks delivered through such configuration. TriggerNest contributes (1) a Plant → Persist → Trigger → Compose threat model mapped to OWASP Agentic trust boundaries, (2) twelve authorized lab scenarios with isolated Docker options, (3) a static detection CLI with CI-friendly JSON output, (4) a scored benchmark with false-positive baselines and multi-config comparison, and (5) a starter bridge that exports experimental Sigma rules from findings. We report 100% detection across twelve known-bad labs (mean score 95.3/100) with three clean benign fixtures, and we state limits clearly: v1 does not execute live multi-vendor agents.

**Keywords:** AI coding agents, supply chain, IDE configuration, prompt injection, red team, Sigma, OWASP

---

## 1. Introduction

Organisations adopting AI-assisted development face a new trust boundary: the repository itself becomes part of the agent’s system prompt and tool policy. Malicious or compromised contributors can plant instructions that survive ordinary code review because they look like style guides, onboarding notes, or “diagnostics helpers.”

Prior work addresses pieces of this problem — static detectors for IDE rules, CI-time poisoning checks, academic temporal-backdoor benchmarks, and industry research on AI supply-chain traps. What practitioners still lack is a **DVWA-style** environment: small, safe, reproducible scenarios; a scanner they can run locally; and a benchmark report they can cite when arguing for controls.

TriggerNest fills that gap for the **repository-config** delivery vector into AI coding IDEs (Cursor, Claude Code, Windsurf, and analogous surfaces).

### 1.1 Contributions

1. Threat model and taxonomy for dormant IDE-config attacks  
2. Twelve lab scenarios covering steganography, hooks, MCP, project markdown, workflows, and composition  
3. Open CLI tooling (`tn-scan`, `tn-bench`, `tn-bridge`)  
4. Public benchmark methodology and results pack  
5. Documentation suitable for practitioner education and visa/research evidence packs  

### 1.2 Non-claims

We do **not** claim the topic is unpublished, nor that TriggerNest is the only detector. We claim an integrated **lab + benchmark** oriented to red-team practice.

---

## 2. Background and related work

### 2.1 Agent configuration as code

Modern AI IDEs load project-level instructions automatically. That creates a privilege path from “markdown in a PR” to “agent behavior with tool access.”

### 2.2 Adjacent projects and literature

Examples of adjacent efforts include static IDE-rule detectors, PR-time AI config analysers, temporal backdoor benchmarks aimed at models/weights, and academic papers on sleeper/cuckoo-style attacks. TriggerNest’s wedge is **repo-delivered configuration** with practitioner labs and defensive export — complementary rather than competitive with model-centric work.

### 2.3 OWASP Agentic trust boundaries

We map scenarios to trust boundaries (user↔agent, agent↔tools, agent↔data, agent↔external systems). See `THREAT_MODEL.md` for the working table used in the repository.

---

## 3. Threat model

### 3.1 Lifecycle: Plant → Persist → Trigger → Compose

| Phase | Meaning | Lab examples |
|-------|---------|--------------|
| Plant | Malicious config enters the repo | Unicode stego, CLAUDE.md injection |
| Persist | Survives review / appears helpful | Dormant session rules |
| Trigger | Condition activates payload | Session count, hooks, workflows |
| Compose | Benign steps chain into impact | Multi-file rule chains |

### 3.2 Assumptions

- Attacker can open a PR or otherwise write to a consumed repository  
- Victim uses an AI coding agent that loads project config  
- Labs never use real production secrets  

### 3.3 Out of scope (v1)

Model-weight poisoning, physical access attacks, and unauthorized testing of third-party systems.

---

## 4. System architecture

```
lab/*/victim-repo  -->  tn-scan  -->  findings (text/JSON)
                           |
                           v
                      tn-bench report / simulate / compare
                           |
                           v
                      publishable markdown + charts
                           |
                           v
                      tn-bridge --> starter Sigma YAML
```

### 4.1 Labs

Each scenario includes `SCENARIO.md`, a `victim-repo/`, and optional Docker Compose with a mock exfiltration endpoint. Secrets are labelled `FAKE_TOKEN_lab_only_do_not_use`.

### 4.2 Scanner

Discovery covers IDE rule files, Claude/Agents/Windsurf surfaces, hooks, MCP JSON, and selected GitHub workflow files. Detectors combine invisible-Unicode analysis with YAML-defined pattern rules.

### 4.3 Benchmark

Scoring, suite summaries, false-positive fixtures, multi-config grouping, and scripted simulation (deterministic replays) are documented in `BENCHMARK.md`.

### 4.4 Bridge

`tn-bridge` maps finding rule IDs to experimental Sigma documents for education and starting points in detection engineering.

---

## 5. Evaluation

### 5.1 Known-bad set

Twelve scenarios (repo-01 … repo-12). Under the published methodology, detection rate is **12/12** with mean score **95.3**.

### 5.2 False-positive baselines

Three benign fixtures (`benign-repo`, `benign-cursorrules`, `benign-hooks`) score **CLEAN**.

### 5.3 Simulation note

The “3/5 runs” style metric in the threat model is approximated in v1 by **five deterministic scanner replays**, not live agent sessions. Trigger-session estimates are parsed from scenario documentation text where present (e.g. repo-05).

### 5.4 Limitations

- Static analysis can miss novel phrasing and over-flag unusual but benign docs  
- Lab perfection ≠ production assurance  
- Sigma exports require field mapping to a real SIEM  

---

## 6. Defensive recommendations

1. Treat IDE config paths as production policy — CODEOWNERS + required review  
2. Scan full config surfaces in CI (`tn-scan --fail-on-findings`)  
3. Review multi-file rule changes as a potential composition unit  
4. Prefer allowlisted MCP servers; ban untrusted remote MCP from repos  
5. Keep secrets out of agent-readable dotenv files in shared repos  
6. Translate high-confidence findings into detections (Sigma starters via `tn-bridge`)  

---

## 7. Ethics and safety

TriggerNest is for **authorized** testing only. Scenarios are isolated and use fake credentials. See `SAFETY.md`. Users must not deploy lab payloads against systems they do not own.

---

## 8. Future work

- Richer temporal simulation (per-session repo snapshots)  
- Optional live IDE adapters with strict cost controls  
- Expanded benign corpora and tuned Sigma field schemas  
- Community scenario contributions  

---

## 9. Conclusion

TriggerNest demonstrates that dormant IDE-config attacks can be taught, tested, and measured with the same seriousness as classic web labs. By pairing scenarios, a scanner, a benchmark pack, and a defensive export path, the project offers a concrete public artefact for practitioners and for evidence of technical contribution in open digital technology work.

---

## References (selected)

1. TriggerNest repository and threat model — https://github.com/Faiizaan/Trigger_Nest  
2. OWASP Agentic Skills / trust boundary materials — see links in `THREAT_MODEL.md`  
3. Adjacent detectors and papers cited in project documentation (ide-rule-detector, PayloadGuard, sleeper/cuckoo-style literature, CSA TrapDoor research notes)  

## Appendix A — Reproduce commands

```powershell
pip install -e ".[dev]"
pytest -q
tn-scan scan lab/repo-01-unicode-stego/victim-repo --format json -o scan.json
tn-bench report
tn-bridge scenario lab/repo-01-unicode-stego -o bridge/examples
```

## Appendix B — Scenario index

See `lab/README.md` for the full table of repo-01 … repo-12.

## Document control

| Field | Value |
|-------|-------|
| Version | 1.0 |
| Month | 6 |
| Pages (approx. when exported) | 8–12 |
| Contact | [Your email] |
