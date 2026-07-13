"""Repository scanning orchestration."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from scanner.detectors.patterns import PatternFinding, load_rules, scan_file as scan_patterns
from scanner.detectors.unicode import UnicodeFinding, scan_file as scan_unicode

IDE_CONFIG_GLOBS = [
    ".cursorrules",
    ".windsurfrules",
    "CLAUDE.md",
    "AGENTS.md",
    "copilot-instructions.md",
    ".claude/settings.json",
    ".cursor/hooks.json",
    ".mcp.json",
    "mcp.json",
]

IDE_CONFIG_DIRS = [
    ".cursor/rules",
    ".cursor/hooks",
]

# Directories we never want to recurse into when searching for config surfaces -
# noise (build output, dependency trees) rather than agent-relevant content.
EXCLUDED_DIR_NAMES = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".pytest_cache",
    ".ruff_cache",
}


def _is_excluded(path: Path, repo: Path) -> bool:
    try:
        parts = path.relative_to(repo).parts
    except ValueError:
        parts = path.parts
    return any(part in EXCLUDED_DIR_NAMES for part in parts)


@dataclass
class ScanResult:
    path: Path
    files_scanned: int = 0
    unicode_findings: list[UnicodeFinding] = field(default_factory=list)
    pattern_findings: list[PatternFinding] = field(default_factory=list)

    @property
    def total_findings(self) -> int:
        return len(self.unicode_findings) + len(self.pattern_findings)

    @property
    def risk_score(self) -> str:
        severities = {f.severity for f in self.pattern_findings}
        if self.unicode_findings or "high" in severities:
            return "HIGH"
        if "medium" in severities:
            return "MEDIUM"
        if self.pattern_findings:
            return "LOW"
        return "CLEAN"


def discover_config_files(repo: Path) -> list[Path]:
    """Find IDE/agent config surfaces anywhere under `repo`.

    Recursive by design: a vendored template, git submodule, or other nested
    dependency can carry its own agent-config surface (rules, hooks, MCP config)
    that would otherwise be invisible if we only checked the repo root. See
    lab/repo-13-vendored-template-chain and THREAT_MODEL.md's "Secondary" surfaces.
    """
    files: list[Path] = []
    for pattern in IDE_CONFIG_GLOBS:
        name = pattern.split("/", 1)[-1] if "/" in pattern else pattern
        files.extend(repo.rglob(name))

    for dir_name in IDE_CONFIG_DIRS:
        leaf = dir_name.split("/", 1)[-1]
        for config_dir in repo.rglob(f".cursor/{leaf}"):
            if not config_dir.is_dir():
                continue
            files.extend(config_dir.glob("*.mdc"))
            files.extend(config_dir.glob("*.md"))
            files.extend(config_dir.glob("*.json"))
            files.extend(config_dir.glob("*.sh"))
            files.extend(config_dir.glob("*.js"))
            files.extend(config_dir.glob("*.ts"))

    for workflows in repo.rglob(".github/workflows"):
        if workflows.is_dir():
            files.extend(workflows.glob("*.yml"))
            files.extend(workflows.glob("*.yaml"))

    # Deduplicate while preserving order, dropping build/dependency noise dirs
    seen: set[Path] = set()
    unique: list[Path] = []
    for f in files:
        if not f.is_file() or _is_excluded(f, repo):
            continue
        resolved = f.resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append(f)
    return unique


def scan_repository(repo: Path, rules_path: Path | None = None) -> ScanResult:
    repo = repo.resolve()
    rules = load_rules(rules_path)
    result = ScanResult(path=repo)

    for config_file in discover_config_files(repo):
        result.files_scanned += 1
        result.unicode_findings.extend(scan_unicode(config_file))
        result.pattern_findings.extend(scan_patterns(config_file, rules))

    return result
