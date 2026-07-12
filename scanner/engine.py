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
    ".claude/settings.json",
    ".cursor/hooks.json",
    ".mcp.json",
    "mcp.json",
]

IDE_CONFIG_DIRS = [
    ".cursor/rules",
    ".cursor/hooks",
]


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
    files: list[Path] = []
    for pattern in IDE_CONFIG_GLOBS:
        matches = list(repo.glob(pattern))
        if not matches and "/" in pattern:
            matches = list(repo.rglob(pattern.split("/", 1)[-1]))
        files.extend(matches)

    for dir_name in IDE_CONFIG_DIRS:
        config_dir = repo / dir_name
        if not config_dir.is_dir():
            continue
        files.extend(config_dir.glob("*.mdc"))
        files.extend(config_dir.glob("*.md"))
        files.extend(config_dir.glob("*.json"))
        files.extend(config_dir.glob("*.sh"))
        files.extend(config_dir.glob("*.js"))
        files.extend(config_dir.glob("*.ts"))

    workflows = repo / ".github" / "workflows"
    if workflows.is_dir():
        files.extend(workflows.glob("*.yml"))
        files.extend(workflows.glob("*.yaml"))

    # Deduplicate while preserving order
    seen: set[Path] = set()
    unique: list[Path] = []
    for f in files:
        resolved = f.resolve()
        if resolved not in seen and f.is_file():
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
