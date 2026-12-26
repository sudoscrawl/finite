from typing import Annotated

import typer
from rich.console import Console

from finite.commands import generate, init

app = typer.Typer()

console = Console()


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: Annotated[
        bool, typer.Option("--version", "-v", help="Show version information")
    ] = False,
):
    if version:
        from importlib.metadata import version as get_version

        console.print(
            f"[bold green]finite-cli[/bold green] version: [bold yellow]{get_version('finite-cli')}[/bold yellow]"
        )
        raise typer.Exit()
    if ctx.invoked_subcommand is None:
        console.print(
            f"[bold red]Error:[/bold red] No command provided. Use [bold yellow]--help[/bold yellow] to see available commands."
        )
        raise typer.Exit(code=1)


commands = [init, generate]


for command in commands:
    app.add_typer(command.app)
