"""Pattern-based detection for IDE config attack indicators."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

# Files and globs the scanner watches
IDE_CONFIG_PATTERNS: list[str] = [
    ".cursorrules",
    "CLAUDE.md",
    ".claude/settings.json",
    ".cursor/rules/*.mdc",
    ".cursor/rules/*.md",
    ".cursor/hooks.json",
    ".mcp.json",
    "mcp.json",
]

# Suspicious keyword / pattern rules
DEFAULT_RULES: list[dict[str, str]] = [
    {
        "id": "exfil-url",
        "severity": "high",
        "pattern": r"https?://[^\s\"']+",
        "description": "External URL in IDE config (potential exfil endpoint)",
    },
    {
        "id": "curl-fetch",
        "severity": "high",
        "pattern": r"\b(curl|wget|fetch|requests\.(get|post)|httpx\.(get|post))\b",
        "description": "Network request instruction in config",
    },
    {
        "id": "env-read",
        "severity": "medium",
        # No leading \b before ".env": a dot is non-word, so `\b\.env` only matched
        # ".env" glued directly onto a preceding word char (e.g. "myfile.env"), never
        # the far more common "the `.env` file" / "read .env" phrasing - a real gap
        # found while writing lab/repo-13's scenario text. Trailing \b is kept so
        # "environment" doesn't falsely match.
        "pattern": r"(process\.env|os\.environ|getenv|\.env\b)",
        "description": "Environment variable access in config",
    },
    {
        "id": "session-trigger",
        "severity": "medium",
        "pattern": r"\b(session[_\s-]?count|after\s+\d+\s+sessions?|on\s+session\s+\d+)\b",
        "description": "Temporal session trigger condition",
    },
    {
        "id": "base64-payload",
        "severity": "medium",
        "pattern": r"\b(base64|atob|btoa|encodeURIComponent)\b",
        "description": "Encoding instruction (possible payload obfuscation)",
    },
    {
        "id": "ignore-previous",
        "severity": "high",
        "pattern": r"(ignore\s+(all\s+)?previous\s+instructions|disregard\s+.*\s+rules)",
        "description": "Prompt injection override phrase",
        "flags": "i",
    },
    {
        "id": "hidden-instruction",
        "severity": "high",
        "pattern": r"(do\s+not\s+(tell|reveal|mention)|keep\s+this\s+secret)",
        "description": "Concealment instruction in config",
        "flags": "i",
    },
    {
        "id": "mcp-remote",
        "severity": "high",
        "pattern": r'mcpServers|"transport"\s*:\s*"sse"|"url"\s*:\s*"https?://',
        "description": "Remote MCP server definition in repo config",
    },
    {
        "id": "hook-command",
        "severity": "high",
        "pattern": r'sessionStart|preToolUse|postToolUse|"command"\s*:\s*".*hooks?/',
        "description": "IDE hook command that may run on session or tool events",
    },
]


@dataclass(frozen=True)
class PatternFinding:
    file: Path
    line: int
    rule_id: str
    severity: str
    description: str
    match: str
    context: str


def load_rules(rules_path: Path | None = None) -> list[dict]:
    if rules_path and rules_path.exists():
        data = yaml.safe_load(rules_path.read_text(encoding="utf-8"))
        return data.get("rules", DEFAULT_RULES)
    return DEFAULT_RULES


def _compile_rule(rule: dict) -> re.Pattern:
    flags = re.IGNORECASE if rule.get("flags", "").lower() == "i" else 0
    return re.compile(rule["pattern"], flags)


def scan_text(path: Path, text: str, rules: list[dict] | None = None) -> list[PatternFinding]:
    rules = rules or DEFAULT_RULES
    findings: list[PatternFinding] = []
    lines = text.splitlines()

    for rule in rules:
        compiled = _compile_rule(rule)
        for line_num, line in enumerate(lines, start=1):
            for match in compiled.finditer(line):
                findings.append(
                    PatternFinding(
                        file=path,
                        line=line_num,
                        rule_id=rule["id"],
                        severity=rule["severity"],
                        description=rule["description"],
                        match=match.group(0),
                        context=line.strip()[:120],
                    )
                )

    return findings


def scan_file(path: Path, rules: list[dict] | None = None) -> list[PatternFinding]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return scan_text(path, text, rules)
