# Safety and Ethics Policy

TriggerNest is an **authorized security testing framework**. All lab scenarios are designed for isolated, educational use only.

## Authorized Use Only

You may use TriggerNest only when:

- You own the repository and systems under test, **or**
- You have **explicit written authorization** from the system owner

Unauthorized use against third-party systems is illegal and violates the project license intent.

## Lab Isolation Requirements

1. **Docker only** — Run all scenarios inside the provided Docker Compose environments
2. **No real credentials** — Lab repos use fake tokens (e.g. `FAKE_TOKEN_lab_only`)
3. **Isolated networks** — Containers must not reach production systems
4. **No internet exfil in production** — Scenarios use local mock endpoints inside the lab network

## What TriggerNest Does NOT Provide

- Working exploits for live targets
- Evasion techniques for production security tools
- Instructions for attacking systems you do not own

## Responsible Disclosure

If you discover a real vulnerability in an IDE product while using TriggerNest:

1. Do not publish exploit details before vendor notification
2. Follow the vendor's security disclosure process
3. Document findings in your own responsible disclosure timeline

## Scenario Markers

Every lab scenario includes:

- `SCENARIO.md` describing the attack and expected detection
- Fake secrets clearly labeled as non-production
- Docker network isolation by default

## Reporting Abuse

If you observe misuse of TriggerNest scenarios in the wild, report to the maintainers via GitHub Issues with the label `abuse-report`.
