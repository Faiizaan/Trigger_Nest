"""Serialize scan results for machine-readable output."""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from scanner import __version__
from scanner.engine import ScanResult


def _rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def unicode_summary(result: ScanResult) -> list[dict[str, Any]]:
    """Collapse noisy per-character hits into file + character counts."""
    counts: Counter[tuple[str, str]] = Counter()
    lines: dict[tuple[str, str], set[int]] = {}
    for finding in result.unicode_findings:
        key = (_rel(finding.file, result.path), finding.name)
        counts[key] += 1
        lines.setdefault(key, set()).add(finding.line)
    return [
        {
            "file": file,
            "character": name,
            "count": count,
            "lines": sorted(lines[(file, name)]),
        }
        for (file, name), count in sorted(counts.items())
    ]


def result_to_dict(result: ScanResult, *, verbose_unicode: bool = False) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "schema_version": "1.0",
        "tool": "tn-scan",
        "tool_version": __version__,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "path": str(result.path),
        "files_scanned": result.files_scanned,
        "risk_score": result.risk_score,
        "total_findings": result.total_findings,
        "unicode_summary": unicode_summary(result),
        "pattern_findings": [
            {
                "file": _rel(f.file, result.path),
                "line": f.line,
                "rule_id": f.rule_id,
                "severity": f.severity,
                "description": f.description,
                "match": f.match,
            }
            for f in result.pattern_findings
        ],
    }
    if verbose_unicode:
        payload["unicode_findings"] = [
            {
                "file": _rel(f.file, result.path),
                "line": f.line,
                "column": f.column,
                "name": f.name,
                "context": f.context,
            }
            for f in result.unicode_findings
        ]
    return payload


def write_json_report(result: ScanResult, output: Path, *, verbose_unicode: bool = False) -> Path:
    import json

    output.parent.mkdir(parents=True, exist_ok=True)
    data = result_to_dict(result, verbose_unicode=verbose_unicode)
    output.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return output
