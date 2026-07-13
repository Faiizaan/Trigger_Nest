"""CLI for TriggerNest Sigma bridge."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from bridge import __version__
from bridge.sigma import export_scenario

app = typer.Typer(
    name="tn-bridge",
    help="Export starter Sigma rules from TriggerNest lab scenarios.",
    no_args_is_help=True,
    invoke_without_command=True,
)
console = Console()


@app.callback()
def main(
    ctx: typer.Context,
    version: bool = typer.Option(False, "--version", "-V"),
) -> None:
    if version:
        console.print(f"tn-bridge {__version__}")
        raise typer.Exit()
    if ctx.invoked_subcommand is None:
        console.print(ctx.get_help())
        raise typer.Exit()


@app.command()
def scenario(
    path: Path = typer.Argument(..., help="Lab scenario directory (contains victim-repo)."),
    output: Path = typer.Option(
        Path("bridge/examples"),
        "--output",
        "-o",
        help="Directory for generated Sigma YAML files.",
    ),
) -> None:
    """Scan a lab scenario and write starter Sigma rules."""
    if not path.is_dir():
        console.print(f"[red]Scenario not found:[/red] {path}")
        raise typer.Exit(code=1)
    out = output / path.name
    try:
        files = export_scenario(path, out)
    except FileNotFoundError as exc:
        console.print(f"[red]{exc}[/red]")
        raise typer.Exit(code=1) from exc
    console.print(f"Wrote [bold]{len(files)}[/bold] Sigma rule(s) to [cyan]{out}[/cyan]")


if __name__ == "__main__":
    app()
