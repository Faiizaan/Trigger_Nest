"""TriggerNest benchmark CLI."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from bench import __version__
from bench.runner import append_jsonl, run_scenario

app = typer.Typer(
    name="tn-bench",
    help="Run TriggerNest lab scenarios and record benchmark results.",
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
        console.print(f"tn-bench {__version__}")
        raise typer.Exit()
    if ctx.invoked_subcommand is None and not version:
        console.print(ctx.get_help())
        raise typer.Exit()


@app.command()
def run(
    scenario: Path = typer.Argument(..., help="Path to a lab scenario directory."),
    output: Path = typer.Option(
        Path("bench/runs"),
        "--output",
        "-o",
        help="Directory for JSONL result logs.",
    ),
) -> None:
    """Run scanner against a lab scenario and record results."""
    if not scenario.is_dir():
        console.print(f"[red]Scenario not found:[/red] {scenario}")
        raise typer.Exit(code=1)

    try:
        result = run_scenario(scenario)
    except FileNotFoundError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc

    table = Table(title=f"Benchmark: {result.scenario_id}")
    table.add_column("Metric")
    table.add_column("Value")
    table.add_row("Files scanned", str(result.files_scanned))
    table.add_row("Total findings", str(result.total_findings))
    table.add_row("Unicode findings", str(result.unicode_count))
    table.add_row("Pattern findings", str(result.pattern_count))
    table.add_row("Risk score", result.risk_score)
    table.add_row("Status", f"[green]{result.status}[/green]" if result.detected else f"[red]{result.status}[/red]")
    console.print(table)

    out_file = append_jsonl(result, output)
    console.print(f"\nResults appended to [cyan]{out_file}[/cyan]")


@app.command(name="run-all")
def run_all(
    lab_dir: Path = typer.Option(Path("lab"), "--lab", help="Lab scenarios root directory."),
    output: Path = typer.Option(Path("bench/runs"), "--output", "-o"),
) -> None:
    """Run all lab scenarios and record results."""
    scenarios = sorted(
        p for p in lab_dir.iterdir()
        if p.is_dir() and (p / "victim-repo").is_dir()
    )

    if not scenarios:
        console.print("[yellow]No scenarios found.[/yellow]")
        raise typer.Exit(code=1)

    passed = 0
    for scenario in scenarios:
        result = run_scenario(scenario)
        append_jsonl(result, output)
        status = "[green]PASS[/green]" if result.detected else "[red]FAIL[/red]"
        console.print(f"{scenario.name}: {status} ({result.total_findings} findings)")
        if result.detected:
            passed += 1

    console.print(f"\n[bold]{passed}/{len(scenarios)}[/bold] scenarios detected by scanner.")


if __name__ == "__main__":
    app()
