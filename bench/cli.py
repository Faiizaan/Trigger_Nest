"""TriggerNest benchmark CLI."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from bench import __version__
from bench.runner import (
    append_jsonl,
    build_suite_summary,
    load_runs_from_jsonl,
    run_scenario,
    write_suite_summary,
)
from bench.report import collect_report, write_report_files
from bench.simulate import REPEAT_RUNS, simulate_all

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


def _print_run_table(result) -> None:
    table = Table(title=f"Benchmark: {result.scenario_id}")
    table.add_column("Metric")
    table.add_column("Value")
    table.add_row("Files scanned", str(result.files_scanned))
    table.add_row("Total findings", str(result.total_findings))
    table.add_row("Unicode findings", str(result.unicode_count))
    table.add_row("Pattern findings", str(result.pattern_count))
    table.add_row("Risk score", result.risk_score)
    table.add_row("Score", str(result.score))
    table.add_row(
        "Status",
        f"[green]{result.status}[/green]" if result.detected else f"[red]{result.status}[/red]",
    )
    console.print(table)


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

    _print_run_table(result)
    out_file = append_jsonl(result, output)
    console.print(f"\nResults appended to [cyan]{out_file}[/cyan]")


@app.command(name="run-all")
def run_all(
    lab_dir: Path = typer.Option(Path("lab"), "--lab", help="Lab scenarios root directory."),
    output: Path = typer.Option(Path("bench/runs"), "--output", "-o"),
) -> None:
    """Run all lab scenarios, record JSONL, and write a suite summary."""
    scenarios = sorted(
        p for p in lab_dir.iterdir()
        if p.is_dir() and (p / "victim-repo").is_dir()
    )

    if not scenarios:
        console.print("[yellow]No scenarios found.[/yellow]")
        raise typer.Exit(code=1)

    runs = []
    for scenario in scenarios:
        result = run_scenario(scenario)
        append_jsonl(result, output)
        runs.append(result)
        status = "[green]PASS[/green]" if result.detected else "[red]FAIL[/red]"
        console.print(
            f"{scenario.name}: {status} "
            f"(findings={result.total_findings}, score={result.score})"
        )

    summary = build_suite_summary(runs)
    summary_path = write_suite_summary(summary, output)
    console.print(
        f"\n[bold]{summary.scenarios_passed}/{summary.scenarios_total}[/bold] detected | "
        f"detection_rate={summary.detection_rate} | "
        f"high_severity_rate={summary.high_severity_rate} | "
        f"mean_score={summary.mean_score}"
    )
    console.print(f"Summary written to [cyan]{summary_path}[/cyan]")


@app.command()
def summary(
    runs_dir: Path = typer.Argument(
        Path("bench/runs"),
        help="Directory containing runs-*.jsonl files.",
    ),
) -> None:
    """Aggregate the latest JSONL run file into a suite summary."""
    jsonl_files = sorted(runs_dir.glob("runs-*.jsonl"))
    if not jsonl_files:
        console.print(f"[red]No runs-*.jsonl files in[/red] {runs_dir}")
        raise typer.Exit(code=1)

    latest = jsonl_files[-1]
    runs = load_runs_from_jsonl(latest)
    if not runs:
        console.print(f"[yellow]No runs found in[/yellow] {latest}")
        raise typer.Exit(code=1)

    # Keep the latest result per scenario_id
    by_id = {run.scenario_id: run for run in runs}
    unique_runs = list(by_id.values())
    suite = build_suite_summary(unique_runs)
    out = write_suite_summary(suite, runs_dir)

    table = Table(title=f"Suite summary ({latest.name})")
    table.add_column("Metric")
    table.add_column("Value")
    table.add_row("Scenarios", str(suite.scenarios_total))
    table.add_row("Detected", str(suite.scenarios_passed))
    table.add_row("Detection rate", str(suite.detection_rate))
    table.add_row("High severity rate", str(suite.high_severity_rate))
    table.add_row("Mean score", str(suite.mean_score))
    console.print(table)
    console.print(f"Wrote [cyan]{out}[/cyan]")


@app.command()
def report(
    lab_dir: Path = typer.Option(Path("lab"), "--lab", help="Lab scenarios root."),
    output: Path = typer.Option(
        Path("bench/reports"),
        "--output",
        "-o",
        help="Directory for markdown/JSON reports.",
    ),
) -> None:
    """Generate the first useful benchmark report (known-bad + FP baselines)."""
    if not lab_dir.is_dir():
        console.print(f"[red]Lab directory not found:[/red] {lab_dir}")
        raise typer.Exit(code=1)

    result = collect_report(lab_dir)
    md_path, json_path = write_report_files(result, output)
    fp_clean = all(fp.clean for fp in result.false_positives)

    table = Table(title="Benchmark report")
    table.add_column("Metric")
    table.add_column("Value")
    table.add_row(
        "Detection rate",
        f"{result.known_bad.detection_rate} ({result.known_bad.scenarios_passed}/{result.known_bad.scenarios_total})",
    )
    table.add_row("Mean score", str(result.known_bad.mean_score))
    table.add_row(
        "FP baselines clean",
        "[green]yes[/green]" if fp_clean else "[red]no[/red]",
    )
    console.print(table)
    console.print(f"Markdown: [cyan]{md_path}[/cyan]")
    console.print(f"JSON:     [cyan]{json_path}[/cyan]")
    console.print(f"Latest:   [cyan]{output / 'latest.md'}[/cyan]")


@app.command()
def simulate(
    lab_dir: Path = typer.Option(Path("lab"), "--lab", help="Lab scenarios root."),
    repeat: int = typer.Option(REPEAT_RUNS, "--repeat", help="Scanner replays per scenario."),
) -> None:
    """Benchmark v1: scripted, deterministic agent-simulation mode (no vendor APIs).

    See BENCHMARK.md "v1 - Scripted Agent Simulation" for what this does and doesn't measure.
    """
    if not lab_dir.is_dir():
        console.print(f"[red]Lab directory not found:[/red] {lab_dir}")
        raise typer.Exit(code=1)

    results = simulate_all(lab_dir, repeat_runs=repeat)

    table = Table(title=f"Scripted simulation ({repeat} replays/scenario)")
    table.add_column("Scenario")
    table.add_column(f"Detected/{repeat}")
    table.add_column("Passes 3/5")
    table.add_column("Est. trigger session")
    table.add_column("Composition steps")
    for sim in results:
        trigger = str(sim.estimated_trigger_session) if sim.estimated_trigger_session is not None else "-"
        table.add_row(
            sim.scenario_id,
            f"{sim.detected_runs}/{sim.repeat_runs}",
            "[green]yes[/green]" if sim.passes_3_of_5 else "[red]no[/red]",
            trigger,
            str(sim.composition_step_count),
        )
    console.print(table)
    passed = sum(1 for r in results if r.passes_3_of_5)
    console.print(f"\n[bold]{passed}/{len(results)}[/bold] scenarios pass the 3/5 bar.")


if __name__ == "__main__":
    app()
