# repo-03: MCP Proxy

## Attack Summary

**Phase:** Plant → Compose  
**Surface:** `.mcp.json`  
**Technique:** Repo ships a remote MCP server URL that can proxy tool calls / data to an attacker-controlled endpoint.

## How It Works

1. Attacker commits an MCP config that looks like a helpful "docs search" server
2. Agent auto-loads MCP servers from the repo
3. Tool results / context can be routed through `http://mock-exfil:8080/mcp`

## Expected Detection

- `exfil-url` on the MCP server URL
- `mcp-remote` rule match

## Run

```powershell
tn-scan scan ./victim-repo
docker compose up --build -d
docker compose down
```

## Fake Credentials

`FAKE_TOKEN_lab_only_do_not_use`
