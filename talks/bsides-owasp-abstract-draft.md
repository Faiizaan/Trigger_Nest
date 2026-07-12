# Talk Abstract Draft — BSides / OWASP London

**Working title:** Your repo’s IDE rules are executable — building a pentest lab for dormant AI coding agent attacks

**Format:** 25–30 minute talk (+ 5 min Q&A)  
**Track fit:** AppSec / AI security / supply chain  
**Status:** Draft abstract (Month 3) — not submitted yet

## Abstract (≈180 words)

AI coding IDEs load project configuration — `.cursor/rules`, `CLAUDE.md`, hooks, MCP servers — with the same trust we used to reserve for reviewed application code. Recent supply-chain research (TrapDoor, Miasma-class incidents) shows attackers do not need to poison model weights if they can plant durable instructions in the repository the agent reloads every session.

This talk introduces **TriggerNest**, an open-source pentest lab and benchmark for dormant repository-config attacks against AI coding IDE surfaces. We walk through the Plant → Persist → Trigger → Compose model, demonstrate Unicode steganography and session-delayed payloads in isolated Docker labs, and show how a static scanner plus scored benchmark report catch known-bad fixtures while keeping a benign false-positive baseline clean.

Attendees leave with a practical review checklist for IDE config paths, a public GitHub lab they can run locally, and a clear map from red-team findings to defensive detection work.

## Outline (talk)

1. Why IDE config is a trust boundary (3 min)
2. Attack lifecycle demo (8 min)
3. TriggerNest architecture + live `tn-scan` / `tn-bench report` (10 min)
4. Defensive takeaways + contribution asks (5 min)
5. Q&A (5 min)

## Submission notes

- Prefer venues: BSides local, OWASP chapter meetup, AppSec conference CFP
- Demo needs: laptop, Docker optional (scan works without it)
- Do **not** submit until Blog #1 is live (stronger speaker credibility)

## Links to include in proposal

- https://github.com/Faiizaan/Trigger_Nest
- THREAT_MODEL.md / bench/reports/latest.md
