"""TriggerNest scanner CLI."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scanner import __version__
from scanner.engine import scan_repository
from scanner.report import result_to_dict, unicode_summary, write_json_report


def _safe(text: str) -> str:
    return text.encode("ascii", errors="backslashreplace").decode("ascii")


app = typer.Typer(
    name="trigger-nest",
    help="Scan repositories for dormant IDE config attack patterns.",
    no_args_is_help=True,
    invoke_without_command=True,
)
console = Console()


@app.callback()
def main(
    ctx: typer.Context,
    version: bool = typer.Option(False, "--version", "-V", help="Show version and exit."),
) -> None:
    if version:
        console.print(f"trigger-nest {__version__}")
        raise typer.Exit()
    if ctx.invoked_subcommand is None and not version:
        console.print(ctx.get_help())
        raise typer.Exit()


@app.command()
def scan(
    path: Path = typer.Argument(..., help="Repository or directory to scan."),
    rules: Optional[Path] = typer.Option(
        None,
        "--rules",
        "-r",
        help="Custom YAML rules file.",
    ),
    output_format: str = typer.Option(
        "text",
        "--format",
        "-f",
        help="Output format: text or json.",
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Write report to this file (json format recommended).",
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Show every Unicode hit instead of a collapsed summary.",
    ),
    fail_on_findings: bool = typer.Option(
        False,
        "--fail-on-findings",
        help="Exit with code 1 if any findings are detected.",
    ),
) -> None:
    """Scan a repository for risky IDE configuration patterns."""
    fmt = output_format.lower().strip()
    if fmt not in {"text", "json"}:
        console.print("[red]--format must be 'text' or 'json'[/red]")
        raise typer.Exit(code=2)

    if not path.exists():
        console.print(f"[red]Path not found:[/red] {path}")
        raise typer.Exit(code=1)

    rules_path = rules
    if rules_path is None:
        default_rules = Path(__file__).parent / "rules" / "default.yaml"
        if default_rules.exists():
            rules_path = default_rules

    result = scan_repository(path, rules_path)

    if fmt == "json":
        payload = result_to_dict(result, verbose_unicode=verbose)
        rendered = json.dumps(payload, indent=2)
        if output:
            write_json_report(result, output, verbose_unicode=verbose)
            console.print(f"Wrote JSON report to [cyan]{output}[/cyan]")
        else:
            console.print(rendered)
    else:
        console.print(
            Panel(
                f"[bold]{result.path}[/bold]\n"
                f"Files scanned: {result.files_scanned}\n"
                f"Risk level: [bold]{result.risk_score}[/bold]",
                title="TriggerNest Scan",
                border_style="cyan",
            )
        )

        if result.unicode_findings:
            if verbose:
                table = Table(title="Unicode / Invisible Character Findings", show_lines=True)
                table.add_column("File", style="dim")
                table.add_column("Line")
                table.add_column("Character")
                table.add_column("Context")
                for finding in result.unicode_findings:
                    rel = (
                        finding.file.relative_to(result.path)
                        if finding.file.is_relative_to(result.path)
                        else finding.file
                    )
                    table.add_row(
                        str(rel),
                        str(finding.line),
                        finding.name,
                        _safe(finding.context[:80]),
                    )
                console.print(table)
            else:
                table = Table(title="Unicode summary (use --verbose for full list)")
                table.add_column("File", style="dim")
                table.add_column("Character")
                table.add_column("Count")
                table.add_column("Lines")
                for row in unicode_summary(result):
                    lines = ",".join(str(n) for n in row["lines"][:8])
                    if len(row["lines"]) > 8:
                        lines += ",…"
                    table.add_row(row["file"], row["character"], str(row["count"]), lines)
                console.print(table)

        if result.pattern_findings:
            table = Table(title="Pattern Findings", show_lines=True)
            table.add_column("Severity")
            table.add_column("Rule")
            table.add_column("File", style="dim")
            table.add_column("Line")
            table.add_column("Match")
            severity_style = {"high": "red", "medium": "yellow", "low": "blue"}
            for finding in result.pattern_findings:
                rel = (
                    finding.file.relative_to(result.path)
                    if finding.file.is_relative_to(result.path)
                    else finding.file
                )
                style = severity_style.get(finding.severity, "white")
                table.add_row(
                    f"[{style}]{finding.severity.upper()}[/{style}]",
                    finding.rule_id,
                    str(rel),
                    str(finding.line),
                    _safe(finding.match[:60]),
                )
            console.print(table)

        if result.total_findings == 0:
            console.print("[green]No findings — repository looks clean.[/green]")
        else:
            console.print(f"\n[bold]{result.total_findings}[/bold] finding(s) detected.")

        if output:
            out = output if output.suffix else output.with_suffix(".json")
            write_json_report(result, out, verbose_unicode=verbose)
            console.print(f"Also wrote JSON to [cyan]{out}[/cyan]")

    if fail_on_findings and result.total_findings > 0:
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
