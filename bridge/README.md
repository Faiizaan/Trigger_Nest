# TriggerNest Sigma / ATR Bridge (v0)

Convert static scanner findings from lab scenarios into **starter Sigma rules**.

This is a Month 6 deliverable so Blog #5 and the whitepaper have a concrete defensive output. It is **not** a full detection-engineering product.

## Install

```powershell
pip install -e ".[dev]"
tn-bridge --version
```

## Usage

```powershell
tn-bridge scenario lab/repo-01-unicode-stego -o bridge/examples
tn-bridge scenario lab/repo-07-compose-chain -o bridge/examples
```

Outputs land in `bridge/examples/<scenario-id>/` as YAML plus a local README.

## What “ATR” means here

In TriggerNest docs, **ATR** is used loosely for “automated translation to [detection] rules”. v0 emits Sigma YAML only. Future work could add other formats.

## Limits

- Rules are keyed off TriggerNest `rule_id`s and keyword hints — tune for your SIEM field schema  
- No automatic deployment to Elastic/Splunk/etc.  
- Unicode findings map to a generic invisible-character rule  
- Always re-test on authorized data before production

## Safety

Only run against TriggerNest labs or repositories you are authorized to test.
